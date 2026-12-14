# Pattern Printing: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 2** · **Level 2**
> **Prerequisites:** [Counting and Basic Frequency Problems](../04-counting-problems/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Analyse a picture into **rows, columns and a rule**, and write the table of counts before any code.
- Find the formula for a count that grows or shrinks by a fixed step, and check it on the first and last row.
- Build a line from pieces (spaces, symbols, a gap) with **one inner loop per piece**, and draw hollow shapes, diagonals and grids with a **yes/no test** on `row` and `column`.
- Put **numbers and letters** into patterns, including a counter that never resets, letters that wrap past `Z`, and cycles found with `%`.
- Use **symmetry**: build a diamond or a butterfly from a helper and a mirror, without repeating the widest row.
- Build **Pascal's triangle** from the previous row, and a zigzag or a wave from a bouncing position.
- Return patterns as **arrays of lines** with no trailing spaces, and test them with `assert.deepEqual`.
- Compare, measure, centre and validate patterns, and say how much work a pattern costs.

## The concept in brief

A pattern is a **list of lines**, and a line is a string built one piece at a time. Before coding, write a small table with one row per picture row and one column per count (spaces, symbols). The outer loop is the row. Each inner loop is a piece of the line, and its limit is a formula in the row number. When no count formula fits, visit every column and ask a yes/no question about the cell. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
const lines = [];                                  whole picture: before the loops
for (let row = 1; row <= rows; row++) {            outer loop: one pass per line
  let line = '';                                   one row: created inside the outer loop
  for (let column = 1; column <= row; column++) {  inner loop: one piece of the line
    line = line + '*';
  }
  lines.push(line);                                once per row, after the inner loops
}
return lines;
```

- Every function **returns an array of strings, one per line**, unless the **Output** says otherwise (a string, a number, an object). Test arrays with `assert.deepEqual`, never `assert.equal`.
- **No line ends with a space.** Leading spaces are part of the pattern. Some shapes use `.` as a visible background to avoid trailing spaces.
- In an **Example**, the `Output:` line is the exact value, and the `Drawn:` picture beneath it shows how the lines look when printed one under the other.
- Rows and columns are numbered from 1 in the formulas, and the loops start at 1.
- Build each row with loops. The shortcuts `repeat`, `padStart` and `padEnd` appear only in "Improved approach" blocks, in problems about alignment (34, 39, 40, 42, 45), and in the builders that Problem 50 gives you.
- Arrays and objects are used only where a problem asks for them. There is no recursion and no grid-of-arrays work in this topic.

**The practice template.** Every problem gives you a function with a `TODO` body. Write your code between the curly braces, `return` the answer, and check it with `assert` lines in your own file.

## Worked examples

### Worked Example 1: Sideways Arrow

**Restate the task.** Return a sideways arrow: one star on the first row, growing by one star per row up to `size` stars, then shrinking back to one star. It has `2 * size - 1` rows. Use stars only, with no leading spaces.

**Inputs and output.** `size` (a whole number, at least 1) in; an array of lines out.

**Solve it by hand first.** For `size` 3 there are 5 rows. Write the star count per row and look at it:

| Row | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Stars | 1 | 2 | 3 | 2 | 1 |

The widest row is row 3 (the middle). The **distance from the middle** is `|3 - row|`: 2, 1, 0, 1, 2. The stars are `size` minus that distance: 1, 2, 3, 2, 1. One loop over all `2 * size - 1` rows is enough, with no second loop for the mirror.

**Plan in pseudocode.**

```text
for each row from 1 to 2 * size - 1:
    distance = absolute value of (size - row)
    stars = size - distance
    line = '*' repeated stars times, built with an inner loop
    add line to lines
return lines
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function sidewaysArrow(size) {
  const lines = [];
  for (let row = 1; row <= 2 * size - 1; row++) {
    const distance = Math.abs(size - row);
    const stars = size - distance;
    let line = '';
    for (let column = 1; column <= stars; column++) {
      line = line + '*';
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(sidewaysArrow(3), ['*', '**', '***', '**', '*']);
assert.deepEqual(sidewaysArrow(1), ['*']);
assert.deepEqual(sidewaysArrow(2), ['*', '**', '*']);
console.log('sidewaysArrow works');
```

```output
sidewaysArrow works
```

**Trace of `sidewaysArrow(3)`.**

| `row` | `distance` | `stars` | `line` pushed |
|---|---|---|---|
| 1 | 2 | 1 | `*` |
| 2 | 1 | 2 | `**` |
| 3 | 0 | 3 | `***` |
| 4 | 1 | 2 | `**` |
| 5 | 2 | 1 | `*` |

`line` starts empty on every row because it is declared inside the outer loop. A diamond uses the same distance idea; the only extra piece is the leading spaces.

### Worked Example 2: A Marked Staircase

**Restate the task.** Return a staircase whose row `r` has `r` cells. The last cell of each row is `*` and every cell before it is `.`.

**Inputs and output.** `rows` (a whole number, 0 or more) in; an array of lines out. With 0 rows the answer is an empty array.

**Solve it by hand first.** For 4 rows:

| Row | Cells | Which cell is `*`? | Line |
|---|---|---|---|
| 1 | 1 | the 1st | `*` |
| 2 | 2 | the 2nd | `.*` |
| 3 | 3 | the 3rd | `..*` |
| 4 | 4 | the 4th | `...*` |

The *count* rule is the staircase's: row `r` has `r` cells. The *cell* rule is a test: the cell at `column` is a star when `column === row`, and a dot otherwise. This shape uses both kinds of rule.

**Plan in pseudocode.**

```text
for each row from 1 to rows:
    line = empty text
    for each column from 1 to row:
        if column equals row: add '*' else: add '.'
    add line to lines
return lines
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function markedStaircase(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      line = line + (column === row ? '*' : '.');
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(markedStaircase(4), ['*', '.*', '..*', '...*']);
assert.deepEqual(markedStaircase(1), ['*']);
assert.deepEqual(markedStaircase(0), []);
console.log('markedStaircase works');
```

```output
markedStaircase works
```

**Trace of `markedStaircase(3)`.**

| `row` | `column` | `column === row`? | Added | `line` |
|---|---|---|---|---|
| 1 | 1 | yes | `*` | `*` |
| 2 | 1 | no | `.` | `.` |
| 2 | 2 | yes | `*` | `.*` |
| 3 | 1 | no | `.` | `.` |
| 3 | 2 | no | `.` | `..` |
| 3 | 3 | yes | `*` | `..*` |

The inner loop stops at `row`, so a star can only appear in the last position, and no line ends with a dot that should be a space.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C and G.
2. **Do the problems in order.** Problems 01 to 10 teach one idea each; later problems reuse earlier ones.
3. **For every problem:**
   - Read the description and the example. **Fill in a table** (row, spaces, symbols) and find the formulas *before* you type a loop.
   - Copy the starter code into a new file, add `const assert = require('node:assert/strict');`, and write one `assert.deepEqual(...)` per example.
   - When a test fails, find the **first wrong line**: print `JSON.stringify(yourResult)` and compare it with the expected array, line by line.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. The third hint gives the idea but never the finished code.
   - After a passing version (or an honest attempt) open the solution and compare it with yours.
4. **Tick the Practice status boxes** as you go.
5. **Problem 06** is about printing as well as returning. **Problem 17** hands you code with a bug: run it, find the first wrong line, and fix it.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Row of Stars | Beginner | one loop builds one line |
| 2 | Rectangle of Stars | Beginner | nested loops; a fresh line per row |
| 3 | Right Triangle | Beginner | count rule: `row` symbols |
| 4 | Inverted Right Triangle | Beginner | a count that shrinks: `rows - row + 1` |
| 5 | Right-Aligned Triangle | Beginner | leading spaces, then symbols |
| 6 | Print and Return | Beginner | printing and returning are different |
| 7 | Number Triangle | Beginner | numbers from the column counter |
| 8 | Row-Number Triangle | Beginner | content taken from the row counter |
| 9 | Letter Triangle | Beginner | letters from a string by position |
| 10 | Checkerboard | Beginner | a cell rule with `%` |
| 11 | Pyramid | Beginner | spaces and symbols, two inner loops |
| 12 | Inverted Pyramid | Beginner | reversing both formulas |
| 13 | Letter H | Beginner | a cell rule with a middle row |
| 14 | Inverted Number Triangle | Beginner | shrinking rows of numbers |
| 15 | Floyd's Triangle | Beginner | a counter that never resets |
| 16 | Binary Triangle | Beginner | alternating symbols by parity |
| 17 | Fix the Leaning Pyramid | Beginner | finding a wrong formula from its output |
| 18 | Stars in a Pyramid | Beginner | counting a pattern's symbols without drawing it |
| 19 | Diagonal Numbers | Beginner | a position rule plus a content rule |
| 20 | Letter Rows | Beginner | a letter chosen by the row |
| 21 | Diamond | Basic | pyramid, then a mirror |
| 22 | Framed Box | Basic | a border cell rule with two symbols |
| 23 | Hollow Right Triangle | Basic | a cell rule inside a triangle |
| 24 | X Shape | Basic | two diagonals with `row` and `column` |
| 25 | Plus Sign | Basic | middle row and middle column |
| 26 | Palindrome Number Pyramid | Basic | counting up, then back down |
| 27 | Letters That Wrap Around | Basic | a running counter with `%` |
| 28 | Hourglass | Basic | inverted pyramid, then pyramid |
| 29 | Word Staircase | Basic | a pattern driven by a string |
| 30 | Snake Numbers | Basic | direction chosen by the row's parity |
| 31 | Hollow Pyramid | Intermediate | edges, gap and a full last row |
| 32 | Hollow Diamond | Intermediate | a hollow row helper and a mirror |
| 33 | Butterfly | Intermediate | symbols, a shrinking gap, symbols |
| 34 | Pascal Pyramid | Intermediate | Pascal's rows aligned in fixed-width cells |
| 35 | Pascal Row in Place | Intermediate | one array updated from the right |
| 36 | Concentric Squares | Intermediate | one formula: distance to the nearest edge |
| 37 | Star Wave | Intermediate | a position in a repeating cycle |
| 38 | First Wrong Row | Intermediate | comparing two patterns line by line |
| 39 | Center the Lines | Intermediate | measuring the widest line, then padding |
| 40 | Side by Side | Intermediate | joining two patterns line by line |
| 41 | Zigzag Text | Medium | a row index that bounces |
| 42 | Calendar Month | Medium | weeks of 7 cells, aligned |
| 43 | Vertical Histogram | Medium | a level that counts down, a cell test |
| 44 | Pascal Parity | Medium | Pascal's rule modulo 2 |
| 45 | Boxed Text | Medium | measure first, then draw |
| 46 | Is It a Pyramid | Medium | checking a picture against its rule |
| 47 | Tallest Triangle | Medium | row sizes used backwards from a budget |
| 48 | Letter Diamond | Medium | a diamond whose rows hold letters and a gap |
| 49 | Count the Diamond | Medium | counting symbols with a formula, not by drawing |
| 50 | Shape Gallery | Medium | choosing a builder by name |

## Problems

### Problem 01: Row of Stars

- **Difficulty:** Beginner
- **Concepts:** a loop that builds a string, adding to a text, `return`
- **Problem description:** A pattern is a list of lines, and a line is a string. The smallest pattern job is to build **one** line: `count` stars side by side. Start with an empty text, add one `*` on every pass of a loop, and return the text. (The method `'*'.repeat(count)` gives the same answer, but this problem practises the loop that every later problem uses inside its outer loop.)
- **Input:** `count`, a whole number: how many stars.
- **Output:** a string with exactly `count` stars, or `''` (empty text) when `count` is 0.
- **Constraints:** `0 <= count <= 100`.
- **Example:**

  ```text
  Input:  starRow(5)
  Output: '*****'
  Input:  starRow(1)
  Output: '*'
  Input:  starRow(0)
  Output: ''
  ```

- **Explanation:** For `5` the loop runs five times and each pass adds one star, so the text grows `'*'`, `'**'`, ... up to `'*****'`. For `0` the loop never runs, so the text stays empty.
- **Hints:**
  - **Hint 1:** You need a variable that holds the line so far, and a loop that runs `count` times.
  - **Hint 2:** Start the variable as `''`. Inside the loop, replace it with itself plus one star.
  - **Hint 3:** `line = ''`, then `for star from 1 to count: line = line + '*'`, then return `line`.
- **Starter code:**

  ```js
  function starRow(count) {
    // TODO: build a text of `count` stars with a loop and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Rectangle of Stars

- **Difficulty:** Beginner
- **Concepts:** nested loops, a fresh line for every row, `push`, returning an array
- **Problem description:** Return a solid rectangle of stars as an **array of lines**: `rows` lines, each with `columns` stars. The outer loop makes the lines. The inner loop is Problem 01's loop: it builds one line. The line belongs to one row, so create it **inside** the outer loop, before the inner loop, so every row starts empty.
- **Input:** `rows` and `columns`, two whole numbers.
- **Output:** an array of `rows` strings, each with `columns` stars.
- **Constraints:** `0 <= rows <= 30` and `0 <= columns <= 30`. With `columns` equal to 0 every line is the empty text.
- **Example:**

  ```text
  Input:  starRectangle(2, 3)
  Output: ['***', '***']
  Drawn:
  ***
  ***
  Input:  starRectangle(3, 1)
  Output: ['*', '*', '*']
  Input:  starRectangle(0, 4)
  Output: []
  ```

- **Explanation:** For `(2, 3)` the outer loop runs twice. Each time the inner loop adds three stars to a new empty line, and the finished line is pushed. With 0 rows the outer loop never runs, so the array stays empty.
- **Hints:**
  - **Hint 1:** What does the outer loop count, and what does the inner loop count? Test with a rectangle, not a square.
  - **Hint 2:** Declare `const lines = [];` before both loops and `let line = '';` as the first statement of the outer body.
  - **Hint 3:** `for row 1..rows: line = ''; for column 1..columns: line = line + '*'; push line`. Return `lines`.
- **Starter code:**

  ```js
  function starRectangle(rows, columns) {
    // TODO: build `rows` lines of `columns` stars each and return them as an array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Right Triangle

- **Difficulty:** Beginner
- **Concepts:** the count rule, an inner loop whose limit depends on the outer counter
- **Problem description:** Return a right triangle of stars whose row `r` has exactly `r` stars, so each line is one star longer than the line above. Write the table "row, stars" for 4 rows before you code: the count equals the row number, which means the inner loop must run `row` times.
- **Input:** `rows`, a whole number: how many lines.
- **Output:** an array of `rows` lines.
- **Constraints:** `0 <= rows <= 30`.
- **Example:**

  ```text
  Input:  rightTriangle(3)
  Output: ['*', '**', '***']
  Drawn:
  *
  **
  ***
  Input:  rightTriangle(1)
  Output: ['*']
  Input:  rightTriangle(0)
  Output: []
  ```

- **Explanation:** Row 1 has one star, row 2 has two and row 3 has three. The inner loop's limit is the outer counter itself, so the inner body runs 1, then 2, then 3 times.
- **Hints:**
  - **Hint 1:** Write down how many stars each row has for `rows` equal to 4. What do you notice?
  - **Hint 2:** The inner loop can use the outer counter as its limit.
  - **Hint 3:** `for row 1..rows: line = ''; for column 1..row: line = line + '*'; push line`.
- **Starter code:**

  ```js
  function rightTriangle(rows) {
    // TODO: row r has r stars
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Inverted Right Triangle

- **Difficulty:** Beginner
- **Concepts:** a count that shrinks, finding a formula from a table
- **Problem description:** Return the triangle upside down: the first line has `rows` stars and each following line has one star fewer, down to a single star. Fill in the table first. For 4 rows the counts are 4, 3, 2, 1. Use the difference method from the lesson: the count goes **down** by 1 per row, so the formula starts with `-row`; make row 1 come out right.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines.
- **Constraints:** `0 <= rows <= 30`.
- **Example:**

  ```text
  Input:  invertedTriangle(4)
  Output: ['****', '***', '**', '*']
  Drawn:
  ****
  ***
  **
  *
  Input:  invertedTriangle(1)
  Output: ['*']
  Input:  invertedTriangle(0)
  Output: []
  ```

- **Explanation:** For 4 rows, row 1 has `4 - 1 + 1 = 4` stars and row 4 has `4 - 4 + 1 = 1` star. Checking the last row proves the formula does not stop one short.
- **Hints:**
  - **Hint 1:** What is the star count on row 1? On the last row? How much does it change per row?
  - **Hint 2:** The formula is `rows - row + 1`. Check it on row 1 and on the last row.
  - **Hint 3:** `for row 1..rows: line = ''; for column 1..(rows - row + 1): add '*'; push line`.
- **Starter code:**

  ```js
  function invertedTriangle(rows) {
    // TODO: row r has (rows - r + 1) stars
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Right-Aligned Triangle

- **Difficulty:** Beginner
- **Concepts:** leading spaces, two inner loops in a row, no trailing spaces
- **Problem description:** Return a triangle that leans on the right edge, so the stars line up on the right: row `r` is `rows - r` spaces followed by `r` stars. A line now has **two pieces**, so it needs two inner loops one after the other: first the spaces, then the stars. Every line has the same length, `rows`, and no line ends with a space.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines.
- **Constraints:** `0 <= rows <= 30`.
- **Example:**

  ```text
  Input:  rightAlignedTriangle(3)
  Output: ['  *', ' **', '***']
  Drawn:
    *
   **
  ***
  Input:  rightAlignedTriangle(1)
  Output: ['*']
  ```

- **Explanation:** For 3 rows, the spaces are 2, 1, 0 and the stars are 1, 2, 3. Row 1 is two spaces and one star, row 3 has no spaces at all.
- **Hints:**
  - **Hint 1:** Table: row, spaces, stars, for 4 rows. Spaces go down by 1, stars go up by 1.
  - **Hint 2:** The spaces are `rows - row` and the stars are `row`. Add the spaces to the line first.
  - **Hint 3:** `for row 1..rows: line = ''; for space 1..(rows - row): add ' '; for star 1..row: add '*'; push line`.
- **Starter code:**

  ```js
  function rightAlignedTriangle(rows) {
    // TODO: row r is (rows - r) spaces, then r stars
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Print and Return

- **Difficulty:** Beginner
- **Concepts:** `console.log` versus `return`, a function that does two jobs
- **Problem description:** Sometimes a program must **show** a pattern and also **keep** it. Write `printStaircase(rows)` so that it prints every line of a staircase of `#` with `console.log` (one call per line) **and** returns the same lines as an array. Printing is something the function does on the screen; the returned array is what the caller receives. Tests can check only the second, which is why the rest of this topic returns.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines, where line `r` has `r` hash characters. The same lines are printed, one per `console.log` call.
- **Constraints:** `0 <= rows <= 20`.
- **Example:**

  ```text
  Input:  printStaircase(2)
  Output: ['#', '##']
  Drawn:
  #
  ##
  Input:  printStaircase(0)
  Output: []
  ```

- **Explanation:** For `2` the function builds `'#'`, prints and stores it, then builds `'##'`, prints and stores it, and returns the array. The Drawn picture is also what appears on the screen. With 0 rows nothing is printed.
- **Hints:**
  - **Hint 1:** Each row needs two actions: show it and store it. Do both after the inner loop has built the line.
  - **Hint 2:** `console.log(line);` prints the text. `lines.push(line);` stores it.
  - **Hint 3:** `for row 1..rows: build line with an inner loop; console.log(line); lines.push(line)`. After the loop, return `lines`.
- **Starter code:**

  ```js
  function printStaircase(rows) {
    // TODO: print each line with console.log AND return all the lines in an array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Number Triangle

- **Difficulty:** Beginner
- **Concepts:** the inner counter as the content, separators between numbers
- **Problem description:** Return a triangle of numbers where row `r` holds the numbers 1 up to `r`, separated by single spaces. So far the loop counters only decided *how many* symbols to write; here the inner counter is also **what** is written. There is a space *between* numbers, never before the first or after the last, because a line must not end with a space.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines of numbers separated by one space.
- **Constraints:** `0 <= rows <= 20`.
- **Example:**

  ```text
  Input:  numberTriangle(3)
  Output: ['1', '1 2', '1 2 3']
  Drawn:
  1
  1 2
  1 2 3
  Input:  numberTriangle(1)
  Output: ['1']
  Input:  numberTriangle(0)
  Output: []
  ```

- **Explanation:** Row 2 is the numbers 1 and 2 with one space between them. Row 3 has two spaces in all, between its three numbers. Row 1 has no space at all.
- **Hints:**
  - **Hint 1:** The inner loop still runs `row` times. What value does the inner counter have on each pass?
  - **Hint 2:** Add the counter to the line. Before every number except the first, add a space first (when `column > 1`).
  - **Hint 3:** `for column 1..row: if column > 1: add ' '; add column to the line`.
- **Starter code:**

  ```js
  function numberTriangle(rows) {
    // TODO: row r is the numbers 1 to r separated by single spaces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Row-Number Triangle

- **Difficulty:** Beginner
- **Concepts:** content taken from the **outer** counter, a digit repeated
- **Problem description:** Return a triangle where row `r` is the digit `r` written `r` times, with no spaces between: `1`, `22`, `333`, and so on. Compare this with Problem 07. There the **inner** counter gave the value; here the value comes from the **row**, and the inner loop only repeats it. Knowing which counter supplies the content is the heart of number patterns.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines.
- **Constraints:** `0 <= rows <= 9` (so the row number is a single digit).
- **Example:**

  ```text
  Input:  rowNumberTriangle(4)
  Output: ['1', '22', '333', '4444']
  Drawn:
  1
  22
  333
  4444
  Input:  rowNumberTriangle(1)
  Output: ['1']
  ```

- **Explanation:** Row 3 is the digit 3 three times. The number of digits is the row number, and so is the digit itself.
- **Hints:**
  - **Hint 1:** How many digits are on row 3? Which digit?
  - **Hint 2:** The inner loop runs `row` times, and on every pass it adds the *row* (not the column) to the line.
  - **Hint 3:** `for column 1..row: line = line + row`.
- **Starter code:**

  ```js
  function rowNumberTriangle(rows) {
    // TODO: row r is the digit r repeated r times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Letter Triangle

- **Difficulty:** Beginner
- **Concepts:** letters from a string by index, position versus counter
- **Problem description:** Return a triangle where row `r` holds the first `r` letters of the alphabet: `A`, `AB`, `ABC`, and so on. The program has no "letter counter", but a string can be read by position: `ALPHABET[0]` is `'A'`, `ALPHABET[1]` is `'B'`. Positions start at 0 and columns start at 1, so the letter for a column is `ALPHABET[column - 1]`.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines of capital letters, with no spaces.
- **Constraints:** `0 <= rows <= 26`.
- **Example:**

  ```text
  Input:  letterTriangle(3)
  Output: ['A', 'AB', 'ABC']
  Drawn:
  A
  AB
  ABC
  Input:  letterTriangle(1)
  Output: ['A']
  ```

- **Explanation:** On row 3 the columns are 1, 2 and 3, so the letters are the ones at positions 0, 1 and 2: `A`, `B` and `C`.
- **Hints:**
  - **Hint 1:** Which position in the string belongs to column 1? To column 3?
  - **Hint 2:** The position is `column - 1`. Add `ALPHABET[column - 1]` to the line.
  - **Hint 3:** Same shape as Problem 03; the inner body adds a letter instead of a star.
- **Starter code:**

  ```js
  const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';

  function letterTriangle(rows) {
    // TODO: row r is the first r letters of ALPHABET
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Checkerboard

- **Difficulty:** Beginner
- **Concepts:** a cell rule, `%`, visiting every column
- **Problem description:** Return a checkerboard of `rows` lines and `columns` columns, numbering rows and columns from 1. A cell is `#` when `row + column` is **even** and `.` when it is odd, so the symbols alternate along every row and column. This is a **cell rule**: the inner loop visits every column and an `if` decides each cell. The dot is a visible background, so no line ends with a space.
- **Input:** `rows` and `columns`, two whole numbers.
- **Output:** an array of `rows` lines, each `columns` characters long.
- **Constraints:** `0 <= rows <= 20` and `0 <= columns <= 20`.
- **Example:**

  ```text
  Input:  checkerboard(2, 3)
  Output: ['#.#', '.#.']
  Drawn:
  #.#
  .#.
  Input:  checkerboard(3, 2)
  Output: ['#.', '.#', '#.']
  Input:  checkerboard(0, 5)
  Output: []
  ```

- **Explanation:** In row 1 the sums are 2, 3, 4: even, odd, even, so `#.#`. In row 2 the sums are 3, 4, 5: odd, even, odd, so `.#.`. The rows alternate because the sum starts one higher.
- **Hints:**
  - **Hint 1:** Does the number of `#` per row follow a formula, or is it easier to ask a question about each cell?
  - **Hint 2:** A number is even when `number % 2 === 0`. The number to test is `row + column`.
  - **Hint 3:** `for row 1..rows: line = ''; for column 1..columns: if (row + column) % 2 === 0 add '#' else add '.'; push line`.
- **Starter code:**

  ```js
  function checkerboard(rows, columns) {
    // TODO: cell (row, column) is '#' when row + column is even, otherwise '.'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Pyramid

- **Difficulty:** Beginner
- **Concepts:** the difference method, spaces then symbols, centring
- **Problem description:** Return a centred pyramid of stars with `rows` lines. Line 1 has one star; each following line has two more stars and starts one space further left. Fill the table for 4 rows (row, spaces, stars) and find both formulas with the difference method before you code. Build each line from two pieces, spaces first, then stars. No line ends with a space.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines. The last line has `2 * rows - 1` stars and no leading spaces.
- **Constraints:** `0 <= rows <= 30`.
- **Example:**

  ```text
  Input:  pyramid(3)
  Output: ['  *', ' ***', '*****']
  Drawn:
    *
   ***
  *****
  Input:  pyramid(1)
  Output: ['*']
  Input:  pyramid(0)
  Output: []
  ```

- **Explanation:** For 3 rows the stars are 1, 3, 5 and the spaces are 2, 1, 0. Row 1 is two spaces and one star, row 3 is five stars and no spaces.
- **Hints:**
  - **Hint 1:** Stars: 1, 3, 5, 7 goes up by 2 each row. Spaces: 3, 2, 1, 0 goes down by 1.
  - **Hint 2:** Stars are `2 * row - 1`. Spaces are `rows - row`. Check both on the last row.
  - **Hint 3:** `for row 1..rows: line = ''; for space 1..(rows - row): add ' '; for star 1..(2 * row - 1): add '*'; push line`.
- **Starter code:**

  ```js
  function pyramid(rows) {
    // TODO: row r is (rows - r) spaces, then (2 * r - 1) stars
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Inverted Pyramid

- **Difficulty:** Beginner
- **Concepts:** reversing the formulas, leading spaces that grow
- **Problem description:** Return the pyramid upside down: the widest line comes first and the single star comes last, still centred. For 4 rows the stars per row are 7, 5, 3, 1 and the spaces are 0, 1, 2, 3. Use the difference method on both columns, and check the formulas on row 1 and on the last row. (Another way to see it: row `r` of the inverted pyramid has the same stars as row `rows - r + 1` of the ordinary pyramid.)
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines, no trailing spaces.
- **Constraints:** `0 <= rows <= 30`.
- **Example:**

  ```text
  Input:  invertedPyramid(3)
  Output: ['*****', ' ***', '  *']
  Drawn:
  *****
   ***
    *
  Input:  invertedPyramid(1)
  Output: ['*']
  Input:  invertedPyramid(0)
  Output: []
  ```

- **Explanation:** For 3 rows the stars are 5, 3, 1 and the spaces are 0, 1, 2. The last row is two spaces and one star.
- **Hints:**
  - **Hint 1:** The spaces grow by 1 per row and start at 0. The stars shrink by 2 per row and end at 1.
  - **Hint 2:** Spaces: `row - 1`. Stars: `2 * (rows - row) + 1`. Check row 1: `2 * (rows - 1) + 1` is the widest line, `2 * rows - 1`.
  - **Hint 3:** Same two inner loops as Problem 11, with the new limits.
- **Starter code:**

  ```js
  function invertedPyramid(rows) {
    // TODO: row r is (r - 1) spaces, then 2 * (rows - r) + 1 stars
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Letter H

- **Difficulty:** Beginner
- **Concepts:** a cell rule with three conditions, the middle row
- **Problem description:** Draw the capital letter H in a square of `size` rows and `size` columns, where `size` is odd. The two vertical bars are the first and the last column. The crossbar is the **middle row**, row `(size + 1) / 2`. A cell is a star in the first column, the last column or the middle row, and a space otherwise. The last cell of every line is a star, so no line ends with a space.
- **Input:** `size`, an odd whole number.
- **Output:** an array of `size` lines of `size` characters each.
- **Constraints:** `size` is odd and `1 <= size <= 21`.
- **Example:**

  ```text
  Input:  letterH(5)
  Output: ['*   *', '*   *', '*****', '*   *', '*   *']
  Drawn:
  *   *
  *   *
  *****
  *   *
  *   *
  Input:  letterH(3)
  Output: ['* *', '***', '* *']
  Input:  letterH(1)
  Output: ['*']
  ```

- **Explanation:** For 5 the middle row is `(5 + 1) / 2 = 3`. Rows 1, 2, 4 and 5 are stars at columns 1 and 5 with spaces between. Row 3 is all stars. For 1 the only row is also the middle row.
- **Hints:**
  - **Hint 1:** For every cell, ask three yes/no questions. If any answer is yes, the cell is a star.
  - **Hint 2:** Compute `const middle = (size + 1) / 2;` once, before the loops. The questions are `column === 1`, `column === size` and `row === middle`.
  - **Hint 3:** `if (column === 1 || column === size || row === middle) add '*' else add ' '`.
- **Starter code:**

  ```js
  function letterH(size) {
    // TODO: a cell is '*' in the first column, the last column or the middle row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Inverted Number Triangle

- **Difficulty:** Beginner
- **Concepts:** shrinking rows of numbers, the inner counter as content
- **Problem description:** Return a triangle of numbers that starts wide and gets narrower: row 1 holds the numbers 1 up to `rows`, row 2 holds 1 up to `rows - 1`, and so on down to a single `1`. Numbers are separated by single spaces. Combine Problem 04 (a count that shrinks) with Problem 07 (numbers taken from the inner counter, spaces only between numbers).
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines.
- **Constraints:** `0 <= rows <= 20`.
- **Example:**

  ```text
  Input:  invertedNumberTriangle(4)
  Output: ['1 2 3 4', '1 2 3', '1 2', '1']
  Drawn:
  1 2 3 4
  1 2 3
  1 2
  1
  Input:  invertedNumberTriangle(1)
  Output: ['1']
  Input:  invertedNumberTriangle(0)
  Output: []
  ```

- **Explanation:** Row 1 has `4 - 1 + 1 = 4` numbers, row 2 has 3, row 3 has 2 and row 4 has 1. Each row starts counting at 1 again.
- **Hints:**
  - **Hint 1:** How many numbers does row `r` have? Look at the table for 4 rows.
  - **Hint 2:** The inner loop runs `rows - row + 1` times, and its counter is the number to write.
  - **Hint 3:** `for column 1..(rows - row + 1): if column > 1 add ' '; add column`.
- **Starter code:**

  ```js
  function invertedNumberTriangle(rows) {
    // TODO: row r holds the numbers 1 to (rows - r + 1), separated by spaces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Floyd's Triangle

- **Difficulty:** Beginner
- **Concepts:** a counter that is **not** reset, where a variable is declared
- **Problem description:** Floyd's triangle writes the whole numbers 1, 2, 3, ... in order, with one number on the first row, two on the second, three on the third, and so on. The number does not start again at 1 on each row, so it cannot come from the inner counter. It needs its own variable that lives across the whole picture: create it **before the outer loop**, write it into the line, and add 1 to it after each use. Numbers are separated by single spaces.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines.
- **Constraints:** `0 <= rows <= 20`.
- **Example:**

  ```text
  Input:  floydsTriangle(4)
  Output: ['1', '2 3', '4 5 6', '7 8 9 10']
  Drawn:
  1
  2 3
  4 5 6
  7 8 9 10
  Input:  floydsTriangle(1)
  Output: ['1']
  Input:  floydsTriangle(0)
  Output: []
  ```

- **Explanation:** Row 1 uses the number 1. Row 2 continues with 2 and 3. Row 3 continues with 4, 5 and 6. Row 4 ends with 10, which is the 10th number written (1 + 2 + 3 + 4).
- **Hints:**
  - **Hint 1:** What would go wrong if the number came from the inner loop counter?
  - **Hint 2:** Declare `let next = 1;` before the outer loop. The line gets `next`, then `next` goes up by 1.
  - **Hint 3:** `next = 1; for row 1..rows: line = ''; for column 1..row: if column > 1 add ' '; add next; next = next + 1; push line`.
- **Starter code:**

  ```js
  function floydsTriangle(rows) {
    // TODO: write 1, 2, 3, ... in order, 1 number on row 1, 2 numbers on row 2, ...
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Binary Triangle

- **Difficulty:** Beginner
- **Concepts:** alternating symbols, a parity test inside a triangle
- **Problem description:** Return a triangle of the digits 0 and 1 that alternate along each row and down each column. Row `r` has `r` digits. The digit in a cell is `1` when `row + column` is even and `0` when it is odd. This joins two earlier ideas: the count rule of Problem 03 (how many cells) and the parity test of Problem 10 (which symbol). The digits have no spaces between them.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines of 0s and 1s.
- **Constraints:** `0 <= rows <= 20`.
- **Example:**

  ```text
  Input:  binaryTriangle(4)
  Output: ['1', '01', '101', '0101']
  Drawn:
  1
  01
  101
  0101
  Input:  binaryTriangle(1)
  Output: ['1']
  Input:  binaryTriangle(0)
  Output: []
  ```

- **Explanation:** Row 2: columns 1 and 2 give sums 3 and 4, so the digits are `0` and `1`. Row 3: sums 4, 5, 6, so `1`, `0`, `1`. The last digit of every row is `1`, because its sum is `row + row`, which is always even.
- **Hints:**
  - **Hint 1:** How many cells does row `r` have? Which test decides the digit of one cell?
  - **Hint 2:** The inner loop runs `row` times. A digit is `1` when `(row + column) % 2 === 0`.
  - **Hint 3:** `for column 1..row: if (row + column) % 2 === 0 add '1' else add '0'`.
- **Starter code:**

  ```js
  function binaryTriangle(rows) {
    // TODO: row r has r digits; a digit is 1 when row + column is even, otherwise 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Fix the Leaning Pyramid

- **Difficulty:** Beginner
- **Concepts:** finding a wrong formula from the output, the first wrong line
- **Problem description:** A student wrote `centredPyramid` to draw a centred pyramid, but the picture leans to the right. The code below is the student's. Run it for 3 rows, compare the result with the expected pyramid **line by line**, and find the first wrong line. Then decide which formula in the code is wrong, and fix it. Only one expression needs to change.
- **Input:** `rows`, a whole number.
- **Output:** the correct centred pyramid as an array of `rows` lines.
- **Constraints:** `0 <= rows <= 30`.
- **Example:**

  ```text
  Input:  centredPyramid(3)
  Output: ['  *', ' ***', '*****']
  Drawn:
    *
   ***
  *****
  Input:  centredPyramid(1)
  Output: ['*']
  Input:  centredPyramid(0)
  Output: []
  ```

- **Explanation:** The student's code returns `[' *', '  ***', '   *****']` for 3 rows: the first line has 1 space instead of 2. It uses the row number as the space count, so the spaces grow from line to line, while a centred pyramid needs them to shrink.
- **Hints:**
  - **Hint 1:** Compare the first line of the buggy output with the expected one. How many spaces does each have, and for which row?
  - **Hint 2:** The spaces should be 2, 1, 0 for 3 rows. The code produces 1, 2, 3. Which expression in the code is responsible?
  - **Hint 3:** Replace the limit of the space loop with `rows - row`.
- **Starter code:**

  ```js
  function centredPyramid(rows) {
    // TODO: this pyramid leans to the right; find the wrong formula and fix it
    const lines = [];
    for (let row = 1; row <= rows; row++) {
      let line = '';
      for (let space = 1; space <= row; space++) {
        line = line + ' ';
      }
      for (let star = 1; star <= 2 * row - 1; star++) {
        line = line + '*';
      }
      lines.push(line);
    }
    return lines;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Stars in a Pyramid

- **Difficulty:** Beginner
- **Concepts:** counting symbols without drawing, an accumulator, spotting `n * n`
- **Problem description:** How many stars are in a pyramid of `rows` lines? Write `pyramidStarCount(rows)` so that it returns that number **without building any text**: use loops and a counter, adding 1 for each star. **Predict first:** write down the number of stars for 1, 2, 3, 4 and 5 rows (rows have 1, 3, 5, ... stars), look at the totals, and guess the pattern. Then run your code and see whether the guess holds.
- **Input:** `rows`, a whole number.
- **Output:** the number of stars, as a number.
- **Constraints:** `0 <= rows <= 1000`.
- **Example:**

  ```text
  Input:  pyramidStarCount(3)
  Output: 9
  Input:  pyramidStarCount(1)
  Output: 1
  Input:  pyramidStarCount(0)
  Output: 0
  Input:  pyramidStarCount(10)
  Output: 100
  ```

- **Explanation:** For 3 rows the lines have 1, 3 and 5 stars, and 1 + 3 + 5 = 9. For 10 rows the total is 100. The totals for 1 to 5 rows are 1, 4, 9, 16, 25, the square numbers.
- **Hints:**
  - **Hint 1:** The same loops that would draw the pyramid can count its stars. What would you do instead of adding a star to a text?
  - **Hint 2:** Keep `let stars = 0;` before the loops, and add 1 on every pass of the inner loop that draws a star.
  - **Hint 3:** `for row 1..rows: for star 1..(2 * row - 1): stars = stars + 1`. Return `stars`.
- **Starter code:**

  ```js
  function pyramidStarCount(rows) {
    // TODO: count the stars of a pyramid with `rows` lines, without building text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Diagonal Numbers

- **Difficulty:** Beginner
- **Concepts:** a position rule together with a content rule
- **Problem description:** Return a diagonal of digits running from the top-left to the bottom-right: row `r` has `r - 1` spaces and then the single digit `r`. So the shape needs two rules at once. The **position** rule says how many spaces come first. The **content** rule says what is written: the row number. The digit is the last thing on the line, so the line has no trailing space.
- **Input:** `size`, a whole number: how many rows.
- **Output:** an array of `size` lines.
- **Constraints:** `0 <= size <= 9` (so the row number is one digit).
- **Example:**

  ```text
  Input:  diagonalNumbers(3)
  Output: ['1', ' 2', '  3']
  Drawn:
  1
   2
    3
  Input:  diagonalNumbers(1)
  Output: ['1']
  Input:  diagonalNumbers(0)
  Output: []
  ```

- **Explanation:** Row 1 has no spaces before its digit, row 2 has one, row 3 has two. Each line ends right after its digit.
- **Hints:**
  - **Hint 1:** Table: row, spaces, content. How many spaces on row 4?
  - **Hint 2:** The space loop runs `row - 1` times. After it, add the row number once. No second loop is needed for the digit.
  - **Hint 3:** `for row 1..size: line = ''; for space 1..(row - 1): add ' '; add row; push line`.
- **Starter code:**

  ```js
  function diagonalNumbers(size) {
    // TODO: row r is (r - 1) spaces followed by the digit r
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Letter Rows

- **Difficulty:** Beginner
- **Concepts:** a letter chosen by the row, one letter repeated
- **Problem description:** Return a triangle where row `r` is the `r`-th letter of the alphabet written `r` times: `A`, `BB`, `CCC`, and so on. Compare this with Problem 09 (a letter for each **column**, different letters on one line) and Problem 08 (a digit from the **row**). Here the letter comes from the row, so find it **once per row**, before the inner loop, instead of once per cell.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines of capital letters.
- **Constraints:** `0 <= rows <= 26`.
- **Example:**

  ```text
  Input:  letterRows(3)
  Output: ['A', 'BB', 'CCC']
  Drawn:
  A
  BB
  CCC
  Input:  letterRows(1)
  Output: ['A']
  Input:  letterRows(0)
  Output: []
  ```

- **Explanation:** Row 2 is the 2nd letter, `B`, twice. Row 3 is the 3rd letter, `C`, three times. The letter for row `r` sits at position `r - 1` in the alphabet string.
- **Hints:**
  - **Hint 1:** Which counter decides the letter: the row or the column?
  - **Hint 2:** At the top of the outer body, write `const letter = ALPHABET[row - 1];`. The inner loop then repeats `letter`.
  - **Hint 3:** `for row 1..rows: letter = ALPHABET[row - 1]; line = ''; for column 1..row: add letter; push line`.
- **Starter code:**

  ```js
  const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';

  function letterRows(rows) {
    // TODO: row r is the r-th letter repeated r times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Diamond

- **Difficulty:** Basic
- **Concepts:** a helper that builds one row, a mirror, the widest row printed once
- **Problem description:** Return a diamond whose widest line is line `size`. The top half is the pyramid of Problem 11 with `size` rows. The bottom half is the same lines in reverse order, **starting one row below the widest**, so the widest line appears once: `2 * size - 1` lines in all. Build one line in a helper function and call it from both halves.
- **Input:** `size`, a whole number: the number of the widest row, also the number of rows in the top half.
- **Output:** an array of `2 * size - 1` lines, or `[]` for 0, with no trailing spaces.
- **Constraints:** `0 <= size <= 20`.
- **Example:**

  ```text
  Input:  diamond(3)
  Output: ['  *', ' ***', '*****', ' ***', '  *']
  Drawn:
    *
   ***
  *****
   ***
    *
  Input:  diamond(2)
  Output: [' *', '***', ' *']
  Input:  diamond(1)
  Output: ['*']
  Input:  diamond(0)
  Output: []
  ```

- **Explanation:** For `size` 3 the rows used are 1, 2, 3, then 2, 1. Row 3 (five stars) is used once. A diamond of size 1 is a single star.
- **Hints:**
  - **Hint 1:** The diamond is a pyramid followed by part of an upside-down pyramid. How many lines does the second part have?
  - **Hint 2:** A helper `diamondRow(size, row)` returns `size - row` spaces followed by `2 * row - 1` stars. The second loop counts **down** from `size - 1` to 1.
  - **Hint 3:** `for row 1..size: push diamondRow(size, row)`, then `for row size-1 down to 1: push diamondRow(size, row)`.
- **Starter code:**

  ```js
  function diamond(size) {
    // TODO: pyramid rows 1..size, then rows size - 1 down to 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Framed Box

- **Difficulty:** Basic
- **Concepts:** a cell rule for the border, symbols passed as parameters
- **Problem description:** Return a rectangle drawn with one symbol on its border and another symbol inside, both chosen by the caller. A cell is on the border when it is in the first or last row, or in the first or last column. Every other cell is inside. The border symbol is always the last character of a line, so no line ends with a space, even when the inside symbol is a space.
- **Input:** `rows`, `columns` (whole numbers) and `border`, `fill` (each a string of one character).
- **Output:** an array of `rows` lines, each `columns` characters long.
- **Constraints:** `1 <= rows <= 20` and `1 <= columns <= 20`.
- **Example:**

  ```text
  Input:  framedBox(3, 4, '#', '.')
  Output: ['####', '#..#', '####']
  Drawn:
  ####
  #..#
  ####
  Input:  framedBox(3, 5, '*', ' ')
  Output: ['*****', '*   *', '*****']
  Input:  framedBox(4, 2, 'o', 'x')
  Output: ['oo', 'oo', 'oo', 'oo']
  ```

- **Explanation:** For `(3, 4)` the first and last rows are all border. Row 2 has a border cell at columns 1 and 4 and fill between them. When there are only 2 columns, every cell is in the first or last column, so no fill is left.
- **Hints:**
  - **Hint 1:** For each cell, one yes/no question decides between `border` and `fill`.
  - **Hint 2:** The question has four parts joined by `||`: `row === 1`, `row === rows`, `column === 1`, `column === columns`.
  - **Hint 3:** `if on border: add border else add fill`.
- **Starter code:**

  ```js
  function framedBox(rows, columns, border, fill) {
    // TODO: border symbol on the edges, fill symbol inside
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Hollow Right Triangle

- **Difficulty:** Basic
- **Concepts:** a cell rule inside a triangle, three conditions
- **Problem description:** Return a right triangle that is **hollow**: only its outline is drawn. Row `r` has `r` cells. A cell is a star when it is in the first column (the vertical edge), when it is the last cell of its row (the slanted edge, where `column === row`), or when the row is the last one (the base). Every other cell is a space. The last cell of every line is a star, so no line ends with a space.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines.
- **Constraints:** `0 <= rows <= 25`.
- **Example:**

  ```text
  Input:  hollowRightTriangle(5)
  Output: ['*', '**', '* *', '*  *', '*****']
  Drawn:
  *
  **
  * *
  *  *
  *****
  Input:  hollowRightTriangle(2)
  Output: ['*', '**']
  Input:  hollowRightTriangle(0)
  Output: []
  ```

- **Explanation:** Row 3 has three cells: the first and the last are stars and the middle one is a space (`* *`). Row 5 is the base, so every cell is a star. Rows 1 and 2 are too short to have anything inside.
- **Hints:**
  - **Hint 1:** The count rule (row `r` has `r` cells) still tells the inner loop where to stop. A cell test then chooses between a star and a space.
  - **Hint 2:** Three questions: `column === 1`, `column === row`, `row === rows`. Any yes gives a star.
  - **Hint 3:** `for column 1..row: if column === 1 or column === row or row === rows: add '*' else add ' '`.
- **Starter code:**

  ```js
  function hollowRightTriangle(rows) {
    // TODO: stars on the first column, the slanted edge and the last row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: X Shape

- **Difficulty:** Basic
- **Concepts:** two diagonals, `row` and `column` in one test, a visible background
- **Problem description:** Return an X inside a square of `size` rows and `size` columns. A cell is `*` when it lies on the main diagonal (`column === row`) or on the other diagonal (`column === size + 1 - row`), and `.` otherwise. The dot is a visible background, so every line has full length and no trailing space problem arises. The size is odd, so the two diagonals cross in a single middle cell.
- **Input:** `size`, an odd whole number.
- **Output:** an array of `size` lines of `size` characters.
- **Constraints:** `size` is odd and `1 <= size <= 21`.
- **Example:**

  ```text
  Input:  xShape(5)
  Output: ['*...*', '.*.*.', '..*..', '.*.*.', '*...*']
  Drawn:
  *...*
  .*.*.
  ..*..
  .*.*.
  *...*
  Input:  xShape(3)
  Output: ['*.*', '.*.', '*.*']
  Input:  xShape(1)
  Output: ['*']
  ```

- **Explanation:** For size 5, row 2 has stars at column 2 (main diagonal) and at column `5 + 1 - 2 = 4` (other diagonal). Row 3 has both tests true at column 3, so there is a single star in the middle.
- **Hints:**
  - **Hint 1:** In row 1 the stars are at columns 1 and 5. In row 2, at columns 2 and 4. What is the connection between the two numbers?
  - **Hint 2:** The two columns add up to `size + 1`. So the second diagonal is `column === size + 1 - row`.
  - **Hint 3:** `if column === row or column === size + 1 - row: add '*' else add '.'`.
- **Starter code:**

  ```js
  function xShape(size) {
    // TODO: '*' on both diagonals, '.' everywhere else
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Plus Sign

- **Difficulty:** Basic
- **Concepts:** the middle row and the middle column, a cell rule
- **Problem description:** Return a plus sign inside a square of `size` rows and `size` columns, where `size` is odd. A cell is `*` when it is in the middle row or in the middle column, and `.` otherwise. The middle index is `(size + 1) / 2`, the same for rows and columns because the square is as wide as it is tall. Compute it once, before the loops.
- **Input:** `size`, an odd whole number.
- **Output:** an array of `size` lines of `size` characters.
- **Constraints:** `size` is odd and `1 <= size <= 21`.
- **Example:**

  ```text
  Input:  plusSign(5)
  Output: ['..*..', '..*..', '*****', '..*..', '..*..']
  Drawn:
  ..*..
  ..*..
  *****
  ..*..
  ..*..
  Input:  plusSign(3)
  Output: ['.*.', '***', '.*.']
  Input:  plusSign(1)
  Output: ['*']
  ```

- **Explanation:** For 5 the middle is 3. Rows 1, 2, 4 and 5 have a star only at column 3, and row 3 is all stars. For 1 the middle cell is the whole picture.
- **Hints:**
  - **Hint 1:** Which row is in the middle of 5 rows? Which column?
  - **Hint 2:** `const middle = (size + 1) / 2;` and then two tests: `row === middle` and `column === middle`.
  - **Hint 3:** `if row === middle or column === middle: add '*' else add '.'`.
- **Starter code:**

  ```js
  function plusSign(size) {
    // TODO: '*' in the middle row and the middle column, '.' elsewhere
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Palindrome Number Pyramid

- **Difficulty:** Basic
- **Concepts:** counting up and then back down on one line, three pieces per row
- **Problem description:** Return a centred pyramid of numbers where each row reads the same forwards and backwards. Row `r` counts up from 1 to `r` and back down to 1 without repeating the top number: row 3 is `12321`. A line has three pieces: leading spaces, the numbers going up, the numbers going down. It has `2 * r - 1` digits, like the star pyramid, so the spaces are `rows - r` again.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines, with no trailing spaces.
- **Constraints:** `0 <= rows <= 9` (so every number is one digit).
- **Example:**

  ```text
  Input:  palindromePyramid(4)
  Output: ['   1', '  121', ' 12321', '1234321']
  Drawn:
     1
    121
   12321
  1234321
  Input:  palindromePyramid(1)
  Output: ['1']
  Input:  palindromePyramid(0)
  Output: []
  ```

- **Explanation:** Row 3 of 4 has 1 space, then `1 2 3` going up, then `2 1` going down. The digits are written with no separators, so they form `12321`.
- **Hints:**
  - **Hint 1:** Split row 3, `12321`, into the part that goes up and the part that goes down. Where does the second part start, and where does it end?
  - **Hint 2:** The "up" loop counts from 1 to `row`. The "down" loop counts from `row - 1` down to 1, so its counter goes **down** (`down--`).
  - **Hint 3:** After the spaces: `for up 1..row: add up`, then `for down (row - 1) down to 1: add down`.
- **Starter code:**

  ```js
  function palindromePyramid(rows) {
    // TODO: spaces, then 1..row, then (row - 1)..1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Letters That Wrap Around

- **Difficulty:** Basic
- **Concepts:** a counter that is not reset, `%` to wrap around a string
- **Problem description:** Return a triangle of capital letters written in alphabet order across all rows, like Floyd's triangle (Problem 15) but with letters: row 1 has 1 letter, row 2 has 2, row 3 has 3, and so on. After `Z` the alphabet starts again at `A`. You need a counter of how many letters have been written so far (declared before the outer loop) and the remainder operator to turn it into a position from 0 to 25.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines of capital letters, with no spaces.
- **Constraints:** `0 <= rows <= 30`.
- **Example:**

  ```text
  Input:  wrappingLetters(4)
  Output: ['A', 'BC', 'DEF', 'GHIJ']
  Drawn:
  A
  BC
  DEF
  GHIJ
  Input:  wrappingLetters(7)
  Output: ['A', 'BC', 'DEF', 'GHIJ', 'KLMNO', 'PQRSTU', 'VWXYZAB']
  Input:  wrappingLetters(0)
  Output: []
  ```

- **Explanation:** The first six rows use 21 letters, `A` to `U`. Row 7 needs 7 more: `V W X Y Z` and then, after wrapping, `A B`. The 28th letter written is at position `27 % 26 = 1`, which is `B`.
- **Hints:**
  - **Hint 1:** What would the letters be after `Z` if you did nothing special? How would you go back to `A`?
  - **Hint 2:** Keep `let used = 0;` before the loops. The letter is `ALPHABET[used % 26]`. After writing it, add 1 to `used`.
  - **Hint 3:** Same shape as Problem 15, with `ALPHABET[used % 26]` instead of the number.
- **Starter code:**

  ```js
  const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';

  function wrappingLetters(rows) {
    // TODO: letters in alphabet order across all rows, wrapping from Z back to A
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Hourglass

- **Difficulty:** Basic
- **Concepts:** the distance from the middle, one loop for a symmetrical shape
- **Problem description:** Return an hourglass of `2 * size - 1` lines. The top line is the widest, with `2 * size - 1` stars. The lines narrow to the middle line, which has one star, then widen again. This time use **one loop** over all the lines and the **distance from the middle**, `Math.abs(size - row)`, which is 0 on the middle line. Find how the stars and spaces depend on that distance with a small table.
- **Input:** `size`, a whole number.
- **Output:** an array of `2 * size - 1` lines, no trailing spaces; `[]` for 0.
- **Constraints:** `0 <= size <= 20`.
- **Example:**

  ```text
  Input:  hourglass(3)
  Output: ['*****', ' ***', '  *', ' ***', '*****']
  Drawn:
  *****
   ***
    *
   ***
  *****
  Input:  hourglass(2)
  Output: ['***', ' *', '***']
  Input:  hourglass(1)
  Output: ['*']
  Input:  hourglass(0)
  Output: []
  ```

- **Explanation:** For `size` 3 the distances are 2, 1, 0, 1, 2. The stars are 5, 3, 1, 3, 5, which is `2 * distance + 1`, and the spaces are 0, 1, 2, 1, 0, which is `size - 1 - distance`.
- **Hints:**
  - **Hint 1:** Write the distance for each of the 5 lines of `hourglass(3)`, and next to it the stars and the spaces.
  - **Hint 2:** Stars: `2 * distance + 1`. Spaces: `size - 1 - distance`. Check the first line and the middle line.
  - **Hint 3:** `for row 1..(2 * size - 1): distance = absolute value of (size - row); spaces loop; stars loop; push`.
- **Starter code:**

  ```js
  function hourglass(size) {
    // TODO: one loop over 2 * size - 1 lines, using the distance from the middle line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Word Staircase

- **Difficulty:** Basic
- **Concepts:** a pattern driven by a string, reading `text[position]`
- **Problem description:** Return a staircase made from a word: line `r` holds the first `r` letters of the word, so `'cat'` gives `c`, `ca`, `cat`. The number of rows is the length of the word, and the symbols come from the word itself. Build each line with an inner loop over positions `0` up to `row - 1`, reading `word[position]`, and do not use `slice`.
- **Input:** `word`, a string of lowercase letters (no spaces).
- **Output:** an array with one line per letter, or `[]` for the empty word.
- **Constraints:** `0 <= word.length <= 30`.
- **Example:**

  ```text
  Input:  wordStaircase('cat')
  Output: ['c', 'ca', 'cat']
  Drawn:
  c
  ca
  cat
  Input:  wordStaircase('a')
  Output: ['a']
  Input:  wordStaircase('')
  Output: []
  ```

- **Explanation:** The word `'cat'` has 3 letters, so there are 3 lines. Line 2 reads positions 0 and 1 (`c` and `a`).
- **Hints:**
  - **Hint 1:** Which value plays the role of `rows` this time?
  - **Hint 2:** Positions in a string start at 0. Line `row` needs the positions 0 up to `row - 1`.
  - **Hint 3:** `for row 1..word.length: line = ''; for position 0..(row - 1): add word[position]; push line`.
- **Starter code:**

  ```js
  function wordStaircase(word) {
    // TODO: line r is the first r letters of the word
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Snake Numbers

- **Difficulty:** Basic
- **Concepts:** direction chosen by the row's parity, counting up and counting down
- **Problem description:** Write the numbers 1, 2, 3, ... in a grid of `rows` rows and `columns` columns like a snake: the first row runs left to right, the second **right to left**, the third left to right again, and so on. Numbers are separated by single spaces. Row `r` holds the numbers `(r - 1) * columns + 1` up to `r * columns`, written in increasing order on odd rows and decreasing order on even rows.
- **Input:** `rows` and `columns`, two whole numbers.
- **Output:** an array of `rows` lines, no trailing spaces.
- **Constraints:** `0 <= rows <= 10` and `1 <= columns <= 10`.
- **Example:**

  ```text
  Input:  snakeNumbers(3, 4)
  Output: ['1 2 3 4', '8 7 6 5', '9 10 11 12']
  Drawn:
  1 2 3 4
  8 7 6 5
  9 10 11 12
  Input:  snakeNumbers(2, 3)
  Output: ['1 2 3', '6 5 4']
  Input:  snakeNumbers(1, 1)
  Output: ['1']
  Input:  snakeNumbers(0, 3)
  Output: []
  ```

- **Explanation:** In `(3, 4)` row 2 holds the numbers 5 to 8. Because it is an even row, they are written from 8 down to 5. Row 3 is odd, so 9 to 12 go in increasing order.
- **Hints:**
  - **Hint 1:** For row 2 of `(3, 4)`, which are the first and the last number? In which order are they written?
  - **Hint 2:** `first = (row - 1) * columns + 1` and `last = row * columns`. Use `row % 2 === 1` to tell odd rows from even rows.
  - **Hint 3:** Odd row: `for number first..last`. Even row: `for number last down to first`. Put a space before every number except the first one written.
- **Starter code:**

  ```js
  function snakeNumbers(rows, columns) {
    // TODO: odd rows count up from first to last, even rows count down from last to first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Hollow Pyramid

- **Difficulty:** Intermediate
- **Concepts:** a count rule for the spaces, a cell rule for the stars
- **Problem description:** Return a pyramid drawn as an outline only. Line `r` starts with `rows - r` spaces, followed by `2 * r - 1` cells. A cell is a star when it is the first or the last cell of its line, or when the line is the last one (the base). Every other cell is a space. The last cell is always a star, so no line ends with a space.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines.
- **Constraints:** `0 <= rows <= 20`.
- **Example:**

  ```text
  Input:  hollowPyramid(5)
  Output: ['    *', '   * *', '  *   *', ' *     *', '*********']
  Drawn:
      *
     * *
    *   *
   *     *
  *********
  Input:  hollowPyramid(3)
  Output: ['  *', ' * *', '*****']
  Input:  hollowPyramid(1)
  Output: ['*']
  Input:  hollowPyramid(0)
  Output: []
  ```

- **Explanation:** For 5 rows, line 3 has 2 leading spaces and 5 cells: a star, three spaces and a star. Line 1 has one cell, which is both its first and its last. The base has 9 cells, all stars.
- **Hints:**
  - **Hint 1:** Draw the solid pyramid first. Which stars must disappear to leave an outline?
  - **Hint 2:** After the spaces, loop `column` from 1 to `2 * row - 1` and test `column === 1`, `column === 2 * row - 1` and `row === rows`.
  - **Hint 3:** If any test is true add `'*'`, otherwise add `' '`.
- **Starter code:**

  ```js
  function hollowPyramid(rows) {
    // TODO: leading spaces, then cells that are stars on the edges and on the last row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Hollow Diamond

- **Difficulty:** Intermediate
- **Concepts:** a helper that builds a hollow row, a mirror
- **Problem description:** Return a diamond drawn as an outline: one star on the top and bottom lines and two stars on every other line. Line `row` has `size - row` leading spaces, then `2 * row - 1` cells, where only the first and the last cell are stars. Build one line in a helper and mirror it as in Problem 21: rows 1 up to `size`, then `size - 1` down to 1.
- **Input:** `size`, a whole number.
- **Output:** an array of `2 * size - 1` lines, `[]` for 0, no trailing spaces.
- **Constraints:** `0 <= size <= 20`.
- **Example:**

  ```text
  Input:  hollowDiamond(3)
  Output: ['  *', ' * *', '*   *', ' * *', '  *']
  Drawn:
    *
   * *
  *   *
   * *
    *
  Input:  hollowDiamond(2)
  Output: [' *', '* *', ' *']
  Input:  hollowDiamond(1)
  Output: ['*']
  Input:  hollowDiamond(0)
  Output: []
  ```

- **Explanation:** For size 3 the widest line has five cells: a star, three spaces, a star. The lines above and below it are the hollow lines of rows 2 and 1.
- **Hints:**
  - **Hint 1:** How does one line differ from the line of Problem 21?
  - **Hint 2:** In the helper's second loop, add a star only when `column === 1` or `column === 2 * row - 1`.
  - **Hint 3:** Reuse the two mirror loops of Problem 21 with the hollow helper.
- **Starter code:**

  ```js
  function hollowDiamond(size) {
    // TODO: a helper for one hollow line, then rows 1..size and size - 1 down to 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Butterfly

- **Difficulty:** Intermediate
- **Concepts:** three pieces on one line (stars, a gap, stars), a mirror
- **Problem description:** Return a butterfly: two triangles that meet in the middle. For `row` from 1 to `size`, line `row` is `row` stars, a gap of `2 * (size - row)` spaces, then `row` stars. The bottom half repeats rows `size - 1` down to 1, so the widest line (no gap) appears once. Every line is `2 * size` characters wide.
- **Input:** `size`, a whole number.
- **Output:** an array of `2 * size - 1` lines, `[]` for 0.
- **Constraints:** `0 <= size <= 15`.
- **Example:**

  ```text
  Input:  butterfly(3)
  Output: ['*    *', '**  **', '******', '**  **', '*    *']
  Drawn:
  *    *
  **  **
  ******
  **  **
  *    *
  Input:  butterfly(2)
  Output: ['*  *', '****', '*  *']
  Input:  butterfly(1)
  Output: ['**']
  Input:  butterfly(0)
  Output: []
  ```

- **Explanation:** For size 3, row 1 is one star, a gap of 4 spaces and one star. Row 3 has no gap, so it is six stars. The bottom half repeats rows 2 and 1.
- **Hints:**
  - **Hint 1:** Make a table for size 3: row, left stars, gap, right stars.
  - **Hint 2:** Write a helper `butterflyRow(size, row)` with three loops in a row.
  - **Hint 3:** The gap is `2 * (size - row)`. Mirror the rows as in the diamond.
- **Starter code:**

  ```js
  function butterfly(size) {
    // TODO: row r is r stars, 2 * (size - r) spaces, r stars; then mirror
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Pascal Pyramid

- **Difficulty:** Intermediate
- **Concepts:** Pascal's rule, fixed-width cells with `padStart`, indenting a row
- **Problem description:** Pascal's triangle starts with a row holding `1`. Each row starts and ends with `1`, and every other number is the sum of the two numbers above it. Return the first `rows` rows as centred text. To keep numbers of different lengths aligned, give each number a cell 4 characters wide with `String(value).padStart(4)`, and put `2 * (rows - r)` spaces in front of row `r`. Adjacent rows then sit half a cell apart.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines, with no trailing spaces.
- **Constraints:** `0 <= rows <= 10` (the biggest number, 126, still fits in a cell of 4).
- **Example:**

  ```text
  Input:  pascalPyramid(3)
  Output: ['       1', '     1   1', '   1   2   1']
  Drawn:
         1
       1   1
     1   2   1
  Input:  pascalPyramid(1)
  Output: ['   1']
  Input:  pascalPyramid(0)
  Output: []
  ```

- **Explanation:** For 3 rows, row 1 has an indent of `2 * 2 = 4` spaces plus the cell `'   1'`, which is 7 spaces then `1`. Row 3 has no indent and the cells `'   1'`, `'   2'`, `'   1'`. The 2 is the sum of the two 1s above it.
- **Hints:**
  - **Hint 1:** Do the arithmetic in one loop and the layout in another.
  - **Hint 2:** Keep `previous`. Each inside number is `previous[index - 1] + previous[index]`; the first and the last are 1.
  - **Hint 3:** Start the line with `' '.repeat(2 * (rows - row))`, then add each number padded to 4.
- **Starter code:**

  ```js
  function pascalPyramid(rows) {
    // TODO: build each row from the previous one, then lay it out in cells 4 wide
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Pascal Row in Place

- **Difficulty:** Intermediate
- **Concepts:** updating one array in place, why the order of updates matters, saving space
- **Problem description:** Return only row number `rowNumber` of Pascal's triangle (row 1 is `[1]`) as an array. You do not need the rows above it: keep **one** array. For each new row, add a `1` at the end, then update from the **right to the left** with `row[index] = row[index] + row[index - 1]`. The order matters, because each update reads the number on its left, which must still hold its old value.
- **Input:** `rowNumber`, a whole number (1 is the top row).
- **Output:** an array of `rowNumber` numbers.
- **Constraints:** `1 <= rowNumber <= 30`.
- **Example:**

  ```text
  Input:  pascalRowInPlace(5)
  Output: [1, 4, 6, 4, 1]
  Input:  pascalRowInPlace(4)
  Output: [1, 3, 3, 1]
  Input:  pascalRowInPlace(1)
  Output: [1]
  ```

- **Explanation:** From row 3, `[1, 2, 1]`, add a 1 to get `[1, 2, 1, 1]`. Index 2 becomes `1 + 2 = 3`, then index 1 becomes `2 + 1 = 3`. The result is row 4, `[1, 3, 3, 1]`.
- **Hints:**
  - **Hint 1:** Change row 3 into row 4 on paper, one number at a time. Which order keeps the old numbers you still need?
  - **Hint 2:** After pushing the new 1, loop `index` from `row.length - 2` **down** to 1.
  - **Hint 3:** `row = [1]`; repeat `rowNumber - 1` times: push 1, then update right to left.
- **Starter code:**

  ```js
  function pascalRowInPlace(rowNumber) {
    // TODO: one array, grown by one 1 per step and updated from right to left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Concentric Squares

- **Difficulty:** Intermediate
- **Concepts:** one formula for every cell, the distance to the nearest edge, `Math.min`
- **Problem description:** Return a square of numbers made of nested rings: the border is `1`, the ring inside it is `2`, and so on towards the middle. Use one formula for every cell. A cell is `row` steps from the top edge, `column` from the left edge, `size + 1 - row` from the bottom edge and `size + 1 - column` from the right edge, counting the edge as 1. Its digit is the **smallest** of the four. `Math.min` accepts several numbers.
- **Input:** `size`, a whole number: rows and columns of the square.
- **Output:** an array of `size` lines of `size` digits, with no spaces.
- **Constraints:** `0 <= size <= 17` (so every ring number is a single digit).
- **Example:**

  ```text
  Input:  concentricSquares(5)
  Output: ['11111', '12221', '12321', '12221', '11111']
  Drawn:
  11111
  12221
  12321
  12221
  11111
  Input:  concentricSquares(4)
  Output: ['1111', '1221', '1221', '1111']
  Input:  concentricSquares(1)
  Output: ['1']
  ```

- **Explanation:** For size 5, the cell at row 2, column 3 has distances 2, 3, 4 and 3, so its digit is `2`. The centre cell has distances 3, 3, 3, 3, so it is `3`.
- **Hints:**
  - **Hint 1:** Write the four distances for one cell. Which one decides the digit?
  - **Hint 2:** They are `row`, `column`, `size + 1 - row` and `size + 1 - column`.
  - **Hint 3:** `Math.min` of the four gives the ring number; add it to the line.
- **Starter code:**

  ```js
  function concentricSquares(size) {
    // TODO: each cell holds the smallest of its four distances to the edges
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Star Wave

- **Difficulty:** Intermediate
- **Concepts:** a position in a repeating cycle, `%`, a cell rule driven by a helper
- **Problem description:** Draw a wave in a picture `height` lines tall and `width` columns wide. Every column has exactly one star; every other cell is `.`. In column 1 the star is on the top line. The star moves down one line per column to the bottom line, then back up to the top, and repeats every `2 * (height - 1)` columns. Write a helper that gives the star's line for a column, using `%` to find the position in the cycle.
- **Input:** `height` and `width`, two whole numbers.
- **Output:** an array of `height` lines of `width` characters.
- **Constraints:** `2 <= height <= 10` and `1 <= width <= 40`.
- **Example:**

  ```text
  Input:  starWave(3, 9)
  Output: ['*...*...*', '.*.*.*.*.', '..*...*..']
  Drawn:
  *...*...*
  .*.*.*.*.
  ..*...*..
  Input:  starWave(2, 5)
  Output: ['*.*.*', '.*.*.']
  Input:  starWave(3, 1)
  Output: ['*', '.', '.']
  ```

- **Explanation:** For height 3 the star's line in columns 1 to 9 is 1, 2, 3, 2, 1, 2, 3, 2, 1. A cell is a star when its line number equals the star's line for its column.
- **Hints:**
  - **Hint 1:** Write the star's line for each column of `starWave(3, 9)`. When does it repeat?
  - **Hint 2:** `cycleLength = 2 * (height - 1)` and `step = (column - 1) % cycleLength`. While `step < height` the line is `step + 1`; after that it is `cycleLength - step + 1`.
  - **Hint 3:** For each cell: add `'*'` if the helper's line equals `row`, otherwise `'.'`.
- **Starter code:**

  ```js
  function starWave(height, width) {
    // TODO: find the star's line for each column with a cycle, then draw the grid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: First Wrong Row

- **Difficulty:** Intermediate
- **Concepts:** comparing two patterns line by line, the habit of finding the first difference
- **Problem description:** When a pattern test fails, the useful question is "which line is the first wrong one?". Write `firstWrongRow(actual, expected)` for two arrays of lines. Return the row number (counting from 1) of the first line that differs, or `0` if the arrays are identical. If one array is shorter and its lines all match, the answer is the first line it is missing. Compare the lines with a loop: `===` on two arrays only asks whether they are the same array.
- **Input:** `actual` and `expected`, two arrays of strings.
- **Output:** a whole number: the first wrong row, or 0.
- **Constraints:** each array has at most 50 lines. Lines may contain spaces.
- **Example:**

  ```text
  Input:  firstWrongRow(['*', '**', '***'], ['*', '**', '**'])
  Output: 3
  Input:  firstWrongRow(['*', '**'], ['*', '**'])
  Output: 0
  Input:  firstWrongRow(['*'], ['*', '**'])
  Output: 2
  Input:  firstWrongRow([], [])
  Output: 0
  ```

- **Explanation:** In the first call, lines 1 and 2 match and line 3 differs. In the third call, `actual` has no second line, so row 2 is the first mismatch.
- **Hints:**
  - **Hint 1:** How many positions must you look at when the arrays have different lengths?
  - **Hint 2:** Loop up to the length of the longer array. A missing line reads as `undefined`, which differs from every string.
  - **Hint 3:** `if (actual[index] !== expected[index]) return index + 1;`, and `return 0` after the loop.
- **Starter code:**

  ```js
  function firstWrongRow(actual, expected) {
    // TODO: return the 1-based number of the first line that differs, or 0 if none does
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Center the Lines

- **Difficulty:** Intermediate
- **Concepts:** measuring the widest line first, then padding; two passes over the lines
- **Problem description:** Take an array of left-aligned lines and return a new array with every line centred relative to the widest line. A line of length `w` gets `Math.floor((widest - w) / 2)` spaces in front of it. When the free space is odd the extra space stays unused, so no line gets trailing spaces. Measure the widest line in a first pass and build the result in a second. `' '.repeat(count)` is allowed in this alignment problem.
- **Input:** `lines`, an array of strings with no trailing spaces.
- **Output:** a new array of the same length. The input array is not changed.
- **Constraints:** `0 <= lines.length <= 50`; each line has at most 60 characters.
- **Example:**

  ```text
  Input:  centerLines(['*', '***', '*****'])
  Output: ['  *', ' ***', '*****']
  Drawn:
    *
   ***
  *****
  Input:  centerLines(['ab', 'abcd'])
  Output: [' ab', 'abcd']
  Input:  centerLines(['abc', 'a'])
  Output: ['abc', ' a']
  Input:  centerLines([])
  Output: []
  ```

- **Explanation:** In the first call the widest line has 5 characters, so `*` gets `Math.floor((5 - 1) / 2) = 2` spaces. In the third call, `a` gets `Math.floor((3 - 1) / 2) = 1`.
- **Hints:**
  - **Hint 1:** What must you know before you can centre any line?
  - **Hint 2:** Find `widest` with a largest-so-far loop that starts at 0.
  - **Hint 3:** In the second loop push `' '.repeat(padding) + line` into a new array.
- **Starter code:**

  ```js
  function centerLines(lines) {
    // TODO: find the widest line, then put floor((widest - length) / 2) spaces before each line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Side by Side

- **Difficulty:** Intermediate
- **Concepts:** joining two patterns line by line, padding the left picture to a fixed width
- **Problem description:** Put two pictures next to each other. `left` and `right` are arrays with the **same number of lines**. For every line `i`, return the left line padded with spaces on the right to the width of the **widest left line**, then `gap` spaces, then the right line. Padding the left side keeps the right picture in a straight column. Right lines are never empty and never end with a space, so neither do the joined lines.
- **Input:** `left` and `right` (arrays of strings of equal length) and `gap` (a whole number).
- **Output:** a new array of the joined lines.
- **Constraints:** `0 <= left.length <= 30`; `right` lines are non-empty; `0 <= gap <= 10`.
- **Example:**

  ```text
  Input:  sideBySide(['*', '**', '***'], ['###', '##', '#'], 2)
  Output: ['*    ###', '**   ##', '***  #']
  Drawn:
  *    ###
  **   ##
  ***  #
  Input:  sideBySide(['ab'], ['cd'], 1)
  Output: ['ab cd']
  Input:  sideBySide([], [], 3)
  Output: []
  ```

- **Explanation:** The widest left line has 3 characters. Line 1 is `*`, padded to 3 and followed by a gap of 2, which makes `*` plus 4 spaces, then `###`. Line 3 is already 3 wide, so only the gap is added.
- **Hints:**
  - **Hint 1:** What width must the left side have so the right side starts in the same column on every line?
  - **Hint 2:** Find the widest left line first. Line `i` needs `widest - left[i].length + gap` spaces after it.
  - **Hint 3:** `left[i] + ' '.repeat(padding) + right[i]`, or `left[i].padEnd(widest + gap) + right[i]`.
- **Starter code:**

  ```js
  function sideBySide(left, right, gap) {
    // TODO: pad each left line to the widest left line, add the gap, then the right line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Zigzag Text

- **Difficulty:** Medium
- **Concepts:** a row index that bounces between two ends, a direction variable, building several strings at once
- **Problem description:** Write a text in a zigzag over `rows` lines: the first character on line 1, the next on line 2, down to the last line, then back up one line per character, and repeat. Then read the picture line by line and return the characters as one string. Do not draw the whole picture: keep one string per line, a current line and a direction that flips at the top and at the bottom. With one line there is no zigzag, so return the text.
- **Input:** `text`, a string, and `rows`, the number of lines.
- **Output:** a string with the same characters as `text`, in zigzag reading order.
- **Constraints:** `0 <= text.length <= 1000` and `1 <= rows <= 10`.
- **Example:**

  ```text
  Input:  zigzagText('PAYPALISHIRING', 3)
  Output: 'PAHNAPLSIIGYIR'
  Input:  zigzagText('PAYPALISHIRING', 4)
  Output: 'PINALSIGYAHRPI'
  Input:  zigzagText('ABCD', 2)
  Output: 'ACBD'
  Input:  zigzagText('AB', 1)
  Output: 'AB'
  Input:  zigzagText('', 3)
  Output: ''
  ```

- **Explanation:** With 3 lines, `'PAYPALISHIRING'` is laid out as below. Reading the lines gives `PAHN`, `APLSIIG`, `YIR`:

  ```text
  P   A   H   N
  A P L S I I G
  Y   I   R
  ```

- **Hints:**
  - **Hint 1:** Write the line number of each character of `'ABCDEFG'` on 3 lines: 1, 2, 3, 2, 1, 2, 3. What happens at the ends?
  - **Hint 2:** Keep `lines` (an array of `rows` empty strings), `currentRow` (from 0) and `step` (+1 or -1). Add each character to `lines[currentRow]`, then move by `step`.
  - **Hint 3:** At the first line set `step` to 1; at the last line set it to -1. Handle `rows` equal to 1 first, then join the lines.
- **Starter code:**

  ```js
  function zigzagText(text, rows) {
    // TODO: one string per line, a current line and a direction that flips at the ends
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Calendar Month

- **Difficulty:** Medium
- **Concepts:** wrapping a running position at 7, fixed-width cells, no trailing space
- **Problem description:** Return the lines of a month calendar. The first line is the header `Mo Tu We Th Fr Sa Su`. Each next line is one week of up to 7 cells separated by single spaces. A cell is 2 characters wide: a right-aligned day number (`' 7'`, `'12'`) or two spaces for an empty cell before the 1st. The 1st falls on weekday `startDay` (1 is Monday, 7 is Sunday). The last week stops after the last day, so no line ends with a space.
- **Input:** `daysInMonth` (28 to 31) and `startDay` (1 to 7).
- **Output:** an array: the header line followed by one line per week.
- **Constraints:** `28 <= daysInMonth <= 31` and `1 <= startDay <= 7`.
- **Example:**

  ```text
  Input:  calendarLines(30, 3)
  Output: ['Mo Tu We Th Fr Sa Su', '       1  2  3  4  5', ' 6  7  8  9 10 11 12', '13 14 15 16 17 18 19', '20 21 22 23 24 25 26', '27 28 29 30']
  Drawn:
  Mo Tu We Th Fr Sa Su
         1  2  3  4  5
   6  7  8  9 10 11 12
  13 14 15 16 17 18 19
  20 21 22 23 24 25 26
  27 28 29 30
  Input:  calendarLines(28, 1)
  Output: ['Mo Tu We Th Fr Sa Su', ' 1  2  3  4  5  6  7', ' 8  9 10 11 12 13 14', '15 16 17 18 19 20 21', '22 23 24 25 26 27 28']
  ```

- **Explanation:** With `startDay` 3 the month starts on a Wednesday, so the first week begins with two empty cells. Each week then holds 7 cells, and the last holds the days 27 to 30. For `(28, 1)` the month fills exactly 4 weeks, and no empty line is added.
- **Hints:**
  - **Hint 1:** How many empty cells come before the 1st when it falls on a Wednesday?
  - **Hint 2:** An empty cell is a cell like any other. Keep `cellsInLine`, and add one space before every cell except the first in a line.
  - **Hint 3:** When `cellsInLine` reaches 7, push the line and reset `line` and the counter. After the last day, push the line only if it has cells.
- **Starter code:**

  ```js
  function calendarLines(daysInMonth, startDay) {
    // TODO: the header, then weeks of 7 cells, each cell 2 characters wide
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Vertical Histogram

- **Difficulty:** Medium
- **Concepts:** a level that counts down, a cell test, finding the maximum first
- **Problem description:** Draw a bar chart with vertical bars. `values` holds the height of each bar. Return the lines from the **top** to the bottom: the first line is the level of the tallest bar, the last is level 1. A cell is `#` when its bar is at least as tall as the line's level, and `.` otherwise. Find the tallest bar first, because it decides how many lines there are. With no bars, or only bars of height 0, return `[]`.
- **Input:** `values`, an array of non-negative whole numbers.
- **Output:** an array of lines, each `values.length` characters long.
- **Constraints:** `0 <= values.length <= 20` and `0 <= values[i] <= 20`.
- **Example:**

  ```text
  Input:  verticalHistogram([3, 1, 2])
  Output: ['#..', '#.#', '###']
  Drawn:
  #..
  #.#
  ###
  Input:  verticalHistogram([1, 0, 1])
  Output: ['#.#']
  Input:  verticalHistogram([0, 0])
  Output: []
  Input:  verticalHistogram([])
  Output: []
  ```

- **Explanation:** For `[3, 1, 2]` the tallest bar is 3, so there are 3 lines. Level 3: only bar 1 reaches it. Level 2: bars 1 and 3. Level 1: all three.
- **Hints:**
  - **Hint 1:** How many lines are there, and in which direction does the level count?
  - **Hint 2:** Find `tallest` with a largest-so-far loop. Then loop `level` from `tallest` down to 1, with a loop over `values` inside.
  - **Hint 3:** Add `'#'` if `values[index] >= level`, otherwise `'.'`.
- **Starter code:**

  ```js
  function verticalHistogram(values) {
    // TODO: find the tallest bar, then draw one line per level from the top down
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Pascal Parity

- **Difficulty:** Medium
- **Concepts:** Pascal's rule modulo 2, a pattern that appears from a simple rule
- **Problem description:** Draw Pascal's triangle but mark only whether each number is odd (`*`) or even (a space). Each row is indented by `rows - r` spaces and its cells are joined with single spaces, as in the pyramid. The result is a famous fractal. You do not need the real numbers: the parity of a sum depends only on the parities of its parts, so build each row with `(above-left + above-right) % 2` and keep every entry 0 or 1. Every row ends with a 1, so no line ends with a space.
- **Input:** `rows`, a whole number.
- **Output:** an array of `rows` lines.
- **Constraints:** `0 <= rows <= 32`.
- **Example:**

  ```text
  Input:  pascalParity(4)
  Output: ['   *', '  * *', ' *   *', '* * * *']
  Drawn:
     *
    * *
   *   *
  * * * *
  Input:  pascalParity(1)
  Output: ['*']
  Input:  pascalParity(0)
  Output: []
  ```

- **Explanation:** The first rows of Pascal's triangle are `1`, `1 1`, `1 2 1`, `1 3 3 1`. Only the `2` is even, so row 3 has a blank in the middle.
- **Hints:**
  - **Hint 1:** Which numbers in the first four rows are even? Where do their blanks appear in the picture?
  - **Hint 2:** The first and last entries are 1. Every other entry is `(previous[index - 1] + previous[index]) % 2`.
  - **Hint 3:** Build the row of 0s and 1s, then the line: the indent, then `'*'` for 1 and `' '` for 0, with a space between cells.
- **Starter code:**

  ```js
  function pascalParity(rows) {
    // TODO: Pascal's rows modulo 2, drawn as '*' (odd) and ' ' (even)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Boxed Text

- **Difficulty:** Medium
- **Concepts:** measuring before drawing, two passes, `padEnd` for alignment
- **Problem description:** Draw a box around several lines of text. A border line is `+`, then `widest + 2` dashes, then `+`. Every text line is `| `, the word padded on the right with spaces to the width of the widest word, then ` |`. The first and last lines are border lines. The border cannot be drawn before the widest word is measured, so this is a two-pass job. `padEnd` is allowed. For no words, return `[]`.
- **Input:** `words`, an array of non-empty strings.
- **Output:** an array of lines: border, one line per word, border.
- **Constraints:** `0 <= words.length <= 20`; each word has 1 to 30 characters and no spaces at either end.
- **Example:**

  ```text
  Input:  boxText(['Hi', 'Maya'])
  Output: ['+------+', '| Hi   |', '| Maya |', '+------+']
  Drawn:
  +------+
  | Hi   |
  | Maya |
  +------+
  Input:  boxText(['a'])
  Output: ['+---+', '| a |', '+---+']
  Input:  boxText([])
  Output: []
  ```

- **Explanation:** The widest word, `Maya`, has 4 letters, so each border has `4 + 2 = 6` dashes. `Hi` is padded with two spaces. Every text line has 8 characters, like the border.
- **Hints:**
  - **Hint 1:** Which number do you need before you can draw even the first line?
  - **Hint 2:** Find `widest`, then build the border once with a loop that adds `widest + 2` dashes.
  - **Hint 3:** The result is the border, then `'| ' + word.padEnd(widest) + ' |'` for each word, then the border again.
- **Starter code:**

  ```js
  function boxText(words) {
    // TODO: measure the widest word, then build the border and the padded lines
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Is It a Pyramid

- **Difficulty:** Medium
- **Concepts:** checking a picture against its rule, returning early at the first mismatch
- **Problem description:** Go the other way: given an array of lines, decide whether it is **exactly** the star pyramid of Problem 11 for that many rows. With `rows` equal to the number of lines, line `r` must be `rows - r` spaces then `2 * r - 1` stars, and nothing else: no other symbol, no missing star, no trailing space. Return `true` if every line is right and `false` at the first line that is not. An empty array is the pyramid with 0 rows, so it is `true`.
- **Input:** `lines`, an array of strings.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= lines.length <= 30`; each line has at most 80 characters.
- **Example:**

  ```text
  Input:  isPyramid(['  *', ' ***', '*****'])
  Output: true
  Input:  isPyramid(['  *', ' ***', '****'])
  Output: false
  Input:  isPyramid(['  #', ' ###', '#####'])
  Output: false
  Input:  isPyramid(['*'])
  Output: true
  Input:  isPyramid([])
  Output: true
  ```

- **Explanation:** In the second call the last line has 4 stars instead of 5. In the third call the shape is right but the symbol is `#`. A single `*` is a pyramid of one row.
- **Hints:**
  - **Hint 1:** What must be true about line `r`: its length, and each of its characters?
  - **Hint 2:** Build the line the rule demands and compare it with `!==`, or check each position directly.
  - **Hint 3:** Loop over the lines and `return false` at the first mismatch; `return true` after the loop.
- **Starter code:**

  ```js
  function isPyramid(lines) {
    // TODO: return true only if line r is (rows - r) spaces and (2 * r - 1) stars, for every r
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Tallest Triangle

- **Difficulty:** Medium
- **Concepts:** using a row rule backwards, a loop that spends a budget, returning an object
- **Problem description:** You have `stars` stars and want to build the staircase of Problem 03 as tall as possible, where row `r` needs `r` stars, built from the top: 1, then 2, then 3. A row is built only if the stars left can pay for the **whole** row. Return an object `{ rows, leftover }`: how many rows you built and how many stars remain. You are using the rule "row `r` costs `r`" backwards, to answer a question about size.
- **Input:** `stars`, a whole number: the stars available.
- **Output:** an object with two numbers, `rows` and `leftover`.
- **Constraints:** `0 <= stars <= 100000`.
- **Example:**

  ```text
  Input:  tallestTriangle(10)
  Output: { rows: 4, leftover: 0 }
  Input:  tallestTriangle(12)
  Output: { rows: 4, leftover: 2 }
  Input:  tallestTriangle(5)
  Output: { rows: 2, leftover: 2 }
  Input:  tallestTriangle(0)
  Output: { rows: 0, leftover: 0 }
  ```

- **Explanation:** With 10 stars, rows 1 to 4 cost 1 + 2 + 3 + 4 = 10, so 4 rows and nothing left. With 12 stars, the fifth row would need 5 but only 2 remain. With 5 stars, 1 + 2 = 3 are spent and 2 remain, not enough for row 3.
- **Hints:**
  - **Hint 1:** Do 12 stars by hand: build row 1, row 2, ... subtracting each cost. When do you stop?
  - **Hint 2:** Keep `rows` (rows built) and `remaining` (stars left). The next row costs `rows + 1`.
  - **Hint 3:** `while remaining >= rows + 1: rows = rows + 1; remaining = remaining - rows`. Return the object.
- **Starter code:**

  ```js
  function tallestTriangle(stars) {
    // TODO: build rows 1, 2, 3, ... while the stars left can pay for the next whole row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Letter Diamond

- **Difficulty:** Medium
- **Concepts:** a diamond whose rows hold letters, a gap between two letters, a mirror
- **Problem description:** Given a capital letter, return the diamond with `A` at the top and bottom and the given letter on its widest line. Line `k` (counting from 0) uses the letter at position `k` of the alphabet. The top line is a single `A`. Every other line has its letter twice, with a gap of spaces between the two. Leading spaces centre the lines, and no line ends with a space.
- **Input:** `letter`, one capital letter from `'A'` to `'Z'`.
- **Output:** an array of `2 * (position + 1) - 1` lines, where `position` is the letter's position in the alphabet.
- **Constraints:** `letter` is one capital letter.
- **Example:**

  ```text
  Input:  letterDiamond('C')
  Output: ['  A', ' B B', 'C   C', ' B B', '  A']
  Drawn:
    A
   B B
  C   C
   B B
    A
  Input:  letterDiamond('B')
  Output: [' A', 'B B', ' A']
  Input:  letterDiamond('A')
  Output: ['A']
  ```

- **Explanation:** For `C`, whose position is 2: line 0 is `A` with 2 leading spaces. Line 1 is `B`, one leading space, a gap of 1 space and `B` again. Line 2 is `C`, a gap of 3 spaces and `C`. The bottom half repeats lines 1 and 0.
- **Hints:**
  - **Hint 1:** For `C`, write each line's leading spaces and gap. Do the gaps follow a pattern?
  - **Hint 2:** With `last` the position of the letter: leading spaces `last - k`, and for `k > 0` a gap of `2 * k - 1`.
  - **Hint 3:** A helper builds line `k`. Use `k` from 0 to `last`, then `last - 1` down to 0. `ALPHABET.indexOf(letter)` gives the position.
- **Starter code:**

  ```js
  const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';

  function letterDiamond(letter) {
    // TODO: a helper for one line, then positions 0..last and last - 1 down to 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Count the Diamond

- **Difficulty:** Medium
- **Concepts:** counting symbols without drawing, from loops to a formula, a boundary case for a formula
- **Problem description:** How many stars are in the diamond of Problem 21 for a given `size`? A diamond of size 100,000 has about 20 billion stars, so building it, even just counting its characters, is out of the question. **Predict first:** the diamond of size 3 has `1 + 3 + 5 + 3 + 1` stars. Work out sizes 1, 2 and 3 and think about how the two halves are related. Write `diamondStarCount(size)` so that it does not visit each star, then replace your loop with a formula.
- **Input:** `size`, a whole number.
- **Output:** the number of stars, as a number.
- **Constraints:** `0 <= size <= 100000`.
- **Example:**

  ```text
  Input:  diamondStarCount(3)
  Output: 13
  Input:  diamondStarCount(1)
  Output: 1
  Input:  diamondStarCount(2)
  Output: 5
  Input:  diamondStarCount(0)
  Output: 0
  Input:  diamondStarCount(10)
  Output: 181
  ```

- **Explanation:** The top half of size 3, with the widest line, is a pyramid of 9 stars. The bottom half is a pyramid of 2 rows with 4 stars. 9 + 4 = 13. Size 0 has no stars.
- **Hints:**
  - **Hint 1:** The first lines form a pyramid. How many stars does a pyramid of `rows` lines have (Problem 18)?
  - **Hint 2:** The lines below the widest one form a pyramid with one row fewer.
  - **Hint 3:** The count is `size * size + (size - 1) * (size - 1)`, but size 0 needs its own answer. A loop version adds `2 * row - 1` per row, with no inner loop.
- **Starter code:**

  ```js
  function diamondStarCount(size) {
    // TODO: count the stars of a diamond of this size without building it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Shape Gallery

- **Difficulty:** Medium
- **Concepts:** choosing a builder by name, an array of objects, a separator between pictures
- **Problem description:** A gallery program gets requests such as `{ name: 'pyramid', size: 4 }` and returns all the pictures as one array of lines. The four builders are given in the starter code; do not change them. Write `drawGallery(requests)`: find each request's builder (`'staircase'`, `'pyramid'`, `'diamond'` or `'box'`) in a list of `{ name, build }` entries, call it with the request's size and add its lines. A request with an **unknown name** is skipped. Every picture after the first is preceded by one empty line `''`.
- **Input:** `requests`, an array of objects with a `name` (string) and a `size` (whole number).
- **Output:** one array of lines.
- **Constraints:** `0 <= requests.length <= 10`; each `size` is from 1 to 10; names are any strings.
- **Example:**

  ```text
  Input:  drawGallery([{ name: 'staircase', size: 2 }, { name: 'box', size: 3 }])
  Output: ['#', '##', '', '###', '# #', '###']
  Drawn:
  #
  ##

  ###
  # #
  ###
  Input:  drawGallery([{ name: 'pyramid', size: 2 }, { name: 'circle', size: 5 }, { name: 'staircase', size: 1 }])
  Output: [' *', '***', '', '#']
  Input:  drawGallery([])
  Output: []
  ```

- **Explanation:** In the first call the staircase comes first, then an empty line, then the box. In the second call `'circle'` is unknown, so it adds nothing, not even a separator; the pyramid and the staircase are separated by one empty line.
- **Hints:**
  - **Hint 1:** How can the program turn a name into a function? Think of a list of small objects, each with a name and a function.
  - **Hint 2:** Write a helper that loops over the list and returns the matching `build`, or `null`.
  - **Hint 3:** Count the pictures drawn. Before each one except the first, push `''`. Skip unknown names with `continue`.
- **Starter code:**

  ```js
  function staircaseShape(size) {
    const lines = [];
    for (let row = 1; row <= size; row++) {
      lines.push('#'.repeat(row));
    }
    return lines;
  }

  function pyramidShape(size) {
    const lines = [];
    for (let row = 1; row <= size; row++) {
      lines.push(' '.repeat(size - row) + '*'.repeat(2 * row - 1));
    }
    return lines;
  }

  function diamondShape(size) {
    const lines = pyramidShape(size);
    for (let row = size - 1; row >= 1; row--) {
      lines.push(lines[row - 1]);
    }
    return lines;
  }

  function boxShape(size) {
    const lines = [];
    for (let row = 1; row <= size; row++) {
      if (row === 1 || row === size) {
        lines.push('#'.repeat(size));
      } else {
        lines.push('#' + ' '.repeat(size - 2) + '#');
      }
    }
    return lines;
  }

  function drawGallery(requests) {
    // TODO: look up the builder for each request name, skip unknown names, separate pictures with ''
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I write the rows, columns and rule table before the loops.
- [ ] I find a count formula with the difference method and check the last row.
- [ ] I build a line with one inner loop per piece, in the order of the picture.
- [ ] I draw hollow shapes, diagonals and grids with a yes/no test on `row` and `column`.
- [ ] I return arrays of lines with no trailing spaces and test with `assert.deepEqual`.
- [ ] I create the line inside the outer loop and a continuing counter before it.
- [ ] I build a diamond or a butterfly from a helper and a mirror without repeating the widest row.
- [ ] I can carry the previous row to build Pascal's triangle.
- [ ] I use `%` for cycles and wrapping, and test with rectangles and with sizes 0 and 1.
- [ ] I can say how many characters a pattern has and what its time complexity is.

## Solutions and Explanations

### Solution 01: Row of Stars

```js
const assert = require('node:assert/strict');

function starRow(count) {
  let line = '';
  for (let star = 1; star <= count; star++) {
    line = line + '*';
  }
  return line;
}

assert.equal(starRow(5), '*****');
assert.equal(starRow(1), '*');
assert.equal(starRow(0), '');
assert.equal(starRow(12).length, 12); // additional test: exactly `count` characters
console.log('Solution 01: all tests passed');
```

**Approach:** `line` holds the text so far and starts empty. Each pass of the loop replaces it with itself plus one star, and the loop runs `count` times, so the text ends with exactly `count` stars. This loop is the inner loop of nearly every problem that follows.

**Dry run:** the call `starRow(3)`.

| Step | `star` | `line` |
|---|---|---|
| start | (none) | `''` |
| pass 1 | 1 | `'*'` |
| pass 2 | 2 | `'**'` |
| pass 3 | 3 | `'***'` |
| `star` becomes 4, `4 <= 3` is false, loop ends, `return line;` | (gone) | `'***'` |

**Time complexity:** O(count). One pass per star. (JavaScript may copy the growing text at each pass; at these sizes that does not matter.)

**Space complexity:** O(count) for the returned text; O(1) auxiliary beyond the output.

**Edge cases:** With `count` equal to 0 the condition `1 <= 0` is false at once, so the loop never runs and the empty text comes back.

**Additional test:** `starRow(12).length` is `12` (also asserted in the code above).

### Solution 02: Rectangle of Stars

```js
const assert = require('node:assert/strict');

function starRectangle(rows, columns) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = ''; // about one row, so it is created inside the outer loop
    for (let column = 1; column <= columns; column++) {
      line = line + '*';
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(starRectangle(2, 3), ['***', '***']);
assert.deepEqual(starRectangle(3, 1), ['*', '*', '*']);
assert.deepEqual(starRectangle(0, 4), []);
assert.deepEqual(starRectangle(2, 0), ['', '']); // edge case: rows exist but are empty
assert.deepEqual(starRectangle(1, 4), ['****']); // additional test: one row
console.log('Solution 02: all tests passed');
```

**Approach:** The inner loop is Problem 01's loop. It builds one line of `columns` stars. The outer loop repeats that `rows` times and pushes each finished line. `line` is declared at the top of the outer body, so every row starts empty. Declared before the outer loop, it would grow from row to row (Mistake 3 in the lesson).

**Dry run:** the call `starRectangle(2, 3)`.

| `row` | inner loop runs | `line` after it | `lines` after the push |
|---|---|---|---|
| 1 | 3 times | `'***'` | `['***']` |
| 2 | 3 times (`line` starts empty again) | `'***'` | `['***', '***']` |

**Time complexity:** O(rows * columns). The inner body runs `columns` times for each of the `rows` rows.

**Space complexity:** O(rows * columns) for the returned lines; O(columns) auxiliary for the line being built.

**Edge cases:** `rows` equal to 0 returns `[]`. `columns` equal to 0 returns `rows` empty lines, because the outer body still pushes a line each time.

**Additional test:** `starRectangle(1, 4)` returns `['****']` (also asserted in the code above).

#### Improved approach: build the line once

```js
const assert = require('node:assert/strict');

function starRectangle(rows, columns) {
  const lines = [];
  const oneLine = '*'.repeat(columns); // every row is the same, so build it once
  for (let row = 1; row <= rows; row++) {
    lines.push(oneLine);
  }
  return lines;
}

assert.deepEqual(starRectangle(2, 3), ['***', '***']);
assert.deepEqual(starRectangle(0, 4), []);
assert.deepEqual(starRectangle(2, 0), ['', '']);
console.log('Improved: all tests passed');
```

**Trade-offs:** Only one line is built, and the loop just repeats it, which is shorter and does less work. It works because **every row is identical**. As soon as rows differ (a triangle, a hollow shape), each row must be built by its own inner loop, which is why the rest of this file uses the loop version.

### Solution 03: Right Triangle

```js
const assert = require('node:assert/strict');

function rightTriangle(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      line = line + '*';
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(rightTriangle(3), ['*', '**', '***']);
assert.deepEqual(rightTriangle(1), ['*']);
assert.deepEqual(rightTriangle(0), []);
assert.equal(rightTriangle(5)[4], '*****'); // additional test: the last row has `rows` stars
console.log('Solution 03: all tests passed');
```

**Approach:** The table "row, stars" shows that row `r` has `r` stars, so the inner loop runs up to the outer counter. This is a dependent bound: the number of inner passes changes with the row.

**Dry run:** the call `rightTriangle(3)`.

| `row` | inner loop runs (`column` from 1 to `row`) | `line` after it | `lines` after the push |
|---|---|---|---|
| 1 | 1 time | `'*'` | `['*']` |
| 2 | 2 times | `'**'` | `['*', '**']` |
| 3 | 3 times | `'***'` | `['*', '**', '***']` |

**Time complexity:** O(rows²). The inner body runs 1 + 2 + ... + rows = rows * (rows + 1) / 2 times.

**Space complexity:** O(rows²) for the returned lines (the same number of characters); O(rows) auxiliary for the line being built.

**Edge cases:** 0 rows gives `[]`; 1 row gives `['*']`.

**Additional test:** `rightTriangle(5)[4]` is `'*****'` (also asserted in the code above).

### Solution 04: Inverted Right Triangle

```js
const assert = require('node:assert/strict');

function invertedTriangle(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= rows - row + 1; column++) {
      line = line + '*';
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(invertedTriangle(4), ['****', '***', '**', '*']);
assert.deepEqual(invertedTriangle(1), ['*']);
assert.deepEqual(invertedTriangle(0), []);
assert.deepEqual(invertedTriangle(2), ['**', '*']); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** Table for 4 rows: the counts are 4, 3, 2, 1. They go down by 1 per row, so the formula starts with `-row`. Row 1 must give `rows`, so add `rows + 1`, which gives `rows - row + 1`. Check it: row 1 gives `rows` and the last row gives 1. The inner loop runs that many times.

**Dry run:** the call `invertedTriangle(3)`.

| `row` | stars: `rows - row + 1` | `line` | `lines` after the push |
|---|---|---|---|
| 1 | 3 - 1 + 1 = 3 | `'***'` | `['***']` |
| 2 | 3 - 2 + 1 = 2 | `'**'` | `['***', '**']` |
| 3 | 3 - 3 + 1 = 1 | `'*'` | `['***', '**', '*']` |

**Time complexity:** O(rows²). The inner body runs rows + (rows - 1) + ... + 1 times.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary for one line.

**Edge cases:** 0 rows gives `[]`. A formula that forgets the `+ 1` would give an empty last line, which the check on the last row catches.

**Additional test:** `invertedTriangle(2)` returns `['**', '*']` (also asserted in the code above).

### Solution 05: Right-Aligned Triangle

```js
const assert = require('node:assert/strict');

function rightAlignedTriangle(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let space = 1; space <= rows - row; space++) {
      line = line + ' ';
    }
    for (let star = 1; star <= row; star++) {
      line = line + '*';
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(rightAlignedTriangle(3), ['  *', ' **', '***']);
assert.deepEqual(rightAlignedTriangle(1), ['*']);
assert.deepEqual(rightAlignedTriangle(0), []);
assert.deepEqual(rightAlignedTriangle(4), ['   *', '  **', ' ***', '****']); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** Each line has two pieces in the order the picture shows them: first `rows - row` spaces, then `row` stars. Each piece has its own inner loop. The line ends with a star, so it has no trailing space.

**Dry run:** the call `rightAlignedTriangle(3)`, where `·` stands for a space.

| `row` | spaces: `rows - row` | stars: `row` | `line` |
|---|---|---|---|
| 1 | 2 | 1 | `··*` |
| 2 | 1 | 2 | `·**` |
| 3 | 0 | 3 | `***` |

**Time complexity:** O(rows²). Every line has `rows` characters, so the two inner loops together run `rows` times per row.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** On the last row the space loop runs 0 times. With 1 row the answer is just `['*']`.

**Additional test:** `rightAlignedTriangle(4)` returns `['   *', '  **', ' ***', '****']` (also asserted in the code above).

### Solution 06: Print and Return

```js
const assert = require('node:assert/strict');

function printStaircase(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      line = line + '#';
    }
    console.log(line); // show it
    lines.push(line); // and keep it
  }
  return lines;
}

// Testing helper: runs fn and returns the lines it passed to console.log, instead of printing them.
function captureLogs(fn) {
  const printed = [];
  const originalLog = console.log;
  console.log = (...args) => printed.push(args.join(' '));
  try {
    fn();
  } finally {
    console.log = originalLog;
  }
  return printed;
}

let returned;
const printed = captureLogs(() => {
  returned = printStaircase(3);
});
assert.deepEqual(returned, ['#', '##', '###']);
assert.deepEqual(printed, ['#', '##', '###']); // the same lines were printed, one call per line
assert.deepEqual(captureLogs(() => printStaircase(0)), []); // edge case: nothing printed
assert.deepEqual(
  captureLogs(() => {
    printStaircase(1);
    printStaircase(1);
  }),
  ['#', '#']
); // additional test: every call prints again
console.log('Solution 06: all tests passed');
```

**Approach:** The function builds each line with the inner loop as in Problem 03. After the inner loop, two things happen to the finished line: `console.log(line)` shows it, and `lines.push(line)` keeps it. After the outer loop, `return lines` hands the array to the caller. The printed output and the returned value are two separate results. The `captureLogs` helper in the test replaces `console.log` for a moment so the test can read what was printed.

**Dry run:** the call `printStaircase(2)`.

| `row` | `line` after the inner loop | printed on the screen | `lines` after the push |
|---|---|---|---|
| 1 | `'#'` | `#` | `['#']` |
| 2 | `'##'` | `##` | `['#', '##']` |
| after the loop | | | `return lines;` gives `['#', '##']` |

**Time complexity:** O(rows²). The inner body runs 1 + 2 + ... + rows times, and the printing adds `rows` calls.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary for the line being built.

**Edge cases:** With 0 rows the loop never runs: nothing is printed and `[]` is returned.

**Additional test:** two calls to `printStaircase(1)` print `'#'` twice, because printing happens on every call (also asserted above).

### Solution 07: Number Triangle

```js
const assert = require('node:assert/strict');

function numberTriangle(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      if (column > 1) {
        line = line + ' '; // a space between numbers, never before the first
      }
      line = line + column;
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(numberTriangle(3), ['1', '1 2', '1 2 3']);
assert.deepEqual(numberTriangle(1), ['1']);
assert.deepEqual(numberTriangle(0), []);
assert.equal(numberTriangle(12)[11], '1 2 3 4 5 6 7 8 9 10 11 12'); // additional test: two-digit numbers
console.log('Solution 07: all tests passed');
```

**Approach:** The inner counter `column` is the number to write on each pass. Before every number except the first (`column > 1`), one space is added. That puts spaces only *between* numbers, so the line does not end with a space. `line + column` joins text and a number, giving text.

**Dry run:** the call `numberTriangle(3)`, row 3 only.

| `column` | `column > 1`? | `line` after the pass |
|---|---|---|
| 1 | no | `'1'` |
| 2 | yes: add `' '` first | `'1 2'` |
| 3 | yes: add `' '` first | `'1 2 3'` |

Rows 1 and 2 come out the same way, as `'1'` and `'1 2'`.

**Time complexity:** O(rows²) for the inner passes (1 + 2 + ... + rows). The lines hold about that many characters.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** Row 1 has no space. For numbers of two digits the spaces still go between numbers, so row 12 is `'1 2 ... 12'`.

**Additional test:** `numberTriangle(12)[11]` is `'1 2 3 4 5 6 7 8 9 10 11 12'` (also asserted above).

### Solution 08: Row-Number Triangle

```js
const assert = require('node:assert/strict');

function rowNumberTriangle(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      line = line + row; // the value comes from the OUTER counter
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(rowNumberTriangle(4), ['1', '22', '333', '4444']);
assert.deepEqual(rowNumberTriangle(1), ['1']);
assert.deepEqual(rowNumberTriangle(0), []);
assert.equal(rowNumberTriangle(9)[8], '999999999'); // additional test: the largest row
console.log('Solution 08: all tests passed');
```

**Approach:** The shape is Problem 03's: the inner loop runs `row` times. The difference is what it adds: `row` itself, the outer counter, so the same digit repeats. `line + row` joins the digit onto the text.

**Dry run:** the call `rowNumberTriangle(3)`.

| `row` | inner loop runs | each pass adds | `line` |
|---|---|---|---|
| 1 | 1 time | `1` | `'1'` |
| 2 | 2 times | `2`, `2` | `'22'` |
| 3 | 3 times | `3`, `3`, `3` | `'333'` |

**Time complexity:** O(rows²). One inner pass per digit written.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** The constraint `rows <= 9` keeps the row number to a single digit. With 10 rows the line for row 10 would repeat the two-character text `10` ten times, and the rule "the digit r" would no longer be a digit.

**Additional test:** `rowNumberTriangle(9)[8]` is nine 9s (also asserted above).

### Solution 09: Letter Triangle

```js
const assert = require('node:assert/strict');

const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';

function letterTriangle(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      line = line + ALPHABET[column - 1]; // columns start at 1, string positions at 0
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(letterTriangle(3), ['A', 'AB', 'ABC']);
assert.deepEqual(letterTriangle(1), ['A']);
assert.deepEqual(letterTriangle(0), []);
assert.equal(letterTriangle(26)[25], ALPHABET); // additional test: the last row is the whole alphabet
console.log('Solution 09: all tests passed');
```

**Approach:** Same shape as Problem 03. The letter for a column comes from the string `ALPHABET`. Column 1 needs the letter at position 0, so the position is `column - 1`.

**Dry run:** the call `letterTriangle(3)`, row 3.

| `column` | position `column - 1` | `ALPHABET[position]` | `line` |
|---|---|---|---|
| 1 | 0 | `'A'` | `'A'` |
| 2 | 1 | `'B'` | `'AB'` |
| 3 | 2 | `'C'` | `'ABC'` |

**Time complexity:** O(rows²). One inner pass per letter.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary. The `ALPHABET` constant is a fixed 26 characters.

**Edge cases:** With 27 rows the position 26 would be past the end of the string and give `undefined`; the constraint `rows <= 26` avoids that (Problem 27 handles wrapping).

**Additional test:** `letterTriangle(26)[25]` is the whole alphabet (also asserted above).

### Solution 10: Checkerboard

```js
const assert = require('node:assert/strict');

function checkerboard(rows, columns) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= columns; column++) {
      if ((row + column) % 2 === 0) {
        line = line + '#';
      } else {
        line = line + '.';
      }
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(checkerboard(2, 3), ['#.#', '.#.']);
assert.deepEqual(checkerboard(3, 2), ['#.', '.#', '#.']);
assert.deepEqual(checkerboard(0, 5), []);
assert.deepEqual(checkerboard(1, 1), ['#']); // additional test: the smallest board
console.log('Solution 10: all tests passed');
```

**Approach:** The inner loop visits every column, because the rule is about each cell. The cell is `#` when `row + column` is even. Both neighbours of a cell, to the right and below, have a sum that is one higher, so they get the other symbol, and the board alternates.

**Dry run:** the call `checkerboard(2, 3)`.

| `row` | `column` | `row + column` | even? | added | `line` |
|---|---|---|---|---|---|
| 1 | 1 | 2 | yes | `#` | `#` |
| 1 | 2 | 3 | no | `.` | `#.` |
| 1 | 3 | 4 | yes | `#` | `#.#` |
| 2 | 1 | 3 | no | `.` | `.` |
| 2 | 2 | 4 | yes | `#` | `.#` |
| 2 | 3 | 5 | no | `.` | `.#.` |

**Time complexity:** O(rows * columns). One test per cell.

**Space complexity:** O(rows * columns) for the returned lines; O(columns) auxiliary.

**Edge cases:** 0 rows gives `[]`. With 0 columns every line is empty (`''`). A 1 by 1 board is `['#']`, since `1 + 1` is even.

**Additional test:** `checkerboard(1, 1)` returns `['#']` (also asserted above).

### Solution 11: Pyramid

```js
const assert = require('node:assert/strict');

function pyramid(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let space = 1; space <= rows - row; space++) {
      line = line + ' ';
    }
    for (let star = 1; star <= 2 * row - 1; star++) {
      line = line + '*';
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(pyramid(3), ['  *', ' ***', '*****']);
assert.deepEqual(pyramid(1), ['*']);
assert.deepEqual(pyramid(0), []);
assert.deepEqual(pyramid(4), ['   *', '  ***', ' *****', '*******']); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** The difference method gives both formulas. Stars: 1, 3, 5, 7 goes up by 2, so `2 * row`, minus 1 to make row 1 give 1: `2 * row - 1`. Spaces: 3, 2, 1, 0 goes down by 1, so `-row`, plus `rows` to make row 1 give `rows - 1`: `rows - row`. The line has two pieces in picture order, so there are two inner loops, spaces first.

**Dry run:** the call `pyramid(3)`, where `·` stands for a space.

| `row` | spaces: `rows - row` | stars: `2 * row - 1` | `line` |
|---|---|---|---|
| 1 | 2 | 1 | `··*` |
| 2 | 1 | 3 | `·***` |
| 3 | 0 | 5 | `*****` |

**Time complexity:** O(rows²). Row `r` takes `rows + r - 1` inner passes, so the total is about `1.5 * rows²`, which is O(rows²).

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary for the line.

**Edge cases:** With 1 row the space loop runs 0 times. With 0 rows the result is `[]`.

**Additional test:** `pyramid(4)` ends with `'*******'` and starts with `'   *'` (also asserted above).

#### Improved approach: build each piece with `repeat`

```js
const assert = require('node:assert/strict');

function pyramid(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    lines.push(' '.repeat(rows - row) + '*'.repeat(2 * row - 1));
  }
  return lines;
}

assert.deepEqual(pyramid(3), ['  *', ' ***', '*****']);
assert.deepEqual(pyramid(1), ['*']);
assert.deepEqual(pyramid(0), []);
console.log('Improved: all tests passed');
```

**Trade-offs:** The two inner loops become two `repeat` calls, so the code is shorter and the formulas stand out. The number of characters made is the same, so the time is still O(rows²). Keep the loop version for patterns where each cell can differ (numbers, letters, hollow shapes), because `repeat` can only repeat one thing.

### Solution 12: Inverted Pyramid

```js
const assert = require('node:assert/strict');

function invertedPyramid(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let space = 1; space <= row - 1; space++) {
      line = line + ' ';
    }
    for (let star = 1; star <= 2 * (rows - row) + 1; star++) {
      line = line + '*';
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(invertedPyramid(3), ['*****', ' ***', '  *']);
assert.deepEqual(invertedPyramid(1), ['*']);
assert.deepEqual(invertedPyramid(0), []);
assert.deepEqual(invertedPyramid(4), ['*******', ' *****', '  ***', '   *']); // additional test
console.log('Solution 12: all tests passed');
```

**Approach:** Spaces go 0, 1, 2, ... so they are `row - 1`. Stars go down by 2 and end at 1: `2 * (rows - row) + 1`. At row 1 that is `2 * rows - 1`, the widest line, and on the last row it is 1. The loops are the same two as in Problem 11 with the new limits.

**Dry run:** the call `invertedPyramid(3)`, where `·` stands for a space.

| `row` | spaces: `row - 1` | stars: `2 * (rows - row) + 1` | `line` |
|---|---|---|---|
| 1 | 0 | 5 | `*****` |
| 2 | 1 | 3 | `·***` |
| 3 | 2 | 1 | `··*` |

**Time complexity:** O(rows²). Each row makes about `rows + (rows - row)` characters.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** 1 row gives `['*']`. The last line is spaces and one star, never spaces alone.

**Additional test:** `invertedPyramid(4)` returns `['*******', ' *****', '  ***', '   *']` (also asserted above).

### Solution 13: Letter H

```js
const assert = require('node:assert/strict');

function letterH(size) {
  const middle = (size + 1) / 2;
  const lines = [];
  for (let row = 1; row <= size; row++) {
    let line = '';
    for (let column = 1; column <= size; column++) {
      if (column === 1 || column === size || row === middle) {
        line = line + '*';
      } else {
        line = line + ' ';
      }
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(letterH(5), ['*   *', '*   *', '*****', '*   *', '*   *']);
assert.deepEqual(letterH(3), ['* *', '***', '* *']);
assert.deepEqual(letterH(1), ['*']);
assert.equal(letterH(21)[10], '*'.repeat(21)); // additional test: row 11 is the crossbar of the largest letter
console.log('Solution 13: all tests passed');
```

**Approach:** A hollow-style cell rule. The inner loop visits every column, and three questions decide each cell: is it in the first column, in the last column, or in the middle row? The middle row index is worked out once, before the loops. The last cell of every line is always a star (`column === size`), so no line ends with a space.

**Dry run:** the call `letterH(3)`, where `middle` is `(3 + 1) / 2 = 2`.

| `row` | `row === 2`? | `*` at columns | `line` |
|---|---|---|---|
| 1 | no | 1 and 3 (column 2 fails all three tests) | `* *` |
| 2 | yes | 1, 2 and 3 | `***` |
| 3 | no | 1 and 3 | `* *` |

**Time complexity:** O(size²). One test per cell.

**Space complexity:** O(size²) for the returned lines; O(size) auxiliary.

**Edge cases:** For `size` 1, `middle` is 1, and the single cell is a star three times over. An even size would make `middle` a fraction such as 2.5 that no row equals, which is why the constraint says odd.

**Additional test:** `letterH(21)[10]` is 21 stars, the crossbar (also asserted above).

### Solution 14: Inverted Number Triangle

```js
const assert = require('node:assert/strict');

function invertedNumberTriangle(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= rows - row + 1; column++) {
      if (column > 1) {
        line = line + ' ';
      }
      line = line + column;
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(invertedNumberTriangle(4), ['1 2 3 4', '1 2 3', '1 2', '1']);
assert.deepEqual(invertedNumberTriangle(1), ['1']);
assert.deepEqual(invertedNumberTriangle(0), []);
assert.deepEqual(invertedNumberTriangle(2), ['1 2', '1']); // additional test
console.log('Solution 14: all tests passed');
```

**Approach:** The row length shrinks as in Problem 04, so the inner loop runs `rows - row + 1` times. The inner counter is the number to write, as in Problem 07, so every row starts again at 1. A space goes before every number except the first.

**Dry run:** the call `invertedNumberTriangle(3)`.

| `row` | inner loop runs `rows - row + 1` times | `line` |
|---|---|---|
| 1 | 3 | `'1 2 3'` |
| 2 | 2 | `'1 2'` |
| 3 | 1 | `'1'` |

**Time complexity:** O(rows²). The inner body runs rows + (rows - 1) + ... + 1 times.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** The last row is `'1'` with no space. 0 rows gives `[]`.

**Additional test:** `invertedNumberTriangle(2)` returns `['1 2', '1']` (also asserted above).

### Solution 15: Floyd's Triangle

```js
const assert = require('node:assert/strict');

function floydsTriangle(rows) {
  const lines = [];
  let next = 1; // about the whole picture, so it is created before the outer loop
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      if (column > 1) {
        line = line + ' ';
      }
      line = line + next;
      next = next + 1;
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(floydsTriangle(4), ['1', '2 3', '4 5 6', '7 8 9 10']);
assert.deepEqual(floydsTriangle(1), ['1']);
assert.deepEqual(floydsTriangle(0), []);
assert.equal(floydsTriangle(5)[4], '11 12 13 14 15'); // additional test: the last number is 1 + 2 + 3 + 4 + 5
console.log('Solution 15: all tests passed');
```

**Approach:** `next` is the next number to write. It is about the whole picture, not one row, so it is created **before** the outer loop, where a row cannot reset it. `line` is about one row, so it stays inside the outer loop. Each number is written and then `next` goes up by 1.

**Dry run:** the call `floydsTriangle(3)`.

| `row` | `column` | number written | `line` | `next` after |
|---|---|---|---|---|
| 1 | 1 | 1 | `'1'` | 2 |
| 2 | 1 | 2 | `'2'` | 3 |
| 2 | 2 | 3 | `'2 3'` | 4 |
| 3 | 1 | 4 | `'4'` | 5 |
| 3 | 2 | 5 | `'4 5'` | 6 |
| 3 | 3 | 6 | `'4 5 6'` | 7 |

**Time complexity:** O(rows²). One inner pass per number written, `rows * (rows + 1) / 2` in all.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** 0 rows gives `[]`. Moving `let next = 1;` into the outer body would reset it on every row and give `1`, `1 2`, `1 2 3`.

**Additional test:** `floydsTriangle(5)[4]` is `'11 12 13 14 15'` (also asserted above).

### Solution 16: Binary Triangle

```js
const assert = require('node:assert/strict');

function binaryTriangle(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      if ((row + column) % 2 === 0) {
        line = line + '1';
      } else {
        line = line + '0';
      }
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(binaryTriangle(4), ['1', '01', '101', '0101']);
assert.deepEqual(binaryTriangle(1), ['1']);
assert.deepEqual(binaryTriangle(0), []);
assert.equal(binaryTriangle(6)[5], '010101'); // additional test: row 6 starts with 0 because 6 + 1 is odd
console.log('Solution 16: all tests passed');
```

**Approach:** The count rule says row `r` has `r` cells, so the inner loop runs to `row`. The cell rule picks the digit from the parity of `row + column`, exactly as in the checkerboard.

**Dry run:** the call `binaryTriangle(3)`.

| `row` | `column` | `row + column` | even? | added | `line` |
|---|---|---|---|---|---|
| 1 | 1 | 2 | yes | `1` | `1` |
| 2 | 1 | 3 | no | `0` | `0` |
| 2 | 2 | 4 | yes | `1` | `01` |
| 3 | 1 | 4 | yes | `1` | `1` |
| 3 | 2 | 5 | no | `0` | `10` |
| 3 | 3 | 6 | yes | `1` | `101` |

**Time complexity:** O(rows²). One test per cell, `rows * (rows + 1) / 2` cells.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** 0 rows gives `[]`. Every row ends in `1`, because the last cell has `column` equal to `row`.

**Additional test:** `binaryTriangle(6)[5]` is `'010101'` (also asserted above).

### Solution 17: Fix the Leaning Pyramid

```js
const assert = require('node:assert/strict');

function centredPyramid(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let space = 1; space <= rows - row; space++) { // was: space <= row
      line = line + ' ';
    }
    for (let star = 1; star <= 2 * row - 1; star++) {
      line = line + '*';
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(centredPyramid(3), ['  *', ' ***', '*****']);
assert.deepEqual(centredPyramid(1), ['*']);
assert.deepEqual(centredPyramid(0), []);
assert.equal(centredPyramid(4)[0], '   *'); // additional test: 3 spaces before the top star
console.log('Solution 17: all tests passed');
```

**Approach:** Compare the buggy output `[' *', '  ***', '   *****']` with the expected `['  *', ' ***', '*****']`. The **first wrong line** is line 1: it has 1 space where 2 are needed. The star counts (1, 3, 5) are right in every line, so the second loop is fine and the bug is in the first. The code used `row` as the space count, which gives 1, 2, 3. A centred pyramid needs the spaces to fall, 2, 1, 0, which is `rows - row`.

**Dry run:** the buggy and the fixed space count for `centredPyramid(3)`.

| `row` | buggy spaces: `row` | correct spaces: `rows - row` | stars: `2 * row - 1` | correct `line` (`·` = space) |
|---|---|---|---|---|
| 1 | 1 | 2 | 1 | `··*` |
| 2 | 2 | 1 | 3 | `·***` |
| 3 | 3 | 0 | 5 | `*****` |

**Time complexity:** O(rows²), the same as Problem 11.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** For 1 row the buggy code returns `[' *']`, a line with a leading space, so even the smallest test catches the bug. 0 rows gives `[]`.

**Additional test:** `centredPyramid(4)[0]` is `'   *'` (also asserted above).

### Solution 18: Stars in a Pyramid

```js
const assert = require('node:assert/strict');

function pyramidStarCount(rows) {
  let stars = 0;
  for (let row = 1; row <= rows; row++) {
    for (let star = 1; star <= 2 * row - 1; star++) {
      stars = stars + 1;
    }
  }
  return stars;
}

assert.equal(pyramidStarCount(3), 9);
assert.equal(pyramidStarCount(1), 1);
assert.equal(pyramidStarCount(0), 0);
assert.equal(pyramidStarCount(10), 100); // additional test: 10 * 10
console.log('Solution 18: all tests passed');
```

**Approach:** The loops are the star loops of Problem 11, but instead of adding a character to a text they add 1 to a counter. `stars` is about the whole job, so it lives before the loops. The totals for 1 to 5 rows are 1, 4, 9, 16, 25, which are `rows * rows`.

**Dry run:** the call `pyramidStarCount(3)`.

| `row` | inner passes `2 * row - 1` | `stars` afterwards |
|---|---|---|
| start | | 0 |
| 1 | 1 | 1 |
| 2 | 3 | 4 |
| 3 | 5 | 9 |

**Time complexity:** O(rows²). The inner body runs once per star, which is `rows * rows` times.

**Space complexity:** O(1) auxiliary. Two counters, and no text.

**Edge cases:** 0 rows returns 0 because the loop never runs.

**Additional test:** `pyramidStarCount(10)` is `100` (also asserted above).

#### Improved approach: a formula

```js
const assert = require('node:assert/strict');

function pyramidStarCount(rows) {
  return rows * rows;
}

assert.equal(pyramidStarCount(3), 9);
assert.equal(pyramidStarCount(0), 0);
assert.equal(pyramidStarCount(1000), 1000000);
console.log('Improved: all tests passed');
```

**Trade-offs:** The formula takes O(1) time. It is right because each new row adds the next odd number, and a square grows by an odd number: `n * n + (2n + 1) = (n + 1) * (n + 1)`. Use the loop version when you are not sure of a formula, and use the loop's answers to *test* the formula, as the assertions here do.

### Solution 19: Diagonal Numbers

```js
const assert = require('node:assert/strict');

function diagonalNumbers(size) {
  const lines = [];
  for (let row = 1; row <= size; row++) {
    let line = '';
    for (let space = 1; space <= row - 1; space++) {
      line = line + ' ';
    }
    line = line + row;
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(diagonalNumbers(3), ['1', ' 2', '  3']);
assert.deepEqual(diagonalNumbers(1), ['1']);
assert.deepEqual(diagonalNumbers(0), []);
assert.equal(diagonalNumbers(9)[8], '        9'); // additional test: 8 spaces, then 9
console.log('Solution 19: all tests passed');
```

**Approach:** Position first, content second. The space loop pushes the digit to column `row`. Then the row number is added once, as the last character, so the line cannot end in a space.

**Dry run:** the call `diagonalNumbers(3)`, where `·` stands for a space.

| `row` | spaces: `row - 1` | digit added | `line` |
|---|---|---|---|
| 1 | 0 | 1 | `1` |
| 2 | 1 | 2 | `·2` |
| 3 | 2 | 3 | `··3` |

**Time complexity:** O(size²). Row `r` writes `r` characters.

**Space complexity:** O(size²) for the returned lines; O(size) auxiliary.

**Edge cases:** 0 rows gives `[]`. Row 1 has no space loop passes.

**Additional test:** `diagonalNumbers(9)[8]` is eight spaces then `'9'` (also asserted above).

### Solution 20: Letter Rows

```js
const assert = require('node:assert/strict');

const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';

function letterRows(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    const letter = ALPHABET[row - 1]; // once per row, so it is chosen before the inner loop
    let line = '';
    for (let column = 1; column <= row; column++) {
      line = line + letter;
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(letterRows(3), ['A', 'BB', 'CCC']);
assert.deepEqual(letterRows(1), ['A']);
assert.deepEqual(letterRows(0), []);
assert.equal(letterRows(26)[25], 'Z'.repeat(26)); // additional test: the last row
console.log('Solution 20: all tests passed');
```

**Approach:** The letter depends only on the row, so it is looked up once at the top of the outer body: row 1 uses position 0, row 3 uses position 2. The inner loop runs `row` times and adds the same letter every pass.

**Dry run:** the call `letterRows(3)`.

| `row` | position `row - 1` | `letter` | inner passes | `line` |
|---|---|---|---|---|
| 1 | 0 | `A` | 1 | `A` |
| 2 | 1 | `B` | 2 | `BB` |
| 3 | 2 | `C` | 3 | `CCC` |

**Time complexity:** O(rows²). One inner pass per letter written.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** 0 rows gives `[]`. More than 26 rows would read past the end of the string and give `undefined`, so the constraint stops at 26.

**Additional test:** `letterRows(26)[25]` is 26 copies of `'Z'` (also asserted above).

### Solution 21: Diamond

```js
const assert = require('node:assert/strict');

function diamondRow(size, row) {
  let line = '';
  for (let space = 1; space <= size - row; space++) {
    line = line + ' ';
  }
  for (let star = 1; star <= 2 * row - 1; star++) {
    line = line + '*';
  }
  return line;
}

function diamond(size) {
  const lines = [];
  for (let row = 1; row <= size; row++) {
    lines.push(diamondRow(size, row)); // growing half, widest row included
  }
  for (let row = size - 1; row >= 1; row--) {
    lines.push(diamondRow(size, row)); // shrinking half, starting below the widest row
  }
  return lines;
}

assert.deepEqual(diamond(3), ['  *', ' ***', '*****', ' ***', '  *']);
assert.deepEqual(diamond(2), [' *', '***', ' *']);
assert.deepEqual(diamond(1), ['*']);
assert.deepEqual(diamond(0), []);
assert.equal(diamond(10).length, 19); // additional test: 2 * size - 1 lines
console.log('Solution 21: all tests passed');
```

**Approach:** The helper builds one pyramid line from the size and the row number. The first loop counts up to `size`. The second loop counts **down** from `size - 1`, so it reuses the lines above the widest one in reverse order and never repeats the widest.

**Dry run:** the call `diamond(3)`, where `·` stands for a space.

| Line pushed | Loop | `row` | spaces `size - row` | stars `2 * row - 1` | line |
|---|---|---|---|---|---|
| 1 | first | 1 | 2 | 1 | `··*` |
| 2 | first | 2 | 1 | 3 | `·***` |
| 3 | first | 3 | 0 | 5 | `*****` |
| 4 | second | 2 | 1 | 3 | `·***` |
| 5 | second | 1 | 2 | 1 | `··*` |

**Time complexity:** O(size²). There are `2 * size - 1` lines of at most `2 * size - 1` characters.

**Space complexity:** O(size²) for the returned lines; O(size) auxiliary for one line.

**Edge cases:** `size` 1: the first loop pushes one line, and the second loop starts at 0, so it does not run. `size` 0: neither loop runs and the result is `[]`.

**Additional test:** `diamond(10).length` is `19` (also asserted above).

#### Improved approach: one loop and the distance from the middle

```js
const assert = require('node:assert/strict');

function diamond(size) {
  const lines = [];
  for (let row = 1; row <= 2 * size - 1; row++) {
    const distance = Math.abs(size - row); // 0 on the widest row, growing toward the edges
    let line = '';
    for (let space = 1; space <= distance; space++) {
      line = line + ' ';
    }
    for (let star = 1; star <= 2 * (size - distance) - 1; star++) {
      line = line + '*';
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(diamond(3), ['  *', ' ***', '*****', ' ***', '  *']);
assert.deepEqual(diamond(1), ['*']);
assert.deepEqual(diamond(0), []);
console.log('Improved: all tests passed');
```

**Trade-offs:** One loop covers all `2 * size - 1` lines, and the mirror is built into the formula, so there is no second loop to start at the wrong row. The cost is that the formulas are a little harder to read, and a reader must trust the distance idea. Keep the helper version when the two halves differ (Problem 32 reuses its helper).

### Solution 22: Framed Box

```js
const assert = require('node:assert/strict');

function framedBox(rows, columns, border, fill) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= columns; column++) {
      const onBorder = row === 1 || row === rows || column === 1 || column === columns;
      if (onBorder) {
        line = line + border;
      } else {
        line = line + fill;
      }
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(framedBox(3, 4, '#', '.'), ['####', '#..#', '####']);
assert.deepEqual(framedBox(3, 5, '*', ' '), ['*****', '*   *', '*****']);
assert.deepEqual(framedBox(4, 2, 'o', 'x'), ['oo', 'oo', 'oo', 'oo']);
assert.deepEqual(framedBox(3, 3, '@', '.'), ['@@@', '@.@', '@@@']); // additional test
assert.deepEqual(framedBox(1, 3, '+', '-'), ['+++']); // edge case: one row is all border
console.log('Solution 22: all tests passed');
```

**Approach:** A cell rule: the inner loop visits every column, and `onBorder` is true when the cell is in an edge row or an edge column. The symbols come in as parameters, so the same code draws any box. The last cell of every row is on the border, so no line ends with a fill space.

**Dry run:** the call `framedBox(3, 4, '#', '.')`, row 2 only.

| `column` | `row === 1` | `row === 3` | `column === 1` | `column === 4` | `onBorder` | `line` |
|---|---|---|---|---|---|---|
| 1 | no | no | yes | no | yes | `#` |
| 2 | no | no | no | no | no | `#.` |
| 3 | no | no | no | no | no | `#..` |
| 4 | no | no | no | yes | yes | `#..#` |

Rows 1 and 3 are all border (an edge-row test is true for every column), so they are `####`.

**Time complexity:** O(rows * columns). One test per cell.

**Space complexity:** O(rows * columns) for the returned lines; O(columns) auxiliary.

**Edge cases:** With 1 row or 1 or 2 columns every cell is on the border, so `fill` never appears.

**Additional test:** `framedBox(3, 3, '@', '.')` returns `['@@@', '@.@', '@@@']` (also asserted above).

### Solution 23: Hollow Right Triangle

```js
const assert = require('node:assert/strict');

function hollowRightTriangle(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      if (column === 1 || column === row || row === rows) {
        line = line + '*';
      } else {
        line = line + ' ';
      }
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(hollowRightTriangle(5), ['*', '**', '* *', '*  *', '*****']);
assert.deepEqual(hollowRightTriangle(2), ['*', '**']);
assert.deepEqual(hollowRightTriangle(0), []);
assert.deepEqual(hollowRightTriangle(4), ['*', '**', '* *', '****']); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** The count rule gives the length of each line (`row` cells), and a cell test chooses between a star and a space. The three edges of the triangle are the three tests: the first column, the last cell of the row (`column === row`) and the last row. A cell that passes none of them is inside the outline.

**Dry run:** the call `hollowRightTriangle(4)`, row 3.

| `column` | `column === 1` | `column === row` (3) | `row === rows` (4)? | added | `line` |
|---|---|---|---|---|---|
| 1 | yes | no | no | `*` | `*` |
| 2 | no | no | no | space | `* ` |
| 3 | no | yes | no | `*` | `* *` |

Row 4 is the base: the third test is true for every cell, so it is `****`.

**Time complexity:** O(rows²). One test per cell.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** Rows 1 and 2 have no inside cell. A triangle of 1 row is a single star, which is also its own base.

**Additional test:** `hollowRightTriangle(4)` returns `['*', '**', '* *', '****']` (also asserted above).

### Solution 24: X Shape

```js
const assert = require('node:assert/strict');

function xShape(size) {
  const lines = [];
  for (let row = 1; row <= size; row++) {
    let line = '';
    for (let column = 1; column <= size; column++) {
      if (column === row || column === size + 1 - row) {
        line = line + '*';
      } else {
        line = line + '.';
      }
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(xShape(5), ['*...*', '.*.*.', '..*..', '.*.*.', '*...*']);
assert.deepEqual(xShape(3), ['*.*', '.*.', '*.*']);
assert.deepEqual(xShape(1), ['*']);
assert.equal(xShape(21)[10], '..........*..........'); // additional test: the crossing row
console.log('Solution 24: all tests passed');
```

**Approach:** Every cell is tested against both diagonals. On the main diagonal the column equals the row. On the other diagonal the column and row add up to `size + 1` (row 1 pairs with column `size`, row 2 with `size - 1`), so the column is `size + 1 - row`. In the middle row both tests are true at the same cell, which is why odd sizes show a single middle star.

**Dry run:** the call `xShape(3)`.

| `row` | `column === row` at | `column === 4 - row` at | `line` |
|---|---|---|---|
| 1 | column 1 | column 3 | `*.*` |
| 2 | column 2 | column 2 | `.*.` |
| 3 | column 3 | column 1 | `*.*` |

**Time complexity:** O(size²). One test per cell.

**Space complexity:** O(size²) for the returned lines; O(size) auxiliary.

**Edge cases:** `size` 1 has one cell on both diagonals. For an even size the diagonals would never share a cell and the picture would have two middle rows, which is why the constraint says odd.

**Additional test:** `xShape(21)[10]` is ten dots, a star, ten dots (also asserted above).

### Solution 25: Plus Sign

```js
const assert = require('node:assert/strict');

function plusSign(size) {
  const middle = (size + 1) / 2;
  const lines = [];
  for (let row = 1; row <= size; row++) {
    let line = '';
    for (let column = 1; column <= size; column++) {
      if (row === middle || column === middle) {
        line = line + '*';
      } else {
        line = line + '.';
      }
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(plusSign(5), ['..*..', '..*..', '*****', '..*..', '..*..']);
assert.deepEqual(plusSign(3), ['.*.', '***', '.*.']);
assert.deepEqual(plusSign(1), ['*']);
assert.equal(plusSign(7)[0], '...*...'); // additional test: the top arm of a size-7 plus
console.log('Solution 25: all tests passed');
```

**Approach:** The middle index of `size` odd rows (or columns) is `(size + 1) / 2`: 3 for 5 rows. It is worked out once before the loops. A cell is a star when its row or its column is the middle one. A square is as wide as it is tall, so the same `middle` serves both tests.

**Dry run:** the call `plusSign(3)`, where `middle` is `(3 + 1) / 2 = 2`.

| `row` | `row === 2`? | `column === 2` at | `line` |
|---|---|---|---|
| 1 | no | column 2 | `.*.` |
| 2 | yes (all columns) | every column | `***` |
| 3 | no | column 2 | `.*.` |

**Time complexity:** O(size²). One test per cell.

**Space complexity:** O(size²) for the returned lines; O(size) auxiliary.

**Edge cases:** For `size` 1 the middle is 1 and the single cell is a star.

**Additional test:** `plusSign(7)[0]` is `'...*...'` (also asserted above).

### Solution 26: Palindrome Number Pyramid

```js
const assert = require('node:assert/strict');

function palindromePyramid(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let space = 1; space <= rows - row; space++) {
      line = line + ' ';
    }
    for (let up = 1; up <= row; up++) {
      line = line + up;
    }
    for (let down = row - 1; down >= 1; down--) {
      line = line + down;
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(palindromePyramid(4), ['   1', '  121', ' 12321', '1234321']);
assert.deepEqual(palindromePyramid(1), ['1']);
assert.deepEqual(palindromePyramid(0), []);
assert.equal(palindromePyramid(9)[8], '12345678987654321'); // additional test: the widest row
console.log('Solution 26: all tests passed');
```

**Approach:** A line has three pieces: spaces, a count up and a count down. The up loop writes 1 to `row`. The down loop starts one below the top, at `row - 1`, and counts down to 1 with `down--`, so the top number is written only once. Together the two loops write `row + (row - 1) = 2 * row - 1` digits, which is why the spaces are `rows - row`, as in the star pyramid.

**Dry run:** the call `palindromePyramid(3)`, where `·` stands for a space.

| `row` | spaces `rows - row` | up loop writes | down loop writes | `line` |
|---|---|---|---|---|
| 1 | 2 | 1 | nothing (starts at 0) | `··1` |
| 2 | 1 | 1 2 | 1 | `·121` |
| 3 | 0 | 1 2 3 | 2 1 | `12321` |

**Time complexity:** O(rows²). Each row writes `rows + row - 1` characters.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** On row 1 the down loop starts at 0 and does nothing, so the row is just `1`. For `rows` above 9 the numbers would have two digits and the picture would not be a digit palindrome.

**Additional test:** `palindromePyramid(9)[8]` is `'12345678987654321'` (also asserted above).

### Solution 27: Letters That Wrap Around

```js
const assert = require('node:assert/strict');

const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';

function wrappingLetters(rows) {
  const lines = [];
  let used = 0; // letters written so far, across all rows
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let column = 1; column <= row; column++) {
      line = line + ALPHABET[used % 26]; // % 26 wraps the position back to 0 after 25
      used = used + 1;
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(wrappingLetters(4), ['A', 'BC', 'DEF', 'GHIJ']);
assert.deepEqual(wrappingLetters(7), ['A', 'BC', 'DEF', 'GHIJ', 'KLMNO', 'PQRSTU', 'VWXYZAB']);
assert.deepEqual(wrappingLetters(0), []);
assert.equal(wrappingLetters(30)[29].length, 30); // additional test: the longest row, wrapped more than once
console.log('Solution 27: all tests passed');
```

**Approach:** `used` counts the letters written in total, so it is created before the outer loop and never reset. The letter at any moment is the one at position `used % 26`. The remainder is `used` itself while it is below 26, and after 25 it starts again from 0, so `Z` is followed by `A`.

**Dry run:** the call `wrappingLetters(7)`, row 7 only (21 letters were written before it).

| `column` | `used` before | `used % 26` | letter | `line` |
|---|---|---|---|---|
| 1 | 21 | 21 | `V` | `V` |
| 2 | 22 | 22 | `W` | `VW` |
| 3 | 23 | 23 | `X` | `VWX` |
| 4 | 24 | 24 | `Y` | `VWXY` |
| 5 | 25 | 25 | `Z` | `VWXYZ` |
| 6 | 26 | 0 | `A` | `VWXYZA` |
| 7 | 27 | 1 | `B` | `VWXYZAB` |

**Time complexity:** O(rows²). One inner pass per letter.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** 0 rows gives `[]`. Without `% 26` the position 26 would read past the end of the string and the line would contain `undefined`.

**Additional test:** `wrappingLetters(30)[29].length` is `30` (also asserted above).

### Solution 28: Hourglass

```js
const assert = require('node:assert/strict');

function hourglass(size) {
  const lines = [];
  for (let row = 1; row <= 2 * size - 1; row++) {
    const distance = Math.abs(size - row); // 0 on the middle line
    let line = '';
    for (let space = 1; space <= size - 1 - distance; space++) {
      line = line + ' ';
    }
    for (let star = 1; star <= 2 * distance + 1; star++) {
      line = line + '*';
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(hourglass(3), ['*****', ' ***', '  *', ' ***', '*****']);
assert.deepEqual(hourglass(2), ['***', ' *', '***']);
assert.deepEqual(hourglass(1), ['*']);
assert.deepEqual(hourglass(0), []);
assert.equal(hourglass(10).length, 19); // additional test: 2 * size - 1 lines
console.log('Solution 28: all tests passed');
```

**Approach:** The distance from the middle line is `Math.abs(size - row)`: the top and bottom lines are farthest (`size - 1`) and the middle line is at 0. The table for `size` 3 shows stars 5, 3, 1, 3, 5, which is `2 * distance + 1`, and spaces 0, 1, 2, 1, 0, which is `size - 1 - distance`. One loop covers both halves, because lines at the same distance look the same.

**Dry run:** the call `hourglass(3)`, where `·` stands for a space.

| `row` | `distance` | spaces `size - 1 - distance` | stars `2 * distance + 1` | `line` |
|---|---|---|---|---|
| 1 | 2 | 0 | 5 | `*****` |
| 2 | 1 | 1 | 3 | `·***` |
| 3 | 0 | 2 | 1 | `··*` |
| 4 | 1 | 1 | 3 | `·***` |
| 5 | 2 | 0 | 5 | `*****` |

**Time complexity:** O(size²). There are `2 * size - 1` lines, each with at most `2 * size - 1` characters.

**Space complexity:** O(size²) for the returned lines; O(size) auxiliary.

**Edge cases:** `size` 1 has one line (distance 0, no spaces, one star). `size` 0 makes the loop condition `row <= -1`, so the loop never runs.

**Additional test:** `hourglass(10).length` is `19` (also asserted above).

### Solution 29: Word Staircase

```js
const assert = require('node:assert/strict');

function wordStaircase(word) {
  const lines = [];
  for (let row = 1; row <= word.length; row++) {
    let line = '';
    for (let position = 0; position < row; position++) {
      line = line + word[position];
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(wordStaircase('cat'), ['c', 'ca', 'cat']);
assert.deepEqual(wordStaircase('a'), ['a']);
assert.deepEqual(wordStaircase(''), []);
assert.deepEqual(wordStaircase('dogs'), ['d', 'do', 'dog', 'dogs']); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** The number of rows is the length of the word. Line `row` copies the letters at positions 0 to `row - 1`, one at a time, so the shape is the right triangle of Problem 03, with letters taken from the word instead of stars.

**Dry run:** the call `wordStaircase('cat')`.

| `row` | positions read | letters added | `line` |
|---|---|---|---|
| 1 | 0 | `c` | `c` |
| 2 | 0, 1 | `c`, `a` | `ca` |
| 3 | 0, 1, 2 | `c`, `a`, `t` | `cat` |

**Time complexity:** O(n²) where `n` is the length of the word: line `r` copies `r` letters.

**Space complexity:** O(n²) for the returned lines; O(n) auxiliary for one line.

**Edge cases:** The empty word gives no rows, so `[]`. A one-letter word gives one line.

**Additional test:** `wordStaircase('dogs')` returns `['d', 'do', 'dog', 'dogs']` (also asserted above).

#### Improved approach: cut the prefix with `slice`

```js
const assert = require('node:assert/strict');

function wordStaircase(word) {
  const lines = [];
  for (let row = 1; row <= word.length; row++) {
    lines.push(word.slice(0, row)); // the first `row` letters
  }
  return lines;
}

assert.deepEqual(wordStaircase('cat'), ['c', 'ca', 'cat']);
assert.deepEqual(wordStaircase(''), []);
assert.deepEqual(wordStaircase('dogs'), ['d', 'do', 'dog', 'dogs']);
console.log('Improved: all tests passed');
```

**Trade-offs:** `slice(0, row)` is the same loop done by the engine, so the code is shorter and the total work is still O(n²). The loop version shows what a prefix is, and it keeps working when each letter needs a change as it is copied (for example, an upper-case first letter).

### Solution 30: Snake Numbers

```js
const assert = require('node:assert/strict');

function snakeNumbers(rows, columns) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    const first = (row - 1) * columns + 1;
    const last = row * columns;
    let line = '';
    if (row % 2 === 1) {
      for (let number = first; number <= last; number++) {
        if (number > first) {
          line = line + ' ';
        }
        line = line + number;
      }
    } else {
      for (let number = last; number >= first; number--) {
        if (number < last) {
          line = line + ' ';
        }
        line = line + number;
      }
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(snakeNumbers(3, 4), ['1 2 3 4', '8 7 6 5', '9 10 11 12']);
assert.deepEqual(snakeNumbers(2, 3), ['1 2 3', '6 5 4']);
assert.deepEqual(snakeNumbers(1, 1), ['1']);
assert.deepEqual(snakeNumbers(0, 3), []);
assert.deepEqual(snakeNumbers(4, 2), ['1 2', '4 3', '5 6', '8 7']); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** Every row holds a block of `columns` consecutive numbers, from `first` to `last`, which are worked out from the row number. The only thing that changes between rows is the direction. Odd rows count up from `first`; even rows count down from `last`. A space goes before every number except the first one *written*, which is `first` going up and `last` going down.

**Dry run:** the call `snakeNumbers(2, 3)`.

| `row` | `first` | `last` | direction | numbers written | `line` |
|---|---|---|---|---|---|
| 1 | 1 | 3 | up (odd) | 1, 2, 3 | `1 2 3` |
| 2 | 4 | 6 | down (even) | 6, 5, 4 | `6 5 4` |

**Time complexity:** O(rows * columns). One pass per number.

**Space complexity:** O(rows * columns) for the returned lines; O(columns) auxiliary.

**Edge cases:** One row or one column is fine: with 1 column every row has a single number. 0 rows gives `[]`.

**Additional test:** `snakeNumbers(4, 2)` returns `['1 2', '4 3', '5 6', '8 7']` (also asserted above).

### Solution 31: Hollow Pyramid

```js
const assert = require('node:assert/strict');

function hollowPyramid(rows) {
  const lines = [];
  for (let row = 1; row <= rows; row++) {
    let line = '';
    for (let space = 1; space <= rows - row; space++) {
      line = line + ' ';
    }
    for (let column = 1; column <= 2 * row - 1; column++) {
      if (row === rows || column === 1 || column === 2 * row - 1) {
        line = line + '*';
      } else {
        line = line + ' ';
      }
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(hollowPyramid(5), ['    *', '   * *', '  *   *', ' *     *', '*********']);
assert.deepEqual(hollowPyramid(3), ['  *', ' * *', '*****']);
assert.deepEqual(hollowPyramid(1), ['*']);
assert.deepEqual(hollowPyramid(0), []);
assert.deepEqual(hollowPyramid(2), [' *', '***']); // additional test: no inside cells at all
console.log('Solution 31: all tests passed');
```

**Approach:** The leading spaces are a count rule (`rows - row`, as in the pyramid). The part after them is a cell rule over the `2 * row - 1` cells of the line: a star on the first cell, the last cell, or anywhere on the base. Everything else is the hollow inside. The last cell is always a star, so no line ends with a space.

**Dry run:** the call `hollowPyramid(4)`, row 3 (1 leading space, 5 cells; `·` marks a space).

| `column` | `column === 1` | `column === 5` | `row === 4` | added |
|---|---|---|---|---|
| 1 | yes | no | no | `*` |
| 2 | no | no | no | `·` |
| 3 | no | no | no | `·` |
| 4 | no | no | no | `·` |
| 5 | no | yes | no | `*` |

With the 1 leading space the line is `·*···*`. Row 4 is the base, so the third test is true for all 7 cells: `*******`.

**Time complexity:** O(rows²). One test per cell, about `rows²` cells.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** Row 1 has one cell, which passes both edge tests. With 2 rows there is no inside cell, so the answer is `[' *', '***']`.

**Additional test:** `hollowPyramid(2)` returns `[' *', '***']` (also asserted above).

### Solution 32: Hollow Diamond

```js
const assert = require('node:assert/strict');

function hollowRow(size, row) {
  let line = '';
  for (let space = 1; space <= size - row; space++) {
    line = line + ' ';
  }
  for (let column = 1; column <= 2 * row - 1; column++) {
    if (column === 1 || column === 2 * row - 1) {
      line = line + '*';
    } else {
      line = line + ' ';
    }
  }
  return line;
}

function hollowDiamond(size) {
  const lines = [];
  for (let row = 1; row <= size; row++) {
    lines.push(hollowRow(size, row));
  }
  for (let row = size - 1; row >= 1; row--) {
    lines.push(hollowRow(size, row));
  }
  return lines;
}

assert.deepEqual(hollowDiamond(3), ['  *', ' * *', '*   *', ' * *', '  *']);
assert.deepEqual(hollowDiamond(2), [' *', '* *', ' *']);
assert.deepEqual(hollowDiamond(1), ['*']);
assert.deepEqual(hollowDiamond(0), []);
assert.equal(hollowDiamond(4)[3], '*     *'); // additional test: the widest line of size 4
console.log('Solution 32: all tests passed');
```

**Approach:** The helper `hollowRow` is the pyramid line with the inside blanked out: a star at the first and last cell, spaces between. The diamond then uses the same mirror as Problem 21: rows 1 to `size`, then `size - 1` down to 1. The helper keeps the hollow rule in one place.

**Dry run:** the call `hollowDiamond(3)`, where `·` marks a space.

| Line | `row` | spaces `size - row` | cells `2 * row - 1` | line |
|---|---|---|---|---|
| 1 | 1 | 2 | 1 (first = last) | `··*` |
| 2 | 2 | 1 | 3: star, space, star | `·*·*` |
| 3 | 3 | 0 | 5: star, 3 spaces, star | `*···*` |
| 4 | 2 | 1 | 3 | `·*·*` |
| 5 | 1 | 2 | 1 | `··*` |

**Time complexity:** O(size²). There are `2 * size - 1` lines with at most `2 * size - 1` characters each.

**Space complexity:** O(size²) for the returned lines; O(size) auxiliary.

**Edge cases:** For `size` 1 the first and last cell are the same cell, so one star appears, not two. `size` 0 gives `[]`.

**Additional test:** `hollowDiamond(4)[3]` is `'*     *'` (also asserted above).

### Solution 33: Butterfly

```js
const assert = require('node:assert/strict');

function butterflyRow(size, row) {
  let line = '';
  for (let star = 1; star <= row; star++) {
    line = line + '*';
  }
  for (let gap = 1; gap <= 2 * (size - row); gap++) {
    line = line + ' ';
  }
  for (let star = 1; star <= row; star++) {
    line = line + '*';
  }
  return line;
}

function butterfly(size) {
  const lines = [];
  for (let row = 1; row <= size; row++) {
    lines.push(butterflyRow(size, row));
  }
  for (let row = size - 1; row >= 1; row--) {
    lines.push(butterflyRow(size, row));
  }
  return lines;
}

assert.deepEqual(butterfly(3), ['*    *', '**  **', '******', '**  **', '*    *']);
assert.deepEqual(butterfly(2), ['*  *', '****', '*  *']);
assert.deepEqual(butterfly(1), ['**']);
assert.deepEqual(butterfly(0), []);
assert.equal(butterfly(5)[2].length, 10); // additional test: every line is 2 * size wide
console.log('Solution 33: all tests passed');
```

**Approach:** One line has three pieces in the order of the picture: the left wing (`row` stars), the gap (`2 * (size - row)` spaces) and the right wing (`row` stars). The gap shrinks by 2 per row, so the width `row + 2 * (size - row) + row = 2 * size` never changes. The lines are mirrored as in the diamond.

**Dry run:** the call `butterfly(3)`, where `·` marks a space.

| Line | `row` | left stars | gap `2 * (3 - row)` | right stars | line |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 4 | 1 | `*····*` |
| 2 | 2 | 2 | 2 | 2 | `**··**` |
| 3 | 3 | 3 | 0 | 3 | `******` |
| 4 | 2 | 2 | 2 | 2 | `**··**` |
| 5 | 1 | 1 | 4 | 1 | `*····*` |

**Time complexity:** O(size²). `2 * size - 1` lines of `2 * size` characters.

**Space complexity:** O(size²) for the returned lines; O(size) auxiliary.

**Edge cases:** For `size` 1 the single line has no gap: `'**'`. `size` 0 gives `[]`.

**Additional test:** `butterfly(5)[2].length` is `10` (also asserted above).

### Solution 34: Pascal Pyramid

```js
const assert = require('node:assert/strict');

function pascalPyramid(rows) {
  const lines = [];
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
    let line = ' '.repeat(2 * (rows - row)); // half a cell of indent per row of distance from the bottom
    for (let index = 0; index < current.length; index++) {
      line = line + String(current[index]).padStart(4); // each number in a cell 4 wide
    }
    lines.push(line);
    previous = current;
  }
  return lines;
}

assert.deepEqual(pascalPyramid(3), ['       1', '     1   1', '   1   2   1']);
assert.deepEqual(pascalPyramid(1), ['   1']);
assert.deepEqual(pascalPyramid(0), []);
assert.equal(pascalPyramid(7)[6], '   1   6  15  20  15   6   1'); // additional test: two-digit numbers
console.log('Solution 34: all tests passed');
```

**Approach:** Two jobs per row. The **arithmetic** builds `current` from `previous`, exactly as in the lesson. The **layout** turns `current` into one line: an indent of `2 * (rows - row)` spaces, then each number right-aligned in a cell 4 wide with `padStart(4)`. A fixed cell width keeps the columns straight whether a number has one digit or three, and the half-cell shift per row (2 spaces) makes each number sit between two numbers of the row below. `previous = current` carries the row to the next pass.

**Dry run:** the call `pascalPyramid(3)`, where `·` marks a space.

| `row` | `current` | indent `2 * (3 - row)` | cells (4 wide) | `line` |
|---|---|---|---|---|
| 1 | `[1]` | 4 | `···1` | `·······1` |
| 2 | `[1, 1]` | 2 | `···1`, `···1` | `·····1···1` |
| 3 | `[1, 2, 1]` | 0 | `···1`, `···2`, `···1` | `···1···2···1` |

**Time complexity:** O(rows²). Row `r` has `r` numbers, about `rows²` in all, and each number is handled a constant number of times.

**Space complexity:** O(rows²) for the returned lines (the text is 4 characters per number, plus indent); O(rows) auxiliary for `previous` and `current`.

**Edge cases:** 0 rows gives `[]`. 1 row gives `['   1']`, which has leading spaces from the cell. A number of 4 digits would overflow the cell, which is why the constraint stops at 10 rows.

**Additional test:** `pascalPyramid(7)[6]` is `'   1   6  15  20  15   6   1'` (also asserted above).

### Solution 35: Pascal Row in Place

```js
const assert = require('node:assert/strict');

function pascalRowInPlace(rowNumber) {
  const row = [1];
  for (let step = 2; step <= rowNumber; step++) {
    row.push(1); // the new last number
    for (let index = row.length - 2; index >= 1; index--) {
      row[index] = row[index] + row[index - 1]; // right to left: row[index - 1] is still the old value
    }
  }
  return row;
}

assert.deepEqual(pascalRowInPlace(5), [1, 4, 6, 4, 1]);
assert.deepEqual(pascalRowInPlace(4), [1, 3, 3, 1]);
assert.deepEqual(pascalRowInPlace(1), [1]);
assert.deepEqual(pascalRowInPlace(2), [1, 1]); // edge case: no inside numbers yet
assert.equal(pascalRowInPlace(30)[14], 77558760); // additional test: a middle number of row 30
console.log('Solution 35: all tests passed');
```

**Approach:** Only the previous row is ever needed, so a single array can be turned into the next row. Pushing a `1` makes room for the new last number. Each inside number of the new row equals its own old value plus the old value to its left. Going from right to left means `row[index - 1]` has not been updated yet when `row[index]` reads it. Going left to right would use a number that was already replaced.

**Dry run:** the call `pascalRowInPlace(4)`.

| `step` | after `push(1)` | `index` loop (right to left) | `row` at the end of the step |
|---|---|---|---|
| start | | | `[1]` |
| 2 | `[1, 1]` | from 0 down to 1: no pass | `[1, 1]` |
| 3 | `[1, 1, 1]` | `index` 1: `1 + 1 = 2` | `[1, 2, 1]` |
| 4 | `[1, 2, 1, 1]` | `index` 2: `1 + 2 = 3`; `index` 1: `2 + 1 = 3` | `[1, 3, 3, 1]` |

**Time complexity:** O(n²) where `n` is `rowNumber`: step `s` updates about `s` numbers.

**Space complexity:** O(n) for the single array (the answer itself); O(1) auxiliary beyond it, instead of O(n²) to keep all the rows.

**Edge cases:** Row 1 and row 2 need no updates. The numbers grow quickly (row 30 holds 77,558,760), but they are exact in JavaScript numbers at these sizes.

**Additional test:** `pascalRowInPlace(30)[14]` is `77558760` (also asserted above).

#### Alternative approach: keep the previous row (the lesson's way)

```js
const assert = require('node:assert/strict');

function pascalRowInPlace(rowNumber) {
  let previous = [1];
  for (let step = 2; step <= rowNumber; step++) {
    const current = [1];
    for (let index = 1; index < previous.length; index++) {
      current.push(previous[index - 1] + previous[index]);
    }
    current.push(1);
    previous = current;
  }
  return previous;
}

assert.deepEqual(pascalRowInPlace(5), [1, 4, 6, 4, 1]);
assert.deepEqual(pascalRowInPlace(1), [1]);
assert.deepEqual(pascalRowInPlace(2), [1, 1]);
console.log('Alternative: all tests passed');
```

**Trade-offs:** This version is easier to read, because each row is read from the old row and written to a new one, so the order of the updates cannot go wrong. It makes a new array per step (O(n) auxiliary space at any moment, and O(n²) of work either way). The in-place version trades a little readability for reusing one array.

### Solution 36: Concentric Squares

```js
const assert = require('node:assert/strict');

function concentricSquares(size) {
  const lines = [];
  for (let row = 1; row <= size; row++) {
    let line = '';
    for (let column = 1; column <= size; column++) {
      const ring = Math.min(row, column, size + 1 - row, size + 1 - column);
      line = line + ring;
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(concentricSquares(5), ['11111', '12221', '12321', '12221', '11111']);
assert.deepEqual(concentricSquares(4), ['1111', '1221', '1221', '1111']);
assert.deepEqual(concentricSquares(1), ['1']);
assert.deepEqual(concentricSquares(0), []);
assert.equal(concentricSquares(17)[8], '12345678987654321'); // additional test: the middle row
console.log('Solution 36: all tests passed');
```

**Approach:** There is no need to treat each ring separately. The four distances to the edges, counting the edge as 1, are `row`, `column`, `size + 1 - row` and `size + 1 - column`. A cell belongs to the ring of its **nearest** edge, so its digit is the minimum of the four. The border cells have a distance of 1, the next ring 2, and so on.

**Dry run:** the call `concentricSquares(3)`, row 2.

| `column` | top `row` | left `column` | bottom `4 - row` | right `4 - column` | `Math.min` | `line` |
|---|---|---|---|---|---|---|
| 1 | 2 | 1 | 2 | 3 | 1 | `1` |
| 2 | 2 | 2 | 2 | 2 | 2 | `12` |
| 3 | 2 | 3 | 2 | 1 | 1 | `121` |

Row 1 has a top distance of 1 in every column, so it is `111`. Row 3 gives `111` the same way.

**Time complexity:** O(size²). One `Math.min` per cell.

**Space complexity:** O(size²) for the returned lines; O(size) auxiliary.

**Edge cases:** For `size` 1 all four distances are 1. For an even size there is no single middle cell, and the innermost ring is a 2 by 2 block. A size above 17 would produce a ring number of 10, which has two characters.

**Additional test:** `concentricSquares(17)[8]` is `'12345678987654321'` (also asserted above).

### Solution 37: Star Wave

```js
const assert = require('node:assert/strict');

function starLine(column, height) {
  const cycleLength = 2 * (height - 1);
  const step = (column - 1) % cycleLength;
  if (step < height) {
    return step + 1; // going down: lines 1, 2, ..., height
  }
  return cycleLength - step + 1; // coming back up
}

function starWave(height, width) {
  const lines = [];
  for (let row = 1; row <= height; row++) {
    let line = '';
    for (let column = 1; column <= width; column++) {
      if (starLine(column, height) === row) {
        line = line + '*';
      } else {
        line = line + '.';
      }
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(starWave(3, 9), ['*...*...*', '.*.*.*.*.', '..*...*..']);
assert.deepEqual(starWave(2, 5), ['*.*.*', '.*.*.']);
assert.deepEqual(starWave(3, 1), ['*', '.', '.']);
assert.deepEqual(starWave(4, 7), ['*.....*', '.*...*.', '..*.*..', '...*...']); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** First, the star's line for a column. The wave goes down `height - 1` steps and up `height - 1` steps, so it repeats every `cycleLength = 2 * (height - 1)` columns. `(column - 1) % cycleLength` is the position inside the cycle, counted from 0. While that position is below `height` the star is going down, so its line is `step + 1`. After that it is coming back, and the line is `cycleLength - step + 1`. Then every cell asks: is this the star's line for my column?

**Dry run:** the call `starWave(3, 5)`, so `cycleLength` is 4.

| `column` | `step = (column - 1) % 4` | `step < 3`? | star line |
|---|---|---|---|
| 1 | 0 | yes | 1 |
| 2 | 1 | yes | 2 |
| 3 | 2 | yes | 3 |
| 4 | 3 | no | `4 - 3 + 1 = 2` |
| 5 | 0 | yes | 1 |

Line 1 has stars where the star line is 1 (columns 1, 5): `*...*`. Line 2: columns 2, 4: `.*.*.`. Line 3: column 3: `..*..`.

**Time complexity:** O(height * width). One helper call per cell.

**Space complexity:** O(height * width) for the returned lines; O(width) auxiliary.

**Edge cases:** `height` 2 has `cycleLength` 2: the star alternates between the two lines. `height` 1 would make `cycleLength` 0 and `%` would give `NaN`, which is why the constraint says at least 2.

**Additional test:** `starWave(4, 7)` returns `['*.....*', '.*...*.', '..*.*..', '...*...']` (also asserted above).

### Solution 38: First Wrong Row

```js
const assert = require('node:assert/strict');

function firstWrongRow(actual, expected) {
  const longest = Math.max(actual.length, expected.length);
  for (let index = 0; index < longest; index++) {
    if (actual[index] !== expected[index]) {
      return index + 1; // rows are counted from 1
    }
  }
  return 0;
}

assert.equal(firstWrongRow(['*', '**', '***'], ['*', '**', '**']), 3);
assert.equal(firstWrongRow(['*', '**'], ['*', '**']), 0);
assert.equal(firstWrongRow(['*'], ['*', '**']), 2);
assert.equal(firstWrongRow([], []), 0);
assert.equal(firstWrongRow(['**'], ['** ']), 1); // additional test: an invisible trailing space
console.log('Solution 38: all tests passed');
```

**Approach:** Look at every line position up to the longer array. `actual[index]` and `expected[index]` are strings, so `!==` compares them by their text. A missing line is `undefined`, which differs from every string, so a shorter array is caught at its first missing line without extra code. The first difference ends the function with `return`. If the loop finishes, nothing differed.

**Dry run:** the call `firstWrongRow(['*'], ['*', '**'])`.

| `index` | `actual[index]` | `expected[index]` | different? | result |
|---|---|---|---|---|
| 0 | `'*'` | `'*'` | no | continue |
| 1 | `undefined` | `'**'` | yes | `return 1 + 1`, which is 2 |

**Time complexity:** O(L * w) in the worst case, where `L` is the number of lines and `w` the line length, because comparing two lines can read every character. It stops at the first difference.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Two empty arrays give 0. A trailing space is a difference, so `'**'` against `'** '` reports row 1, which is exactly what makes this tool useful for finding invisible spaces.

**Additional test:** `firstWrongRow(['**'], ['** '])` is `1` (also asserted above).

### Solution 39: Center the Lines

```js
const assert = require('node:assert/strict');

function centerLines(lines) {
  let widest = 0;
  for (let index = 0; index < lines.length; index++) {
    if (lines[index].length > widest) {
      widest = lines[index].length;
    }
  }
  const centred = [];
  for (let index = 0; index < lines.length; index++) {
    const padding = Math.floor((widest - lines[index].length) / 2);
    centred.push(' '.repeat(padding) + lines[index]);
  }
  return centred;
}

assert.deepEqual(centerLines(['*', '***', '*****']), ['  *', ' ***', '*****']);
assert.deepEqual(centerLines(['ab', 'abcd']), [' ab', 'abcd']);
assert.deepEqual(centerLines(['abc', 'a']), ['abc', ' a']);
assert.deepEqual(centerLines([]), []);
const original = ['x', 'xxx'];
centerLines(original);
assert.deepEqual(original, ['x', 'xxx']); // additional test: the input array is not changed
console.log('Solution 39: all tests passed');
```

**Approach:** Two passes. The first finds `widest` with the largest-so-far pattern: start at 0 and replace it whenever a line is longer. The second builds a new array: each line gets `Math.floor((widest - length) / 2)` spaces in front. `floor` rounds an odd free space down, so the extra space is not added and there are no trailing spaces. A new array is returned, so the input is untouched.

**Dry run:** the call `centerLines(['ab', 'abcd'])`.

| Step | `lines[index]` | `widest` | `padding` | pushed |
|---|---|---|---|---|
| pass 1, index 0 | `'ab'` | 2 | | |
| pass 1, index 1 | `'abcd'` | 4 | | |
| pass 2, index 0 | `'ab'` | 4 | `floor((4 - 2) / 2) = 1` | `' ab'` |
| pass 2, index 1 | `'abcd'` | 4 | `floor(0 / 2) = 0` | `'abcd'` |

**Time complexity:** O(total characters). Each line is measured once and copied once.

**Space complexity:** O(total characters) for the new array; O(1) auxiliary beyond it.

**Edge cases:** An empty array has `widest` 0 and the second pass does nothing. A single line gets 0 padding. A line one shorter than the widest also gets 0 (the odd extra space is dropped).

**Additional test:** the original array is unchanged after the call (also asserted above).

### Solution 40: Side by Side

```js
const assert = require('node:assert/strict');

function sideBySide(left, right, gap) {
  let widest = 0;
  for (let index = 0; index < left.length; index++) {
    if (left[index].length > widest) {
      widest = left[index].length;
    }
  }
  const joined = [];
  for (let index = 0; index < left.length; index++) {
    const padding = widest - left[index].length + gap;
    joined.push(left[index] + ' '.repeat(padding) + right[index]);
  }
  return joined;
}

assert.deepEqual(sideBySide(['*', '**', '***'], ['###', '##', '#'], 2), ['*    ###', '**   ##', '***  #']);
assert.deepEqual(sideBySide(['ab'], ['cd'], 1), ['ab cd']);
assert.deepEqual(sideBySide([], [], 3), []);
assert.deepEqual(sideBySide(['a', 'bb'], ['x', 'y'], 0), ['a x', 'bby']); // additional test: gap 0
console.log('Solution 40: all tests passed');
```

**Approach:** The right picture must start in the same column on every line, so the left side is padded to a common width, the widest left line. For line `i` the padding is `widest - left[i].length` (to reach that width) plus `gap` (the space between the pictures). Then the right line follows. Because the right lines are non-empty and have no trailing spaces, neither do the joined lines.

**Dry run:** the call `sideBySide(['*', '**', '***'], ['###', '##', '#'], 2)`, where `·` marks a space.

| `index` | `left[index]` | `widest - length + gap` | `right[index]` | joined |
|---|---|---|---|---|
| 0 | `*` | 3 - 1 + 2 = 4 | `###` | `*····###` |
| 1 | `**` | 3 - 2 + 2 = 3 | `##` | `**···##` |
| 2 | `***` | 3 - 3 + 2 = 2 | `#` | `***··#` |

**Time complexity:** O(total characters in both pictures), one pass to measure and one to join.

**Space complexity:** O(total characters) for the returned array; O(1) auxiliary.

**Edge cases:** Empty pictures give an empty array. A gap of 0 still pads the shorter left lines so that the right picture stays in a column. An empty right line would leave trailing spaces, which the constraints rule out.

**Additional test:** `sideBySide(['a', 'bb'], ['x', 'y'], 0)` returns `['a x', 'bby']` (also asserted above).

### Solution 41: Zigzag Text

```js
const assert = require('node:assert/strict');

function zigzagText(text, rows) {
  if (rows === 1) {
    return text; // one line: nothing to bounce between
  }
  const lines = [];
  for (let row = 0; row < rows; row++) {
    lines.push('');
  }
  let currentRow = 0;
  let step = 1; // +1 means moving down, -1 means moving up
  for (let index = 0; index < text.length; index++) {
    lines[currentRow] = lines[currentRow] + text[index];
    if (currentRow === 0) {
      step = 1;
    } else if (currentRow === rows - 1) {
      step = -1;
    }
    currentRow = currentRow + step;
  }
  let result = '';
  for (let row = 0; row < rows; row++) {
    result = result + lines[row];
  }
  return result;
}

assert.equal(zigzagText('PAYPALISHIRING', 3), 'PAHNAPLSIIGYIR');
assert.equal(zigzagText('PAYPALISHIRING', 4), 'PINALSIGYAHRPI');
assert.equal(zigzagText('ABCD', 2), 'ACBD');
assert.equal(zigzagText('AB', 1), 'AB');
assert.equal(zigzagText('', 3), '');
assert.equal(zigzagText('ABCDE', 4), 'ABCED'); // additional test: the zigzag turns back after 4 characters
assert.equal(zigzagText('AB', 5), 'AB'); // edge case: fewer characters than lines
console.log('Solution 41: all tests passed');
```

**Approach:** The picture is never drawn. `lines[k]` collects the characters that land on line `k`. After each character the current line moves by `step`, and `step` flips when the zigzag reaches the first line (go down) or the last line (go up). Reading the finished picture line by line means joining `lines[0]`, `lines[1]`, ... in order. The case `rows === 1` is handled first, because the first and last line would be the same line and `step` could not decide a direction.

**Dry run:** the call `zigzagText('PAYPAL', 3)`.

| `index` | character | `currentRow` where it lands | `step` afterwards | `lines` afterwards |
|---|---|---|---|---|
| 0 | `P` | 0 | +1 | `['P', '', '']` |
| 1 | `A` | 1 | +1 | `['P', 'A', '']` |
| 2 | `Y` | 2 (last line) | -1 | `['P', 'A', 'Y']` |
| 3 | `P` | 1 | -1 | `['P', 'AP', 'Y']` |
| 4 | `A` | 0 | +1 | `['PA', 'AP', 'Y']` |
| 5 | `L` | 1 | +1 | `['PA', 'APL', 'Y']` |

Joining the lines gives `'PAAPLY'`.

**Time complexity:** O(n) where `n` is the length of the text: one step per character (JavaScript may copy the growing line strings, which does not matter at these sizes).

**Space complexity:** O(n) for the lines and the result; O(rows) auxiliary beyond the characters themselves.

**Edge cases:** The empty text gives `''`. With more lines than characters, the characters simply land on the first lines, and the empty lines add nothing. `rows` of 1 returns the text.

**Additional test:** `zigzagText('ABCDE', 4)` is `'ABCED'` (also asserted above): `A`, `B`, `C`, `D` go down lines 1 to 4, and `E` goes back up to line 3, so the lines read `A`, `B`, `CE`, `D`.

### Solution 42: Calendar Month

```js
const assert = require('node:assert/strict');

function calendarLines(daysInMonth, startDay) {
  const lines = ['Mo Tu We Th Fr Sa Su'];
  let line = '';
  let cellsInLine = 0; // how many cells the current week line has
  for (let blank = 1; blank < startDay; blank++) {
    if (cellsInLine > 0) {
      line = line + ' ';
    }
    line = line + '  '; // an empty cell is two spaces
    cellsInLine++;
  }
  for (let day = 1; day <= daysInMonth; day++) {
    if (cellsInLine > 0) {
      line = line + ' ';
    }
    line = line + String(day).padStart(2);
    cellsInLine++;
    if (cellsInLine === 7) {
      lines.push(line); // a full week: start a new line
      line = '';
      cellsInLine = 0;
    }
  }
  if (cellsInLine > 0) {
    lines.push(line); // the last, shorter week
  }
  return lines;
}

assert.deepEqual(calendarLines(30, 3), [
  'Mo Tu We Th Fr Sa Su',
  '       1  2  3  4  5',
  ' 6  7  8  9 10 11 12',
  '13 14 15 16 17 18 19',
  '20 21 22 23 24 25 26',
  '27 28 29 30',
]);
assert.deepEqual(calendarLines(28, 1), [
  'Mo Tu We Th Fr Sa Su',
  ' 1  2  3  4  5  6  7',
  ' 8  9 10 11 12 13 14',
  '15 16 17 18 19 20 21',
  '22 23 24 25 26 27 28',
]);
assert.equal(calendarLines(31, 7)[1], '                   1'); // additional test: the 1st is on Sunday
assert.equal(calendarLines(31, 7).length, 7); // header + 6 week lines
console.log('Solution 42: all tests passed');
```

**Approach:** An empty cell and a day cell are both just 2-character cells, so one counter, `cellsInLine`, handles both. A single space goes before every cell except the first in a line, so the line never starts or ends with a separator. When the counter reaches 7 the week is full, so the line is stored and both `line` and the counter are reset. After the last day, a week that is not empty is stored too, and it stops right after the last day with no trailing space. If the month fills the weeks exactly, `cellsInLine` is 0 at the end and no empty line is added.

**Dry run:** the call `calendarLines(30, 3)`, first week (`·` marks a space).

| Step | cell added | `cellsInLine` after | `line` after |
|---|---|---|---|
| blank 1 | `··` | 1 | `··` |
| blank 2 | `·` separator + `··` | 2 | `·····` |
| day 1 | separator + `·1` | 3 | `·······1` |
| day 2 | separator + `·2` | 4 | `·······1··2` |
| day 3, 4 | similarly | 6 | `·······1··2··3··4` |
| day 5 | separator + `·5` | 7 | full: stored, then reset to `''` and 0 |

**Time complexity:** O(daysInMonth). One step per cell.

**Space complexity:** O(daysInMonth) for the returned lines; O(1) auxiliary besides the line being built.

**Edge cases:** A 28-day month starting on Monday has exactly 4 full weeks (no extra line). A 31-day month starting on Sunday needs 6 week lines, the first with only the 1.

**Additional test:** `calendarLines(31, 7)[1]` is 19 spaces followed by `'1'` (also asserted above).

### Solution 43: Vertical Histogram

```js
const assert = require('node:assert/strict');

function verticalHistogram(values) {
  let tallest = 0;
  for (let index = 0; index < values.length; index++) {
    if (values[index] > tallest) {
      tallest = values[index];
    }
  }
  const lines = [];
  for (let level = tallest; level >= 1; level--) {
    let line = '';
    for (let index = 0; index < values.length; index++) {
      if (values[index] >= level) {
        line = line + '#';
      } else {
        line = line + '.';
      }
    }
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(verticalHistogram([3, 1, 2]), ['#..', '#.#', '###']);
assert.deepEqual(verticalHistogram([1, 0, 1]), ['#.#']);
assert.deepEqual(verticalHistogram([0, 0]), []);
assert.deepEqual(verticalHistogram([]), []);
assert.deepEqual(verticalHistogram([2, 2]), ['##', '##']); // additional test: equal bars
console.log('Solution 43: all tests passed');
```

**Approach:** The first loop finds `tallest` with the largest-so-far pattern, starting at 0 so that an empty array or all-zero bars give no lines. The outer loop of the drawing counts the **level** down from `tallest` to 1, so the top line comes first. For each level, the inner loop asks every bar: are you at least this tall? `>=` is the test, because a bar of height 3 also fills levels 2 and 1.

**Dry run:** the call `verticalHistogram([3, 1, 2])`, so `tallest` is 3.

| `level` | bar 3: `3 >= level` | bar 1: `1 >= level` | bar 2: `2 >= level` | `line` |
|---|---|---|---|---|
| 3 | yes | no | no | `#..` |
| 2 | yes | no | yes | `#.#` |
| 1 | yes | yes | yes | `###` |

**Time complexity:** O(n * h), where `n` is the number of bars and `h` the tallest bar: `h` lines of `n` cells, plus one pass of `n` to find `h`.

**Space complexity:** O(n * h) for the returned lines; O(n) auxiliary for one line.

**Edge cases:** An empty array and all-zero bars give `[]`. A single bar of height 3 gives `['#', '#', '#']`.

**Additional test:** `verticalHistogram([2, 2])` returns `['##', '##']` (also asserted above).

### Solution 44: Pascal Parity

```js
const assert = require('node:assert/strict');

function pascalParity(rows) {
  const lines = [];
  let previous = [];
  for (let row = 1; row <= rows; row++) {
    const current = [];
    for (let index = 0; index < row; index++) {
      if (index === 0 || index === row - 1) {
        current.push(1);
      } else {
        current.push((previous[index - 1] + previous[index]) % 2); // only odd (1) or even (0) matters
      }
    }
    let line = '';
    for (let space = 1; space <= rows - row; space++) {
      line = line + ' ';
    }
    for (let index = 0; index < current.length; index++) {
      if (index > 0) {
        line = line + ' ';
      }
      line = line + (current[index] === 1 ? '*' : ' ');
    }
    lines.push(line);
    previous = current;
  }
  return lines;
}

assert.deepEqual(pascalParity(4), ['   *', '  * *', ' *   *', '* * * *']);
assert.deepEqual(pascalParity(1), ['*']);
assert.deepEqual(pascalParity(0), []);
assert.equal(pascalParity(8)[7], '* * * * * * * *'); // additional test: row 8 of Pascal's triangle is all odd
assert.equal(pascalParity(5)[4], '*       *'); // row 5 is 1 4 6 4 1: only the ends are odd
console.log('Solution 44: all tests passed');
```

**Approach:** The parity (odd or even) of a sum depends only on the parities of its two parts, so the row of numbers is replaced by a row of 0s and 1s: each inside entry is `(previous[index - 1] + previous[index]) % 2`. The numbers never grow, so `rows` up to 32 is no problem. The ends of each row are 1. The line is then the indent, and each cell is `*` for 1 and a space for 0, with one space between cells. The last cell is always a 1, so no line ends with a space.

**Dry run:** the call `pascalParity(4)`, where `·` marks a space.

| `row` | `current` (parities) | indent `rows - row` | cells (separated by a space) | `line` |
|---|---|---|---|---|
| 1 | `[1]` | 3 | `*` | `···*` |
| 2 | `[1, 1]` | 2 | `*`, `*` | `··*·*` |
| 3 | `[1, 0, 1]` | 1 | `*`, space, `*` | `·*···*` |
| 4 | `[1, 1, 1, 1]` | 0 | `*`, `*`, `*`, `*` | `*·*·*·*` |

In row 3 the entry `1 + 1 = 2` is even, so `(1 + 1) % 2` is 0 and the cell is blank.

**Time complexity:** O(rows²). One step per cell.

**Space complexity:** O(rows²) for the returned lines; O(rows) auxiliary.

**Edge cases:** 0 rows gives `[]`; 1 row gives `['*']`. Rows 1, 2, 4, 8, 16 and 32 of Pascal's triangle (the row numbers that are powers of 2) contain only odd numbers, which is why those lines are solid.

**Additional test:** `pascalParity(8)[7]` is `'* * * * * * * *'` (also asserted above).

### Solution 45: Boxed Text

```js
const assert = require('node:assert/strict');

function boxText(words) {
  if (words.length === 0) {
    return [];
  }
  let widest = 0;
  for (let index = 0; index < words.length; index++) {
    if (words[index].length > widest) {
      widest = words[index].length;
    }
  }
  let border = '+';
  for (let dash = 1; dash <= widest + 2; dash++) {
    border = border + '-';
  }
  border = border + '+';

  const lines = [border];
  for (let index = 0; index < words.length; index++) {
    lines.push('| ' + words[index].padEnd(widest) + ' |');
  }
  lines.push(border);
  return lines;
}

assert.deepEqual(boxText(['Hi', 'Maya']), ['+------+', '| Hi   |', '| Maya |', '+------+']);
assert.deepEqual(boxText(['a']), ['+---+', '| a |', '+---+']);
assert.deepEqual(boxText([]), []);
assert.deepEqual(boxText(['ab', 'cd']), ['+----+', '| ab |', '| cd |', '+----+']); // additional test: equal widths
console.log('Solution 45: all tests passed');
```

**Approach:** Two passes. The first measures `widest`. Without it nothing can be drawn, because even the top border depends on it. The border has two more dashes than the widest word: one space of margin on each side. Every word line has the same total length as the border because its word is padded on the right to `widest`. The border string is built once and reused for the top and the bottom.

**Dry run:** the call `boxText(['Hi', 'Maya'])`.

| Step | what happens | result |
|---|---|---|
| measure | lengths 2 and 4, so `widest` ends at 4 | `widest` = 4 |
| border | `+`, then `4 + 2 = 6` dashes, then `+` | `+------+` |
| word 1 | `'Hi'.padEnd(4)` is `'Hi  '` | `\| Hi   \|` |
| word 2 | `'Maya'.padEnd(4)` is `'Maya'` | `\| Maya \|` |
| bottom | the same border | `+------+` |

**Time complexity:** O(total characters in the result). One pass to measure, one to build.

**Space complexity:** O(total characters) for the returned lines; O(1) auxiliary besides them.

**Edge cases:** No words give `[]` (without the first check the border would still be drawn). A single word fits its border exactly with the margins. Words of equal length need no padding.

**Additional test:** `boxText(['ab', 'cd'])` returns `['+----+', '| ab |', '| cd |', '+----+']` (also asserted above).

### Solution 46: Is It a Pyramid

```js
const assert = require('node:assert/strict');

function pyramidRow(rows, row) {
  let line = '';
  for (let space = 1; space <= rows - row; space++) {
    line = line + ' ';
  }
  for (let star = 1; star <= 2 * row - 1; star++) {
    line = line + '*';
  }
  return line;
}

function isPyramid(lines) {
  const rows = lines.length;
  for (let row = 1; row <= rows; row++) {
    if (lines[row - 1] !== pyramidRow(rows, row)) {
      return false; // the first wrong line decides
    }
  }
  return true;
}

assert.equal(isPyramid(['  *', ' ***', '*****']), true);
assert.equal(isPyramid(['  *', ' ***', '****']), false);
assert.equal(isPyramid(['  #', ' ###', '#####']), false);
assert.equal(isPyramid(['*']), true);
assert.equal(isPyramid([]), true);
assert.equal(isPyramid(['  *', ' ***', '*****  ']), false); // additional test: a trailing space is wrong
console.log('Solution 46: all tests passed');
```

**Approach:** The number of lines gives `rows`. For each line, build the line that the pyramid rule demands (the helper from Problem 11) and compare the two strings. `!==` on strings compares their text, so a wrong symbol, a missing star or a stray space all make the lines different. The first difference ends the function with `false`. If every line matched (or there are no lines), the answer is `true`.

**Dry run:** the call `isPyramid(['  *', ' ***', '****'])`, where `·` marks a space, so `rows` is 3.

| `row` | `lines[row - 1]` | expected from `pyramidRow(3, row)` | equal? |
|---|---|---|---|
| 1 | `··*` | `··*` | yes |
| 2 | `·***` | `·***` | yes |
| 3 | `****` | `*****` | no: `return false` |

**Time complexity:** O(rows²) in the worst case: it builds and compares `rows` expected lines of up to `2 * rows - 1` characters.

**Space complexity:** O(rows) auxiliary: one expected line at a time.

**Edge cases:** An empty array has `rows` equal to 0, the loop never runs, and the answer is `true`. A single `'*'` is the pyramid of one row. Any other single line is `false`.

**Additional test:** `['  *', ' ***', '*****  ']` is `false` because of its trailing spaces (also asserted above).

#### Improved approach: check every character without building anything

```js
const assert = require('node:assert/strict');

function isPyramid(lines) {
  const rows = lines.length;
  for (let row = 1; row <= rows; row++) {
    const line = lines[row - 1];
    if (line.length !== rows + row - 1) {
      return false; // (rows - row) spaces plus (2 * row - 1) stars
    }
    for (let position = 0; position < line.length; position++) {
      const expected = position < rows - row ? ' ' : '*';
      if (line[position] !== expected) {
        return false;
      }
    }
  }
  return true;
}

assert.equal(isPyramid(['  *', ' ***', '*****']), true);
assert.equal(isPyramid(['  *', ' ***', '****']), false);
assert.equal(isPyramid(['  #', ' ###', '#####']), false);
assert.equal(isPyramid([]), true);
console.log('Improved: all tests passed');
```

**Trade-offs:** This version states the rule directly as a test on each position, builds no strings and uses O(1) extra space, and it stops at the first wrong character instead of the first wrong line. The first version is shorter to write because it reuses the helper. Both take O(rows²) time.

### Solution 47: Tallest Triangle

```js
const assert = require('node:assert/strict');

function tallestTriangle(stars) {
  let rows = 0;
  let remaining = stars;
  while (remaining >= rows + 1) { // the next row costs rows + 1 stars
    rows = rows + 1;
    remaining = remaining - rows;
  }
  return { rows: rows, leftover: remaining };
}

assert.deepEqual(tallestTriangle(10), { rows: 4, leftover: 0 });
assert.deepEqual(tallestTriangle(12), { rows: 4, leftover: 2 });
assert.deepEqual(tallestTriangle(5), { rows: 2, leftover: 2 });
assert.deepEqual(tallestTriangle(0), { rows: 0, leftover: 0 });
assert.deepEqual(tallestTriangle(100000), { rows: 446, leftover: 319 }); // additional test: 446 * 447 / 2 = 99681
console.log('Solution 47: all tests passed');
```

**Approach:** The rule "row `r` costs `r` stars" is applied one row at a time. `rows` is the number of rows built, so the next row is row `rows + 1` and costs that many stars. While the stars left (`remaining`) can pay for it, the row is built: `rows` goes up and its cost is taken from `remaining`. When the next row is too expensive, the loop ends, and what is left is the leftover.

**Dry run:** the call `tallestTriangle(12)`.

| Step | next row costs `rows + 1` | enough? (`remaining >= cost`) | `rows` after | `remaining` after |
|---|---|---|---|---|
| start | | | 0 | 12 |
| 1 | 1 | 12 >= 1 yes | 1 | 11 |
| 2 | 2 | 11 >= 2 yes | 2 | 9 |
| 3 | 3 | 9 >= 3 yes | 3 | 6 |
| 4 | 4 | 6 >= 4 yes | 4 | 2 |
| 5 | 5 | 2 >= 5 no: loop ends | 4 | 2 |

The answer is `{ rows: 4, leftover: 2 }`.

**Time complexity:** O(sqrt(stars)). After `r` passes the loop has used `r * (r + 1) / 2` stars, so it cannot run much more than `sqrt(2 * stars)` times: about 447 passes for 100,000 stars.

**Space complexity:** O(1) auxiliary. Two numbers and the small returned object.

**Edge cases:** 0 stars never enters the loop. 1 star builds one row and leaves nothing. A budget just one short of a full row (such as 9 stars, with 10 needed for four rows) builds three rows and leaves 3.

**Additional test:** `tallestTriangle(100000)` is `{ rows: 446, leftover: 319 }` (also asserted above).

### Solution 48: Letter Diamond

```js
const assert = require('node:assert/strict');

const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';

function letterLine(last, k) {
  let line = '';
  for (let space = 1; space <= last - k; space++) {
    line = line + ' ';
  }
  line = line + ALPHABET[k];
  if (k > 0) {
    for (let gap = 1; gap <= 2 * k - 1; gap++) {
      line = line + ' ';
    }
    line = line + ALPHABET[k];
  }
  return line;
}

function letterDiamond(letter) {
  const last = ALPHABET.indexOf(letter); // the position of the widest line's letter
  const lines = [];
  for (let k = 0; k <= last; k++) {
    lines.push(letterLine(last, k));
  }
  for (let k = last - 1; k >= 0; k--) {
    lines.push(letterLine(last, k));
  }
  return lines;
}

assert.deepEqual(letterDiamond('C'), ['  A', ' B B', 'C   C', ' B B', '  A']);
assert.deepEqual(letterDiamond('B'), [' A', 'B B', ' A']);
assert.deepEqual(letterDiamond('A'), ['A']);
assert.equal(letterDiamond('D')[3], 'D     D'); // additional test: the widest line has a gap of 5
assert.equal(letterDiamond('Z').length, 51); // 2 * 26 - 1 lines
console.log('Solution 48: all tests passed');
```

**Approach:** Line `k` uses the letter at position `k`. It has `last - k` leading spaces. Line 0 is a single `A`. Every other line is the letter, a gap of `2 * k - 1` spaces (1, 3, 5, ...), and the letter again, so the line ends with a letter, not a space. The gap formula comes from the difference method: the gaps go up by 2 per line and the first one (line 1) is 1. The diamond is the growing half followed by the shrinking half, which starts one position below the widest line.

**Dry run:** the call `letterDiamond('C')`, so `last` is 2; `·` marks a space.

| Line | `k` | spaces `last - k` | letter | gap `2 * k - 1` | line |
|---|---|---|---|---|---|
| 1 | 0 | 2 | `A` | none (`k` is 0) | `··A` |
| 2 | 1 | 1 | `B` | 1 | `·B·B` |
| 3 | 2 | 0 | `C` | 3 | `C···C` |
| 4 | 1 | 1 | `B` | 1 | `·B·B` |
| 5 | 0 | 2 | `A` | none | `··A` |

**Time complexity:** O(n²) where `n` is the position of the letter plus 1: `2 * n - 1` lines of up to `2 * n - 1` characters.

**Space complexity:** O(n²) for the returned lines; O(n) auxiliary.

**Edge cases:** `'A'` has `last` 0, so the first loop builds only the single line `A` and the second loop (starting at -1) does not run.

**Additional test:** `letterDiamond('D')[3]` is `'D     D'` (also asserted above).

### Solution 49: Count the Diamond

```js
const assert = require('node:assert/strict');

function diamondStarCount(size) {
  let stars = 0;
  for (let row = 1; row <= size; row++) {
    stars = stars + (2 * row - 1); // the growing half, widest line included
  }
  for (let row = size - 1; row >= 1; row--) {
    stars = stars + (2 * row - 1); // the shrinking half
  }
  return stars;
}

assert.equal(diamondStarCount(3), 13);
assert.equal(diamondStarCount(1), 1);
assert.equal(diamondStarCount(2), 5);
assert.equal(diamondStarCount(0), 0);
assert.equal(diamondStarCount(10), 181);
assert.equal(diamondStarCount(100000), 19999800001); // additional test: the largest size
console.log('Solution 49: all tests passed');
```

**Approach:** Each row's star count is known from the rule, `2 * row - 1`, so the loops **add** that number once per row instead of visiting each star. The first loop covers the growing half with the widest line, and the second covers the shrinking half, which starts one row below it (the same two loops as in the diamond). This takes one step per row, not one per star.

**Dry run:** the call `diamondStarCount(3)`.

| Loop | `row` | adds `2 * row - 1` | `stars` after |
|---|---|---|---|
| first | 1 | 1 | 1 |
| first | 2 | 3 | 4 |
| first | 3 | 5 | 9 |
| second | 2 | 3 | 12 |
| second | 1 | 1 | 13 |

**Time complexity:** O(size). One addition per row. Building the diamond would take O(size²) steps, impossible for a size of 100,000.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Size 0: neither loop runs, so 0. Size 1: the second loop starts at 0 and does not run, so 1.

**Additional test:** `diamondStarCount(100000)` is `19999800001` (also asserted above).

#### Improved approach: a formula

```js
const assert = require('node:assert/strict');

function diamondStarCount(size) {
  if (size === 0) {
    return 0; // the formula below would give 1 for size 0
  }
  return size * size + (size - 1) * (size - 1);
}

assert.equal(diamondStarCount(3), 13);
assert.equal(diamondStarCount(1), 1);
assert.equal(diamondStarCount(0), 0);
assert.equal(diamondStarCount(100000), 19999800001);
console.log('Improved: all tests passed');
```

**Trade-offs:** The growing half is a pyramid of `size` rows with `size * size` stars (Problem 18), and the shrinking half is a pyramid of `size - 1` rows with `(size - 1) * (size - 1)` stars. The formula takes O(1) time. It needs a special case: for size 0 it would give `0 + (-1) * (-1) = 1`, which is wrong because there are no lines at all. Test formulas on the boundary sizes, and test them against the loop version, as the assertions do.

### Solution 50: Shape Gallery

```js
const assert = require('node:assert/strict');

function staircaseShape(size) {
  const lines = [];
  for (let row = 1; row <= size; row++) {
    lines.push('#'.repeat(row));
  }
  return lines;
}

function pyramidShape(size) {
  const lines = [];
  for (let row = 1; row <= size; row++) {
    lines.push(' '.repeat(size - row) + '*'.repeat(2 * row - 1));
  }
  return lines;
}

function diamondShape(size) {
  const lines = pyramidShape(size);
  for (let row = size - 1; row >= 1; row--) {
    lines.push(lines[row - 1]);
  }
  return lines;
}

function boxShape(size) {
  const lines = [];
  for (let row = 1; row <= size; row++) {
    if (row === 1 || row === size) {
      lines.push('#'.repeat(size));
    } else {
      lines.push('#' + ' '.repeat(size - 2) + '#');
    }
  }
  return lines;
}

const builders = [
  { name: 'staircase', build: staircaseShape },
  { name: 'pyramid', build: pyramidShape },
  { name: 'diamond', build: diamondShape },
  { name: 'box', build: boxShape },
];

function findBuilder(name) {
  for (let index = 0; index < builders.length; index++) {
    if (builders[index].name === name) {
      return builders[index].build;
    }
  }
  return null; // no builder with that name
}

function drawGallery(requests) {
  const gallery = [];
  let picturesDrawn = 0;
  for (let index = 0; index < requests.length; index++) {
    const build = findBuilder(requests[index].name);
    if (build === null) {
      continue; // unknown name: skip it, with no separator
    }
    if (picturesDrawn > 0) {
      gallery.push('');
    }
    const picture = build(requests[index].size);
    for (let row = 0; row < picture.length; row++) {
      gallery.push(picture[row]);
    }
    picturesDrawn = picturesDrawn + 1;
  }
  return gallery;
}

assert.deepEqual(drawGallery([{ name: 'staircase', size: 2 }, { name: 'box', size: 3 }]), ['#', '##', '', '###', '# #', '###']);
assert.deepEqual(
  drawGallery([{ name: 'pyramid', size: 2 }, { name: 'circle', size: 5 }, { name: 'staircase', size: 1 }]),
  [' *', '***', '', '#']
);
assert.deepEqual(drawGallery([]), []);
assert.deepEqual(drawGallery([{ name: 'circle', size: 3 }]), []); // edge case: only unknown names
assert.deepEqual(drawGallery([{ name: 'diamond', size: 2 }]), [' *', '***', ' *']); // additional test
console.log('Solution 50: all tests passed');
```

**Approach:** The list `builders` pairs every name with its function, so adding a new shape means adding one entry. `findBuilder` walks the list and returns the matching function, or `null` when there is none. `drawGallery` asks for the builder of each request: an unknown name is skipped with `continue`, before anything is added. For a known name, an empty line is added first unless this is the first picture (`picturesDrawn` counts the pictures so far), and then every line of the picture is pushed.

**Dry run:** the call `drawGallery([{ name: 'pyramid', size: 2 }, { name: 'circle', size: 5 }, { name: 'staircase', size: 1 }])`.

| `index` | `name` | builder found? | `picturesDrawn` before | lines added to `gallery` |
|---|---|---|---|---|
| 0 | `pyramid` | yes | 0 | `' *'`, `'***'` (no separator) |
| 1 | `circle` | no: `continue` | 1 | nothing |
| 2 | `staircase` | yes | 1 | `''`, then `'#'` |

The result is `[' *', '***', '', '#']`.

**Time complexity:** O(total characters in all pictures) plus O(requests * builders) for the lookups, which is a small constant with 4 builders.

**Space complexity:** O(total characters) for the returned array; O(1) auxiliary besides it.

**Edge cases:** No requests give `[]`. A request list with only unknown names gives `[]`. An unknown name between two known ones does not add an extra empty line.

**Additional test:** `drawGallery([{ name: 'diamond', size: 2 }])` returns `[' *', '***', ' *']` (also asserted above).
