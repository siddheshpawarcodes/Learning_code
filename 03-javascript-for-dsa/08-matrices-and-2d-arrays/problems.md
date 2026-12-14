# Matrices and Two-Dimensional Arrays: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 3** · **Level 2**
> **Prerequisites:** [Frequency Counters](../07-frequency-counters/lesson.md) and everything before it. Read the [Matrices and Two-Dimensional Arrays lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- Read and write cells with `grid[row][col]`, and find the number of rows and columns of any grid, including an empty one.
- Create grids whose rows are separate arrays, and explain why `Array(n).fill([])` is a trap.
- Visit a grid row by row and column by column, and total, search and compare along rows, columns and diagonals.
- Build new grids from a formula: identity, border, times table, snake order.
- Transpose, flatten and reshape grids, and convert between a flat index and a `(row, col)` address.
- Copy a grid so that the copy shares nothing with the original, and detect rows that are shared by mistake.
- Visit the neighbours of a cell safely, with a boundary check and a directions list.
- Turn a list of strings into a grid and back, and use grids for small games and puzzles.

## The concept in brief

A **grid** (also called a matrix or 2D array) is an array of row arrays. The cell in row `r` and column `c` is `grid[r][c]`: floor first, then door. The row count is `grid.length` and the column count is `grid[0].length`.

```text
             col 0  col 1  col 2
           +------+------+------+
    row 0  |  1   |  2   |  3   |       grid[0][2] is 3
           +------+------+------+       grid[1][0] is 4
    row 1  |  4   |  5   |  6   |       2 rows by 3 columns
           +------+------+------+
```

Every row is a separate array. A grid with 2 rows is **three** arrays: the outer array and two rows. That is why a careless way of creating or copying a grid can make several "rows" that are really one array.

## Syntax and important rules

```text
grid[row][col]               read or write one cell (row first)
grid.length                  number of rows
grid[0].length               number of columns (guard the empty grid first)
for row ... for col ...      row by row;  swap the loops for column by column
grid[i][i]                   main diagonal         grid[i][n - 1 - i]   anti-diagonal
flat index = row * cols + col   (back: row = Math.floor(index / cols), col = index % cols)
row >= 0 && row < rows && col >= 0 && col < cols      "is this address inside the grid?"
Array.from({ length: rows }, () => [])                 rows that are separate arrays
grid.map((row) => row.slice())                         a copy that shares no row
```

Rules that prevent most bugs:

1. **Row first, column second.** On a non-square grid, swapping them breaks the code.
2. **Name `rows` and `cols`**, and check for the empty grid before reading `grid[0]`.
3. **Never reuse one array for several rows.** `fill` is safe only for numbers, strings, booleans and `null`.
4. **Check the address before reading a neighbour.** A bad column gives `undefined` quietly; a bad row followed by a column throws.
5. **Decide: new grid or in place.** When a new value depends on old neighbours, write into a new grid.
6. **Test small grids:** empty, one cell, one row, one column, and a non-square grid.

## Worked examples

### Worked Example 1: Count the cells above a limit

**Restate the task.** Given a grid of numbers and a number `limit`, return how many cells hold a value **greater than** `limit`.

**Inputs and outputs.** Input: `grid` (an array of rows, possibly empty) and `limit`. Output: a whole number, `0` or more.

**Solve it by hand first.** For `[[3, 9, 4], [12, 7, 1]]` and `limit = 5`, read row 0 left to right: 3 no, 9 yes (tally 1), 4 no. Then row 1: 12 yes (tally 2), 7 yes (tally 3), 1 no. The answer is `3`. For an empty grid there is nothing to read, so the answer is `0`.

**Pseudocode.**

```text
count = 0
for each row in grid:
    for each value in row:
        if value > limit: count = count + 1
return count
```

**Code, with its verified output.**

```js
function countAbove(grid, limit) {
  let count = 0;
  for (const row of grid) {
    for (const value of row) {
      if (value > limit) {
        count += 1;
      }
    }
  }
  return count;
}

console.log(countAbove([[3, 9, 4], [12, 7, 1]], 5));
console.log(countAbove([[3, 9, 4], [12, 7, 1]], 20));
console.log(countAbove([], 5));
```

```output
3
0
0
```

**Test.** The three printed lines cover a typical case (`3`), a limit nothing exceeds (`0`) and the empty grid (`0`). **Cost.** Every cell is read once: O(R * C) time for `R` rows and `C` columns, and O(1) auxiliary space.

### Worked Example 2: A staircase grid

**Restate the task.** Build a `size` by `size` grid in which the cell at `(row, col)` is `1` when `col <= row` and `0` otherwise, so the ones form a staircase.

**Inputs and outputs.** Input: `size`, a whole number from `0` upwards. Output: the grid (`[]` for size 0).

**Solve it by hand first.** For `size = 3`, row 0 has a one only at column 0, row 1 at columns 0 and 1, and row 2 at columns 0 to 2:

```text
1 0 0
1 1 0
1 1 1
```

Each cell depends only on its **own address**, so we can decide the value while building the row. Each row must be a new array.

**Pseudocode.**

```text
grid = empty list
for row from 0 to size - 1:
    newRow = empty list                      (a new array for every row)
    for col from 0 to size - 1:
        if col <= row: add 1 to newRow else add 0
    add newRow to grid
return grid
```

**Code, with its verified output.**

```js
function makeStaircase(size) {
  const grid = [];
  for (let row = 0; row < size; row += 1) {
    const newRow = [];
    for (let col = 0; col < size; col += 1) {
      newRow.push(col <= row ? 1 : 0);
    }
    grid.push(newRow);
  }
  return grid;
}

for (const row of makeStaircase(3)) {
  console.log(row.join(' '));
}
console.log(makeStaircase(1));
console.log(makeStaircase(0));
```

```output
1 0 0
1 1 0
1 1 1
[ [ 1 ] ]
[]
```

**Test.** Size 3 shows the staircase, size 1 is a single cell, and size 0 gives an empty grid because the outer loop never runs. **Cost.** O(size * size) time, and the output grid itself is the only space (O(1) auxiliary space).

## How to use this file

1. **Set up once.** Create a practice file, for example `practice.js`, and paste this helper at the top. `showGrid` prints a grid as a picture, so you can *see* what your function built. Use `assert` for the self-check lines.

   ```js
   const assert = require('node:assert/strict');

   // Debug helper: print a grid with one line per row.
   function showGrid(grid) {
     for (const row of grid) {
       console.log(row.join(' '));
     }
   }
   ```

2. **Reading the notation.** A grid is written as `[[1, 2, 3], [4, 5, 6]]` (two rows, three columns), and in pictures with rows going down and columns going across. "Row 0" and "column 0" are the first. In `Input:` lines, `grid` is written out in full so you can copy it into a test.
3. **Draw first.** Sketch the example grid with row and column labels, then trace your idea on it. Most index mistakes are visible on paper before they are visible in code.
4. **Use the hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode, never the finished code.
5. **Test the small grids yourself:** empty, one cell, one row, one column, and a non-square grid. Write your own `assert` lines.
6. **Compare with the solution** only after you have a passing version. Each solution is a complete program you can run on its own, with a dry run and its complexity.
7. **What is not here.** Spiral order, rotating a grid and searching a grid for a path belong to later topics (Phase 7 and the graph topics). If you know the tricks, resist them: these problems practise the toolkit those topics build on.
8. **Cost words.** Unless a problem says otherwise, `R` is the number of rows and `C` the number of columns, so the grid has `R * C` cells.

**Difficulty bands.** Problems 1-20 are Beginner (1-10 use one idea directly, 11-20 add small variations and reasoning). Problems 21-30 are Basic (combining ideas and handling edge cases). Problems 31-40 are Intermediate. Problems 41-50 are Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Read One Cell | Beginner | `grid[row][col]`, row first |
| 2 | Count Rows and Columns | Beginner | dimensions and the empty grid |
| 3 | Make a Filled Grid | Beginner | creating separate rows with loops |
| 4 | Row Sums | Beginner | row-major traversal, one result per row |
| 5 | Add Up Every Cell | Beginner | visiting every cell with `for...of` |
| 6 | Draw the Grid as Text | Beginner | turning rows into lines |
| 7 | Pull Out a Column | Beginner | collecting one column |
| 8 | Column Sums | Beginner | column-major traversal |
| 9 | Where Is It? | Beginner | search with early return and an address |
| 10 | The Biggest Cell and Its Address | Beginner | tracking a best value and its position |
| 11 | Fix the Shared Rows | Beginner | repairing the `fill` trap |
| 12 | Main Diagonal Sum | Beginner | one loop, `grid[i][i]` |
| 13 | Anti-Diagonal Sum | Beginner | one loop, `grid[i][n - 1 - i]` |
| 14 | The Richest Row | Beginner | comparing row totals |
| 15 | Is It a Proper Rectangle? | Beginner | detecting jagged rows |
| 16 | Flatten by Hand | Beginner | nested loops into one list |
| 17 | Grid With a Border | Beginner | deciding a cell from its address |
| 18 | Multiplication Table Grid | Beginner | formula from row and column |
| 19 | Build an Identity Matrix | Beginner | diagonal ones, other zeros |
| 20 | Is It an Identity Matrix? | Beginner | checking every cell against a rule |
| 21 | Transpose a Rectangle | Basic | swapping rows and columns |
| 22 | Both Diagonals, Centre Once | Basic | avoiding double counting |
| 23 | Symmetric or Not | Basic | comparing `(r, c)` with `(c, r)` |
| 24 | Copy a Grid | Basic | copying every row |
| 25 | Swap Two Columns | Basic | in-place change across rows |
| 26 | Spot the Shared Rows | Basic | detecting the trap with `===` |
| 27 | Is This Cell Inside? | Basic | the boundary check |
| 28 | Neighbour Total | Basic | directions list with boundary check |
| 29 | Parse a Text Grid | Basic | strings to a grid of characters |
| 30 | Snake Fill | Basic | alternating column direction |
| 31 | Count the Peaks | Intermediate | comparing a cell with its neighbours |
| 32 | Minesweeper Hints | Intermediate | eight neighbours on a text grid |
| 33 | Blur the Image | Intermediate | averaging a block, writing a new grid |
| 34 | Robot on a Walled Grid | Intermediate | simulating moves with bounds and walls |
| 35 | Reshape a List into a Grid | Intermediate | flat index to `(row, col)` |
| 36 | Tic-Tac-Toe Winner | Intermediate | rows, columns and diagonals together |
| 37 | Magic Square Check | Intermediate | many sums that must agree |
| 38 | Toeplitz Matrix | Intermediate | reasoning about diagonals |
| 39 | Zero the Cross | Intermediate | marking first, changing later |
| 40 | Count the Cell Reads | Intermediate | counting operations, scanning vs direct access |
| 41 | Matrix Multiplication | Medium | three nested loops |
| 42 | Collect the Anti-Diagonals | Medium | grouping cells by `row + col` |
| 43 | Valid Mini-Sudoku | Medium | rows, columns and boxes with a `Set` |
| 44 | Game of Life Step | Medium | eight neighbours, a new generation |
| 45 | Connect Four Winner | Medium | four directions and a run length |
| 46 | Count Battleships | Medium | counting by corner cells |
| 47 | Lucky Numbers | Medium | row minimum meets column maximum |
| 48 | Best Block Sum | Medium | sliding a window over a grid |
| 49 | Transpose in Place | Medium | swapping across the diagonal |
| 50 | Sort Each Diagonal | Medium | collect, sort, write back |

## Problems

### Problem 01: Read One Cell

- **Difficulty:** Beginner
- **Concepts:** `grid[row][col]`, row first, zero-based indexes
- **Problem description:** A cinema stores its seat labels in a grid with one inner array per row of seats. Return the label of the seat at the given row and column. Counting starts at 0 for both, and the row always comes first.
- **Input:** `grid`: an array of rows; `row`: the row number; `col`: the column number.
- **Output:** The value stored at that cell.
- **Constraints:** The grid is not empty and the address is always inside it.
- **Example:**

  ```text
  Input:  cellAt([['A', 'B', 'C'], ['D', 'E', 'F']], 1, 2)
  Output: 'F'
  Input:  cellAt([[7]], 0, 0)
  Output: 7
  ```

- **Explanation:** Row 1 is `['D', 'E', 'F']`. Column 2 of that row is `'F'`. The second grid has one row holding one cell, so its only address is `(0, 0)`.
- **Hints:**
  - **Hint 1:** Choose the row first, then choose the cell inside that row.
  - **Hint 2:** `grid[row]` is a whole row, which is an array, so you can index into it again.
  - **Hint 3:** The answer is "the item at position `col` of the row at position `row`". Write the two reads one after the other, row first.
- **Starter code:**

  ```js
  function cellAt(grid, row, col) {
    // TODO: return the value at this row and column
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Count Rows and Columns

- **Difficulty:** Beginner
- **Concepts:** `grid.length`, `grid[0].length`, the empty grid
- **Problem description:** A grid does not store its own dimensions, so you work them out. Return an object with the number of rows and the number of columns. An empty grid (`[]`) has `0` rows and `0` columns. A grid that has rows but empty rows (`[[], []]`) has `2` rows and `0` columns.
- **Input:** `grid`: an array of rows, where every row has the same length.
- **Output:** An object `{ rows, cols }`.
- **Constraints:** `0 <= rows <= 1000`, `0 <= cols <= 1000`. All rows have equal length.
- **Example:**

  ```text
  Input:  gridSize([[1, 2, 3], [4, 5, 6]])
  Output: { rows: 2, cols: 3 }
  Input:  gridSize([])
  Output: { rows: 0, cols: 0 }
  Input:  gridSize([[], []])
  Output: { rows: 2, cols: 0 }
  ```

- **Explanation:** The outer array has two slots, so `rows` is 2, and the first row has three cells, so `cols` is 3. The empty grid has no first row to measure, which is why it needs its own case.
- **Hints:**
  - **Hint 1:** How many slots does the outer array have? How many does one row have?
  - **Hint 2:** The row count is `grid.length`. The column count is the length of any row, for example the first. What goes wrong if there is no first row?
  - **Hint 3:** If the grid has no rows, answer `0` and `0`. Otherwise `rows` is the length of the grid and `cols` is the length of its first row.
- **Starter code:**

  ```js
  function gridSize(grid) {
    // TODO: return { rows, cols }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Make a Filled Grid

- **Difficulty:** Beginner
- **Concepts:** nested loops, creating a new row for every row, `push`
- **Problem description:** Build a grid with the given number of rows and columns in which every cell holds `fillValue`. Each row must be its own array, so that changing one cell never changes another row. Build it with loops and `push`.
- **Input:** `rows`, `cols`: whole numbers; `fillValue`: a number, string or boolean.
- **Output:** A new grid with `rows` rows of `cols` cells.
- **Constraints:** `0 <= rows <= 100`, `0 <= cols <= 100`. With `rows` equal to 0 the result is `[]`. With `cols` equal to 0 the result has `rows` empty rows.
- **Example:**

  ```text
  Input:  makeFilledGrid(2, 3, 0)
  Output: [[0, 0, 0], [0, 0, 0]]
  Input:  makeFilledGrid(1, 2, 'x')
  Output: [['x', 'x']]
  Input:  makeFilledGrid(0, 5, 1)
  Output: []
  ```

- **Explanation:** The outer loop runs `rows` times and creates a fresh row each time. The inner loop adds `cols` copies of the fill value to that row. With zero rows the outer loop never runs.
- **Hints:**
  - **Hint 1:** Start with an empty outer array and add rows to it one at a time.
  - **Hint 2:** Where must the empty row be created: before the outer loop, or inside it? Think about what happens to the second row if it is reused.
  - **Hint 3:** `grid = []`; repeat `rows` times: `newRow = []`, add `fillValue` to it `cols` times, then add `newRow` to `grid`. Return `grid`.
- **Starter code:**

  ```js
  function makeFilledGrid(rows, cols, fillValue) {
    // TODO: build and return the grid with loops and push
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Row Sums

- **Difficulty:** Beginner
- **Concepts:** nested loops, one accumulator per row, building a result array
- **Problem description:** A teacher keeps each student's test scores in one row of a grid. Return an array holding the total of each row, in row order.
- **Input:** `grid`: an array of rows of numbers.
- **Output:** An array with one total per row. The empty grid gives `[]`.
- **Constraints:** `0 <= rows <= 1000`, `0 <= cols <= 1000`. Numbers may be negative.
- **Example:**

  ```text
  Input:  rowSums([[1, 2, 3], [4, 5, 6]])
  Output: [6, 15]
  Input:  rowSums([[5], [-5], [0]])
  Output: [5, -5, 0]
  Input:  rowSums([])
  Output: []
  ```

- **Explanation:** Row 0 adds to `1 + 2 + 3 = 6` and row 1 to `4 + 5 + 6 = 15`. In the second example each row has one cell.
- **Hints:**
  - **Hint 1:** You need one total for each row, not one total for the whole grid.
  - **Hint 2:** Put a loop over the cells of a row inside a loop over the rows, and decide where `total` must be reset to 0.
  - **Hint 3:** `totals = []`; for each row: `total = 0`, add every cell of the row to `total`, then add `total` to `totals`. Return `totals`.
- **Starter code:**

  ```js
  function rowSums(grid) {
    // TODO: return an array with the total of each row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Add Up Every Cell

- **Difficulty:** Beginner
- **Concepts:** visiting every cell, `for...of`, one accumulator
- **Problem description:** Return the total of all the numbers in the grid. You do not need to know where a value is, only to visit each one once, so loop over the values with `for...of` instead of indexes.
- **Input:** `grid`: an array of rows of numbers.
- **Output:** The sum of every cell. An empty grid (or a grid of empty rows) gives `0`.
- **Constraints:** `0 <= rows <= 1000`, `0 <= cols <= 1000`.
- **Example:**

  ```text
  Input:  sumAllCells([[1, 2], [3, 4]])
  Output: 10
  Input:  sumAllCells([[-1, 1]])
  Output: 0
  Input:  sumAllCells([])
  Output: 0
  ```

- **Explanation:** `1 + 2 + 3 + 4 = 10`. In the second example the two cells cancel. The empty grid has no cells to add.
- **Hints:**
  - **Hint 1:** One variable that starts at 0 can collect every value.
  - **Hint 2:** The outer `for...of` gives you a row, and an inner `for...of` over that row gives you the values.
  - **Hint 3:** `total = 0`; for each row: for each value in the row: `total = total + value`. Return `total`.
- **Starter code:**

  ```js
  function sumAllCells(grid) {
    // TODO: return the total of all cells
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Draw the Grid as Text

- **Difficulty:** Beginner
- **Concepts:** rows to lines, `join`, building a string from a grid
- **Problem description:** To see a grid you need a picture of it. Return a single string in which each row is one line: the cells of a row are joined with one space between them, and the lines are joined with `'\n'` (a new line). There is no trailing new line after the last row. This is the idea behind the `showGrid` helper from "How to use this file".
- **Input:** `grid`: an array of rows holding numbers or one-character strings.
- **Output:** One string. The empty grid gives `''`.
- **Constraints:** `0 <= rows <= 100`, `0 <= cols <= 100`.
- **Example:**

  ```text
  Input:  gridToText([[1, 2, 3], [4, 5, 6]])
  Output: '1 2 3\n4 5 6'
  Input:  gridToText([['#', '.'], ['.', '#']])
  Output: '# .\n. #'
  Input:  gridToText([])
  Output: ''
  ```

- **Explanation:** Row 0 becomes the text `1 2 3` and row 1 becomes `4 5 6`. Joined with a new line between them they make `'1 2 3\n4 5 6'`. With no rows there are no lines, so the text is empty.
- **Hints:**
  - **Hint 1:** Solve one row first: how do you turn `[1, 2, 3]` into the text `1 2 3`?
  - **Hint 2:** `row.join(' ')` glues the cells of one row. Collect one such text per row, then join those texts again.
  - **Hint 3:** `lines = []`; for each row: add (the row joined with a space) to `lines`. Return `lines` joined with `'\n'`.
- **Starter code:**

  ```js
  function gridToText(grid) {
    // TODO: return the grid as text, one line per row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Pull Out a Column

- **Difficulty:** Beginner
- **Concepts:** a column is built by reading one cell from every row
- **Problem description:** JavaScript stores rows, not columns, so a column has to be collected. Return an array holding the cell at column `col` from every row, from the top row to the bottom row. Do not change the grid.
- **Input:** `grid`: an array of rows; `col`: a column number.
- **Output:** A new array with one value per row. For an empty grid the result is `[]`.
- **Constraints:** `0 <= rows <= 1000`. When the grid is not empty, `col` is a valid column number.
- **Example:**

  ```text
  Input:  getColumn([[1, 2, 3], [4, 5, 6]], 1)
  Output: [2, 5]
  Input:  getColumn([[7, 8]], 0)
  Output: [7]
  Input:  getColumn([], 0)
  Output: []
  ```

- **Explanation:** Column 1 holds `2` in row 0 and `5` in row 1. The second grid has a single row, so its column has a single value.
- **Hints:**
  - **Hint 1:** Which loop do you need: one over the rows or one over the columns? You already know the column.
  - **Hint 2:** For each row number, read `grid[row][col]` and keep it in a new array.
  - **Hint 3:** `column = []`; for each row from 0 to the last: add the cell at (that row, `col`) to `column`. Return `column`.
- **Starter code:**

  ```js
  function getColumn(grid, col) {
    // TODO: return the values of column col, top to bottom
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Column Sums

- **Difficulty:** Beginner
- **Concepts:** column-major traversal, the outer loop is the column
- **Problem description:** A shop records the daily sales of each product in one row of a grid: columns are days. Return an array with the total of each **column**, so you can see the sales of each day. Put the columns in the outer loop.
- **Input:** `grid`: an array of rows of numbers, all of the same length.
- **Output:** An array with one total per column. An empty grid gives `[]`.
- **Constraints:** `0 <= rows <= 1000`, `0 <= cols <= 1000`.
- **Example:**

  ```text
  Input:  columnSums([[1, 2, 3], [4, 5, 6]])
  Output: [5, 7, 9]
  Input:  columnSums([[5], [6], [7]])
  Output: [18]
  Input:  columnSums([])
  Output: []
  ```

- **Explanation:** Column 0 holds `1` and `4`, which add to `5`. Column 1 gives `2 + 5 = 7` and column 2 gives `3 + 6 = 9`. The second grid has one column holding `5`, `6` and `7`.
- **Hints:**
  - **Hint 1:** You want one answer per column, so the loop that picks the answer's position must be the outer one.
  - **Hint 2:** The number of columns is the length of the first row (check for the empty grid first). The inner loop walks down the rows.
  - **Hint 3:** If there are no rows, return `[]`. Otherwise for each column: `total = 0`, add the cell of every row in that column, then add `total` to the answer.
- **Starter code:**

  ```js
  function columnSums(grid) {
    // TODO: return an array with the total of each column
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Where Is It?

- **Difficulty:** Beginner
- **Concepts:** searching a grid, returning an address, early `return`
- **Problem description:** Find the first cell that holds `target`, scanning row by row and left to right inside each row. Return its address as `[row, col]`. If the value is nowhere in the grid, return `null`. Stop as soon as you find it.
- **Input:** `grid`: an array of rows; `target`: a number or string.
- **Output:** `[row, col]` of the first match in reading order, or `null`.
- **Constraints:** `0 <= rows <= 1000`, `0 <= cols <= 1000`. Compare with `===`.
- **Example:**

  ```text
  Input:  findFirstCell([[1, 2, 3], [4, 5, 2]], 2)
  Output: [0, 1]
  Input:  findFirstCell([[1, 2], [3, 4]], 9)
  Output: null
  ```

- **Explanation:** The value `2` appears twice, at `(0, 1)` and `(1, 2)`. Reading order meets `(0, 1)` first. `9` is not in the second grid, so every cell is checked and the answer is `null`.
- **Hints:**
  - **Hint 1:** You need the row and column numbers, so a plain `for...of` over the values is not enough.
  - **Hint 2:** Use nested index loops. Where should the `return` go so that the search stops at the first match?
  - **Hint 3:** For each row, for each column: if the cell equals `target`, return `[row, col]` immediately. After both loops end, return `null`.
- **Starter code:**

  ```js
  function findFirstCell(grid, target) {
    // TODO: return [row, col] of the first match, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: The Biggest Cell and Its Address

- **Difficulty:** Beginner
- **Concepts:** tracking the best value and where it was seen
- **Problem description:** A weather map stores a temperature in every cell. Return the highest temperature together with its row and column. If the highest value appears more than once, report the first one in reading order (row by row, left to right).
- **Input:** `grid`: a non-empty array of rows of numbers.
- **Output:** An object `{ value, row, col }`.
- **Constraints:** `1 <= rows <= 1000`, `1 <= cols <= 1000`. Numbers may be negative.
- **Example:**

  ```text
  Input:  largestCell([[3, 9, 4], [12, 7, 12]])
  Output: { value: 12, row: 1, col: 0 }
  Input:  largestCell([[-5]])
  Output: { value: -5, row: 0, col: 0 }
  ```

- **Explanation:** `12` is the largest value and appears at `(1, 0)` and `(1, 2)`. The first in reading order is `(1, 0)`. The second grid has one cell, which is the maximum by default.
- **Hints:**
  - **Hint 1:** Start by assuming the first cell is the best so far, and remember its address too.
  - **Hint 2:** Visit every cell. When a cell beats the best, replace the best value **and** its row and column.
  - **Hint 3:** Use a strict "greater than", so that a later equal value does not replace an earlier one. Return the stored value, row and column at the end.
- **Starter code:**

  ```js
  function largestCell(grid) {
    // TODO: return { value, row, col } of the first largest cell
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Shared Rows

- **Difficulty:** Beginner
- **Concepts:** the `fill` trap, one array reachable through many slots, `Array.from`
- **Problem description:** The function below should return a `rows` by `cols` grid of zeros whose rows are independent. It does not: after `grid[0][1] = 5` every row shows the `5`. Fix it so that each row is its own array. You may use loops or `Array.from({ length: rows }, () => ...)`.
- **Input:** `rows`, `cols`: whole numbers.
- **Output:** A new grid of zeros in which changing one cell changes only that cell.
- **Constraints:** `0 <= rows <= 100`, `0 <= cols <= 100`.
- **Example:**

  ```text
  Input:  const grid = makeZeroGrid(2, 2); grid[0][1] = 5;
  Output: grid is [[0, 5], [0, 0]]      (the buggy starter gives [[0, 5], [0, 5]])
  Input:  makeZeroGrid(3, 0)
  Output: [[], [], []]
  ```

- **Explanation:** `Array(cols).fill(0)` runs **once** and builds one row. `fill` then puts that single row into every slot of the outer array, so the "rows" are the same array. The fix is to build a new row for every slot. Filling a row with `0` is safe because numbers are copied.
- **Hints:**
  - **Hint 1:** Test the starter: is `grid[0] === grid[1]`? What does that tell you about the rows?
  - **Hint 2:** The inner `Array(cols).fill(0)` is fine for one row. The problem is that it runs only once. How can you run it once per row?
  - **Hint 3:** Create the outer array with `rows` slots, and for every slot call `Array(cols).fill(0)` again. A recipe passed to `Array.from`, or a loop with `push`, does exactly that.
- **Starter code:**

  ```js
  function makeZeroGrid(rows, cols) {
    // BUG: one row is created and then shared by every slot.
    // TODO: fix it so that every row is a separate array of zeros
    return Array(rows).fill(Array(cols).fill(0));
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Main Diagonal Sum

- **Difficulty:** Beginner
- **Concepts:** one loop, `square[i][i]`
- **Problem description:** In a square grid the **main diagonal** runs from the top-left cell to the bottom-right cell. Return the sum of its cells. Use a single loop; there is no need to look at every cell.
- **Input:** `square`: a grid with `n` rows and `n` columns of numbers.
- **Output:** The sum of the cells `(0, 0)`, `(1, 1)`, ... `(n - 1, n - 1)`. For the empty grid, `0`.
- **Constraints:** `0 <= n <= 1000`. The grid is square.
- **Example:**

  ```text
  Input:  mainDiagonalSum([[1, 2], [3, 5]])
  Output: 6
  Input:  mainDiagonalSum([[2, 0, 7], [0, 5, 0], [1, 0, 9]])
  Output: 16
  Input:  mainDiagonalSum([])
  Output: 0
  ```

- **Explanation:** The first diagonal cells are `1` and `5`, and `1 + 5 = 6`. In the second grid they are `2`, `5` and `9`, which add to `16`.
- **Hints:**
  - **Hint 1:** Write down the addresses of the diagonal cells in a 3-by-3 grid. What do they have in common?
  - **Hint 2:** On the main diagonal the row number equals the column number, so one counter can serve as both.
  - **Hint 3:** `total = 0`; for `i` from 0 to `n - 1`: add the cell at (`i`, `i`). Return `total`.
- **Starter code:**

  ```js
  function mainDiagonalSum(square) {
    // TODO: return the sum of the main diagonal
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Anti-Diagonal Sum

- **Difficulty:** Beginner
- **Concepts:** `square[i][n - 1 - i]`, the other diagonal
- **Problem description:** The **anti-diagonal** runs from the top-right cell to the bottom-left cell. Return the sum of its cells with a single loop. The column number is not `i` any more: work out the pattern.
- **Input:** `square`: a grid with `n` rows and `n` columns of numbers.
- **Output:** The sum of the anti-diagonal cells. For the empty grid, `0`.
- **Constraints:** `0 <= n <= 1000`. The grid is square.
- **Example:**

  ```text
  Input:  antiDiagonalSum([[1, 2], [3, 5]])
  Output: 5
  Input:  antiDiagonalSum([[2, 0, 7], [0, 5, 0], [1, 0, 9]])
  Output: 13
  Input:  antiDiagonalSum([[4]])
  Output: 4
  ```

- **Explanation:** In the 2-by-2 grid the anti-diagonal cells are `2` at `(0, 1)` and `3` at `(1, 0)`, so the sum is `5`. In the 3-by-3 grid they are `7`, `5` and `1`, which add to `13`.
- **Hints:**
  - **Hint 1:** For a 3-by-3 grid list the anti-diagonal addresses: `(0, 2)`, `(1, 1)`, `(2, 0)`. What happens to the column as the row goes up?
  - **Hint 2:** Row plus column is always `n - 1`, so for row `i` the column is `n - 1 - i`.
  - **Hint 3:** `total = 0`; for `i` from 0 to `n - 1`: add the cell at (`i`, `n - 1 - i`). Return `total`.
- **Starter code:**

  ```js
  function antiDiagonalSum(square) {
    // TODO: return the sum of the anti-diagonal
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: The Richest Row

- **Difficulty:** Beginner
- **Concepts:** comparing row totals, tracking the best index
- **Problem description:** Each row of the grid holds the monthly sales of one shop. Return the **row number** of the shop with the highest total. If two rows tie, return the first of them.
- **Input:** `grid`: a non-empty array of non-empty rows of numbers.
- **Output:** The index of the row with the largest sum.
- **Constraints:** `1 <= rows <= 1000`, `1 <= cols <= 1000`. Numbers are not negative.
- **Example:**

  ```text
  Input:  richestRowIndex([[1, 2], [5, 5], [3, 0]])
  Output: 1
  Input:  richestRowIndex([[4, 4], [8, 0]])
  Output: 0
  Input:  richestRowIndex([[7]])
  Output: 0
  ```

- **Explanation:** The totals are `3`, `10` and `3`, so row `1` wins. In the second grid both rows total `8`, and the tie goes to the earlier row, `0`.
- **Hints:**
  - **Hint 1:** First work out the total of one row. Then compare totals.
  - **Hint 2:** Keep two variables: the best total so far and the row number that produced it.
  - **Hint 3:** For each row: compute its total. If the total is strictly greater than the best total, remember this total and this row number. Return the remembered row number.
- **Starter code:**

  ```js
  function richestRowIndex(grid) {
    // TODO: return the index of the row with the largest total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Is It a Proper Rectangle?

- **Difficulty:** Beginner
- **Concepts:** rectangular and jagged grids, comparing row lengths
- **Problem description:** JavaScript allows rows of different lengths (a **jagged** grid), but most grid code assumes every row has the same length. Return `true` if all rows have the same length and `false` otherwise. A grid with no rows counts as rectangular.
- **Input:** `grid`: an array of rows.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= rows <= 1000`. Rows may have length 0.
- **Example:**

  ```text
  Input:  isRectangular([[1, 2], [3, 4]])
  Output: true
  Input:  isRectangular([[1, 2], [3]])
  Output: false
  Input:  isRectangular([])
  Output: true
  ```

- **Explanation:** In the first grid both rows have two cells. In the second, row 1 has one cell, which differs from row 0's two. The empty grid has no rows that could disagree.
- **Hints:**
  - **Hint 1:** What would you compare each row's length with?
  - **Hint 2:** Take the length of the first row as the expected width, and check every other row against it. What if there is no first row?
  - **Hint 3:** If there are no rows, return `true`. Otherwise `width` is the first row's length; if any row's length differs from `width`, return `false`. After the loop return `true`.
- **Starter code:**

  ```js
  function isRectangular(grid) {
    // TODO: return true when every row has the same length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Flatten by Hand

- **Difficulty:** Beginner
- **Concepts:** flattening, row-major order, building one list from many rows
- **Problem description:** Turn a grid into one flat list by reading the cells row by row, left to right, top to bottom. Write the loops yourself; do not use the built-in `flat()` method. The input may be jagged: rows can have different lengths, and some may be empty.
- **Input:** `grid`: an array of rows.
- **Output:** A new array with all the cells in reading order. The input must not change.
- **Constraints:** `0 <= rows <= 1000`; rows may have any length from `0` to `1000`.
- **Example:**

  ```text
  Input:  flattenGrid([[1, 2], [3, 4]])
  Output: [1, 2, 3, 4]
  Input:  flattenGrid([[1], [], [2, 3]])
  Output: [1, 2, 3]
  Input:  flattenGrid([])
  Output: []
  ```

- **Explanation:** Row 0 contributes `1, 2` and row 1 contributes `3, 4`. In the second grid the empty row adds nothing.
- **Hints:**
  - **Hint 1:** You need a result list that starts empty, and a way to visit every cell once, in order.
  - **Hint 2:** Loop over the rows, and inside it loop over the values of that row. Where does each value go?
  - **Hint 3:** `flat = []`; for each row: for each value in the row: add the value to the end of `flat`. Return `flat`.
- **Starter code:**

  ```js
  function flattenGrid(grid) {
    // TODO: return all cells in reading order as one array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Grid With a Border

- **Difficulty:** Beginner
- **Concepts:** deciding a cell from its address, first and last row and column
- **Problem description:** Build a `rows` by `cols` grid in which the cells on the outer edge hold `1` and all the other cells hold `0`. A cell is on the edge when its row is the first or last row, or its column is the first or last column. Each row must be a new array.
- **Input:** `rows`, `cols`: whole numbers.
- **Output:** The new grid. With `rows` equal to 0 the result is `[]`.
- **Constraints:** `0 <= rows <= 100`, `0 <= cols <= 100`.
- **Example:**

  ```text
  Input:  makeBorderGrid(3, 4)
  Output: [[1, 1, 1, 1],
           [1, 0, 0, 1],
           [1, 1, 1, 1]]
  Input:  makeBorderGrid(1, 3)
  Output: [[1, 1, 1]]
  Input:  makeBorderGrid(0, 0)
  Output: []
  ```

- **Explanation:** In the 3-by-4 grid only the two middle cells of row 1 are inside the border. A grid with a single row has no inside: its only row is both the first and the last.
- **Hints:**
  - **Hint 1:** Start with the nested loops of problem 3. What changes is the value you push.
  - **Hint 2:** The last row is `rows - 1` and the last column is `cols - 1`, because counting starts at 0.
  - **Hint 3:** For each cell, the value is `1` if (row is 0) or (row is `rows - 1`) or (col is 0) or (col is `cols - 1`), and `0` otherwise.
- **Starter code:**

  ```js
  function makeBorderGrid(rows, cols) {
    // TODO: return a grid with 1 on the border and 0 inside
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Multiplication Table Grid

- **Difficulty:** Beginner
- **Concepts:** a cell's value computed from both of its indexes
- **Problem description:** You may have printed a multiplication table with nested loops before. Now store it in a grid. Build a `size` by `size` grid where the cell at `(row, col)` holds `(row + 1) * (col + 1)`, so row 0 is the table of 1, row 1 is the table of 2, and so on.
- **Input:** `size`: a whole number.
- **Output:** The grid. For `size` equal to 0 the result is `[]`.
- **Constraints:** `0 <= size <= 100`.
- **Example:**

  ```text
  Input:  makeTimesTable(3)
  Output: [[1, 2, 3],
           [2, 4, 6],
           [3, 6, 9]]
  Input:  makeTimesTable(1)
  Output: [[1]]
  Input:  makeTimesTable(0)
  Output: []
  ```

- **Explanation:** The cell at row 2, column 1 holds `(2 + 1) * (1 + 1) = 6`. The `+ 1` is needed because rows and columns count from 0 while the table starts at 1.
- **Hints:**
  - **Hint 1:** Each row is built from its own row number.
  - **Hint 2:** What do you push for the cell `(row, col)`? Both indexes appear in the formula.
  - **Hint 3:** For each row, make a new array; for each column push `(row + 1) * (col + 1)`; add the row to the grid.
- **Starter code:**

  ```js
  function makeTimesTable(size) {
    // TODO: return the size-by-size multiplication table as a grid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Build an Identity Matrix

- **Difficulty:** Beginner
- **Concepts:** the identity matrix, main diagonal condition `row === col`
- **Problem description:** The **identity matrix** of size `n` is an `n`-by-`n` grid with `1` on the main diagonal and `0` everywhere else. (In maths, multiplying by it changes nothing, like multiplying a number by 1.) Build it, with every row a separate array.
- **Input:** `size`: a whole number.
- **Output:** The identity grid. For `size` equal to 0 the result is `[]`.
- **Constraints:** `0 <= size <= 100`.
- **Example:**

  ```text
  Input:  makeIdentity(3)
  Output: [[1, 0, 0],
           [0, 1, 0],
           [0, 0, 1]]
  Input:  makeIdentity(1)
  Output: [[1]]
  Input:  makeIdentity(0)
  Output: []
  ```

- **Explanation:** Only the cells whose row equals their column, `(0, 0)`, `(1, 1)` and `(2, 2)`, hold `1`.
- **Hints:**
  - **Hint 1:** Which cells lie on the main diagonal? Compare their row and column numbers.
  - **Hint 2:** You can decide each cell while building the row, with an `if` on `row === col`.
  - **Hint 3:** For each row, create a new array; for each column push `1` when `row` equals `col`, otherwise `0`. Add the row to the grid.
- **Starter code:**

  ```js
  function makeIdentity(size) {
    // TODO: return the size-by-size identity matrix
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Is It an Identity Matrix?

- **Difficulty:** Beginner
- **Concepts:** checking every cell against a rule, square test, early `return false`
- **Problem description:** Return `true` only if the grid is square (as many columns in every row as there are rows), holds `1` on every main-diagonal cell and `0` on every other cell. Return `false` as soon as you find a cell that breaks the rule.
- **Input:** `grid`: a non-empty array of rows of numbers.
- **Output:** `true` or `false`.
- **Constraints:** `1 <= rows <= 100`. Rows may have different lengths, which makes the answer `false`.
- **Example:**

  ```text
  Input:  isIdentityMatrix([[1, 0], [0, 1]])
  Output: true
  Input:  isIdentityMatrix([[1, 0], [1, 1]])
  Output: false
  Input:  isIdentityMatrix([[1, 0, 0], [0, 1, 0]])
  Output: false
  ```

- **Explanation:** The second grid has a `1` off the diagonal at `(1, 0)`. The third grid is not square: it has 2 rows but 3 columns.
- **Hints:**
  - **Hint 1:** What is the expected value of a cell, given only its row and column?
  - **Hint 2:** The expected value is `1` when `row === col` and `0` otherwise. Check the row length against the number of rows too.
  - **Hint 3:** For each row: if its length is not the number of rows, return `false`. For each cell: if it differs from the expected value, return `false`. If nothing failed, return `true`.
- **Starter code:**

  ```js
  function isIdentityMatrix(grid) {
    // TODO: return true only for a square grid with ones on the diagonal and zeros elsewhere
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Transpose a Rectangle

- **Difficulty:** Basic
- **Concepts:** transpose, swapping dimensions, building a new grid
- **Problem description:** Return the transpose of a grid: a new grid in which the cell at `(row, col)` of the original sits at `(col, row)`. Rows become columns. A grid with `R` rows and `C` columns becomes a grid with `C` rows and `R` columns. The original must not change, and the new rows must be separate arrays.
- **Input:** `grid`: a rectangular array of rows (all rows have the same length).
- **Output:** The transposed grid. A grid with no rows, or with rows that have no cells, gives `[]`.
- **Constraints:** `0 <= rows <= 100`, `0 <= cols <= 100`.
- **Example:**

  ```text
  Input:  transposeGrid([[1, 2, 3], [4, 5, 6]])
  Output: [[1, 4], [2, 5], [3, 6]]
  Input:  transposeGrid([[1, 2, 3]])
  Output: [[1], [2], [3]]
  Input:  transposeGrid([])
  Output: []
  ```

- **Explanation:** Column 0 of the original (`1`, `4`) becomes row 0 of the result. The 2-by-3 grid turns into a 3-by-2 grid. A single row turns into a single column.
- **Hints:**
  - **Hint 1:** How many rows will the answer have, and how many cells in each of them?
  - **Hint 2:** Each row of the answer is one column of the original, so the outer loop runs over the original's columns. Check for the empty grid first.
  - **Hint 3:** If there are no rows, return `[]`. For each column of the original: make a new row, add the cell of every original row in that column, and add the new row to the answer.
- **Starter code:**

  ```js
  function transposeGrid(grid) {
    // TODO: return the transpose as a new grid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Both Diagonals, Centre Once

- **Difficulty:** Basic
- **Concepts:** main and anti-diagonal together, avoiding double counting
- **Problem description:** Return the sum of all cells that lie on the main diagonal **or** the anti-diagonal of a square grid. In a grid with an odd number of rows the two diagonals cross at the centre cell, and that cell must be added **once**, not twice.
- **Input:** `square`: a grid with `n` rows and `n` columns of numbers.
- **Output:** The sum of the cells on either diagonal. For the empty grid, `0`.
- **Constraints:** `0 <= n <= 1000`. The grid is square.
- **Example:**

  ```text
  Input:  bothDiagonalsSum([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: 25
  Input:  bothDiagonalsSum([[1, 2], [3, 4]])
  Output: 10
  Input:  bothDiagonalsSum([[5]])
  Output: 5
  ```

- **Explanation:** In the 3-by-3 grid the diagonal cells are `1`, `5`, `9` and `3`, `5`, `7`. The `5` in the middle is shared, so the total is `1 + 5 + 9 + 3 + 7 = 25`. In the 2-by-2 grid the diagonals do not meet: `1 + 4 + 2 + 3 = 10`.
- **Hints:**
  - **Hint 1:** Run one loop and read both diagonal cells of row `i`. When do the two cells turn out to be the very same cell?
  - **Hint 2:** The two diagonal columns of row `i` are `i` and `n - 1 - i`. They are equal only for the middle row of an odd-sized grid.
  - **Hint 3:** For each `i`: add the cell at (`i`, `i`). Then add the cell at (`i`, `n - 1 - i`) only if that column differs from `i`.
- **Starter code:**

  ```js
  function bothDiagonalsSum(square) {
    // TODO: return the sum of both diagonals, counting a shared centre once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Symmetric or Not

- **Difficulty:** Basic
- **Concepts:** symmetric matrix, comparing `(row, col)` with `(col, row)`, checking squareness first
- **Problem description:** A grid is **symmetric** when it is square and every cell equals its mirror image across the main diagonal: `grid[row][col] === grid[col][row]` for every address. Equivalently, it equals its own transpose. Return `true` for a symmetric grid and `false` otherwise (including any grid that is not square). The empty grid counts as symmetric.
- **Input:** `grid`: an array of rows of numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= rows <= 100`. Rows may differ in length, which makes the answer `false`.
- **Example:**

  ```text
  Input:  isSymmetricMatrix([[1, 2, 3], [2, 5, 4], [3, 4, 9]])
  Output: true
  Input:  isSymmetricMatrix([[1, 2], [3, 1]])
  Output: false
  Input:  isSymmetricMatrix([[1, 2, 3], [2, 5, 4]])
  Output: false
  ```

- **Explanation:** In the first grid, `2` at `(0, 1)` matches `2` at `(1, 0)`, `3` at `(0, 2)` matches `3` at `(2, 0)`, and `4` at `(1, 2)` matches `4` at `(2, 1)`. In the second grid `2` and `3` disagree. The third grid has 2 rows and 3 columns, so it is not square.
- **Hints:**
  - **Hint 1:** Which grids can never be symmetric, whatever their values?
  - **Hint 2:** Verify that the grid is square **before** reading `grid[col][row]`, which might not exist. Each pair of mirror cells needs checking only once.
  - **Hint 3:** First check that every row has length equal to the number of rows. Then for each `row`, for each `col` greater than `row`: if `grid[row][col]` differs from `grid[col][row]`, return `false`. Otherwise return `true`.
- **Starter code:**

  ```js
  function isSymmetricMatrix(grid) {
    // TODO: return true when the grid is square and equals its own transpose
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Copy a Grid

- **Difficulty:** Basic
- **Concepts:** copying every row, `slice`, shared rows
- **Problem description:** Return a copy of a grid that shares nothing with the original: after the copy, changing any cell of one grid must never change the other. Remember that `grid.slice()` alone copies only the outer array and reuses the same row arrays, so you must copy each row too.
- **Input:** `grid`: an array of rows of numbers or strings.
- **Output:** A new grid with the same values, whose rows are all new arrays.
- **Constraints:** `0 <= rows <= 1000`, `0 <= cols <= 1000`.
- **Example:**

  ```text
  Input:  const original = [[1, 2], [3, 4]];
          const copy = copyGrid(original);
          copy[0][0] = 99;
  Output: original is still [[1, 2], [3, 4]]; copy is [[99, 2], [3, 4]]
  Input:  copyGrid([])
  Output: []
  ```

- **Explanation:** Because every row of `copy` is a new array, writing `99` into `copy[0]` cannot reach `original[0]`. With `grid.slice()` both grids would share row 0 and `original` would change too.
- **Hints:**
  - **Hint 1:** How many arrays make up a grid with 2 rows? Which of them must be duplicated?
  - **Hint 2:** `row.slice()` copies one row of simple values. Do it once for every row.
  - **Hint 3:** `result = []`; for each row: add a copy of the row (made with `slice`) to `result`. Return `result`.
- **Starter code:**

  ```js
  function copyGrid(grid) {
    // TODO: return a copy that shares no row with the original
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Swap Two Columns

- **Difficulty:** Basic
- **Concepts:** changing a grid in place, a spare variable, one swap per row
- **Problem description:** Swap the values of column `colA` and column `colB` **inside the grid you are given**, row by row. The function changes the grid and returns nothing. (Swapping two *rows* needs only one swap, because rows are separate arrays you can reorder. A column is spread across every row, so each row needs its own swap.)
- **Input:** `grid`: a rectangular array of rows; `colA`, `colB`: valid column numbers (they may be equal).
- **Output:** Nothing returned. The grid itself is changed.
- **Constraints:** `0 <= rows <= 1000`, `1 <= cols <= 1000`.
- **Example:**

  ```text
  Input:  const grid = [[1, 2, 3], [4, 5, 6]];
          swapColumns(grid, 0, 2);
  Output: grid is now [[3, 2, 1], [6, 5, 4]]
  Input:  const same = [[1, 2], [3, 4]];
          swapColumns(same, 1, 1);
  Output: same is still [[1, 2], [3, 4]]
  ```

- **Explanation:** In each row the values at the two columns trade places. Swapping a column with itself changes nothing.
- **Hints:**
  - **Hint 1:** Think about swapping two variables first: you need a third place to hold one value.
  - **Hint 2:** Do the swap once for every row, using that row's two cells.
  - **Hint 3:** For each row: `spare = row's cell at colA`; set that cell to the cell at `colB`; set the cell at `colB` to `spare`.
- **Starter code:**

  ```js
  function swapColumns(grid, colA, colB) {
    // TODO: swap the two columns inside the grid, row by row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Spot the Shared Rows

- **Difficulty:** Basic
- **Concepts:** identity versus equal contents, `===` on arrays, detecting the `fill` trap
- **Problem description:** A buggy grid builder may put the **very same array** into several row slots, so a change to one row shows in the others. Return `true` if any two rows of the grid are the same array object, and `false` if every row is its own array. Two rows that merely hold equal values but are different arrays do **not** count.
- **Input:** `grid`: an array of rows (arrays).
- **Output:** `true` or `false`.
- **Constraints:** `0 <= rows <= 1000`. Compare rows with `===`, which asks "the very same array?".
- **Example:**

  ```text
  Input:  const row = [0, 0]; hasSharedRows([row, row])
  Output: true
  Input:  hasSharedRows([[0, 0], [0, 0]])
  Output: false      (equal contents, but two separate arrays)
  Input:  hasSharedRows([])
  Output: false
  ```

- **Explanation:** In the first call both slots hold the same ticket. In the second call the two literals are written separately, so they are different arrays even though they look alike.
- **Hints:**
  - **Hint 1:** What does `===` compare when its two sides are arrays?
  - **Hint 2:** Compare every row with every row after it. The rows to compare do not have to be neighbours.
  - **Hint 3:** For each row index `first`, for each `second` greater than `first`: if the two rows are strictly equal, return `true`. After all pairs, return `false`.
- **Starter code:**

  ```js
  function hasSharedRows(grid) {
    // TODO: return true when two rows are the same array object
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Is This Cell Inside?

- **Difficulty:** Basic
- **Concepts:** the boundary check, four comparisons, short-circuit `&&`
- **Problem description:** Return `true` if `(row, col)` is a real cell of the grid and `false` if it lies outside (negative, or past the last row or column). This small function is the guard that protects every neighbour calculation. The grid is rectangular, and an empty grid has no cells at all.
- **Input:** `grid`: a rectangular array of rows; `row`, `col`: whole numbers (possibly negative or too large).
- **Output:** `true` or `false`.
- **Constraints:** `0 <= rows <= 1000`. Never throw an error, even for the empty grid.
- **Example:**

  ```text
  Input:  isInsideGrid([[1, 2, 3], [4, 5, 6]], 1, 2)
  Output: true
  Input:  isInsideGrid([[1, 2, 3], [4, 5, 6]], 2, 0)
  Output: false
  Input:  isInsideGrid([[1, 2, 3], [4, 5, 6]], 0, -1)
  Output: false
  Input:  isInsideGrid([], 0, 0)
  Output: false
  ```

- **Explanation:** The grid has rows 0 and 1 and columns 0 to 2. Address `(1, 2)` is the bottom-right cell. Row 2 does not exist, column -1 does not exist, and an empty grid contains no address at all.
- **Hints:**
  - **Hint 1:** List the four ways an address can be outside.
  - **Hint 2:** The row must be at least 0 and less than the number of rows. The column needs the same two checks against the number of columns.
  - **Hint 3:** The address is inside when the row is at least 0 and below the number of rows, and the column is at least 0 and below the number of columns. Join the four tests with "and", and put the two row tests first: if they fail, `&&` stops before `grid[0]` is read, which does not exist in an empty grid.
- **Starter code:**

  ```js
  function isInsideGrid(grid, row, col) {
    // TODO: return true only when (row, col) is a cell of the grid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Neighbour Total

- **Difficulty:** Basic
- **Concepts:** directions list, neighbours that may not exist, boundary check
- **Problem description:** The **neighbours** of a cell are the cells directly above, below, left and right of it. Return the sum of the values of the neighbours that exist. A cell on the edge has fewer neighbours, and a corner has two. The cell's own value is not included.
- **Input:** `grid`: a non-empty rectangular grid of numbers; `row`, `col`: a valid address in it.
- **Output:** The sum of the existing up, down, left and right neighbours.
- **Constraints:** `1 <= rows <= 100`, `1 <= cols <= 100`.
- **Example:**

  ```text
  Input:  neighbourTotal([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1, 1)
  Output: 20
  Input:  neighbourTotal([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0, 0)
  Output: 6
  Input:  neighbourTotal([[5]], 0, 0)
  Output: 0
  ```

- **Explanation:** The centre `5` has neighbours `2`, `8`, `4` and `6`, which add to `20`. The corner `1` has only the neighbours `2` (right) and `4` (below), so the total is `6`. A single cell has no neighbours.
- **Hints:**
  - **Hint 1:** Write the address of the cell above, below, left and right of `(row, col)` using plus and minus one.
  - **Hint 2:** Keep the four steps in a list such as `[[-1, 0], [1, 0], [0, -1], [0, 1]]`, and use one loop. Check each candidate address before reading it.
  - **Hint 3:** `total = 0`; for each pair of steps: `nextRow = row + rowStep`, `nextCol = col + colStep`; if that address is inside the grid, add the value there to `total`. Return `total`.
- **Starter code:**

  ```js
  function neighbourTotal(grid, row, col) {
    // TODO: return the sum of the up, down, left and right neighbours that exist
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Parse a Text Grid

- **Difficulty:** Basic
- **Concepts:** grid from strings, `split('')`, characters as cells
- **Problem description:** Puzzles such as mazes and boards often come as a list of strings, one string per row. A string cannot be changed in place, so turn the text into a real grid: an array of rows, where each row is an array of single characters. The input must not be changed.
- **Input:** `lines`: an array of strings, all of the same length.
- **Output:** A new grid of one-character strings with one row per line.
- **Constraints:** `0 <= lines <= 100`; each line has `0` to `100` characters.
- **Example:**

  ```text
  Input:  parseTextGrid(['#.#', '...'])
  Output: [['#', '.', '#'], ['.', '.', '.']]
  Input:  parseTextGrid(['ab'])
  Output: [['a', 'b']]
  Input:  parseTextGrid([])
  Output: []
  ```

- **Explanation:** Each string is cut into its characters, and every list of characters becomes one row. With no lines there are no rows.
- **Hints:**
  - **Hint 1:** A string is already a row of characters; what you need is a row you can change.
  - **Hint 2:** `line.split('')` cuts a string into an array of its characters.
  - **Hint 3:** `grid = []`; for each line: add the array of that line's characters to `grid`. Return `grid`.
- **Starter code:**

  ```js
  function parseTextGrid(lines) {
    // TODO: turn each line into an array of characters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Snake Fill

- **Difficulty:** Basic
- **Concepts:** building a grid from a formula, alternating direction by row
- **Problem description:** Fill a grid with the numbers `1`, `2`, `3`, ... in a snake pattern. Row 0 runs left to right, row 1 runs right to left, row 2 runs left to right again, and so on, like the squares on a board game track. The numbers continue from one row to the next.
- **Input:** `rows`, `cols`: whole numbers.
- **Output:** The new grid. For `rows` equal to 0 the result is `[]`.
- **Constraints:** `0 <= rows <= 100`, `0 <= cols <= 100`.
- **Example:**

  ```text
  Input:  makeSnakeGrid(3, 4)
  Output: [[1,  2,  3,  4],
           [8,  7,  6,  5],
           [9, 10, 11, 12]]
  Input:  makeSnakeGrid(2, 2)
  Output: [[1, 2], [4, 3]]
  Input:  makeSnakeGrid(0, 5)
  Output: []
  ```

- **Explanation:** Row 0 holds `1` to `4`. Row 1 holds `5` to `8`, but written right to left. Row 2 holds `9` to `12` left to right again.
- **Hints:**
  - **Hint 1:** Row `r` always holds the numbers `r * cols + 1` up to `r * cols + cols`. Only the order inside the row changes.
  - **Hint 2:** An even row counts up across the columns. An odd row gives its first cell the largest number of the row. Test `row % 2`.
  - **Hint 3:** Build each row as a new array. In an even row the value at column `col` is the row's first number plus `col`. In an odd row it is the row's last number minus `col`. The row's first number is `row * cols + 1` and its last is `row * cols + cols`.
- **Starter code:**

  ```js
  function makeSnakeGrid(rows, cols) {
    // TODO: return the grid filled 1, 2, 3, ... in snake order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Count the Peaks

- **Difficulty:** Intermediate
- **Concepts:** comparing a cell with all of its neighbours, boundary check, strict comparison
- **Problem description:** A terrain map stores a height in every cell. A **peak** is a cell whose height is strictly greater than the height of every neighbour it has (up, down, left and right; neighbours outside the grid do not exist, so they cannot stop a cell from being a peak). Return how many peaks the grid has. A cell with no neighbours at all (a 1-by-1 grid) is a peak.
- **Input:** `grid`: a rectangular array of rows of numbers.
- **Output:** The number of peaks.
- **Constraints:** `0 <= rows <= 100`, `0 <= cols <= 100`.
- **Example:**

  ```text
  Input:  countPeaks([[1, 2, 1], [2, 9, 2], [1, 2, 1]])
  Output: 1
  Input:  countPeaks([[5, 1], [1, 5]])
  Output: 2
  Input:  countPeaks([[3, 3]])
  Output: 0
  ```

- **Explanation:** In the first grid only the `9` is higher than all its four neighbours. In the second, both `5`s beat their two neighbours `1`. In the third, `3` is equal to its neighbour, not greater, so neither cell is a peak.
- **Hints:**
  - **Hint 1:** Decide for each cell separately, then count the cells that pass.
  - **Hint 2:** A cell stops being a peak as soon as one existing neighbour is greater than or equal to it. Check each neighbour's address before reading it.
  - **Hint 3:** For each cell assume `isPeak = true`. For each of the four directions: if the neighbour is inside the grid and its value is `>=` the cell's value, set `isPeak = false`. After the four directions, count the cell if `isPeak` is still true.
- **Starter code:**

  ```js
  function countPeaks(grid) {
    // TODO: return the number of cells strictly higher than all their neighbours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Minesweeper Hints

- **Difficulty:** Intermediate
- **Concepts:** eight neighbours, a grid kept as strings, counting with boundary checks
- **Problem description:** A Minesweeper board is given as strings: `'*'` is a mine and `'.'` is an empty square. Return a new board of strings of the same shape in which every mine stays `'*'` and every empty square shows how many mines touch it, counting all **eight** neighbours (including the diagonals). The digit for no neighbouring mine is `'0'`.
- **Input:** `lines`: an array of equal-length strings made of `'*'` and `'.'`.
- **Output:** An array of strings of the same shape.
- **Constraints:** `0 <= lines <= 50`; each line has `0` to `50` characters.
- **Example:**

  ```text
  Input:  mineHints(['*..', '...', '..*'])
  Output: ['*10', '121', '01*']
  Input:  mineHints(['.'])
  Output: ['0']
  Input:  mineHints([])
  Output: []
  ```

- **Explanation:** The centre square touches two mines (top-left and bottom-right), so it shows `2`. The top-right square touches no mine, so it shows `0`.
- **Hints:**
  - **Hint 1:** You can read `lines[row][col]` directly; you only need to build the answer, so no parsing is required.
  - **Hint 2:** Write the eight steps (rows -1, 0, 1 combined with columns -1, 0, 1, except `0, 0`) in a list, and check each address before reading it.
  - **Hint 3:** For each square: count the neighbours that exist and hold `'*'`. If the square itself is `'*'`, add `'*'` to the new line; otherwise add the count as text. Collect one new line per row.
- **Starter code:**

  ```js
  function mineHints(lines) {
    // TODO: return the board with mine counts in place of '.'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Blur the Image

- **Difficulty:** Intermediate
- **Concepts:** averaging a block of neighbours, reading the old grid while writing a new one
- **Problem description:** A grayscale picture is a grid of brightness numbers. To blur it, replace every cell by the **average of the up to nine cells in the 3-by-3 block centred on it** (the cell itself and its eight neighbours, using only the ones that exist), rounded **down** to a whole number. Return a new grid. Every average must use the **original** values, so you must not write results into the grid you are reading.
- **Input:** `grid`: a rectangular array of rows of whole numbers.
- **Output:** A new grid of the same shape.
- **Constraints:** `0 <= rows <= 100`, `0 <= cols <= 100`. Values are not negative.
- **Example:**

  ```text
  Input:  blurGrid([[0, 0, 0], [0, 9, 0], [0, 0, 0]])
  Output: [[2, 1, 2], [1, 1, 1], [2, 1, 2]]
  Input:  blurGrid([[10]])
  Output: [[10]]
  ```

- **Explanation:** The centre's block has all nine cells, which add to `9`, so its average is `1`. The top-left corner's block has only four cells (`0, 0, 0, 9`): `9 / 4 = 2.25`, which rounds down to `2`. The top edge's block has six cells: `9 / 6 = 1.5`, rounded down to `1`.
- **Hints:**
  - **Hint 1:** For one cell, which addresses form its block? Which of them are inside the grid?
  - **Hint 2:** Count how many block cells exist as well as adding them up: corners and edges have fewer than nine. `Math.floor` rounds down.
  - **Hint 3:** For each cell: `sum = 0`, `count = 0`; for each row from `row - 1` to `row + 1` and each column from `col - 1` to `col + 1`: if the address is inside, add its value to `sum` and add 1 to `count`. Put `Math.floor(sum / count)` into the new grid.
- **Starter code:**

  ```js
  function blurGrid(grid) {
    // TODO: return a new grid in which each cell is the rounded-down average of its 3-by-3 block
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Robot on a Walled Grid

- **Difficulty:** Intermediate
- **Concepts:** simulating moves, boundary check plus a wall check, a grid kept as strings
- **Problem description:** A map is given as strings. `'S'` marks the robot's start, `'.'` is open floor and `'#'` is a wall. The robot reads a string of commands: `'U'` (up), `'D'` (down), `'L'` (left) and `'R'` (right), one step each. A step is skipped, and the robot stays where it is, if it would leave the map or walk into a wall. Return the robot's final position as `[row, col]`.
- **Input:** `lines`: an array of equal-length strings containing exactly one `'S'`; `commands`: a string of the letters `U`, `D`, `L`, `R`.
- **Output:** `[row, col]`.
- **Constraints:** `1 <= lines <= 50`; each line has `1` to `50` characters; `0 <= commands.length <= 1000`.
- **Example:**

  ```text
  Input:  walkRobot(['S..', '.#.', '...'], 'DDRR')
  Output: [2, 2]
  Input:  walkRobot(['S..', '.#.', '...'], 'RRR')
  Output: [0, 2]
  Input:  walkRobot(['S..', '.#.', '...'], 'DR')
  Output: [1, 0]
  ```

- **Explanation:** In the first example the robot goes down twice and right twice. In the second, the third `R` would leave the map, so it is skipped. In the third, after going down to `(1, 0)` the move right would enter the wall at `(1, 1)`, so the robot stays.
- **Hints:**
  - **Hint 1:** First find the start. Then handle one command at a time.
  - **Hint 2:** Store the four moves in an object that maps each letter to its `[rowStep, colStep]`. Work out the target address before moving.
  - **Hint 3:** Find `'S'` by scanning the rows and columns. For each command: compute `nextRow`, `nextCol`. If that address is inside the map and not `'#'`, move there; otherwise do nothing. Return the final row and column.
- **Starter code:**

  ```js
  function walkRobot(lines, commands) {
    // TODO: return the robot's final [row, col]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Reshape a List into a Grid

- **Difficulty:** Intermediate
- **Concepts:** flat index to `(row, col)`, `row * cols + col`, checking sizes
- **Problem description:** Sometimes data arrives as one long list that really describes a grid, such as the pixels of an image. Rebuild the grid with the given number of rows and columns by filling it in reading order: the first `cols` values form row 0, the next `cols` values form row 1, and so on. If the list does not have exactly `rows * cols` values, return `null`. Use the index formula, not `slice`.
- **Input:** `values`: an array; `rows`, `cols`: whole numbers.
- **Output:** The new grid, or `null` when the sizes do not match.
- **Constraints:** `0 <= rows <= 100`, `0 <= cols <= 100`, `0 <= values.length <= 10000`.
- **Example:**

  ```text
  Input:  reshapeList([1, 2, 3, 4, 5, 6], 2, 3)
  Output: [[1, 2, 3], [4, 5, 6]]
  Input:  reshapeList([1, 2, 3, 4, 5, 6], 3, 2)
  Output: [[1, 2], [3, 4], [5, 6]]
  Input:  reshapeList([1, 2, 3], 2, 2)
  Output: null
  ```

- **Explanation:** The same six values fit a 2-by-3 grid and a 3-by-2 grid. Three values cannot fill four cells, so the third call returns `null`.
- **Hints:**
  - **Hint 1:** Compare the length of the list with the number of cells first.
  - **Hint 2:** In reading order the cell `(row, col)` is the value at position `row * cols + col`. Check with the 2-by-3 example: `(1, 0)` is position `3`.
  - **Hint 3:** If `values.length` is not `rows * cols`, return `null`. Otherwise build each row from a new array by pushing `values[row * cols + col]` for every column.
- **Starter code:**

  ```js
  function reshapeList(values, rows, cols) {
    // TODO: return a rows-by-cols grid in reading order, or null if the sizes do not match
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Tic-Tac-Toe Winner

- **Difficulty:** Intermediate
- **Concepts:** rows, columns and both diagonals together, a line of equal symbols
- **Problem description:** A square board holds `'X'`, `'O'` or `'.'` (empty). A player wins by owning every cell of a whole row, a whole column, or one of the two diagonals. Return `'X'` or `'O'` for the winner, or `null` if nobody has a complete line. A line of `'.'` is not a win. The board may be any size `n` by `n`, and it never has two winners.
- **Input:** `board`: a non-empty square grid of the strings `'X'`, `'O'` and `'.'`.
- **Output:** `'X'`, `'O'` or `null`.
- **Constraints:** `1 <= n <= 10`.
- **Example:**

  ```text
  Input:  ticTacToeWinner([['X', 'X', 'X'], ['O', 'O', '.'], ['.', '.', '.']])
  Output: 'X'
  Input:  ticTacToeWinner([['O', 'X', '.'], ['O', 'X', '.'], ['O', '.', 'X']])
  Output: 'O'
  Input:  ticTacToeWinner([['X', 'O', '.'], ['O', 'X', '.'], ['.', '.', 'X']])
  Output: 'X'
  Input:  ticTacToeWinner([['X', 'O'], ['O', 'X']])
  Output: 'X'
  Input:  ticTacToeWinner([['X', 'O'], ['.', 'O']])
  Output: 'O'
  ```

- **Explanation:** The first board has a full top row of `'X'`. The second has a full first column of `'O'`. In the third, the main diagonal is all `'X'`. The fourth is a 2-by-2 board whose main diagonal is `'X'`, and in the fifth the whole second column is `'O'`.
- **Hints:**
  - **Hint 1:** Which groups of `n` cells can make a winning line? Count them: rows, columns and two diagonals.
  - **Hint 2:** A helper idea helps: collect each group of cells as a small array, then ask of each array "are all of these the same symbol, and is it not `'.'`?".
  - **Hint 3:** Build a list of lines: every row; for each column an array of that column's cells; the main diagonal `board[i][i]`; the anti-diagonal `board[i][n - 1 - i]`. For each line: take its first cell; if it is not `'.'` and every cell equals it, return that symbol. After all lines, return `null`.
- **Starter code:**

  ```js
  function ticTacToeWinner(board) {
    // TODO: return 'X', 'O' or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Magic Square Check

- **Difficulty:** Intermediate
- **Concepts:** many sums that must agree, rows, columns and diagonals, squareness
- **Problem description:** In this puzzle a grid is a **magic square** when it is square and every row, every column and both diagonals add up to the **same total**. (The classic puzzle also demands the numbers `1` to `n * n`; here we check only the equal sums.) Return `true` or `false`.
- **Input:** `grid`: a non-empty array of rows of numbers; rows may have different lengths, which makes the answer `false`.
- **Output:** `true` or `false`.
- **Constraints:** `1 <= rows <= 50`.
- **Example:**

  ```text
  Input:  isMagicSquare([[2, 7, 6], [9, 5, 1], [4, 3, 8]])
  Output: true
  Input:  isMagicSquare([[1, 2], [3, 4]])
  Output: false
  Input:  isMagicSquare([[5]])
  Output: true
  ```

- **Explanation:** In the first grid every row, column and both diagonals add up to `15`. In the second grid the first row adds to `3` but the second adds to `7`.
- **Hints:**
  - **Hint 1:** What total should everything match? Use one of the sums as the target.
  - **Hint 2:** Check squareness first. Then compare the target with every row sum, every column sum and the two diagonal sums. Return `false` at the first difference.
  - **Hint 3:** If any row is not as long as the grid is tall, return `false`. `target` is the sum of row 0. Compute each row's total, each column's total, the main diagonal's and the anti-diagonal's; if any total is not `target`, return `false`. Otherwise return `true`.
- **Starter code:**

  ```js
  function isMagicSquare(grid) {
    // TODO: return true when all rows, columns and both diagonals share one total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Toeplitz Matrix

- **Difficulty:** Intermediate
- **Concepts:** reasoning about diagonals, comparing a cell with its up-left neighbour
- **Problem description:** A grid is a **Toeplitz matrix** when every diagonal that runs from top-left to bottom-right holds one single value. That sounds like many diagonals to track, but there is a shortcut: the condition holds exactly when every cell equals the cell diagonally up and to its left. Return `true` or `false`. The grid does not have to be square.
- **Input:** `grid`: a rectangular array of rows of numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= rows <= 100`, `0 <= cols <= 100`.
- **Example:**

  ```text
  Input:  isToeplitz([[1, 2, 3], [4, 1, 2], [5, 4, 1]])
  Output: true
  Input:  isToeplitz([[1, 2], [2, 2]])
  Output: false
  Input:  isToeplitz([[1, 2, 3, 4], [5, 1, 2, 3]])
  Output: true
  ```

- **Explanation:** In the first grid, the diagonal `1, 1, 1` is constant, so is `2, 2`, and so are `4, 4`, and the single cells need no comparison. In the second, the cell `(1, 1)` holds `2` but the cell up-left of it, `(0, 0)`, holds `1`.
- **Hints:**
  - **Hint 1:** If every cell equals the one before it on its diagonal, what does that say about the whole diagonal?
  - **Hint 2:** The cell before `(row, col)` on its diagonal is `(row - 1, col - 1)`. Cells in row 0 or column 0 have no such cell.
  - **Hint 3:** For each row from 1 and each column from 1: if `grid[row][col]` differs from `grid[row - 1][col - 1]`, return `false`. After all comparisons return `true`.
- **Starter code:**

  ```js
  function isToeplitz(grid) {
    // TODO: return true when every top-left to bottom-right diagonal is constant
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Zero the Cross

- **Difficulty:** Intermediate
- **Concepts:** marking first and changing later, flag arrays, reading the old grid
- **Problem description:** Return a new grid in which, for every `0` in the original grid, its **whole row and whole column** are set to `0`. Only the zeros of the **original** grid count: zeros created by the process must not cause further zeroing. Do not change the input.
- **Input:** `grid`: a rectangular array of rows of numbers.
- **Output:** A new grid of the same shape.
- **Constraints:** `0 <= rows <= 100`, `0 <= cols <= 100`.
- **Example:**

  ```text
  Input:  zeroTheCross([[1, 2, 3], [4, 0, 6], [7, 8, 9]])
  Output: [[1, 0, 3], [0, 0, 0], [7, 0, 9]]
  Input:  zeroTheCross([[0, 1], [2, 3]])
  Output: [[0, 0], [0, 3]]
  Input:  zeroTheCross([[1, 2], [3, 4]])
  Output: [[1, 2], [3, 4]]
  ```

- **Explanation:** The only zero of the first grid is at `(1, 1)`, so row 1 and column 1 become zero. In the second grid the zero at `(0, 0)` clears row 0 and column 0, leaving only the `3`.
- **Hints:**
  - **Hint 1:** If you zeroed cells while scanning, how would you tell an original zero from a new one?
  - **Hint 2:** Do two passes. The first pass only records which rows and which columns contain a zero. The second pass builds the answer.
  - **Hint 3:** Make `rowHasZero` (one `false` per row) and `colHasZero` (one `false` per column). Pass 1: for every cell equal to `0`, set both flags for its row and column to `true`. Pass 2: build a new grid where a cell is `0` if its row flag or its column flag is `true`, and the original value otherwise.
- **Starter code:**

  ```js
  function zeroTheCross(grid) {
    // TODO: return a new grid with the rows and columns of original zeros cleared
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Count the Cell Reads

- **Difficulty:** Intermediate
- **Concepts:** counting operations, scanning every cell versus direct addressing
- **Problem description:** There are two ways to add up the main diagonal of a square grid. The **scan** visits every cell with a double loop and adds the cell only when `row === col`. The **direct** way uses a single loop over `i` and reads `square[i][i]`. Write a function that computes the diagonal sum **both** ways, counts how many times each loop body ran, and returns the sum together with the two counts. The two sums must agree.
- **Input:** `square`: a square grid of numbers (`n` rows, `n` columns).
- **Output:** An object `{ sum, scanSteps, directSteps }`, where `scanSteps` is the number of times the scan's inner loop body ran and `directSteps` is the number of times the direct loop's body ran.
- **Constraints:** `0 <= n <= 200`.
- **Example:**

  ```text
  Input:  countDiagonalSteps([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: { sum: 15, scanSteps: 9, directSteps: 3 }
  Input:  countDiagonalSteps([[4]])
  Output: { sum: 4, scanSteps: 1, directSteps: 1 }
  Input:  countDiagonalSteps([])
  Output: { sum: 0, scanSteps: 0, directSteps: 0 }
  ```

- **Explanation:** For `n = 3` the scan runs its inner body `3 * 3 = 9` times and the direct loop runs `3` times. Both find `1 + 5 + 9 = 15`. The scan's work grows like `n * n`, the direct loop's like `n`.
- **Hints:**
  - **Hint 1:** Put a counter variable next to each loop and add one to it inside the loop body.
  - **Hint 2:** In the scan, the counter goes in the inner loop so that it counts every visited cell, whether or not the cell is added.
  - **Hint 3:** Scan: for each row, for each column: add 1 to `scanSteps`; if `row === col`, add the cell to `sum`. Direct: for each `i`: add 1 to `directSteps`, and add `square[i][i]` to `directSum`. Return `sum` (the scan's), and the two counts.
- **Starter code:**

  ```js
  function countDiagonalSteps(square) {
    // TODO: return { sum, scanSteps, directSteps }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Matrix Multiplication

- **Difficulty:** Medium
- **Concepts:** three nested loops, matching inner dimensions, building a grid cell by cell
- **Problem description:** Multiply two matrices. If `left` has `a` rows and `b` columns, and `right` has `b` rows and `c` columns, the product has `a` rows and `c` columns, and its cell `(i, j)` is the sum, over `k` from `0` to `b - 1`, of `left[i][k] * right[k][j]`. In words: take row `i` of `left` and column `j` of `right`, multiply them cell by cell, and add the products. If the number of columns of `left` is not the number of rows of `right`, the product does not exist, so return `null`.
- **Input:** `left`, `right`: non-empty rectangular grids of numbers.
- **Output:** The product grid, or `null` when the sizes do not fit.
- **Constraints:** `1 <= rows, cols <= 50`.
- **Example:**

  ```text
  Input:  multiplyMatrices([[1, 2], [3, 4]], [[5, 6], [7, 8]])
  Output: [[19, 22], [43, 50]]
  Input:  multiplyMatrices([[1, 2, 3]], [[1], [2], [3]])
  Output: [[14]]
  Input:  multiplyMatrices([[1, 2]], [[1, 2]])
  Output: null
  ```

- **Explanation:** Cell `(0, 0)` of the first product is row 0 of `left` times column 0 of `right`: `1 * 5 + 2 * 7 = 19`. A 1-by-3 matrix times a 3-by-1 matrix is a 1-by-1 matrix: `1 + 4 + 9 = 14`. A 1-by-2 matrix cannot be multiplied by a 1-by-2 matrix, because `2` columns do not match `1` row.
- **Hints:**
  - **Hint 1:** First decide the size of the answer, and when it cannot exist.
  - **Hint 2:** For every cell of the answer you need a total. Which two indexes pick the cell, and which third index runs along the row and column being combined?
  - **Hint 3:** If the column count of `left` differs from the row count of `right`, return `null`. For each `i` and each `j`: `total = 0`; for each `k` add `left[i][k] * right[k][j]` to `total`; push `total` into the new row. Each new row is a new array.
- **Starter code:**

  ```js
  function multiplyMatrices(left, right) {
    // TODO: return the product grid, or null when the sizes do not fit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Collect the Anti-Diagonals

- **Difficulty:** Medium
- **Concepts:** grouping cells by `row + col`, separate arrays for the groups, reading order
- **Problem description:** Every cell on the same anti-diagonal (running from the top-right towards the bottom-left) has the same value of `row + col`. Return all the anti-diagonals, starting with the one that holds only the top-left cell and ending with the one that holds only the bottom-right cell. Inside each diagonal, list the cells from the top row downwards. The grid does not have to be square.
- **Input:** `grid`: a rectangular array of rows.
- **Output:** An array of `rows + cols - 1` arrays (or `[]` for a grid without cells).
- **Constraints:** `0 <= rows <= 100`, `0 <= cols <= 100`.
- **Example:**

  ```text
  Input:  groupAntiDiagonals([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: [[1], [2, 4], [3, 5, 7], [6, 8], [9]]
  Input:  groupAntiDiagonals([[1, 2, 3, 4], [5, 6, 7, 8]])
  Output: [[1], [2, 5], [3, 6], [4, 7], [8]]
  Input:  groupAntiDiagonals([])
  Output: []
  ```

- **Explanation:** In the first grid, group `1` holds the cells `(0, 1)` and `(1, 0)`, which are `2` and `4`. Group `2` holds `(0, 2)`, `(1, 1)`, `(2, 0)`: `3, 5, 7`. The 2-by-4 grid has `2 + 4 - 1 = 5` groups.
- **Hints:**
  - **Hint 1:** How many different values can `row + col` take, from the smallest to the largest?
  - **Hint 2:** Prepare one empty array for each value, and make sure they are separate arrays (remember the `fill` trap). Then visit the cells in reading order and put each into the group numbered `row + col`.
  - **Hint 3:** If the grid has no cells, return `[]`. Make `rows + cols - 1` empty groups with `Array.from({ length: ... }, () => [])`. For each cell in row-major order: add its value to the group at position `row + col`. Return the groups.
- **Starter code:**

  ```js
  function groupAntiDiagonals(grid) {
    // TODO: return the anti-diagonals, top-left first, each listed top to bottom
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Valid Mini-Sudoku

- **Difficulty:** Medium
- **Concepts:** rows, columns and sub-boxes, a `Set` per group, mapping a cell to its box
- **Problem description:** A mini-Sudoku board is a 4-by-4 grid of numbers. `0` means an empty cell and `1` to `4` are placed digits. The board is **valid** if no digit repeats inside any row, any column, or any of the four 2-by-2 boxes (top-left, top-right, bottom-left, bottom-right). Empty cells are ignored, and the board does not have to be solvable. Return `true` or `false`.
- **Input:** `grid`: a 4-by-4 grid whose cells are the numbers `0` to `4`.
- **Output:** `true` or `false`.
- **Constraints:** Exactly 4 rows and 4 columns.
- **Example:**

  ```text
  Input:  isValidMiniSudoku([[1, 2, 0, 0], [3, 4, 0, 0], [0, 0, 1, 2], [0, 0, 3, 4]])
  Output: true
  Input:  isValidMiniSudoku([[1, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]])
  Output: false      (a repeated 1 in row 0)
  Input:  isValidMiniSudoku([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]])
  Output: false      (a repeated 1 in the top-left box)
  ```

- **Explanation:** The first board has no repeats anywhere. In the third board the two `1`s share neither a row nor a column, but both lie in the top-left box (rows 0 and 1, columns 0 and 1).
- **Hints:**
  - **Hint 1:** Each cell belongs to three groups: one row, one column and one box. What must you remember about each group?
  - **Hint 2:** A `Set` for each group can remember the digits already seen there. The box number of a cell is `Math.floor(row / 2) * 2 + Math.floor(col / 2)`. Create the sets separately, not with `fill`.
  - **Hint 3:** Make 4 sets for rows, 4 for columns and 4 for boxes. For each non-zero cell: if its digit is already in its row set, its column set or its box set, return `false`; otherwise add the digit to all three. After all cells, return `true`.
- **Starter code:**

  ```js
  function isValidMiniSudoku(grid) {
    // TODO: return true when no digit repeats in a row, column or 2-by-2 box
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Game of Life Step

- **Difficulty:** Medium
- **Concepts:** eight neighbours, counting live neighbours, a new generation written into a new grid
- **Problem description:** In Conway's Game of Life each cell is alive (`1`) or dead (`0`). To get the next generation, look at the **eight** neighbours of every cell in the **current** generation (cells outside the grid count as dead): a live cell with exactly 2 or 3 live neighbours stays alive, and every other live cell dies; a dead cell with exactly 3 live neighbours becomes alive, and every other dead cell stays dead. All cells change at the same moment, so use a new grid and leave the input unchanged.
- **Input:** `grid`: a rectangular array of rows of `0` and `1`.
- **Output:** The next generation as a new grid.
- **Constraints:** `0 <= rows <= 50`, `0 <= cols <= 50`.
- **Example:**

  ```text
  Input:  nextLifeStep([[0, 0, 0], [1, 1, 1], [0, 0, 0]])
  Output: [[0, 1, 0], [0, 1, 0], [0, 1, 0]]
  Input:  nextLifeStep([[1, 1], [1, 1]])
  Output: [[1, 1], [1, 1]]
  Input:  nextLifeStep([[0, 0, 0], [0, 1, 0], [0, 0, 0]])
  Output: [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
  ```

- **Explanation:** A row of three live cells turns into a column of three (the "blinker"). In the 2-by-2 block every cell has exactly 3 live neighbours, so all four survive. A lone live cell has no neighbours and dies.
- **Hints:**
  - **Hint 1:** First write a way to count the live neighbours of one cell. Which addresses must you skip?
  - **Hint 2:** Count with the eight steps `(-1, -1)` to `(1, 1)` except `(0, 0)`, checking that each address is inside the grid. Write each decision into the **new** grid, never the old one.
  - **Hint 3:** For every cell: `alive` is the cell's value; `neighbours` is the count of live cells among the eight that exist. The new value is `1` when (`alive` is `1` and `neighbours` is 2 or 3) or (`alive` is `0` and `neighbours` is 3), and `0` otherwise.
- **Starter code:**

  ```js
  function nextLifeStep(grid) {
    // TODO: return the next generation as a new grid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Connect Four Winner

- **Difficulty:** Medium
- **Concepts:** four directions, a run of equal cells, bounds-checked lookahead
- **Problem description:** A Connect Four board holds `'R'` (red), `'Y'` (yellow) and `'.'` (empty). A player wins by having four of their pieces in a straight line: horizontally, vertically, or along either diagonal. Return `'R'` or `'Y'` for the winner, or `null` if nobody has four in a row. The board never has two winners, and it can have any rectangular size.
- **Input:** `board`: a rectangular array of rows of the strings `'R'`, `'Y'` and `'.'`.
- **Output:** `'R'`, `'Y'` or `null`.
- **Constraints:** `0 <= rows <= 20`, `0 <= cols <= 20`.
- **Example:**

  ```text
  Input:  connectFourWinner([['.', '.', '.', '.', '.'],
                             ['.', '.', '.', '.', '.'],
                             ['.', '.', '.', '.', '.'],
                             ['R', 'R', 'R', 'R', '.']])
  Output: 'R'
  Input:  connectFourWinner([['Y', '.', '.', '.', '.'],
                             ['Y', 'R', '.', '.', '.'],
                             ['Y', 'R', '.', '.', '.'],
                             ['Y', 'R', 'R', '.', '.']])
  Output: 'Y'
  Input:  connectFourWinner([['.', '.', '.', 'R', '.'],
                             ['.', '.', 'R', 'Y', '.'],
                             ['.', 'R', 'Y', 'Y', '.'],
                             ['R', 'Y', 'R', 'Y', '.']])
  Output: 'R'
  ```

- **Explanation:** The first board has four `'R'` in the bottom row. In the second, column 0 holds four `'Y'`. In the third, the four `'R'` run along the anti-diagonal from `(0, 3)` down to `(3, 0)`.
- **Hints:**
  - **Hint 1:** A line of four starts at some cell and goes in one of a few directions. Which directions do you need so that you never count the same line twice?
  - **Hint 2:** Use the four directions right, down, down-right and down-left. From a start cell, step three more times in a direction and check that every address is inside the board and holds the same player.
  - **Hint 3:** For each non-empty cell, for each of the four direction pairs: extend a run from length 1 while the next address is inside the board and holds the same piece, up to length 4. If a run reaches 4, return that player. After all cells, return `null`.
- **Starter code:**

  ```js
  function connectFourWinner(board) {
    // TODO: return 'R', 'Y' or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Count Battleships

- **Difficulty:** Medium
- **Concepts:** counting objects by a unique corner cell, looking up and left, a grid kept as strings
- **Problem description:** A sea map is given as strings: `'X'` is part of a ship and `'.'` is water. A ship is a straight line of `'X'` cells, either one row wide or one column wide (horizontal or vertical, any length of at least 1). Two different ships never share an edge, so there is always water between them. Return how many ships there are, **without** changing the map and without following the ships cell by cell. Hint: every ship has exactly one cell that has no `'X'` above it and no `'X'` to its left.
- **Input:** `lines`: an array of equal-length strings of `'X'` and `'.'`.
- **Output:** The number of ships.
- **Constraints:** `0 <= lines <= 100`; each line has `0` to `100` characters. Ships do not touch along an edge.
- **Example:**

  ```text
  Input:  countBattleships(['X..X', '...X', '...X'])
  Output: 2
  Input:  countBattleships(['X.X', '...', 'X.X'])
  Output: 4
  Input:  countBattleships(['XXX'])
  Output: 1
  ```

- **Explanation:** In the first map there is a one-cell ship at the top-left and a vertical ship of three cells on the right. In the third map the three `'X'` form one horizontal ship; only its leftmost cell has no `'X'` to its left.
- **Hints:**
  - **Hint 1:** Counting every `'X'` gives the total size of all ships, not the number of ships. What single cell could stand for a whole ship?
  - **Hint 2:** Because ships are straight lines, the top-left cell is the only cell with water or the map edge both above it and to its left.
  - **Hint 3:** For each cell that is `'X'`: look at the cell above (if the row is not 0) and the cell to the left (if the column is not 0). If neither is `'X'`, add 1 to the count. Return the count.
- **Starter code:**

  ```js
  function countBattleships(lines) {
    // TODO: return the number of ships on the map
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Lucky Numbers

- **Difficulty:** Medium
- **Concepts:** row minimums meeting column maximums, precomputing summaries, two-pass thinking
- **Problem description:** A **lucky number** in a grid of distinct numbers is a cell that is the **smallest** value in its row and also the **largest** value in its column. Return all the lucky numbers, in reading order (row by row, left to right). It is possible for a grid to have none.
- **Input:** `grid`: a non-empty rectangular grid of **distinct** numbers.
- **Output:** An array of the lucky numbers in reading order, possibly empty.
- **Constraints:** `1 <= rows <= 50`, `1 <= cols <= 50`. All numbers are different.
- **Example:**

  ```text
  Input:  luckyNumbers([[3, 7, 8], [9, 11, 13], [15, 16, 17]])
  Output: [15]
  Input:  luckyNumbers([[1, 10, 4, 2], [9, 3, 8, 7], [15, 16, 17, 12]])
  Output: [12]
  Input:  luckyNumbers([[7, 8], [1, 2]])
  Output: [7]
  ```

- **Explanation:** In the first grid `15` is the smallest of its row (`15, 16, 17`) and the largest of its column (`3, 9, 15`). In the second grid, `12` is the smallest of the last row and the largest of the last column (`2, 7, 12`).
- **Hints:**
  - **Hint 1:** Testing a cell by scanning its whole row and whole column works, but repeats a lot of work. What could you compute once per row and once per column?
  - **Hint 2:** Find the minimum of every row and the maximum of every column first, and keep them in two arrays. Then visit each cell once.
  - **Hint 3:** `rowMin[r]` = smallest value in row `r`; `colMax[c]` = largest value in column `c`. A cell is lucky when its value equals both `rowMin[row]` and `colMax[col]`. Collect such cells in reading order.
- **Starter code:**

  ```js
  function luckyNumbers(grid) {
    // TODO: return the values that are the minimum of their row and the maximum of their column
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Best Block Sum

- **Difficulty:** Medium
- **Concepts:** sub-rectangles, four nested loops, limits on the top-left corner
- **Problem description:** A **block** is a `size` by `size` square of neighbouring cells. Return the largest sum that any block of the grid has. If the grid is too small to hold a block of that size, return `null`. Check every possible top-left corner. This direct method repeats additions; a later topic on prefix sums shows how to avoid that.
- **Input:** `grid`: a rectangular array of rows of numbers; `size`: a whole number of at least 1.
- **Output:** The largest block sum, or `null` when `size` is larger than the number of rows or the number of columns.
- **Constraints:** `0 <= rows, cols <= 50`; numbers may be negative.
- **Example:**

  ```text
  Input:  bestBlockSum([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2)
  Output: 28
  Input:  bestBlockSum([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3)
  Output: 45
  Input:  bestBlockSum([[-1, -2], [-3, -4]], 1)
  Output: -1
  Input:  bestBlockSum([[1, 2], [3, 4]], 3)
  Output: null
  ```

- **Explanation:** The four 2-by-2 blocks sum to `12`, `16`, `24` and `28`; the best one is the bottom-right block `5 + 6 + 8 + 9 = 28`. A block of size 1 is a single cell, so the best is the largest cell, `-1`. A 3-by-3 block does not fit in a 2-by-2 grid.
- **Hints:**
  - **Hint 1:** A block is fixed by its top-left corner. Which corners leave room for a whole block?
  - **Hint 2:** The top-left row can go from `0` up to `rows - size`, and the column from `0` up to `cols - size`. For each corner, add up the `size * size` cells.
  - **Hint 3:** If `size` is more than the number of rows or columns, return `null`. For each valid corner: `sum = 0`, add every cell from `corner row` to `corner row + size - 1` and `corner col` to `corner col + size - 1`. Keep the largest sum seen (start from the first block's sum, not from 0).
- **Starter code:**

  ```js
  function bestBlockSum(grid, size) {
    // TODO: return the largest size-by-size block sum, or null if no block fits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Transpose in Place

- **Difficulty:** Medium
- **Concepts:** swapping across the diagonal, changing a grid in place, loop bounds that avoid swapping twice
- **Problem description:** Transpose a **square** grid inside the grid itself, without creating a new grid: swap every cell above the main diagonal with its mirror below the diagonal. The function changes the grid and returns nothing. Be careful: if you swapped every pair from both sides, each pair would be swapped twice and end up where it started.
- **Input:** `square`: a grid with `n` rows and `n` columns.
- **Output:** Nothing returned. The grid itself is transposed.
- **Constraints:** `0 <= n <= 200`.
- **Example:**

  ```text
  Input:  const grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
          transposeInPlace(grid);
  Output: grid is now [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
  Input:  const small = [[1, 2], [3, 4]];
          transposeInPlace(small);
  Output: small is now [[1, 3], [2, 4]]
  ```

- **Explanation:** The cells `2` and `4` trade places, as do `3` and `7`, and `6` and `8`. The diagonal cells `1`, `5` and `9` stay where they are.
- **Hints:**
  - **Hint 1:** Which cells need to move, and which stay? Which pairs of cells swap with each other?
  - **Hint 2:** The pair for the cell `(row, col)` is `(col, row)`. Visit only the cells above the diagonal, where `col` is greater than `row`, so each pair is handled once.
  - **Hint 3:** For each `row` from 0 and each `col` from `row + 1` to `n - 1`: keep `grid[row][col]` in a spare variable, put `grid[col][row]` into `grid[row][col]`, then put the spare into `grid[col][row]`.
- **Starter code:**

  ```js
  function transposeInPlace(square) {
    // TODO: swap every cell above the diagonal with its mirror cell
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Sort Each Diagonal

- **Difficulty:** Medium
- **Concepts:** grouping cells by `row - col`, sorting each group, writing results back by position
- **Problem description:** Every diagonal that runs from top-left to bottom-right (the cells with the same value of `row - col`) must be sorted in ascending order, reading down and to the right. Return the result as a new grid and leave the input unchanged. The grid does not have to be square.
- **Input:** `grid`: a rectangular array of rows of numbers.
- **Output:** A new grid in which each such diagonal is sorted ascending from its top-left end.
- **Constraints:** `0 <= rows, cols <= 100`.
- **Example:**

  ```text
  Input:  sortDiagonals([[3, 3, 1, 1], [2, 2, 1, 2], [1, 1, 1, 2]])
  Output: [[1, 1, 1, 1], [1, 2, 2, 2], [1, 2, 3, 3]]
  Input:  sortDiagonals([[5, 4], [3, 2]])
  Output: [[2, 4], [3, 5]]
  Input:  sortDiagonals([[9, 8, 7], [6, 5, 4]])
  Output: [[5, 4, 7], [6, 9, 8]]
  ```

- **Explanation:** In the second grid the main diagonal holds `5` and `2`; sorted, it becomes `2` then `5`. The other two diagonals hold one cell each, so they stay. In the third grid the diagonal `8, 4` becomes `4, 8`, and the diagonal `9, 5` becomes `5, 9`.
- **Hints:**
  - **Hint 1:** All cells on one top-left to bottom-right diagonal share the same `row - col`. Gather each diagonal's values first.
  - **Hint 2:** Sort every gathered list with `sort((a, b) => a - b)`. To put values back, you need the cell's position along its diagonal: it equals the smaller of `row` and `col`, because every diagonal starts in row 0 or column 0.
  - **Hint 3:** Pass 1: for every cell, add its value to the list for key `row - col` (create the list the first time you see the key). Sort each list. Pass 2: build the new grid; the cell `(row, col)` takes the value at position `Math.min(row, col)` in the sorted list for key `row - col`.
- **Starter code:**

  ```js
  function sortDiagonals(grid) {
    // TODO: return a new grid with every top-left to bottom-right diagonal sorted ascending
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick an item only when you can do it **without** looking at a solution.

- [ ] I can read any cell with `grid[row][col]`, and give the number of rows and columns, even for an empty grid. (Problems 1, 2)
- [ ] I can create a grid whose rows are separate arrays and say why `fill([])` fails. (Problems 3, 11, 26)
- [ ] I can total and search by row and by column, choosing the right outer loop. (Problems 4, 7, 8, 9, 14)
- [ ] I can visit both diagonals with one loop and avoid counting the centre twice. (Problems 12, 13, 22, 38)
- [ ] I can build a grid from a rule about its addresses. (Problems 17, 18, 19, 30)
- [ ] I can transpose, flatten and reshape, and name the dimensions of each result. (Problems 16, 21, 35, 49)
- [ ] I can copy a grid so that nothing is shared, and say what `slice()` alone would share. (Problems 24, 26)
- [ ] I can change a grid in place with a spare variable, and say when a new grid is the safer choice. (Problems 25, 49)
- [ ] I can write a boundary check and visit 4 or 8 neighbours without leaving the grid. (Problems 27, 28, 31, 32, 44)
- [ ] I can turn text lines into a grid and a grid back into text lines. (Problems 6, 29, 32, 34, 46)
- [ ] I can write to a new grid when new values depend on old ones. (Problems 33, 39, 44)
- [ ] I can combine rows, columns, diagonals and neighbours in a small game or puzzle. (Problems 36, 37, 43, 45)
- [ ] I can count the cell reads of two approaches and prefer the cheaper one. (Problem 40)

## Solutions and Explanations

### Solution 01: Read One Cell

```js
const assert = require('node:assert/strict');

function cellAt(grid, row, col) {
  return grid[row][col];
}

const seats = [
  ['A', 'B', 'C'],
  ['D', 'E', 'F'],
];
assert.equal(cellAt(seats, 1, 2), 'F');
assert.equal(cellAt([[7]], 0, 0), 7);
assert.equal(cellAt(seats, 0, 2), 'C'); // additional test: row 0, last column
assert.equal(cellAt(seats, 1, 0), 'D'); // first column of the last row
console.log('Solution 01: all tests passed');
```

**Approach:** Two reads in a row. `grid[row]` picks the whole row, and the second `[col]` picks the cell inside that row. The order matters: on a 2-by-3 grid, `grid[col][row]` for the address `(1, 2)` would try to read row 2, which does not exist, and throw.

**Dry run (call `cellAt(seats, 1, 2)`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `grid[row]` with `row = 1` | `['D', 'E', 'F']` |
| 2 | that row, `[col]` with `col = 2` | `'F'` |

**Time complexity:** O(1). Two index reads, whatever the grid size.

**Space complexity:** O(1) auxiliary. Nothing is created.

**Edge cases:** A one-cell grid works with `(0, 0)`. The caller promises a valid address, so there is no bounds check here (problem 27 adds one).

**Additional test:** `cellAt(seats, 0, 2)` returns `'C'` (asserted above).

### Solution 02: Count Rows and Columns

```js
const assert = require('node:assert/strict');

function gridSize(grid) {
  if (grid.length === 0) {
    return { rows: 0, cols: 0 }; // there is no first row to measure
  }
  return { rows: grid.length, cols: grid[0].length };
}

assert.deepEqual(gridSize([[1, 2, 3], [4, 5, 6]]), { rows: 2, cols: 3 });
assert.deepEqual(gridSize([]), { rows: 0, cols: 0 });
assert.deepEqual(gridSize([[], []]), { rows: 2, cols: 0 }); // additional test: empty rows
assert.deepEqual(gridSize([[9]]), { rows: 1, cols: 1 });
console.log('Solution 02: all tests passed');
```

**Approach:** The outer array's length is the number of rows. Every row has the same length, so the first row's length is the number of columns. An empty grid has no first row, and `grid[0].length` would throw, so that case is answered before the measurement.

**Dry run (call `gridSize([[1, 2, 3], [4, 5, 6]])`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `grid.length === 0` | `false`, so measure |
| 2 | `grid.length` | `2` |
| 3 | `grid[0]` | `[1, 2, 3]` |
| 4 | `grid[0].length` | `3` |

The function returns `{ rows: 2, cols: 3 }`.

**Time complexity:** O(1). Reading a length does not walk the grid.

**Space complexity:** O(1) auxiliary. One small result object.

**Edge cases:** `[]` gives zeros; `[[], []]` has rows but no columns; a one-cell grid gives `1` and `1`.

**Additional test:** `gridSize([[], []])` returns `{ rows: 2, cols: 0 }` (asserted above).

### Solution 03: Make a Filled Grid

```js
const assert = require('node:assert/strict');

function makeFilledGrid(rows, cols, fillValue) {
  const grid = [];
  for (let row = 0; row < rows; row += 1) {
    const newRow = []; // created inside the loop: every row is a separate array
    for (let col = 0; col < cols; col += 1) {
      newRow.push(fillValue);
    }
    grid.push(newRow);
  }
  return grid;
}

assert.deepEqual(makeFilledGrid(2, 3, 0), [[0, 0, 0], [0, 0, 0]]);
assert.deepEqual(makeFilledGrid(1, 2, 'x'), [['x', 'x']]);
assert.deepEqual(makeFilledGrid(0, 5, 1), []);
assert.deepEqual(makeFilledGrid(2, 0, 1), [[], []]);

const grid = makeFilledGrid(3, 2, 0); // additional test: the rows are independent
grid[0][0] = 9;
assert.equal(grid[1][0], 0);
assert.notEqual(grid[0], grid[1]);
console.log('Solution 03: all tests passed');
```

**Approach:** The outer loop makes the rows and the inner loop fills one row. The line `const newRow = [];` sits **inside** the outer loop, so each pass creates a new array. If the empty row were created before the loop, the same array would be pushed `rows` times, which is exactly the shared-row trap.

**Dry run (call `makeFilledGrid(2, 3, 0)`):**

| Step | `row` | `newRow` | `grid` |
|---|---|---|---|
| start | | | `[]` |
| row 0, after inner loop | 0 | `[0, 0, 0]` | `[]` |
| push | 0 | | `[[0, 0, 0]]` |
| row 1, after inner loop | 1 | `[0, 0, 0]` (a new array) | `[[0, 0, 0]]` |
| push | 1 | | `[[0, 0, 0], [0, 0, 0]]` |

**Time complexity:** O(R * C), where `R` is `rows` and `C` is `cols`. Each cell is written once.

**Space complexity:** O(R * C) for the returned grid. Auxiliary space beyond the output is O(1).

**Edge cases:** `rows = 0` returns `[]` because the outer loop never runs; `cols = 0` returns `rows` empty arrays.

**Additional test:** `grid[0][0] = 9` leaves `grid[1][0]` at `0` (asserted above).

### Solution 04: Row Sums

```js
const assert = require('node:assert/strict');

function rowSums(grid) {
  const totals = [];
  for (let row = 0; row < grid.length; row += 1) {
    let total = 0; // reset for every row
    for (let col = 0; col < grid[row].length; col += 1) {
      total += grid[row][col];
    }
    totals.push(total);
  }
  return totals;
}

assert.deepEqual(rowSums([[1, 2, 3], [4, 5, 6]]), [6, 15]);
assert.deepEqual(rowSums([[5], [-5], [0]]), [5, -5, 0]);
assert.deepEqual(rowSums([]), []);
assert.deepEqual(rowSums([[], [1]]), [0, 1]); // additional test: an empty row totals 0
console.log('Solution 04: all tests passed');
```

**Approach:** The rows are the outer loop because we want one answer per row. Inside it, `total` starts at 0, absorbs the cells of that row, and is pushed. Declaring `total` inside the outer loop is what resets it. Declared outside, it would keep growing and give running totals across rows.

**Dry run (call `rowSums([[1, 2, 3], [4, 5, 6]])`):**

| Step | `row` | `col` | cell | `total` | `totals` |
|---|---|---|---|---|---|
| row 0 starts | 0 | | | 0 | `[]` |
| | 0 | 0 | 1 | 1 | `[]` |
| | 0 | 1 | 2 | 3 | `[]` |
| | 0 | 2 | 3 | 6 | `[]` |
| push | 0 | | | 6 | `[6]` |
| row 1 (same pattern) | 1 | 0 to 2 | 4, 5, 6 | 4, 9, 15 | `[6]` |
| push | 1 | | | 15 | `[6, 15]` |

**Time complexity:** O(R * C). Every cell is read once.

**Space complexity:** O(R) for the output array; auxiliary space beyond it is O(1).

**Edge cases:** `[]` gives `[]`; an empty row gives `0`; negative numbers are added normally.

**Additional test:** `rowSums([[], [1]])` returns `[0, 1]` (asserted above).

### Solution 05: Add Up Every Cell

```js
const assert = require('node:assert/strict');

function sumAllCells(grid) {
  let total = 0;
  for (const row of grid) {
    for (const value of row) {
      total += value;
    }
  }
  return total;
}

assert.equal(sumAllCells([[1, 2], [3, 4]]), 10);
assert.equal(sumAllCells([[-1, 1]]), 0);
assert.equal(sumAllCells([]), 0);
assert.equal(sumAllCells([[], []]), 0); // additional test: rows with no cells
assert.equal(sumAllCells([[0.5, 0.25], [0.25]]), 1);
console.log('Solution 05: all tests passed');
```

**Approach:** The outer `for...of` hands over one row at a time, and the inner `for...of` hands over each value of that row. Because we never need an address, we avoid index variables altogether. One accumulator, `total`, starts at 0 and collects everything.

**Dry run (call `sumAllCells([[1, 2], [3, 4]])`):**

| Step | `row` | `value` | `total` |
|---|---|---|---|
| start | | | 0 |
| 1 | `[1, 2]` | 1 | 1 |
| 2 | `[1, 2]` | 2 | 3 |
| 3 | `[3, 4]` | 3 | 6 |
| 4 | `[3, 4]` | 4 | 10 |

**Time complexity:** O(R * C). Each cell is added once.

**Space complexity:** O(1) auxiliary. A single running total.

**Edge cases:** An empty grid and a grid of empty rows both return `0` because the loops have nothing to visit.

**Additional test:** `sumAllCells([[], []])` returns `0` (asserted above).

### Solution 06: Draw the Grid as Text

```js
const assert = require('node:assert/strict');

function gridToText(grid) {
  const lines = [];
  for (const row of grid) {
    lines.push(row.join(' '));
  }
  return lines.join('\n');
}

assert.equal(gridToText([[1, 2, 3], [4, 5, 6]]), '1 2 3\n4 5 6');
assert.equal(gridToText([['#', '.'], ['.', '#']]), '# .\n. #');
assert.equal(gridToText([]), '');
assert.equal(gridToText([[7]]), '7'); // additional test: no trailing new line
console.log('Solution 06: all tests passed');
```

**Approach:** Solve one row at a time: `row.join(' ')` glues its cells with spaces. Collect one text per row, then join those texts with `'\n'`. Joining (rather than adding `'\n'` after every row) means there is no extra new line at the end.

**Dry run (call `gridToText([[1, 2, 3], [4, 5, 6]])`):**

| Step | `row` | `row.join(' ')` | `lines` |
|---|---|---|---|
| start | | | `[]` |
| 1 | `[1, 2, 3]` | `'1 2 3'` | `['1 2 3']` |
| 2 | `[4, 5, 6]` | `'4 5 6'` | `['1 2 3', '4 5 6']` |
| return | | | `'1 2 3\n4 5 6'` |

**Time complexity:** O(R * C). Every cell is turned into text once.

**Space complexity:** O(R * C) for the result text. Beyond the output, auxiliary space is O(R) for the `lines` array.

**Edge cases:** `[]` has no lines, so joining gives `''`. A single cell gives just its text.

**Additional test:** `gridToText([[7]])` returns `'7'` with no `'\n'` (asserted above).

### Solution 07: Pull Out a Column

```js
const assert = require('node:assert/strict');

function getColumn(grid, col) {
  const column = [];
  for (let row = 0; row < grid.length; row += 1) {
    column.push(grid[row][col]);
  }
  return column;
}

const grid = [[1, 2, 3], [4, 5, 6]];
assert.deepEqual(getColumn(grid, 1), [2, 5]);
assert.deepEqual(getColumn([[7, 8]], 0), [7]);
assert.deepEqual(getColumn([], 0), []);
assert.deepEqual(getColumn(grid, 2), [3, 6]); // additional test: the last column
assert.deepEqual(grid, [[1, 2, 3], [4, 5, 6]]); // the grid itself is untouched
console.log('Solution 07: all tests passed');
```

**Approach:** A column is "the same position in every row", so the loop runs over the **rows** and reads `grid[row][col]` each time. The column number stays fixed.

**Dry run (call `getColumn(grid, 1)`):**

| Step | `row` | `grid[row][col]` | `column` |
|---|---|---|---|
| start | | | `[]` |
| 1 | 0 | 2 | `[2]` |
| 2 | 1 | 5 | `[2, 5]` |

**Time complexity:** O(R). One read per row, regardless of the number of columns.

**Space complexity:** O(R) for the returned column; auxiliary space beyond it is O(1).

**Edge cases:** An empty grid never enters the loop and returns `[]`. A one-row grid returns one value.

**Additional test:** `getColumn(grid, 2)` returns `[3, 6]` (asserted above).

### Solution 08: Column Sums

```js
const assert = require('node:assert/strict');

function columnSums(grid) {
  if (grid.length === 0) {
    return []; // no first row to measure
  }
  const sums = [];
  for (let col = 0; col < grid[0].length; col += 1) {
    let total = 0;
    for (let row = 0; row < grid.length; row += 1) {
      total += grid[row][col];
    }
    sums.push(total);
  }
  return sums;
}

assert.deepEqual(columnSums([[1, 2, 3], [4, 5, 6]]), [5, 7, 9]);
assert.deepEqual(columnSums([[5], [6], [7]]), [18]);
assert.deepEqual(columnSums([]), []);
assert.deepEqual(columnSums([[1, -1], [2, -2], [3, -3]]), [6, -6]); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** One answer per column, so the **column** loop is the outer one. For each column the inner loop walks down every row and adds `grid[row][col]`. `total` is declared inside the outer loop so every column starts from zero.

**Dry run (call `columnSums([[1, 2, 3], [4, 5, 6]])`):**

| Step | `col` | `row` | cell | `total` | `sums` |
|---|---|---|---|---|---|
| | 0 | 0 | 1 | 1 | `[]` |
| | 0 | 1 | 4 | 5 | `[]` |
| push | 0 | | | 5 | `[5]` |
| | 1 | 0, 1 | 2, 5 | 2, 7 | `[5]` |
| push | 1 | | | 7 | `[5, 7]` |
| col 2 | 2 | 0, 1 | 3, 6 | 3, 9 | `[5, 7, 9]` |

**Time complexity:** O(R * C). Every cell is read once, only in a different order from row sums.

**Space complexity:** O(C) for the output; auxiliary space beyond it is O(1).

**Edge cases:** The empty grid is handled before `grid[0]` is read; a one-column grid returns one total.

**Additional test:** `columnSums([[1, -1], [2, -2], [3, -3]])` returns `[6, -6]` (asserted above).

### Solution 09: Where Is It?

```js
const assert = require('node:assert/strict');

function findFirstCell(grid, target) {
  for (let row = 0; row < grid.length; row += 1) {
    for (let col = 0; col < grid[row].length; col += 1) {
      if (grid[row][col] === target) {
        return [row, col]; // stops both loops at once
      }
    }
  }
  return null;
}

assert.deepEqual(findFirstCell([[1, 2, 3], [4, 5, 2]], 2), [0, 1]);
assert.equal(findFirstCell([[1, 2], [3, 4]], 9), null);
assert.deepEqual(findFirstCell([['a', 'b'], ['c', 'd']], 'd'), [1, 1]); // additional test: last cell
assert.equal(findFirstCell([], 1), null);
console.log('Solution 09: all tests passed');
```

**Approach:** Nested index loops visit cells in reading order, so the first match found is the first in reading order. `return` leaves the whole function, which ends both loops. Only after every cell has been checked do we return `null`.

**Dry run (call `findFirstCell([[1, 2, 3], [4, 5, 2]], 2)`):**

| Step | `row` | `col` | cell | equals `2`? |
|---|---|---|---|---|
| 1 | 0 | 0 | 1 | no |
| 2 | 0 | 1 | 2 | yes, `return [0, 1]` |

The second `2` at `(1, 2)` is never looked at.

**Time complexity:** O(R * C) in the worst case (value missing or in the last cell); better when the match comes early.

**Space complexity:** O(1) auxiliary. The returned pair is the only new array.

**Edge cases:** An empty grid returns `null`. A value in the last cell is found only on the last step.

**Additional test:** searching `'d'` in `[['a', 'b'], ['c', 'd']]` returns `[1, 1]` (asserted above).

### Solution 10: The Biggest Cell and Its Address

```js
const assert = require('node:assert/strict');

function largestCell(grid) {
  let best = { value: grid[0][0], row: 0, col: 0 };
  for (let row = 0; row < grid.length; row += 1) {
    for (let col = 0; col < grid[row].length; col += 1) {
      if (grid[row][col] > best.value) {
        best = { value: grid[row][col], row, col };
      }
    }
  }
  return best;
}

assert.deepEqual(largestCell([[3, 9, 4], [12, 7, 12]]), { value: 12, row: 1, col: 0 });
assert.deepEqual(largestCell([[-5]]), { value: -5, row: 0, col: 0 });
assert.deepEqual(largestCell([[-3, -1], [-8, -1]]), { value: -1, row: 0, col: 1 }); // additional test
assert.deepEqual(largestCell([[1, 2, 3]]), { value: 3, row: 0, col: 2 });
console.log('Solution 10: all tests passed');
```

**Approach:** Start with the first cell as the best. Visit every cell, and when one is **strictly** greater, replace the whole record (value and address together, so they never disagree). A later cell equal to the best does not replace it, so ties go to the earliest cell. Starting from `0` instead of the first cell would be wrong for all-negative grids.

**Dry run (call `largestCell([[3, 9, 4], [12, 7, 12]])`):**

| Step | `row` | `col` | cell | beats `best.value`? | `best` |
|---|---|---|---|---|---|
| start | | | | | `3` at (0, 0) |
| 1 | 0 | 1 | 9 | yes | `9` at (0, 1) |
| 2 | 0 | 2 | 4 | no | `9` at (0, 1) |
| 3 | 1 | 0 | 12 | yes | `12` at (1, 0) |
| 4 | 1 | 1 | 7 | no | `12` at (1, 0) |
| 5 | 1 | 2 | 12 | no (not strictly greater) | `12` at (1, 0) |

**Time complexity:** O(R * C). Each cell is compared once.

**Space complexity:** O(1) auxiliary. One record for the best cell.

**Edge cases:** A one-cell grid returns that cell. A grid of negative numbers works because the start is a real cell. Ties keep the first.

**Additional test:** the grid `[[-3, -1], [-8, -1]]` returns the first `-1`, at `(0, 1)` (asserted above).

### Solution 11: Fix the Shared Rows

```js
const assert = require('node:assert/strict');

function makeZeroGrid(rows, cols) {
  // The recipe runs once per row, so every row is a new array.
  return Array.from({ length: rows }, () => Array(cols).fill(0));
}

const grid = makeZeroGrid(2, 2);
grid[0][1] = 5;
assert.deepEqual(grid, [[0, 5], [0, 0]]);
assert.notEqual(grid[0], grid[1]); // two different arrays
assert.deepEqual(makeZeroGrid(3, 0), [[], [], []]);
assert.deepEqual(makeZeroGrid(0, 4), []); // additional test: no rows at all
console.log('Solution 11: all tests passed');
```

**Approach:** The bug was that `Array(cols).fill(0)` ran only once. `Array.from({ length: rows }, recipe)` calls its recipe once for every slot, so every call builds a new row. Filling a single row with `0` is safe, because numbers are copied by value. The trap is filling an array with an **array**.

**Dry run (call `makeZeroGrid(2, 2)`):**

| Step | What happens | Outer array |
|---|---|---|
| 1 | recipe runs for slot 0: new row `[0, 0]` (call it A) | `[A, _]` |
| 2 | recipe runs for slot 1: another new row `[0, 0]` (call it B) | `[A, B]` |
| 3 | `grid[0][1] = 5` changes only A | `[[0, 5], [0, 0]]` |

**Time complexity:** O(R * C). Every cell is written once.

**Space complexity:** O(R * C) for the returned grid; auxiliary space beyond it is O(1).

**Edge cases:** `cols = 0` gives `rows` empty rows; `rows = 0` gives `[]`.

**Additional test:** `makeZeroGrid(0, 4)` returns `[]` (asserted above).

### Solution 12: Main Diagonal Sum

```js
const assert = require('node:assert/strict');

function mainDiagonalSum(square) {
  let total = 0;
  for (let i = 0; i < square.length; i += 1) {
    total += square[i][i]; // on this diagonal the row equals the column
  }
  return total;
}

assert.equal(mainDiagonalSum([[1, 2], [3, 5]]), 6);
assert.equal(mainDiagonalSum([[2, 0, 7], [0, 5, 0], [1, 0, 9]]), 16);
assert.equal(mainDiagonalSum([]), 0);
assert.equal(mainDiagonalSum([[-4]]), -4); // additional test: one cell, negative
console.log('Solution 12: all tests passed');
```

**Approach:** The main diagonal cells are exactly those with equal row and column numbers, so a single counter `i` gives both. That is `n` reads instead of the `n * n` that a double loop with an `if (row === col)` would make.

**Dry run (call `mainDiagonalSum([[2, 0, 7], [0, 5, 0], [1, 0, 9]])`):**

| Step | `i` | cell read | `total` |
|---|---|---|---|
| start | | | 0 |
| 1 | 0 | `square[0][0]` = 2 | 2 |
| 2 | 1 | `square[1][1]` = 5 | 7 |
| 3 | 2 | `square[2][2]` = 9 | 16 |

**Time complexity:** O(n) for an `n`-by-`n` grid. One read per row.

**Space complexity:** O(1) auxiliary. One running total.

**Edge cases:** The empty grid skips the loop and returns `0`; a one-cell grid returns that cell, even when it is negative.

**Additional test:** `mainDiagonalSum([[-4]])` returns `-4` (asserted above).

### Solution 13: Anti-Diagonal Sum

```js
const assert = require('node:assert/strict');

function antiDiagonalSum(square) {
  const n = square.length;
  let total = 0;
  for (let i = 0; i < n; i += 1) {
    total += square[i][n - 1 - i]; // row + column is always n - 1 here
  }
  return total;
}

assert.equal(antiDiagonalSum([[1, 2], [3, 5]]), 5);
assert.equal(antiDiagonalSum([[2, 0, 7], [0, 5, 0], [1, 0, 9]]), 13);
assert.equal(antiDiagonalSum([[4]]), 4);
assert.equal(antiDiagonalSum([]), 0); // additional test: empty grid
console.log('Solution 13: all tests passed');
```

**Approach:** The anti-diagonal starts in the top-right corner and moves one column left for each row down, so row plus column is always `n - 1`. For row `i` the column is therefore `n - 1 - i`. The `- 1` appears because columns are counted from 0.

**Dry run (call `antiDiagonalSum([[2, 0, 7], [0, 5, 0], [1, 0, 9]])`, so `n = 3`):**

| Step | `i` | column `n - 1 - i` | cell read | `total` |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | 0 | 2 | `square[0][2]` = 7 | 7 |
| 2 | 1 | 1 | `square[1][1]` = 5 | 12 |
| 3 | 2 | 0 | `square[2][0]` = 1 | 13 |

**Time complexity:** O(n). One read per row.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `[]` gives `0`; a 1-by-1 grid returns its single cell. The centre cell of an odd-sized grid belongs to both diagonals (problem 22 deals with that).

**Additional test:** `antiDiagonalSum([])` returns `0` (asserted above).

### Solution 14: The Richest Row

```js
const assert = require('node:assert/strict');

function richestRowIndex(grid) {
  let bestRow = 0;
  let bestTotal = -1; // totals are never negative, so any row beats this
  for (let row = 0; row < grid.length; row += 1) {
    let total = 0;
    for (let col = 0; col < grid[row].length; col += 1) {
      total += grid[row][col];
    }
    if (total > bestTotal) {
      bestTotal = total;
      bestRow = row;
    }
  }
  return bestRow;
}

assert.equal(richestRowIndex([[1, 2], [5, 5], [3, 0]]), 1);
assert.equal(richestRowIndex([[4, 4], [8, 0]]), 0);
assert.equal(richestRowIndex([[7]]), 0);
assert.equal(richestRowIndex([[0, 0], [0, 1], [1, 0]]), 1); // additional test: tie for best
console.log('Solution 14: all tests passed');
```

**Approach:** Total each row as in problem 4, and remember the best total and the row that gave it. The comparison is strictly greater, so a later row with the same total never replaces an earlier one. `bestTotal` starts at `-1` because the constraints say totals are never negative.

**Dry run (call `richestRowIndex([[1, 2], [5, 5], [3, 0]])`):**

| Step | `row` | `total` | beats `bestTotal`? | `bestRow` | `bestTotal` |
|---|---|---|---|---|---|
| start | | | | 0 | -1 |
| 1 | 0 | 3 | yes | 0 | 3 |
| 2 | 1 | 10 | yes | 1 | 10 |
| 3 | 2 | 3 | no | 1 | 10 |

**Time complexity:** O(R * C). Every cell is added once.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single row returns `0`. Ties go to the first row because of the strict `>`.

**Additional test:** rows `[0, 0]`, `[0, 1]`, `[1, 0]` give `1`: rows 1 and 2 tie and the earlier one wins (asserted above).

### Solution 15: Is It a Proper Rectangle?

```js
const assert = require('node:assert/strict');

function isRectangular(grid) {
  if (grid.length === 0) {
    return true; // no rows can disagree
  }
  const width = grid[0].length;
  for (let row = 1; row < grid.length; row += 1) {
    if (grid[row].length !== width) {
      return false;
    }
  }
  return true;
}

assert.equal(isRectangular([[1, 2], [3, 4]]), true);
assert.equal(isRectangular([[1, 2], [3]]), false);
assert.equal(isRectangular([]), true);
assert.equal(isRectangular([[], []]), true); // additional test: equal empty rows
assert.equal(isRectangular([[1], [2], [3, 4]]), false); // the odd row is last
console.log('Solution 15: all tests passed');
```

**Approach:** The first row sets the expected width, and every other row is checked against it. We can return `false` at the first row that differs, and `true` only after all rows passed. The loop starts at row 1 because row 0 is compared with itself.

**Dry run (call `isRectangular([[1], [2], [3, 4]])`):**

| Step | `row` | `grid[row].length` | `width` | same? |
|---|---|---|---|---|
| start | | | 1 | |
| 1 | 1 | 1 | 1 | yes |
| 2 | 2 | 2 | 1 | no, `return false` |

**Time complexity:** O(R). Only row lengths are read, not cells.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `[]` is rectangular; `[[], []]` is rectangular with zero columns; a single row is always rectangular.

**Additional test:** `isRectangular([[], []])` returns `true` (asserted above).

### Solution 16: Flatten by Hand

```js
const assert = require('node:assert/strict');

function flattenGrid(grid) {
  const flat = [];
  for (const row of grid) {
    for (const value of row) {
      flat.push(value);
    }
  }
  return flat;
}

assert.deepEqual(flattenGrid([[1, 2], [3, 4]]), [1, 2, 3, 4]);
assert.deepEqual(flattenGrid([[1], [], [2, 3]]), [1, 2, 3]);
assert.deepEqual(flattenGrid([]), []);

const grid = [[5, 6], [7]]; // additional test: the input is left unchanged
assert.deepEqual(flattenGrid(grid), [5, 6, 7]);
assert.deepEqual(grid, [[5, 6], [7]]);
console.log('Solution 16: all tests passed');
```

**Approach:** Row-major order is exactly what two nested `for...of` loops produce: all of row 0, then all of row 1, and so on. Each value is pushed to the end of a new list. Empty rows add nothing, so jagged input needs no special code.

**Dry run (call `flattenGrid([[1], [], [2, 3]])`):**

| Step | `row` | `value` | `flat` |
|---|---|---|---|
| start | | | `[]` |
| 1 | `[1]` | 1 | `[1]` |
| 2 | `[]` | (no values) | `[1]` |
| 3 | `[2, 3]` | 2 | `[1, 2]` |
| 4 | `[2, 3]` | 3 | `[1, 2, 3]` |

**Time complexity:** O(R * C) for a rectangular grid, or O(total cells) for a jagged one.

**Space complexity:** O(total cells) for the output; auxiliary space beyond it is O(1).

**Edge cases:** `[]` and rows that are empty both work; the original grid is not modified.

**Additional test:** after flattening `[[5, 6], [7]]` the grid is still `[[5, 6], [7]]` (asserted above).

### Solution 17: Grid With a Border

```js
const assert = require('node:assert/strict');

function makeBorderGrid(rows, cols) {
  const grid = [];
  for (let row = 0; row < rows; row += 1) {
    const newRow = [];
    for (let col = 0; col < cols; col += 1) {
      const onBorder = row === 0 || row === rows - 1 || col === 0 || col === cols - 1;
      newRow.push(onBorder ? 1 : 0);
    }
    grid.push(newRow);
  }
  return grid;
}

assert.deepEqual(makeBorderGrid(3, 4), [[1, 1, 1, 1], [1, 0, 0, 1], [1, 1, 1, 1]]);
assert.deepEqual(makeBorderGrid(1, 3), [[1, 1, 1]]);
assert.deepEqual(makeBorderGrid(0, 0), []);
assert.deepEqual(makeBorderGrid(4, 4), [[1, 1, 1, 1], [1, 0, 0, 1], [1, 0, 0, 1], [1, 1, 1, 1]]); // additional test
console.log('Solution 17: all tests passed');
```

**Approach:** Each cell is decided from its address alone. It is on the border if it is in the first or last row, or in the first or last column. Because counting starts at 0 the last row is `rows - 1` and the last column `cols - 1`. A new row is created for every pass of the outer loop.

**Dry run (call `makeBorderGrid(3, 4)`, middle row only):**

| `row` | `col` | `onBorder` because | pushed |
|---|---|---|---|
| 1 | 0 | `col === 0` | 1 |
| 1 | 1 | none of the four conditions | 0 |
| 1 | 2 | none of the four conditions | 0 |
| 1 | 3 | `col === cols - 1` | 1 |

Rows 0 and 2 are all ones because `row === 0` and `row === rows - 1`.

**Time complexity:** O(R * C). Every cell is decided once.

**Space complexity:** O(R * C) for the output; auxiliary space beyond it is O(1).

**Edge cases:** A single row or single column is all ones. `rows = 0` returns `[]`.

**Additional test:** `makeBorderGrid(4, 4)` has a 2-by-2 block of zeros in the middle (asserted above).

### Solution 18: Multiplication Table Grid

```js
const assert = require('node:assert/strict');

function makeTimesTable(size) {
  const grid = [];
  for (let row = 0; row < size; row += 1) {
    const newRow = [];
    for (let col = 0; col < size; col += 1) {
      newRow.push((row + 1) * (col + 1)); // indexes start at 0, the table starts at 1
    }
    grid.push(newRow);
  }
  return grid;
}

assert.deepEqual(makeTimesTable(3), [[1, 2, 3], [2, 4, 6], [3, 6, 9]]);
assert.deepEqual(makeTimesTable(1), [[1]]);
assert.deepEqual(makeTimesTable(0), []);
const table = makeTimesTable(5); // additional test: a larger cell and symmetry
assert.equal(table[4][4], 25);
assert.equal(table[1][3], table[3][1]);
console.log('Solution 18: all tests passed');
```

**Approach:** The value of a cell depends only on its row and column numbers, so we can compute it while building the row. Adding 1 to both indexes shifts the 0-based counters to the 1-based table.

**Dry run (call `makeTimesTable(3)`):**

| `row` | `col` | `(row + 1) * (col + 1)` | `newRow` after |
|---|---|---|---|
| 0 | 0 | 1 * 1 = 1 | `[1]` |
| 0 | 1 | 1 * 2 = 2 | `[1, 2]` |
| 0 | 2 | 1 * 3 = 3 | `[1, 2, 3]` |
| 1 | 0 to 2 | 2, 4, 6 | `[2, 4, 6]` |
| 2 | 0 to 2 | 3, 6, 9 | `[3, 6, 9]` |

**Time complexity:** O(size * size). One multiplication per cell.

**Space complexity:** O(size * size) for the output; auxiliary space beyond it is O(1).

**Edge cases:** Size 0 returns `[]`; size 1 returns `[[1]]`.

**Additional test:** `makeTimesTable(5)[4][4]` is `25`, and the table equals its own transpose: `table[1][3] === table[3][1]` (asserted above).

### Solution 19: Build an Identity Matrix

```js
const assert = require('node:assert/strict');

function makeIdentity(size) {
  const grid = [];
  for (let row = 0; row < size; row += 1) {
    const newRow = [];
    for (let col = 0; col < size; col += 1) {
      newRow.push(row === col ? 1 : 0);
    }
    grid.push(newRow);
  }
  return grid;
}

assert.deepEqual(makeIdentity(3), [[1, 0, 0], [0, 1, 0], [0, 0, 1]]);
assert.deepEqual(makeIdentity(1), [[1]]);
assert.deepEqual(makeIdentity(0), []);
const identity = makeIdentity(2); // additional test: the rows are separate arrays
identity[0][1] = 9;
assert.deepEqual(identity, [[1, 9], [0, 1]]);
console.log('Solution 19: all tests passed');
```

**Approach:** A cell is on the main diagonal exactly when its row equals its column. While building each row we push `1` for that one column and `0` for the others. A fresh `newRow` per pass keeps the rows independent.

**Dry run (call `makeIdentity(3)`):**

| `row` | `col` 0 | `col` 1 | `col` 2 | `newRow` |
|---|---|---|---|---|
| 0 | `0 === 0` push 1 | push 0 | push 0 | `[1, 0, 0]` |
| 1 | push 0 | `1 === 1` push 1 | push 0 | `[0, 1, 0]` |
| 2 | push 0 | push 0 | `2 === 2` push 1 | `[0, 0, 1]` |

**Time complexity:** O(n * n) for size `n`. Every cell is written once.

**Space complexity:** O(n * n) for the output; auxiliary space beyond it is O(1).

**Edge cases:** Size 0 returns `[]`; size 1 returns `[[1]]`.

**Additional test:** changing `identity[0][1]` to `9` leaves row 1 as `[0, 1]` (asserted above).

### Solution 20: Is It an Identity Matrix?

```js
const assert = require('node:assert/strict');

function isIdentityMatrix(grid) {
  const size = grid.length;
  for (let row = 0; row < size; row += 1) {
    if (grid[row].length !== size) {
      return false; // not square
    }
    for (let col = 0; col < size; col += 1) {
      const expected = row === col ? 1 : 0;
      if (grid[row][col] !== expected) {
        return false;
      }
    }
  }
  return true;
}

assert.equal(isIdentityMatrix([[1, 0], [0, 1]]), true);
assert.equal(isIdentityMatrix([[1, 0], [1, 1]]), false);
assert.equal(isIdentityMatrix([[1, 0, 0], [0, 1, 0]]), false);
assert.equal(isIdentityMatrix([[1]]), true);
assert.equal(isIdentityMatrix([[2]]), false); // additional test: the diagonal must be 1
assert.equal(isIdentityMatrix([[1, 0], [0, 1], [0, 0]]), false); // too many rows
console.log('Solution 20: all tests passed');
```

**Approach:** Compute what each cell *should* be (`1` on the diagonal, otherwise `0`) and compare. The first cell that disagrees settles the answer, so we return `false` at once. A row whose length differs from the number of rows means the grid is not square, which is also a failure.

**Dry run (call `isIdentityMatrix([[1, 0], [1, 1]])`):**

| Step | `row` | `col` | `expected` | cell | verdict |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 | 1 | ok |
| 2 | 0 | 1 | 0 | 0 | ok |
| 3 | 1 | 0 | 0 | 1 | differs: `return false` |

**Time complexity:** O(n * n) in the worst case, where `n` is the number of rows; it stops early on a failure.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A 1-by-1 grid is the identity only if it holds `1`. A grid with more rows than columns fails at the first row whose length differs from the row count.

**Additional test:** `isIdentityMatrix([[2]])` returns `false` (asserted above).

### Solution 21: Transpose a Rectangle

```js
const assert = require('node:assert/strict');

function transposeGrid(grid) {
  if (grid.length === 0) {
    return [];
  }
  const result = [];
  for (let col = 0; col < grid[0].length; col += 1) {
    const newRow = []; // one column of the original becomes one new row
    for (let row = 0; row < grid.length; row += 1) {
      newRow.push(grid[row][col]);
    }
    result.push(newRow);
  }
  return result;
}

assert.deepEqual(transposeGrid([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]]);
assert.deepEqual(transposeGrid([[1, 2, 3]]), [[1], [2], [3]]);
assert.deepEqual(transposeGrid([]), []);
assert.deepEqual(transposeGrid([[], []]), []); // additional test: rows without cells

const original = [[1, 2], [3, 4]]; // transposing twice gives the original back
assert.deepEqual(transposeGrid(transposeGrid(original)), original);
console.log('Solution 21: all tests passed');
```

**Approach:** Each row of the answer is one column of the original, so the outer loop runs over the original's **columns** and the inner loop reads down the rows. The answer has `C` rows of `R` cells each, so the dimensions swap. A new `newRow` per column keeps the answer's rows separate, and the original is only read.

**Dry run (call `transposeGrid([[1, 2, 3], [4, 5, 6]])`):**

| Step | `col` | `row` | cell read | `newRow` | `result` |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 | `[1]` | `[]` |
| 2 | 0 | 1 | 4 | `[1, 4]` | `[]` |
| push | 0 | | | | `[[1, 4]]` |
| 3 to 4 | 1 | 0, 1 | 2, 5 | `[2, 5]` | `[[1, 4], [2, 5]]` |
| 5 to 6 | 2 | 0, 1 | 3, 6 | `[3, 6]` | `[[1, 4], [2, 5], [3, 6]]` |

**Time complexity:** O(R * C). Every cell is copied once.

**Space complexity:** O(R * C) for the new grid; auxiliary space beyond it is O(1).

**Edge cases:** `[]` is answered before `grid[0]` is read; `[[], []]` has zero columns, so the outer loop never runs and the result is `[]`.

**Additional test:** `transposeGrid([[], []])` returns `[]`, and transposing twice returns the original values (asserted above).

### Solution 22: Both Diagonals, Centre Once

```js
const assert = require('node:assert/strict');

function bothDiagonalsSum(square) {
  const n = square.length;
  let total = 0;
  for (let i = 0; i < n; i += 1) {
    total += square[i][i];
    if (i !== n - 1 - i) {
      total += square[i][n - 1 - i]; // skip when both diagonals hit the same cell
    }
  }
  return total;
}

assert.equal(bothDiagonalsSum([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), 25);
assert.equal(bothDiagonalsSum([[1, 2], [3, 4]]), 10);
assert.equal(bothDiagonalsSum([[5]]), 5);
assert.equal(bothDiagonalsSum([]), 0);
const four = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]; // additional test
assert.equal(bothDiagonalsSum(four), 68);
console.log('Solution 22: all tests passed');
```

**Approach:** Row `i` has one cell on each diagonal, at columns `i` and `n - 1 - i`. These are the same cell only when `i === n - 1 - i`, which happens in the middle row of an odd-sized grid. In that row the second addition is skipped, so the centre is counted once. An even-sized grid has no such row.

**Dry run (call `bothDiagonalsSum([[1, 2, 3], [4, 5, 6], [7, 8, 9]])`, so `n = 3`):**

| Step | `i` | main cell | `n - 1 - i` | anti cell added? | `total` |
|---|---|---|---|---|---|
| start | | | | | 0 |
| 1 | 0 | 1 | 2 | yes, 3 | 4 |
| 2 | 1 | 5 | 1 | no (same cell as main) | 9 |
| 3 | 2 | 9 | 0 | yes, 7 | 25 |

**Time complexity:** O(n). One or two reads per row.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `[]` returns `0`; a 1-by-1 grid has one cell that is on both diagonals and counts once.

**Additional test:** the 4-by-4 grid with `1` to `16` gives `34 + 34 = 68`, because even sizes have no shared cell (asserted above).

### Solution 23: Symmetric or Not

```js
const assert = require('node:assert/strict');

function isSymmetricMatrix(grid) {
  const size = grid.length;
  for (let row = 0; row < size; row += 1) {
    if (grid[row].length !== size) {
      return false; // not square, so reading grid[col][row] could fail
    }
  }
  for (let row = 0; row < size; row += 1) {
    for (let col = row + 1; col < size; col += 1) {
      if (grid[row][col] !== grid[col][row]) {
        return false;
      }
    }
  }
  return true;
}

assert.equal(isSymmetricMatrix([[1, 2, 3], [2, 5, 4], [3, 4, 9]]), true);
assert.equal(isSymmetricMatrix([[1, 2], [3, 1]]), false);
assert.equal(isSymmetricMatrix([[1, 2, 3], [2, 5, 4]]), false);
assert.equal(isSymmetricMatrix([[7]]), true);
assert.equal(isSymmetricMatrix([]), true);
assert.equal(isSymmetricMatrix([[1, 2], [2]]), false); // additional test: jagged rows
console.log('Solution 23: all tests passed');
```

**Approach:** First make sure the grid is square, because the check reads `grid[col][row]` and that cell must exist. Then compare each pair of mirror cells once: starting the inner loop at `row + 1` visits only the cells above the diagonal. The diagonal cells mirror themselves, and a pair `(row, col)` and `(col, row)` is the same pair seen from either side.

**Dry run (call `isSymmetricMatrix([[1, 2], [3, 1]])`):**

| Step | check | values | result |
|---|---|---|---|
| 1 | every row has length 2 | yes | go on |
| 2 | `row = 0`, `col = 1`: `grid[0][1]` vs `grid[1][0]` | 2 vs 3 | differ: `return false` |

**Time complexity:** O(n * n) in the worst case for `n` rows. About half the cells are compared.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `[]` skips both loops and returns `true`; a 1-by-1 grid has no pair to compare; a jagged grid fails the squareness check.

**Additional test:** `isSymmetricMatrix([[1, 2], [2]])` returns `false` (asserted above).

### Solution 24: Copy a Grid

```js
const assert = require('node:assert/strict');

function copyGrid(grid) {
  const result = [];
  for (const row of grid) {
    result.push(row.slice()); // a new array for every row
  }
  return result;
}

const original = [[1, 2], [3, 4]];
const copy = copyGrid(original);
copy[0][0] = 99;
assert.deepEqual(original, [[1, 2], [3, 4]]);
assert.deepEqual(copy, [[99, 2], [3, 4]]);
assert.deepEqual(copyGrid([]), []);
assert.notEqual(copyGrid(original)[1], original[1]); // additional test: rows are not shared
console.log('Solution 24: all tests passed');
```

**Approach:** A grid is arrays inside an array, so a safe copy needs a new outer array **and** a new array for every row. `row.slice()` makes a copy of one row of simple values. Writing into a copied row now touches only the copy.

**Dry run (call `copyGrid([[1, 2], [3, 4]])`):**

| Step | `row` | `row.slice()` | `result` |
|---|---|---|---|
| start | | | `[]` |
| 1 | `[1, 2]` (original row 0) | new array `[1, 2]` | `[[1, 2]]` |
| 2 | `[3, 4]` (original row 1) | new array `[3, 4]` | `[[1, 2], [3, 4]]` |

**Time complexity:** O(R * C). Every cell is copied once.

**Space complexity:** O(R * C) for the copy; auxiliary space beyond it is O(1).

**Edge cases:** `[]` returns `[]`. This copy is only safe for cells that are numbers, strings or booleans; if the cells were themselves arrays or objects they would still be shared (the next topic covers that).

**Additional test:** a fresh copy's row 1 is a different array from `original[1]` (asserted above).

#### Improved approach: `map`

```js
const assert = require('node:assert/strict');

function copyGrid(grid) {
  return grid.map((row) => row.slice());
}

const original = [[1, 2], [3, 4]];
const copy = copyGrid(original);
copy[1][1] = 0;
assert.deepEqual(original, [[1, 2], [3, 4]]);
assert.deepEqual(copy, [[1, 2], [3, 0]]);
assert.deepEqual(copyGrid([]), []);
console.log('Solution 24 (map): all tests passed');
```

**Trade-offs:** `map` builds the outer array for you and says "one new row for each row" in a single line. The loop version shows every step, which is clearer while you are learning. Both are O(R * C) time and give the same result.

### Solution 25: Swap Two Columns

```js
const assert = require('node:assert/strict');

function swapColumns(grid, colA, colB) {
  for (let row = 0; row < grid.length; row += 1) {
    const spare = grid[row][colA]; // keep one value safe before overwriting it
    grid[row][colA] = grid[row][colB];
    grid[row][colB] = spare;
  }
}

const grid = [[1, 2, 3], [4, 5, 6]];
swapColumns(grid, 0, 2);
assert.deepEqual(grid, [[3, 2, 1], [6, 5, 4]]);

const same = [[1, 2], [3, 4]];
swapColumns(same, 1, 1);
assert.deepEqual(same, [[1, 2], [3, 4]]);

const tall = [[1, 2], [3, 4], [5, 6]]; // additional test: more rows than columns
swapColumns(tall, 0, 1);
assert.deepEqual(tall, [[2, 1], [4, 3], [6, 5]]);
assert.equal(swapColumns([], 0, 0), undefined);
console.log('Solution 25: all tests passed');
```

**Approach:** A column lives in every row, so the swap happens once per row. In each row we need a spare variable: without it the second line would overwrite a value the third line still needs. The function changes the grid it receives and returns nothing, which is why the tests look at the grid afterwards.

**Dry run (call `swapColumns(grid, 0, 2)` on `[[1, 2, 3], [4, 5, 6]]`):**

| Step | `row` | `spare` | after `grid[row][colA] = grid[row][colB]` | after `grid[row][colB] = spare` |
|---|---|---|---|---|
| 1 | 0 | 1 | `[3, 2, 3]` | `[3, 2, 1]` |
| 2 | 1 | 4 | `[6, 5, 6]` | `[6, 5, 4]` |

**Time complexity:** O(R). One swap per row, regardless of the width.

**Space complexity:** O(1) auxiliary. The spare variable only.

**Edge cases:** Equal columns swap a value with itself, so nothing changes. An empty grid has no rows, so the loop does nothing.

**Additional test:** a 3-by-2 grid swapped at columns 0 and 1 gives `[[2, 1], [4, 3], [6, 5]]` (asserted above).

### Solution 26: Spot the Shared Rows

```js
const assert = require('node:assert/strict');

function hasSharedRows(grid) {
  for (let first = 0; first < grid.length; first += 1) {
    for (let second = first + 1; second < grid.length; second += 1) {
      if (grid[first] === grid[second]) {
        return true; // the very same array sits in two slots
      }
    }
  }
  return false;
}

const row = [0, 0];
assert.equal(hasSharedRows([row, row]), true);
assert.equal(hasSharedRows([[0, 0], [0, 0]]), false);
assert.equal(hasSharedRows([]), false);
assert.equal(hasSharedRows(Array(3).fill([])), true);
assert.equal(hasSharedRows(Array.from({ length: 3 }, () => [])), false);
assert.equal(hasSharedRows([row, [1, 1], row]), true); // additional test: not neighbours
console.log('Solution 26: all tests passed');
```

**Approach:** `===` on two arrays asks "is this the very same array?", not "do they hold equal values?". Comparing every pair of rows therefore finds exactly the rows that are shared. The inner loop starts at `first + 1` so that each pair is looked at once and no row is compared with itself.

**Dry run (call `hasSharedRows([row, [1, 1], row])`):**

| Step | `first` | `second` | same array? |
|---|---|---|---|
| 1 | 0 | 1 | no (`row` vs a different array) |
| 2 | 0 | 2 | yes, `return true` |

**Time complexity:** O(R * R) for `R` rows, because every pair is compared. No cell is read.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `[]` and a one-row grid have no pairs, so the answer is `false`. The shared rows do not have to be neighbours.

**Additional test:** `[row, [1, 1], row]` returns `true` (asserted above).

#### Improved approach: a `Set` of rows already seen

```js
const assert = require('node:assert/strict');

function hasSharedRows(grid) {
  const seen = new Set(); // a Set compares objects by identity, not by contents
  for (const row of grid) {
    if (seen.has(row)) {
      return true;
    }
    seen.add(row);
  }
  return false;
}

const row = [0, 0];
assert.equal(hasSharedRows([row, [1, 1], row]), true);
assert.equal(hasSharedRows([[0, 0], [0, 0]]), false);
assert.equal(hasSharedRows([]), false);
console.log('Solution 26 (Set): all tests passed');
```

**Trade-offs:** Each row is looked up in the `Set` once, so the time drops from O(R * R) to O(R), at the cost of O(R) extra memory for the `Set`. For a grid of a few hundred rows either is instant; the `Set` version matters when `R` is large.

### Solution 27: Is This Cell Inside?

```js
const assert = require('node:assert/strict');

function isInsideGrid(grid, row, col) {
  // The row checks come first: if they fail, && stops before grid[0] is read.
  return row >= 0 && row < grid.length && col >= 0 && col < grid[0].length;
}

const grid = [[1, 2, 3], [4, 5, 6]];
assert.equal(isInsideGrid(grid, 1, 2), true);
assert.equal(isInsideGrid(grid, 2, 0), false);
assert.equal(isInsideGrid(grid, 0, -1), false);
assert.equal(isInsideGrid([], 0, 0), false);
assert.equal(isInsideGrid(grid, 0, 3), false); // additional test: one past the last column
assert.equal(isInsideGrid(grid, -1, 0), false);
console.log('Solution 27: all tests passed');
```

**Approach:** An address is inside when the row is in `0 .. rows - 1` and the column is in `0 .. cols - 1`. That makes four comparisons joined with `&&`. The order matters for the empty grid: `row < grid.length` is `false` for every row, so `&&` stops and `grid[0].length` is never evaluated.

**Dry run (call `isInsideGrid(grid, 0, -1)` on the 2-by-3 grid):**

| Step | test | value |
|---|---|---|
| 1 | `row >= 0` (0 >= 0) | `true` |
| 2 | `row < grid.length` (0 < 2) | `true` |
| 3 | `col >= 0` (-1 >= 0) | `false`, so the result is `false` |

**Time complexity:** O(1). Four comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `[]` returns `false` without an error; the first and last valid indexes return `true`; one past either end returns `false`.

**Additional test:** `isInsideGrid(grid, 0, 3)` returns `false` because the last column is `2` (asserted above).

### Solution 28: Neighbour Total

```js
const assert = require('node:assert/strict');

const DIRECTIONS = [
  [-1, 0], // up
  [1, 0], // down
  [0, -1], // left
  [0, 1], // right
];

function neighbourTotal(grid, row, col) {
  let total = 0;
  for (const [rowStep, colStep] of DIRECTIONS) {
    const nextRow = row + rowStep;
    const nextCol = col + colStep;
    const isInside = nextRow >= 0 && nextRow < grid.length && nextCol >= 0 && nextCol < grid[0].length;
    if (isInside) {
      total += grid[nextRow][nextCol];
    }
  }
  return total;
}

const grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
assert.equal(neighbourTotal(grid, 1, 1), 20);
assert.equal(neighbourTotal(grid, 0, 0), 6);
assert.equal(neighbourTotal([[5]], 0, 0), 0);
assert.equal(neighbourTotal(grid, 2, 1), 21); // additional test: bottom edge
assert.equal(neighbourTotal([[1, 2, 3]], 0, 1), 4); // a one-row grid: left and right only
console.log('Solution 28: all tests passed');
```

**Approach:** Each direction is a pair of steps to add to the row and the column. For every direction we compute the candidate address, and read it only if it is inside the grid. The cell's own value is never added because none of the four steps is `[0, 0]`.

**Dry run (call `neighbourTotal(grid, 0, 0)`):**

| Direction | candidate `(nextRow, nextCol)` | inside? | `total` |
|---|---|---|---|
| up | (-1, 0) | no | 0 |
| down | (1, 0) | yes, value 4 | 4 |
| left | (0, -1) | no | 4 |
| right | (0, 1) | yes, value 2 | 6 |

**Time complexity:** O(1). Always four directions, whatever the grid size.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-cell grid has no neighbours and returns `0`; a corner uses two; an edge cell uses three.

**Additional test:** the bottom-edge cell `(2, 1)` has neighbours `5`, `7` and `9`, total `21` (asserted above).

### Solution 29: Parse a Text Grid

```js
const assert = require('node:assert/strict');

function parseTextGrid(lines) {
  const grid = [];
  for (const line of lines) {
    grid.push(line.split('')); // one array of characters per line
  }
  return grid;
}

assert.deepEqual(parseTextGrid(['#.#', '...']), [['#', '.', '#'], ['.', '.', '.']]);
assert.deepEqual(parseTextGrid(['ab']), [['a', 'b']]);
assert.deepEqual(parseTextGrid([]), []);

const lines = ['#.', '..']; // additional test: the grid can be changed, the input stays as it was
const grid = parseTextGrid(lines);
grid[1][1] = 'S';
assert.deepEqual(grid, [['#', '.'], ['.', 'S']]);
assert.deepEqual(lines, ['#.', '..']);
console.log('Solution 29: all tests passed');
```

**Approach:** `line.split('')` cuts a string into an array of its characters, which is a row we are allowed to change. One such row per line makes the grid. Strings stay unchanged, so the input is not touched.

**Dry run (call `parseTextGrid(['#.#', '...'])`):**

| Step | `line` | `line.split('')` | `grid` |
|---|---|---|---|
| start | | | `[]` |
| 1 | `'#.#'` | `['#', '.', '#']` | `[['#', '.', '#']]` |
| 2 | `'...'` | `['.', '.', '.']` | `[['#', '.', '#'], ['.', '.', '.']]` |

**Time complexity:** O(R * C), one step per character.

**Space complexity:** O(R * C) for the grid; auxiliary space beyond it is O(1).

**Edge cases:** `[]` gives `[]`; an empty string gives an empty row.

**Additional test:** after `grid[1][1] = 'S'` the input lines are unchanged (asserted above).

### Solution 30: Snake Fill

```js
const assert = require('node:assert/strict');

function makeSnakeGrid(rows, cols) {
  const grid = [];
  for (let row = 0; row < rows; row += 1) {
    const newRow = [];
    for (let col = 0; col < cols; col += 1) {
      if (row % 2 === 0) {
        newRow.push(row * cols + 1 + col); // left to right
      } else {
        newRow.push(row * cols + cols - col); // right to left
      }
    }
    grid.push(newRow);
  }
  return grid;
}

assert.deepEqual(makeSnakeGrid(3, 4), [[1, 2, 3, 4], [8, 7, 6, 5], [9, 10, 11, 12]]);
assert.deepEqual(makeSnakeGrid(2, 2), [[1, 2], [4, 3]]);
assert.deepEqual(makeSnakeGrid(0, 5), []);
assert.deepEqual(makeSnakeGrid(4, 1), [[1], [2], [3], [4]]); // additional test: one column
console.log('Solution 30: all tests passed');
```

**Approach:** Row `r` always holds the numbers from `r * cols + 1` to `r * cols + cols`. In an even row they run left to right, so column `col` gets `r * cols + 1 + col`. In an odd row they run right to left, so column `0` gets the row's largest number `r * cols + cols`, and each step right subtracts one.

**Dry run (call `makeSnakeGrid(3, 4)`, rows 0 and 1):**

| `row` | `col` | parity | formula | value |
|---|---|---|---|---|
| 0 | 0 | even | `0 * 4 + 1 + 0` | 1 |
| 0 | 3 | even | `0 * 4 + 1 + 3` | 4 |
| 1 | 0 | odd | `1 * 4 + 4 - 0` | 8 |
| 1 | 1 | odd | `1 * 4 + 4 - 1` | 7 |
| 1 | 3 | odd | `1 * 4 + 4 - 3` | 5 |

**Time complexity:** O(R * C). Every cell is computed once.

**Space complexity:** O(R * C) for the output; auxiliary space beyond it is O(1).

**Edge cases:** A one-column grid is just `1, 2, 3, ...` because direction does not matter; `rows = 0` returns `[]`.

**Additional test:** `makeSnakeGrid(4, 1)` returns `[[1], [2], [3], [4]]` (asserted above).

### Solution 31: Count the Peaks

```js
const assert = require('node:assert/strict');

const DIRECTIONS = [
  [-1, 0], // up
  [1, 0], // down
  [0, -1], // left
  [0, 1], // right
];

function countPeaks(grid) {
  let peaks = 0;
  for (let row = 0; row < grid.length; row += 1) {
    for (let col = 0; col < grid[row].length; col += 1) {
      let isPeak = true;
      for (const [rowStep, colStep] of DIRECTIONS) {
        const nextRow = row + rowStep;
        const nextCol = col + colStep;
        const isInside = nextRow >= 0 && nextRow < grid.length && nextCol >= 0 && nextCol < grid[0].length;
        if (isInside && grid[nextRow][nextCol] >= grid[row][col]) {
          isPeak = false; // a neighbour is at least as high
        }
      }
      if (isPeak) {
        peaks += 1;
      }
    }
  }
  return peaks;
}

assert.equal(countPeaks([[1, 2, 1], [2, 9, 2], [1, 2, 1]]), 1);
assert.equal(countPeaks([[5, 1], [1, 5]]), 2);
assert.equal(countPeaks([[3, 3]]), 0);
assert.equal(countPeaks([[7]]), 1); // additional test: no neighbours at all
assert.equal(countPeaks([]), 0);
console.log('Solution 31: all tests passed');
```

**Approach:** Judge every cell on its own. A cell stays a peak only if no existing neighbour is greater than or equal to it, so one bad neighbour is enough to disqualify it (the comparison is `>=` because the peak must be **strictly** higher). Neighbours outside the grid are skipped by the boundary check, so they never disqualify anything.

**Dry run (call `countPeaks([[5, 1], [1, 5]])`):**

| Cell | neighbours that exist | any neighbour `>=` cell? | `peaks` after |
|---|---|---|---|
| (0, 0) = 5 | down 1, right 1 | no | 1 |
| (0, 1) = 1 | down 5, left 5 | yes | 1 |
| (1, 0) = 1 | up 5, right 5 | yes | 1 |
| (1, 1) = 5 | up 1, left 1 | no | 2 |

**Time complexity:** O(R * C). Four neighbour checks per cell is a constant.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A one-cell grid has no neighbours and is a peak; equal neighbours prevent a peak; `[]` has no cells.

**Additional test:** `countPeaks([[7]])` returns `1` (asserted above).

### Solution 32: Minesweeper Hints

```js
const assert = require('node:assert/strict');

const EIGHT_DIRECTIONS = [
  [-1, -1], [-1, 0], [-1, 1],
  [0, -1], [0, 1],
  [1, -1], [1, 0], [1, 1],
];

function mineHints(lines) {
  const result = [];
  for (let row = 0; row < lines.length; row += 1) {
    let newLine = '';
    for (let col = 0; col < lines[row].length; col += 1) {
      if (lines[row][col] === '*') {
        newLine += '*';
        continue; // a mine stays a mine
      }
      let mines = 0;
      for (const [rowStep, colStep] of EIGHT_DIRECTIONS) {
        const nextRow = row + rowStep;
        const nextCol = col + colStep;
        const isInside = nextRow >= 0 && nextRow < lines.length && nextCol >= 0 && nextCol < lines[0].length;
        if (isInside && lines[nextRow][nextCol] === '*') {
          mines += 1;
        }
      }
      newLine += String(mines);
    }
    result.push(newLine);
  }
  return result;
}

assert.deepEqual(mineHints(['*..', '...', '..*']), ['*10', '121', '01*']);
assert.deepEqual(mineHints(['.']), ['0']);
assert.deepEqual(mineHints([]), []);
assert.deepEqual(mineHints(['**', '**']), ['**', '**']); // additional test: only mines
assert.deepEqual(mineHints(['.*.']), ['1*1']); // a single row
console.log('Solution 32: all tests passed');
```

**Approach:** Strings can be read by index, so we leave `lines` as it is and build each answer line as text. A mine is copied. For any other square, a loop over the eight steps counts the neighbours that exist and are mines. The count is turned into a one-character string and appended.

**Dry run (the centre square, row 1 and col 1, of `['*..', '...', '..*']`):**

| Step `(rowStep, colStep)` | neighbour address | inside? | holds `'*'`? | `mines` |
|---|---|---|---|---|
| (-1, -1) | (0, 0) | yes | yes | 1 |
| (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0) | (0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1) | yes | no | 1 |
| (1, 1) | (2, 2) | yes | yes | 2 |

The centre line character is `'2'`.

**Time complexity:** O(R * C). Eight neighbour checks per square is a constant.

**Space complexity:** O(R * C) for the output; auxiliary space beyond it is O(1).

**Edge cases:** `[]` returns `[]`; a board with no mines shows only `'0'`; a board of only mines is unchanged.

**Additional test:** `mineHints(['.*.'])` returns `['1*1']` (asserted above).

### Solution 33: Blur the Image

```js
const assert = require('node:assert/strict');

function blurGrid(grid) {
  const result = [];
  for (let row = 0; row < grid.length; row += 1) {
    const newRow = [];
    for (let col = 0; col < grid[row].length; col += 1) {
      let sum = 0;
      let count = 0;
      for (let nearRow = row - 1; nearRow <= row + 1; nearRow += 1) {
        for (let nearCol = col - 1; nearCol <= col + 1; nearCol += 1) {
          const isInside = nearRow >= 0 && nearRow < grid.length && nearCol >= 0 && nearCol < grid[0].length;
          if (isInside) {
            sum += grid[nearRow][nearCol]; // always reads the ORIGINAL grid
            count += 1;
          }
        }
      }
      newRow.push(Math.floor(sum / count));
    }
    result.push(newRow);
  }
  return result;
}

assert.deepEqual(blurGrid([[0, 0, 0], [0, 9, 0], [0, 0, 0]]), [[2, 1, 2], [1, 1, 1], [2, 1, 2]]);
assert.deepEqual(blurGrid([[10]]), [[10]]);
assert.deepEqual(blurGrid([]), []);
assert.deepEqual(blurGrid([[4, 8]]), [[6, 6]]); // additional test: a single row

const original = [[0, 9], [0, 0]];
blurGrid(original);
assert.deepEqual(original, [[0, 9], [0, 0]]); // the input is not changed
console.log('Solution 33: all tests passed');
```

**Approach:** For every cell, two small loops run over the 3-by-3 block of nearby addresses. Addresses outside the grid are skipped, and both `sum` and `count` grow only for real cells, so corners and edges are averaged over fewer cells. The result goes into a **new** grid. If each answer were written back into `grid` immediately, the next cell's average would mix old and new values.

**Dry run (corner cell `(0, 0)` of `[[0, 0, 0], [0, 9, 0], [0, 0, 0]]`):**

| `nearRow`, `nearCol` | inside? | value | `sum` | `count` |
|---|---|---|---|---|
| (-1, -1), (-1, 0), (-1, 1), (0, -1) | no | | 0 | 0 |
| (0, 0) | yes | 0 | 0 | 1 |
| (0, 1) | yes | 0 | 0 | 2 |
| (1, -1) | no | | 0 | 2 |
| (1, 0) | yes | 0 | 0 | 3 |
| (1, 1) | yes | 9 | 9 | 4 |

`Math.floor(9 / 4)` is `2`, so the new corner is `2`.

**Time complexity:** O(R * C). Nine block cells per cell is a constant.

**Space complexity:** O(R * C) for the new grid; auxiliary space beyond it is O(1).

**Edge cases:** A one-cell grid averages itself; in a single row every block has at most three cells; `[]` returns `[]`.

**Additional test:** `blurGrid([[4, 8]])` returns `[[6, 6]]`, and the input grid stays as it was (asserted above).

### Solution 34: Robot on a Walled Grid

```js
const assert = require('node:assert/strict');

function walkRobot(lines, commands) {
  let row = 0;
  let col = 0;
  for (let r = 0; r < lines.length; r += 1) {
    for (let c = 0; c < lines[r].length; c += 1) {
      if (lines[r][c] === 'S') {
        row = r;
        col = c;
      }
    }
  }
  const moves = { U: [-1, 0], D: [1, 0], L: [0, -1], R: [0, 1] };
  for (const command of commands) {
    const [rowStep, colStep] = moves[command];
    const nextRow = row + rowStep;
    const nextCol = col + colStep;
    const isInside = nextRow >= 0 && nextRow < lines.length && nextCol >= 0 && nextCol < lines[0].length;
    if (isInside && lines[nextRow][nextCol] !== '#') {
      row = nextRow;
      col = nextCol;
    }
  }
  return [row, col];
}

const map = ['S..', '.#.', '...'];
assert.deepEqual(walkRobot(map, 'DDRR'), [2, 2]);
assert.deepEqual(walkRobot(map, 'RRR'), [0, 2]);
assert.deepEqual(walkRobot(map, 'DR'), [1, 0]);
assert.deepEqual(walkRobot(map, ''), [0, 0]); // additional test: no commands
assert.deepEqual(walkRobot(['.S'], 'LLR'), [0, 1]); // blocked by the left edge, then back
console.log('Solution 34: all tests passed');
```

**Approach:** First find `'S'` by scanning every address. Then each command is a small simulation step: look up its `[rowStep, colStep]`, compute the target address, and move only if the target is inside the map and not a wall. Otherwise the robot simply stays, which is what "skip the step" means. Nothing is searched here, the robot just follows its commands.

**Dry run (call `walkRobot(map, 'DR')`):**

| Step | command | target | inside and not `'#'`? | position |
|---|---|---|---|---|
| start | | | | (0, 0) |
| 1 | `D` | (1, 0) | yes (`'.'`) | (1, 0) |
| 2 | `R` | (1, 1) | no (it is `'#'`) | (1, 0) |

**Time complexity:** O(R * C + K) for `K` commands: one scan to find the start, then constant work per command.

**Space complexity:** O(1) auxiliary. The `moves` table has four fixed entries.

**Edge cases:** No commands returns the start. Moves off the edge or into walls are ignored without error.

**Additional test:** `walkRobot(['.S'], 'LLR')` returns `[0, 1]`: left to column 0, the second `L` leaves the map and is skipped, then right again (asserted above).

### Solution 35: Reshape a List into a Grid

```js
const assert = require('node:assert/strict');

function reshapeList(values, rows, cols) {
  if (values.length !== rows * cols) {
    return null;
  }
  const grid = [];
  for (let row = 0; row < rows; row += 1) {
    const newRow = [];
    for (let col = 0; col < cols; col += 1) {
      newRow.push(values[row * cols + col]); // reading-order position of (row, col)
    }
    grid.push(newRow);
  }
  return grid;
}

assert.deepEqual(reshapeList([1, 2, 3, 4, 5, 6], 2, 3), [[1, 2, 3], [4, 5, 6]]);
assert.deepEqual(reshapeList([1, 2, 3, 4, 5, 6], 3, 2), [[1, 2], [3, 4], [5, 6]]);
assert.equal(reshapeList([1, 2, 3], 2, 2), null);
assert.deepEqual(reshapeList([], 0, 0), []);
assert.deepEqual(reshapeList([9, 8, 7], 3, 1), [[9], [8], [7]]); // additional test: a single column
assert.equal(reshapeList([1, 2, 3, 4], 1, 3), null);
console.log('Solution 35: all tests passed');
```

**Approach:** If the list is not exactly as long as the number of cells, the shape is impossible, so we say so with `null`. Otherwise each row holds the next `cols` values, and the cell `(row, col)` sits at position `row * cols + col`: `row` full rows of `cols` values come before it, and then `col` more values.

**Dry run (call `reshapeList([1, 2, 3, 4, 5, 6], 2, 3)`):**

| Step | `row` | `col` | position `row * 3 + col` | value pushed |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 1 |
| 2 | 0 | 1 | 1 | 2 |
| 3 | 0 | 2 | 2 | 3 |
| 4 | 1 | 0 | 3 | 4 |
| 5 | 1 | 1 | 4 | 5 |
| 6 | 1 | 2 | 5 | 6 |

**Time complexity:** O(R * C). Each value is placed once.

**Space complexity:** O(R * C) for the new grid; auxiliary space beyond it is O(1).

**Edge cases:** An empty list with `0` by `0` gives `[]`; a wrong size gives `null` before any work is done.

**Additional test:** `reshapeList([9, 8, 7], 3, 1)` returns `[[9], [8], [7]]` (asserted above).

### Solution 36: Tic-Tac-Toe Winner

```js
const assert = require('node:assert/strict');

function ticTacToeWinner(board) {
  const size = board.length;
  const lines = [];
  for (let row = 0; row < size; row += 1) {
    lines.push(board[row]);
  }
  for (let col = 0; col < size; col += 1) {
    const column = [];
    for (let row = 0; row < size; row += 1) {
      column.push(board[row][col]);
    }
    lines.push(column);
  }
  const mainDiagonal = [];
  const antiDiagonal = [];
  for (let i = 0; i < size; i += 1) {
    mainDiagonal.push(board[i][i]);
    antiDiagonal.push(board[i][size - 1 - i]);
  }
  lines.push(mainDiagonal, antiDiagonal);

  for (const line of lines) {
    const first = line[0];
    if (first === '.') {
      continue; // a line of empty squares is not a win
    }
    let allSame = true;
    for (const cell of line) {
      if (cell !== first) {
        allSame = false;
      }
    }
    if (allSame) {
      return first;
    }
  }
  return null;
}

assert.equal(ticTacToeWinner([['X', 'X', 'X'], ['O', 'O', '.'], ['.', '.', '.']]), 'X');
assert.equal(ticTacToeWinner([['O', 'X', '.'], ['O', 'X', '.'], ['O', '.', 'X']]), 'O');
assert.equal(ticTacToeWinner([['X', 'O', '.'], ['O', 'X', '.'], ['.', '.', 'X']]), 'X');
assert.equal(ticTacToeWinner([['X', 'O'], ['O', 'X']]), 'X');
assert.equal(ticTacToeWinner([['X', 'O'], ['.', 'O']]), 'O');
assert.equal(ticTacToeWinner([['X', 'O', 'X'], ['O', 'X', 'O'], ['O', 'X', 'O']]), null); // additional test: full, no winner
assert.equal(ticTacToeWinner([['.', '.'], ['.', '.']]), null);
assert.equal(ticTacToeWinner([['X']]), 'X');
console.log('Solution 36: all tests passed');
```

**Approach:** Every possible winning line is a group of `n` cells: `n` rows, `n` columns and two diagonals. We gather all of them as small arrays, then check each one: its first cell must not be `'.'` and every other cell must equal the first. The first complete line found names the winner. The rows are the grid's own row arrays; the columns and diagonals have to be collected cell by cell.

**Dry run (the third example, whose main diagonal wins):**

| Line checked | cells | verdict |
|---|---|---|
| row 0 | `X O .` | `O` differs from `X` |
| row 1 | `O X .` | differs |
| row 2 | `. . X` | starts with `'.'`, skip |
| column 0 | `X O .` | differs |
| column 1 | `O X .` | differs |
| column 2 | `. . X` | skip |
| main diagonal | `X X X` | all the same: `return 'X'` |

**Time complexity:** O(n * n) for an `n`-by-`n` board. Every cell is copied into at most three lines and checked.

**Space complexity:** O(n * n) auxiliary for the `2n + 2` collected lines.

**Edge cases:** A 1-by-1 board with `'X'` is a win; a full board without a line gives `null`; an empty board gives `null` because every line starts with `'.'`.

**Additional test:** a full board with no complete line returns `null` (asserted above).

### Solution 37: Magic Square Check

```js
const assert = require('node:assert/strict');

function isMagicSquare(grid) {
  const size = grid.length;
  for (const row of grid) {
    if (row.length !== size) {
      return false; // not square
    }
  }
  let target = 0;
  for (let col = 0; col < size; col += 1) {
    target += grid[0][col]; // every other sum must match the first row's sum
  }

  let mainDiagonal = 0;
  let antiDiagonal = 0;
  for (let i = 0; i < size; i += 1) {
    let rowTotal = 0;
    let columnTotal = 0;
    for (let j = 0; j < size; j += 1) {
      rowTotal += grid[i][j];
      columnTotal += grid[j][i];
    }
    if (rowTotal !== target || columnTotal !== target) {
      return false;
    }
    mainDiagonal += grid[i][i];
    antiDiagonal += grid[i][size - 1 - i];
  }
  return mainDiagonal === target && antiDiagonal === target;
}

assert.equal(isMagicSquare([[2, 7, 6], [9, 5, 1], [4, 3, 8]]), true);
assert.equal(isMagicSquare([[1, 2], [3, 4]]), false);
assert.equal(isMagicSquare([[5]]), true);
assert.equal(isMagicSquare([[2, 7, 6], [9, 5, 1], [4, 3, 9]]), false);
assert.equal(isMagicSquare([[1, 2, 3], [4, 5, 6]]), false); // not square
assert.equal(isMagicSquare([[1, 2, 3], [3, 1, 2], [2, 3, 1]]), false); // additional test: only the diagonal fails
assert.equal(isMagicSquare([[1, 1], [1, 1]]), true);
console.log('Solution 37: all tests passed');
```

**Approach:** Check squareness first, so that `grid[j][i]` always exists. The sum of row 0 is the target. One loop over `i` then computes the total of row `i` (reading `grid[i][j]`) and the total of column `i` (reading `grid[j][i]`, the same cells with the indexes swapped), and compares both with the target. The same loop adds up the two diagonals, which are compared at the end.

**Dry run (call `isMagicSquare([[1, 2, 3], [3, 1, 2], [2, 3, 1]])`, target `6`):**

| `i` | `rowTotal` | `columnTotal` | both equal 6? | diagonals so far |
|---|---|---|---|---|
| 0 | 6 | 1 + 3 + 2 = 6 | yes | main 1, anti 3 |
| 1 | 6 | 2 + 1 + 3 = 6 | yes | main 2, anti 4 |
| 2 | 6 | 3 + 2 + 1 = 6 | yes | main 3, anti 6 |

After the loop `mainDiagonal` is `3`, not `6`, so the function returns `false`.

**Time complexity:** O(n * n). Each cell is read twice (once for its row, once for its column).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A 1-by-1 grid is magic; a non-square grid fails the first check; a grid whose rows and columns agree can still fail on a diagonal.

**Additional test:** the grid `[[1, 2, 3], [3, 1, 2], [2, 3, 1]]` has all row and column sums `6` but diagonal `3`, so it is `false` (asserted above).

### Solution 38: Toeplitz Matrix

```js
const assert = require('node:assert/strict');

function isToeplitz(grid) {
  for (let row = 1; row < grid.length; row += 1) {
    for (let col = 1; col < grid[row].length; col += 1) {
      if (grid[row][col] !== grid[row - 1][col - 1]) {
        return false; // this diagonal changes value here
      }
    }
  }
  return true;
}

assert.equal(isToeplitz([[1, 2, 3], [4, 1, 2], [5, 4, 1]]), true);
assert.equal(isToeplitz([[1, 2], [2, 2]]), false);
assert.equal(isToeplitz([[1, 2, 3, 4], [5, 1, 2, 3]]), true);
assert.equal(isToeplitz([]), true);
assert.equal(isToeplitz([[1, 2, 3]]), true); // additional test: one row, nothing to compare
assert.equal(isToeplitz([[1], [2], [3]]), true);
assert.equal(isToeplitz([[1, 2, 3], [4, 1, 2], [5, 4, 9]]), false); // a change deep in a diagonal
console.log('Solution 38: all tests passed');
```

**Approach:** A diagonal is constant exactly when each of its cells equals the previous cell on the same diagonal. The previous cell of `(row, col)` is `(row - 1, col - 1)`. Cells in row 0 or column 0 start their diagonal and have no previous cell, so both loops start at `1`. A grid with one row or one column has nothing to compare.

**Dry run (call `isToeplitz([[1, 2], [2, 2]])`):**

| Step | `row` | `col` | `grid[row][col]` | `grid[row - 1][col - 1]` | verdict |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 2 | `grid[0][0]` = 1 | differ: `return false` |

**Time complexity:** O(R * C) in the worst case. Each cell is compared once.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `[]`, a single row and a single column are all `true` because the loops compare nothing.

**Additional test:** `[[1, 2, 3], [4, 1, 2], [5, 4, 9]]` returns `false` because the last diagonal changes from `1` to `9` (asserted above).

### Solution 39: Zero the Cross

```js
const assert = require('node:assert/strict');

function zeroTheCross(grid) {
  if (grid.length === 0) {
    return [];
  }
  const rowHasZero = new Array(grid.length).fill(false);
  const colHasZero = new Array(grid[0].length).fill(false);

  for (let row = 0; row < grid.length; row += 1) {
    for (let col = 0; col < grid[row].length; col += 1) {
      if (grid[row][col] === 0) {
        rowHasZero[row] = true; // record the zero, change nothing yet
        colHasZero[col] = true;
      }
    }
  }

  const result = [];
  for (let row = 0; row < grid.length; row += 1) {
    const newRow = [];
    for (let col = 0; col < grid[row].length; col += 1) {
      newRow.push(rowHasZero[row] || colHasZero[col] ? 0 : grid[row][col]);
    }
    result.push(newRow);
  }
  return result;
}

assert.deepEqual(zeroTheCross([[1, 2, 3], [4, 0, 6], [7, 8, 9]]), [[1, 0, 3], [0, 0, 0], [7, 0, 9]]);
assert.deepEqual(zeroTheCross([[0, 1], [2, 3]]), [[0, 0], [0, 3]]);
assert.deepEqual(zeroTheCross([[1, 2], [3, 4]]), [[1, 2], [3, 4]]);
assert.deepEqual(zeroTheCross([]), []);

const original = [[1, 0], [2, 3]]; // additional test: the input is not changed
assert.deepEqual(zeroTheCross(original), [[0, 0], [2, 0]]);
assert.deepEqual(original, [[1, 0], [2, 3]]);
console.log('Solution 39: all tests passed');
```

**Approach:** Zeroing while scanning would create new zeros that look exactly like original ones, so the work is split in two passes. Pass 1 only **marks**: `rowHasZero[row]` and `colHasZero[col]` become `true` for every original zero. Pass 2 **builds** a new grid in which a cell is `0` if its row or its column is marked. The flag arrays hold only booleans, so `fill(false)` is safe here.

**Dry run (call `zeroTheCross([[0, 1], [2, 3]])`):**

| Step | what happens | `rowHasZero` | `colHasZero` |
|---|---|---|---|
| start | | `[false, false]` | `[false, false]` |
| pass 1, cell (0, 0) is 0 | mark row 0 and column 0 | `[true, false]` | `[true, false]` |
| pass 2, row 0 | both cells have a marked row: `0, 0` | | |
| pass 2, row 1 | cell (1, 0): column 0 marked, `0`; cell (1, 1): neither marked, keep `3` | | |

The result is `[[0, 0], [0, 3]]`.

**Time complexity:** O(R * C) for the two passes.

**Space complexity:** O(R + C) for the flags, plus O(R * C) for the new grid.

**Edge cases:** `[]` returns `[]`; a grid without zeros is copied unchanged; several zeros in one row mark that row once.

**Additional test:** `[[1, 0], [2, 3]]` becomes `[[0, 0], [2, 0]]`, and the input is untouched (asserted above).

### Solution 40: Count the Cell Reads

```js
const assert = require('node:assert/strict');

function countDiagonalSteps(square) {
  const n = square.length;

  let scanSum = 0;
  let scanSteps = 0;
  for (let row = 0; row < n; row += 1) {
    for (let col = 0; col < n; col += 1) {
      scanSteps += 1; // every cell is visited, wanted or not
      if (row === col) {
        scanSum += square[row][col];
      }
    }
  }

  let directSum = 0;
  let directSteps = 0;
  for (let i = 0; i < n; i += 1) {
    directSteps += 1;
    directSum += square[i][i];
  }

  assert.equal(scanSum, directSum); // both methods must agree
  return { sum: directSum, scanSteps, directSteps };
}

assert.deepEqual(countDiagonalSteps([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), { sum: 15, scanSteps: 9, directSteps: 3 });
assert.deepEqual(countDiagonalSteps([[4]]), { sum: 4, scanSteps: 1, directSteps: 1 });
assert.deepEqual(countDiagonalSteps([]), { sum: 0, scanSteps: 0, directSteps: 0 });

const big = Array.from({ length: 100 }, () => Array(100).fill(1)); // additional test: 100 by 100
assert.deepEqual(countDiagonalSteps(big), { sum: 100, scanSteps: 10000, directSteps: 100 });
console.log('Solution 40: all tests passed');
```

**Approach:** The scan treats the diagonal as "the cells where `row === col`" and finds them by testing all `n * n` cells. The direct method uses what we know about their addresses, `(i, i)`, and visits only `n`. A counter incremented inside each loop body measures the work. The scan's counter goes in the **inner** loop, because that body runs once per cell.

**Dry run (call `countDiagonalSteps` on the 3-by-3 grid, scan part):**

| `row` | `col` values visited | `scanSteps` after | cells added |
|---|---|---|---|
| 0 | 0, 1, 2 | 3 | `1` (at col 0) |
| 1 | 0, 1, 2 | 6 | `5` (at col 1) |
| 2 | 0, 1, 2 | 9 | `9` (at col 2) |

The direct loop runs for `i = 0, 1, 2`, so `directSteps` is `3`, and both sums are `15`.

**Time complexity:** O(n * n) for this function, because it runs the scan too. The scan alone is O(n * n) and the direct loop alone is O(n), where `n` is the number of rows. Doubling `n` quadruples the scan's steps but only doubles the direct loop's.

**Space complexity:** O(1) auxiliary. A few counters.

**Edge cases:** `[]` runs nothing; a 1-by-1 grid has equal counts; the assertion inside the function guards that the two methods give the same sum.

**Additional test:** a 100-by-100 grid of ones gives `scanSteps` of `10000` against `directSteps` of `100` (asserted above).

### Solution 41: Matrix Multiplication

```js
const assert = require('node:assert/strict');

function multiplyMatrices(left, right) {
  const leftColumns = left[0].length;
  if (leftColumns !== right.length) {
    return null; // inner sizes must match
  }
  const rightColumns = right[0].length;
  const product = [];
  for (let i = 0; i < left.length; i += 1) {
    const newRow = [];
    for (let j = 0; j < rightColumns; j += 1) {
      let total = 0;
      for (let k = 0; k < leftColumns; k += 1) {
        total += left[i][k] * right[k][j]; // row i of left, column j of right
      }
      newRow.push(total);
    }
    product.push(newRow);
  }
  return product;
}

assert.deepEqual(multiplyMatrices([[1, 2], [3, 4]], [[5, 6], [7, 8]]), [[19, 22], [43, 50]]);
assert.deepEqual(multiplyMatrices([[1, 2, 3]], [[1], [2], [3]]), [[14]]);
assert.equal(multiplyMatrices([[1, 2]], [[1, 2]]), null);
const identity = [[1, 0], [0, 1]]; // additional test: the identity changes nothing
assert.deepEqual(multiplyMatrices([[7, 8], [9, 10]], identity), [[7, 8], [9, 10]]);
assert.deepEqual(multiplyMatrices([[1], [2], [3]], [[4, 5]]), [[4, 5], [8, 10], [12, 15]]);
console.log('Solution 41: all tests passed');
```

**Approach:** The answer has one row per row of `left` and one column per column of `right`. Each answer cell is a **dot product**: the cells of row `i` of `left` multiplied one by one with the cells of column `j` of `right`, then added. The third index `k` runs along that row and down that column, which is why `k` is a column of `left` and a row of `right`; the two ranges are equal exactly when the sizes fit.

**Dry run (cell `(0, 0)` of `[[1, 2], [3, 4]]` times `[[5, 6], [7, 8]]`):**

| `i` | `j` | `k` | `left[i][k] * right[k][j]` | `total` |
|---|---|---|---|---|
| 0 | 0 | | | 0 |
| 0 | 0 | 0 | `1 * 5` | 5 |
| 0 | 0 | 1 | `2 * 7` | 19 |

`19` is pushed into the new row. The cell `(0, 1)` repeats with column 1: `1 * 6 + 2 * 8 = 22`, and so on.

**Time complexity:** O(a * b * c) for `left` of size `a` by `b` and `right` of size `b` by `c`. Three nested loops.

**Space complexity:** O(a * c) for the product; auxiliary space beyond it is O(1).

**Edge cases:** Mismatched sizes return `null` before any work; a column times a row gives a full grid; a 1-by-1 times a 1-by-1 is one multiplication.

**Additional test:** multiplying by the 2-by-2 identity returns the same values (asserted above).

### Solution 42: Collect the Anti-Diagonals

```js
const assert = require('node:assert/strict');

function groupAntiDiagonals(grid) {
  if (grid.length === 0 || grid[0].length === 0) {
    return [];
  }
  const groupCount = grid.length + grid[0].length - 1;
  const groups = Array.from({ length: groupCount }, () => []); // separate arrays
  for (let row = 0; row < grid.length; row += 1) {
    for (let col = 0; col < grid[row].length; col += 1) {
      groups[row + col].push(grid[row][col]);
    }
  }
  return groups;
}

assert.deepEqual(groupAntiDiagonals([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [[1], [2, 4], [3, 5, 7], [6, 8], [9]]);
assert.deepEqual(groupAntiDiagonals([[1, 2, 3, 4], [5, 6, 7, 8]]), [[1], [2, 5], [3, 6], [4, 7], [8]]);
assert.deepEqual(groupAntiDiagonals([]), []);
assert.deepEqual(groupAntiDiagonals([[1], [2], [3]]), [[1], [2], [3]]); // additional test: one column
assert.deepEqual(groupAntiDiagonals([[7, 8]]), [[7], [8]]);
console.log('Solution 42: all tests passed');
```

**Approach:** Moving one step down-left keeps `row + col` the same, so every cell of an anti-diagonal shares that sum, and the sum runs from `0` (top-left) to `rows + cols - 2` (bottom-right): `rows + cols - 1` groups. We create the groups with `Array.from(..., () => [])`, **not** `fill([])`, so that each group is its own array. Visiting cells in reading order means rows increase, so each group is automatically listed from the top downwards.

**Dry run (call on `[[1, 2, 3], [4, 5, 6], [7, 8, 9]]`, first cells):**

| Step | `row` | `col` | `row + col` | groups after |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | `[[1], [], [], [], []]` |
| 2 | 0 | 1 | 1 | `[[1], [2], [], [], []]` |
| 3 | 0 | 2 | 2 | `[[1], [2], [3], [], []]` |
| 4 | 1 | 0 | 1 | `[[1], [2, 4], [3], [], []]` |
| 5 | 1 | 1 | 2 | `[[1], [2, 4], [3, 5], [], []]` |

The remaining four cells continue the pattern until the groups are `[[1], [2, 4], [3, 5, 7], [6, 8], [9]]`.

**Time complexity:** O(R * C). Every cell is placed once.

**Space complexity:** O(R * C) for the groups.

**Edge cases:** `[]` is handled before the count `rows + cols - 1` (which would be negative); a single column gives one group per cell.

**Additional test:** `[[1], [2], [3]]` gives `[[1], [2], [3]]` because each cell has a different `row + col` (asserted above).

### Solution 43: Valid Mini-Sudoku

```js
const assert = require('node:assert/strict');

function isValidMiniSudoku(grid) {
  const rowSeen = Array.from({ length: 4 }, () => new Set());
  const colSeen = Array.from({ length: 4 }, () => new Set());
  const boxSeen = Array.from({ length: 4 }, () => new Set());
  for (let row = 0; row < 4; row += 1) {
    for (let col = 0; col < 4; col += 1) {
      const digit = grid[row][col];
      if (digit === 0) {
        continue; // empty cells are ignored
      }
      const box = Math.floor(row / 2) * 2 + Math.floor(col / 2);
      if (rowSeen[row].has(digit) || colSeen[col].has(digit) || boxSeen[box].has(digit)) {
        return false;
      }
      rowSeen[row].add(digit);
      colSeen[col].add(digit);
      boxSeen[box].add(digit);
    }
  }
  return true;
}

assert.equal(isValidMiniSudoku([[1, 2, 0, 0], [3, 4, 0, 0], [0, 0, 1, 2], [0, 0, 3, 4]]), true);
assert.equal(isValidMiniSudoku([[1, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]), false);
assert.equal(isValidMiniSudoku([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]), false);
assert.equal(isValidMiniSudoku([[1, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]]), false); // additional test: column
assert.equal(isValidMiniSudoku([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]), true);
assert.equal(isValidMiniSudoku([[1, 2, 3, 4], [3, 4, 1, 2], [2, 1, 4, 3], [4, 3, 2, 1]]), true);
console.log('Solution 43: all tests passed');
```

**Approach:** Every cell belongs to one row, one column and one box, and each of these 12 groups needs its own memory of the digits seen so far: a `Set`. The sets are created with `Array.from(..., () => new Set())`, so no two groups share a set (the same trap as with rows). The box number `Math.floor(row / 2) * 2 + Math.floor(col / 2)` numbers the boxes `0` to `3` in reading order. A digit already in any of its three sets is a repeat.

**Dry run (call on the third example, with `1` at `(0, 0)` and `(1, 1)`):**

| Cell | digit | box | repeat in row, column or box? | action |
|---|---|---|---|---|
| (0, 0) | 1 | `0 * 2 + 0 = 0` | no, all sets empty | add 1 to row 0, column 0, box 0 |
| (1, 1) | 1 | `0 * 2 + 0 = 0` | row 1: no; column 1: no; box 0: **yes** | `return false` |

(The zero cells in between are skipped.)

**Time complexity:** O(1) for the fixed 4-by-4 board (16 cells); for an `n`-by-`n` board the same method is O(n * n).

**Space complexity:** O(1) for the fixed board: 12 sets with at most 4 digits each.

**Edge cases:** An empty board is valid; a full valid board is valid; a repeat in only a row, only a column or only a box is each caught by its own set.

**Additional test:** two `1`s in column 0 (rows 0 and 2) are caught by `colSeen[0]` (asserted above).

### Solution 44: Game of Life Step

```js
const assert = require('node:assert/strict');

const EIGHT_DIRECTIONS = [
  [-1, -1], [-1, 0], [-1, 1],
  [0, -1], [0, 1],
  [1, -1], [1, 0], [1, 1],
];

function countLiveNeighbours(grid, row, col) {
  let live = 0;
  for (const [rowStep, colStep] of EIGHT_DIRECTIONS) {
    const nextRow = row + rowStep;
    const nextCol = col + colStep;
    const isInside = nextRow >= 0 && nextRow < grid.length && nextCol >= 0 && nextCol < grid[0].length;
    if (isInside && grid[nextRow][nextCol] === 1) {
      live += 1;
    }
  }
  return live;
}

function nextLifeStep(grid) {
  const result = [];
  for (let row = 0; row < grid.length; row += 1) {
    const newRow = [];
    for (let col = 0; col < grid[row].length; col += 1) {
      const neighbours = countLiveNeighbours(grid, row, col); // always from the OLD grid
      if (grid[row][col] === 1) {
        newRow.push(neighbours === 2 || neighbours === 3 ? 1 : 0);
      } else {
        newRow.push(neighbours === 3 ? 1 : 0);
      }
    }
    result.push(newRow);
  }
  return result;
}

assert.deepEqual(nextLifeStep([[0, 0, 0], [1, 1, 1], [0, 0, 0]]), [[0, 1, 0], [0, 1, 0], [0, 1, 0]]);
assert.deepEqual(nextLifeStep([[1, 1], [1, 1]]), [[1, 1], [1, 1]]);
assert.deepEqual(nextLifeStep([[0, 0, 0], [0, 1, 0], [0, 0, 0]]), [[0, 0, 0], [0, 0, 0], [0, 0, 0]]);
assert.deepEqual(nextLifeStep([]), []);

const blinker = [[0, 1, 0], [0, 1, 0], [0, 1, 0]]; // additional test: two steps return to the start
assert.deepEqual(nextLifeStep(nextLifeStep(blinker)), blinker);
assert.deepEqual(blinker, [[0, 1, 0], [0, 1, 0], [0, 1, 0]]); // the input is unchanged
console.log('Solution 44: all tests passed');
```

**Approach:** Every cell's fate depends on the **old** generation, so the answer is written into a new grid while the old grid is only read. A helper counts live neighbours with the eight-direction loop and a boundary check, so cells outside the grid count as dead. Then the rules are two cases: a live cell survives with 2 or 3 live neighbours, and a dead cell is born with exactly 3.

**Dry run (the first example's centre column, cells `(0, 1)`, `(1, 1)`, `(1, 0)`):**

| Cell | alive now | live neighbours (old grid) | rule | new value |
|---|---|---|---|---|
| (0, 1) | 0 | `(1, 0)`, `(1, 1)`, `(1, 2)` = 3 | dead with 3 is born | 1 |
| (1, 1) | 1 | `(1, 0)`, `(1, 2)` = 2 | live with 2 survives | 1 |
| (1, 0) | 1 | `(1, 1)` = 1 | live with 1 dies | 0 |

**Time complexity:** O(R * C). Eight neighbour checks per cell is a constant.

**Space complexity:** O(R * C) for the new grid; auxiliary space beyond it is O(1).

**Edge cases:** `[]` returns `[]`; cells on edges and corners simply have fewer neighbours; the input grid is never modified.

**Additional test:** the vertical blinker is back to its original shape after two steps, and the input array is unchanged (asserted above).

### Solution 45: Connect Four Winner

```js
const assert = require('node:assert/strict');

const LINE_DIRECTIONS = [
  [0, 1], // right
  [1, 0], // down
  [1, 1], // down-right
  [1, -1], // down-left
];

function connectFourWinner(board) {
  for (let row = 0; row < board.length; row += 1) {
    for (let col = 0; col < board[row].length; col += 1) {
      const player = board[row][col];
      if (player === '.') {
        continue;
      }
      for (const [rowStep, colStep] of LINE_DIRECTIONS) {
        let length = 1;
        while (length < 4) {
          const nextRow = row + rowStep * length;
          const nextCol = col + colStep * length;
          const isInside = nextRow >= 0 && nextRow < board.length && nextCol >= 0 && nextCol < board[0].length;
          if (!isInside || board[nextRow][nextCol] !== player) {
            break;
          }
          length += 1;
        }
        if (length === 4) {
          return player;
        }
      }
    }
  }
  return null;
}

const empty = '.....'.split('');
assert.equal(connectFourWinner([empty, empty, empty, 'RRRR.'.split('')]), 'R');
assert.equal(
  connectFourWinner([
    'Y....'.split(''),
    'YR...'.split(''),
    'YR...'.split(''),
    'YRR..'.split(''),
  ]),
  'Y'
);
assert.equal(
  connectFourWinner([
    '...R.'.split(''),
    '..RY.'.split(''),
    '.RYY.'.split(''),
    'RYRY.'.split(''),
  ]),
  'R'
);
assert.equal(connectFourWinner([empty, empty, empty, empty]), null);
assert.equal(connectFourWinner([]), null);
assert.equal(connectFourWinner([['R', 'R', 'R', 'Y']]), null); // additional test: three in a row is not enough
console.log('Solution 45: all tests passed');
```

**Approach:** A line of four starts at some cell and goes in one direction. Using only right, down, down-right and down-left means every line is found from its first cell, and nothing is counted twice. From each non-empty cell and for each direction we extend a run of the same piece one step at a time; each step needs a boundary check, because the run may reach the edge. A run of length 4 wins.

**Dry run (the vertical example, start cell `(0, 0)` holding `'Y'`, direction down `[1, 0]`):**

| `length` | `nextRow`, `nextCol` | inside, same piece? | result |
|---|---|---|---|
| 1 | (1, 0) | yes, `'Y'` | `length` becomes 2 |
| 2 | (2, 0) | yes, `'Y'` | `length` becomes 3 |
| 3 | (3, 0) | yes, `'Y'` | `length` becomes 4 |

The loop ends with `length === 4`, so the function returns `'Y'`. (Earlier directions from `(0, 0)` stop at length 1.)

**Time complexity:** O(R * C). For each cell at most 4 directions and 3 steps each, a constant.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `[]` and an all-empty board give `null`; a board smaller than four in every direction can never have a winner; three in a row stops at the board edge or a different piece.

**Additional test:** `[['R', 'R', 'R', 'Y']]` returns `null` (asserted above).

### Solution 46: Count Battleships

```js
const assert = require('node:assert/strict');

function countBattleships(lines) {
  let ships = 0;
  for (let row = 0; row < lines.length; row += 1) {
    for (let col = 0; col < lines[row].length; col += 1) {
      if (lines[row][col] !== 'X') {
        continue;
      }
      const hasShipAbove = row > 0 && lines[row - 1][col] === 'X';
      const hasShipLeft = col > 0 && lines[row][col - 1] === 'X';
      if (!hasShipAbove && !hasShipLeft) {
        ships += 1; // this is the top-left cell of a ship
      }
    }
  }
  return ships;
}

assert.equal(countBattleships(['X..X', '...X', '...X']), 2);
assert.equal(countBattleships(['X.X', '...', 'X.X']), 4);
assert.equal(countBattleships(['XXX']), 1);
assert.equal(countBattleships([]), 0);
assert.equal(countBattleships(['X', 'X', '.', 'X']), 2); // additional test: vertical ships in one column
assert.equal(countBattleships(['...', '...']), 0);
console.log('Solution 46: all tests passed');
```

**Approach:** Each ship is a straight line, so exactly one of its cells has no ship cell above it and none to its left: the top-left end. We count those cells and ignore all others. The checks `row > 0` and `col > 0` come before reading the cell above or to the left, so the first row and first column never read outside the map. The map is only read, never changed.

**Dry run (call `countBattleships(['X..X', '...X', '...X'])`, the `'X'` cells only):**

| Cell | `'X'` above? | `'X'` to the left? | counted? | `ships` |
|---|---|---|---|---|
| (0, 0) | no (row 0) | no (col 0) | yes | 1 |
| (0, 3) | no (row 0) | no (`(0, 2)` is `'.'`) | yes | 2 |
| (1, 3) | yes | no | no | 2 |
| (2, 3) | yes | no | no | 2 |

**Time complexity:** O(R * C). Each cell is looked at once, with at most two extra reads.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `[]` and a map of only water give `0`; a ship along the first row or column is counted by its first cell; one-cell ships count once.

**Additional test:** `['X', 'X', '.', 'X']` gives `2`: a two-cell vertical ship and a one-cell ship (asserted above).

### Solution 47: Lucky Numbers

```js
const assert = require('node:assert/strict');

function luckyNumbers(grid) {
  const rowMin = [];
  for (let row = 0; row < grid.length; row += 1) {
    let smallest = grid[row][0];
    for (let col = 1; col < grid[row].length; col += 1) {
      if (grid[row][col] < smallest) {
        smallest = grid[row][col];
      }
    }
    rowMin.push(smallest);
  }

  const colMax = [];
  for (let col = 0; col < grid[0].length; col += 1) {
    let largest = grid[0][col];
    for (let row = 1; row < grid.length; row += 1) {
      if (grid[row][col] > largest) {
        largest = grid[row][col];
      }
    }
    colMax.push(largest);
  }

  const lucky = [];
  for (let row = 0; row < grid.length; row += 1) {
    for (let col = 0; col < grid[row].length; col += 1) {
      if (grid[row][col] === rowMin[row] && grid[row][col] === colMax[col]) {
        lucky.push(grid[row][col]);
      }
    }
  }
  return lucky;
}

assert.deepEqual(luckyNumbers([[3, 7, 8], [9, 11, 13], [15, 16, 17]]), [15]);
assert.deepEqual(luckyNumbers([[1, 10, 4, 2], [9, 3, 8, 7], [15, 16, 17, 12]]), [12]);
assert.deepEqual(luckyNumbers([[7, 8], [1, 2]]), [7]);
assert.deepEqual(luckyNumbers([[5]]), [5]);
assert.deepEqual(luckyNumbers([[1, 4], [3, 2]]), []); // additional test: no lucky number
console.log('Solution 47: all tests passed');
```

**Approach:** Testing each cell by scanning its row and column would re-read the same cells many times. Instead, summarise first: one pass per row for its minimum and one pass per column for its maximum, kept in `rowMin` and `colMax`. Then a cell is lucky exactly when it equals both summaries. Rows are the outer loop for the minimums, columns the outer loop for the maximums, because each result belongs to a row or to a column.

**Dry run (call `luckyNumbers([[7, 8], [1, 2]])`):**

| Step | result |
|---|---|
| `rowMin` | row 0: `7`; row 1: `1`, so `[7, 1]` |
| `colMax` | col 0: `max(7, 1) = 7`; col 1: `max(8, 2) = 8`, so `[7, 8]` |
| cell (0, 0) = 7 | equals `rowMin[0]` (7) and `colMax[0]` (7): lucky |
| cell (0, 1) = 8 | `rowMin[0]` is 7, not 8 |
| cell (1, 0) = 1 | equals `rowMin[1]`, but `colMax[0]` is 7 |
| cell (1, 1) = 2 | `rowMin[1]` is 1, not 2 |

The answer is `[7]`.

**Time complexity:** O(R * C). Three passes over the cells.

**Space complexity:** O(R + C) for the two summary arrays, plus the answer.

**Edge cases:** A one-cell grid is lucky; some grids (as in the additional test) have none; because all numbers are distinct, equality with the minimum and maximum is unambiguous.

**Additional test:** `[[1, 4], [3, 2]]` has row minimums `[1, 2]` and column maximums `[3, 4]`, and no cell matches both, so the result is `[]` (asserted above).

### Solution 48: Best Block Sum

```js
const assert = require('node:assert/strict');

function bestBlockSum(grid, size) {
  if (grid.length === 0 || size > grid.length || size > grid[0].length) {
    return null;
  }
  let best = null;
  for (let top = 0; top + size <= grid.length; top += 1) {
    for (let left = 0; left + size <= grid[0].length; left += 1) {
      let sum = 0;
      for (let row = top; row < top + size; row += 1) {
        for (let col = left; col < left + size; col += 1) {
          sum += grid[row][col];
        }
      }
      if (best === null || sum > best) {
        best = sum;
      }
    }
  }
  return best;
}

const grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
assert.equal(bestBlockSum(grid, 2), 28);
assert.equal(bestBlockSum(grid, 3), 45);
assert.equal(bestBlockSum([[-1, -2], [-3, -4]], 1), -1);
assert.equal(bestBlockSum([[1, 2], [3, 4]], 3), null);
assert.equal(bestBlockSum([], 1), null);
assert.equal(bestBlockSum([[1, 2, 3], [4, 5, 6]], 2), 16); // additional test: a non-square grid
console.log('Solution 48: all tests passed');
```

**Approach:** A block is fixed by its top-left corner `(top, left)`. A corner is usable only if `size` rows and `size` columns fit from there, which is the condition `top + size <= rows` (and the same for columns). For each corner, two inner loops add the `size * size` cells. `best` starts as `null` rather than `0`, so that all-negative grids work, and the first block always replaces it.

**Dry run (call `bestBlockSum(grid, 2)` on the 3-by-3 grid):**

| `top` | `left` | block cells | `sum` | `best` |
|---|---|---|---|---|
| 0 | 0 | 1, 2, 4, 5 | 12 | 12 |
| 0 | 1 | 2, 3, 5, 6 | 16 | 16 |
| 1 | 0 | 4, 5, 7, 8 | 24 | 24 |
| 1 | 1 | 5, 6, 8, 9 | 28 | 28 |

**Time complexity:** O(R * C * size * size). There are about `R * C` corners and each block adds `size * size` cells. (Prefix sums, in a later topic, bring this down to O(R * C).)

**Space complexity:** O(1) auxiliary.

**Edge cases:** A size larger than either dimension, or an empty grid, gives `null`; `size` equal to the grid size has a single block; negative numbers are handled by starting `best` as `null`.

**Additional test:** the 2-by-3 grid with `size = 2` has blocks `1+2+4+5 = 12` and `2+3+5+6 = 16`, so the answer is `16` (asserted above).

### Solution 49: Transpose in Place

```js
const assert = require('node:assert/strict');

function transposeInPlace(square) {
  for (let row = 0; row < square.length; row += 1) {
    for (let col = row + 1; col < square.length; col += 1) { // only above the diagonal
      const spare = square[row][col];
      square[row][col] = square[col][row];
      square[col][row] = spare;
    }
  }
}

const grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
transposeInPlace(grid);
assert.deepEqual(grid, [[1, 4, 7], [2, 5, 8], [3, 6, 9]]);

const small = [[1, 2], [3, 4]];
transposeInPlace(small);
assert.deepEqual(small, [[1, 3], [2, 4]]);

const single = [[5]];
transposeInPlace(single);
assert.deepEqual(single, [[5]]);

const twice = [[1, 2], [3, 4]]; // additional test: transposing twice restores the grid
transposeInPlace(twice);
transposeInPlace(twice);
assert.deepEqual(twice, [[1, 2], [3, 4]]);
const rowsBefore = grid[0]; // the row arrays are the same arrays as before
transposeInPlace(grid);
assert.equal(grid[0], rowsBefore);
assert.equal(transposeInPlace([]), undefined);
console.log('Solution 49: all tests passed');
```

**Approach:** The transpose moves the cell `(row, col)` to `(col, row)`, so the cells pair up across the main diagonal, and the diagonal cells map to themselves. Swapping each pair once does the whole job. The inner loop therefore starts at `row + 1` and visits only the cells **above** the diagonal. If it visited all columns, every pair would be swapped twice (once from each side) and the grid would be unchanged. The swap uses a spare variable so no value is lost.

**Dry run (call on `[[1, 2, 3], [4, 5, 6], [7, 8, 9]]`):**

| Step | `(row, col)` | `spare` | swap | grid after |
|---|---|---|---|---|
| 1 | (0, 1) | 2 | `(0,1)` gets 4, `(1,0)` gets 2 | `[[1, 4, 3], [2, 5, 6], [7, 8, 9]]` |
| 2 | (0, 2) | 3 | `(0,2)` gets 7, `(2,0)` gets 3 | `[[1, 4, 7], [2, 5, 6], [3, 8, 9]]` |
| 3 | (1, 2) | 6 | `(1,2)` gets 8, `(2,1)` gets 6 | `[[1, 4, 7], [2, 5, 8], [3, 6, 9]]` |

**Time complexity:** O(n * n) for `n` rows. About `n * n / 2` swaps.

**Space complexity:** O(1) auxiliary. This is the point of working in place: no second grid.

**Edge cases:** `[]` and a 1-by-1 grid have no pair to swap. This only works for square grids; a rectangle changes shape and needs a new grid (problem 21).

**Additional test:** transposing twice gives the original grid back, and the row arrays themselves stay the same arrays (asserted above).

### Solution 50: Sort Each Diagonal

```js
const assert = require('node:assert/strict');

function sortDiagonals(grid) {
  const diagonals = new Map(); // key row - col  ->  values on that diagonal, top-left first
  for (let row = 0; row < grid.length; row += 1) {
    for (let col = 0; col < grid[row].length; col += 1) {
      const key = row - col;
      if (!diagonals.has(key)) {
        diagonals.set(key, []);
      }
      diagonals.get(key).push(grid[row][col]);
    }
  }
  for (const values of diagonals.values()) {
    values.sort((a, b) => a - b);
  }

  const result = [];
  for (let row = 0; row < grid.length; row += 1) {
    const newRow = [];
    for (let col = 0; col < grid[row].length; col += 1) {
      // Every diagonal starts in row 0 or column 0, so a cell's position along it is min(row, col).
      newRow.push(diagonals.get(row - col)[Math.min(row, col)]);
    }
    result.push(newRow);
  }
  return result;
}

assert.deepEqual(
  sortDiagonals([[3, 3, 1, 1], [2, 2, 1, 2], [1, 1, 1, 2]]),
  [[1, 1, 1, 1], [1, 2, 2, 2], [1, 2, 3, 3]]
);
assert.deepEqual(sortDiagonals([[5, 4], [3, 2]]), [[2, 4], [3, 5]]);
assert.deepEqual(sortDiagonals([[9, 8, 7], [6, 5, 4]]), [[5, 4, 7], [6, 9, 8]]);
assert.deepEqual(sortDiagonals([]), []);
assert.deepEqual(sortDiagonals([[1], [2], [3]]), [[1], [2], [3]]); // additional test: one column

const original = [[5, 4], [3, 2]];
sortDiagonals(original);
assert.deepEqual(original, [[5, 4], [3, 2]]); // the input is unchanged
console.log('Solution 50: all tests passed');
```

**Approach:** Cells on one top-left to bottom-right diagonal share the same `row - col`, so that number is a good label. Pass 1 gathers each diagonal's values into a list stored under its label (reading order is already top-left first). Each list is then sorted ascending; the comparator `(a, b) => a - b` is needed because `sort` alone would compare numbers as text. Pass 2 builds the new grid: the cell `(row, col)` is the `Math.min(row, col)`-th cell of its diagonal, because every diagonal starts in row 0 or column 0 and moves one row **and** one column at a time.

**Dry run (call `sortDiagonals([[9, 8, 7], [6, 5, 4]])`):**

| Step | what happens |
|---|---|
| pass 1 | key `0`: `[9, 5]`; key `-1`: `[8, 4]`; key `-2`: `[7]`; key `1`: `[6]` |
| sort | key `0`: `[5, 9]`; key `-1`: `[4, 8]`; others unchanged |
| pass 2, cell (0, 0) | key 0, position 0: `5` |
| pass 2, cell (0, 1) | key -1, position 0: `4` |
| pass 2, cell (1, 2) | key -1, position `min(1, 2) = 1`: `8` |
| pass 2, cell (1, 1) | key 0, position 1: `9` |

The result is `[[5, 4, 7], [6, 9, 8]]`.

**Time complexity:** O(R * C * log(min(R, C))). Gathering and writing back visit each cell once; sorting a diagonal of length `d` costs about `d * log(d)`, and no diagonal is longer than `min(R, C)`.

**Space complexity:** O(R * C) for the gathered lists and the new grid.

**Edge cases:** `[]` returns `[]`; a single column has only one-cell diagonals; the input grid is never changed.

**Additional test:** `[[1], [2], [3]]` is returned unchanged (asserted above).

