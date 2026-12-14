# Pattern Printing

> **Phase 2 · Topic 5 of 9 · Level 2 · Estimated time: 9 hours**
> **Prerequisites:** [Counting and Basic Frequency Problems](../04-counting-problems/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Graph paper is a grid of small squares. Colour some squares and leave others empty, and a picture appears. A screen of text works the same way: every character sits in one square, every line of text is one row of squares, and a program that prints a picture decides, square by square, what goes where.

That sounds like a game, and it is a fun one, but it is also the best gym for nested loops. The same skill shows up later:

- **In real programs.** Terminal tools draw tables, progress bars, receipts and bar charts. A calendar is a grid of days. A chessboard, a seat map and a spreadsheet are all rows and columns.
- **In data structures and algorithms (DSA).** Grids and matrices are walked by row and column, and "is this cell on the diagonal?" is the test `row === column`. **Pascal's triangle** (built in this lesson) builds each answer from the previous one, which is the idea behind dynamic programming. The *zigzag conversion* of a string is a well-known interview question, and "print a diamond" is a favourite warm-up.
- **In everyday problem solving.** The habit this lesson trains is: *write a small table of what changes from row to row, find the formula, and only then write code.* It solves problems that have nothing to do with stars.

The outer loop chooses the row and the inner loop chooses what goes in it, as in the [nested loops lesson](../../01-javascript-fundamentals/08-nested-loops/lesson.md). What is new is the **analysis**: turning a picture into counts and conditions before touching the keyboard.

## B. Prerequisites

- Writing a loop inside a loop and counting the inner body runs: [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md).
- Joining text with `+`, repeating it with `repeat`, and reading `text[index]`: [Strings and Template Literals](../../01-javascript-fundamentals/05-strings-and-template-literals/lesson.md).
- Writing a function that returns a value: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md).
- Creating an array, using `push` and `join`, and comparing arrays with `assert.deepEqual`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- Tracing a loop in a table and planning before coding: [Problem Statements, Pseudocode and Dry Runs](../01-pseudocode-and-dry-runs/lesson.md).
- Variables that keep their value from pass to pass, and ones that are reset every pass: [Counters, Accumulators, Flags and State Variables](../02-counters-accumulators-flags/lesson.md).

## C. Explanation from zero

### C1. A picture is a list of lines, and a line is a list of characters

```text
#
##
###
####
```

A computer sees four lines. The first has one character, the second two, and so on. Each line is a **string**, and the whole picture is a **list of strings**. A program never "draws" this: it builds line 1, then line 2, then line 3, then line 4, each one character at a time.

A bricklayer works the same way: one **course** (a horizontal layer) at a time, and in each course brick after brick. The outer loop is "next course". The inner loop is "next brick".

### C2. Rows, columns, rule

Before writing code, answer three questions on paper. This is the **rows, columns, rule** analysis.

1. **Rows.** How many lines are there? A **row** is one line of the picture, and row 1 is the top line. This is the outer loop.
2. **Columns.** What is each line made of, from left to right? A **column** is one position across a line. A line may have *leading spaces* (spaces before the first symbol), then symbols, maybe a gap, then more symbols. These are the inner loops.
3. **Rule.** How does each piece depend on the row number? A **rule** is the formula, or the yes/no test, that gives each row its pieces.

The staircase above has 4 rows and one piece per row. Write a table with one line per row:

| Row | Symbols | Line |
|---|---|---|
| 1 | 1 | `#` |
| 2 | 2 | `##` |
| 3 | 3 | `###` |
| 4 | 4 | `####` |

The count equals the row number, so the rule is "row `r` has `r` symbols". The plan follows:

```text
for each row from 1 to rows:
    line = empty text
    for each column from 1 to row:
        add one '#' to line
    add line to the list of lines
```

The inner loop runs `row` times, so its limit uses the outer counter: the *dependent bound* from the nested loops lesson.

### C3. Finding the formula: the difference method

Often the rule is not visible at first glance. Take a centred pyramid. In the table, a `·` stands for one space so that you can count it:

| Row | Spaces | Stars | Line |
|---|---|---|---|
| 1 | 3 | 1 | `···*` |
| 2 | 2 | 3 | `··***` |
| 3 | 1 | 5 | `·*****` |
| 4 | 0 | 7 | `*******` |

Look at each column of numbers and ask how much it changes from one row to the next.

- **Stars:** 1, 3, 5, 7. It goes up by 2 every row, so the formula starts with `2 * row`. At row 1 that gives 2, but we need 1, so subtract 1. The rule is **`2 * row - 1`**.
- **Spaces:** 3, 2, 1, 0. It goes down by 1 every row, so it starts with `-row`. At row 1 that gives -1, but we need 3, so add 4, the number of rows. The rule is **`rows - row`**.

The recipe: *find the step, multiply it by the row, then adjust by a fixed amount so that row 1 comes out right.* Always check the last row too. Row 4 gives `2 * 4 - 1 = 7` stars and `4 - 4 = 0` spaces, which matches.

### C4. Two kinds of rule: counts and cell tests

**Count rules** say how many of each piece a row has (the staircase, the pyramid). Each piece gets its own inner loop, in the order the pieces appear on the line.

**Cell rules** look at each position separately. The inner loop visits every column, and an `if` asks a yes/no question about the **cell** (one position, identified by its row and column): *does a symbol go here?* This suits hollow shapes, checkerboards and diagonals. Common questions, for a grid with `rows` rows and `columns` columns:

| The cell is... | Test |
|---|---|
| on the top or bottom edge | `row === 1 \|\| row === rows` |
| on the left or right edge | `column === 1 \|\| column === columns` |
| on the main diagonal (top-left to bottom-right) | `column === row` |
| on the other diagonal of an `n` by `n` square | `column === n + 1 - row` |
| a dark square of a checkerboard | `(row + column) % 2 === 0` |

If you can say "row `r` has this many of this, then that many of that", use counts. If you can only say "a cell gets a symbol when ...", use cell tests.

### C5. Spaces are characters too

A space is a real character. `'  *'` has length 3 and is a different string from `'*'`. Two rules keep patterns testable:

- **Leading spaces are part of the pattern.** They push the symbols to the right.
- **Trailing spaces are not.** Nobody can see them, but a line with an invisible extra space is a different string. In this course **no line ever ends with a space**. A row stops at its last symbol, or the exercise uses a visible background such as `.`.

### C6. Return the lines, print only to look

A function can **print** its result with `console.log`, which shows text and then forgets it, or it can **return** it, which hands the value back to the caller. Every pattern function here returns an **array of lines**: a test can check it with `assert.deepEqual`, and it can be reused (the diamond in Example 4 is built from pyramid rows). To look at the picture, print it afterwards:

```js
const lines = ['*', '**', '***'];
console.log(lines);
console.log(lines.join('\n'));
```

```output
[ '*', '**', '***' ]
*
**
***
```

`console.log(lines)` shows the array itself. `lines.join('\n')` glues the lines into one string with the newline character `'\n'` (a character that means "start a new line") between them. Some problems ask for that joined string instead; each says which.

### C7. Symmetry: mirrors and reuse

A **diamond** is a pyramid followed by an upside-down pyramid. If the widest row is row `size`, the rows used are `1, 2, ..., size, ..., 2, 1`. Build the way up, then walk back down starting **one row below the widest**, so the widest row is not printed twice. Another view is the **distance from the middle**, `Math.abs(row - middle)`, which is 0 on the middle row and grows toward the edges. Rows at the same distance look alike. When a shape is made of familiar parts, write a part as its own function (a **helper**), as Example 4 does.

### C8. What goes into the cells: numbers and letters

The *where* is only half of a pattern. The *what* also follows a rule:

| Content | Rule | First rows |
|---|---|---|
| the column number | write `column` | `1`, `1 2`, `1 2 3` |
| the row number | write `row` | `1`, `2 2`, `3 3 3` |
| a counter that never resets | add 1 to a counter declared before both loops | `1`, `2 3`, `4 5 6` |
| alternate by parity | `(row + column) % 2` picks one of two symbols | `1`, `0 1`, `1 0 1` |
| a letter | look it up in a string | `A`, `AB`, `ABC` |

Letters need a trick. Strings count from 0, so a string holding the alphabet gives the letter for each number, and `%` wraps the position past `Z`:

```js
const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
console.log(ALPHABET[0], ALPHABET[2], ALPHABET[25]);
console.log(ALPHABET[27 % 26]);
```

```output
A C Z
B
```

### C9. Two special families: Pascal's triangle and waves

**Pascal's triangle** is a triangle of numbers where every row starts and ends with 1 and every other number is the sum of the two numbers just above it:

```text
    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
```

In the fourth row the first `3` is `1 + 2`, and the second `3` is `2 + 1`. To build a row you need the row before it, so the program carries a variable `previous` from one pass of the outer loop to the next: an accumulator, except that what is carried is a whole row (an array of numbers).

A **wave** goes up and down in a repeating **cycle**: 1, 2, 3, 2, 1, 2, 3, 2, 1, ... When something repeats every `cycleLength` steps, the remainder operator tells you where you are in the cycle: `(column - 1) % cycleLength` is 0 at the start of every cycle. A wave of height 3 has a cycle of 4 steps (up two, down two):

```js
function waveHeight(column, height) {
  const cycleLength = 2 * (height - 1);
  const step = (column - 1) % cycleLength;
  if (step < height) {
    return step + 1; // on the way up
  }
  return cycleLength - step + 1; // on the way down
}

let heights = '';
for (let column = 1; column <= 9; column++) {
  heights = heights + waveHeight(column, 3) + ' ';
}
console.log(heights.trim());
```

```output
1 2 3 2 1 2 3 2 1
```

### C10. How much work is a pattern?

A pattern with `n` rows usually has about `n * n` characters. A staircase has `1 + 2 + ... + n = n * (n + 1) / 2`; a pyramid has `1 + 3 + ... + (2n - 1) = n * n` stars. Building every line costs about that many steps, so the time is **O(n²)**, and no program can do better, because it has to produce that many characters. The returned array is O(n²) space in total; one line under construction is O(n) auxiliary space.

The string method `repeat` (`'*'.repeat(5)`) builds a run of characters with one call. It shortens the code, not the work. The loops come first here, because you need them when each cell holds something different.

## D. Syntax and rules

### D1. The skeleton

```text
lines = []                           // whole picture: before the loops
for row from 1 to rows:              // outer loop: one pass per line
    line = ''                        // one row: inside the outer loop, before the inner loops
    (one inner loop per piece, or one loop over every column with a test)
    lines.push(line)                 // after the inner loops: once per row
return lines
```

Example 1 turns it into code. `lines.push(line)` adds a finished line to the end of the array. Keep `rows` (a count) and `row` (the current row number) apart in your head.

### D2. The rules

1. Do the analysis first: a table with one row per picture row, then the formulas, then the code.
2. Rows are numbered from 1 in the formulas here, so the outer loop starts at 1. If you start at 0, adjust every formula.
3. A line is built left to right, in the order of the picture: spaces, then symbols.
4. A per-row variable (`line`) is created inside the outer loop. A whole-picture variable (`lines`, or a counter that continues across rows) is created before it.
5. No line ends with a space. Leading spaces are allowed.
6. Functions return the lines. Test with `assert.deepEqual`, because `assert.equal` compares arrays by identity and fails for two arrays with the same contents. A size of 0 gives `[]`, because the outer loop never runs.

### D3. The formulas of the common shapes

For a shape with `n` rows and the row number `r` from 1 to `n`:

| Shape | Spaces before the symbols | Symbols |
|---|---|---|
| Staircase (left-aligned triangle) | 0 | `r` |
| Inverted staircase | 0 | `n - r + 1` |
| Right-aligned triangle | `n - r` | `r` |
| Pyramid | `n - r` | `2 * r - 1` |
| Inverted pyramid | `r - 1` | `2 * (n - r) + 1` |
| Slanted bar of width `w` | `r - 1` | `w` |
| Diamond | pyramid rows 1 to `n`, then pyramid rows `n - 1` down to 1 | |

### D4. What to do when a pattern is wrong

1. Find the **first wrong line**, not just "it looks wrong".
2. Look at that row of your analysis table. Which count or test did the code get wrong?
3. Run the smallest size that shows the problem (3 or 4 rows) and trace one row in a table.

## E. Code examples

Each example gives the problem, a plan, the code, the verified output and a line-by-line explanation. [examples.js](./examples.js) collects the same ideas with `assert` checks: run it with `node examples.js`.

### Example 1: A staircase (a count rule)

**Problem in words.** Return a staircase of `#` with `rows` lines, where line `r` has `r` symbols. Print one for 4 rows.

**Plan.** The table in C2 gave the rule: `r` symbols on row `r`.

```js
function buildStaircase(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      line = line + '#';
    }
    lines.push(line);
  }
  return lines;
}

console.log(buildStaircase(4).join('\n'));
```

```output
#
##
###
####
```

**Line by line.**

1. `const lines = [];` is the picture so far: nothing. `const` is fine because we add to the array but never replace it.
2. `for (let row = 1; row <= rows; row++) {` visits row 1, 2, ..., `rows`.
3. `let line = '';` starts a fresh, empty line for this row.
4. `for (let column = 1; column <= row; column++) {` runs `row` times: the count rule.
5. `line = line + '#';` adds one symbol.
6. `lines.push(line);` stores the finished row, and `return lines;` hands back the picture.

### Example 2: A centred pyramid (spaces, then symbols)

**Problem in words.** Return a pyramid with `rows` lines, centred, with no trailing spaces.

**Plan.** From C3: row `r` has `rows - r` spaces, then `2 * r - 1` stars. One row needs two inner loops, one after the other, so a **helper** makes one line and the main function calls it.

```js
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

console.log(buildPyramid(4).join('\n'));
```

```output
   *
  ***
 *****
*******
```

**Line by line.**

1. `function pyramidRow(rows, row) {` makes one line. It needs the total (to know how wide the picture is) and the row number.
2. The first inner loop runs `rows - row` times and adds spaces; `space` is only used for counting.
3. The second inner loop runs `2 * row - 1` times and adds stars after the spaces, as in the picture.
4. `return line;` gives the line back. It has no trailing space because the last thing added is a star.
5. `buildPyramid` pushes one helper result per row. Row 1 gets 3 spaces and 1 star; row 4 gets no spaces and 7 stars.

### Example 3: A hollow frame (a cell rule)

**Problem in words.** Return a rectangle that is hollow: `*` on the border, spaces inside.

**Plan.** Counts do not describe this well, but a yes/no test does. Visit every cell and ask: is it on the border?

```text
for each row from 1 to rows:
    line = empty text
    for each column from 1 to columns:
        if row is first or last, or column is first or last: add '*'
        otherwise: add ' '
    add line to lines
```

```js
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

console.log(buildFrame(4, 6).join('\n'));
```

```output
******
*    *
*    *
******
```

**Line by line.**

1. `buildFrame(rows, columns)` has two sizes, so rows and columns can differ. Always test with a rectangle.
2. The inner loop visits every column from 1 to `columns`, because a cell rule needs every cell.
3. `const onBorder = ...` is a yes/no value (a boolean): `true` if any of the four edge tests is true.
4. `(onBorder ? '*' : ' ')` picks a star on the border and a space otherwise. The parentheses make the choice happen before the `+`.
5. The last cell of every row is on the border (`column === columns`), so no line ends with a space.

### Example 4: A diamond (reuse and mirror)

**Problem in words.** Return a diamond whose widest row is row `size`, so that it has `2 * size - 1` lines.

**Plan.** The top half is the pyramid. The bottom half is the same rows in reverse order, starting one row below the widest.

```js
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

function buildDiamond(size) {
  const lines = [];
  for (let row = 1; row <= size; row++) {
    lines.push(pyramidRow(size, row));
  }
  for (let row = size - 1; row >= 1; row--) {
    lines.push(pyramidRow(size, row));
  }
  return lines;
}

console.log(buildDiamond(3).join('\n'));
```

```output
  *
 ***
*****
 ***
  *
```

**Line by line.**

1. `pyramidRow` is Example 2's helper, repeated because each example must stand alone.
2. The first loop counts up from 1 to `size`: the top half, widest row included.
3. The second loop starts at `size - 1` and counts **down** to 1 (`row--`). Starting at `size` would print the widest row twice.
4. For `size` 3 the rows used are 1, 2, 3, 2, 1: five lines, which is `2 * size - 1`.

### Example 5: Pascal's triangle (a row built from the previous row)

**Problem in words.** Return the first `rows` rows of Pascal's triangle as arrays of numbers, and print the triangle centred for 5 rows.

**Plan.** Row `r` has `r` numbers. The first and last are 1. Every other number at position `index` is `previous[index - 1] + previous[index]`.

```js
function buildPascal(rows) {
  const triangle = [];
  let previous = [];
  for (let row = 1; row <= rows; row++) {
    const current = [];
    for (let index = 0; index < row; index++) {
      if (index === 0 || index === row - 1) {
        current.push(1);
      } else {
        current.push(previous[index - 1] + previous[index]);
      }
    }
    triangle.push(current);
    previous = current;
  }
  return triangle;
}

const triangle = buildPascal(5);
for (let row = 1; row <= triangle.length; row++) {
  console.log(' '.repeat(triangle.length - row) + triangle[row - 1].join(' '));
}
```

```output
    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
```

**Line by line.**

1. `triangle` collects the finished rows. `previous` is the row before; at the start it is empty.
2. `const current = [];` is the row under construction, new on every pass.
3. `index` goes from 0 to `row - 1`, so `current` ends with `row` numbers.
4. `if (index === 0 || index === row - 1)` is the cell rule for the two edges: both are 1.
5. Every other number is the sum of the two above it: `previous[index - 1] + previous[index]`.
6. `previous = current;` carries this row into the next pass.
7. The printing loop puts `triangle.length - row` spaces in front and joins the numbers with one space. It lines up only while every number has one digit, so the example uses 5 rows.

## F. Manual dry runs

### Dry run 1: The pyramid, one row at a time

This traces `buildPyramid(3)` (Example 2). `·` marks a space.

| Row | Space loop runs `rows - row` times | `line` after it | Symbol loop runs `2 * row - 1` times | `line` after it | Pushed |
|---|---|---|---|---|---|
| 1 | 2 | `··` | 1 | `··*` | `··*` |
| 2 | 1 | `·` | 3 | `·***` | `·***` |
| 3 | 0 | (empty) | 5 | `*****` | `*****` |

`line` is declared inside the helper, so on row 3 the old `·***` is gone and a new line starts empty. The result is `['  *', ' ***', '*****']`, with 1 + 3 + 5 = 9 stars, which is `3 * 3`.

### Dry run 2: The hollow frame, one row of cells

This traces row 2 of `buildFrame(3, 4)`. The border test has four parts: `row === 1`, `row === rows` (3), `column === 1` and `column === columns` (4).

| `column` | `row === 1` | `row === 3` | `column === 1` | `column === 4` | `onBorder` | Added | `line` |
|---|---|---|---|---|---|---|---|
| 1 | false | false | **true** | false | true | `*` | `*` |
| 2 | false | false | false | false | false | space | `* ` |
| 3 | false | false | false | false | false | space | `*  ` |
| 4 | false | false | false | **true** | true | `*` | `*  *` |

Rows 1 and 3 are all border (an edge-row test is true for every column), so they become `****`, and the frame is `****`, `*  *`, `****`.

### Dry run 3: Pascal's triangle, row 3 into row 4

This traces the inner loop for `row` equal to 4, when `previous` is `[1, 2, 1]`.

| `index` | Edge? (0 or 3) | What is pushed | `current` afterwards |
|---|---|---|---|
| 0 | yes | 1 | `[1]` |
| 1 | no | `previous[0] + previous[1]` = 1 + 2 | `[1, 3]` |
| 2 | no | `previous[1] + previous[2]` = 2 + 1 | `[1, 3, 3]` |
| 3 | yes | 1 | `[1, 3, 3, 1]` |

After the loop, `triangle.push(current)` stores the row and `previous = current` makes `[1, 3, 3, 1]` the row to read from on the next pass.

## G. Common mistakes

### Mistake 1: A space at the end of a line

**What you will see.** The picture looks right, but `assert.deepEqual` fails. Printing with `JSON.stringify` (which writes strings with their quotes) shows why:

```js
function brokenRow(rows, row) {
  let line = '';
  for (let column = 1; column <= rows; column++) {
    line = line + (column <= row ? '*' : ' ');
  }
  return line;
}

console.log(JSON.stringify(brokenRow(4, 2)));
```

```output
"**  "
```

**Why.** The loop visits every column up to the full width and adds a space for each empty cell, so the row ends with two invisible spaces instead of stopping at `'**'`.

**Fix.** Stop at the last symbol: loop `column <= row`, and leave the empty cells out.

### Mistake 2: One row too few

**What you will see.** The right shape with the wrong height:

```js
function shortStaircase(rows) {
  const lines = [];
  for (let row = 1; row < rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      line = line + '#';
    }
    lines.push(line);
  }
  return lines;
}

console.log(shortStaircase(4).join('\n'));
```

```output
#
##
###
```

**Why.** The outer test used `<` instead of `<=`. With rows numbered from 1, the last row is `rows` itself. (Starting at 0 with `<` also works, but every formula using `row` then shifts by one.)

**Fix.** Decide whether rows start at 0 or 1, use the matching test, and check the last row of your table.

### Mistake 3: A line that is never emptied

**What you will see.** Each line contains all the earlier lines too:

```js
function growingStaircase(rows) {
  const lines = [];
  let line = '';
  for (let row = 1; row <= rows; row++) {
    for (let column = 1; column <= row; column++) {
      line = line + '#';
    }
    lines.push(line);
  }
  return lines;
}

console.log(growingStaircase(3).join('\n'));
```

```output
#
###
######
```

**Why.** `line` is about one row, but it was created before the outer loop, so row 2 starts with row 1's `#` and adds two more.

**Fix.** Move `let line = '';` inside the outer loop, before the inner loop.

### Mistake 4: Printing instead of returning

**What you will see.** The picture appears, but the test fails because the function gave back `undefined`:

```js
function printedStaircase(rows) {
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      line = line + '#';
    }
    console.log(line);
  }
}

const result = printedStaircase(2);
console.log(result);
```

```output
#
##
undefined
```

**Why.** A function without a `return` statement returns `undefined`. `console.log` shows text but does not hand it to the caller.

**Fix.** Push each line into an array and `return` it. Print later, by joining it.

### Mistake 5: The diamond's middle row twice

**What you will see.** The diamond has `2 * size` lines and looks flat in the middle:

```js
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

function brokenDiamond(size) {
  const lines = [];
  for (let row = 1; row <= size; row++) {
    lines.push(pyramidRow(size, row));
  }
  for (let row = size; row >= 1; row--) {
    lines.push(pyramidRow(size, row));
  }
  return lines;
}

console.log(brokenDiamond(3).join('\n'));
```

```output
  *
 ***
*****
*****
 ***
  *
```

**Why.** The second loop started at `size`, the widest row, which the first loop had already added.

**Fix.** Start the second loop at `size - 1`. A diamond of `size` has `2 * size - 1` lines, so count the lines of your output.

### Mistake 6: Mixing up rows and columns

**What you will see.** A frame that looks right for a square and wrong for a rectangle:

```js
function mixedFrame(rows, columns) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= columns; column++) {
      const onBorder = row === 1 || row === columns || column === 1 || column === rows;
      line = line + (onBorder ? '*' : ' ');
    }
    lines.push(line);
  }
  return lines;
}

console.log(mixedFrame(3, 5).join('\n'));
```

```output
*****
* *
* *
```

**Why.** The test compares `row` with `columns` and `column` with `rows`. For a 3 by 5 frame, `row === 5` never happens, so the bottom edge is missing, and the "right edge" is checked at column 3, which puts a stray star there. Squares hide the bug because both sizes are equal.

**Fix.** Compare rows with rows and columns with columns, and test with a rectangle.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does this print? Make a table with one row per `(row, column)` pair before you decide.

```js
for (let row = 1; row <= 3; row++) {
  let line = '';
  for (let column = 1; column <= 6; column++) {
    line = line + ((row + column) % 3 === 0 ? '#' : '.');
  }
  console.log(line);
}
```

<details>
<summary>Check your answer</summary>

For row 1 the sums `row + column` are 2, 3, 4, 5, 6, 7. A `#` goes where the sum is a multiple of 3: the sums 3 and 6, which are columns 2 and 5. Row 2 has sums 3 to 8, so `#` goes at columns 1 and 4. Row 3 has sums 4 to 9, so `#` goes at columns 3 and 6.

```js
for (let row = 1; row <= 3; row++) {
  let line = '';
  for (let column = 1; column <= 6; column++) {
    line = line + ((row + column) % 3 === 0 ? '#' : '.');
  }
  console.log(line);
}
```

```output
.#..#.
#..#..
..#..#
```

Each row's marks sit one cell to the left of the row above, which makes diagonal stripes.

</details>

### Guided exercise 2: Find the rule, then fill in the template

Here is a slanted bar. Every line has the same number of `*`, but each line starts one space further right than the line above:

```text
***
 ***
  ***
   ***
```

First fill in a table for the four rows: how many spaces and how many stars? Then complete `slantedBar(rows, width)`, which returns such a picture with `rows` lines of `width` stars each. `slantedBar(2, 3)` must return `['***', ' ***']`.

```js
function slantedBar(rows, width) {
  // TODO: row r has (r - 1) spaces and then width stars
}
```

<details>
<summary>Check your answer</summary>

| Row | Spaces | Stars |
|---|---|---|
| 1 | 0 | 3 |
| 2 | 1 | 3 |
| 3 | 2 | 3 |
| 4 | 3 | 3 |

The spaces go up by 1 from 0, so they are `row - 1`; the stars never change, so they are `width`.

```js
const assert = require('node:assert/strict');

function slantedBar(rows, width) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let space = 1; space <= row - 1; space++) {
      line = line + ' ';
    }
    for (let star = 1; star <= width; star++) {
      line = line + '*';
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(slantedBar(2, 3), ['***', ' ***']);
assert.deepEqual(slantedBar(3, 1), ['*', ' *', '  *']);
assert.deepEqual(slantedBar(0, 5), []);
console.log('slantedBar works');
```

```output
slantedBar works
```

</details>

### Guided exercise 3: Fix the bug

This function should draw a hollow frame, but only the four corners show up. What is wrong?

```js
function brokenCorners(rows, columns) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= columns; column++) {
      const onBorder = (row === 1 || row === rows) && (column === 1 || column === columns);
      line = line + (onBorder ? '*' : ' ');
    }
    lines.push(line);
  }
  return lines;
}

console.log(JSON.stringify(brokenCorners(3, 4)));
```

<details>
<summary>Check your answer</summary>

It prints `["*  *","    ","*  *"]`. The test says a cell is on the border when it is in an edge row **and** in an edge column, which is true only at the four corners. A cell is on the border when it is in an edge row **or** in an edge column. Put `||` between the two groups:

```js
const assert = require('node:assert/strict');

function fixedFrame(rows, columns) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= columns; column++) {
      const onBorder = (row === 1 || row === rows) || (column === 1 || column === columns);
      line = line + (onBorder ? '*' : ' ');
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(fixedFrame(3, 4), ['****', '*  *', '****']);
assert.deepEqual(fixedFrame(1, 2), ['**']);
assert.deepEqual(fixedFrame(3, 1), ['*', '*', '*']);
console.log('fixedFrame works');
```

```output
fixedFrame works
```

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They start with rows of symbols, rectangles and triangles, move through pyramids, hollow shapes, number and letter patterns, and finish with diamonds, Pascal's triangle, waves, zigzags and small tools that measure or compare patterns.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G. For **11 to 20**, draw the analysis table *before* you write any loop. Do **21 to 30** in a second session. Plan **31 to 50** on paper and try each without hints before opening Hint 1. When a test fails, find the first wrong line and trace that row.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can analyse a picture into rows, columns and a rule, and write the table before the code.
- [ ] I can find a formula for a count that grows or shrinks by a fixed step, and check it on the first and last row.
- [ ] I can build a line from several pieces (spaces, symbols, a gap), one inner loop per piece, or draw a hollow shape with a yes/no test on `row` and `column`.
- [ ] I can return a pattern as an array of lines with no trailing spaces, and test it with `assert.deepEqual`.
- [ ] I can build a diamond from a pyramid helper without repeating the widest row.
- [ ] I can put numbers or letters in a pattern, including a counter that never resets and letters wrapped with `%`.
- [ ] I can build Pascal's triangle from the previous row.
- [ ] I can use `%` to find a position inside a repeating cycle, as in a wave, and say a pattern's time complexity.

## K. Revision

### Recap

A pattern is a list of lines, and a line is a string built one piece at a time. Do the **rows, columns, rule** analysis first: the outer loop is the row, the inner loops are the pieces of the line, and the rule is a count formula (found with the difference method) or a yes/no test on `row` and `column`. Keep leading spaces, never leave trailing ones, create the line fresh for every row, and **return** the array of lines so a test can check it. Symmetrical shapes reuse a helper and a mirror, Pascal's triangle carries the previous row, and `%` finds the position in a cycle. A pattern with `n` rows takes about O(n²) time because it holds about that many characters.

### Rules to remember

- Write a table first: one row per picture row, one column per count. Then find the formulas.
- Difference method: find the step, multiply by the row, adjust so row 1 is right, check the last row.
- Counts need an inner loop per piece, in picture order. Cell rules visit every column and ask a yes/no question.
- The line under construction is created inside the outer loop; a counter that continues across rows is created before it.
- No trailing spaces. Return an array of lines and test with `assert.deepEqual`.
- Diamond: grow to the widest row, then go back down from one row below it.
- A cycle of length `L` is handled with `% L`. Test with rectangles, not only squares.

### Self-test

**1.** A pattern has rows with 2, 4, 6, 8 stars. What is the formula for the star count on row `r`, and what does row 10 have?

<details>
<summary>Answer</summary>

`2 * r`. The step is 2, and `2 * 1 = 2` already matches row 1, so nothing needs adjusting. Row 10 has 20 stars.

</details>

**2.** A pyramid has 6 rows. How many spaces and how many stars does row 4 have?

<details>
<summary>Answer</summary>

Spaces: `rows - row = 6 - 4 = 2`. Stars: `2 * row - 1 = 7`. The line is two spaces followed by seven stars.

</details>

**3.** Why does `assert.equal(buildStaircase(2), ['#', '##'])` fail even though the contents are right? What do you use instead?

<details>
<summary>Answer</summary>

`assert.equal` compares arrays by identity (is it the very same array?), and the returned array is never the one written in the test. Use `assert.deepEqual`, which compares element by element.

</details>

**4.** A diamond with `size` 5 should have how many lines, and which row numbers does the second loop use?

<details>
<summary>Answer</summary>

`2 * 5 - 1 = 9` lines. The first loop uses rows 1 to 5, the second uses rows 4, 3, 2, 1. Starting the second loop at 5 would repeat the widest row and give 10 lines.

</details>

**5.** About how many stars does a 100-row pyramid hold, and what is the time complexity of building it?

<details>
<summary>Answer</summary>

`100 * 100 = 10,000` stars, plus the leading spaces. Building it takes O(n²) time for `n` rows.

</details>

**Previous:** [Counting and Basic Frequency Problems](../04-counting-problems/lesson.md) · **Next:** [Arithmetic Patterns and Basic Mathematical Problem-Solving](../06-arithmetic-patterns-and-math/lesson.md)
