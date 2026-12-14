# Matrix Traversal: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Intervals and Merging](../14-intervals-and-merging/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Address cells as `grid[row][col]` on rectangles, and keep `rows` and `cols` straight.
- Walk a grid in row, column, snake, diagonal, zig-zag, layer and spiral order.
- Use a direction array with a bounds check to visit neighbours, and turn with `(index + 1) % 4`.
- Reflect, transpose and rotate a grid, both into a new grid and in place.
- Search a sorted grid with a flat binary search or a staircase walk.
- Answer rectangle totals with 2D prefix sums.
- Update every cell "at once" and mark cells in place without reading half-changed data.
- Check boards such as sudoku with one Set per row, column and box.

## The concept in brief

A matrix problem is a problem about **order**. First decide in which order cells are visited or changed, then express that order with loop bounds, a few borders, or a direction array.

| Idea | Tool | Typical cost |
|---|---|---|
| Visit neighbours | direction array plus `isInside` | O(1) per cell |
| Diagonals | `row - col` or `row + col` is constant | O(rows * cols) |
| Spiral and layers | four shrinking borders, or turning at walls | O(rows * cols) |
| Rotate and reflect | transpose, reverse rows, four-way swaps | O(rows * cols), O(1) extra |
| Sorted grid | flat binary search, or staircase from a corner | O(log(rows * cols)), O(rows + cols) |
| Rectangle totals | 2D prefix table with a zero row and column | O(rows * cols) build, O(1) query |
| Simultaneous update | read a copy, or encode old and new state | O(rows * cols) |

Graph searches over grids (flood fill, islands, shortest route) are **not** here: they belong to the BFS and DFS topics.

## Syntax and important rules

1. Row first: `grid[row][col]`. `rows = grid.length`, `cols = grid[0].length`.
2. Check bounds before reading: `row >= 0 && row < rows && col >= 0 && col < cols`.
3. Direction array order up, right, down, left is clockwise.
4. Never build rows with `new Array(rows).fill([])`: every row would be the same array. Create each row in a loop.
5. Unless a problem says "in place", return a new grid and leave the input unchanged.
6. In place means O(1) auxiliary space: a few variables, no second grid.
7. State the cost with `rows * cols` (written m by n), and separate auxiliary space from the output grid.
8. Where a problem says "do not use `reverse`", write the two-pointer swap yourself.

## Worked examples

### Worked Example 1: Cells Higher Than Their Neighbours

**Task.** Count the cells whose value is strictly greater than each of their (up to four) neighbours. Input: a grid of numbers. Output: a count.

**By hand.** In `1 3 1 / 4 2 5 / 1 6 1`, the cells `3`, `4`, `5` and `6` each beat every neighbour; `2` does not (it is below `3`). Answer 4.

**Pseudocode.**

```text
count = 0
for each cell:
    isPeak = true
    for each of the four steps:
        if the neighbour is inside and neighbour >= cell: isPeak = false
    if isPeak: count++
```

```js
const STEPS = [[-1, 0], [0, 1], [1, 0], [0, -1]];

function countHigherCells(grid) {
  let count = 0;
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[0].length; col++) {
      let isPeak = true;
      for (let d = 0; d < STEPS.length; d++) {
        const nextRow = row + STEPS[d][0];
        const nextCol = col + STEPS[d][1];
        const inside = nextRow >= 0 && nextRow < grid.length && nextCol >= 0 && nextCol < grid[0].length;
        if (inside && grid[nextRow][nextCol] >= grid[row][col]) {
          isPeak = false;
        }
      }
      if (isPeak) count += 1;
    }
  }
  return count;
}

console.log(countHigherCells([[1, 3, 1], [4, 2, 5], [1, 6, 1]]));
console.log(countHigherCells([[7]]));
```

```output
4
1
```

Note that a lone cell has no neighbours, so it counts. The bounds check sits **inside** the same condition and before the read, thanks to `&&` stopping early.

### Worked Example 2: Sum Above the Main Diagonal

**Task.** Add the cells with `col > row` (strictly above the top-left to bottom-right diagonal) of a grid. **By hand.** `1 2 3 / 4 5 6 / 7 8 9`: `2 + 3 + 6 = 11`.

**Thinking.** Row 0 contributes columns 1 to the end, row 1 columns 2 to the end, and so on. So the inner loop can start at `row + 1` instead of testing every cell.

```js
function sumAboveDiagonal(grid) {
  let total = 0;
  for (let row = 0; row < grid.length; row++) {
    for (let col = row + 1; col < grid[0].length; col++) {
      total += grid[row][col];
    }
  }
  return total;
}

console.log(sumAboveDiagonal([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
console.log(sumAboveDiagonal([[5]]));
console.log(sumAboveDiagonal([[1, 2, 3, 4], [5, 6, 7, 8]]));
```

```output
11
0
24
```

For the 2 by 4 grid, row 0 gives `2 + 3 + 4 = 9` and row 1 gives `7 + 8 = 15`, so the total is 24. The inner loop starts at `row + 1`, so the shape of the grid does not matter.

## How to use this file

Try each problem alone for 15 minutes before opening a hint. Draw a small grid on paper and label the row and column numbers. Run your code on a rectangle, a single row, a single column and a 1 by 1 grid. Problems 1 to 20 are direct uses of one idea, 21 to 30 combine ideas, 31 to 40 ask for a less obvious approach, and 41 to 50 are interview-style. Solutions come last: read them only after you have your own answer.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Direction Array Neighbours | Beginner | Direction array with bounds check |
| 2 | Read Down the Columns | Beginner | Column-major order |
| 3 | Start From Any Corner | Beginner | Row order chosen by a corner |
| 4 | Diagonal From a Cell | Beginner | Walking a diagonal until the edge |
| 5 | Border Walk Clockwise | Beginner | Boundary-only traversal |
| 6 | Interior Total | Beginner | Skipping the border |
| 7 | Read in Snake Order | Beginner | Alternating row direction |
| 8 | How Many Layers | Beginner | Layer count formula |
| 9 | Wrap the Edges | Beginner | Neighbours with modulo wrap |
| 10 | Rook Sweep | Beginner | Sliding along four directions |
| 11 | Flip Each Row | Beginner | Reflect left to right into a new grid |
| 12 | Flip Top to Bottom in Place | Beginner | Reflect by swapping rows |
| 13 | Rotate by Rebuilding | Beginner | Clockwise rotation with a coordinate formula |
| 14 | Where Does a Cell Land | Beginner | Tracking one cell through rotations |
| 15 | Mirror-Symmetric Rows | Beginner | Comparing a cell with its mirror |
| 16 | Lonely Ones | Beginner | Row and column counts |
| 17 | Odd Cells After Increments | Beginner | Row and column counters instead of cells |
| 18 | Columns Out of Order | Beginner | Column scans with a previous value |
| 19 | Fix the Bounds Off by One | Beginner | Repairing a bounds check |
| 20 | Cells in One Layer | Beginner | Ring size from the shrinking rectangle |
| 21 | Spiral the Other Way | Basic | Counterclockwise four-border spiral |
| 22 | Spiral Fill | Basic | Turning with a direction index |
| 23 | Layer Number of Each Cell | Basic | Distance to the nearest edge |
| 24 | Peel the Layers | Basic | Collecting each ring |
| 25 | Zig-Zag Diagonal Read | Basic | Anti-diagonals with alternating direction |
| 26 | Flip and Invert Image | Basic | Reflect and change values in place |
| 27 | Set Matrix Zeroes | Basic | Marking before changing |
| 28 | Search a Flat-Sorted Grid | Basic | Binary search on a flat index |
| 29 | Skyline Raise Budget | Basic | Row and column maxima |
| 30 | Largest Hourglass Total | Basic | Fixed shape with offsets |
| 31 | Rotate Image in Place | Intermediate | Four-way swaps by layer |
| 32 | Spiral by Turning at Walls | Intermediate | Direction array plus visited marks |
| 33 | Longest Line of Ones | Intermediate | Four line directions |
| 34 | Staircase Search | Intermediate | Corner walk with a step count |
| 35 | Count at Most in a Sorted Grid | Intermediate | Staircase that counts whole columns |
| 36 | Hollow Frame Total | Intermediate | Prefix totals: outer minus inner |
| 37 | Equal Sum Grid Cut | Intermediate | Row and column totals with a running sum |
| 38 | Wildfire Step In Place | Intermediate | Two-state encoding for simultaneous update |
| 39 | Check a Sudoku Board | Intermediate | Sets per row, column and box |
| 40 | Fix the Lost Corner | Intermediate | Four-way swap needs a saved value |
| 41 | Spiral Walk Outward | Medium | Spiral with growing leg lengths |
| 42 | Rotate the Box of Stones | Medium | Settle in one direction, then rotate |
| 43 | Largest Square Under Budget | Medium | 2D prefix totals for squares |
| 44 | Rotate the Rings | Medium | Extract, shift and write back each layer |
| 45 | Find a Forced Sudoku Cell | Medium | Candidate digits from row, column, box |
| 46 | Largest Plus Sign | Medium | Four directional run lengths |
| 47 | Median of a Row-Sorted Grid | Medium | Binary search on value, per-row counting |
| 48 | One Crush Round | Medium | In-place marking, then gravity |
| 49 | Score After Flipping Lines | Medium | Greedy flips on rows and columns |
| 50 | Design a Rotating Grid | Medium | Lazy rotation by coordinate mapping |

## Problems

### Problem 01: Direction Array Neighbours

- **Difficulty:** Beginner
- **Concepts:** direction array, bounds check
- **Problem description:** A game board needs to know which squares touch a given square. List the neighbours above, to the right, below and to the left of a cell, leaving out any that fall off the grid.
- **Input:** `rows`, `cols` (grid size) and `row`, `col` (the cell).
- **Output:** An array of `[row, col]` pairs in the order up, right, down, left.
- **Constraints:** `1 <= rows, cols <= 100`; the cell is inside the grid.
- **Example:**

  ```text
  Input:  neighbourCells(3, 3, 1, 1)
  Output: [[0, 1], [1, 2], [2, 1], [1, 0]]
  Input:  neighbourCells(3, 3, 0, 0)
  Output: [[0, 1], [1, 0]]
  ```

- **Explanation:** The centre cell has all four neighbours. The corner has no cell above or to its left.
- **Hints:**
  - **Hint 1:** Write the four steps as pairs of numbers to add.
  - **Hint 2:** Loop over the steps and test the new coordinate against `0` and the sizes before adding it.
  - **Hint 3:** for each step in [up, right, down, left]: next = cell + step; if next row in 0..rows-1 and next col in 0..cols-1, add it.
- **Starter code:**

  ```js
  const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]];

  function neighbourCells(rows, cols, row, col) {
    // TODO: return the in-bounds neighbours in order up, right, down, left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Read Down the Columns

- **Difficulty:** Beginner
- **Concepts:** column-major order, nested loops
- **Problem description:** A report prints a table, but the reader wants the values listed column by column: all of column 0 from top to bottom, then column 1, and so on.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** A flat array in column-major order.
- **Constraints:** At least one row and one column; all rows have the same length.
- **Example:**

  ```text
  Input:  readByColumns([[1, 2, 3], [4, 5, 6]])
  Output: [1, 4, 2, 5, 3, 6]
  Input:  readByColumns([[1], [2]])
  Output: [1, 2]
  ```

- **Explanation:** Column 0 holds 1 and 4, column 1 holds 2 and 5, column 2 holds 3 and 6.
- **Hints:**
  - **Hint 1:** Row-major puts the rows in the outer loop. What changes here?
  - **Hint 2:** Put the columns in the outer loop and the rows in the inner loop, but still read `grid[row][col]`.
  - **Hint 3:** for col in 0..cols-1: for row in 0..rows-1: append grid[row][col].
- **Starter code:**

  ```js
  function readByColumns(grid) {
    // TODO: return the values column by column
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Start From Any Corner

- **Difficulty:** Beginner
- **Concepts:** row order, mirrored loops
- **Problem description:** A scanner can begin at any of the four corners of a page. Read the grid row by row, starting at the named corner: the first row is the one nearest that corner, and each row is read starting from the corner side.
- **Input:** `grid` and `corner`, one of `"TL"`, `"TR"`, `"BL"`, `"BR"` (top or bottom, then left or right).
- **Output:** A flat array of the values in reading order.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  readFromCorner([[1, 2], [3, 4]], 'TL')
  Output: [1, 2, 3, 4]
  Input:  readFromCorner([[1, 2], [3, 4]], 'BR')
  Output: [4, 3, 2, 1]
  ```

- **Explanation:** From the bottom-right corner, the last row comes first and each row is read right to left. `"TR"` gives `[2, 1, 4, 3]` and `"BL"` gives `[3, 4, 1, 2]`.
- **Hints:**
  - **Hint 1:** Rows and columns each have a direction: forward or backward. The corner picks both.
  - **Hint 2:** Count steps `0..rows-1` and map each step to `step` or `rows - 1 - step`, depending on the corner letter.
  - **Hint 3:** fromBottom = corner[0] is "B"; fromRight = corner[1] is "R"; for step in 0..rows-1: row = fromBottom ? rows-1-step : step; do the same for columns inside.
- **Starter code:**

  ```js
  function readFromCorner(grid, corner) {
    // TODO: read row by row starting at the given corner
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Diagonal From a Cell

- **Difficulty:** Beginner
- **Concepts:** diagonal walk, bounds
- **Problem description:** Starting at a given cell, walk down and to the right one step at a time and collect the values until you leave the grid. A heat-map tool uses this to draw a diagonal trace.
- **Input:** `grid`, `row`, `col` (a cell inside the grid).
- **Output:** An array of the values on that down-right diagonal, starting with the given cell.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  diagonalFrom([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0, 1)
  Output: [2, 6]
  Input:  diagonalFrom([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0, 0)
  Output: [1, 5, 9]
  ```

- **Explanation:** From `(0, 1)` the walk visits `2`, then `(1, 2)` which is `6`, then `(2, 3)` which does not exist.
- **Hints:**
  - **Hint 1:** Each step adds 1 to the row and 1 to the column.
  - **Hint 2:** A `while` loop can stop as soon as either number leaves the grid.
  - **Hint 3:** while row < rows and col < cols: append grid[row][col]; row++; col++.
- **Starter code:**

  ```js
  function diagonalFrom(grid, row, col) {
    // TODO: collect the values going down and to the right
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Border Walk Clockwise

- **Difficulty:** Beginner
- **Concepts:** boundary traversal, single row and column
- **Problem description:** A security guard walks along the edge of a rectangular yard. List the cells on the border of the grid clockwise, starting at the top-left cell, visiting each cell once.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** An array of the border values in clockwise order.
- **Constraints:** At least one row and one column. A 1-row or 1-column grid is all border.
- **Example:**

  ```text
  Input:  borderClockwise([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: [1, 2, 3, 6, 9, 8, 7, 4]
  Input:  borderClockwise([[1], [2], [3]])
  Output: [1, 2, 3]
  ```

- **Explanation:** Across the top, down the right side, back along the bottom, up the left side. The centre `5` is not on the border.
- **Hints:**
  - **Hint 1:** Four sides, but corners belong to two sides: decide which side owns each corner.
  - **Hint 2:** Handle one row and one column first; for the rest, make the right side start at row 1 and the left side stop before row 0.
  - **Hint 3:** if rows is 1: return the row. if cols is 1: return the column. top: cols 0..cols-1; right: rows 1..rows-1; bottom: cols cols-2 down to 0; left: rows rows-2 down to 1.
- **Starter code:**

  ```js
  function borderClockwise(grid) {
    // TODO: return the border cells clockwise, each once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Interior Total

- **Difficulty:** Beginner
- **Concepts:** skipping the border
- **Problem description:** A photo editor wants the total brightness of the pixels that are not on the edge. Add up every cell that is not in the first or last row and not in the first or last column.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** The total of the interior cells (0 when there are none).
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  interiorTotal([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: 5
  Input:  interiorTotal([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])
  Output: 0
  ```

- **Explanation:** Only the centre cell is interior in a 3 by 3 grid. A grid with two rows has no interior.
- **Hints:**
  - **Hint 1:** Which row numbers and which column numbers are not on the border?
  - **Hint 2:** Loop rows from 1 and columns from 1, and stop one before the last.
  - **Hint 3:** total = 0; for row in 1..rows-2: for col in 1..cols-2: total += grid[row][col].
- **Starter code:**

  ```js
  function interiorTotal(grid) {
    // TODO: add the cells that are not on the border
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Read in Snake Order

- **Difficulty:** Beginner
- **Concepts:** snake order, alternating direction
- **Problem description:** A plough goes along the first row left to right, then returns along the second row right to left, and keeps alternating. Return the values in that order.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** A flat array in snake order.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  snakeRead([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: [1, 2, 3, 6, 5, 4, 7, 8, 9]
  Input:  snakeRead([[1, 2], [3, 4]])
  Output: [1, 2, 4, 3]
  ```

- **Explanation:** Row 0 goes forward, row 1 backward, row 2 forward again.
- **Hints:**
  - **Hint 1:** Which rows are read backward: the even or the odd ones?
  - **Hint 2:** `row % 2 === 0` is true for even rows. Use a second loop that counts down for odd rows.
  - **Hint 3:** for row in 0..rows-1: if row is even, read columns 0..cols-1; otherwise read columns cols-1 down to 0.
- **Starter code:**

  ```js
  function snakeRead(grid) {
    // TODO: return values in snake order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: How Many Layers

- **Difficulty:** Beginner
- **Concepts:** layers, formula
- **Problem description:** Peeling a rectangular grid ring by ring (the outer border, then the border of what is left, and so on) takes some number of peels. Return how many rings there are, without building the grid.
- **Input:** `rows`, `cols`, the grid size.
- **Output:** The number of layers.
- **Constraints:** `1 <= rows, cols <= 1000`.
- **Example:**

  ```text
  Input:  layerCount(3, 3)
  Output: 2
  Input:  layerCount(5, 7)
  Output: 3
  ```

- **Explanation:** A 3 by 3 grid has the border, then the single centre cell. A 5 by 7 grid shrinks to 3 by 5, then 1 by 3, then nothing.
- **Hints:**
  - **Hint 1:** Each peel removes one row from the top and one from the bottom, and the same for columns.
  - **Hint 2:** The shorter side runs out first. A side of length 1 still makes one layer.
  - **Hint 3:** layers = ceil(min(rows, cols) / 2). Use Math.ceil and Math.min.
- **Starter code:**

  ```js
  function layerCount(rows, cols) {
    // TODO: return how many rings the grid has
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Wrap the Edges

- **Difficulty:** Beginner
- **Concepts:** modulo, wrap-around neighbours
- **Problem description:** On a game board shaped like a doughnut, leaving one edge brings you back on the opposite edge. Return the four neighbours of a cell with wrap-around, in the order up, right, down, left.
- **Input:** `rows`, `cols`, `row`, `col`.
- **Output:** An array of four `[row, col]` pairs.
- **Constraints:** `1 <= rows, cols <= 100`; the cell is inside. On a 1-wide board a neighbour can be the cell itself.
- **Example:**

  ```text
  Input:  wrapNeighbours(3, 4, 0, 0)
  Output: [[2, 0], [0, 1], [1, 0], [0, 3]]
  Input:  wrapNeighbours(1, 1, 0, 0)
  Output: [[0, 0], [0, 0], [0, 0], [0, 0]]
  ```

- **Explanation:** Above row 0 is the last row, row 2. Left of column 0 is the last column, column 3.
- **Hints:**
  - **Hint 1:** The remainder operator `%` wraps a number into `0..size-1`, but a negative number needs help.
  - **Hint 2:** Add the size before taking the remainder: `(row - 1 + rows) % rows`.
  - **Hint 3:** up = ((row-1+rows) % rows, col); right = (row, (col+1) % cols); down = ((row+1) % rows, col); left = (row, (col-1+cols) % cols).
- **Starter code:**

  ```js
  function wrapNeighbours(rows, cols, row, col) {
    // TODO: return the four wrapped neighbours: up, right, down, left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Rook Sweep

- **Difficulty:** Beginner
- **Concepts:** sliding along directions until blocked
- **Problem description:** A rook moves any number of squares up, down, left or right but cannot jump over a blocker. Count the empty squares it can move to from its square.
- **Input:** `board`, an array of strings where `.` is an empty square and `x` is a blocker, and the rook's `row`, `col` (its own square is not counted).
- **Output:** The number of reachable empty squares.
- **Constraints:** The rook's square is `.`; boards are rectangles of at most 50 by 50.
- **Example:**

  ```text
  Input:  rookReach(['...', '.x.', '...'], 0, 0)
  Output: 4
  Input:  rookReach(['...', '.x.', '...'], 1, 0)
  Output: 2
  ```

- **Explanation:** From the top-left, the rook reaches 2 squares to the right and 2 down. From `(1, 0)` the blocker is next to it, so it only moves up and down, one square each.
- **Hints:**
  - **Hint 1:** Treat each of the four directions separately and keep going while the square is on the board.
  - **Hint 2:** Stop a direction when you leave the board or meet `x`; count each square you pass.
  - **Hint 3:** for each direction: r, c = start + step; while inside and board[r][c] is not x: count++, r += dr, c += dc.
- **Starter code:**

  ```js
  function rookReach(board, row, col) {
    // TODO: count the empty squares the rook can reach
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Flip Each Row

- **Difficulty:** Beginner
- **Concepts:** reflection, new grid
- **Problem description:** A photo app mirrors an image left to right. Return a new grid in which every row is reversed. The original must stay unchanged.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** A new grid of the same size, each row reversed.
- **Constraints:** At least one row and one column. Do not call `reverse`.
- **Example:**

  ```text
  Input:  mirrorRows([[1, 2, 3], [4, 5, 6]])
  Output: [[3, 2, 1], [6, 5, 4]]
  Input:  mirrorRows([[7]])
  Output: [[7]]
  ```

- **Explanation:** Column 0 moves to column 2, column 1 stays, column 2 moves to column 0, in every row.
- **Hints:**
  - **Hint 1:** The cell at column `col` goes to column `cols - 1 - col`.
  - **Hint 2:** Build each new row in its own array and push it onto the result.
  - **Hint 3:** result = []; for each row: newRow = []; for col from cols-1 down to 0: newRow.push(grid[row][col]); result.push(newRow).
- **Starter code:**

  ```js
  function mirrorRows(grid) {
    // TODO: return a new grid with every row reversed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Flip Top to Bottom in Place

- **Difficulty:** Beginner
- **Concepts:** in-place reflection, swapping rows
- **Problem description:** Flip a grid upside down inside the same grid: the first row swaps with the last, the second with the second last, and so on. Return the same grid.
- **Input:** `grid`, a rectangle of numbers, changed in place.
- **Output:** The same grid object, flipped.
- **Constraints:** At least one row. Use no second grid and do not call `reverse`.
- **Example:**

  ```text
  Input:  flipVertical([[1, 2], [3, 4], [5, 6]])
  Output: [[5, 6], [3, 4], [1, 2]]
  Input:  flipVertical([[1, 2, 3]])
  Output: [[1, 2, 3]]
  ```

- **Explanation:** Row 0 and row 2 swap places; the middle row stays.
- **Hints:**
  - **Hint 1:** This is the two-pointer reverse, but the items are rows.
  - **Hint 2:** A row is one array, so swapping `grid[top]` with `grid[bottom]` swaps whole rows.
  - **Hint 3:** top = 0, bottom = rows-1; while top < bottom: swap grid[top] and grid[bottom] using a temporary variable; top++, bottom--.
- **Starter code:**

  ```js
  function flipVertical(grid) {
    // TODO: swap the rows in place and return grid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Rotate by Rebuilding

- **Difficulty:** Beginner
- **Concepts:** rotation formula, rectangles
- **Problem description:** Turn a rectangular grid 90 degrees clockwise by building a new grid. The new grid has `cols` rows and `rows` columns. The original stays unchanged.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** A new grid of size `cols` by `rows`.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  rotateCopy([[1, 2, 3], [4, 5, 6]])
  Output: [[4, 1], [5, 2], [6, 3]]
  Input:  rotateCopy([[1], [2]])
  Output: [[2, 1]]
  ```

- **Explanation:** The old left column `1, 4` (top to bottom) becomes the new top row read right to left, `4 1`.
- **Hints:**
  - **Hint 1:** Find where the cell at old `(row, col)` lands. Draw 2 by 3 on paper.
  - **Hint 2:** It lands at new row `col` and new column `rows - 1 - row`.
  - **Hint 3:** make cols rows each of length rows; for each old (row, col): result[col][rows-1-row] = grid[row][col].
- **Starter code:**

  ```js
  function rotateCopy(grid) {
    // TODO: return a new grid, rotated 90 degrees clockwise
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Where Does a Cell Land

- **Difficulty:** Beginner
- **Concepts:** tracking a coordinate through rotations
- **Problem description:** Instead of rotating the whole grid, find where one cell ends up after some clockwise quarter turns. After each turn the grid's rows and columns swap sizes.
- **Input:** `rows`, `cols`, `row`, `col`, `turns` (number of quarter turns clockwise).
- **Output:** An array `[newRow, newCol]`.
- **Constraints:** `0 <= turns <= 20`; the cell is inside. Turns repeat every 4.
- **Example:**

  ```text
  Input:  landingSpot(2, 3, 0, 1, 1)
  Output: [1, 1]
  Input:  landingSpot(2, 3, 1, 0, 1)
  Output: [0, 0]
  ```

- **Explanation:** In a 2 by 3 grid, one clockwise turn sends `(row, col)` to `(col, rows - 1 - row)`. So `(0, 1)` becomes `(1, 1)` and `(1, 0)` becomes `(0, 0)`.
- **Hints:**
  - **Hint 1:** One turn: new position is `(col, rows - 1 - row)`, and the new grid has `cols` rows and `rows` columns.
  - **Hint 2:** Repeat the formula `turns` times (or `turns % 4` times), swapping `rows` and `cols` each time.
  - **Hint 3:** repeat turns % 4 times: [row, col] = [col, rows-1-row]; swap rows and cols; return [row, col].
- **Starter code:**

  ```js
  function landingSpot(rows, cols, row, col, turns) {
    // TODO: return [newRow, newCol] after the clockwise quarter turns
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Mirror-Symmetric Rows

- **Difficulty:** Beginner
- **Concepts:** comparing a cell with its mirror
- **Problem description:** A pattern is left-right symmetric if flipping it left to right gives the same pattern. Return `true` when every cell equals its mirror cell in the same row.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** `true` or `false`.
- **Constraints:** At least one row and one column. Do not build a flipped copy.
- **Example:**

  ```text
  Input:  isLeftRightSymmetric([[1, 2, 1], [3, 4, 3]])
  Output: true
  Input:  isLeftRightSymmetric([[1, 2], [3, 3]])
  Output: false
  ```

- **Explanation:** In the first grid each row reads the same backwards. The first row of the second grid is `1 2`, whose mirror is `2 1`.
- **Hints:**
  - **Hint 1:** The mirror of column `col` is `cols - 1 - col`.
  - **Hint 2:** Compare only up to the middle; a mismatch lets you return `false` at once.
  - **Hint 3:** for each row: for col in 0..floor(cols/2)-1: if grid[row][col] != grid[row][cols-1-col] return false. return true.
- **Starter code:**

  ```js
  function isLeftRightSymmetric(grid) {
    // TODO: return true when every row equals its mirror image
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Lonely Ones

- **Difficulty:** Beginner
- **Concepts:** row and column counts
- **Problem description:** In a 0/1 seating chart, 1 means an occupied seat. A seat is lonely if it is the only occupied seat in its row and the only one in its column. Count the lonely seats.
- **Input:** `grid`, a rectangle of 0s and 1s.
- **Output:** The number of lonely cells.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  countLonelyOnes([[1, 0, 0], [0, 0, 1], [1, 0, 0]])
  Output: 1
  Input:  countLonelyOnes([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
  Output: 3
  ```

- **Explanation:** In the first grid the two ones in column 0 share a column, so they are not lonely. The 1 at `(1, 2)` is alone in its row and column.
- **Hints:**
  - **Hint 1:** Checking a row and a column for every 1 repeats work. Count each row and each column once.
  - **Hint 2:** First pass: fill `rowCounts` and `colCounts`. Second pass: a 1 with both counts equal to 1 is lonely.
  - **Hint 3:** rowCounts[row] += 1 and colCounts[col] += 1 for every 1; then count cells that are 1 with rowCounts[row] == 1 and colCounts[col] == 1.
- **Starter code:**

  ```js
  function countLonelyOnes(grid) {
    // TODO: count ones that are alone in their row and column
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Odd Cells After Increments

- **Difficulty:** Beginner
- **Concepts:** counting instead of updating cells
- **Problem description:** A grid starts all zeros. Each operation `[r, c]` adds 1 to every cell of row `r` and 1 to every cell of column `c`. After all operations, count the cells holding an odd number.
- **Input:** `rows`, `cols`, `operations` (array of `[r, c]`).
- **Output:** The number of odd cells.
- **Constraints:** `1 <= rows, cols <= 50`, up to 100 operations, all indexes valid.
- **Example:**

  ```text
  Input:  countOddCells(2, 3, [[0, 1], [1, 1]])
  Output: 6
  Input:  countOddCells(2, 2, [[1, 1], [0, 0]])
  Output: 0
  ```

- **Explanation:** Row 0 and column 1 get +1, then row 1 and column 1 get +1. Column 1 has been hit twice, so cell `(0, 1)` is 3 (odd), and every cell here ends odd.
- **Hints:**
  - **Hint 1:** A cell's value is its row's hit count plus its column's hit count.
  - **Hint 2:** Keep one counter per row and one per column; you never need the grid itself.
  - **Hint 3:** rowHits[r]++ and colHits[c]++ for each operation; then count (row, col) pairs where (rowHits[row] + colHits[col]) is odd.
- **Starter code:**

  ```js
  function countOddCells(rows, cols, operations) {
    // TODO: return how many cells are odd
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Columns Out of Order

- **Difficulty:** Beginner
- **Concepts:** column scan with previous value
- **Problem description:** A scoreboard is valid when every column is non-decreasing from top to bottom. Count the columns that break that rule at least once.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** The number of columns that are not in non-decreasing order.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  countUnsortedColumns([[1, 5, 3], [2, 4, 3], [3, 6, 2]])
  Output: 2
  Input:  countUnsortedColumns([[1, 2], [1, 3]])
  Output: 0
  ```

- **Explanation:** Column 1 reads `5, 4, 6` (drops from 5 to 4). Column 2 reads `3, 3, 2` (drops from 3 to 2). Column 0 reads `1, 2, 3` and is fine.
- **Hints:**
  - **Hint 1:** Column-major order: the column loop is outside.
  - **Hint 2:** Compare each cell with the one directly above it (`row - 1`), from row 1 on; stop checking a column after the first drop.
  - **Hint 3:** for col: for row in 1..rows-1: if grid[row][col] < grid[row-1][col]: bad++; break.
- **Starter code:**

  ```js
  function countUnsortedColumns(grid) {
    // TODO: count columns that are not non-decreasing
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Fix the Bounds Off by One

- **Difficulty:** Beginner
- **Concepts:** repairing a bounds check
- **Problem description:** The function below should count how many of a cell's four neighbours are open (value `0`). It crashes with a TypeError on cells at the bottom or right edge. Find the off-by-one mistake and fix it.
- **Input:** `grid` (0 = open, 1 = wall), `row`, `col`.
- **Output:** The number of open neighbours.
- **Constraints:** At least one row and one column; the cell is inside.
- **Example:**

  ```text
  Input:  countOpenNeighbours([[0, 1], [0, 0]], 1, 0)
  Output: 2
  Input:  countOpenNeighbours([[0, 1], [0, 0]], 0, 0)
  Output: 1
  ```

- **Explanation:** Cell `(1, 0)` has open neighbours above (`0`) and to the right (`0`). Below it is off the grid and must be ignored, not read.
- **Hints:**
  - **Hint 1:** The last valid row is `grid.length - 1`. What does the current check allow?
  - **Hint 2:** `nextRow <= grid.length` lets row number `grid.length` through, and `grid[grid.length]` is `undefined`. The column check has the same flaw.
  - **Hint 3:** Change both upper-bound tests from `<=` to `<`.
- **Starter code:**

  ```js
  const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]];

  function countOpenNeighbours(grid, row, col) {
    let open = 0;
    for (let d = 0; d < DIRECTIONS.length; d++) {
      const nextRow = row + DIRECTIONS[d][0];
      const nextCol = col + DIRECTIONS[d][1];
      // TODO: this bounds check is off by one; fix it
      if (nextRow >= 0 && nextRow <= grid.length && nextCol >= 0 && nextCol <= grid[0].length) {
        if (grid[nextRow][nextCol] === 0) {
          open += 1;
        }
      }
    }
    return open;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Cells in One Layer

- **Difficulty:** Beginner
- **Concepts:** ring size from shrinking rectangle
- **Problem description:** Layer 0 of a grid is its outer border, layer 1 is the border of the rectangle left after removing layer 0, and so on. Return the number of cells in the given layer, or 0 if there is no such layer.
- **Input:** `rows`, `cols`, `layer` (0-based).
- **Output:** The number of cells in that layer.
- **Constraints:** `1 <= rows, cols <= 1000`, `0 <= layer`.
- **Example:**

  ```text
  Input:  cellsInLayer(4, 6, 0)
  Output: 16
  Input:  cellsInLayer(5, 7, 2)
  Output: 3
  ```

- **Explanation:** Layer 0 of 4 by 6 is `2 * (4 + 6) - 4 = 16`. Layer 2 of 5 by 7 is the middle row of the rectangle 1 by 3.
- **Hints:**
  - **Hint 1:** The layer's rectangle is `rows - 2 * layer` by `cols - 2 * layer`.
  - **Hint 2:** A ring of height h and width w has `2 * (h + w) - 4` cells (corners counted once), unless h or w is 1 or less.
  - **Hint 3:** h = rows - 2*layer, w = cols - 2*layer; if h <= 0 or w <= 0 return 0; if h == 1 return w; if w == 1 return h; else return 2*(h+w)-4.
- **Starter code:**

  ```js
  function cellsInLayer(rows, cols, layer) {
    // TODO: return the number of cells in that layer
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Spiral the Other Way

- **Difficulty:** Basic
- **Concepts:** four borders, counterclockwise
- **Problem description:** A turntable reads a grid starting at the top-left and going **down** first, then right along the bottom, up the right side, and left along the top, curling inward. Return the values in that counterclockwise spiral order.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** A flat array in counterclockwise spiral order.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  spiralCounterclockwise([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: [1, 4, 7, 8, 9, 6, 3, 2, 5]
  Input:  spiralCounterclockwise([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
  Output: [1, 5, 9, 10, 11, 12, 8, 4, 3, 2, 6, 7]
  ```

- **Explanation:** Left column down (1 4 7), bottom row right (8 9), right column up (6 3), top row left (2), then the centre 5.
- **Hints:**
  - **Hint 1:** Use four borders `top`, `bottom`, `left`, `right` and shrink one after reading its side.
  - **Hint 2:** Order: left column down, bottom row right, right column up, top row left. Re-check the borders before the last two sides.
  - **Hint 3:** while top <= bottom and left <= right: left col (top..bottom), left++; bottom row (left..right), bottom--; if left <= right: right col (bottom..top), right--; if top <= bottom: top row (right..left), top++.
- **Starter code:**

  ```js
  function spiralCounterclockwise(grid) {
    // TODO: return the values in counterclockwise spiral order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Spiral Fill

- **Difficulty:** Basic
- **Concepts:** direction index, turning at walls
- **Problem description:** Fill an `n` by `n` grid with the numbers `1` to `n * n` in clockwise spiral order, starting at the top-left. Use one direction array and turn right whenever the next cell is off the grid or already filled.
- **Input:** `n`, the grid size.
- **Output:** The filled grid.
- **Constraints:** `1 <= n <= 20`.
- **Example:**

  ```text
  Input:  spiralFill(3)
  Output: [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
  Input:  spiralFill(1)
  Output: [[1]]
  ```

- **Explanation:** The numbers go right along the top, down the right side, left along the bottom, up the left side, then into the centre.
- **Hints:**
  - **Hint 1:** Directions in clockwise order are right, down, left, up. Turning is `direction = (direction + 1) % 4`.
  - **Hint 2:** A cell holding `0` is still empty. Peek at the next cell; if it is outside or not `0`, turn first, then step.
  - **Hint 3:** direction = right; for value 1..n*n: put value at (row, col); look at next; if outside or filled: direction = (direction+1) % 4; recompute next; move to it.
- **Starter code:**

  ```js
  function spiralFill(n) {
    // TODO: return the n by n spiral-filled grid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Layer Number of Each Cell

- **Difficulty:** Basic
- **Concepts:** distance to the nearest edge
- **Problem description:** Build a grid of the given size in which each cell holds its layer number: 0 on the border, 1 on the next ring, and so on.
- **Input:** `rows`, `cols`.
- **Output:** A `rows` by `cols` grid of layer numbers.
- **Constraints:** `1 <= rows, cols <= 50`.
- **Example:**

  ```text
  Input:  layerMap(3, 4)
  Output: [[0, 0, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]]
  Input:  layerMap(1, 3)
  Output: [[0, 0, 0]]
  ```

- **Explanation:** Only the two middle cells of the middle row are one step away from every edge.
- **Hints:**
  - **Hint 1:** The layer of a cell is its distance to the closest of the four edges.
  - **Hint 2:** Distances are `row`, `col`, `rows - 1 - row` and `cols - 1 - col`; take the smallest with `Math.min`.
  - **Hint 3:** for each (row, col): layer = min(row, col, rows-1-row, cols-1-col).
- **Starter code:**

  ```js
  function layerMap(rows, cols) {
    // TODO: return the grid of layer numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Peel the Layers

- **Difficulty:** Basic
- **Concepts:** ring collection, single row and column
- **Problem description:** Peel a grid ring by ring. Return an array whose item `k` lists layer `k` clockwise, starting at that layer's top-left cell.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** An array of arrays, one per layer, outermost first.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  peelLayers([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
  Output: [[1, 2, 3, 4, 8, 12, 11, 10, 9, 5], [6, 7]]
  Input:  peelLayers([[1, 2], [3, 4]])
  Output: [[1, 2, 4, 3]]
  ```

- **Explanation:** Layer 0 is the border read clockwise. The rest is a 1 by 2 rectangle holding `6 7`, which is layer 1.
- **Hints:**
  - **Hint 1:** Keep four borders and shrink all of them after each layer.
  - **Hint 2:** Read the top and right sides always. Read the bottom side only if `bottom > top`, and the left side only if `right > left`, so a thin ring is not read twice.
  - **Hint 3:** while top <= bottom and left <= right: ring = top row; right col below it; if bottom > top: bottom row leftward; if right > left: left col upward (excluding corners); push ring; shrink all borders.
- **Starter code:**

  ```js
  function peelLayers(grid) {
    // TODO: return each layer, clockwise, as its own array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Zig-Zag Diagonal Read

- **Difficulty:** Basic
- **Concepts:** anti-diagonals, alternating direction
- **Problem description:** Read a grid along its anti-diagonals (cells with the same `row + col`), going up-right on even diagonals and down-left on odd ones, starting with the top-left cell. The reading path zig-zags like a snake across the corners.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** A flat array in zig-zag diagonal order.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  zigZagDiagonal([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: [1, 2, 4, 7, 5, 3, 6, 8, 9]
  Input:  zigZagDiagonal([[1, 2], [3, 4]])
  Output: [1, 2, 3, 4]
  ```

- **Explanation:** Diagonal 0 is `1`. Diagonal 1 (`2`, `4`) is read going down-left. Diagonal 2 (`3`, `5`, `7`) is read going up-right, so `7 5 3`.
- **Hints:**
  - **Hint 1:** All cells of one anti-diagonal share `row + col = d`, for `d` from 0 to `rows + cols - 2`.
  - **Hint 2:** For a given `d`, the rows run from `max(0, d - cols + 1)` to `min(d, rows - 1)`, and `col = d - row`. Walk that range up or down depending on `d`.
  - **Hint 3:** for d in 0..rows+cols-2: first = max(0, d-cols+1), last = min(d, rows-1); if d is odd: row from first up to last; else row from last down to first; push grid[row][d-row].
- **Starter code:**

  ```js
  function zigZagDiagonal(grid) {
    // TODO: return the zig-zag diagonal reading order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Flip and Invert Image

- **Difficulty:** Basic
- **Concepts:** reflect and change values in place
- **Problem description:** A black-and-white image is a grid of 0s and 1s. Flip every row left to right, then invert every value (0 becomes 1, 1 becomes 0). Do it in place and return the same grid.
- **Input:** `grid`, a rectangle of 0s and 1s.
- **Output:** The same grid, flipped and inverted.
- **Constraints:** At least one row and one column. Do not use `reverse`.
- **Example:**

  ```text
  Input:  flipAndInvert([[1, 1, 0], [1, 0, 1], [0, 0, 0]])
  Output: [[1, 0, 0], [0, 1, 0], [1, 1, 1]]
  Input:  flipAndInvert([[1]])
  Output: [[0]]
  ```

- **Explanation:** Row `1 1 0` flips to `0 1 1` and inverts to `1 0 0`. The middle cell of an odd-width row is only inverted.
- **Hints:**
  - **Hint 1:** Swap-from-both-ends works, but you also invert while swapping.
  - **Hint 2:** With `left` and `right`, store `1 - rightValue` into `left` and `1 - leftValue` into `right`. When they are the same cell, this inverts it once.
  - **Hint 3:** for each row: left = 0, right = cols-1; while left <= right: a = row[left], b = row[right]; row[left] = 1-b; row[right] = 1-a; left++; right--.
- **Starter code:**

  ```js
  function flipAndInvert(grid) {
    // TODO: flip each row, invert each value, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Set Matrix Zeroes

- **Difficulty:** Basic
- **Concepts:** marking before changing
- **Problem description:** If a cell holds 0, its entire row and its entire column must become 0. Zeros that you write while working must not cause more zeroing: only the zeros that were in the grid at the start count. Change the grid in place and return it.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** The same grid after zeroing.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  setZeroes([[1, 2, 3], [4, 0, 6], [7, 8, 9]])
  Output: [[1, 0, 3], [0, 0, 0], [7, 0, 9]]
  Input:  setZeroes([[1, 2], [3, 4]])
  Output: [[1, 2], [3, 4]]
  ```

- **Explanation:** The only original zero is at `(1, 1)`, so row 1 and column 1 become zero.
- **Hints:**
  - **Hint 1:** If you zero a row as soon as you find a 0, later cells see new zeros. Note the rows and columns first.
  - **Hint 2:** Use two arrays of booleans (`rowHasZero`, `colHasZero`), fill them in one pass, then zero cells in a second pass.
  - **Hint 3:** pass 1: if grid[r][c] == 0: rowHasZero[r] = true; colHasZero[c] = true. pass 2: if rowHasZero[r] or colHasZero[c]: grid[r][c] = 0.
- **Starter code:**

  ```js
  function setZeroes(grid) {
    // TODO: zero the rows and columns of original zeros, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Search a Flat-Sorted Grid

- **Difficulty:** Basic
- **Concepts:** binary search on a flat index
- **Problem description:** Each row of the grid is sorted, and each row begins with a number larger than the last number of the row above it. Find a target using binary search over all `rows * cols` cells as if they were one long list.
- **Input:** `grid` and `target`.
- **Output:** `[row, col]` of the target, or `[-1, -1]` if it is missing.
- **Constraints:** Values are distinct; at least one row and one column. Do not scan row by row.
- **Example:**

  ```text
  Input:  searchFlatSorted([[1, 3, 5], [7, 9, 11], [13, 15, 17]], 9)
  Output: [1, 1]
  Input:  searchFlatSorted([[1, 3, 5], [7, 9, 11], [13, 15, 17]], 8)
  Output: [-1, -1]
  ```

- **Explanation:** Read in row-major order the grid is `1 3 5 7 9 11 13 15 17`, a sorted list. `9` is at flat position 4, which is row 1, column 1.
- **Hints:**
  - **Hint 1:** A flat position `p` corresponds to one cell. Which row and column?
  - **Hint 2:** `row = Math.floor(p / cols)` and `col = p % cols`. Then do ordinary binary search on `p` from `0` to `rows * cols - 1`.
  - **Hint 3:** low = 0, high = rows*cols-1; while low <= high: mid = floor((low+high)/2); value = grid[floor(mid/cols)][mid % cols]; compare with target and move low or high.
- **Starter code:**

  ```js
  function searchFlatSorted(grid, target) {
    // TODO: binary search over the flat positions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Skyline Raise Budget

- **Difficulty:** Basic
- **Concepts:** row and column maxima
- **Problem description:** Each cell of a city grid holds a building height. Seen from the north or south, the skyline is the tallest building in each column; from the east or west, the tallest in each row. You may raise buildings as long as **all four skylines stay the same**. Return the total height you can add.
- **Input:** `grid`, a square or rectangle of heights (non-negative integers).
- **Output:** The maximum total height increase.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  totalRaise([[3, 0, 8, 4], [2, 4, 5, 7], [9, 2, 6, 3], [0, 3, 1, 0]])
  Output: 35
  Input:  totalRaise([[1, 2], [3, 4]])
  Output: 1
  ```

- **Explanation:** A building can grow until it hits the smaller of its row maximum and column maximum. In the second grid only the `1` can grow, to `min(2, 3) = 2`.
- **Hints:**
  - **Hint 1:** Compute each row's maximum and each column's maximum first.
  - **Hint 2:** For each cell, the new height is `Math.min(rowMax[row], colMax[col])`; add the difference from the current height.
  - **Hint 3:** rowMax[r] = max of row r; colMax[c] = max of column c; answer = sum over cells of min(rowMax[r], colMax[c]) - grid[r][c].
- **Starter code:**

  ```js
  function totalRaise(grid) {
    // TODO: return the total height that can be added
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Largest Hourglass Total

- **Difficulty:** Basic
- **Concepts:** fixed shape with offsets
- **Problem description:** An hourglass is the 7 cells you get from a 3 by 3 block by removing the left and right cells of its middle row: the top row, the centre, and the bottom row. Return the largest hourglass total in a grid.
- **Input:** `grid`, with at least 3 rows and 3 columns, of integers (possibly negative).
- **Output:** The largest hourglass total.
- **Constraints:** `3 <= rows, cols <= 50`.
- **Example:**

  ```text
  Input:  largestHourglass([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: 35
  Input:  largestHourglass([[-1, -1, -1], [-1, -1, -1], [-1, -1, -1]])
  Output: -7
  ```

- **Explanation:** The only hourglass in a 3 by 3 grid is `1 2 3 / 5 / 7 8 9`, which totals 35. In the second grid seven cells of `-1` give `-7`.
- **Hints:**
  - **Hint 1:** Treat each cell as the top-left of a 3 by 3 block; how many valid top-left cells are there?
  - **Hint 2:** Top-left rows run `0..rows-3`, columns `0..cols-3`. Add the three top cells, the centre and the three bottom cells.
  - **Hint 3:** best = -Infinity; for r in 0..rows-3, c in 0..cols-3: total = row r cols c..c+2, plus grid[r+1][c+1], plus row r+2 cols c..c+2; best = max(best, total).
- **Starter code:**

  ```js
  function largestHourglass(grid) {
    // TODO: return the largest hourglass total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Rotate Image in Place

- **Difficulty:** Intermediate
- **Concepts:** four-way swap by layer
- **Problem description:** Rotate a square image 90 degrees clockwise **without** making a second grid and **without** the transpose trick: move cells four at a time, one ring at a time. Return the same grid.
- **Input:** `grid`, an `n` by `n` grid.
- **Output:** The same grid, rotated.
- **Constraints:** `1 <= n <= 20`. Auxiliary space must be O(1).
- **Example:**

  ```text
  Input:  rotateImage([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
  Input:  rotateImage([[1, 2], [3, 4]])
  Output: [[3, 1], [4, 2]]
  ```

- **Explanation:** In the 3 by 3 case the corner `1` goes to the top-right, `3` to the bottom-right, `9` to the bottom-left, `7` to the top-left: four cells move in a cycle.
- **Hints:**
  - **Hint 1:** Each cell on a ring belongs to a group of four that move in a cycle (top, right, bottom, left).
  - **Hint 2:** For layer `L`, `first = L`, `last = n - 1 - L`. For each `i` from `first` to `last - 1`, swap the four cells at offset `i - first`.
  - **Hint 3:** save top = grid[first][i]; top <- left = grid[last-offset][first]; left <- bottom = grid[last][last-offset]; bottom <- right = grid[i][last]; right <- saved top.
- **Starter code:**

  ```js
  function rotateImage(grid) {
    // TODO: rotate clockwise in place with four-way swaps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Spiral by Turning at Walls

- **Difficulty:** Intermediate
- **Concepts:** direction array with visited marks
- **Problem description:** Return the clockwise spiral order of a grid without using four border variables. Instead walk one step at a time in the current direction, remember which cells you have read, and turn right whenever the next cell is off the grid or already read.
- **Input:** `grid`, a rectangle of numbers.
- **Output:** A flat array in clockwise spiral order.
- **Constraints:** At least one row and one column. Do not change `grid`.
- **Example:**

  ```text
  Input:  spiralByTurning([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]
  Input:  spiralByTurning([[1, 2], [3, 4]])
  Output: [1, 2, 4, 3]
  ```

- **Explanation:** Right across the top (1 2 3), turn at the wall, down (6 9), turn, left (8 7), turn, up (4), turn at the read cell, right (5).
- **Hints:**
  - **Hint 1:** You need a second grid of true/false marks, the same size as `grid`.
  - **Hint 2:** Direction order for clockwise: right, down, left, up. The loop runs exactly `rows * cols` times, so you never need to test for "finished".
  - **Hint 3:** direction = 0 (right); repeat rows*cols times: read the cell, mark it; next = cell + step; if next is outside or marked: direction = (direction+1) % 4, recompute next; move to next.
- **Starter code:**

  ```js
  function spiralByTurning(grid) {
    // TODO: spiral order using a direction array and visited marks
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Longest Line of Ones

- **Difficulty:** Intermediate
- **Concepts:** four line directions, walking from line starts
- **Problem description:** In a 0/1 grid, a line is consecutive 1s along a row, a column, a diagonal (down-right) or an anti-diagonal (down-left). Return the length of the longest line.
- **Input:** `grid`, a rectangle of 0s and 1s.
- **Output:** The longest line length (0 if there is no 1).
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  longestLine([[0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1]])
  Output: 3
  Input:  longestLine([[0, 0], [0, 0]])
  Output: 0
  ```

- **Explanation:** The diagonal `(0, 1)`, `(1, 2)`, `(2, 3)` is three 1s long; no row or column has three.
- **Hints:**
  - **Hint 1:** Four steps cover all directions: `(0, 1)`, `(1, 0)`, `(1, 1)` and `(1, -1)`.
  - **Hint 2:** For each direction, only start counting at a 1 whose previous cell (cell minus step) is not a 1, then walk forward.
  - **Hint 3:** for each cell that is 1 and each direction: if the previous cell in that direction is not a 1: walk forward counting 1s; best = max(best, length).
- **Starter code:**

  ```js
  function longestLine(grid) {
    // TODO: return the longest run of 1s in any of the four directions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Staircase Search

- **Difficulty:** Intermediate
- **Concepts:** corner walk, discarding a row or column
- **Problem description:** Every row of the grid is sorted left to right and every column top to bottom (rows do **not** chain). Search for a target by starting at the top-right corner, and report both whether it was found and how many cells you examined.
- **Input:** `grid` and `target`.
- **Output:** An object `{ found, steps }` where `steps` is the number of cells examined.
- **Constraints:** Distinct or repeated values allowed; at least one row and one column.
- **Example:**

  ```text
  Input:  staircaseSearch([[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]], 14)
  Output: { found: true, steps: 5 }
  Input:  staircaseSearch([[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]], 0)
  Output: { found: false, steps: 4 }
  ```

- **Explanation:** Walk 11, 12 (down), 16 (left), 9 (down), 14 found: 5 cells. For 0 every cell is too large, so the walk goes left 11, 7, 4, 1 and leaves the grid.
- **Hints:**
  - **Hint 1:** At the top-right, one neighbour direction is smaller and the other is larger.
  - **Hint 2:** If the cell is bigger than the target, move left (the rest of its column is bigger too). If smaller, move down (the rest of its row to the left is smaller too).
  - **Hint 3:** row = 0, col = cols-1; while row < rows and col >= 0: steps++; if cell equals target: found; if cell > target: col--; else row++.
- **Starter code:**

  ```js
  function staircaseSearch(grid, target) {
    // TODO: return { found, steps } using the top-right corner walk
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Count at Most in a Sorted Grid

- **Difficulty:** Intermediate
- **Concepts:** staircase that counts a whole column at once
- **Problem description:** Rows and columns of the grid are sorted in increasing order. Count how many cells hold a value less than or equal to `limit`, without checking every cell.
- **Input:** `grid` and `limit`.
- **Output:** The count of cells with value `<= limit`.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  countAtMost([[1, 4, 7], [2, 5, 8], [3, 6, 9]], 5)
  Output: 5
  Input:  countAtMost([[1, 4, 7], [2, 5, 8], [3, 6, 9]], 0)
  Output: 0
  ```

- **Explanation:** The values not above 5 are `1, 2, 3, 4, 5`.
- **Hints:**
  - **Hint 1:** Start at the bottom-left corner: it is the largest value in its column that is still in its row-prefix.
  - **Hint 2:** If the cell is `<= limit`, everything above it in this column is too, so add `row + 1` and move right. Otherwise move up.
  - **Hint 3:** row = rows-1, col = 0, count = 0; while row >= 0 and col < cols: if grid[row][col] <= limit: count += row+1; col++; else row--.
- **Starter code:**

  ```js
  function countAtMost(grid, limit) {
    // TODO: count cells <= limit with a staircase walk
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Hollow Frame Total

- **Difficulty:** Intermediate
- **Concepts:** 2D prefix totals: outer minus inner
- **Problem description:** For each query rectangle, return the total of the cells on its **frame**, which means the cells in its first and last row and first and last column. Answer many queries quickly using a prefix table built once.
- **Input:** `grid`, `queries` (array of `[row1, col1, row2, col2]`, inclusive corners).
- **Output:** An array with one frame total per query.
- **Constraints:** Valid corners with `row1 <= row2` and `col1 <= col2`. A rectangle of one or two rows (or columns) is all frame.
- **Example:**

  ```text
  Input:  frameTotals([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], [[0, 0, 2, 3], [1, 1, 2, 2]])
  Output: [65, 34]
  Input:  frameTotals([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], [[1, 1, 1, 1]])
  Output: [6]
  ```

- **Explanation:** The whole grid totals 78 and its inner cells `6 + 7` are 13, so the frame is 65. The 2 by 2 rectangle has no inner cells, so its frame is all 34.
- **Hints:**
  - **Hint 1:** frame = whole rectangle minus the inner rectangle.
  - **Hint 2:** The inner rectangle is `(row1 + 1, col1 + 1)` to `(row2 - 1, col2 - 1)` and exists only if the rectangle has at least 3 rows and 3 columns.
  - **Hint 3:** build prefix with an extra zero row and column; rect(r1,c1,r2,c2) = P[r2+1][c2+1] - P[r1][c2+1] - P[r2+1][c1] + P[r1][c1]; frame = rect(all) - (inner exists ? rect(inner) : 0).
- **Starter code:**

  ```js
  function frameTotals(grid, queries) {
    // TODO: return the frame total of each query rectangle
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Equal Sum Grid Cut

- **Difficulty:** Intermediate
- **Concepts:** row and column totals with a running sum
- **Problem description:** Can one straight cut, either between two rows or between two columns, split the grid into two non-empty parts with exactly equal totals?
- **Input:** `grid`, a rectangle of non-negative integers.
- **Output:** `true` or `false`.
- **Constraints:** A grid with one row can only be cut between columns, and so on; a 1 by 1 grid cannot be cut.
- **Example:**

  ```text
  Input:  canCutEqually([[1, 4], [2, 3]])
  Output: true
  Input:  canCutEqually([[1, 2], [3, 5]])
  Output: false
  ```

- **Explanation:** Cutting between the rows gives `1 + 4 = 5` on top and `2 + 3 = 5` below. In the second grid the row cut gives 3 and 8 and the column cut 4 and 7.
- **Hints:**
  - **Hint 1:** A cut needs the total of everything on one side, which is a running sum of row totals (or column totals).
  - **Hint 2:** The grid total is `T`. A cut works when the running total on the first side is exactly `T / 2`. Compare `2 * running === T` to avoid fractions.
  - **Hint 3:** compute rowTotals, colTotals, T. running = 0; for i in 0..rows-2: running += rowTotals[i]; if 2*running == T return true. Repeat for columns.
- **Starter code:**

  ```js
  function canCutEqually(grid) {
    // TODO: return true when a row cut or a column cut splits the total in half
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Wildfire Step In Place

- **Difficulty:** Intermediate
- **Concepts:** two-state encoding for a simultaneous update
- **Problem description:** A forest grid holds 0 (empty), 1 (tree) and 2 (burning). In one step, **at the same moment**: every burning cell becomes empty, and every tree with at least one burning neighbour (up, right, down, left) starts burning. Other cells stay. Update the grid in place with no copy and return it.
- **Input:** `grid` of 0, 1, 2.
- **Output:** The same grid after one step.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  wildfireStep([[1, 2, 1], [1, 1, 1]])
  Output: [[2, 0, 2], [1, 2, 1]]
  Input:  wildfireStep([[2, 1, 1]])
  Output: [[0, 2, 1]]
  ```

- **Explanation:** The fire at `(0, 1)` ignites its three neighbours and burns out. The tree at `(0, 2)` of the second grid is two steps away, so it does not ignite yet.
- **Hints:**
  - **Hint 1:** If you turn a burning cell into 0 at once, its neighbours no longer see the fire.
  - **Hint 2:** Use temporary codes: `3` = burning now, empty next; `5` = tree now, burning next. A neighbour counts as burning if it is `2` or `3`.
  - **Hint 3:** pass 1: if cell is 2: set 3; else if cell is 1 and a neighbour is 2 or 3: set 5. pass 2: 3 becomes 0, 5 becomes 2.
- **Starter code:**

  ```js
  const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]];

  function wildfireStep(grid) {
    // TODO: update all cells at once, in place, using temporary codes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Check a Sudoku Board

- **Difficulty:** Intermediate
- **Concepts:** sets per row, column and box
- **Problem description:** A partly filled 9 by 9 sudoku board is valid if no digit repeats in any row, any column, or any of the nine 3 by 3 boxes. Blank cells are `.` and are ignored. Do not try to solve the board.
- **Input:** `board`, an array of 9 strings of length 9 with characters `1`-`9` or `.`.
- **Output:** `true` or `false`.
- **Constraints:** The board always has 9 rows and 9 columns.
- **Example:**

  ```text
  Input:  rows 53..7.... / 6..195... / .98....6. / 8...6...3 / 4..8.3..1 / 7...2...6 / .6....28. / ...419..5 / ....8..79
  Output: true
  Input:  the same board with row 0 changed to 83..7....
  Output: false
  ```

- **Explanation:** Changing the first row to start with `8` puts two 8s in column 0 (rows 0 and 3), and also two 8s in box 0.
- **Hints:**
  - **Hint 1:** Keep 9 Sets for rows, 9 for columns and 9 for boxes.
  - **Hint 2:** The box number of `(row, col)` is `Math.floor(row / 3) * 3 + Math.floor(col / 3)`. If a digit is already in any of the three sets, return false.
  - **Hint 3:** for each cell that is not ".": digit; box = floor(row/3)*3 + floor(col/3); if rows[row], cols[col] or boxes[box] has digit: return false; add it to all three. return true.
- **Starter code:**

  ```js
  function isValidSudoku(board) {
    // TODO: return true when no row, column or box repeats a digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Fix the Lost Corner

- **Difficulty:** Intermediate
- **Concepts:** four-way swap needs a saved value
- **Problem description:** The function below should rotate only the **outer ring** of a square grid one quarter turn clockwise, leaving inner cells alone. The top-right corner of each group ends up with the wrong value. Find the bug and fix it.
- **Input:** `grid`, an `n` by `n` grid.
- **Output:** The same grid with the outer ring rotated.
- **Constraints:** `1 <= n <= 20`.
- **Example:**

  ```text
  Input:  rotateOuterLayer([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
  Input:  rotateOuterLayer([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]])
  Output: [[13, 9, 5, 1], [14, 6, 7, 2], [15, 10, 11, 3], [16, 12, 8, 4]]
  ```

- **Explanation:** In a 4 by 4 grid only the 12 border cells move. The inner `6 7 / 10 11` stay.
- **Hints:**
  - **Hint 1:** Look at the last line inside the loop: which value does it copy?
  - **Hint 2:** By then `grid[0][i]` has already been overwritten with the old left value. The old top value must be saved before the first assignment.
  - **Hint 3:** save top = grid[0][i] first; then top <- left, left <- bottom, bottom <- right, and finally right <- the saved top.
- **Starter code:**

  ```js
  function rotateOuterLayer(grid) {
    const last = grid.length - 1;
    for (let i = 0; i < last; i++) {
      // TODO: the old top value is lost; save it before the first assignment
      grid[0][i] = grid[last - i][0];
      grid[last - i][0] = grid[last][last - i];
      grid[last][last - i] = grid[i][last];
      grid[i][last] = grid[0][i];
    }
    return grid;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Spiral Walk Outward

- **Difficulty:** Medium
- **Concepts:** spiral with growing leg lengths
- **Problem description:** Start at a cell of a grid facing east. Walk a spiral outward: 1 step east, 1 step south, 2 steps west, 2 steps north, 3 steps east, 3 steps south, and so on. The walk may leave the grid and come back. Return the grid cells in the order they are first reached, stopping when every cell has been visited.
- **Input:** `rows`, `cols`, `startRow`, `startCol`.
- **Output:** An array of `[row, col]` pairs, one per cell.
- **Constraints:** `1 <= rows, cols <= 100`; the start is inside the grid.
- **Example:**

  ```text
  Input:  spiralWalkOutward(1, 4, 0, 0)
  Output: [[0, 0], [0, 1], [0, 2], [0, 3]]
  Input:  spiralWalkOutward(3, 3, 1, 1)
  Output: [[1, 1], [1, 2], [2, 2], [2, 1], [2, 0], [1, 0], [0, 0], [0, 1], [0, 2]]
  ```

- **Explanation:** From the centre: east to `(1, 2)`, south to `(2, 2)`, west two steps to `(2, 1)`, `(2, 0)`, north two to `(1, 0)`, `(0, 0)`, east three to `(0, 1)`, `(0, 2)` and one cell outside, which is skipped.
- **Hints:**
  - **Hint 1:** The leg lengths are 1, 1, 2, 2, 3, 3, ... and the directions cycle east, south, west, north.
  - **Hint 2:** Walk every step of every leg, even outside the grid, but record a cell only when it is inside. Stop when you have recorded `rows * cols` cells.
  - **Hint 3:** leg = 1; d = 0; while recorded < rows*cols: repeat twice: walk leg steps in direction d (record cells inside the grid); d = (d+1) % 4. then leg++.
- **Starter code:**

  ```js
  function spiralWalkOutward(rows, cols, startRow, startCol) {
    // TODO: return the cells in the order the outward spiral reaches them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Rotate the Box of Stones

- **Difficulty:** Medium
- **Concepts:** settle in one direction, then rotate
- **Problem description:** A box is a grid of `"#"` (stone), `"*"` (fixed obstacle) and `"."` (empty). First every stone falls to the **right** until it hits an obstacle, another stone or the wall. Then the box is rotated 90 degrees clockwise. Return the resulting grid; the input must stay unchanged.
- **Input:** `box`, an array of arrays of the three characters.
- **Output:** The rotated box (`cols` rows by `rows` columns).
- **Constraints:** At least one row and one column. Obstacles do not move and stones do not pass them.
- **Example:**

  ```text
  Input:  rotateBox([['#', '.', '#']])
  Output: [['.'], ['#'], ['#']]
  Input:  rotateBox([['#', '.', '*', '.'], ['#', '#', '*', '.']])
  Output: [['#', '.'], ['#', '#'], ['*', '*'], ['.', '.']]
  ```

- **Explanation:** In the first row the stones slide right to `. # #`; rotating the single row gives a column read top to bottom.
- **Hints:**
  - **Hint 1:** Right in the original becomes down after a clockwise turn, so settling before rotating is the same as gravity afterwards.
  - **Hint 2:** For each row, scan from the right with an `emptySlot` pointer. An obstacle resets `emptySlot` to just left of it; a stone moves to `emptySlot`.
  - **Hint 3:** copy the row; emptySlot = cols-1; for col from cols-1 down to 0: if "*": emptySlot = col-1; if "#": set col to "."; set emptySlot to "#"; emptySlot--. Then result[col][rows-1-row] = settled[row][col].
- **Starter code:**

  ```js
  function rotateBox(box) {
    // TODO: let stones fall right, then rotate clockwise into a new grid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Largest Square Under Budget

- **Difficulty:** Medium
- **Concepts:** 2D prefix totals for squares
- **Problem description:** Find the largest side length `k` such that some `k` by `k` square of the grid has a total of at most `budget`. Return 0 if even a single cell is too large.
- **Input:** `grid` of non-negative integers, `budget`.
- **Output:** The largest side length.
- **Constraints:** At least one row and one column. Values are never negative, so if no `k` by `k` square fits, no larger one does.
- **Example:**

  ```text
  Input:  largestSquareSide([[1, 1, 3, 2, 4, 3, 2], [1, 1, 3, 2, 4, 3, 2], [1, 1, 3, 2, 4, 3, 2]], 4)
  Output: 2
  Input:  largestSquareSide([[2, 2], [2, 2]], 1)
  Output: 0
  ```

- **Explanation:** The top-left 2 by 2 block `1 1 / 1 1` totals 4. No 3 by 3 square fits within 4.
- **Hints:**
  - **Hint 1:** Summing every square from scratch is slow. A 2D prefix table gives any square total in four lookups.
  - **Hint 2:** Try sides `1, 2, 3, ...`; for each, test every top-left corner. Stop at the first side where no square fits.
  - **Hint 3:** build prefix; for side = 1..min(rows, cols): found = any square of that side with total <= budget; if not found: stop; else best = side.
- **Starter code:**

  ```js
  function largestSquareSide(grid, budget) {
    // TODO: return the largest side whose square total fits the budget
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Rotate the Rings

- **Difficulty:** Medium
- **Concepts:** extract, shift and write back each layer
- **Problem description:** Treat each ring (layer) of the grid as a circle of cells. Rotate every ring `k` cells **counterclockwise**: each value moves `k` places along its ring against the clockwise direction. Return the same grid.
- **Input:** `grid` (even number of rows and columns, so every ring has at least 4 cells) and `k`.
- **Output:** The same grid after rotating every ring.
- **Constraints:** `2 <= rows, cols <= 50`, both even; `0 <= k <= 10^9`. Use `k % ringLength`.
- **Example:**

  ```text
  Input:  rotateRings([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 2)
  Output: [[3, 4, 8, 12], [2, 11, 10, 16], [1, 7, 6, 15], [5, 9, 13, 14]]
  Input:  rotateRings([[1, 2], [3, 4]], 1)
  Output: [[2, 4], [1, 3]]
  ```

- **Explanation:** The outer ring read clockwise is `1 2 3 4 8 12 16 15 14 13 9 5`. Moving it two places counterclockwise puts `3` where `1` was, and so on.
- **Hints:**
  - **Hint 1:** First list the coordinates of one ring in clockwise order.
  - **Hint 2:** If `values` holds the ring clockwise, the new value at clockwise position `i` is `values[(i + k) % length]`. Write the values back to the same coordinates.
  - **Hint 3:** for each layer: cells = clockwise coordinates; values = their values; for i in 0..len-1: set cells[i] to values[(i+k) % len].
- **Starter code:**

  ```js
  function rotateRings(grid, k) {
    // TODO: rotate every ring k places counterclockwise, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Find a Forced Sudoku Cell

- **Difficulty:** Medium
- **Concepts:** candidate digits from row, column and box
- **Problem description:** In a partly filled sudoku, an empty cell is **forced** when exactly one digit fits it (the digit appears in none of its row, column or box). Return the first forced cell in row-major order as `[row, col, digit]`, or `null` if there is none. Do not change the board.
- **Input:** `board`, 9 strings of 9 characters (`1`-`9` or `.`), assumed valid.
- **Output:** `[row, col, digit]` (digit as a number) or `null`.
- **Constraints:** Only empty cells are examined.
- **Example:**

  ```text
  Input:  the board 53..7.... / 6..195... / .98....6. / 8...6...3 / 4..8.3..1 / 7...2...6 / .6....28. / ...419..5 / ....8..79
  Output: [4, 4, 5]
  Input:  an entirely blank board
  Output: null
  ```

- **Explanation:** Cell `(4, 4)` sees digits `1 2 3 4 6 7 8 9` in its row, column and box, so only `5` fits. Earlier empty cells each have two or more candidates.
- **Hints:**
  - **Hint 1:** Write a helper that lists the digits allowed in one cell.
  - **Hint 2:** A digit is allowed if no cell in the row, in the column, or in the 3 by 3 box (top-left corner `floor(row / 3) * 3`, `floor(col / 3) * 3`) holds it.
  - **Hint 3:** for each empty cell in row-major order: candidates = digits 1..9 not found in row, column or box; if exactly one: return [row, col, thatDigit]. return null.
- **Starter code:**

  ```js
  function findForcedCell(board) {
    // TODO: return [row, col, digit] for the first forced cell, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Largest Plus Sign

- **Difficulty:** Medium
- **Concepts:** four directional run lengths
- **Problem description:** An `n` by `n` grid is all 1s except for some mines (0s). A plus sign of order `k` has a centre of 1 and arms of length `k - 1` of 1s going up, down, left and right (so it reaches `k - 1` cells in each direction). Return the largest order of any plus sign, or 0 if there are only mines.
- **Input:** `n` and `mines`, an array of `[row, col]` mine positions.
- **Output:** The largest order.
- **Constraints:** `1 <= n <= 100`.
- **Example:**

  ```text
  Input:  largestPlus(5, [[4, 2]])
  Output: 2
  Input:  largestPlus(1, [[0, 0]])
  Output: 0
  ```

- **Explanation:** In a 5 by 5 grid with one mine at `(4, 2)`, the centre `(2, 2)` would need 2 cells below, but the mine stops it at one. A plus of order 2 fits, for example around `(1, 1)`.
- **Hints:**
  - **Hint 1:** A cell's order is the smallest of four numbers: how many 1s in a row you see going up, down, left and right (counting itself).
  - **Hint 2:** Sweep each direction once, keeping a running count that resets at a mine, and store the minimum in a table.
  - **Hint 3:** arm[r][c] = n at first; for each row sweep left to right then right to left, and each column sweep top to bottom then bottom to top: run = (cell is 1) ? run+1 : 0; arm = min(arm, run). answer = max of arm.
- **Starter code:**

  ```js
  function largestPlus(n, mines) {
    // TODO: return the largest plus sign order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Median of a Row-Sorted Grid

- **Difficulty:** Medium
- **Concepts:** binary search on value, counting per row
- **Problem description:** Each row of the grid is sorted, but rows are unrelated. The total number of cells is odd. Find the median (the middle value when all cells are sorted) without sorting or flattening the grid.
- **Input:** `grid`, rows sorted ascending; `rows * cols` is odd.
- **Output:** The median value.
- **Constraints:** At least one row and one column.
- **Example:**

  ```text
  Input:  medianOfGrid([[1, 1, 2], [2, 3, 3], [1, 3, 4]])
  Output: 2
  Input:  medianOfGrid([[1, 1, 3, 3, 4]])
  Output: 3
  ```

- **Explanation:** All nine values sorted are `1 1 1 2 2 3 3 3 4`; the middle (5th) is `2`.
- **Hints:**
  - **Hint 1:** Instead of positions, search over **values**. For a guess, how many cells are `<= guess`?
  - **Hint 2:** Each row is sorted, so binary search in each row counts its values `<= guess`. The median is the smallest guess whose count reaches `(total + 1) / 2`.
  - **Hint 3:** low = smallest value, high = largest; while low < high: mid = floor((low+high)/2); if count(<= mid) >= need: high = mid; else low = mid+1. return low.
- **Starter code:**

  ```js
  function medianOfGrid(grid) {
    // TODO: return the median using a binary search on the value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: One Crush Round

- **Difficulty:** Medium
- **Concepts:** in-place marking, then gravity
- **Problem description:** A candy board is a grid of positive numbers (colours) and 0 (empty). In **one round**, every horizontal or vertical run of three or more equal non-zero numbers is crushed at the same moment (become 0). Then candies fall down within each column to fill the gaps. Change the board in place using negative numbers as temporary marks, and return it.
- **Input:** `board`, a rectangle of non-negative integers.
- **Output:** The same board after one round.
- **Constraints:** At least one row and one column. Only one round, not repeated until stable.
- **Example:**

  ```text
  Input:  crushOnce([[4, 0, 0], [1, 1, 1], [4, 2, 3]])
  Output: [[0, 0, 0], [4, 0, 0], [4, 2, 3]]
  Input:  crushOnce([[1, 2, 3], [4, 5, 6]])
  Output: [[1, 2, 3], [4, 5, 6]]
  ```

- **Explanation:** The row `1 1 1` is crushed. The 4 above it falls one place down to the second row of column 0.
- **Hints:**
  - **Hint 1:** Marking must not hide a number you still need to compare: a crushed cell may be part of a second run.
  - **Hint 2:** Mark by negating (`-value`) and compare with `Math.abs`. Mark horizontal runs first, then vertical, then clear marks and drop.
  - **Hint 3:** for each triple in a row or column with equal abs value > 0: negate all three (store -abs). Then per column: write pointer from the bottom; copy each positive value down; fill the rest with 0.
- **Starter code:**

  ```js
  function crushOnce(board) {
    // TODO: mark runs with negatives, then drop candies, in place
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Score After Flipping Lines

- **Difficulty:** Medium
- **Concepts:** greedy flips on rows and columns
- **Problem description:** Each row of a 0/1 grid is a binary number (left digit largest). You may flip any row or any column (0 becomes 1 and 1 becomes 0 across the whole line) any number of times. Return the largest possible sum of the row numbers.
- **Input:** `grid`, a rectangle of 0s and 1s.
- **Output:** The maximum sum of the row numbers.
- **Constraints:** `1 <= rows, cols <= 20`.
- **Example:**

  ```text
  Input:  flipScore([[0, 0, 1, 1], [1, 0, 1, 0], [1, 1, 0, 0]])
  Output: 39
  Input:  flipScore([[0]])
  Output: 1
  ```

- **Explanation:** After the best flips the rows are `1111`, `1001`, `1111` = 15 + 9 + 15 = 39.
- **Hints:**
  - **Hint 1:** The leftmost digit is worth more than all other digits together, so every row should start with 1.
  - **Hint 2:** Flip a row when its first cell is 0. Then, for each remaining column independently, flip it if that gives more ones. A column's ones count is worth `ones * 2^(cols - 1 - col)`.
  - **Hint 3:** for each column: ones = count of cells equal to 1 after treating rows whose first cell is 0 as flipped; best = max(ones, rows-ones); score += best * 2^(cols-1-col).
- **Starter code:**

  ```js
  function flipScore(grid) {
    // TODO: return the maximum score after any flips
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Design a Rotating Grid

- **Difficulty:** Medium
- **Concepts:** lazy rotation by coordinate mapping
- **Problem description:** Design a class that holds a grid and can be rotated many times cheaply. A rotation must not move any data: remember how many quarter turns have been made and translate coordinates when a cell is read.
- **Input:** `new RotatingGrid(grid)`, then calls to `rotateClockwise()`, `rotateCounterclockwise()`, `rowCount()`, `colCount()`, `get(row, col)` (in the current view) and `toArray()` (a new grid of the current view).
- **Output:** Each method as described.
- **Constraints:** `1 <= rows, cols <= 100`; `get` always receives a valid coordinate of the current view.
- **Example:**

  ```text
  grid = new RotatingGrid([[1, 2, 3], [4, 5, 6]])
  grid.rotateClockwise()
  grid.rowCount() -> 3     grid.colCount() -> 2
  grid.get(0, 0) -> 4      grid.toArray() -> [[4, 1], [5, 2], [6, 3]]
  grid.rotateCounterclockwise(); grid.rotateCounterclockwise()
  grid.toArray() -> [[3, 6], [2, 5], [1, 4]]
  ```

- **Explanation:** One clockwise turn gives `4 1 / 5 2 / 6 3`. Two counterclockwise turns from there are one counterclockwise turn net from the start, which gives `3 6 / 2 5 / 1 4`.
- **Hints:**
  - **Hint 1:** Store the original grid and `turns` from 0 to 3. A rotation is just `turns` changing.
  - **Hint 2:** For a view cell `(row, col)` with original size `R` by `C`: turns 0 reads `(row, col)`; turns 1 reads `(R - 1 - col, row)`; turns 2 reads `(R - 1 - row, C - 1 - col)`; turns 3 reads `(col, C - 1 - row)`.
  - **Hint 3:** turns = (turns + 1) % 4 for clockwise, (turns + 3) % 4 for counterclockwise; rowCount and colCount swap when turns is odd; get maps through the table above; toArray builds rows with get.
- **Starter code:**

  ```js
  class RotatingGrid {
    constructor(grid) {
      // TODO: store the grid and the number of quarter turns
    }
    rotateClockwise() {
      // TODO
    }
    rotateCounterclockwise() {
      // TODO
    }
    rowCount() {
      // TODO
    }
    colCount() {
      // TODO
    }
    get(row, col) {
      // TODO
    }
    toArray() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints



## Self-assessment checklist

- [ ] I solved at least 40 problems without opening Hint 3.
- [ ] I tested every solution on a single row, a single column and a 1 by 1 grid.
- [ ] I can rotate a square grid in place and explain every swap.
- [ ] I can write a spiral without looking at any code.
- [ ] I can say which of my solutions use O(1) extra space and which build a new grid.
- [ ] I re-did the problems I needed hints for, one week later.

## Solutions and Explanations

### Solution 01: Direction Array Neighbours

```js
const assert = require('node:assert/strict');

const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]];

function neighbourCells(rows, cols, row, col) {
  const cells = [];
  for (let d = 0; d < DIRECTIONS.length; d++) {
    const nextRow = row + DIRECTIONS[d][0];
    const nextCol = col + DIRECTIONS[d][1];
    if (nextRow >= 0 && nextRow < rows && nextCol >= 0 && nextCol < cols) {
      cells.push([nextRow, nextCol]);
    }
  }
  return cells;
}

assert.deepEqual(neighbourCells(3, 3, 1, 1), [[0, 1], [1, 2], [2, 1], [1, 0]]);
assert.deepEqual(neighbourCells(3, 3, 0, 0), [[0, 1], [1, 0]]);
assert.deepEqual(neighbourCells(1, 1, 0, 0), []);
assert.deepEqual(neighbourCells(2, 3, 1, 2), [[0, 2], [1, 1]]);
console.log('Solution 01: all tests passed');
```

**Approach:** One loop covers all four directions. Each step is added to the cell, and only coordinates that pass the bounds test are kept, so the result keeps the direction order.

**Dry run:**

| d | step | next | inside? |
|---|---|---|---|
| 0 | (-1, 0) | (-1, 0) | no |
| 1 | (0, 1) | (0, 1) | yes, kept |
| 2 | (1, 0) | (1, 0) | yes, kept |
| 3 | (0, -1) | (0, -1) | no |

(Call `neighbourCells(3, 3, 0, 0)`.)

**Time complexity:** O(1). Four steps whatever the grid size.

**Space complexity:** O(1) auxiliary; the output has at most four pairs.

**Edge cases:** A 1 by 1 grid gives an empty list.

**Additional test:** `neighbourCells(2, 3, 1, 2)` returns `[[0, 2], [1, 1]]`.

### Solution 02: Read Down the Columns

```js
const assert = require('node:assert/strict');

function readByColumns(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const values = [];
  for (let col = 0; col < cols; col++) {
    for (let row = 0; row < rows; row++) {
      values.push(grid[row][col]);
    }
  }
  return values;
}

assert.deepEqual(readByColumns([[1, 2, 3], [4, 5, 6]]), [1, 4, 2, 5, 3, 6]);
assert.deepEqual(readByColumns([[1], [2]]), [1, 2]);
assert.deepEqual(readByColumns([[9]]), [9]);
assert.deepEqual(readByColumns([[1, 2], [3, 4], [5, 6]]), [1, 3, 5, 2, 4, 6]);
console.log('Solution 02: all tests passed');
```

**Approach:** Swapping which loop is outside changes the order of visiting, not the way a cell is addressed. The outer loop picks the column, the inner loop walks down it.

**Dry run:**

| col | row | cell | values so far |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 0 | 1 | 4 | 1 4 |
| 1 | 0 | 2 | 1 4 2 |
| 1 | 1 | 5 | 1 4 2 5 |
| 2 | 0..1 | 3, 6 | 1 4 2 5 3 6 |

**Time complexity:** O(rows * cols). Every cell is read once.

**Space complexity:** O(rows * cols) for the output, O(1) auxiliary.

**Edge cases:** A single row gives the row itself; a single column also gives itself.

**Additional test:** `readByColumns([[1, 2], [3, 4], [5, 6]])` returns `[1, 3, 5, 2, 4, 6]`.

### Solution 03: Start From Any Corner

```js
const assert = require('node:assert/strict');

function readFromCorner(grid, corner) {
  const rows = grid.length;
  const cols = grid[0].length;
  const fromBottom = corner[0] === 'B';
  const fromRight = corner[1] === 'R';
  const values = [];
  for (let rowStep = 0; rowStep < rows; rowStep++) {
    const row = fromBottom ? rows - 1 - rowStep : rowStep;
    for (let colStep = 0; colStep < cols; colStep++) {
      const col = fromRight ? cols - 1 - colStep : colStep;
      values.push(grid[row][col]);
    }
  }
  return values;
}

const grid = [[1, 2], [3, 4]];
assert.deepEqual(readFromCorner(grid, 'TL'), [1, 2, 3, 4]);
assert.deepEqual(readFromCorner(grid, 'BR'), [4, 3, 2, 1]);
assert.deepEqual(readFromCorner(grid, 'TR'), [2, 1, 4, 3]);
assert.deepEqual(readFromCorner([[5, 6, 7]], 'BL'), [5, 6, 7]);
console.log('Solution 03: all tests passed');
```

**Approach:** The loops always count forward (`rowStep`, `colStep`). The corner decides whether each count maps to the matching index or to its mirror `length - 1 - step`.

**Dry run:**

| rowStep | row | colStep | col | value |
|---|---|---|---|---|
| 0 | 1 | 0 | 1 | 4 |
| 0 | 1 | 1 | 0 | 3 |
| 1 | 0 | 0 | 1 | 2 |
| 1 | 0 | 1 | 0 | 1 |

(Corner `'BR'` on `[[1, 2], [3, 4]]`.)

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows * cols) for the output, O(1) auxiliary.

**Edge cases:** One row or one column works for every corner.

**Additional test:** `readFromCorner([[5, 6, 7]], 'BL')` returns `[5, 6, 7]`.

### Solution 04: Diagonal From a Cell

```js
const assert = require('node:assert/strict');

function diagonalFrom(grid, row, col) {
  const values = [];
  let currentRow = row;
  let currentCol = col;
  while (currentRow < grid.length && currentCol < grid[0].length) {
    values.push(grid[currentRow][currentCol]);
    currentRow += 1;
    currentCol += 1;
  }
  return values;
}

const grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
assert.deepEqual(diagonalFrom(grid, 0, 1), [2, 6]);
assert.deepEqual(diagonalFrom(grid, 0, 0), [1, 5, 9]);
assert.deepEqual(diagonalFrom(grid, 2, 2), [9]);
assert.deepEqual(diagonalFrom(grid, 1, 0), [4, 8]);
console.log('Solution 04: all tests passed');
```

**Approach:** Moving down-right adds 1 to both coordinates. Only the upper limits can be crossed (the start is already inside and both numbers only grow), so two comparisons are enough.

**Dry run:**

| currentRow | currentCol | inside? | values |
|---|---|---|---|
| 0 | 1 | yes | 2 |
| 1 | 2 | yes | 2 6 |
| 2 | 3 | no | stop |

**Time complexity:** O(min(rows, cols)). At most that many cells lie on one diagonal.

**Space complexity:** O(1) auxiliary; the output holds the diagonal.

**Edge cases:** Starting in the last row or column returns a single value.

**Additional test:** `diagonalFrom(grid, 1, 0)` returns `[4, 8]`.

### Solution 05: Border Walk Clockwise

```js
const assert = require('node:assert/strict');

function borderClockwise(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const cells = [];
  if (rows === 1) {
    for (let col = 0; col < cols; col++) cells.push(grid[0][col]);
    return cells;
  }
  if (cols === 1) {
    for (let row = 0; row < rows; row++) cells.push(grid[row][0]);
    return cells;
  }
  for (let col = 0; col < cols; col++) cells.push(grid[0][col]);
  for (let row = 1; row < rows; row++) cells.push(grid[row][cols - 1]);
  for (let col = cols - 2; col >= 0; col--) cells.push(grid[rows - 1][col]);
  for (let row = rows - 2; row >= 1; row--) cells.push(grid[row][0]);
  return cells;
}

assert.deepEqual(borderClockwise([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [1, 2, 3, 6, 9, 8, 7, 4]);
assert.deepEqual(borderClockwise([[1], [2], [3]]), [1, 2, 3]);
assert.deepEqual(borderClockwise([[5]]), [5]);
assert.deepEqual(borderClockwise([[1, 2], [3, 4]]), [1, 2, 4, 3]);
console.log('Solution 05: all tests passed');
```

**Approach:** Each side skips the corner that the previous side already read. A single row or column would be walked twice by the four loops, so those shapes return early.

**Dry run:**

| side | cells read | list so far |
|---|---|---|
| top | 1 2 3 | 1 2 3 |
| right (rows 1..2) | 6 9 | 1 2 3 6 9 |
| bottom (cols 1..0) | 8 7 | 1 2 3 6 9 8 7 |
| left (rows 1..1) | 4 | 1 2 3 6 9 8 7 4 |

**Time complexity:** O(rows + cols). Only border cells are read.

**Space complexity:** O(rows + cols) for the output, O(1) auxiliary.

**Edge cases:** 1 by 1 returns the cell once; 2 by 2 has an empty left side loop.

**Additional test:** `borderClockwise([[1, 2], [3, 4]])` returns `[1, 2, 4, 3]`.

### Solution 06: Interior Total

```js
const assert = require('node:assert/strict');

function interiorTotal(grid) {
  let total = 0;
  for (let row = 1; row < grid.length - 1; row++) {
    for (let col = 1; col < grid[0].length - 1; col++) {
      total += grid[row][col];
    }
  }
  return total;
}

assert.equal(interiorTotal([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), 5);
assert.equal(interiorTotal([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]]), 0);
assert.equal(interiorTotal([[4]]), 0);
assert.equal(interiorTotal([[1, 1, 1, 1], [1, 2, 3, 1], [1, 4, 5, 1], [1, 1, 1, 1]]), 14);
console.log('Solution 06: all tests passed');
```

**Approach:** Interior rows are `1` to `rows - 2` and interior columns are `1` to `cols - 2`. The loop conditions already do the right thing when those ranges are empty, so no special case is needed.

**Dry run:**

| row | col | cell | total |
|---|---|---|---|
| 1 | 1 | 5 | 5 |
| (loop ends: row 2 is not below 2) | | | 5 |

**Time complexity:** O(rows * cols) in the worst case.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With fewer than three rows or columns the loops run zero times and return 0.

**Additional test:** The 4 by 4 grid with an inner block `2 3 / 4 5` returns `14`.

### Solution 07: Read in Snake Order

```js
const assert = require('node:assert/strict');

function snakeRead(grid) {
  const values = [];
  for (let row = 0; row < grid.length; row++) {
    if (row % 2 === 0) {
      for (let col = 0; col < grid[0].length; col++) values.push(grid[row][col]);
    } else {
      for (let col = grid[0].length - 1; col >= 0; col--) values.push(grid[row][col]);
    }
  }
  return values;
}

assert.deepEqual(snakeRead([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [1, 2, 3, 6, 5, 4, 7, 8, 9]);
assert.deepEqual(snakeRead([[1, 2], [3, 4]]), [1, 2, 4, 3]);
assert.deepEqual(snakeRead([[1, 2, 3]]), [1, 2, 3]);
assert.deepEqual(snakeRead([[1], [2], [3]]), [1, 2, 3]);
console.log('Solution 07: all tests passed');
```

**Approach:** Even rows are read normally and odd rows with a counting-down loop. The row number alone decides the direction, so no extra state is needed.

**Dry run:**

| row | direction | values added |
|---|---|---|
| 0 | forward | 1 2 3 |
| 1 | backward | 6 5 4 |
| 2 | forward | 7 8 9 |

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows * cols) for the output, O(1) auxiliary.

**Edge cases:** A single row is always forward.

**Additional test:** `snakeRead([[1], [2], [3]])` returns `[1, 2, 3]`.

### Solution 08: How Many Layers

```js
const assert = require('node:assert/strict');

function layerCount(rows, cols) {
  const shorterSide = Math.min(rows, cols);
  return Math.ceil(shorterSide / 2);
}

assert.equal(layerCount(3, 3), 2);
assert.equal(layerCount(5, 7), 3);
assert.equal(layerCount(1, 9), 1);
assert.equal(layerCount(4, 6), 2);
console.log('Solution 08: all tests passed');
```

**Approach:** Every peel takes 2 from each side length, until a side is 1 or 0. After `k` peels the shorter side is `shorter - 2k`, so we need the smallest `k` that brings it to 0 or below, which is `ceil(shorter / 2)`.

**Dry run:**

| rows x cols | shorter side | shorter / 2 | ceil |
|---|---|---|---|
| 5 x 7 | 5 | 2.5 | 3 |
| 4 x 6 | 4 | 2 | 2 |
| 1 x 9 | 1 | 0.5 | 1 |

**Time complexity:** O(1).

**Space complexity:** O(1).

**Edge cases:** A single row or column has one layer; an even shorter side leaves no centre cell.

**Additional test:** `layerCount(4, 6)` returns `2`.

### Solution 09: Wrap the Edges

```js
const assert = require('node:assert/strict');

function wrapNeighbours(rows, cols, row, col) {
  const up = [(row - 1 + rows) % rows, col];
  const right = [row, (col + 1) % cols];
  const down = [(row + 1) % rows, col];
  const left = [row, (col - 1 + cols) % cols];
  return [up, right, down, left];
}

assert.deepEqual(wrapNeighbours(3, 4, 0, 0), [[2, 0], [0, 1], [1, 0], [0, 3]]);
assert.deepEqual(wrapNeighbours(1, 1, 0, 0), [[0, 0], [0, 0], [0, 0], [0, 0]]);
assert.deepEqual(wrapNeighbours(2, 2, 1, 1), [[0, 1], [1, 0], [0, 1], [1, 0]]);
assert.deepEqual(wrapNeighbours(3, 3, 1, 1), [[0, 1], [1, 2], [2, 1], [1, 0]]);
console.log('Solution 09: all tests passed');
```

**Approach:** `%` keeps a coordinate inside `0..size-1`. Going backwards could give `-1`, and `-1 % 3` is `-1` in JavaScript, so we add the size first. Going forward past the last index gives `size`, and `size % size` is 0.

**Dry run:**

| direction | formula | result |
|---|---|---|
| up | (0 - 1 + 3) % 3 | row 2 |
| right | (0 + 1) % 4 | col 1 |
| down | (0 + 1) % 3 | row 1 |
| left | (0 - 1 + 4) % 4 | col 3 |

**Time complexity:** O(1).

**Space complexity:** O(1).

**Edge cases:** Boards that are 1 wide return the cell itself in the wrapped directions.

**Additional test:** `wrapNeighbours(2, 2, 1, 1)` returns `[[0, 1], [1, 0], [0, 1], [1, 0]]`.

### Solution 10: Rook Sweep

```js
const assert = require('node:assert/strict');

const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]];

function rookReach(board, row, col) {
  let count = 0;
  for (let d = 0; d < DIRECTIONS.length; d++) {
    let r = row + DIRECTIONS[d][0];
    let c = col + DIRECTIONS[d][1];
    while (r >= 0 && r < board.length && c >= 0 && c < board[0].length && board[r][c] !== 'x') {
      count += 1;
      r += DIRECTIONS[d][0];
      c += DIRECTIONS[d][1];
    }
  }
  return count;
}

assert.equal(rookReach(['...', '.x.', '...'], 0, 0), 4);
assert.equal(rookReach(['...', '.x.', '...'], 1, 0), 2);
assert.equal(rookReach(['.'], 0, 0), 0);
assert.equal(rookReach(['....'], 0, 1), 3);
console.log('Solution 10: all tests passed');
```

**Approach:** The same direction array drives four sweeps. The `while` condition tests the bounds first and the blocker second, so `board[r][c]` is never read off the board. Each pass counts squares until it is stopped.

**Dry run:**

| direction | squares passed | stopped by |
|---|---|---|
| up | 0 | edge |
| right | (0,1), (0,2) | edge |
| down | (1,0), (2,0) | edge |
| left | 0 | edge |

**Time complexity:** O(rows + cols). Each direction visits at most one line.

**Space complexity:** O(1).

**Edge cases:** A lone square returns 0; a blocker next to the rook stops that direction at once.

**Additional test:** `rookReach(['....'], 0, 1)` returns `3`.

### Solution 11: Flip Each Row

```js
const assert = require('node:assert/strict');

function mirrorRows(grid) {
  const result = [];
  for (let row = 0; row < grid.length; row++) {
    const newRow = [];
    for (let col = grid[row].length - 1; col >= 0; col--) {
      newRow.push(grid[row][col]);
    }
    result.push(newRow);
  }
  return result;
}

const original = [[1, 2, 3], [4, 5, 6]];
assert.deepEqual(mirrorRows(original), [[3, 2, 1], [6, 5, 4]]);
assert.deepEqual(original, [[1, 2, 3], [4, 5, 6]]);
assert.deepEqual(mirrorRows([[7]]), [[7]]);
assert.deepEqual(mirrorRows([[1, 2], [3, 4], [5, 6]]), [[2, 1], [4, 3], [6, 5]]);
console.log('Solution 11: all tests passed');
```

**Approach:** Reading each row from the right and pushing into a fresh row array reverses it without touching the input. Making a new `newRow` for each row also avoids the shared-row trap.

**Dry run:**

| row | read order of columns | newRow |
|---|---|---|
| 0 | 2, 1, 0 | 3 2 1 |
| 1 | 2, 1, 0 | 6 5 4 |

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows * cols) for the new grid, O(1) auxiliary.

**Edge cases:** A single column is unchanged; the input is never modified.

**Additional test:** `mirrorRows([[1, 2], [3, 4], [5, 6]])` returns `[[2, 1], [4, 3], [6, 5]]`.

### Solution 12: Flip Top to Bottom in Place

```js
const assert = require('node:assert/strict');

function flipVertical(grid) {
  let top = 0;
  let bottom = grid.length - 1;
  while (top < bottom) {
    const held = grid[top];
    grid[top] = grid[bottom];
    grid[bottom] = held;
    top += 1;
    bottom -= 1;
  }
  return grid;
}

const grid = [[1, 2], [3, 4], [5, 6]];
assert.equal(flipVertical(grid), grid);
assert.deepEqual(grid, [[5, 6], [3, 4], [1, 2]]);
assert.deepEqual(flipVertical([[1, 2, 3]]), [[1, 2, 3]]);
assert.deepEqual(flipVertical([[1], [2], [3], [4]]), [[4], [3], [2], [1]]);
console.log('Solution 12: all tests passed');
```

**Approach:** Two row indexes walk toward each other, swapping whole row arrays. Only references are swapped, so the cost does not depend on the number of columns.

**Dry run:**

| top | bottom | grid after |
|---|---|---|
| 0 | 2 | 56 / 34 / 12 |
| 1 | 1 | loop ends (top < bottom is false) |

**Time complexity:** O(rows). Each swap moves one row reference.

**Space complexity:** O(1) auxiliary; the grid is changed in place.

**Edge cases:** One row, or an odd number of rows, leaves the middle row where it is.

**Additional test:** `flipVertical([[1], [2], [3], [4]])` returns `[[4], [3], [2], [1]]`.

### Solution 13: Rotate by Rebuilding

```js
const assert = require('node:assert/strict');

function rotateCopy(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const result = [];
  for (let row = 0; row < cols; row++) {
    result.push(new Array(rows).fill(0));
  }
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      result[col][rows - 1 - row] = grid[row][col];
    }
  }
  return result;
}

const original = [[1, 2, 3], [4, 5, 6]];
assert.deepEqual(rotateCopy(original), [[4, 1], [5, 2], [6, 3]]);
assert.deepEqual(original, [[1, 2, 3], [4, 5, 6]]);
assert.deepEqual(rotateCopy([[1], [2]]), [[2, 1]]);
assert.deepEqual(rotateCopy([[1, 2], [3, 4]]), [[3, 1], [4, 2]]);
console.log('Solution 13: all tests passed');
```

**Approach:** A clockwise turn sends old `(row, col)` to new `(col, rows - 1 - row)`. We allocate the empty result with a loop so each row is a separate array, then copy every cell to its new address.

**Dry run:**

| old (row, col) | value | new (col, rows-1-row) |
|---|---|---|
| (0, 0) | 1 | (0, 1) |
| (0, 2) | 3 | (2, 1) |
| (1, 0) | 4 | (0, 0) |
| (1, 2) | 6 | (2, 0) |

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows * cols) for the new grid.

**Edge cases:** A single row becomes a single column and vice versa.

**Additional test:** `rotateCopy([[1, 2], [3, 4]])` returns `[[3, 1], [4, 2]]`.

### Solution 14: Where Does a Cell Land

```js
const assert = require('node:assert/strict');

function landingSpot(rows, cols, row, col, turns) {
  let currentRows = rows;
  let currentCols = cols;
  let currentRow = row;
  let currentCol = col;
  for (let turn = 0; turn < turns % 4; turn++) {
    const nextRow = currentCol;
    const nextCol = currentRows - 1 - currentRow;
    currentRow = nextRow;
    currentCol = nextCol;
    const heldRows = currentRows;
    currentRows = currentCols;
    currentCols = heldRows;
  }
  return [currentRow, currentCol];
}

assert.deepEqual(landingSpot(2, 3, 0, 1, 1), [1, 1]);
assert.deepEqual(landingSpot(2, 3, 1, 0, 1), [0, 0]);
assert.deepEqual(landingSpot(2, 3, 0, 1, 4), [0, 1]);
assert.deepEqual(landingSpot(2, 3, 0, 0, 2), [1, 2]);
console.log('Solution 14: all tests passed');
```

**Approach:** One turn maps `(row, col)` to `(col, rows - 1 - row)` in a grid whose sizes then swap. Four turns return to the start, so `turns % 4` is enough. Both new coordinates are computed from the old ones before either is overwritten.

**Dry run:**

| turn | rows x cols | (row, col) before | (row, col) after |
|---|---|---|---|
| 1 | 2 x 3 | (0, 1) | (1, 1) |
| end | 3 x 2 | | (1, 1) |

(Call `landingSpot(2, 3, 0, 1, 1)`.)

**Time complexity:** O(1). At most 3 turns.

**Space complexity:** O(1).

**Edge cases:** `turns` of 0 or a multiple of 4 returns the start.

**Additional test:** `landingSpot(2, 3, 0, 0, 2)` returns `[1, 2]` (a half turn sends a corner to the opposite corner).

### Solution 15: Mirror-Symmetric Rows

```js
const assert = require('node:assert/strict');

function isLeftRightSymmetric(grid) {
  const cols = grid[0].length;
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < Math.floor(cols / 2); col++) {
      if (grid[row][col] !== grid[row][cols - 1 - col]) {
        return false;
      }
    }
  }
  return true;
}

assert.equal(isLeftRightSymmetric([[1, 2, 1], [3, 4, 3]]), true);
assert.equal(isLeftRightSymmetric([[1, 2], [3, 3]]), false);
assert.equal(isLeftRightSymmetric([[5]]), true);
assert.equal(isLeftRightSymmetric([[1, 2, 3, 2, 1], [0, 0, 0, 0, 0], [4, 5, 6, 5, 4]]), true);
console.log('Solution 15: all tests passed');
```

**Approach:** Each pair of mirror cells is compared once, so the inner loop runs over the left half only. The middle column of an odd-width grid is its own mirror and needs no test.

**Dry run:**

| row | col | cell | mirror cell | equal? |
|---|---|---|---|---|
| 0 | 0 | 1 | 1 | yes |
| 1 | 0 | 3 | 3 | yes |
| (done) | | | | true |

**Time complexity:** O(rows * cols), at most half the cells are compared.

**Space complexity:** O(1).

**Edge cases:** A 1 by 1 grid has nothing to compare and is symmetric.

**Additional test:** A 3 by 5 grid whose rows are palindromes returns `true`.

### Solution 16: Lonely Ones

```js
const assert = require('node:assert/strict');

function countLonelyOnes(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const rowCounts = new Array(rows).fill(0);
  const colCounts = new Array(cols).fill(0);
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      if (grid[row][col] === 1) {
        rowCounts[row] += 1;
        colCounts[col] += 1;
      }
    }
  }
  let lonely = 0;
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      if (grid[row][col] === 1 && rowCounts[row] === 1 && colCounts[col] === 1) {
        lonely += 1;
      }
    }
  }
  return lonely;
}

assert.equal(countLonelyOnes([[1, 0, 0], [0, 0, 1], [1, 0, 0]]), 1);
assert.equal(countLonelyOnes([[1, 0, 0], [0, 1, 0], [0, 0, 1]]), 3);
assert.equal(countLonelyOnes([[0, 0], [0, 0]]), 0);
assert.equal(countLonelyOnes([[1, 1]]), 0);
console.log('Solution 16: all tests passed');
```

**Approach:** Two small count arrays summarise every row and column in one pass. The second pass then answers "is it alone?" in constant time per cell, instead of rescanning a row and a column each time.

**Dry run:**

| after pass 1 | rowCounts | colCounts |
|---|---|---|
| grid 1 0 0 / 0 0 1 / 1 0 0 | [1, 1, 1] | [2, 0, 1] |
| lonely cells | only (1, 2): row 1 count 1, col 2 count 1 | |

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows + cols) auxiliary for the two count arrays.

**Edge cases:** A grid with no ones returns 0; a row with two ones disqualifies both.

**Additional test:** `countLonelyOnes([[1, 1]])` returns `0`.

### Solution 17: Odd Cells After Increments

```js
const assert = require('node:assert/strict');

function countOddCells(rows, cols, operations) {
  const rowHits = new Array(rows).fill(0);
  const colHits = new Array(cols).fill(0);
  for (let i = 0; i < operations.length; i++) {
    rowHits[operations[i][0]] += 1;
    colHits[operations[i][1]] += 1;
  }
  let oddCells = 0;
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      if ((rowHits[row] + colHits[col]) % 2 === 1) {
        oddCells += 1;
      }
    }
  }
  return oddCells;
}

assert.equal(countOddCells(2, 3, [[0, 1], [1, 1]]), 6);
assert.equal(countOddCells(2, 2, [[1, 1], [0, 0]]), 0);
assert.equal(countOddCells(3, 3, []), 0);
assert.equal(countOddCells(1, 4, [[0, 2]]), 3);
console.log('Solution 17: all tests passed');
```

**Approach:** A cell never needs to be updated. Its final value equals the number of operations on its row plus on its column, so two small arrays are enough, and only the parity of the sum matters.

**Dry run:**

| after operations | rowHits | colHits |
|---|---|---|
| [0,1] and [1,1] | [1, 1] | [0, 2, 0] |
| cell (0,1) | 1 + 2 = 3 | odd |
| cell (0,0) | 1 + 0 = 1 | odd |

**Time complexity:** O(operations + rows * cols).

**Space complexity:** O(rows + cols) auxiliary.

**Edge cases:** No operations means all zeros and 0 odd cells.

**Additional test:** `countOddCells(1, 4, [[0, 2]])` returns `3` (the row hit makes 1, column 2 reaches 2).

### Solution 18: Columns Out of Order

```js
const assert = require('node:assert/strict');

function countUnsortedColumns(grid) {
  let badColumns = 0;
  for (let col = 0; col < grid[0].length; col++) {
    for (let row = 1; row < grid.length; row++) {
      if (grid[row][col] < grid[row - 1][col]) {
        badColumns += 1;
        break;
      }
    }
  }
  return badColumns;
}

assert.equal(countUnsortedColumns([[1, 5, 3], [2, 4, 3], [3, 6, 2]]), 2);
assert.equal(countUnsortedColumns([[1, 2], [1, 3]]), 0);
assert.equal(countUnsortedColumns([[9, 8, 7]]), 0);
assert.equal(countUnsortedColumns([[3], [2], [1]]), 1);
console.log('Solution 18: all tests passed');
```

**Approach:** The column loop is outer, so each column is judged on its own. Comparing a cell with the one above it finds the first drop, and `break` makes sure a column is counted once however many drops it has.

**Dry run:**

| col | row | cell vs above | action |
|---|---|---|---|
| 0 | 1, 2 | 2>=1, 3>=2 | ok |
| 1 | 1 | 4 < 5 | bad = 1, break |
| 2 | 1 | 3 >= 3 | ok |
| 2 | 2 | 2 < 3 | bad = 2, break |

**Time complexity:** O(rows * cols).

**Space complexity:** O(1).

**Edge cases:** A single row has nothing to compare, so no column is bad.

**Additional test:** `countUnsortedColumns([[3], [2], [1]])` returns `1`.

### Solution 19: Fix the Bounds Off by One

```js
const assert = require('node:assert/strict');

const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]];

function countOpenNeighbours(grid, row, col) {
  let open = 0;
  for (let d = 0; d < DIRECTIONS.length; d++) {
    const nextRow = row + DIRECTIONS[d][0];
    const nextCol = col + DIRECTIONS[d][1];
    if (nextRow >= 0 && nextRow < grid.length && nextCol >= 0 && nextCol < grid[0].length) {
      if (grid[nextRow][nextCol] === 0) {
        open += 1;
      }
    }
  }
  return open;
}

assert.equal(countOpenNeighbours([[0, 1], [0, 0]], 1, 0), 2);
assert.equal(countOpenNeighbours([[0, 1], [0, 0]], 0, 0), 1);
assert.equal(countOpenNeighbours([[0]], 0, 0), 0);
assert.equal(countOpenNeighbours([[0, 0, 0], [0, 0, 0]], 1, 2), 2);
console.log('Solution 19: all tests passed');
```

**Approach:** A grid with `n` rows has valid row numbers `0` to `n - 1`, so the upper test must be `< n`. With `<=`, the number `n` passes the check and `grid[n]` is `undefined`, so `grid[n][col]` throws. The fix is the same for columns.

**Dry run:**

| step | nextRow | nextCol | check (fixed) | action |
|---|---|---|---|---|
| up | 0 | 0 | inside | `0` is open, open = 1 |
| right | 1 | 1 | inside | `0` is open, open = 2 |
| down | 2 | 0 | `2 < 2` false | skipped |
| left | 1 | -1 | `>= 0` false | skipped |

**Time complexity:** O(1).

**Space complexity:** O(1).

**Edge cases:** Corners and a 1 by 1 grid are the cases that expose the bug.

**Additional test:** `countOpenNeighbours([[0, 0, 0], [0, 0, 0]], 1, 2)` returns `2`.

### Solution 20: Cells in One Layer

```js
const assert = require('node:assert/strict');

function cellsInLayer(rows, cols, layer) {
  const height = rows - 2 * layer;
  const width = cols - 2 * layer;
  if (height <= 0 || width <= 0) {
    return 0;
  }
  if (height === 1) {
    return width;
  }
  if (width === 1) {
    return height;
  }
  return 2 * (height + width) - 4;
}

assert.equal(cellsInLayer(4, 6, 0), 16);
assert.equal(cellsInLayer(5, 7, 2), 3);
assert.equal(cellsInLayer(4, 6, 1), 8);
assert.equal(cellsInLayer(3, 3, 1), 1);
assert.equal(cellsInLayer(3, 3, 2), 0);
console.log('Solution 20: all tests passed');
```

**Approach:** Removing `layer` rings leaves a rectangle two smaller in each direction per ring. A ring of that rectangle is its top and bottom sides plus its left and right sides minus the four corners counted twice. A one-cell-thick rectangle is entirely ring.

**Dry run:**

| call | height x width | rule | result |
|---|---|---|---|
| (4, 6, 0) | 4 x 6 | 2*(4+6)-4 | 16 |
| (4, 6, 1) | 2 x 4 | 2*(2+4)-4 | 8 |
| (5, 7, 2) | 1 x 3 | height is 1 | 3 |
| (3, 3, 2) | -1 x -1 | non-positive | 0 |

**Time complexity:** O(1).

**Space complexity:** O(1).

**Edge cases:** A layer past the centre returns 0; a 1 by 1 centre cell returns 1.

**Additional test:** `cellsInLayer(4, 6, 1)` returns `8`; layers 0 and 1 together cover all 24 cells.

### Solution 21: Spiral the Other Way

```js
const assert = require('node:assert/strict');

function spiralCounterclockwise(grid) {
  const values = [];
  let top = 0;
  let bottom = grid.length - 1;
  let left = 0;
  let right = grid[0].length - 1;
  while (top <= bottom && left <= right) {
    for (let row = top; row <= bottom; row++) values.push(grid[row][left]);
    left += 1;
    for (let col = left; col <= right; col++) values.push(grid[bottom][col]);
    bottom -= 1;
    if (left <= right) {
      for (let row = bottom; row >= top; row--) values.push(grid[row][right]);
      right -= 1;
    }
    if (top <= bottom) {
      for (let col = right; col >= left; col--) values.push(grid[top][col]);
      top += 1;
    }
  }
  return values;
}

assert.deepEqual(spiralCounterclockwise([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [1, 4, 7, 8, 9, 6, 3, 2, 5]);
assert.deepEqual(spiralCounterclockwise([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]), [1, 5, 9, 10, 11, 12, 8, 4, 3, 2, 6, 7]);
assert.deepEqual(spiralCounterclockwise([[1, 2, 3]]), [1, 2, 3]);
assert.deepEqual(spiralCounterclockwise([[1], [2], [3]]), [1, 2, 3]);
console.log('Solution 21: all tests passed');
```

**Approach:** This is the clockwise border method with the sides in the opposite order. After the first side the borders may have crossed, so the third and fourth sides are read only after `left <= right` and `top <= bottom` still hold.

**Dry run:**

| side read | cells | borders after (t,b,l,r) |
|---|---|---|
| left column | 1 4 7 | (0,2,1,2) |
| bottom row | 8 9 | (0,1,1,2) |
| right column | 6 3 | (0,1,1,1) |
| top row | 2 | (1,1,1,1) |
| next pass: left col | 5 | (1,1,2,1) |

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows * cols) for the output, O(1) auxiliary.

**Edge cases:** One row or one column is read once because the guards skip the repeat sides.

**Additional test:** The one-row grid `[[1, 2, 3]]` returns `[1, 2, 3]`.

### Solution 22: Spiral Fill

```js
const assert = require('node:assert/strict');

const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]]; // up, right, down, left

function spiralFill(n) {
  const grid = [];
  for (let row = 0; row < n; row++) {
    grid.push(new Array(n).fill(0));
  }
  let row = 0;
  let col = 0;
  let direction = 1;
  for (let value = 1; value <= n * n; value++) {
    grid[row][col] = value;
    let nextRow = row + DIRECTIONS[direction][0];
    let nextCol = col + DIRECTIONS[direction][1];
    const blocked = nextRow < 0 || nextRow >= n || nextCol < 0 || nextCol >= n || grid[nextRow][nextCol] !== 0;
    if (blocked) {
      direction = (direction + 1) % 4;
      nextRow = row + DIRECTIONS[direction][0];
      nextCol = col + DIRECTIONS[direction][1];
    }
    row = nextRow;
    col = nextCol;
  }
  return grid;
}

assert.deepEqual(spiralFill(3), [[1, 2, 3], [8, 9, 4], [7, 6, 5]]);
assert.deepEqual(spiralFill(1), [[1]]);
assert.deepEqual(spiralFill(2), [[1, 2], [4, 3]]);
assert.deepEqual(spiralFill(4), [[1, 2, 3, 4], [12, 13, 14, 5], [11, 16, 15, 6], [10, 9, 8, 7]]);
console.log('Solution 22: all tests passed');
```

**Approach:** A cell value of `0` marks "empty", so the grid itself records where we have been. After writing, we look one step ahead in the current direction. If that cell is outside or filled, we turn right once; after a turn the new direction is always free except at the very last number, where the loop ends.

**Dry run:**

| value | cell | next in direction | action |
|---|---|---|---|
| 3 | (0,2) | (0,3) outside | turn down |
| 5 | (2,2) | (3,2) outside | turn left |
| 7 | (2,0) | (2,-1) outside | turn up |
| 8 | (1,0) | (0,0) filled | turn right |
| 9 | (1,1) | (1,2) filled | last value, loop ends |

(Trace of `spiralFill(3)`.)

**Time complexity:** O(n * n). One step per number.

**Space complexity:** O(n * n) for the grid, O(1) auxiliary.

**Edge cases:** n = 1 writes `1` and the final look-ahead is never used again.

**Additional test:** `spiralFill(2)` returns `[[1, 2], [4, 3]]`.

### Solution 23: Layer Number of Each Cell

```js
const assert = require('node:assert/strict');

function layerMap(rows, cols) {
  const result = [];
  for (let row = 0; row < rows; row++) {
    const line = [];
    for (let col = 0; col < cols; col++) {
      line.push(Math.min(row, col, rows - 1 - row, cols - 1 - col));
    }
    result.push(line);
  }
  return result;
}

assert.deepEqual(layerMap(3, 4), [[0, 0, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]]);
assert.deepEqual(layerMap(1, 3), [[0, 0, 0]]);
assert.deepEqual(layerMap(5, 5)[2], [0, 1, 2, 1, 0]);
assert.deepEqual(layerMap(2, 2), [[0, 0], [0, 0]]);
console.log('Solution 23: all tests passed');
```

**Approach:** The number of rings you must cross to reach the outside equals the smallest distance to an edge. Four distances are computed per cell and the minimum is its layer, which avoids peeling the grid at all.

**Dry run:**

| cell | row | col | rows-1-row | cols-1-col | min |
|---|---|---|---|---|---|
| (0,2) | 0 | 2 | 2 | 1 | 0 |
| (1,1) | 1 | 1 | 1 | 2 | 1 |
| (1,2) | 1 | 2 | 1 | 1 | 1 |

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows * cols) for the output.

**Edge cases:** Grids with one row or column are all zeros.

**Additional test:** `layerMap(5, 5)[2]` is `[0, 1, 2, 1, 0]`.

### Solution 24: Peel the Layers

```js
const assert = require('node:assert/strict');

function peelLayers(grid) {
  const layers = [];
  let top = 0;
  let bottom = grid.length - 1;
  let left = 0;
  let right = grid[0].length - 1;
  while (top <= bottom && left <= right) {
    const ring = [];
    for (let col = left; col <= right; col++) ring.push(grid[top][col]);
    for (let row = top + 1; row <= bottom; row++) ring.push(grid[row][right]);
    if (bottom > top) {
      for (let col = right - 1; col >= left; col--) ring.push(grid[bottom][col]);
    }
    if (right > left) {
      for (let row = bottom - 1; row > top; row--) ring.push(grid[row][left]);
    }
    layers.push(ring);
    top += 1;
    bottom -= 1;
    left += 1;
    right -= 1;
  }
  return layers;
}

assert.deepEqual(peelLayers([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]), [[1, 2, 3, 4, 8, 12, 11, 10, 9, 5], [6, 7]]);
assert.deepEqual(peelLayers([[1, 2], [3, 4]]), [[1, 2, 4, 3]]);
assert.deepEqual(peelLayers([[7, 8, 9]]), [[7, 8, 9]]);
assert.deepEqual(peelLayers([[1], [2], [3]]), [[1, 2, 3]]);
console.log('Solution 24: all tests passed');
```

**Approach:** Each pass reads one ring and then moves all four borders inward by one. The first two sides always exist; the guards on the last two sides stop a one-row or one-column ring from being read backwards over itself.

**Dry run:**

| layer | t,b,l,r | top | right | bottom | left | ring |
|---|---|---|---|---|---|---|
| 0 | 0,2,0,3 | 1 2 3 4 | 8 12 | 11 10 9 | 5 | 10 cells |
| 1 | 1,1,1,2 | 6 7 | none | skipped | `right > left` but no rows | 6 7 |

**Time complexity:** O(rows * cols). Every cell is read once.

**Space complexity:** O(rows * cols) for the output, O(1) auxiliary.

**Edge cases:** Single rows and single columns give one layer in reading order.

**Additional test:** `peelLayers([[1], [2], [3]])` returns `[[1, 2, 3]]`.

### Solution 25: Zig-Zag Diagonal Read

```js
const assert = require('node:assert/strict');

function zigZagDiagonal(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const values = [];
  for (let d = 0; d <= rows + cols - 2; d++) {
    const first = Math.max(0, d - cols + 1);
    const last = Math.min(d, rows - 1);
    if (d % 2 === 1) {
      for (let row = first; row <= last; row++) values.push(grid[row][d - row]);
    } else {
      for (let row = last; row >= first; row--) values.push(grid[row][d - row]);
    }
  }
  return values;
}

assert.deepEqual(zigZagDiagonal([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [1, 2, 4, 7, 5, 3, 6, 8, 9]);
assert.deepEqual(zigZagDiagonal([[1, 2], [3, 4]]), [1, 2, 3, 4]);
assert.deepEqual(zigZagDiagonal([[1, 2, 3], [4, 5, 6]]), [1, 2, 4, 5, 3, 6]);
assert.deepEqual(zigZagDiagonal([[1], [2], [3]]), [1, 2, 3]);
console.log('Solution 25: all tests passed');
```

**Approach:** For a fixed `d`, a cell is `(row, d - row)`; the two `max`/`min` limits keep both coordinates on the grid. Going down the rows (ascending) walks down-left, going back up walks up-right, so the parity of `d` picks the loop.

**Dry run:**

| d | row range | direction | values |
|---|---|---|---|
| 0 | 0..0 | up | 1 |
| 1 | 0..1 | down-left | 2 4 |
| 2 | 0..2 | up-right | 7 5 3 |
| 3 | 1..2 | down-left | 6 8 |
| 4 | 2..2 | up | 9 |

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows * cols) for the output, O(1) auxiliary.

**Edge cases:** A single row or column is read in order.

**Additional test:** `zigZagDiagonal([[1, 2, 3], [4, 5, 6]])` returns `[1, 2, 4, 5, 3, 6]`.

### Solution 26: Flip and Invert Image

```js
const assert = require('node:assert/strict');

function flipAndInvert(grid) {
  for (let row = 0; row < grid.length; row++) {
    let left = 0;
    let right = grid[row].length - 1;
    while (left <= right) {
      const leftValue = grid[row][left];
      const rightValue = grid[row][right];
      grid[row][left] = 1 - rightValue;
      grid[row][right] = 1 - leftValue;
      left += 1;
      right -= 1;
    }
  }
  return grid;
}

assert.deepEqual(flipAndInvert([[1, 1, 0], [1, 0, 1], [0, 0, 0]]), [[1, 0, 0], [0, 1, 0], [1, 1, 1]]);
assert.deepEqual(flipAndInvert([[1]]), [[0]]);
assert.deepEqual(flipAndInvert([[1, 0], [0, 0]]), [[1, 0], [1, 1]]);
assert.deepEqual(flipAndInvert([[0, 0, 1, 1]]), [[0, 0, 1, 1]]);
console.log('Solution 26: all tests passed');
```

**Approach:** Both values are read before either is written, so the swap-and-invert is safe. `<=` makes the middle cell of an odd row meet itself, where both lines write the same inverted value.

**Dry run (row `[1, 0, 1]`):**

| left | right | values read | written |
|---|---|---|---|
| 0 | 2 | 1 and 1 | `row[0] = 0`, `row[2] = 0` |
| 1 | 1 | 0 and 0 | `row[1] = 1` |
| result | | | `[0, 1, 0]` |

**Time complexity:** O(rows * cols).

**Space complexity:** O(1) auxiliary; the grid is changed in place.

**Edge cases:** A single cell is only inverted.

**Additional test:** `flipAndInvert([[0, 0, 1, 1]])` returns the same row `[0, 0, 1, 1]` (flip then invert cancels).

### Solution 27: Set Matrix Zeroes

```js
const assert = require('node:assert/strict');

function setZeroes(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const rowHasZero = new Array(rows).fill(false);
  const colHasZero = new Array(cols).fill(false);
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      if (grid[row][col] === 0) {
        rowHasZero[row] = true;
        colHasZero[col] = true;
      }
    }
  }
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      if (rowHasZero[row] || colHasZero[col]) {
        grid[row][col] = 0;
      }
    }
  }
  return grid;
}

assert.deepEqual(setZeroes([[1, 2, 3], [4, 0, 6], [7, 8, 9]]), [[1, 0, 3], [0, 0, 0], [7, 0, 9]]);
assert.deepEqual(setZeroes([[1, 2], [3, 4]]), [[1, 2], [3, 4]]);
assert.deepEqual(setZeroes([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]), [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]);
assert.deepEqual(setZeroes([[0]]), [[0]]);
console.log('Solution 27: all tests passed');
```

**Approach:** Marking and changing are kept in two separate passes, so a zero written in pass 2 never counts as an original zero. The two boolean arrays are the "notes".

**Dry run:**

| after pass 1 | rowHasZero | colHasZero |
|---|---|---|
| grid with 0 at (1,1) | [false, true, false] | [false, true, false] |
| pass 2 zeroes | row 1 and column 1 | |

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows + cols) auxiliary for the two arrays.

**Edge cases:** A grid with no zero is unchanged; one zero in a corner clears one row and one column.

**Additional test:** `setZeroes([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]])` returns `[[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]`.

#### Improved approach: the first row and column as notes

```js
const assert = require('node:assert/strict');

function setZeroesConstantSpace(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  let firstRowHasZero = false;
  let firstColHasZero = false;
  for (let col = 0; col < cols; col++) if (grid[0][col] === 0) firstRowHasZero = true;
  for (let row = 0; row < rows; row++) if (grid[row][0] === 0) firstColHasZero = true;
  for (let row = 1; row < rows; row++) {
    for (let col = 1; col < cols; col++) {
      if (grid[row][col] === 0) {
        grid[row][0] = 0;
        grid[0][col] = 0;
      }
    }
  }
  for (let row = 1; row < rows; row++) {
    for (let col = 1; col < cols; col++) {
      if (grid[row][0] === 0 || grid[0][col] === 0) grid[row][col] = 0;
    }
  }
  if (firstRowHasZero) for (let col = 0; col < cols; col++) grid[0][col] = 0;
  if (firstColHasZero) for (let row = 0; row < rows; row++) grid[row][0] = 0;
  return grid;
}

assert.deepEqual(setZeroesConstantSpace([[1, 2, 3], [4, 0, 6], [7, 8, 9]]), [[1, 0, 3], [0, 0, 0], [7, 0, 9]]);
assert.deepEqual(setZeroesConstantSpace([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]), [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]);
assert.deepEqual(setZeroesConstantSpace([[1, 2], [3, 4]]), [[1, 2], [3, 4]]);
console.log('Solution 27 improved: all tests passed');
```

**Trade-offs:** The first row and column double as the two note arrays, so auxiliary space is O(1). Two flags remember whether the first row or column held an original zero, and they are applied last because the notes live there. The code is harder to read, so use it only when O(1) space is required.

### Solution 28: Search a Flat-Sorted Grid

```js
const assert = require('node:assert/strict');

function searchFlatSorted(grid, target) {
  const cols = grid[0].length;
  let low = 0;
  let high = grid.length * cols - 1;
  while (low <= high) {
    const mid = Math.floor((low + high) / 2);
    const row = Math.floor(mid / cols);
    const col = mid % cols;
    const value = grid[row][col];
    if (value === target) {
      return [row, col];
    }
    if (value < target) {
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return [-1, -1];
}

const grid = [[1, 3, 5], [7, 9, 11], [13, 15, 17]];
assert.deepEqual(searchFlatSorted(grid, 9), [1, 1]);
assert.deepEqual(searchFlatSorted(grid, 8), [-1, -1]);
assert.deepEqual(searchFlatSorted(grid, 17), [2, 2]);
assert.deepEqual(searchFlatSorted([[1]], 1), [0, 0]);
console.log('Solution 28: all tests passed');
```

**Approach:** The grid is a sorted list in disguise. Division and remainder by `cols` convert a flat position into a cell, so the usual binary search works unchanged.

**Dry run:**

| low | high | mid | cell | value | action |
|---|---|---|---|---|---|
| 0 | 8 | 4 | (1,1) | 9 | found |

(Target 9. For target 8: mid 4 gives 9 > 8, high = 3; mid 1 gives 3 < 8, low = 2; mid 2 gives 5 < 8, low = 3; mid 3 gives 7 < 8, low = 4 > high.)

**Time complexity:** O(log(rows * cols)).

**Space complexity:** O(1).

**Edge cases:** A missing target returns `[-1, -1]`; a 1 by 1 grid works.

**Additional test:** Searching for the last value `17` returns `[2, 2]`.

### Solution 29: Skyline Raise Budget

```js
const assert = require('node:assert/strict');

function totalRaise(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const rowMax = new Array(rows).fill(0);
  const colMax = new Array(cols).fill(0);
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      rowMax[row] = Math.max(rowMax[row], grid[row][col]);
      colMax[col] = Math.max(colMax[col], grid[row][col]);
    }
  }
  let added = 0;
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      added += Math.min(rowMax[row], colMax[col]) - grid[row][col];
    }
  }
  return added;
}

assert.equal(totalRaise([[3, 0, 8, 4], [2, 4, 5, 7], [9, 2, 6, 3], [0, 3, 1, 0]]), 35);
assert.equal(totalRaise([[1, 2], [3, 4]]), 1);
assert.equal(totalRaise([[0, 0], [0, 0]]), 0);
assert.equal(totalRaise([[5]]), 0);
console.log('Solution 29: all tests passed');
```

**Approach:** A building can never exceed its row maximum or its column maximum without changing a skyline, and raising every building to the smaller of the two does not change any maximum. So the sum of the gaps is the answer.

**Dry run:**

| cell | rowMax | colMax | cap | height | added |
|---|---|---|---|---|---|
| (0,0) | 2 | 3 | 2 | 1 | 1 |
| (0,1) | 2 | 4 | 2 | 2 | 0 |
| (1,0) | 4 | 3 | 3 | 3 | 0 |
| (1,1) | 4 | 4 | 4 | 4 | 0 |

(Grid `[[1, 2], [3, 4]]`.)

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows + cols) auxiliary.

**Edge cases:** A single cell can never be raised; an all-zero grid returns 0.

**Additional test:** The 2 by 2 grid returns `1`.

### Solution 30: Largest Hourglass Total

```js
const assert = require('node:assert/strict');

function largestHourglass(grid) {
  let best = -Infinity;
  for (let row = 0; row + 2 < grid.length; row++) {
    for (let col = 0; col + 2 < grid[0].length; col++) {
      const total =
        grid[row][col] + grid[row][col + 1] + grid[row][col + 2] +
        grid[row + 1][col + 1] +
        grid[row + 2][col] + grid[row + 2][col + 1] + grid[row + 2][col + 2];
      best = Math.max(best, total);
    }
  }
  return best;
}

assert.equal(largestHourglass([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), 35);
assert.equal(largestHourglass([[-1, -1, -1], [-1, -1, -1], [-1, -1, -1]]), -7);
assert.equal(largestHourglass([[6, 2, 1, 3], [4, 2, 1, 5], [9, 2, 8, 7], [4, 1, 2, 9]]), 30);
assert.equal(largestHourglass([[1, 1, 1], [1, 1, 1], [1, 1, 1]]), 7);
console.log('Solution 30: all tests passed');
```

**Approach:** A fixed shape is described by offsets from its top-left corner. The loops stop early enough (`row + 2 < rows`) that every offset is on the grid. Starting `best` at `-Infinity` keeps negative grids correct.

**Dry run:**

| top-left | top row | centre | bottom row | total |
|---|---|---|---|---|
| (0,0) | 6+2+1 | 2 | 9+2+8 | 30 |
| (0,1) | 2+1+3 | 1 | 2+8+7 | 24 |
| (1,0) | 4+2+1 | 2 | 4+1+2 | 16 |

**Time complexity:** O(rows * cols), with 7 reads per top-left cell.

**Space complexity:** O(1).

**Edge cases:** A 3 by 3 grid has exactly one hourglass; negative values need a very small starting maximum.

**Additional test:** `largestHourglass` of a 4 by 4 sample returns `30`.

### Solution 31: Rotate Image in Place

```js
const assert = require('node:assert/strict');

function rotateImage(grid) {
  const n = grid.length;
  for (let layer = 0; layer < Math.floor(n / 2); layer++) {
    const first = layer;
    const last = n - 1 - layer;
    for (let i = first; i < last; i++) {
      const offset = i - first;
      const top = grid[first][i];
      grid[first][i] = grid[last - offset][first];
      grid[last - offset][first] = grid[last][last - offset];
      grid[last][last - offset] = grid[i][last];
      grid[i][last] = top;
    }
  }
  return grid;
}

assert.deepEqual(rotateImage([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [[7, 4, 1], [8, 5, 2], [9, 6, 3]]);
assert.deepEqual(rotateImage([[1, 2], [3, 4]]), [[3, 1], [4, 2]]);
assert.deepEqual(rotateImage([[5]]), [[5]]);
assert.deepEqual(rotateImage([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]), [[13, 9, 5, 1], [14, 10, 6, 2], [15, 11, 7, 3], [16, 12, 8, 4]]);
console.log('Solution 31: all tests passed');
```

**Approach:** A 90 degree turn moves four cells in a cycle: left goes to top, bottom to left, right to bottom, top to right. Saving the top value first lets the other three be overwritten safely. The layer loop covers each ring once, and the centre of an odd grid never moves.

**Dry run:**

| layer | i | saved top | after the four moves (corners) |
|---|---|---|---|
| 0 | 0 | 1 | (0,0)=7, (2,0)=9, (2,2)=3, (0,2)=1 |
| 0 | 1 | 2 | (0,1)=4, (1,0)=8, (2,1)=6, (1,2)=2 |
| result | | | 741 / 852 / 963 |

(3 by 3 grid, `first = 0`, `last = 2`.)

**Time complexity:** O(n * n). Every cell moves once.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 1` has no moves; odd `n` leaves the centre alone.

**Additional test:** The 4 by 4 grid turns into `13 9 5 1 / 14 10 6 2 / 15 11 7 3 / 16 12 8 4`.

### Solution 32: Spiral by Turning at Walls

```js
const assert = require('node:assert/strict');

const DIRECTIONS = [[0, 1], [1, 0], [0, -1], [-1, 0]]; // right, down, left, up

function spiralByTurning(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const visited = [];
  for (let row = 0; row < rows; row++) {
    visited.push(new Array(cols).fill(false));
  }
  const values = [];
  let row = 0;
  let col = 0;
  let direction = 0;
  for (let count = 0; count < rows * cols; count++) {
    values.push(grid[row][col]);
    visited[row][col] = true;
    let nextRow = row + DIRECTIONS[direction][0];
    let nextCol = col + DIRECTIONS[direction][1];
    const blocked = nextRow < 0 || nextRow >= rows || nextCol < 0 || nextCol >= cols || visited[nextRow][nextCol];
    if (blocked) {
      direction = (direction + 1) % 4;
      nextRow = row + DIRECTIONS[direction][0];
      nextCol = col + DIRECTIONS[direction][1];
    }
    row = nextRow;
    col = nextCol;
  }
  return values;
}

assert.deepEqual(spiralByTurning([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [1, 2, 3, 6, 9, 8, 7, 4, 5]);
assert.deepEqual(spiralByTurning([[1, 2], [3, 4]]), [1, 2, 4, 3]);
assert.deepEqual(spiralByTurning([[7, 8, 9]]), [7, 8, 9]);
assert.deepEqual(spiralByTurning([[1], [2], [3]]), [1, 2, 3]);
assert.deepEqual(spiralByTurning([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]), [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]);
console.log('Solution 32: all tests passed');
```

**Approach:** The marks make the walk self-steering: a wall or a read cell means "turn right". Exactly `rows * cols` iterations read each cell once, which also handles one-row and one-column grids with no special cases. The bounds test comes before the mark lookup.

**Dry run:**

| count | cell | next in direction | action |
|---|---|---|---|
| 0 | (0,0) | (0,1) | continue right |
| 2 | (0,2) | (0,3) outside | turn down |
| 4 | (2,2) | (3,2) outside | turn left |
| 6 | (2,0) | (2,-1) outside | turn up |
| 7 | (1,0) | (0,0) read | turn right |
| 8 | (1,1) | last cell | loop ends |

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows * cols) auxiliary for the visited marks, plus the output.

**Edge cases:** One row or one column never turns; a 2 by 2 grid turns three times.

**Additional test:** The 3 by 4 grid returns `[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]`, the same as the four-border method.

### Solution 33: Longest Line of Ones

```js
const assert = require('node:assert/strict');

const STEPS = [[0, 1], [1, 0], [1, 1], [1, -1]];

function isOne(grid, row, col) {
  return row >= 0 && row < grid.length && col >= 0 && col < grid[0].length && grid[row][col] === 1;
}

function longestLine(grid) {
  let best = 0;
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[0].length; col++) {
      if (grid[row][col] !== 1) continue;
      for (let d = 0; d < STEPS.length; d++) {
        const stepRow = STEPS[d][0];
        const stepCol = STEPS[d][1];
        if (isOne(grid, row - stepRow, col - stepCol)) continue;
        let length = 0;
        while (isOne(grid, row + length * stepRow, col + length * stepCol)) {
          length += 1;
        }
        best = Math.max(best, length);
      }
    }
  }
  return best;
}

assert.equal(longestLine([[0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1]]), 3);
assert.equal(longestLine([[0, 0], [0, 0]]), 0);
assert.equal(longestLine([[1, 1, 1, 1]]), 4);
assert.equal(longestLine([[0, 0, 1], [0, 1, 0], [1, 0, 0]]), 3);
console.log('Solution 33: all tests passed');
```

**Approach:** Walking from every 1 would repeat each line many times. Starting only where the previous cell in that direction is not a 1 means each line is walked exactly once, so the total work is about four reads per cell.

**Dry run:**

| start | direction | previous is 1? | length |
|---|---|---|---|
| (0,1) | right | no | 2 |
| (0,1) | down | no | 2 |
| (0,1) | down-right | no | 3 (cells (0,1),(1,2),(2,3)) |
| (0,2) | right | yes | skipped |

**Time complexity:** O(rows * cols). Each line is walked once from its start.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No ones returns 0; one row or column works with the same four directions.

**Additional test:** `longestLine([[0, 0, 1], [0, 1, 0], [1, 0, 0]])` returns `3` (the anti-diagonal).

### Solution 34: Staircase Search

```js
const assert = require('node:assert/strict');

function staircaseSearch(grid, target) {
  let row = 0;
  let col = grid[0].length - 1;
  let steps = 0;
  while (row < grid.length && col >= 0) {
    steps += 1;
    const value = grid[row][col];
    if (value === target) {
      return { found: true, steps };
    }
    if (value > target) {
      col -= 1;
    } else {
      row += 1;
    }
  }
  return { found: false, steps };
}

const grid = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]];
assert.deepEqual(staircaseSearch(grid, 14), { found: true, steps: 5 });
assert.deepEqual(staircaseSearch(grid, 0), { found: false, steps: 4 });
assert.deepEqual(staircaseSearch(grid, 15), { found: false, steps: 5 });
assert.deepEqual(staircaseSearch([[3]], 3), { found: true, steps: 1 });
console.log('Solution 34: all tests passed');
```

**Approach:** At the top-right corner a bigger value rules out its whole column (everything below is at least as big) and a smaller value rules out the rest of its row (everything to the left is no bigger). Each step removes a full row or column, so the walk is at most `rows + cols - 1` steps.

**Dry run:**

| step | row | col | value | vs 15 | move |
|---|---|---|---|---|---|
| 1 | 0 | 3 | 11 | smaller | down |
| 2 | 1 | 3 | 12 | smaller | down |
| 3 | 2 | 3 | 16 | bigger | left |
| 4 | 2 | 2 | 9 | smaller | down |
| 5 | 3 | 2 | 14 | smaller | down, leaves grid |

**Time complexity:** O(rows + cols).

**Space complexity:** O(1).

**Edge cases:** A missing target ends when the walk leaves the grid; a 1 by 1 grid is one step.

**Additional test:** Target `15` returns `{ found: false, steps: 5 }`.

### Solution 35: Count at Most in a Sorted Grid

```js
const assert = require('node:assert/strict');

function countAtMost(grid, limit) {
  let row = grid.length - 1;
  let col = 0;
  let count = 0;
  while (row >= 0 && col < grid[0].length) {
    if (grid[row][col] <= limit) {
      count += row + 1;
      col += 1;
    } else {
      row -= 1;
    }
  }
  return count;
}

const grid = [[1, 4, 7], [2, 5, 8], [3, 6, 9]];
assert.equal(countAtMost(grid, 5), 5);
assert.equal(countAtMost(grid, 0), 0);
assert.equal(countAtMost(grid, 100), 9);
assert.equal(countAtMost([[1, 2], [3, 4]], 2), 2);
console.log('Solution 35: all tests passed');
```

**Approach:** Walking from the bottom-left, a cell that passes the test proves that every cell above it in the column passes too, so a whole column segment is counted at once. A cell that fails proves that everything below it in the row (to the right, further down) fails, so we move up.

**Dry run:**

| row | col | value | <= 5? | count |
|---|---|---|---|---|
| 2 | 0 | 3 | yes | 3 |
| 2 | 1 | 6 | no | 3 |
| 1 | 1 | 5 | yes | 5 |
| 1 | 2 | 8 | no | 5 |
| 0 | 2 | 7 | no, row -1 | 5 |

**Time complexity:** O(rows + cols).

**Space complexity:** O(1).

**Edge cases:** A limit below the smallest value counts 0; above the largest counts every cell.

**Additional test:** `countAtMost([[1, 2], [3, 4]], 2)` returns `2`.

### Solution 36: Hollow Frame Total

```js
const assert = require('node:assert/strict');

function frameTotals(grid, queries) {
  const rows = grid.length;
  const cols = grid[0].length;
  const prefix = [];
  for (let row = 0; row <= rows; row++) {
    prefix.push(new Array(cols + 1).fill(0));
  }
  for (let row = 1; row <= rows; row++) {
    for (let col = 1; col <= cols; col++) {
      prefix[row][col] = grid[row - 1][col - 1] + prefix[row - 1][col] + prefix[row][col - 1] - prefix[row - 1][col - 1];
    }
  }
  function rectangle(row1, col1, row2, col2) {
    return prefix[row2 + 1][col2 + 1] - prefix[row1][col2 + 1] - prefix[row2 + 1][col1] + prefix[row1][col1];
  }
  const answers = [];
  for (let i = 0; i < queries.length; i++) {
    const row1 = queries[i][0];
    const col1 = queries[i][1];
    const row2 = queries[i][2];
    const col2 = queries[i][3];
    let total = rectangle(row1, col1, row2, col2);
    if (row2 - row1 >= 2 && col2 - col1 >= 2) {
      total -= rectangle(row1 + 1, col1 + 1, row2 - 1, col2 - 1);
    }
    answers.push(total);
  }
  return answers;
}

const grid = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]];
assert.deepEqual(frameTotals(grid, [[0, 0, 2, 3], [1, 1, 2, 2]]), [65, 34]);
assert.deepEqual(frameTotals(grid, [[1, 1, 1, 1]]), [6]);
assert.deepEqual(frameTotals(grid, [[0, 0, 0, 3]]), [10]);
assert.deepEqual(frameTotals(grid, [[0, 0, 2, 2]]), [48]);
console.log('Solution 36: all tests passed');
```

**Approach:** The prefix table gives any rectangle total in four lookups. The frame is the outer rectangle minus the inner one, and the inner one is only subtracted when the rectangle is at least 3 by 3 (otherwise every cell is on the frame).

**Dry run:**

| query | outer | inner | frame |
|---|---|---|---|
| (0,0)-(2,3) | 78 | (1,1)-(1,2) = 13 | 65 |
| (1,1)-(2,2) | 34 | none (2 rows) | 34 |
| (1,1)-(1,1) | 6 | none | 6 |

**Time complexity:** O(rows * cols + queries). One build, then four lookups per query.

**Space complexity:** O(rows * cols) auxiliary for the prefix table.

**Edge cases:** Thin rectangles skip the subtraction; one cell is its own frame.

**Additional test:** `frameTotals(grid, [[0, 0, 2, 2]])` returns `[48]` (block total 54 minus the centre 6).

### Solution 37: Equal Sum Grid Cut

```js
const assert = require('node:assert/strict');

function canCutEqually(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const rowTotals = new Array(rows).fill(0);
  const colTotals = new Array(cols).fill(0);
  let total = 0;
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      rowTotals[row] += grid[row][col];
      colTotals[col] += grid[row][col];
      total += grid[row][col];
    }
  }
  let running = 0;
  for (let row = 0; row < rows - 1; row++) {
    running += rowTotals[row];
    if (running * 2 === total) return true;
  }
  running = 0;
  for (let col = 0; col < cols - 1; col++) {
    running += colTotals[col];
    if (running * 2 === total) return true;
  }
  return false;
}

assert.equal(canCutEqually([[1, 4], [2, 3]]), true);
assert.equal(canCutEqually([[1, 2], [3, 5]]), false);
assert.equal(canCutEqually([[5]]), false);
assert.equal(canCutEqually([[1, 1, 1, 1]]), true);
console.log('Solution 37: all tests passed');
```

**Approach:** Row totals and column totals are one-dimensional prefix-sum inputs. A cut after row `i` leaves the first `i + 1` rows above, whose total is the running sum. Each loop stops one before the last index so both parts stay non-empty.

**Dry run:**

| cut after | running | 2 * running | total | equal? |
|---|---|---|---|---|
| row 0 | 5 | 10 | 10 | yes, return true |

(Grid `[[1, 4], [2, 3]]`, total 10.)

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows + cols) auxiliary.

**Edge cases:** A 1 by 1 grid has no valid cut; an all-zero grid with two rows can be cut (0 equals 0).

**Additional test:** `canCutEqually([[1, 1, 1, 1]])` returns `true` (column cut after two columns).

### Solution 38: Wildfire Step In Place

```js
const assert = require('node:assert/strict');

const DIRECTIONS = [[-1, 0], [0, 1], [1, 0], [0, -1]];

function hasBurningNeighbour(grid, row, col) {
  for (let d = 0; d < DIRECTIONS.length; d++) {
    const nextRow = row + DIRECTIONS[d][0];
    const nextCol = col + DIRECTIONS[d][1];
    if (nextRow >= 0 && nextRow < grid.length && nextCol >= 0 && nextCol < grid[0].length) {
      if (grid[nextRow][nextCol] === 2 || grid[nextRow][nextCol] === 3) {
        return true;
      }
    }
  }
  return false;
}

function wildfireStep(grid) {
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[0].length; col++) {
      if (grid[row][col] === 2) {
        grid[row][col] = 3;
      } else if (grid[row][col] === 1 && hasBurningNeighbour(grid, row, col)) {
        grid[row][col] = 5;
      }
    }
  }
  for (let row = 0; row < grid.length; row++) {
    for (let col = 0; col < grid[0].length; col++) {
      if (grid[row][col] === 3) grid[row][col] = 0;
      else if (grid[row][col] === 5) grid[row][col] = 2;
    }
  }
  return grid;
}

assert.deepEqual(wildfireStep([[1, 2, 1], [1, 1, 1]]), [[2, 0, 2], [1, 2, 1]]);
assert.deepEqual(wildfireStep([[2, 1, 1]]), [[0, 2, 1]]);
assert.deepEqual(wildfireStep([[1, 1], [1, 1]]), [[1, 1], [1, 1]]);
assert.deepEqual(wildfireStep([[0, 2, 0]]), [[0, 0, 0]]);
console.log('Solution 38: all tests passed');
```

**Approach:** Each cell carries its old and new state together: `3` still counts as burning for neighbours that look later, and `5` does not, because it is still a tree for this step. The second pass replaces the codes by final states, so the fire spreads only one cell per step.

**Dry run:**

| cell | old | pass 1 | pass 2 |
|---|---|---|---|
| (0,0) | 1 | 5 (neighbour (0,1) burns) | 2 |
| (0,1) | 2 | 3 | 0 |
| (1,0) | 1 | 1 (no burning neighbour) | 1 |
| (1,1) | 1 | 5 | 2 |

**Time complexity:** O(rows * cols).

**Space complexity:** O(1) auxiliary; no copy of the grid is made.

**Edge cases:** No fire leaves the grid unchanged; a lone fire burns out.

**Additional test:** `wildfireStep([[2, 1, 1]])` returns `[[0, 2, 1]]` (the fire spreads one cell only).

### Solution 39: Check a Sudoku Board

```js
const assert = require('node:assert/strict');

function isValidSudoku(board) {
  const rows = [];
  const cols = [];
  const boxes = [];
  for (let i = 0; i < 9; i++) {
    rows.push(new Set());
    cols.push(new Set());
    boxes.push(new Set());
  }
  for (let row = 0; row < 9; row++) {
    for (let col = 0; col < 9; col++) {
      const digit = board[row][col];
      if (digit === '.') continue;
      const box = Math.floor(row / 3) * 3 + Math.floor(col / 3);
      if (rows[row].has(digit) || cols[col].has(digit) || boxes[box].has(digit)) {
        return false;
      }
      rows[row].add(digit);
      cols[col].add(digit);
      boxes[box].add(digit);
    }
  }
  return true;
}

const board = ['53..7....', '6..195...', '.98....6.', '8...6...3', '4..8.3..1', '7...2...6', '.6....28.', '...419..5', '....8..79'];
assert.equal(isValidSudoku(board), true);
assert.equal(isValidSudoku(['83..7....'].concat(board.slice(1))), false);
const blank = '.........';
assert.equal(isValidSudoku(['5........', '.5.......', blank, blank, blank, blank, blank, blank, blank]), false);
assert.equal(isValidSudoku([blank, blank, blank, blank, blank, blank, blank, blank, blank]), true);
console.log('Solution 39: all tests passed');
```

**Approach:** Each of the 27 groups (9 rows, 9 columns, 9 boxes) has a Set of digits seen so far. A repeat is detected the moment a digit is already in one of the three Sets for its cell. The box formula numbers boxes 0 to 8 across and then down.

**Dry run:**

| cell | digit | box | repeat? |
|---|---|---|---|
| (0,0) | 8 | 0 | no |
| (0,1) | 3 | 0 | no |
| (3,0) | 8 | 3 | yes, `cols[0]` has 8 |

(Board whose row 0 starts `83..7....`.)

**Time complexity:** O(81), which is O(1) for a fixed board.

**Space complexity:** O(81) auxiliary for the 27 Sets, also O(1).

**Edge cases:** A blank board is valid; two equal digits in one box but different rows and columns still fail.

**Additional test:** Two 5s on the diagonal cells `(0,0)` and `(1,1)` return `false` (same box).

### Solution 40: Fix the Lost Corner

```js
const assert = require('node:assert/strict');

function rotateOuterLayer(grid) {
  const last = grid.length - 1;
  for (let i = 0; i < last; i++) {
    const top = grid[0][i];
    grid[0][i] = grid[last - i][0];
    grid[last - i][0] = grid[last][last - i];
    grid[last][last - i] = grid[i][last];
    grid[i][last] = top;
  }
  return grid;
}

assert.deepEqual(rotateOuterLayer([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [[7, 4, 1], [8, 5, 2], [9, 6, 3]]);
assert.deepEqual(
  rotateOuterLayer([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]),
  [[13, 9, 5, 1], [14, 6, 7, 2], [15, 10, 11, 3], [16, 12, 8, 4]]
);
assert.deepEqual(rotateOuterLayer([[5]]), [[5]]);
assert.deepEqual(rotateOuterLayer([[1, 2], [3, 4]]), [[3, 1], [4, 2]]);
console.log('Solution 40: all tests passed');
```

**Approach:** In a cycle of four assignments, the first overwritten cell is read again at the end. Without a saved copy, the last line copies the new value (the old left cell) instead of the old top value. Saving `top` first keeps all four old values available.

**Dry run:**

| i | saved top | left to top | bottom to left | right to bottom | top to right |
|---|---|---|---|---|---|
| 0 | 1 | 7 | 9 | 3 | 1 |
| 1 | 2 | 4 | 8 | 6 | 2 |

(3 by 3 grid, cells at `(0,i)`, `(last-i,0)`, `(last,last-i)`, `(i,last)`.)

**Time complexity:** O(n). Only the border cells move.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 1` runs no iterations; `n = 2` is a single four-cell cycle repeated once.

**Additional test:** `rotateOuterLayer([[1, 2], [3, 4]])` returns `[[3, 1], [4, 2]]`.

### Solution 41: Spiral Walk Outward

```js
const assert = require('node:assert/strict');

const DIRECTIONS = [[0, 1], [1, 0], [0, -1], [-1, 0]]; // east, south, west, north

function spiralWalkOutward(rows, cols, startRow, startCol) {
  const order = [[startRow, startCol]];
  let row = startRow;
  let col = startCol;
  let direction = 0;
  let leg = 1;
  while (order.length < rows * cols) {
    for (let twice = 0; twice < 2; twice++) {
      for (let step = 0; step < leg; step++) {
        row += DIRECTIONS[direction][0];
        col += DIRECTIONS[direction][1];
        if (row >= 0 && row < rows && col >= 0 && col < cols) {
          order.push([row, col]);
        }
      }
      direction = (direction + 1) % 4;
    }
    leg += 1;
  }
  return order;
}

assert.deepEqual(spiralWalkOutward(1, 4, 0, 0), [[0, 0], [0, 1], [0, 2], [0, 3]]);
assert.deepEqual(spiralWalkOutward(3, 3, 1, 1), [[1, 1], [1, 2], [2, 2], [2, 1], [2, 0], [1, 0], [0, 0], [0, 1], [0, 2]]);
const big = spiralWalkOutward(5, 6, 1, 4);
assert.equal(big.length, 30);
assert.deepEqual(big[0], [1, 4]);
assert.deepEqual(big[29], [0, 0]);
console.log('Solution 41: all tests passed');
```

**Approach:** The spiral is regular even when it leaves the grid: two legs of each length, then the length grows by one. We walk the full path and keep only in-bounds cells. Because each grid cell lies on the infinite spiral exactly once, nothing is recorded twice.

**Dry run:**

| leg length | direction | cells reached | recorded |
|---|---|---|---|
| 1 | east | (1,2) | yes |
| 1 | south | (2,2) | yes |
| 2 | west | (2,1), (2,0) | yes |
| 2 | north | (1,0), (0,0) | yes |
| 3 | east | (0,1), (0,2), (0,3) | first two |

(3 by 3 grid from `(1, 1)`.)

**Time complexity:** O(max(rows, cols)^2) steps, since the walk may need legs as long as the farthest distance.

**Space complexity:** O(rows * cols) for the output.

**Edge cases:** A single row works; the start may be in a corner so most of the spiral is outside.

**Additional test:** `spiralWalkOutward(5, 6, 1, 4)` returns 30 cells and ends at `[0, 0]`.

### Solution 42: Rotate the Box of Stones

```js
const assert = require('node:assert/strict');

function rotateBox(box) {
  const rows = box.length;
  const cols = box[0].length;
  const settled = [];
  for (let row = 0; row < rows; row++) {
    const line = box[row].slice();
    let emptySlot = cols - 1;
    for (let col = cols - 1; col >= 0; col--) {
      if (line[col] === '*') {
        emptySlot = col - 1;
      } else if (line[col] === '#') {
        line[col] = '.';
        line[emptySlot] = '#';
        emptySlot -= 1;
      }
    }
    settled.push(line);
  }
  const result = [];
  for (let row = 0; row < cols; row++) {
    result.push(new Array(rows).fill('.'));
  }
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col < cols; col++) {
      result[col][rows - 1 - row] = settled[row][col];
    }
  }
  return result;
}

assert.deepEqual(rotateBox([['#', '.', '#']]), [['.'], ['#'], ['#']]);
assert.deepEqual(rotateBox([['#', '.', '*', '.'], ['#', '#', '*', '.']]), [['#', '.'], ['#', '#'], ['*', '*'], ['.', '.']]);
assert.deepEqual(rotateBox([['.']]), [['.']]);
const original = [['#', '.']];
rotateBox(original);
assert.deepEqual(original, [['#', '.']]);
console.log('Solution 42: all tests passed');
```

**Approach:** `emptySlot` always points at the right-most free square before the next obstacle. A stone is lifted from its square (set to `.`) and put into that slot, then the slot moves left. Setting `.` first matters when the slot is the stone's own square. Rotation then uses the clockwise formula.

**Dry run:**

| col (row `# . #`) | cell | emptySlot before | action |
|---|---|---|---|
| 2 | # | 2 | clear, set slot 2, slot = 1 |
| 1 | . | 1 | nothing |
| 0 | # | 1 | clear col 0, set col 1, slot = 0 |
| result | | | `. # #` |

**Time complexity:** O(rows * cols).

**Space complexity:** O(rows * cols) for the settled copy and the result.

**Edge cases:** A stone already at the wall stays; an obstacle splits a row into independent segments.

**Additional test:** `rotateBox([['.']])` returns `[['.']]`, and the input row `['#', '.']` is not modified.

### Solution 43: Largest Square Under Budget

```js
const assert = require('node:assert/strict');

function largestSquareSide(grid, budget) {
  const rows = grid.length;
  const cols = grid[0].length;
  const prefix = [];
  for (let row = 0; row <= rows; row++) {
    prefix.push(new Array(cols + 1).fill(0));
  }
  for (let row = 1; row <= rows; row++) {
    for (let col = 1; col <= cols; col++) {
      prefix[row][col] = grid[row - 1][col - 1] + prefix[row - 1][col] + prefix[row][col - 1] - prefix[row - 1][col - 1];
    }
  }
  let best = 0;
  for (let side = 1; side <= Math.min(rows, cols); side++) {
    let fits = false;
    for (let row = 0; row + side <= rows && !fits; row++) {
      for (let col = 0; col + side <= cols && !fits; col++) {
        const total = prefix[row + side][col + side] - prefix[row][col + side] - prefix[row + side][col] + prefix[row][col];
        if (total <= budget) fits = true;
      }
    }
    if (!fits) break;
    best = side;
  }
  return best;
}

const grid = [[1, 1, 3, 2, 4, 3, 2], [1, 1, 3, 2, 4, 3, 2], [1, 1, 3, 2, 4, 3, 2]];
assert.equal(largestSquareSide(grid, 4), 2);
assert.equal(largestSquareSide([[2, 2], [2, 2]], 1), 0);
assert.equal(largestSquareSide([[1, 1], [1, 1]], 4), 2);
assert.equal(largestSquareSide([[0, 0, 0]], 0), 1);
console.log('Solution 43: all tests passed');
```

**Approach:** With non-negative values a bigger square never has a smaller total than a smaller square inside it, so the first failing side ends the search. The prefix table makes each square test O(1), and `fits` stops both loops as soon as one square works.

**Dry run:**

| side | squares checked | fits? | best |
|---|---|---|---|
| 1 | first cell total 1 | yes | 1 |
| 2 | first block `1 1 / 1 1` = 4 | yes | 2 |
| 3 | all totals above 4 | no, stop | 2 |

**Time complexity:** O(rows * cols * min(rows, cols)) in the worst case (all sides, all corners), each test O(1).

**Space complexity:** O(rows * cols) for the prefix table.

**Edge cases:** All values above the budget give 0; a grid of zeros fits the largest possible square.

**Additional test:** `largestSquareSide([[0, 0, 0]], 0)` returns `1` (a 1 by 3 grid fits only a 1 by 1 square).

### Solution 44: Rotate the Rings

```js
const assert = require('node:assert/strict');

function ringCells(top, bottom, left, right) {
  const cells = [];
  for (let col = left; col <= right; col++) cells.push([top, col]);
  for (let row = top + 1; row <= bottom; row++) cells.push([row, right]);
  for (let col = right - 1; col >= left; col--) cells.push([bottom, col]);
  for (let row = bottom - 1; row > top; row--) cells.push([row, left]);
  return cells;
}

function rotateRings(grid, k) {
  const layers = Math.min(grid.length, grid[0].length) / 2;
  for (let layer = 0; layer < layers; layer++) {
    const cells = ringCells(layer, grid.length - 1 - layer, layer, grid[0].length - 1 - layer);
    const values = [];
    for (let i = 0; i < cells.length; i++) values.push(grid[cells[i][0]][cells[i][1]]);
    for (let i = 0; i < cells.length; i++) {
      grid[cells[i][0]][cells[i][1]] = values[(i + k) % cells.length];
    }
  }
  return grid;
}

const make = () => [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]];
assert.deepEqual(rotateRings(make(), 2), [[3, 4, 8, 12], [2, 11, 10, 16], [1, 7, 6, 15], [5, 9, 13, 14]]);
assert.deepEqual(rotateRings([[1, 2], [3, 4]], 1), [[2, 4], [1, 3]]);
assert.deepEqual(rotateRings(make(), 0), make());
assert.deepEqual(rotateRings(make(), 12), make());
assert.deepEqual(rotateRings(make(), 1)[0], [2, 3, 4, 8]);
console.log('Solution 44: all tests passed');
```

**Approach:** A ring is a circular list, so rotating it is index arithmetic. We list the ring clockwise, copy its values, and write back `values[(i + k) % length]`. Reading all values before writing any avoids overwriting. Because `k` is reduced modulo the ring length, `k = 12` leaves both rings of a 4 by 4 grid unchanged (12 is a multiple of 12 and of 4).

**Dry run:**

| i | cell | value now | new value (k = 2) |
|---|---|---|---|
| 0 | (0,0) | 1 | values[2] = 3 |
| 1 | (0,1) | 2 | values[3] = 4 |
| 4 | (1,3) | 8 | values[6] = 16 |
| 10 | (2,0) | 9 | values[0] = 1 |

**Time complexity:** O(rows * cols). Each cell is copied once and written once.

**Space complexity:** O(rows + cols) auxiliary for one ring at a time.

**Edge cases:** Large `k` is reduced by `% length` inside the index; `k = 0` changes nothing.

**Additional test:** A 2 by 2 grid is a single 4-cell ring: `k = 1` gives `[[2, 4], [1, 3]]`.

### Solution 45: Find a Forced Sudoku Cell

```js
const assert = require('node:assert/strict');

function candidatesFor(board, row, col) {
  const found = [];
  for (let digit = 1; digit <= 9; digit++) {
    const ch = String(digit);
    let allowed = true;
    for (let i = 0; i < 9; i++) {
      if (board[row][i] === ch || board[i][col] === ch) allowed = false;
    }
    const boxRow = Math.floor(row / 3) * 3;
    const boxCol = Math.floor(col / 3) * 3;
    for (let r = boxRow; r < boxRow + 3; r++) {
      for (let c = boxCol; c < boxCol + 3; c++) {
        if (board[r][c] === ch) allowed = false;
      }
    }
    if (allowed) found.push(digit);
  }
  return found;
}

function findForcedCell(board) {
  for (let row = 0; row < 9; row++) {
    for (let col = 0; col < 9; col++) {
      if (board[row][col] !== '.') continue;
      const options = candidatesFor(board, row, col);
      if (options.length === 1) return [row, col, options[0]];
    }
  }
  return null;
}

const board = ['53..7....', '6..195...', '.98....6.', '8...6...3', '4..8.3..1', '7...2...6', '.6....28.', '...419..5', '....8..79'];
assert.deepEqual(findForcedCell(board), [4, 4, 5]);
const blank = '.........';
assert.equal(findForcedCell([blank, blank, blank, blank, blank, blank, blank, blank, blank]), null);
assert.deepEqual(candidatesFor(board, 4, 4), [5]);
assert.deepEqual(candidatesFor(board, 0, 2), [1, 2, 4]);
console.log('Solution 45: all tests passed');
```

**Approach:** For each empty cell we test the digits 1 to 9 against the row, the column and the box. Exactly one survivor means the cell is forced. Row-major scanning returns the first such cell. The board is never modified.

**Dry run:**

| cell | digits blocked | candidates |
|---|---|---|
| (0,2) | row 5 3 7; col 8; box 5 3 6 9 8 | 1 2 4 |
| (0,3) | row 5 3 7; col 1 4 8; box (0..2, 3..5) 7 1 9 5 | 2 6 |
| (4,4) | row 4 8 3 1; col 7 9 6 2 1 8; box 6 8 3 2 | 5 |

(Rows with `.` before `(4, 4)` each have at least two candidates.)

**Time complexity:** O(81 * 9 * 15), a constant for a 9 by 9 board.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A blank board has nine candidates everywhere and returns `null`; a full board has no empty cell.

**Additional test:** `candidatesFor(board, 0, 2)` returns `[1, 2, 4]`.

### Solution 46: Largest Plus Sign

```js
const assert = require('node:assert/strict');

function largestPlus(n, mines) {
  const open = [];
  const arm = [];
  for (let row = 0; row < n; row++) {
    open.push(new Array(n).fill(true));
    arm.push(new Array(n).fill(n));
  }
  for (let i = 0; i < mines.length; i++) {
    open[mines[i][0]][mines[i][1]] = false;
  }
  for (let i = 0; i < n; i++) {
    let left = 0, right = 0, up = 0, down = 0;
    for (let j = 0; j < n; j++) {
      left = open[i][j] ? left + 1 : 0;
      arm[i][j] = Math.min(arm[i][j], left);
      right = open[i][n - 1 - j] ? right + 1 : 0;
      arm[i][n - 1 - j] = Math.min(arm[i][n - 1 - j], right);
      up = open[j][i] ? up + 1 : 0;
      arm[j][i] = Math.min(arm[j][i], up);
      down = open[n - 1 - j][i] ? down + 1 : 0;
      arm[n - 1 - j][i] = Math.min(arm[n - 1 - j][i], down);
    }
  }
  let best = 0;
  for (let row = 0; row < n; row++) {
    for (let col = 0; col < n; col++) best = Math.max(best, arm[row][col]);
  }
  return best;
}

assert.equal(largestPlus(5, [[4, 2]]), 2);
assert.equal(largestPlus(1, [[0, 0]]), 0);
assert.equal(largestPlus(1, []), 1);
assert.equal(largestPlus(5, []), 3);
console.log('Solution 46: all tests passed');
```

**Approach:** A plus of order `k` at a cell needs a run of at least `k` open cells (including the cell) in all four directions. The cell's best order is therefore the minimum of its four run lengths. Four sweeps, each resetting at mines, fill that minimum without trying every size.

**Dry run:**

| cell | up | down | left | right | order |
|---|---|---|---|---|---|
| (2,2) | 3 | 2 | 3 | 3 | 2 |
| (1,1) | 2 | 4 | 2 | 4 | 2 |
| (0,0) | 1 | 5 | 1 | 5 | 1 |

(`n = 5`, mine at `(4, 2)`.)

**Time complexity:** O(n * n). Four linear sweeps over the grid.

**Space complexity:** O(n * n) auxiliary for `open` and `arm`.

**Edge cases:** All mines gives 0; no mines on an odd `n` gives `(n + 1) / 2`.

**Additional test:** `largestPlus(5, [])` returns `3`.

### Solution 47: Median of a Row-Sorted Grid

```js
const assert = require('node:assert/strict');

function countAtMostInRow(row, value) {
  let low = 0;
  let high = row.length;
  while (low < high) {
    const mid = Math.floor((low + high) / 2);
    if (row[mid] <= value) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function medianOfGrid(grid) {
  const need = (grid.length * grid[0].length + 1) / 2;
  let low = Infinity;
  let high = -Infinity;
  for (let row = 0; row < grid.length; row++) {
    low = Math.min(low, grid[row][0]);
    high = Math.max(high, grid[row][grid[row].length - 1]);
  }
  while (low < high) {
    const mid = Math.floor((low + high) / 2);
    let count = 0;
    for (let row = 0; row < grid.length; row++) {
      count += countAtMostInRow(grid[row], mid);
    }
    if (count >= need) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(medianOfGrid([[1, 1, 2], [2, 3, 3], [1, 3, 4]]), 2);
assert.equal(medianOfGrid([[1, 1, 3, 3, 4]]), 3);
assert.equal(medianOfGrid([[5]]), 5);
assert.equal(medianOfGrid([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), 5);
console.log('Solution 47: all tests passed');
```

**Approach:** Counting how many values are at most `mid` is monotone in `mid`, so binary search on the value range finds the smallest value whose count reaches the median rank. Each count is a binary search per row (an "upper bound"). The answer is always a value present in the grid.

**Dry run:**

| low | high | mid | count of <= mid | need 5 | action |
|---|---|---|---|---|---|
| 1 | 4 | 2 | 5 | yes | high = 2 |
| 1 | 2 | 1 | 3 | no | low = 2 |
| 2 | 2 | | | | return 2 |

**Time complexity:** O(rows * log(cols) * log(maxValue - minValue)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single cell returns itself; duplicate values are handled because the count uses `<=`.

**Additional test:** `medianOfGrid([[1, 2, 3], [4, 5, 6], [7, 8, 9]])` returns `5`.

### Solution 48: One Crush Round

```js
const assert = require('node:assert/strict');

function crushOnce(board) {
  const rows = board.length;
  const cols = board[0].length;
  for (let row = 0; row < rows; row++) {
    for (let col = 0; col + 2 < cols; col++) {
      const value = Math.abs(board[row][col]);
      if (value !== 0 && Math.abs(board[row][col + 1]) === value && Math.abs(board[row][col + 2]) === value) {
        board[row][col] = board[row][col + 1] = board[row][col + 2] = -value;
      }
    }
  }
  for (let col = 0; col < cols; col++) {
    for (let row = 0; row + 2 < rows; row++) {
      const value = Math.abs(board[row][col]);
      if (value !== 0 && Math.abs(board[row + 1][col]) === value && Math.abs(board[row + 2][col]) === value) {
        board[row][col] = board[row + 1][col] = board[row + 2][col] = -value;
      }
    }
  }
  for (let col = 0; col < cols; col++) {
    let write = rows - 1;
    for (let row = rows - 1; row >= 0; row--) {
      if (board[row][col] > 0) {
        board[write][col] = board[row][col];
        write -= 1;
      }
    }
    for (let row = write; row >= 0; row--) {
      board[row][col] = 0;
    }
  }
  return board;
}

assert.deepEqual(crushOnce([[4, 0, 0], [1, 1, 1], [4, 2, 3]]), [[0, 0, 0], [4, 0, 0], [4, 2, 3]]);
assert.deepEqual(crushOnce([[1, 2, 3], [4, 5, 6]]), [[1, 2, 3], [4, 5, 6]]);
assert.deepEqual(crushOnce([[1, 1, 1, 2], [3, 4, 5, 2], [3, 4, 5, 2]]), [[0, 0, 0, 0], [3, 4, 5, 0], [3, 4, 5, 0]]);
assert.deepEqual(crushOnce([[0, 0, 0]]), [[0, 0, 0]]);
console.log('Solution 48: all tests passed');
```

**Approach:** Negative numbers are marks that still carry their colour in `Math.abs`, so a cell that sits in a horizontal and a vertical run is crushed once and still counts for both. Marking everything before changing anything keeps the round simultaneous. The gravity pass copies positive cells down and fills the top with zeros.

**Dry run:**

| stage | column 0 (top to bottom) |
|---|---|
| start | 4, 1, 4 |
| after marking row 1 | 4, -1, 4 |
| drop: write at row 2 | 4 (row 2) |
| drop: row 0 value 4 to row 1 | 4, 4 |
| fill top | 0, 4, 4 |

**Time complexity:** O(rows * cols).

**Space complexity:** O(1) auxiliary; the marks live inside the board.

**Edge cases:** Zeros are never runs (the check `value !== 0`); a board without runs only gets re-packed.

**Additional test:** `crushOnce([[1, 1, 1, 2], [3, 4, 5, 2], [3, 4, 5, 2]])` clears the row run and the column run in the same round.

### Solution 49: Score After Flipping Lines

```js
const assert = require('node:assert/strict');

function flipScore(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  let score = 0;
  for (let col = 0; col < cols; col++) {
    let ones = 0;
    for (let row = 0; row < rows; row++) {
      const rowIsFlipped = grid[row][0] === 0;
      const value = rowIsFlipped ? 1 - grid[row][col] : grid[row][col];
      ones += value;
    }
    const best = Math.max(ones, rows - ones);
    score += best * Math.pow(2, cols - 1 - col);
  }
  return score;
}

assert.equal(flipScore([[0, 0, 1, 1], [1, 0, 1, 0], [1, 1, 0, 0]]), 39);
assert.equal(flipScore([[0]]), 1);
assert.equal(flipScore([[1, 0], [1, 0]]), 6);
assert.equal(flipScore([[0, 1, 1]]), 7);
console.log('Solution 49: all tests passed');
```

**Approach:** Row flips are decided by the first column, which dominates the value. After that, columns are independent: flipping a column swaps its ones and zeros, so we keep the larger of the two counts. Rows are never actually flipped; the code reads cells as if they were.

**Dry run:**

| col | ones after row flips | rows - ones | best | weight | added |
|---|---|---|---|---|---|
| 0 | 3 | 0 | 3 | 8 | 24 |
| 1 | 2 | 1 | 2 | 4 | 8 |
| 2 | 1 | 2 | 2 | 2 | 4 |
| 3 | 0 | 3 | 3 | 1 | 3 |

(Total 39.)

**Time complexity:** O(rows * cols).

**Space complexity:** O(1).

**Edge cases:** A 1 by 1 grid always scores 1; a column where ones and zeros tie contributes the same either way.

**Additional test:** `flipScore([[1, 0], [1, 0]])` returns `6`.

### Solution 50: Design a Rotating Grid

```js
const assert = require('node:assert/strict');

class RotatingGrid {
  constructor(grid) {
    this.grid = grid;
    this.turns = 0;
  }

  rotateClockwise() {
    this.turns = (this.turns + 1) % 4;
  }

  rotateCounterclockwise() {
    this.turns = (this.turns + 3) % 4;
  }

  rowCount() {
    return this.turns % 2 === 0 ? this.grid.length : this.grid[0].length;
  }

  colCount() {
    return this.turns % 2 === 0 ? this.grid[0].length : this.grid.length;
  }

  get(row, col) {
    const rows = this.grid.length;
    const cols = this.grid[0].length;
    if (this.turns === 0) return this.grid[row][col];
    if (this.turns === 1) return this.grid[rows - 1 - col][row];
    if (this.turns === 2) return this.grid[rows - 1 - row][cols - 1 - col];
    return this.grid[col][cols - 1 - row];
  }

  toArray() {
    const result = [];
    for (let row = 0; row < this.rowCount(); row++) {
      const line = [];
      for (let col = 0; col < this.colCount(); col++) line.push(this.get(row, col));
      result.push(line);
    }
    return result;
  }
}

const view = new RotatingGrid([[1, 2, 3], [4, 5, 6]]);
view.rotateClockwise();
assert.equal(view.rowCount(), 3);
assert.equal(view.colCount(), 2);
assert.equal(view.get(0, 0), 4);
assert.deepEqual(view.toArray(), [[4, 1], [5, 2], [6, 3]]);
view.rotateCounterclockwise();
view.rotateCounterclockwise();
assert.deepEqual(view.toArray(), [[3, 6], [2, 5], [1, 4]]);
view.rotateClockwise();
assert.deepEqual(view.toArray(), [[1, 2, 3], [4, 5, 6]]);
view.rotateClockwise();
view.rotateClockwise();
assert.deepEqual(view.toArray(), [[6, 5, 4], [3, 2, 1]]);
console.log('Solution 50: all tests passed');
```

**Approach:** The data never moves. `turns` records the orientation, and `get` translates a view coordinate into the original coordinate with the rotation formulas from earlier problems. Rotating is O(1) whatever the grid size; only `toArray` pays for a full copy.

**Dry run:**

| call | turns | view size | result |
|---|---|---|---|
| construct | 0 | 2 x 3 | |
| rotateClockwise | 1 | 3 x 2 | |
| get(0, 0) | 1 | | grid[2-1-0][0] = grid[1][0] = 4 |
| two counterclockwise | 3 | 3 x 2 | toArray `3 6 / 2 5 / 1 4` |

**Time complexity:** `rotate*`, `rowCount`, `colCount` and `get` are O(1); `toArray` is O(rows * cols).

**Space complexity:** O(1) extra for the object; `toArray` returns a new grid.

**Edge cases:** Four quarter turns return to the start; after two turns the view has the original dimensions.

**Additional test:** After returning to the original view, two clockwise turns give the 180-degree view `[[6, 5, 4], [3, 2, 1]]`.


