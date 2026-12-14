# Nested Loops: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 1**
> **Prerequisites:** [Loops](../07-loops/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Say how many times an **inner body** runs: outer passes times inner passes, or a sum when the inner loop depends on the outer counter.
- Trace nested loops in a **table** with one column per counter, and show the inner counter starting again on every outer pass.
- Build **multiplication tables** and other text tables, with a fresh line for each row and clean separators.
- Visit **pairs and combinations** of numbers or string positions: every pair, each pair once, both orders, and three levels deep.
- Choose a **dependent bound** (`j = i`, `j = i + 1`, `j <= i`) and know what each one includes.
- Decide which variables belong **before the outer loop** and which must be **reset inside it**.
- Leave nested loops early with a **flag** or `return`, and explain why `break` alone is not enough.
- Notice when the inner loop can be replaced, shortened or started later to do less work.

## The concept in brief

A **nested loop** is a loop inside the body of another loop. The inner loop runs completely, from start to finish, every time the outer body runs once. When every inner pass has the same size, the inner body runs *outer passes times inner passes* times. When the inner loop depends on the outer counter (a **dependent bound**), you add up the passes. Anything about one pass of the outer loop, such as a row's text or total, must be created or reset inside the outer body. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
for (let outer = 1; outer <= rows; outer++) {            outer loop: rows passes
  for (let inner = 1; inner <= columns; inner++) {       inner loop: columns passes on EVERY outer pass
    ...                                                    inner body: rows * columns runs in total
  }
}

inner = 1               every pair, both orders, and a pair with itself
inner = outer           includes the pair (outer, outer)
inner = outer + 1       each pair of different values once
if (outer !== inner)    all ordered pairs of different values
break                   leaves the innermost loop only
return value;           leaves every loop and the function
```

Rules to remember:

- Give each loop its own counter name, and keep the limits (`rows`, `columns`) straight. Test with a rectangle, not only a square.
- Create a per-row variable **inside the outer body, before the inner loop**. Create a whole-job variable **before the outer loop**.
- Multi-line results are strings joined with `'\n'`, the newline character (see the [strings lesson](../05-strings-and-template-literals/lesson.md)). There is no `'\n'` after the last row unless a problem says so.
- No arrays and no objects are used in this topic. Every answer is a number, a string or a boolean.

**The practice template.** Every problem gives you a function with a `TODO` body and checks it with `assert.equal`. If that shape is new, read the template section of [Values and variables](../01-values-and-variables/lesson.md): write your code between the curly braces and `return` the answer.

## Worked examples

### Worked Example 1: Usable Seats in a Cinema

**Restate the task.** A cinema has `rows` rows with `seatsPerRow` seats each. One seat, at row `brokenRow` and seat number `brokenSeat`, is broken. Return how many seats can be used.

**Inputs and output.** Four whole numbers in; one whole number out. The broken seat may lie outside the cinema (then nothing is broken).

**Solve it by hand first.** Take 2 rows of 3 seats with the broken seat at row 2, seat 2. List the seats row by row: 1-1, 1-2, 1-3, 2-1, ~~2-2~~, 2-3. Five usable seats.

**Plan in pseudocode.**

```text
usableSeats = 0
for each row from 1 to rows:
    for each seat from 1 to seatsPerRow:
        isBroken = (row is brokenRow and seat is brokenSeat)
        if not isBroken: usableSeats = usableSeats + 1
return usableSeats
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function countUsableSeats(rows, seatsPerRow, brokenRow, brokenSeat) {
  let usableSeats = 0;
  for (let row = 1; row <= rows; row++) {
    for (let seat = 1; seat <= seatsPerRow; seat++) {
      const isBroken = row === brokenRow && seat === brokenSeat;
      if (!isBroken) {
        usableSeats++;
      }
    }
  }
  return usableSeats;
}

assert.equal(countUsableSeats(2, 3, 2, 2), 5);
assert.equal(countUsableSeats(3, 4, 1, 1), 11);
assert.equal(countUsableSeats(2, 3, 9, 9), 6);
console.log('countUsableSeats works');
```

```output
countUsableSeats works
```

**Trace of `countUsableSeats(2, 3, 2, 2)`.**

| Step | `row` | `seat` | `isBroken` | `usableSeats` |
|---|---|---|---|---|
| start | (none) | (none) | (none) | 0 |
| inner body | 1 | 1 | false | 1 |
| inner body | 1 | 2 | false | 2 |
| inner body | 1 | 3 | false | 3 |
| inner body | 2 | 1 | false | 4 |
| inner body | 2 | 2 | **true** | 4 |
| inner body | 2 | 3 | false | 5 |

`usableSeats` is about the whole job, so it lives before the loops. The inner body ran 6 times; the `if` decided whether to count.

### Worked Example 2: Pairs Whose Sum Is a Multiple of Three

**Restate the task.** Among the numbers 1 to `maxValue`, count the pairs `first < second` whose sum can be divided by 3 with nothing left over.

**Inputs and output.** `maxValue` (a whole number, 1 or more) in; the number of such pairs out.

**Solve it by hand first.** For `maxValue` 5, list all 10 pairs and test each sum: (1,2)=3 yes, (1,3)=4, (1,4)=5, (1,5)=6 yes, (2,3)=5, (2,4)=6 yes, (2,5)=7, (3,4)=7, (3,5)=8, (4,5)=9 yes. Four pairs. Writing the pairs so that the smaller number comes first (`second` starts at `first + 1`) makes sure each pair is listed once.

**Plan in pseudocode.**

```text
pairCount = 0
for first from 1 to maxValue:
    for second from first + 1 to maxValue:
        if (first + second) leaves remainder 0 when divided by 3: pairCount = pairCount + 1
return pairCount
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function countPairsDivisibleByThree(maxValue) {
  let pairCount = 0;
  for (let first = 1; first <= maxValue; first++) {
    for (let second = first + 1; second <= maxValue; second++) {
      if ((first + second) % 3 === 0) {
        pairCount++;
      }
    }
  }
  return pairCount;
}

assert.equal(countPairsDivisibleByThree(5), 4);
assert.equal(countPairsDivisibleByThree(1), 0);
assert.equal(countPairsDivisibleByThree(6), 5);
console.log('countPairsDivisibleByThree works');
```

```output
countPairsDivisibleByThree works
```

**Trace of `countPairsDivisibleByThree(5)`.**

| Step | `first` | `second` | sum | `sum % 3` | `pairCount` |
|---|---|---|---|---|---|
| 1 | 1 | 2 | 3 | 0 | 1 |
| 2 | 1 | 3 | 4 | 1 | 1 |
| 3 | 1 | 4 | 5 | 2 | 1 |
| 4 | 1 | 5 | 6 | 0 | 2 |
| 5 | 2 | 3 | 5 | 2 | 2 |
| 6 | 2 | 4 | 6 | 0 | 3 |
| 7 | 2 | 5 | 7 | 1 | 3 |
| 8 | 3 | 4 | 7 | 1 | 3 |
| 9 | 3 | 5 | 8 | 2 | 3 |
| 10 | 4 | 5 | 9 | 0 | 4 |

The inner loop ran 4, 3, 2, 1 and 0 times, which is 10 inner runs, the same as the 10 pairs listed by hand. When `first` is 5, `second` starts at 6 and the inner body never runs.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C and G.
2. **Do the problems in order.** Problems 01 to 10 teach one idea each. Later problems reuse earlier ones.
3. **For every problem:**
   - Read the description and the example. **Work the example out by hand**, with a trace table, before you type.
   - Copy the starter code into a new file (for example `problem-01.js`), add `const assert = require('node:assert/strict');` at the top, and write one `assert.equal(...)` line per example.
   - Write your code between the curly braces, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. The third hint gives the idea but never the finished code.
   - After a passing version (or an honest attempt) open the matching solution, compare it with yours, and read its trace table.
4. **Tick the Practice status boxes** as you go.
5. **Count the inner body runs.** For every loop you write, ask how many times the inner body runs for a small input. Several problems depend on this answer.
6. **Problems 17, 26 and 27** hand you code that already contains a bug. Run it, find out which test fails, trace it, and fix it.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Count the Seats | Beginner | a counter in the inner body |
| 2 | Sum of the Product Table | Beginner | both counters inside one expression |
| 3 | One Row of the Table | Beginner | one loop builds a row of text with separators |
| 4 | The Whole Multiplication Table | Beginner | nested loops build rows of text; reset the line per row |
| 5 | Outer Runs and Inner Runs | Beginner | counting the runs at each level |
| 6 | Two Dice | Beginner | an `if` inside the inner loop |
| 7 | Order of Execution | Beginner | the inner counter changes fastest |
| 8 | Counting From Zero | Beginner | counters that start at 0 and use `<` |
| 9 | Counting by Twos | Beginner | a step of 2 in the inner loop |
| 10 | Even Products | Beginner | `%` applied to both counters |
| 11 | Handshakes | Beginner | inner loop starts at `first + 1` |
| 12 | Triangular Table Sum | Beginner | inner bound `j <= i` with an accumulator |
| 13 | Order Matters | Beginner | `i !== j` visits both orders |
| 14 | List Every Pair | Beginner | a text list with separators |
| 15 | Skip the Diagonal | Beginner | `continue` in the inner loop |
| 16 | Reset the Row Total | Beginner | resetting a per-row accumulator |
| 17 | Fix the Missing Reset | Beginner | resetting an inner `while` counter |
| 18 | Equal Letter Pairs | Beginner | pairs of positions in a string |
| 19 | Where Does a Number Appear | Beginner | counting the cells that match |
| 20 | Lock Combinations | Beginner | three nested loops multiply |
| 21 | Pairs With a Given Sum | Basic | each pair once, with a condition and edge cases |
| 22 | Aligned Table | Basic | right-aligned columns with `padStart` |
| 23 | Palindrome Times | Basic | hours times minutes with digit extraction |
| 24 | Stop the Row Early | Basic | `break` leaves only the inner loop |
| 25 | Return From Both Loops | Basic | early `return` from nested loops |
| 26 | Fix the Break | Basic | a flag stops both loops |
| 27 | Fix the Wrong Bound | Basic | the right limit for the right loop |
| 28 | Digits All Different | Basic | three loops with conditions |
| 29 | Shared Letters | Basic | scanning one string for each letter of another |
| 30 | Count the Work Until Found | Basic | a flag plus counting inner runs |
| 31 | Skip the Inner Loop | Intermediate | replacing an inner loop with a formula |
| 32 | Third Loop Not Needed | Intermediate | computing the third value instead of looping |
| 33 | Lattice Points | Intermediate | counters that start below zero |
| 34 | First Repeated Letter | Intermediate | earlier positions, then `return` |
| 35 | Remove Repeated Letters | Intermediate | an inner scan with a flag builds a string |
| 36 | Squares in a Grid | Intermediate | a quantity that depends on both counters |
| 37 | Find Two Numbers | Intermediate | brute-force pair search with `return` |
| 38 | Sum of Factorials | Intermediate | an inner loop that computes a product |
| 39 | Digit Totals | Intermediate | a `while` loop inside a `for` loop |
| 40 | Compare the Comparisons | Intermediate | counting the work of two loop shapes |
| 41 | Pythagorean Triples | Medium | three nested loops with a condition |
| 42 | Nugget Packs | Medium | nested counts with early `return` |
| 43 | Ways to Make Change | Medium | nested loops over how many of each coin |
| 44 | Rectangles in a Grid | Medium | choosing two lines in each direction |
| 45 | Repeated Digit | Medium | nested `while` loops on one number |
| 46 | Find the Pattern | Medium | naive text search with an inner match loop |
| 47 | Longest Shared Piece | Medium | start, start and extend: three levels |
| 48 | Palindromic Substrings | Medium | every start and end, then expanding from centers |
| 49 | Longest Collatz Chain | Medium | a `while` in a `for` with a best-so-far |
| 50 | Letters in Order | Medium | brute force, then one pass with a running count |

## Problems

### Problem 01: Count the Seats

- **Difficulty:** Beginner
- **Concepts:** nested `for` loops, a counter in the inner body, `return`
- **Problem description:** A theatre has `rows` rows, each with `seatsPerRow` seats. Count the seats by **visiting every seat**: an outer loop over the rows, an inner loop over the seats of the current row, and a counter that grows by 1 in the inner body. (Multiplying would also work; the point is to write your first loop inside a loop.)
- **Input:** `rows` and `seatsPerRow`, two whole numbers.
- **Output:** the number of seats, as a number.
- **Constraints:** `0 <= rows <= 100` and `0 <= seatsPerRow <= 100`.
- **Example:**

  ```text
  Input:  countSeats(3, 4)
  Output: 12
  Input:  countSeats(5, 0)
  Output: 0
  ```

- **Explanation:** For `(3, 4)` the outer loop runs 3 times and each time the inner loop runs 4 times, so the counter grows 3 x 4 = 12 times. With 0 seats per row the inner loop never runs.
- **Hints:**
  - **Hint 1:** You need two loop counters and one extra variable that remembers how many seats you have seen.
  - **Hint 2:** That variable is about the whole job: create it before both loops, and add 1 to it in the inner loop.
  - **Hint 3:** `seats = 0`; `for row 1..rows`; inside it `for seat 1..seatsPerRow`; inside that `seats = seats + 1`; return `seats`.
- **Starter code:**

  ```js
  function countSeats(rows, seatsPerRow) {
    // TODO: loop over the rows, and inside it loop over the seats; add 1 per seat
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Sum of the Product Table

- **Difficulty:** Beginner
- **Concepts:** nested loops, using both counters in one expression, accumulating a sum
- **Problem description:** In a multiplication table the cell in row `r` and column `c` holds `r * c`. For a table with `rows` rows and `columns` columns, return the **sum of all cells**. The inner body now reads both counters as numbers, not only as a way to repeat.
- **Input:** `rows` and `columns`, two whole numbers.
- **Output:** the sum of every `row * column`.
- **Constraints:** `0 <= rows <= 50` and `0 <= columns <= 50`.
- **Example:**

  ```text
  Input:  sumOfProducts(2, 3)
  Output: 18
  Input:  sumOfProducts(1, 5)
  Output: 15
  ```

- **Explanation:** The 2-by-3 table is `1 2 3` and `2 4 6`. The rows sum to 6 and 12, so the answer is 18. The 1-by-5 table is `1 2 3 4 5`, which sums to 15.
- **Hints:**
  - **Hint 1:** Write the table for `(2, 3)` on paper and add it up. Which loop gives the row number, and which the column number?
  - **Hint 2:** Keep a `total` that starts at 0. What you add each time is `row * column`.
  - **Hint 3:** `total = 0`; outer loop over `row`; inner loop over `column`; `total = total + row * column`; return `total`.
- **Starter code:**

  ```js
  function sumOfProducts(rows, columns) {
    // TODO: add row * column to a running total for every cell
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: One Row of the Table

- **Difficulty:** Beginner
- **Concepts:** building a string in a loop, separators, `return`
- **Problem description:** A warm-up with **one** loop, which you will reuse next. Return one row of a multiplication table as text: `rowNumber * 1`, `rowNumber * 2`, up to `rowNumber * columns`, separated by single spaces, with **no space before the first number or after the last**. Build it by adding to a string that starts as `''`.
- **Input:** `rowNumber` and `columns`, two whole numbers.
- **Output:** the row as a string, or `''` (empty text) when `columns` is 0.
- **Constraints:** `1 <= rowNumber <= 20` and `0 <= columns <= 12`.
- **Example:**

  ```text
  Input:  tableRow(3, 4)
  Output: 3 6 9 12
  Input:  tableRow(7, 1)
  Output: 7
  Input:  tableRow(5, 0)
  Output: (empty text)
  ```

- **Explanation:** For `(3, 4)` the multiples are 3, 6, 9 and 12, with a space *between* them. One number needs no space; zero columns leave the text empty.
- **Hints:**
  - **Hint 1:** Start with `let row = '';` and add one piece per column.
  - **Hint 2:** Add a space only when `column` is greater than 1, before you add the number.
  - **Hint 3:** Per column: `if (column > 1) row = row + ' ';` then `row = row + rowNumber * column;`. Return `row`.
- **Starter code:**

  ```js
  function tableRow(rowNumber, columns) {
    // TODO: build the row text with one loop and single spaces between numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: The Whole Multiplication Table

- **Difficulty:** Beginner
- **Concepts:** nested loops, building text, resetting a line for each row, `'\n'`
- **Problem description:** Return the whole `size` by `size` multiplication table as one string. Build each row as in Problem 03, and join the rows with the newline character `'\n'`, with **no newline after the last row**. The row text belongs to one pass of the outer loop, so create it **inside** the outer loop, before the inner loop.
- **Input:** `size`, a whole number: the number of rows and of columns.
- **Output:** the table as one string: numbers separated by spaces, rows separated by `'\n'`.
- **Constraints:** `1 <= size <= 12`.
- **Example:**

  ```text
  Input:  multiplicationTable(3)
  Output: "1 2 3\n2 4 6\n3 6 9"   (printed on three lines: 1 2 3 / 2 4 6 / 3 6 9)
  Input:  multiplicationTable(1)
  Output: "1"
  ```

- **Explanation:** Row 1 holds 1 x 1, 1 x 2, 1 x 3; row 2 holds 2 x 1, 2 x 2, 2 x 3; and so on. Joined with `'\n'` between rows, the string has two newlines for three rows.
- **Hints:**
  - **Hint 1:** What does the inner loop build? One row. What does the outer loop do with each finished row?
  - **Hint 2:** Make `let line = '';` the first statement of the outer body, so each row starts empty. Add the finished `line` to the table after the inner loop.
  - **Hint 3:** Add `'\n'` *before* every row except the first (`if (row > 1)`), so there is none at the end.
- **Starter code:**

  ```js
  function multiplicationTable(size) {
    // TODO: for each row build a line of numbers; join the lines with '\n'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Outer Runs and Inner Runs

- **Difficulty:** Beginner
- **Concepts:** counting the runs at each level, building a result string from numbers
- **Problem description:** Write `countBothLevels` so that it runs a loop inside a loop and reports **how many times each body ran**: one counter in the outer body, one in the inner body, returned as text `outer:inner`. **Predict first:** for `(2, 5)`, how often do you think each body runs? Then code it and check.
- **Input:** `outerCount` and `innerCount`, the number of passes of the outer loop and of the inner loop.
- **Output:** a string such as `'3:12'`: outer body runs, a colon, inner body runs.
- **Constraints:** `0 <= outerCount <= 50` and `0 <= innerCount <= 50`.
- **Example:**

  ```text
  Input:  countBothLevels(3, 4)
  Output: 3:12
  Input:  countBothLevels(4, 0)
  Output: 4:0
  ```

- **Explanation:** For `(3, 4)` the outer body runs 3 times. Each run starts the inner loop, whose body runs 4 times, so 3 x 4 = 12 in total. For `(4, 0)` the inner loop has 0 passes, so its body never runs.
- **Hints:**
  - **Hint 1:** Two counters: one grows once per outer pass, one once per inner pass.
  - **Hint 2:** Increase the first in the outer body *before* the inner loop, the second in the inner body.
  - **Hint 3:** `return outerRuns + ':' + innerRuns;` joins a number, text and a number into one string.
- **Starter code:**

  ```js
  function countBothLevels(outerCount, innerCount) {
    // TODO: count the outer body runs and the inner body runs, return 'outer:inner'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Two Dice

- **Difficulty:** Beginner
- **Concepts:** nested loops, an `if` inside the inner loop, counting matches
- **Problem description:** You roll two six-sided dice and add the numbers. In how many different ways can the total be `targetSum`? (1, 2) and (2, 1) are different ways, because the dice are different. Let an outer loop try every face of the first die, an inner loop every face of the second, and count the pairs with the target sum.
- **Input:** `targetSum`, a whole number.
- **Output:** how many (first, second) pairs, each from 1 to 6, add up to `targetSum`.
- **Constraints:** `0 <= targetSum <= 20`.
- **Example:**

  ```text
  Input:  diceWays(7)
  Output: 6
  Input:  diceWays(13)
  Output: 0
  ```

- **Explanation:** A total of 7 can be made as 1+6, 2+5, 3+4, 4+3, 5+2 and 6+1: six ways. 13 is more than 6 + 6, so no pair works.
- **Hints:**
  - **Hint 1:** Both loops run from 1 to 6, so the inner body sees all 36 pairs.
  - **Hint 2:** Inside the inner body, ask whether `first + second === targetSum`; only then add 1.
  - **Hint 3:** `ways = 0`; `for first 1..6`; `for second 1..6`; `if (first + second === targetSum) ways++`; return `ways`.
- **Starter code:**

  ```js
  function diceWays(targetSum) {
    // TODO: try every pair of faces (1 to 6 each) and count the pairs with the target sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Order of Execution

- **Difficulty:** Beginner
- **Concepts:** the order of the counters, building a text list, separators
- **Problem description:** Return every pair `outer,inner` **in the order the loops visit them**, separated by single spaces, with no space at the start or end. **Predict first:** for `(2, 3)`, which pair comes right after `1,3`? Then code it. This shows which counter changes fastest.
- **Input:** `outerCount` and `innerCount`, whole numbers. The outer counter runs from 1 to `outerCount`, the inner counter from 1 to `innerCount`.
- **Output:** a string such as `'1,1 1,2 1,3 2,1 2,2 2,3'`, or `''` when there are no pairs.
- **Constraints:** `0 <= outerCount <= 9` and `0 <= innerCount <= 9`.
- **Example:**

  ```text
  Input:  pairSequence(2, 3)
  Output: 1,1 1,2 1,3 2,1 2,2 2,3
  Input:  pairSequence(2, 0)
  Output: (empty text)
  ```

- **Explanation:** The inner loop finishes before the outer counter moves, so the inner number cycles 1, 2, 3 while the outer number waits; then the outer number becomes 2 and the inner counter starts again from 1.
- **Hints:**
  - **Hint 1:** Each pair is one piece of text: outer number, comma, inner number.
  - **Hint 2:** Add a space only if the text built so far is not empty.
  - **Hint 3:** In the inner body: `if (sequence !== '') sequence = sequence + ' ';` then `sequence = sequence + outer + ',' + inner;`.
- **Starter code:**

  ```js
  function pairSequence(outerCount, innerCount) {
    // TODO: build the text of every "outer,inner" pair, in visiting order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Counting From Zero

- **Difficulty:** Beginner
- **Concepts:** counters starting at 0, `<` as the loop condition, using both counters
- **Problem description:** Programmers often number rows and columns from **0**, because positions in text start there. In a grid with `rows` rows and `columns` columns the row numbers are `0` to `rows - 1`, and likewise for columns. Return the sum of `row + column` over all cells, using loops that start at 0 and use `<`.
- **Input:** `rows` and `columns`, whole numbers.
- **Output:** the sum of `row + column` over every cell.
- **Constraints:** `0 <= rows <= 50` and `0 <= columns <= 50`.
- **Example:**

  ```text
  Input:  sumOfCoordinates(2, 3)
  Output: 9
  Input:  sumOfCoordinates(1, 1)
  Output: 0
  ```

- **Explanation:** For `(2, 3)`, row 0 gives 0 + 1 + 2 = 3 and row 1 gives 1 + 2 + 3 = 6, so 9. For `(1, 1)` the only cell is (0, 0), which adds 0.
- **Hints:**
  - **Hint 1:** A grid with 3 columns has columns 0, 1 and 2. What condition stops before 3?
  - **Hint 2:** `for (let row = 0; row < rows; row++)`; the inner loop looks the same with `column` and `columns`.
  - **Hint 3:** `total = total + row + column` in the inner body; return `total`.
- **Starter code:**

  ```js
  function sumOfCoordinates(rows, columns) {
    // TODO: visit rows 0..rows-1 and columns 0..columns-1; add row + column for each cell
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Counting by Twos

- **Difficulty:** Beginner
- **Concepts:** a step of 2 in the inner loop's update, starting point of a loop
- **Problem description:** Count the cells in **even-numbered columns** (2, 4, 6, ...) of a grid with `rows` rows and `columns` columns, numbered from 1. Do not test each column with `%`: change where the inner loop starts and how it updates, so that it only ever visits even columns.
- **Input:** `rows` and `columns`, whole numbers.
- **Output:** the number of cells in even-numbered columns.
- **Constraints:** `0 <= rows <= 50` and `0 <= columns <= 50`.
- **Example:**

  ```text
  Input:  countEvenColumnCells(3, 5)
  Output: 6
  Input:  countEvenColumnCells(2, 1)
  Output: 0
  ```

- **Explanation:** With 5 columns the even columns are 2 and 4, so each of 3 rows has 2 such cells: 3 x 2 = 6. With 1 column there is no column 2, so the inner loop never runs.
- **Hints:**
  - **Hint 1:** Which column comes first in 2, 4, 6, ...? The inner counter starts there.
  - **Hint 2:** The update of a `for` header can be `column += 2` instead of `column++`.
  - **Hint 3:** `for (let column = 2; column <= columns; column += 2)`, inside an outer loop over the rows; add 1 per pass.
- **Starter code:**

  ```js
  function countEvenColumnCells(rows, columns) {
    // TODO: for every row, visit only columns 2, 4, 6, ... and count the cells
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Even Products

- **Difficulty:** Beginner
- **Concepts:** `%` on an expression of both counters, an `if` in the inner loop
- **Problem description:** In a `size` by `size` multiplication table the cell in row `r` and column `c` holds `r * c`. Count the cells that hold an **even** number. A number is even when dividing by 2 leaves remainder 0, which `%` can test.
- **Input:** `size`, a whole number: the number of rows and of columns.
- **Output:** how many cells hold an even product.
- **Constraints:** `1 <= size <= 100`.
- **Example:**

  ```text
  Input:  countEvenProducts(3)
  Output: 5
  Input:  countEvenProducts(1)
  Output: 0
  ```

- **Explanation:** The 3 by 3 table is `1 2 3`, `2 4 6`, `3 6 9`. The even cells are 2; 2, 4, 6; and 6: five. The 1 by 1 table holds only 1, which is odd.
- **Hints:**
  - **Hint 1:** Write the 3 by 3 table and circle the even numbers. Do you see a pattern?
  - **Hint 2:** The condition is `(row * column) % 2 === 0`; the parentheses make the multiplication happen first.
  - **Hint 3:** Loop over every cell and add 1 to `evenCells` whenever the condition is true.
- **Starter code:**

  ```js
  function countEvenProducts(size) {
    // TODO: count the cells of the size x size table whose product is even
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Handshakes

- **Difficulty:** Beginner
- **Concepts:** a dependent start (`first + 1`), counting each pair once
- **Problem description:** At a meeting, `people` people each shake hands **once** with every other person. How many handshakes happen? Number the people from 1. The outer loop picks `first`; the inner loop picks only the people **after** them (`second` starts at `first + 1`), so 1-2 is counted once and 2-1 never.
- **Input:** `people`, a whole number.
- **Output:** the number of handshakes.
- **Constraints:** `0 <= people <= 100`.
- **Example:**

  ```text
  Input:  countHandshakes(4)
  Output: 6
  Input:  countHandshakes(1)
  Output: 0
  ```

- **Explanation:** With 4 people the handshakes are 1-2, 1-3, 1-4, 2-3, 2-4, 3-4: person 1 shakes 3 hands, person 2 shakes 2 new ones, person 3 one, person 4 none. 3 + 2 + 1 + 0 = 6.
- **Hints:**
  - **Hint 1:** Why would starting the inner loop at 1 count every handshake twice, and count people shaking their own hand?
  - **Hint 2:** The inner start uses the outer counter: `second = first + 1`.
  - **Hint 3:** `for first 1..people`; `for second first + 1..people`; add 1 per pass.
- **Starter code:**

  ```js
  function countHandshakes(people) {
    // TODO: count each pair (first, second) with first < second exactly once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Triangular Table Sum

- **Difficulty:** Beginner
- **Concepts:** a dependent upper bound (`column <= row`), accumulating a sum
- **Problem description:** Look only at the part of a multiplication table **on or below the diagonal**: in row `r`, use columns `1` to `r`. Return the sum of `row * column` over those cells. The inner loop now runs 1 time in row 1, 2 times in row 2, and so on.
- **Input:** `size`, a whole number: the number of rows of the table.
- **Output:** the sum of `row * column` for all cells with `column <= row`.
- **Constraints:** `0 <= size <= 100`.
- **Example:**

  ```text
  Input:  sumLowerTable(3)
  Output: 25
  Input:  sumLowerTable(1)
  Output: 1
  ```

- **Explanation:** Row 1 gives 1. Row 2 gives 2 x 1 + 2 x 2 = 6. Row 3 gives 3 + 6 + 9 = 18. Total 1 + 6 + 18 = 25.
- **Hints:**
  - **Hint 1:** In which row does the inner loop run 3 times? What does that say about its limit?
  - **Hint 2:** The inner condition is `column <= row`, using the outer counter instead of `size`.
  - **Hint 3:** `total = total + row * column` in the inner body; return `total`.
- **Starter code:**

  ```js
  function sumLowerTable(size) {
    // TODO: for each row, visit columns 1 up to the row number and add row * column
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Order Matters

- **Difficulty:** Beginner
- **Concepts:** `!==` in the inner loop, ordered pairs
- **Problem description:** Count the **ordered pairs** `(a, b)` of different numbers from 1 to `maxValue`. Ordered means `(1, 2)` and `(2, 1)` are two pairs, like choosing a president and a vice president. Run both loops over the whole range and skip the case where the two numbers are equal. How does your answer relate to Problem 11?
- **Input:** `maxValue`, a whole number.
- **Output:** the number of ordered pairs of different numbers.
- **Constraints:** `0 <= maxValue <= 100`.
- **Example:**

  ```text
  Input:  countOrderedPairs(4)
  Output: 12
  Input:  countOrderedPairs(2)
  Output: 2
  ```

- **Explanation:** For `maxValue` 2 the pairs are (1, 2) and (2, 1). For 4, each of 4 numbers can be first, with 3 different numbers left for second: 4 x 3 = 12.
- **Hints:**
  - **Hint 1:** Both loops start at 1, which also visits (1, 1). What must the inner body do about it?
  - **Hint 2:** Count only when `a !== b`.
  - **Hint 3:** `for a 1..maxValue`; `for b 1..maxValue`; `if (a !== b) count++`.
- **Starter code:**

  ```js
  function countOrderedPairs(maxValue) {
    // TODO: count every (a, b) with a and b from 1 to maxValue and a different from b
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: List Every Pair

- **Difficulty:** Beginner
- **Concepts:** each pair once, building a text list, separators
- **Problem description:** Return all pairs `a-b` with `a < b` from numbers 1 to `maxValue` as one string, in visiting order, separated by single spaces, with no space at the start or end. This is Problem 11 again, but you build the list instead of counting it.
- **Input:** `maxValue`, a whole number.
- **Output:** a string such as `'1-2 1-3 2-3'`, or `''` when there are no pairs.
- **Constraints:** `0 <= maxValue <= 9`.
- **Example:**

  ```text
  Input:  listPairs(3)
  Output: 1-2 1-3 2-3
  Input:  listPairs(1)
  Output: (empty text)
  ```

- **Explanation:** For 3 the first number can be 1 (paired with 2 and 3) or 2 (paired with 3). The smaller number comes first, so `2-1` never appears. A single number has nobody to pair with.
- **Hints:**
  - **Hint 1:** Which inner start gives each pair once, smaller number first?
  - **Hint 2:** Add a space before a pair only when the list so far is not empty.
  - **Hint 3:** `list = list + first + '-' + second` in the inner body, after the optional space.
- **Starter code:**

  ```js
  function listPairs(maxValue) {
    // TODO: build the text "a-b a-c ..." of every pair with a < b
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Skip the Diagonal

- **Difficulty:** Beginner
- **Concepts:** `continue` in the inner loop, the diagonal of a table
- **Problem description:** In a `size` by `size` multiplication table the cells where row equals column form the **diagonal** (1, 4, 9, ...). Return the sum of all cells **not** on the diagonal. Use `continue` in the inner loop to skip the diagonal; remember that `continue` affects only the loop it sits in.
- **Input:** `size`, a whole number.
- **Output:** the sum of `row * column` over all cells with `row !== column`.
- **Constraints:** `0 <= size <= 100`.
- **Example:**

  ```text
  Input:  sumOffDiagonal(3)
  Output: 22
  Input:  sumOffDiagonal(1)
  Output: 0
  ```

- **Explanation:** The 3 by 3 table adds up to 36 and its diagonal 1 + 4 + 9 to 14, so the rest is 36 - 14 = 22. The 1 by 1 table has only its diagonal cell.
- **Hints:**
  - **Hint 1:** Which cells have `row === column`? Those are the ones to skip.
  - **Hint 2:** The first thing in the inner body is `if (row === column) { continue; }`.
  - **Hint 3:** After the `if`, add `row * column` to a total created before both loops.
- **Starter code:**

  ```js
  function sumOffDiagonal(size) {
    // TODO: add row * column for every cell, using continue to skip row === column
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Reset the Row Total

- **Difficulty:** Beginner
- **Concepts:** a per-row accumulator that must be reset, using the total after the inner loop
- **Problem description:** In a table with `rows` rows and `columns` columns, the **row total** of row `r` is `r * 1 + r * 2 + ... + r * columns`. Count the rows whose total is **greater than** `limit`. A row total is about one row, so it must start at 0 again for every row: create it inside the outer loop, and test it *after* the inner loop.
- **Input:** `rows`, `columns` and `limit`, whole numbers.
- **Output:** the number of rows whose total is greater than `limit`.
- **Constraints:** `0 <= rows <= 50`, `0 <= columns <= 50` and `0 <= limit <= 100000`.
- **Example:**

  ```text
  Input:  countBigRows(3, 3, 10)
  Output: 2
  Input:  countBigRows(3, 3, 100)
  Output: 0
  ```

- **Explanation:** With 3 columns the row totals are 6, 12 and 18. Rows 2 and 3 are above 10, so the answer is 2. None exceeds 100.
- **Hints:**
  - **Hint 1:** You need two variables: the current row's total and the number of big rows. Which is about the whole job?
  - **Hint 2:** `let rowTotal = 0;` goes inside the outer loop, before the inner loop.
  - **Hint 3:** After the inner loop, `if (rowTotal > limit)` add 1 to the count of big rows.
- **Starter code:**

  ```js
  function countBigRows(rows, columns, limit) {
    // TODO: compute each row's total (reset it for every row) and count the rows above limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Fix the Missing Reset

- **Difficulty:** Beginner
- **Concepts:** resetting the counter of an inner `while` loop, reading a wrong answer
- **Problem description:** This function should count every cell of a grid, using a `while` loop for the columns, but it only counts the first row. Run `fixCellCount(3, 4)`: it returns 4 instead of 12. Trace `row`, `column` and `cells` in a table, find the misplaced line, and fix it. Keep the `while`.
- **Input:** `rows` and `columns`, whole numbers.
- **Output:** the number of cells, `rows * columns`.
- **Constraints:** `0 <= rows <= 100` and `0 <= columns <= 100`.
- **Example:**

  ```text
  Input:  fixCellCount(3, 4)
  Output: 12
  Input:  fixCellCount(1, 5)
  Output: 5
  ```

- **Explanation:** A `for` header restarts its counter every row; a `while` does not, so you must reset it yourself. Here it is reset only once, so after row 1 the condition `column <= 4` is false every time.
- **Hints:**
  - **Hint 1:** Trace rows 1 and 2 with `columns` equal to 2. What is `column` when row 2 starts?
  - **Hint 2:** A value that must start fresh on every row belongs inside the outer loop.
  - **Hint 3:** Move `let column = 1;` into the outer loop, above the `while`.
- **Starter code:**

  ```js
  function fixCellCount(rows, columns) {
    // TODO: this version only counts the first row; find the bug and fix it
    let cells = 0;
    let column = 1;
    for (let row = 1; row <= rows; row++) {
      while (column <= columns) {
        cells++;
        column++;
      }
    }
    return cells;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Equal Letter Pairs

- **Difficulty:** Beginner
- **Concepts:** nested loops over string positions, comparing characters, each pair once
- **Problem description:** Count the pairs of positions in `text` that hold the **same character**. A pair is two positions `first < second`, and `text[first]` is the character at position `first` (positions start at 0). Capital and small letters differ. Use an outer loop for `first` and an inner loop starting at `first + 1`.
- **Input:** `text`, a string (it may be empty).
- **Output:** the number of position pairs with equal characters.
- **Constraints:** `0 <= text.length <= 100`.
- **Example:**

  ```text
  Input:  countEqualLetterPairs('abca')
  Output: 1
  Input:  countEqualLetterPairs('aaa')
  Output: 3
  ```

- **Explanation:** In `'abca'` only positions 0 and 3 hold the same letter, so 1 pair. In `'aaa'` the position pairs are (0,1), (0,2), (1,2): three, though there is one distinct letter.
- **Hints:**
  - **Hint 1:** The counters are positions: they run from 0 up to but not including `text.length`.
  - **Hint 2:** Start the inner counter at `first + 1`, so no position is compared with itself or counted twice.
  - **Hint 3:** `if (text[first] === text[second]) pairs++;`.
- **Starter code:**

  ```js
  function countEqualLetterPairs(text) {
    // TODO: compare every pair of positions (first < second) and count equal characters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Where Does a Number Appear

- **Difficulty:** Beginner
- **Concepts:** counting the cells that match a value, an equality test in the inner body
- **Problem description:** The number 12 appears in several cells of a 10 by 10 multiplication table (for example row 3, column 4 holds 3 x 4). Return **how many cells** of a `size` by `size` table hold exactly `value`. Rows and columns are numbered from 1, and the cell in row `r` and column `c` holds `r * c`.
- **Input:** `size` and `value`, whole numbers.
- **Output:** the number of cells whose product equals `value`.
- **Constraints:** `1 <= size <= 100` and `1 <= value <= 10000`.
- **Example:**

  ```text
  Input:  countInTable(10, 12)
  Output: 4
  Input:  countInTable(5, 7)
  Output: 0
  ```

- **Explanation:** In the 10 by 10 table, 12 appears at (2,6), (3,4), (4,3) and (6,2); (1,12) and (12,1) lie outside it. A 7 would need a column 7, which a 5 by 5 table lacks.
- **Hints:**
  - **Hint 1:** Visit every cell and compare its product with `value`.
  - **Hint 2:** Use `===` to ask the question; one `=` would store instead.
  - **Hint 3:** `if (row * column === value) matches++;` in the inner body; `return matches`.
- **Starter code:**

  ```js
  function countInTable(size, value) {
    // TODO: count the cells of the size x size table whose product is exactly value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Lock Combinations

- **Difficulty:** Beginner
- **Concepts:** three nested loops, the innermost body runs a product of three counts
- **Problem description:** A lock has three dials: the first shows `1` to `firstMax`, the second `1` to `secondMax`, the third `1` to `thirdMax`. A **code** is one number from each dial. Count the codes with three nested loops, one per dial. Predict first: the innermost body runs a product of three counts.
- **Input:** `firstMax`, `secondMax` and `thirdMax`, whole numbers.
- **Output:** the number of possible codes.
- **Constraints:** `0 <= firstMax, secondMax, thirdMax <= 30`.
- **Example:**

  ```text
  Input:  countLockCodes(2, 3, 4)
  Output: 24
  Input:  countLockCodes(5, 0, 3)
  Output: 0
  ```

- **Explanation:** For `(2, 3, 4)`: 2 choices for the first dial, for each 3 for the second, for each 4 for the third, 2 x 3 x 4 = 24. A dial with no numbers (`secondMax` 0) makes every code impossible, because its loop never runs.
- **Hints:**
  - **Hint 1:** One loop per dial, nested one inside the other.
  - **Hint 2:** The counter goes up in the innermost body, the only place that sees a number from every dial.
  - **Hint 3:** `for first 1..firstMax`; inside it `for second 1..secondMax`; inside that `for third 1..thirdMax`; `codes++`.
- **Starter code:**

  ```js
  function countLockCodes(firstMax, secondMax, thirdMax) {
    // TODO: three nested loops, one per dial; count the codes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Pairs With a Given Sum

- **Difficulty:** Basic
- **Concepts:** each pair once, a condition on the sum, edge cases of the pair rules
- **Problem description:** Count the pairs of **different** numbers `a < b` from 1 to `maxValue` with `a + b === target`. Because `a < b`, (3, 7) and (7, 3) are one pair, and (5, 5) is never a pair. Choose the inner start so that these rules hold by themselves.
- **Input:** `maxValue` and `target`, whole numbers.
- **Output:** the number of pairs.
- **Constraints:** `0 <= maxValue <= 200` and `0 <= target <= 500`.
- **Example:**

  ```text
  Input:  countSumPairs(10, 11)
  Output: 5
  Input:  countSumPairs(4, 2)
  Output: 0
  ```

- **Explanation:** For `(10, 11)` the pairs are (1,10), (2,9), (3,8), (4,7), (5,6). For `(4, 2)` the only way to make 2 is 1 + 1, which uses one number twice, so 0.
- **Hints:**
  - **Hint 1:** Which loop shape visits each pair of different numbers once? Think of Problem 11.
  - **Hint 2:** The inner body compares `first + second` with `target`.
  - **Hint 3:** `for first 1..maxValue`; `for second first + 1..maxValue`; `if (first + second === target) count++`.
- **Starter code:**

  ```js
  function countSumPairs(maxValue, target) {
    // TODO: count the pairs first < second, both from 1 to maxValue, with the given sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Aligned Table

- **Difficulty:** Basic
- **Concepts:** nested loops that build text, `padStart`, resetting the line, `'\n'`
- **Problem description:** The table of Problem 04 is hard to read when numbers have different lengths. Return a `size` by `size` table where every number is **right-aligned in a column `width` characters wide**, using `String(number).padStart(width)`, which adds spaces on the left up to `width`. Join cells with one space and rows with `'\n'` (none at the end).
- **Input:** `size` and `width`, whole numbers. `width` is large enough for the biggest product.
- **Output:** the table as one string.
- **Constraints:** `1 <= size <= 12` and `width` is at least the number of digits of `size * size`.
- **Example:**

  ```text
  Input:  alignedTable(3, 2)
  Output: " 1  2  3\n 2  4  6\n 3  6  9"   (three lines, each number two characters wide)
  Input:  alignedTable(1, 1)
  Output: "1"
  ```

- **Explanation:** In row 1, `1`, `2`, `3` become `' 1'`, `' 2'`, `' 3'`; with a single space between cells the row is `' 1  2  3'`.
- **Hints:**
  - **Hint 1:** `padStart` belongs to strings, so turn the product into text first with `String(...)`.
  - **Hint 2:** Pad each cell to `width`, then add the separator space before every cell except the first in its row.
  - **Hint 3:** `line = line + String(row * column).padStart(width);`, with separator and row reset as in Problem 04.
- **Starter code:**

  ```js
  function alignedTable(size, width) {
    // TODO: build rows of right-aligned cells, separated by one space; rows separated by '\n'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Palindrome Times

- **Difficulty:** Basic
- **Concepts:** hours times minutes, extracting digits with `%` and `Math.floor`, a condition on four digits
- **Problem description:** A digital clock shows `HH:MM`. A time is a **mirror time** when its four digits read the same backwards: `12:21` and `05:50` are, `12:34` is not. Count the mirror times from `00:00` to `lastHour:59`. The outer loop walks the hours `0` to `lastHour`, the inner loop the minutes `0` to `59`. Get the tens digit with `Math.floor(number / 10)` and the ones digit with `number % 10`.
- **Input:** `lastHour`, a whole number from 0 to 23.
- **Output:** the number of mirror times.
- **Constraints:** `0 <= lastHour <= 23`.
- **Example:**

  ```text
  Input:  countPalindromeTimes(0)
  Output: 1
  Input:  countPalindromeTimes(9)
  Output: 6
  ```

- **Explanation:** In hour 0 the only mirror time is `00:00`. Up to hour 9 the mirror times are 00:00, 01:10, 02:20, 03:30, 04:40, 05:50. After that, hour 6 would need minute 60, which does not exist.
- **Hints:**
  - **Hint 1:** `H1 H2 : M1 M2` is a mirror time when `H1 === M2` and `H2 === M1`.
  - **Hint 2:** Compute the four digits inside the inner body from `hour` and `minute`.
  - **Hint 3:** `hourTens = Math.floor(hour / 10)`, `hourOnes = hour % 10`, and the same for the minute.
- **Starter code:**

  ```js
  function countPalindromeTimes(lastHour) {
    // TODO: for every hour 0..lastHour and minute 0..59, count the times whose digits mirror
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Stop the Row Early

- **Difficulty:** Basic
- **Concepts:** `break` leaves only the inner loop, counting cells, doing less work
- **Problem description:** In a multiplication table the numbers in a row only grow to the right. So when counting cells with product **at most** `limit`, a row can be abandoned as soon as one product is too big. Write `countProductsUnder` with `break` in the inner loop. The outer loop must carry on with the next row, which starts small again.
- **Input:** `rows`, `columns` and `limit`, whole numbers.
- **Output:** how many cells (row from 1 to `rows`, column from 1 to `columns`) have a product less than or equal to `limit`.
- **Constraints:** `0 <= rows <= 50`, `0 <= columns <= 1000` and `0 <= limit <= 10000`.
- **Example:**

  ```text
  Input:  countProductsUnder(4, 4, 6)
  Output: 10
  Input:  countProductsUnder(3, 3, 0)
  Output: 0
  ```

- **Explanation:** With `limit` 6: row 1 has 4 cells, row 2 has 3 (2, 4, 6, then 8 stops it), row 3 has 2, row 4 has 1: 10 in all. With `limit` 0 every row stops at its first cell.
- **Hints:**
  - **Hint 1:** In each row, count the products that are small enough and stop at the first that is not.
  - **Hint 2:** Test first: `if (row * column > limit) { break; }`. Count only products that pass.
  - **Hint 3:** Which loop does `break` leave? Only the inner one, so the outer loop continues.
- **Starter code:**

  ```js
  function countProductsUnder(rows, columns, limit) {
    // TODO: in each row count products <= limit; break out of the row at the first product above limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Return From Both Loops

- **Difficulty:** Basic
- **Concepts:** `return` inside nested loops, search with early exit, a boolean result
- **Problem description:** Is there a pair of whole numbers `a` and `b`, each from 1 to `maxValue`, whose product is exactly `target`? Search with two nested loops and, at the first match, **return `true` at once**: `return` leaves both loops and the function, so no flag is needed. If the loops finish, return `false`.
- **Input:** `maxValue` and `target`, whole numbers.
- **Output:** `true` if some `a * b === target`, otherwise `false`.
- **Constraints:** `0 <= maxValue <= 200` and `0 <= target <= 40000`.
- **Example:**

  ```text
  Input:  hasProductPair(10, 24)
  Output: true
  Input:  hasProductPair(5, 7)
  Output: false
  ```

- **Explanation:** 24 = 3 x 8, both at most 10, so `true`. Seven could only be 1 x 7, but 7 is more than 5, so `false`.
- **Hints:**
  - **Hint 1:** Try every pair. Only existence matters, so the first match is enough.
  - **Hint 2:** Put `return true;` inside the `if` in the inner body, and `return false;` after both loops.
  - **Hint 3:** If you reach the line after the loops, no pair matched; that is why `false` can be returned there.
- **Starter code:**

  ```js
  function hasProductPair(maxValue, target) {
    // TODO: return true as soon as a * b equals target; return false if no pair does
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Fix the Break

- **Difficulty:** Basic
- **Concepts:** `break` leaves only the inner loop, a flag that stops both loops
- **Problem description:** `firstPairWithSum` should return the **first** pair `first + second` (`first < second`, both from 1 to `maxValue`, in loop visiting order) that adds up to `target`, as text such as `'1+10'`, or `'none'`. This version returns the **last** pair: `firstPairWithSum(10, 11)` gives `'5+6'`, not `'1+10'`. Trace it, find why the search keeps going, and fix it with a **flag** (a boolean that records "found it").
- **Input:** `maxValue` and `target`, whole numbers.
- **Output:** the first matching pair as text `'a+b'`, or `'none'`.
- **Constraints:** `0 <= maxValue <= 200` and `0 <= target <= 500`.
- **Example:**

  ```text
  Input:  firstPairWithSum(10, 11)
  Output: 1+10
  Input:  firstPairWithSum(5, 100)
  Output: none
  ```

- **Explanation:** (1, 10) is the first pair with sum 11. The `break` there leaves only the inner loop; the outer loop moves to `first` = 2, finds (2, 9), overwrites the answer, and so on until (5, 6).
- **Hints:**
  - **Hint 1:** Which loop does `break` leave? What does the other loop do next?
  - **Hint 2:** Add `let found = false;` before the loops and set it to `true` when you record the answer.
  - **Hint 3:** After the inner loop, `if (found) { break; }` stops the outer loop too.
- **Starter code:**

  ```js
  function firstPairWithSum(maxValue, target) {
    // TODO: this version returns the last matching pair; make it return the first
    let answer = 'none';
    for (let first = 1; first <= maxValue; first++) {
      for (let second = first + 1; second <= maxValue; second++) {
        if (first + second === target) {
          answer = first + '+' + second;
          break;
        }
      }
    }
    return answer;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Fix the Wrong Bound

- **Difficulty:** Basic
- **Concepts:** matching each loop's limit to the right quantity, testing with a rectangle
- **Problem description:** `countRectangleCells` should count the cells of a grid `width` cells wide and `height` cells tall: the outer loop walks the `height` rows, the inner loop the `width` columns. This version passes for a 3 by 3 grid, but `countRectangleCells(5, 2)` returns 4 instead of 10. Find the wrong loop limit and fix it. (A square test can never catch this bug.)
- **Input:** `width` and `height`, whole numbers.
- **Output:** the number of cells, `width * height`.
- **Constraints:** `0 <= width <= 100` and `0 <= height <= 100`.
- **Example:**

  ```text
  Input:  countRectangleCells(5, 2)
  Output: 10
  Input:  countRectangleCells(0, 5)
  Output: 0
  ```

- **Explanation:** A grid 5 wide and 2 tall has 2 rows of 5 cells: 10. A width of 0 makes every row empty, however tall the grid.
- **Hints:**
  - **Hint 1:** Say in words what each loop walks over and which input gives its size.
  - **Hint 2:** The inner loop walks over the columns, and the number of columns is the width.
  - **Hint 3:** Change the inner condition from `column <= height` to use `width`.
- **Starter code:**

  ```js
  function countRectangleCells(width, height) {
    // TODO: right for squares, wrong for rectangles; fix the loop limit
    let cells = 0;
    for (let row = 1; row <= height; row++) {
      for (let column = 1; column <= height; column++) {
        cells++;
      }
    }
    return cells;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Digits All Different

- **Difficulty:** Basic
- **Concepts:** three nested loops, combining conditions with `&&`, loops with different start values
- **Problem description:** Count the three-digit numbers whose digits are **all different**, with digits from `0` to `digitLimit`. The first (hundreds) digit cannot be 0. Use three nested loops: hundreds, tens, ones. For `digitLimit` 9 these are the numbers 102 to 987 with no repeated digit.
- **Input:** `digitLimit`, a whole number: the largest digit allowed.
- **Output:** how many numbers `hundreds tens ones` have three different digits.
- **Constraints:** `0 <= digitLimit <= 9`.
- **Example:**

  ```text
  Input:  countDistinctDigitNumbers(2)
  Output: 4
  Input:  countDistinctDigitNumbers(9)
  Output: 648
  ```

- **Explanation:** With digits 0, 1, 2 the numbers are 102, 120, 201, 210: four (012 does not count; 112 and 220 repeat a digit). With 0 to 9: 9 choices for the first digit, 9 for the second, 8 for the third: 648.
- **Hints:**
  - **Hint 1:** The hundreds loop starts at 1; the tens and ones loops start at 0.
  - **Hint 2:** Three digits are all different when `h !== t`, `h !== o` and `t !== o`.
  - **Hint 3:** Join the three tests with `&&` in the innermost body and count the matches.
- **Starter code:**

  ```js
  function countDistinctDigitNumbers(digitLimit) {
    // TODO: loop over hundreds (1..digitLimit), tens and ones (0..digitLimit); count all-different digits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Shared Letters

- **Difficulty:** Basic
- **Concepts:** nested loops over two strings, a flag per outer pass, `break` from the inner loop
- **Problem description:** Count the positions of `first` whose letter **also appears somewhere in `second`**. For each position of `first`, scan all of `second` with an inner loop; when the letter is found, set a flag and `break`. Do not use `includes` or `indexOf`: the inner loop *is* that search. Count positions, so two equal letters in `first` both count. Capital and small letters differ.
- **Input:** `first` and `second`, two strings (either may be empty).
- **Output:** the number of positions of `first` whose letter occurs in `second`.
- **Constraints:** `0 <= first.length, second.length <= 100`.
- **Example:**

  ```text
  Input:  countSharedLetters('hello', 'world')
  Output: 3
  Input:  countSharedLetters('abc', 'xyz')
  Output: 0
  ```

- **Explanation:** In `'hello'`, h and e are not in `'world'`, but both l's and the o are: 3. Nothing in `'abc'` appears in `'xyz'`.
- **Hints:**
  - **Hint 1:** The flag is about one letter of `first`, so set it to `false` inside the outer loop before the inner loop.
  - **Hint 2:** In the inner loop, when `first[i] === second[j]`, set the flag to `true` and `break`.
  - **Hint 3:** After the inner loop, if the flag is `true`, add 1 to the count.
- **Starter code:**

  ```js
  function countSharedLetters(first, second) {
    // TODO: for each position of first, scan second; count the positions whose letter is found
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Count the Work Until Found

- **Difficulty:** Basic
- **Concepts:** a flag that ends both loops, counting how many pairs were examined
- **Problem description:** A search tries the pairs `(first, second)`, both from 1 to `maxValue`, in loop order, until `first * second === target`. Return **how many pairs were examined**, counting the matching one; if none matches, all were examined. Count each pair at the top of the inner body, and stop both loops with a flag (do not `return` inside the loops).
- **Input:** `maxValue` and `target`, whole numbers.
- **Output:** the number of pairs examined.
- **Constraints:** `0 <= maxValue <= 100` and `0 <= target <= 10000`.
- **Example:**

  ```text
  Input:  stepsUntilProduct(4, 6)
  Output: 7
  Input:  stepsUntilProduct(3, 100)
  Output: 9
  ```

- **Explanation:** For `(4, 6)` the order is (1,1), (1,2), (1,3), (1,4), (2,1), (2,2), (2,3); the seventh, (2, 3), has product 6. A target of 100 cannot be reached in a 3 by 3 table, so all 9 pairs are examined.
- **Hints:**
  - **Hint 1:** Add 1 to a `steps` counter first in the inner body, so a match is counted too.
  - **Hint 2:** On a match set `found = true` and `break`; after the inner loop, `if (found) break;`.
  - **Hint 3:** Return `steps` after the loops; it covers both "found" and "not found".
- **Starter code:**

  ```js
  function stepsUntilProduct(maxValue, target) {
    // TODO: count the pairs examined until first * second equals target (or all of them)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Skip the Inner Loop

- **Difficulty:** Intermediate
- **Concepts:** an inner loop that computes a sum, replacing it with a formula, counting the work
- **Problem description:** For each `i` from 1 to `n`, the **running sum** of `i` is `1 + 2 + ... + i`. Return the sum of all these running sums: for `n` = 3 that is 1 + (1 + 2) + (1 + 2 + 3) = 10. Write it **twice**: first with an inner loop adding 1 to `i`; then without the inner loop, using `1 + 2 + ... + i = i * (i + 1) / 2`. Count the inner body runs of the first version and the loop passes of the second.
- **Input:** `n`, a whole number.
- **Output:** the sum of the running sums of 1, 2, ..., `n`.
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  totalOfRunningSums(4)
  Output: 20
  Input:  totalOfRunningSums(0)
  Output: 0
  ```

- **Explanation:** The running sums for `n` = 4 are 1, 3, 6, 10, and 1 + 3 + 6 + 10 = 20.
- **Hints:**
  - **Hint 1:** How many numbers does the inner loop add in the last pass?
  - **Hint 2:** The first version needs a running sum that restarts at 0 for each `i`.
  - **Hint 3:** The second version's loop body is one line: add `i * (i + 1) / 2` to the total.
- **Starter code:**

  ```js
  function totalOfRunningSums(n) {
    // TODO: add up 1, 1+2, 1+2+3, ... for i from 1 to n; first with an inner loop, then with a formula
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Third Loop Not Needed

- **Difficulty:** Intermediate
- **Concepts:** three nested loops, deriving the third value instead of looping, doing less work
- **Problem description:** Count the **ordered triples** `(a, b, c)` of whole numbers, each at least 1, with `a + b + c === total`; (1, 1, 2), (1, 2, 1) and (2, 1, 1) are three triples. First use three loops, each from 1 to `total`. Then notice that once `a` and `b` are chosen, `c` is forced to be `total - a - b`: drop the third loop and just check that it is at least 1.
- **Input:** `total`, a whole number.
- **Output:** the number of ordered triples of positive whole numbers that add up to `total`.
- **Constraints:** `0 <= total <= 60`.
- **Example:**

  ```text
  Input:  countSumTriples(4)
  Output: 3
  Input:  countSumTriples(2)
  Output: 0
  ```

- **Explanation:** For 4 the triples are (1,1,2), (1,2,1) and (2,1,1). Three positive numbers add up to at least 3, so a total of 2 allows none.
- **Hints:**
  - **Hint 1:** In the three-loop version the innermost body tests `a + b + c === total`.
  - **Hint 2:** With `a` and `b` fixed, which `c` makes the sum right? `total - a - b`.
  - **Hint 3:** In the two-loop version count the pair `(a, b)` when `total - a - b >= 1`.
- **Starter code:**

  ```js
  function countSumTriples(total) {
    // TODO: count ordered triples a + b + c = total (each at least 1); then try with only two loops
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Lattice Points

- **Difficulty:** Intermediate
- **Concepts:** counters that start below zero, a condition built from both counters, loop limits from one input
- **Problem description:** A **lattice point** is a point `(x, y)` with whole-number `x` and `y`, possibly negative. Count the lattice points **inside or on** a circle of radius `radius` centred at `(0, 0)`: those with `x * x + y * y <= radius * radius`. Both `x` and `y` range from `-radius` to `radius`, so both loops start at a negative number.
- **Input:** `radius`, a whole number.
- **Output:** the number of lattice points `(x, y)` with `x * x + y * y <= radius * radius`.
- **Constraints:** `0 <= radius <= 100`.
- **Example:**

  ```text
  Input:  countLatticePoints(1)
  Output: 5
  Input:  countLatticePoints(0)
  Output: 1
  ```

- **Explanation:** For radius 1 the points are (0,0), (1,0), (-1,0), (0,1), (0,-1); (1,1) is too far (1 + 1 = 2 > 1). For radius 0 the only point is (0, 0).
- **Hints:**
  - **Hint 1:** A counter may be negative: `for (let x = -radius; x <= radius; x++)`.
  - **Hint 2:** The two loops cover a square of points around the centre; the `if` keeps those near enough.
  - **Hint 3:** Square with multiplication; `(-2) * (-2)` is 4, so negatives need no special case.
- **Starter code:**

  ```js
  function countLatticePoints(radius) {
    // TODO: loop x and y from -radius to radius; count the points with x*x + y*y <= radius*radius
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: First Repeated Letter

- **Difficulty:** Intermediate
- **Concepts:** the inner loop looks at earlier positions (`j < i`), `return` from nested loops, returning text
- **Problem description:** Scan `text` left to right and return the first letter that **has already appeared earlier**: the letter at the smallest position `i` for which some position `j < i` holds the same letter. Return `''` if no letter repeats. The inner loop looks *backwards*: position `i` only needs the positions before it. Capital and small letters differ.
- **Input:** `text`, a string.
- **Output:** the repeating letter (as a one-character string), or `''`.
- **Constraints:** `0 <= text.length <= 200`.
- **Example:**

  ```text
  Input:  firstRepeatedLetter('abcab')
  Output: a
  Input:  firstRepeatedLetter('abc')
  Output: (empty text)
  ```

- **Explanation:** In `'abcab'` positions 0, 1, 2 are new. At position 3 the `a` appeared before (position 0), so the answer is `a`; the `b` at position 4 repeats too, but later.
- **Hints:**
  - **Hint 1:** Outer loop: every position `i`. Inner loop: the positions before it, 0 up to `i - 1`.
  - **Hint 2:** The inner condition `j < i` is a dependent bound that grows with the outer counter.
  - **Hint 3:** On `text[j] === text[i]`, `return text[i];`. After both loops, `return '';`.
- **Starter code:**

  ```js
  function firstRepeatedLetter(text) {
    // TODO: for each position i look at the positions j < i; return the first letter seen before
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Remove Repeated Letters

- **Difficulty:** Intermediate
- **Concepts:** an inner scan with a flag, building a string, scanning the answer so far
- **Problem description:** Return `text` keeping only the **first** occurrence of each letter, in order: `'banana'` becomes `'ban'`. Build the answer in a string `result`. For each letter of `text`, scan **the `result` so far** (not the original text) with an inner loop: if the letter is there, skip it; otherwise add it. The flag "already there?" is about one letter, so it restarts for every letter.
- **Input:** `text`, a string.
- **Output:** the letters of `text` without repeats, as a string.
- **Constraints:** `0 <= text.length <= 200`.
- **Example:**

  ```text
  Input:  removeRepeatedLetters('banana')
  Output: ban
  Input:  removeRepeatedLetters('hello')
  Output: helo
  ```

- **Explanation:** In `'hello'` the second `l` is already in `'hel'`, so it is skipped; the `o` is new. In `'banana'` the later a's and n's find themselves in `'ban'`.
- **Hints:**
  - **Hint 1:** For each letter, one question: is it already in `result`?
  - **Hint 2:** Set `let isNew = true;` inside the outer loop; loop over `result`; on a match set `isNew = false` and `break`.
  - **Hint 3:** After the inner loop, `if (isNew) result = result + text[i];`.
- **Starter code:**

  ```js
  function removeRepeatedLetters(text) {
    // TODO: keep each letter only the first time it appears; scan the result built so far
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Squares in a Grid

- **Difficulty:** Intermediate
- **Concepts:** a quantity that depends on both counters, choosing the smaller of two numbers, summing per-cell counts
- **Problem description:** A grid has `rows` rows and `columns` columns of unit cells. How many **squares** (any size: 1 by 1, 2 by 2, ..., sides along the grid lines) does it contain? Count them by their **top-left cell**. A square with its top-left corner at `(row, column)` can have any side up to the smaller of "rows from here to the bottom" and "columns from here to the right edge"; every smaller side fits too, so each cell adds that smaller number.
- **Input:** `rows` and `columns`, whole numbers.
- **Output:** the total number of squares.
- **Constraints:** `0 <= rows <= 100` and `0 <= columns <= 100`.
- **Example:**

  ```text
  Input:  countSquaresInGrid(2, 3)
  Output: 8
  Input:  countSquaresInGrid(3, 3)
  Output: 14
  ```

- **Explanation:** A 2 by 3 grid holds 6 squares of side 1 and 2 of side 2: 8. A 3 by 3 grid has 9 + 4 + 1 = 14.
- **Hints:**
  - **Hint 1:** For the cell at `(row, column)` the room below, including its own row, is `rows - row + 1`. What is the room to the right?
  - **Hint 2:** The largest side is the smaller of the two rooms; pick it with an `if`.
  - **Hint 3:** Add that largest side to a running total for every cell.
- **Starter code:**

  ```js
  function countSquaresInGrid(rows, columns) {
    // TODO: for each cell add the largest square side that fits with that cell as its top-left corner
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Find Two Numbers

- **Difficulty:** Intermediate
- **Concepts:** brute-force search over pairs, `return` from nested loops, two conditions at once
- **Problem description:** Two secret whole numbers `a <= b`, each from 1 to 100, have a known sum and product. Find them by trying every pair, and return `'a,b'` (smaller first), or `'none'`. The numbers may be equal, so let the inner loop start at `a`. Return as soon as a pair satisfies **both** conditions.
- **Input:** `sum` and `product`, whole numbers.
- **Output:** the pair as `'a,b'`, or `'none'`.
- **Constraints:** `0 <= sum <= 200` and `0 <= product <= 10000`.
- **Example:**

  ```text
  Input:  findTwoNumbers(7, 12)
  Output: 3,4
  Input:  findTwoNumbers(5, 7)
  Output: none
  ```

- **Explanation:** 3 + 4 = 7 and 3 x 4 = 12, so `3,4`. For sum 5 the pairs are (1,4) with product 4 and (2,3) with product 6; none gives 7, so `'none'`.
- **Hints:**
  - **Hint 1:** Two loops over 1 to 100 cover every pair. Which start for `b` allows equal numbers?
  - **Hint 2:** One `if` with `&&` tests both the sum and the product.
  - **Hint 3:** Inside the `if`, `return a + ',' + b;`. After the loops, `return 'none';`.
- **Starter code:**

  ```js
  function findTwoNumbers(sum, product) {
    // TODO: try every pair a <= b from 1 to 100; return 'a,b' for the pair matching both sum and product
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Sum of Factorials

- **Difficulty:** Intermediate
- **Concepts:** an inner loop that computes a product, the same work repeated, reusing the previous result
- **Problem description:** The **factorial** `k!` is `1 * 2 * ... * k` (and `1!` is 1). Return `1! + 2! + ... + n!`. Write it first with an inner loop that computes `k!` from scratch for each `k`. Then improve it: `k!` is `(k - 1)!` times `k`, so one loop can carry the previous factorial along and avoid repeating multiplications.
- **Input:** `n`, a whole number.
- **Output:** the sum of the factorials of 1 to `n`.
- **Constraints:** `0 <= n <= 15` (the result stays below 2 to the power 53, so it is exact).
- **Example:**

  ```text
  Input:  sumOfFactorials(4)
  Output: 33
  Input:  sumOfFactorials(0)
  Output: 0
  ```

- **Explanation:** 1! = 1, 2! = 2, 3! = 6, 4! = 24, and 1 + 2 + 6 + 24 = 33. With `n` = 0 there is nothing to add.
- **Hints:**
  - **Hint 1:** For each `k`, a fresh `factorial` starts at 1 (a 0 would ruin the product).
  - **Hint 2:** The inner loop multiplies `factorial` by 2, 3, ..., `k`.
  - **Hint 3:** For the improved version keep `factorial` outside the loop and do `factorial = factorial * k` once per pass.
- **Starter code:**

  ```js
  function sumOfFactorials(n) {
    // TODO: add 1! + 2! + ... + n!; first with an inner loop, then reusing the previous factorial
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Digit Totals

- **Difficulty:** Intermediate
- **Concepts:** a `while` loop inside a `for` loop, resetting the working copy of a number, digits with `%` and `Math.floor`
- **Problem description:** The **digit sum** of a number is the sum of its digits: 407 gives 4 + 0 + 7 = 11. Return the total of the digit sums of all numbers from 1 to `limit`. A `for` loop visits the numbers; inside it a `while` loop takes the last digit with `% 10` and removes it with `Math.floor(remaining / 10)` until nothing is left. Work on a **copy**, so the outer counter is not damaged.
- **Input:** `limit`, a whole number.
- **Output:** the sum of the digits of 1, 2, ..., `limit`.
- **Constraints:** `0 <= limit <= 100000`.
- **Example:**

  ```text
  Input:  sumOfAllDigits(12)
  Output: 51
  Input:  sumOfAllDigits(0)
  Output: 0
  ```

- **Explanation:** 1 to 9 add up to 45; then 10 contributes 1, 11 contributes 2, 12 contributes 3: 45 + 1 + 2 + 3 = 51.
- **Hints:**
  - **Hint 1:** Which loop is the outer one: over numbers or over digits? The `while` belongs to one number.
  - **Hint 2:** In the `for` body, `let remaining = number;` gives a fresh copy. The `while` condition is `remaining > 0`.
  - **Hint 3:** In the `while` body add `remaining % 10` to the total, then `remaining = Math.floor(remaining / 10)`.
- **Starter code:**

  ```js
  function sumOfAllDigits(limit) {
    // TODO: for every number 1..limit, add up its digits with a while loop; return the grand total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Compare the Comparisons

- **Difficulty:** Intermediate
- **Concepts:** counting the work of three inner-loop shapes, comparing versions, dependent starts
- **Problem description:** Three programs compare items numbered 1 to `n`. A compares every `i` with every `j` from 1 to `n`; B compares `i` with `j` from `i` to `n`; C compares `i` with `j` from `i + 1` to `n`. Count how many comparisons each makes (without comparing anything real) and return the counts as text `A:B:C`.
- **Input:** `n`, a whole number.
- **Output:** a string `'A:B:C'` with the three counts.
- **Constraints:** `0 <= n <= 200`.
- **Example:**

  ```text
  Input:  compareComparisons(4)
  Output: 16:10:6
  Input:  compareComparisons(0)
  Output: 0:0:0
  ```

- **Explanation:** For `n` = 4: A makes 4 x 4 = 16, B makes 4 + 3 + 2 + 1 = 10, C makes 3 + 2 + 1 + 0 = 6. For `n` = 0 there are no items.
- **Hints:**
  - **Hint 1:** One outer loop can serve all three counts, with three inner loops one after another.
  - **Hint 2:** The inner loops differ only in their start: 1, `i` and `i + 1`.
  - **Hint 3:** Use three counters and `return countA + ':' + countB + ':' + countC`.
- **Starter code:**

  ```js
  function compareComparisons(n) {
    // TODO: count the inner body runs of three loop shapes; return them as 'A:B:C'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Pythagorean Triples

- **Difficulty:** Medium
- **Concepts:** three nested loops with dependent starts, a condition on three counters, brute-force search
- **Problem description:** A **Pythagorean triple** is three whole numbers `a < b < c` with `a * a + b * b === c * c`, such as 3, 4, 5. Count the triples with `c <= limit`. Use three nested loops with dependent starts: `a` from 1, `b` from `a + 1`, `c` from `b + 1`, all up to `limit`, so each triple is visited once.
- **Input:** `limit`, a whole number: the largest value allowed for `c`.
- **Output:** the number of triples.
- **Constraints:** `0 <= limit <= 100`.
- **Example:**

  ```text
  Input:  countPythagoreanTriples(5)
  Output: 1
  Input:  countPythagoreanTriples(20)
  Output: 6
  ```

- **Explanation:** For limit 5 only (3, 4, 5) works. Up to 20: (3,4,5), (5,12,13), (6,8,10), (8,15,17), (9,12,15), (12,16,20): six. Multiples such as (6,8,10) count separately.
- **Hints:**
  - **Hint 1:** Which values of `a` must you try, and where do `b` and `c` start so that `a < b < c`?
  - **Hint 2:** The innermost body tests `a * a + b * b === c * c`.
  - **Hint 3:** With limit 100, how many innermost runs are there? Could the `c` loop stop once `c * c` exceeds `a * a + b * b`?
- **Starter code:**

  ```js
  function countPythagoreanTriples(limit) {
    // TODO: three nested loops (a < b < c <= limit); count the triples with a*a + b*b === c*c
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Nugget Packs

- **Difficulty:** Medium
- **Concepts:** three nested loops over "how many of each", loop limits from a total, early `return`
- **Problem description:** A shop sells nuggets only in packs of **6, 9 and 20**. Can you buy **exactly** `count` nuggets, with any number of each pack (including none)? Use three nested loops: how many 6-packs, how many 9-packs, how many 20-packs. A loop stops before its packs alone exceed `count` (for example `sixPacks * 6 <= count`). Return `true` at the first exact total, otherwise `false`. Buying nothing gives 0.
- **Input:** `count`, a whole number.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= count <= 100`.
- **Example:**

  ```text
  Input:  canBuyNuggets(15)
  Output: true
  Input:  canBuyNuggets(43)
  Output: false
  ```

- **Explanation:** 15 = 6 + 9. No combination of 6, 9 and 20 makes 43, the largest number that cannot be made (everything from 44 up can).
- **Hints:**
  - **Hint 1:** Each loop counts packs, not nuggets: nuggets = `6 * sixPacks + 9 * ninePacks + 20 * twentyPacks`.
  - **Hint 2:** Start each counter at 0 and let it run while its own packs do not exceed `count`.
  - **Hint 3:** In the innermost body, if the total equals `count`, `return true;`. After all loops, `return false;`.
- **Starter code:**

  ```js
  function canBuyNuggets(count) {
    // TODO: try every number of 6-packs, 9-packs and 20-packs; return true if one totals exactly count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Ways to Make Change

- **Difficulty:** Medium
- **Concepts:** nested loops over "how many of each coin", a leftover that is forced, counting combinations
- **Problem description:** In how many different ways can you pay `amount` cents with coins of 1, 5, 10 and 25 cents? Ways differ in the number of some coin; order does not matter. Loop over how many quarters, dimes and nickels you use. The rest is paid with pennies, so there is **exactly one** way to finish whenever those coins do not exceed the amount.
- **Input:** `amount`, a whole number of cents.
- **Output:** the number of different ways.
- **Constraints:** `0 <= amount <= 200`.
- **Example:**

  ```text
  Input:  countCoinWays(10)
  Output: 4
  Input:  countCoinWays(0)
  Output: 1
  ```

- **Explanation:** 10 cents can be paid as 10 pennies; 1 nickel and 5 pennies; 2 nickels; or 1 dime: four ways. For 0 cents there is one way: no coins.
- **Hints:**
  - **Hint 1:** Each loop counts coins of one kind from 0, stopping when that kind alone would exceed the amount.
  - **Hint 2:** The value used so far is `25 * quarters + 10 * dimes + 5 * nickels`. If it is at most `amount`, pennies pay the rest.
  - **Hint 3:** Add 1 for every combination whose used value is at most `amount`.
- **Starter code:**

  ```js
  function countCoinWays(amount) {
    // TODO: loop over quarters, dimes and nickels; pennies pay the rest; count the valid combinations
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Rectangles in a Grid

- **Difficulty:** Medium
- **Concepts:** four nested loops, choosing two lines in each direction, independent choices, a faster version
- **Problem description:** A grid of `rows` by `columns` cells is drawn with `rows + 1` horizontal lines (numbered 0 to `rows`) and `columns + 1` vertical lines. A **rectangle** of any size is made by choosing two horizontal lines (`top < bottom`) and two vertical lines (`left < right`). Count all rectangles, squares and single cells included. First use four nested loops; then notice that the horizontal and vertical choices are independent.
- **Input:** `rows` and `columns`, whole numbers.
- **Output:** the number of rectangles.
- **Constraints:** `0 <= rows <= 20` and `0 <= columns <= 20`.
- **Example:**

  ```text
  Input:  countRectangles(2, 2)
  Output: 9
  Input:  countRectangles(2, 3)
  Output: 18
  ```

- **Explanation:** A 2 by 2 grid has 4 single cells, 4 two-cell rectangles and 1 big square: 9. With 3 horizontal lines there are 3 ways to choose top and bottom, and 3 ways to choose left and right: 3 x 3 = 9.
- **Hints:**
  - **Hint 1:** `bottom` must be greater than `top`, and `right` greater than `left`: start each inner loop one above its outer counter.
  - **Hint 2:** The innermost body just adds 1: every choice of four lines is a rectangle.
  - **Hint 3:** For the faster version, count the `(top, bottom)` pairs in one pair of loops, the `(left, right)` pairs in another, and multiply.
- **Starter code:**

  ```js
  function countRectangles(rows, columns) {
    // TODO: count the choices top < bottom and left < right; first with four loops, then with two pairs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Repeated Digit

- **Difficulty:** Medium
- **Concepts:** nested `while` loops, working copies of a number, early `return`, resetting the inner copy
- **Problem description:** Does the whole number `number` contain the **same digit twice** (not necessarily side by side)? `1231` does, `1234` does not. Use two nested `while` loops and no strings. The outer loop peels digits off a copy of the number from the right. For each digit, the inner loop walks a **fresh second copy of the digits to its left**. Return `true` at the first equal pair, `false` if the loops end.
- **Input:** `number`, a whole number.
- **Output:** `true` if some digit appears at least twice, otherwise `false`.
- **Constraints:** `0 <= number <= 1000000000`.
- **Example:**

  ```text
  Input:  hasRepeatedDigit(1231)
  Output: true
  Input:  hasRepeatedDigit(1234)
  Output: false
  ```

- **Explanation:** In `1231` the last digit is 1; the digits to its left are 3, 2, 1, and the last equals it: `true`. In `1234` the 4 differs from 3, 2, 1, then 3 differs from 2 and 1, then 2 from 1.
- **Hints:**
  - **Hint 1:** The last digit of `outerRest` is `outerRest % 10`; removing it is `Math.floor(outerRest / 10)`.
  - **Hint 2:** For each outer digit, create `innerRest` from the digits to its left **inside** the outer loop, so it restarts.
  - **Hint 3:** The inner loop compares `innerRest % 10` with the outer digit, then removes its own last digit.
- **Starter code:**

  ```js
  function hasRepeatedDigit(number) {
    // TODO: for each digit, compare it with every digit to its left; return true on the first match
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Find the Pattern

- **Difficulty:** Medium
- **Concepts:** naive text search, an inner loop that checks a match character by character, overlapping matches
- **Problem description:** Count how many times `pattern` occurs in `text`, **overlaps included**: `'aba'` occurs 3 times in `'abababa'` (at positions 0, 2, 4). Do not use `indexOf`, `includes` or `slice`: the loops are the search. The outer loop tries every **start position**; the inner loop compares the pattern with the text one character at a time and `break`s at the first mismatch. A flag records whether everything matched.
- **Input:** `text` and `pattern`, two strings.
- **Output:** the number of start positions where the whole pattern matches.
- **Constraints:** `0 <= text.length <= 200` and `1 <= pattern.length <= 20` (the pattern is never empty). Capital and small letters are different.
- **Example:**

  ```text
  Input:  countOccurrences('abababa', 'aba')
  Output: 3
  Input:  countOccurrences('abc', 'abcd')
  Output: 0
  ```

- **Explanation:** `aba` matches at positions 0, 2 and 4 of `'abababa'`, overlapping. A pattern longer than the text can never fit.
- **Hints:**
  - **Hint 1:** The last start at which the pattern still fits is `text.length - pattern.length`.
  - **Hint 2:** For each start, `let isMatch = true;`, loop `j` over the pattern, and compare `text[start + j]` with `pattern[j]`.
  - **Hint 3:** On a mismatch set `isMatch = false` and `break`. After the inner loop, count the start if `isMatch` is `true`.
- **Starter code:**

  ```js
  function countOccurrences(text, pattern) {
    // TODO: try every start position; compare character by character; count the full matches
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Longest Shared Piece

- **Difficulty:** Medium
- **Concepts:** three levels of work over two strings, a `while` loop that extends a match, best-so-far
- **Problem description:** Find the length of the longest piece of **consecutive characters** that appears in both `first` and `second`. For `'abcdef'` and `'zcdez'` it is `'cde'`, length 3. For every start `i` in `first` and every start `j` in `second`, a `while` loop extends the match while the characters agree; remember the longest. The extension length is about one `(i, j)` pair, so it restarts from 0 each time.
- **Input:** `first` and `second`, two strings (either may be empty).
- **Output:** the length of the longest common piece, or 0 if they share no character.
- **Constraints:** `0 <= first.length, second.length <= 100`. Capital and small letters are different.
- **Example:**

  ```text
  Input:  longestCommonSubstringLength('abcdef', 'zcdez')
  Output: 3
  Input:  longestCommonSubstringLength('abc', 'xyz')
  Output: 0
  ```

- **Explanation:** `c`, `cd` and `cde` appear in both strings; `cde` is longest. The second pair shares no letter, so not even a piece of length 1.
- **Hints:**
  - **Hint 1:** Two loops choose where to start in each string. What does the third loop do?
  - **Hint 2:** The `while` condition has three parts joined by `&&`: inside `first`, inside `second`, characters equal.
  - **Hint 3:** After the `while`, compare its `length` with `best` and keep the larger.
- **Starter code:**

  ```js
  function longestCommonSubstringLength(first, second) {
    // TODO: for each pair of start positions extend the match with a while loop; keep the longest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Palindromic Substrings

- **Difficulty:** Medium
- **Concepts:** every start and end position, checking from both ends, a faster version that expands from centres
- **Problem description:** A **palindrome** reads the same forwards and backwards (`'aba'`, `'abba'`, a single letter). Count the palindromic **substrings** (pieces of consecutive characters) of `text`. Pieces at different positions count separately, so `'aaa'` has 6: three `a`, two `aa`, one `aaa`. First brute force: for every `start` and `end >= start`, check the piece from both ends. Then improve it by growing palindromes outwards from each centre.
- **Input:** `text`, a string.
- **Output:** the number of palindromic substrings.
- **Constraints:** `0 <= text.length <= 100`.
- **Example:**

  ```text
  Input:  countPalindromicSubstrings('aaa')
  Output: 6
  Input:  countPalindromicSubstrings('abba')
  Output: 6
  ```

- **Explanation:** In `'abba'` the palindromes are the four single letters, `'bb'` and `'abba'`: six. `'ab'` and `'abb'` are not.
- **Hints:**
  - **Hint 1:** Two outer loops choose `start` and `end`; the check of one piece is a `while` loop inside.
  - **Hint 2:** Check with `left = start` and `right = end`; while `left < right`, compare and move both inwards.
  - **Hint 3:** A palindrome has a centre: a letter (odd length) or the gap between two letters (even). Expand outwards while the ends match, counting each success.
- **Starter code:**

  ```js
  function countPalindromicSubstrings(text) {
    // TODO: count the substrings that read the same in both directions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Longest Collatz Chain

- **Difficulty:** Medium
- **Concepts:** a `while` loop inside a `for` loop, a working copy that restarts for every number, best-so-far
- **Problem description:** The **Collatz rule** repeats on a positive whole number: if even, halve it; if odd, triple it and add 1; stop at 1. From 6 the chain is 6, 3, 10, 5, 16, 8, 4, 2, 1: **8 steps**. For each start from 1 to `limit`, count the steps, and return the start with the **most steps** (the smallest on ties). In this range every chain reaches 1.
- **Input:** `limit`, a whole number.
- **Output:** the starting number from 1 to `limit` with the longest chain.
- **Constraints:** `1 <= limit <= 10000`.
- **Example:**

  ```text
  Input:  longestCollatzStart(10)
  Output: 9
  Input:  longestCollatzStart(1)
  Output: 1
  ```

- **Explanation:** Among 1 to 10, the start 9 needs 19 steps, more than any other (7 needs 16, 6 needs 8). With `limit` 1 only 1 exists, needing 0 steps.
- **Hints:**
  - **Hint 1:** The `for` loop picks the start; the `while` loop follows its chain to 1.
  - **Hint 2:** Create `current` (a copy of the start) and `steps` inside the `for` body, so they restart each time.
  - **Hint 3:** After the `while`, if `steps` is **greater than** `bestSteps`, remember both. Strictly greater keeps the smallest start on ties.
- **Starter code:**

  ```js
  function longestCollatzStart(limit) {
    // TODO: follow the Collatz chain of every start from 1 to limit; return the start with most steps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Letters in Order

- **Difficulty:** Medium
- **Concepts:** pairs of positions in a string, brute force, then one pass with a running count
- **Problem description:** Count pairs of positions `i < j` in `text` where the character at `i` is `first` and the character at `j` is `second` (single characters). In `'abab'` with `'a'` and `'b'` the pairs are (0,1), (0,3), (2,3). Write the **nested-loop** version first. Then improve it to a **single loop**: keep a count of `first` letters seen so far, and each time you meet a `second` letter, add that count.
- **Input:** `text`, a string; `first` and `second`, one-character strings (they may be equal).
- **Output:** the number of pairs.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  countLetterPairsInOrder('abab', 'a', 'b')
  Output: 3
  Input:  countLetterPairsInOrder('baab', 'a', 'b')
  Output: 2
  ```

- **Explanation:** In `'baab'` the `a`s are at positions 1 and 2 and the last `b` at 3: 2 pairs. The `b` at position 0 has no `a` before it.
- **Hints:**
  - **Hint 1:** Nested version: outer `i`, inner `j` after it, count when `text[i] === first && text[j] === second`.
  - **Hint 2:** Single-loop version: each `second` letter pairs with every earlier `first` letter.
  - **Hint 3:** When `first` and `second` are the same letter, add to the total **first**, then increase the count, so a letter does not pair with itself.
- **Starter code:**

  ```js
  function countLetterPairsInOrder(text, first, second) {
    // TODO: count position pairs i < j with text[i] === first and text[j] === second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints



## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can say how many times an inner body runs, both for equal passes and for a dependent bound.
- [ ] I can trace nested loops in a table with one column per counter.
- [ ] I can build a text table with a fresh line per row and clean separators.
- [ ] I can pick `j = 1`, `j = i`, `j = i + 1` or `i !== j` and say which pairs each visits.
- [ ] I can place a variable before the outer loop or inside the outer body, and explain the difference.
- [ ] I can stop both loops with a flag or `return`, and explain why one `break` is not enough.
- [ ] I can compare every pair of positions in a string, and search one string inside another.
- [ ] I can nest three or four loops and count the innermost runs.
- [ ] I can put a `while` loop inside a `for` loop.
- [ ] I can spot an inner loop that could be removed, shortened or started later, and say how much work that saves.

## Solutions and Explanations

### Solution 01: Count the Seats

```js
const assert = require('node:assert/strict');

function countSeats(rows, seatsPerRow) {
  let seats = 0;
  for (let row = 1; row <= rows; row++) {
    for (let seat = 1; seat <= seatsPerRow; seat++) {
      seats++;
    }
  }
  return seats;
}

assert.equal(countSeats(3, 4), 12);
assert.equal(countSeats(5, 0), 0);
assert.equal(countSeats(1, 1), 1); // additional test: the smallest theatre
assert.equal(countSeats(0, 7), 0); // edge case: no rows, so the inner loop never starts
console.log('Solution 01: all tests passed');
```

**Approach:** `seats` is about the whole job, so it is created once before the loops. The outer loop picks a row; the inner loop visits each seat of that row and adds 1. The `for` header of the inner loop creates `seat` again for every row, so it always starts at 1.

**Dry run:** the call `countSeats(2, 3)`.

| Step | `row` | `seat` | `seats` |
|---|---|---|---|
| start | (none) | (none) | 0 |
| inner body | 1 | 1 | 1 |
| inner body | 1 | 2 | 2 |
| inner body | 1 | 3 | 3 |
| inner body | 2 | 1 (starts again) | 4 |
| inner body | 2 | 2 | 5 |
| inner body | 2 | 3 | 6 |
| `return seats;` | (gone) | (gone) | 6 |

**Time complexity:** O(rows * seatsPerRow), because the inner body runs that many times.

**Space complexity:** O(1) auxiliary. Three variables, whatever the sizes.

**Edge cases:** `rows` of 0 means the outer body never runs. `seatsPerRow` of 0 means the outer body runs but the inner body never does. Both give 0. (The answer is also `rows * seatsPerRow`; the loops are here to practise the shape.)

**Additional test:** `countSeats(1, 1)` returns `1` (also asserted in the code above).

### Solution 02: Sum of the Product Table

```js
const assert = require('node:assert/strict');

function sumOfProducts(rows, columns) {
  let total = 0;
  for (let row = 1; row <= rows; row++) {
    for (let column = 1; column <= columns; column++) {
      total = total + row * column;
    }
  }
  return total;
}

assert.equal(sumOfProducts(2, 3), 18);
assert.equal(sumOfProducts(1, 5), 15);
assert.equal(sumOfProducts(3, 3), 36); // additional test: a square table, 6 + 12 + 18
assert.equal(sumOfProducts(0, 4), 0); // edge case: no rows
console.log('Solution 02: all tests passed');
```

**Approach:** The grand total is about the whole job, so `total` lives before the loops. In the inner body `row * column` is the value of one cell, and `*` is worked out before `+`, so each cell is added to the total.

**Dry run:** the call `sumOfProducts(2, 3)`.

| Step | `row` | `column` | `row * column` | `total` |
|---|---|---|---|---|
| start | (none) | (none) | | 0 |
| inner body | 1 | 1 | 1 | 1 |
| inner body | 1 | 2 | 2 | 3 |
| inner body | 1 | 3 | 3 | 6 |
| inner body | 2 | 1 | 2 | 8 |
| inner body | 2 | 2 | 4 | 12 |
| inner body | 2 | 3 | 6 | 18 |

**Time complexity:** O(rows * columns), one addition per cell.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With `rows` or `columns` equal to 0 there are no cells and the total stays 0. (There is also a formula, the product of the two triangular numbers `rows * (rows + 1) / 2` and `columns * (columns + 1) / 2`; the loop version is the one to learn first.)

**Additional test:** `sumOfProducts(3, 3)` returns `36` (also asserted in the code above).

### Solution 03: One Row of the Table

```js
const assert = require('node:assert/strict');

function tableRow(rowNumber, columns) {
  let row = '';
  for (let column = 1; column <= columns; column++) {
    if (column > 1) {
      row = row + ' ';
    }
    row = row + rowNumber * column;
  }
  return row;
}

assert.equal(tableRow(3, 4), '3 6 9 12');
assert.equal(tableRow(7, 1), '7');
assert.equal(tableRow(5, 0), '');
assert.equal(tableRow(2, 6), '2 4 6 8 10 12'); // additional test: a two-digit number in the row
console.log('Solution 03: all tests passed');
```

**Approach:** One loop over the columns. Before every number except the first, a single space is added, so spaces appear only *between* numbers. `row + rowNumber * column` works out the multiplication first and then joins the number to the text.

**Dry run:** the call `tableRow(3, 3)`.

| Step | `column` | space added? | `row` afterwards |
|---|---|---|---|
| start | (none) | | `''` |
| pass 1 | 1 | no (`1 > 1` is false) | `'3'` |
| pass 2 | 2 | yes | `'3 6'` |
| pass 3 | 3 | yes | `'3 6 9'` |

**Time complexity:** O(columns). The text has about `columns` numbers, so building it takes that many steps (JavaScript may copy the growing text each time, but for these sizes that does not matter).

**Space complexity:** O(columns) for the returned text; O(1) beyond the output.

**Edge cases:** `columns` of 0 never enters the loop and returns `''`. One column adds no space at all.

**Additional test:** `tableRow(2, 6)` returns `'2 4 6 8 10 12'` (also asserted in the code above).

### Solution 04: The Whole Multiplication Table

```js
const assert = require('node:assert/strict');

function multiplicationTable(size) {
  let table = '';
  for (let row = 1; row <= size; row++) {
    let line = ''; // about one row, so it is created inside the outer loop
    for (let column = 1; column <= size; column++) {
      if (column > 1) {
        line = line + ' ';
      }
      line = line + row * column;
    }
    if (row > 1) {
      table = table + '\n';
    }
    table = table + line;
  }
  return table;
}

assert.equal(multiplicationTable(3), '1 2 3\n2 4 6\n3 6 9');
assert.equal(multiplicationTable(1), '1');
assert.equal(multiplicationTable(4), '1 2 3 4\n2 4 6 8\n3 6 9 12\n4 8 12 16'); // additional test
assert.equal(multiplicationTable(2).length, 7); // edge case: "1 2" + newline + "2 4" is 7 characters
console.log('Solution 04: all tests passed');
```

**Approach:** The inner loop is Problem 03's loop: it builds one row in `line`. Because `line` is about a single row, `let line = '';` is the first statement of the outer body, which empties it for every row. After the inner loop the finished row is added to `table`, with a newline in front of every row except the first.

**Dry run:** the call `multiplicationTable(2)`.

| Step | `row` | `column` | `line` | `table` |
|---|---|---|---|---|
| row 1 starts, `line` reset | 1 | (none) | `''` | `''` |
| inner body | 1 | 1 | `'1'` | `''` |
| inner body | 1 | 2 | `'1 2'` | `''` |
| inner loop ends; row 1 added | 1 | (gone) | `'1 2'` | `'1 2'` |
| row 2 starts, `line` reset | 2 | (none) | `''` | `'1 2'` |
| inner body | 2 | 1 | `'2'` | `'1 2'` |
| inner body | 2 | 2 | `'2 4'` | `'1 2'` |
| inner loop ends; newline and row 2 added | 2 | (gone) | `'2 4'` | `'1 2\n2 4'` |

**Time complexity:** O(size²), one step per cell. **Space complexity:** O(size²) for the returned text (the text holds about `size * size` numbers); O(1) beyond the output.

**Edge cases:** `size` of 1 gives `'1'` with no newline. Moving `let line = '';` above the outer loop would make every row include all earlier rows.

**Additional test:** `multiplicationTable(4)` returns four rows ending in `'4 8 12 16'` (also asserted in the code above).

### Solution 05: Outer Runs and Inner Runs

```js
const assert = require('node:assert/strict');

function countBothLevels(outerCount, innerCount) {
  let outerRuns = 0;
  let innerRuns = 0;
  for (let outer = 1; outer <= outerCount; outer++) {
    outerRuns++;
    for (let inner = 1; inner <= innerCount; inner++) {
      innerRuns++;
    }
  }
  return outerRuns + ':' + innerRuns;
}

assert.equal(countBothLevels(3, 4), '3:12');
assert.equal(countBothLevels(4, 0), '4:0');
assert.equal(countBothLevels(2, 5), '2:10'); // additional test: the prediction from the problem text
assert.equal(countBothLevels(0, 9), '0:0'); // edge case: no outer passes, so nothing else runs either
console.log('Solution 05: all tests passed');
```

**Approach:** Two counters, one per level. `outerRuns++` sits in the outer body (before the inner loop) and runs once per outer pass. `innerRuns++` sits in the inner body and runs once per inner pass, so across the whole call it runs `outerCount * innerCount` times. The final line joins number, `':'` and number into text.

**Dry run:** the call `countBothLevels(2, 3)`.

| Step | `outer` | `inner` | `outerRuns` | `innerRuns` |
|---|---|---|---|---|
| start | (none) | (none) | 0 | 0 |
| outer body | 1 | (none) | 1 | 0 |
| inner body | 1 | 1 | 1 | 1 |
| inner body | 1 | 2 | 1 | 2 |
| inner body | 1 | 3 | 1 | 3 |
| outer body | 2 | (none) | 2 | 3 |
| inner body (three times) | 2 | 1 to 3 | 2 | 6 |
| `return` | (gone) | (gone) | 2 | 6 |

**Time complexity:** O(outerCount * innerCount), because the inner body runs that often.

**Space complexity:** O(1) auxiliary. Two counters and two loop variables.

**Edge cases:** `innerCount` of 0 leaves `innerRuns` at 0 while `outerRuns` still counts. `outerCount` of 0 leaves both at 0.

**Additional test:** `countBothLevels(2, 5)` returns `'2:10'` (also asserted in the code above).

### Solution 06: Two Dice

```js
const assert = require('node:assert/strict');

function diceWays(targetSum) {
  let ways = 0;
  for (let first = 1; first <= 6; first++) {
    for (let second = 1; second <= 6; second++) {
      if (first + second === targetSum) {
        ways++;
      }
    }
  }
  return ways;
}

assert.equal(diceWays(7), 6);
assert.equal(diceWays(13), 0);
assert.equal(diceWays(4), 3); // additional test: 1+3, 2+2, 3+1
assert.equal(diceWays(12), 1); // edge case: only 6+6
assert.equal(diceWays(1), 0); // edge case: the smallest possible total is 2
console.log('Solution 06: all tests passed');
```

**Approach:** The two loops together visit all 6 x 6 = 36 throws. The `if` in the inner body keeps only the throws that match the target. `ways` is about the whole job, so it lives before the loops.

**Dry run:** the call `diceWays(3)`. Only the first two rows of the outer loop matter; the rest add nothing.

| Step | `first` | `second` | sum | match? | `ways` |
|---|---|---|---|---|---|
| inner body | 1 | 1 | 2 | no | 0 |
| inner body | 1 | 2 | 3 | **yes** | 1 |
| inner body (4 times) | 1 | 3 to 6 | 4 to 7 | no | 1 |
| inner body | 2 | 1 | 3 | **yes** | 2 |
| inner body (5 times) | 2 | 2 to 6 | 4 to 8 | no | 2 |
| inner body (24 times) | 3 to 6 | 1 to 6 | 4 to 12 | no | 2 |

**Time complexity:** O(1). The loops always run 6 x 6 = 36 times, whatever the target.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target below 2 or above 12 cannot be reached, so the counter stays 0. The extremes 2 and 12 each have exactly one way.

**Additional test:** `diceWays(4)` returns `3` (also asserted in the code above).

### Solution 07: Order of Execution

```js
const assert = require('node:assert/strict');

function pairSequence(outerCount, innerCount) {
  let sequence = '';
  for (let outer = 1; outer <= outerCount; outer++) {
    for (let inner = 1; inner <= innerCount; inner++) {
      if (sequence !== '') {
        sequence = sequence + ' ';
      }
      sequence = sequence + outer + ',' + inner;
    }
  }
  return sequence;
}

assert.equal(pairSequence(2, 3), '1,1 1,2 1,3 2,1 2,2 2,3');
assert.equal(pairSequence(2, 0), '');
assert.equal(pairSequence(3, 2), '1,1 1,2 2,1 2,2 3,1 3,2'); // additional test
assert.equal(pairSequence(1, 1), '1,1'); // edge case: one pair, no separator
console.log('Solution 07: all tests passed');
```

**Approach:** The text is about the whole job, so it is built outside both loops. The inner loop finishes before the outer counter moves, so the inner number changes fastest. A space is added before a pair only when the text already holds something, which keeps the ends clean. `sequence + outer + ',' + inner` works left to right and joins number, comma and number into text.

**Dry run:** the call `pairSequence(2, 2)`.

| Step | `outer` | `inner` | `sequence` afterwards |
|---|---|---|---|
| start | (none) | (none) | `''` |
| inner body | 1 | 1 | `'1,1'` |
| inner body | 1 | 2 | `'1,1 1,2'` |
| inner loop ends, outer moves on | 2 | (starts again) | `'1,1 1,2'` |
| inner body | 2 | 1 | `'1,1 1,2 2,1'` |
| inner body | 2 | 2 | `'1,1 1,2 2,1 2,2'` |

**Time complexity:** O(outerCount * innerCount) pairs, each added in turn.

**Space complexity:** O(outerCount * innerCount) for the returned text; O(1) beyond the output.

**Edge cases:** When either count is 0 the inner body never runs and the answer is `''`. With one pair no space is added because `sequence` is still empty when the pair arrives.

**Additional test:** `pairSequence(3, 2)` returns `'1,1 1,2 2,1 2,2 3,1 3,2'` (also asserted in the code above).

### Solution 08: Counting From Zero

```js
const assert = require('node:assert/strict');

function sumOfCoordinates(rows, columns) {
  let total = 0;
  for (let row = 0; row < rows; row++) {
    for (let column = 0; column < columns; column++) {
      total = total + row + column;
    }
  }
  return total;
}

assert.equal(sumOfCoordinates(2, 3), 9);
assert.equal(sumOfCoordinates(1, 1), 0);
assert.equal(sumOfCoordinates(4, 1), 6); // additional test: 0 + 1 + 2 + 3 in a single column
assert.equal(sumOfCoordinates(0, 5), 0); // edge case: no rows
console.log('Solution 08: all tests passed');
```

**Approach:** Counting from 0 with `< count` visits exactly `count` values: for `rows` equal to 2 the counter takes the values 0 and 1 and stops when it reaches 2. This "start at 0, stop before the count" shape is the one used for the positions of a string.

**Dry run:** the call `sumOfCoordinates(2, 3)`.

| Step | `row` | `column` | `row + column` | `total` |
|---|---|---|---|---|
| inner body | 0 | 0 | 0 | 0 |
| inner body | 0 | 1 | 1 | 1 |
| inner body | 0 | 2 | 2 | 3 |
| inner body | 1 | 0 | 1 | 4 |
| inner body | 1 | 1 | 2 | 6 |
| inner body | 1 | 2 | 3 | 9 |

**Time complexity:** O(rows * columns), one addition per cell.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `rows` or `columns` of 0: the condition `0 < 0` is false at once, so there are no cells. Writing `<=` instead of `<` is the classic off-by-one here: it would visit one extra row and column.

**Additional test:** `sumOfCoordinates(4, 1)` returns `6` (also asserted in the code above).

### Solution 09: Counting by Twos

```js
const assert = require('node:assert/strict');

function countEvenColumnCells(rows, columns) {
  let cells = 0;
  for (let row = 1; row <= rows; row++) {
    for (let column = 2; column <= columns; column += 2) {
      cells++;
    }
  }
  return cells;
}

assert.equal(countEvenColumnCells(3, 5), 6);
assert.equal(countEvenColumnCells(2, 1), 0);
assert.equal(countEvenColumnCells(4, 6), 12); // additional test: columns 2, 4 and 6 in each of 4 rows
assert.equal(countEvenColumnCells(0, 8), 0); // edge case: no rows
console.log('Solution 09: all tests passed');
```

**Approach:** The inner loop starts at the first even column, 2, and its update `column += 2` jumps to the next even column, so odd columns are never visited and no `if` is needed. The outer loop repeats this for every row.

**Dry run:** the call `countEvenColumnCells(2, 5)`.

| Step | `row` | `column` | `cells` |
|---|---|---|---|
| inner body | 1 | 2 | 1 |
| inner body | 1 | 4 | 2 |
| `column` becomes 6, `6 <= 5` false, inner ends | 1 | (gone) | 2 |
| inner body | 2 | 2 (starts again) | 3 |
| inner body | 2 | 4 | 4 |
| inner ends, outer ends, `return cells;` | (gone) | (gone) | 4 |

**Time complexity:** O(rows * columns / 2), which is O(rows * columns): half the columns are visited.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With 0 or 1 columns the start value 2 already fails the condition, so the inner body never runs.

**Additional test:** `countEvenColumnCells(4, 6)` returns `12` (also asserted in the code above).

### Solution 10: Even Products

```js
const assert = require('node:assert/strict');

function countEvenProducts(size) {
  let evenCells = 0;
  for (let row = 1; row <= size; row++) {
    for (let column = 1; column <= size; column++) {
      if ((row * column) % 2 === 0) {
        evenCells++;
      }
    }
  }
  return evenCells;
}

assert.equal(countEvenProducts(3), 5);
assert.equal(countEvenProducts(1), 0);
assert.equal(countEvenProducts(4), 12); // additional test: 16 cells, only odd x odd (4 cells) are odd
assert.equal(countEvenProducts(5), 16); // edge case: odd size, 25 cells minus 3 x 3 odd cells
console.log('Solution 10: all tests passed');
```

**Approach:** Visit every cell and test its value `row * column`. The remainder after dividing by 2 is 0 exactly for even numbers. The parentheses are needed: `%` and `*` have the same priority and work left to right, so `row * column % 2` would also work, but the parentheses show the reader what is being tested.

**Dry run:** the call `countEvenProducts(3)`.

| Step | `row` | `column` | product | even? | `evenCells` |
|---|---|---|---|---|---|
| inner body | 1 | 1 to 3 | 1, 2, 3 | only 2 | 1 |
| inner body | 2 | 1 to 3 | 2, 4, 6 | all three | 4 |
| inner body | 3 | 1 to 3 | 3, 6, 9 | only 6 | 5 |
| `return evenCells;` | (gone) | (gone) | | | 5 |

**Time complexity:** O(size²), one test per cell.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For `size` 1 the only product is 1, so the answer is 0. A product is odd only when both factors are odd, which is why the even count is `size * size` minus the count of odd-times-odd cells.

**Additional test:** `countEvenProducts(4)` returns `12` (also asserted in the code above).

### Solution 11: Handshakes

```js
const assert = require('node:assert/strict');

function countHandshakes(people) {
  let handshakes = 0;
  for (let first = 1; first <= people; first++) {
    for (let second = first + 1; second <= people; second++) {
      handshakes++;
    }
  }
  return handshakes;
}

assert.equal(countHandshakes(4), 6);
assert.equal(countHandshakes(1), 0);
assert.equal(countHandshakes(10), 45); // additional test: 9 + 8 + ... + 1 + 0
assert.equal(countHandshakes(0), 0); // edge case: nobody there
console.log('Solution 11: all tests passed');
```

**Approach:** Each handshake is a pair of different people, and pairing a person only with people *after* them in the numbering counts every pair once. The inner loop therefore starts at `first + 1`. Its number of passes shrinks as `first` grows: `people - 1`, `people - 2`, ..., 0.

**Dry run:** the call `countHandshakes(4)`.

| Step | `first` | `second` | `handshakes` |
|---|---|---|---|
| inner body | 1 | 2 | 1 |
| inner body | 1 | 3 | 2 |
| inner body | 1 | 4 | 3 |
| inner body | 2 | 3 | 4 |
| inner body | 2 | 4 | 5 |
| inner body | 3 | 4 | 6 |
| `first` is 4: `second` starts at 5, inner body never runs | 4 | (none) | 6 |

**Time complexity:** O(people²). The inner body runs `people * (people - 1) / 2` times, which grows with the square of `people`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 0 or 1 person gives 0, because the inner loop never has a second person to pick. A formula `people * (people - 1) / 2` gives the same answer without loops.

**Additional test:** `countHandshakes(10)` returns `45` (also asserted in the code above).

### Solution 12: Triangular Table Sum

```js
const assert = require('node:assert/strict');

function sumLowerTable(size) {
  let total = 0;
  for (let row = 1; row <= size; row++) {
    for (let column = 1; column <= row; column++) {
      total = total + row * column;
    }
  }
  return total;
}

assert.equal(sumLowerTable(3), 25);
assert.equal(sumLowerTable(1), 1);
assert.equal(sumLowerTable(4), 65); // additional test: 25 + (4 + 8 + 12 + 16)
assert.equal(sumLowerTable(0), 0); // edge case: no rows
console.log('Solution 12: all tests passed');
```

**Approach:** The inner loop's upper limit is the outer counter, so row `r` visits exactly the columns `1` to `r`. The sum grows by `row * column` for each visited cell. Because the passes per row are 1, 2, 3, ..., the inner body runs 1 + 2 + ... + size times in total, a triangular number.

**Dry run:** the call `sumLowerTable(3)`.

| Step | `row` | `column` | `row * column` | `total` |
|---|---|---|---|---|
| inner body | 1 | 1 | 1 | 1 |
| inner body | 2 | 1 | 2 | 3 |
| inner body | 2 | 2 | 4 | 7 |
| inner body | 3 | 1 | 3 | 10 |
| inner body | 3 | 2 | 6 | 16 |
| inner body | 3 | 3 | 9 | 25 |

**Time complexity:** O(size²): the inner body runs `size * (size + 1) / 2` times.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `size` of 0 never starts the outer loop. In row 1 the inner loop runs once, because `1 <= 1` is true.

**Additional test:** `sumLowerTable(4)` returns `65` (also asserted in the code above).

### Solution 13: Order Matters

```js
const assert = require('node:assert/strict');

function countOrderedPairs(maxValue) {
  let pairs = 0;
  for (let a = 1; a <= maxValue; a++) {
    for (let b = 1; b <= maxValue; b++) {
      if (a !== b) {
        pairs++;
      }
    }
  }
  return pairs;
}

assert.equal(countOrderedPairs(4), 12);
assert.equal(countOrderedPairs(2), 2);
assert.equal(countOrderedPairs(10), 90); // additional test: twice the 45 handshakes of 10 people
assert.equal(countOrderedPairs(1), 0); // edge case: the only pair would be (1, 1)
console.log('Solution 13: all tests passed');
```

**Approach:** Both loops cover the whole range, so every ordered pair `(a, b)` is visited, including the ones where `a` equals `b`. The `if (a !== b)` keeps only the different ones. Each handshake from Problem 11 corresponds to two ordered pairs, which is why the answer is double: 6 handshakes and 12 ordered pairs for 4 numbers.

**Dry run:** the call `countOrderedPairs(3)`.

| Step | `a` | `b` | `a !== b`? | `pairs` |
|---|---|---|---|---|
| inner body | 1 | 1 | no | 0 |
| inner body | 1 | 2 | yes | 1 |
| inner body | 1 | 3 | yes | 2 |
| inner body | 2 | 1, 2, 3 | yes, no, yes | 4 |
| inner body | 3 | 1, 2, 3 | yes, yes, no | 6 |

**Time complexity:** O(maxValue²). The inner body runs `maxValue * maxValue` times, even though only some of them count.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `maxValue` of 1 has only the pair (1, 1), which is skipped, so the answer is 0.

**Additional test:** `countOrderedPairs(10)` returns `90` (also asserted in the code above).

### Solution 14: List Every Pair

```js
const assert = require('node:assert/strict');

function listPairs(maxValue) {
  let list = '';
  for (let first = 1; first <= maxValue; first++) {
    for (let second = first + 1; second <= maxValue; second++) {
      if (list !== '') {
        list = list + ' ';
      }
      list = list + first + '-' + second;
    }
  }
  return list;
}

assert.equal(listPairs(3), '1-2 1-3 2-3');
assert.equal(listPairs(1), '');
assert.equal(listPairs(4), '1-2 1-3 1-4 2-3 2-4 3-4'); // additional test
assert.equal(listPairs(2), '1-2'); // edge case: a single pair, no separator
console.log('Solution 14: all tests passed');
```

**Approach:** The loops are those of Problem 11. Instead of adding 1 to a counter, the inner body adds the text of the pair to `list`. A space goes in first only when `list` already holds something, so there is no space at either end. The expression `list + first + '-' + second` joins from left to right, and the first operand is text, so every number is joined as text.

**Dry run:** the call `listPairs(3)`.

| Step | `first` | `second` | `list` afterwards |
|---|---|---|---|
| start | (none) | (none) | `''` |
| inner body | 1 | 2 | `'1-2'` |
| inner body | 1 | 3 | `'1-2 1-3'` |
| inner body | 2 | 3 | `'1-2 1-3 2-3'` |
| `first` is 3, inner never runs; outer ends | 3 | (none) | `'1-2 1-3 2-3'` |

**Time complexity:** O(maxValue²) pairs, each appended once.

**Space complexity:** O(maxValue²) for the returned text; O(1) beyond the output.

**Edge cases:** `maxValue` of 0 or 1 gives `''`. The first pair never gets a space because `list` is still empty when it arrives.

**Additional test:** `listPairs(4)` returns `'1-2 1-3 1-4 2-3 2-4 3-4'` (also asserted in the code above).

### Solution 15: Skip the Diagonal

```js
const assert = require('node:assert/strict');

function sumOffDiagonal(size) {
  let total = 0;
  for (let row = 1; row <= size; row++) {
    for (let column = 1; column <= size; column++) {
      if (row === column) {
        continue; // skip the rest of this inner pass only
      }
      total = total + row * column;
    }
  }
  return total;
}

assert.equal(sumOffDiagonal(3), 22);
assert.equal(sumOffDiagonal(1), 0);
assert.equal(sumOffDiagonal(4), 70); // additional test: 100 for the whole table minus 30 on the diagonal
assert.equal(sumOffDiagonal(2), 4); // edge case: only 1 x 2 and 2 x 1 remain
console.log('Solution 15: all tests passed');
```

**Approach:** `continue` jumps straight to the next inner pass (the `column++` update runs, then the condition is tested). It does not leave the inner loop, and it does not touch the outer loop. Cells on the diagonal never reach the addition.

**Dry run:** the call `sumOffDiagonal(2)`.

| Step | `row` | `column` | `row === column`? | `total` |
|---|---|---|---|---|
| inner pass | 1 | 1 | yes, `continue` | 0 |
| inner pass | 1 | 2 | no, add 2 | 2 |
| inner pass | 2 | 1 | no, add 2 | 4 |
| inner pass | 2 | 2 | yes, `continue` | 4 |

**Time complexity:** O(size²). Every cell is visited, though some do no work.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A 1 by 1 table has only a diagonal cell, so the answer is 0. Writing the test as `if (row !== column)` around the addition gives the same result without `continue`.

**Additional test:** `sumOffDiagonal(4)` returns `70` (also asserted in the code above).

### Solution 16: Reset the Row Total

```js
const assert = require('node:assert/strict');

function countBigRows(rows, columns, limit) {
  let bigRows = 0;
  for (let row = 1; row <= rows; row++) {
    let rowTotal = 0; // about this row only, so it restarts for every row
    for (let column = 1; column <= columns; column++) {
      rowTotal = rowTotal + row * column;
    }
    if (rowTotal > limit) {
      bigRows++;
    }
  }
  return bigRows;
}

assert.equal(countBigRows(3, 3, 10), 2);
assert.equal(countBigRows(3, 3, 100), 0);
assert.equal(countBigRows(4, 3, 20), 1); // additional test: the totals are 6, 12, 18 and 24
assert.equal(countBigRows(3, 3, 0), 3); // edge case: every total is above 0
console.log('Solution 16: all tests passed');
```

**Approach:** Two kinds of variable meet here. `bigRows` is about the whole job and lives before the loops. `rowTotal` is about one row, so it is created inside the outer body and starts from 0 for every row. The comparison with `limit` sits *after* the inner loop, because only then is the row total complete.

**Dry run:** the call `countBigRows(3, 3, 10)`.

| Step | `row` | `rowTotal` | `rowTotal > 10`? | `bigRows` |
|---|---|---|---|---|
| row 1 starts, reset | 1 | 0 | | 0 |
| inner loop adds 1, 2, 3 | 1 | 6 | no | 0 |
| row 2 starts, reset | 2 | 0 | | 0 |
| inner loop adds 2, 4, 6 | 2 | 12 | yes | 1 |
| row 3 starts, reset | 3 | 0 | | 1 |
| inner loop adds 3, 6, 9 | 3 | 18 | yes | 2 |

**Time complexity:** O(rows * columns), one addition per cell.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With `rows` of 0 nothing runs and the answer is 0. With `columns` of 0 every row total is 0, so rows are counted only if `limit` were negative (it cannot be). If `rowTotal` were declared before the outer loop, the totals would be 6, 18 and 36: a classic bug.

**Additional test:** `countBigRows(4, 3, 20)` returns `1` (also asserted in the code above).

### Solution 17: Fix the Missing Reset

```js
const assert = require('node:assert/strict');

function fixCellCount(rows, columns) {
  let cells = 0;
  for (let row = 1; row <= rows; row++) {
    let column = 1; // moved inside: a while loop has no header to restart it
    while (column <= columns) {
      cells++;
      column++;
    }
  }
  return cells;
}

assert.equal(fixCellCount(3, 4), 12);
assert.equal(fixCellCount(1, 5), 5);
assert.equal(fixCellCount(2, 2), 4); // additional test: the smallest case where the bug shows
assert.equal(fixCellCount(4, 0), 0); // edge case: the while loop never runs
console.log('Solution 17: all tests passed');
```

**Approach:** In the broken version `column` was created once, before the outer loop. When row 1 ended, `column` held `columns + 1`, and nothing put it back, so the `while` condition was false from the start for every later row. The fix is a single moved line: `let column = 1;` now runs at the start of every outer pass.

**Dry run:** the call `fixCellCount(2, 2)`, with the fix in place.

| Step | `row` | `column` | `cells` |
|---|---|---|---|
| row 1 starts, `column` reset | 1 | 1 | 0 |
| `while` body | 1 | 1, then 2 | 1 |
| `while` body | 1 | 2, then 3 | 2 |
| `3 <= 2` is false, `while` ends | 1 | 3 | 2 |
| row 2 starts, `column` reset | 2 | 1 | 2 |
| `while` body (twice) | 2 | 1, then 2, then 3 | 4 |

In the broken version row 2 would start with `column` still at 3, so its `while` loop would not run at all and `cells` would stay 2.

**Time complexity:** O(rows * columns), since the `while` body runs that many times in total.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With `columns` of 0 the `while` condition `1 <= 0` is false at once. With one row the broken and fixed versions agree, which is why the bug is easy to miss with a small test.

**Additional test:** `fixCellCount(2, 2)` returns `4` (also asserted in the code above).

### Solution 18: Equal Letter Pairs

```js
const assert = require('node:assert/strict');

function countEqualLetterPairs(text) {
  let pairs = 0;
  for (let first = 0; first < text.length; first++) {
    for (let second = first + 1; second < text.length; second++) {
      if (text[first] === text[second]) {
        pairs++;
      }
    }
  }
  return pairs;
}

assert.equal(countEqualLetterPairs('abca'), 1);
assert.equal(countEqualLetterPairs('aaa'), 3);
assert.equal(countEqualLetterPairs('banana'), 4); // additional test: three a's make 3 pairs, two n's make 1
assert.equal(countEqualLetterPairs(''), 0); // edge case: no positions
assert.equal(countEqualLetterPairs('Aa'), 0); // edge case: capital and small letters differ
console.log('Solution 18: all tests passed');
```

**Approach:** Positions run from 0 to `length - 1`, so both loops use `< text.length`. The inner loop starts at `first + 1`: no position is compared with itself, and each pair of positions is looked at exactly once. `text[first]` reads the character at a position.

**Dry run:** the call `countEqualLetterPairs('abca')`.

| Step | `first` | `second` | characters | equal? | `pairs` |
|---|---|---|---|---|---|
| inner body | 0 | 1 | a, b | no | 0 |
| inner body | 0 | 2 | a, c | no | 0 |
| inner body | 0 | 3 | a, a | **yes** | 1 |
| inner body | 1 | 2 | b, c | no | 1 |
| inner body | 1 | 3 | b, a | no | 1 |
| inner body | 2 | 3 | c, a | no | 1 |

**Time complexity:** O(n²), where n is `text.length`: the inner body runs `n * (n - 1) / 2` times.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty text or one character has no pairs. Comparison with `===` is case-sensitive.

**Additional test:** `countEqualLetterPairs('banana')` returns `4` (also asserted in the code above).

### Solution 19: Where Does a Number Appear

```js
const assert = require('node:assert/strict');

function countInTable(size, value) {
  let matches = 0;
  for (let row = 1; row <= size; row++) {
    for (let column = 1; column <= size; column++) {
      if (row * column === value) {
        matches++;
      }
    }
  }
  return matches;
}

assert.equal(countInTable(10, 12), 4);
assert.equal(countInTable(5, 7), 0);
assert.equal(countInTable(12, 12), 6); // additional test: a bigger table also holds (1,12) and (12,1)
assert.equal(countInTable(4, 16), 1); // edge case: a perfect square sits on the diagonal, once
console.log('Solution 19: all tests passed');
```

**Approach:** Visit every cell, work out its product, and count the cells where it equals `value`. A number can appear several times, because different pairs of factors give the same product, and `(3, 4)` and `(4, 3)` are different cells.

**Dry run:** the call `countInTable(4, 6)`. The cells that hold 6 are (2,3) and (3,2).

| Step | `row` | `column` | product | `matches` |
|---|---|---|---|---|
| inner body | 1 | 1 to 4 | 1, 2, 3, 4 | 0 |
| inner body | 2 | 1, 2 | 2, 4 | 0 |
| inner body | 2 | 3 | 6, match | 1 |
| inner body | 2 | 4 | 8 | 1 |
| inner body | 3 | 1 | 3 | 1 |
| inner body | 3 | 2 | 6, match | 2 |
| inner body | 3 | 3, 4 and all of row 4 | 9, 12, 4 to 16 | 2 |

**Time complexity:** O(size²), one product and one comparison per cell.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A `value` bigger than `size * size` cannot appear, so the answer is 0. A value like 16 in a 4 by 4 table appears only at (4, 4), where the two factors are equal.

**Additional test:** `countInTable(12, 12)` returns `6` (also asserted in the code above).

### Solution 20: Lock Combinations

```js
const assert = require('node:assert/strict');

function countLockCodes(firstMax, secondMax, thirdMax) {
  let codes = 0;
  for (let first = 1; first <= firstMax; first++) {
    for (let second = 1; second <= secondMax; second++) {
      for (let third = 1; third <= thirdMax; third++) {
        codes++;
      }
    }
  }
  return codes;
}

assert.equal(countLockCodes(2, 3, 4), 24);
assert.equal(countLockCodes(5, 0, 3), 0);
assert.equal(countLockCodes(1, 1, 1), 1); // additional test: one choice per dial
assert.equal(countLockCodes(10, 10, 10), 1000); // edge case: three dials of ten
console.log('Solution 20: all tests passed');
```

**Approach:** Each extra loop level multiplies the number of visits. The middle loop starts once for every first-dial value, and the innermost body runs once for every combination of the three counters, which is `firstMax * secondMax * thirdMax` times in total.

**Dry run:** the call `countLockCodes(2, 2, 2)`.

| Step | `first` | `second` | `third` | `codes` |
|---|---|---|---|---|
| innermost body | 1 | 1 | 1 | 1 |
| innermost body | 1 | 1 | 2 | 2 |
| innermost body | 1 | 2 | 1 | 3 |
| innermost body | 1 | 2 | 2 | 4 |
| innermost body | 2 | 1 | 1 | 5 |
| innermost body | 2 | 1 | 2 | 6 |
| innermost body | 2 | 2 | 1 | 7 |
| innermost body | 2 | 2 | 2 | 8 |

The last counter changes fastest, the first one slowest.

**Time complexity:** O(firstMax * secondMax * thirdMax). With three dials of size n that is O(n³).

**Space complexity:** O(1) auxiliary.

**Edge cases:** If any dial has 0 numbers, the innermost body is never reached, even if the other dials have many numbers.

**Additional test:** `countLockCodes(1, 1, 1)` returns `1` (also asserted in the code above).

### Solution 21: Pairs With a Given Sum

```js
const assert = require('node:assert/strict');

function countSumPairs(maxValue, target) {
  let pairs = 0;
  for (let first = 1; first <= maxValue; first++) {
    for (let second = first + 1; second <= maxValue; second++) {
      if (first + second === target) {
        pairs++;
      }
    }
  }
  return pairs;
}

assert.equal(countSumPairs(10, 11), 5);
assert.equal(countSumPairs(4, 2), 0);
assert.equal(countSumPairs(20, 20), 9); // additional test: (10, 10) is not a pair of different numbers
assert.equal(countSumPairs(5, 100), 0); // edge case: the target is out of reach
assert.equal(countSumPairs(2, 3), 1); // edge case: the smallest possible pair
console.log('Solution 21: all tests passed');
```

**Approach:** Starting the inner loop at `first + 1` gives exactly the pairs with `first < second`: each unordered pair once, no number with itself. The `if` then keeps the pairs that reach the target. The two edge cases from the problem need no extra code, because they are decided by the loop shape.

**Dry run:** the call `countSumPairs(5, 6)`.

| Step | `first` | `second` | sum | `pairs` |
|---|---|---|---|---|
| inner body | 1 | 2 to 4 | 3 to 5 | 0 |
| inner body | 1 | 5 | 6, match | 1 |
| inner body | 2 | 3 | 5 | 1 |
| inner body | 2 | 4 | 6, match | 2 |
| inner body | 2 | 5 | 7 | 2 |
| inner body | 3 | 4, 5 | 7, 8 | 2 |
| inner body | 4 | 5 | 9 | 2 |

**Time complexity:** O(n²), where n is `maxValue`: the inner body runs `n * (n - 1) / 2` times.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target of 2 would need (1, 1), which is excluded. A target above `2 * maxValue - 1` is out of reach. A `maxValue` of 0 or 1 has no pairs.

**Additional test:** `countSumPairs(20, 20)` returns `9` (also asserted in the code above).

### Solution 22: Aligned Table

```js
const assert = require('node:assert/strict');

function alignedTable(size, width) {
  let table = '';
  for (let row = 1; row <= size; row++) {
    let line = '';
    for (let column = 1; column <= size; column++) {
      if (column > 1) {
        line = line + ' ';
      }
      line = line + String(row * column).padStart(width);
    }
    if (row > 1) {
      table = table + '\n';
    }
    table = table + line;
  }
  return table;
}

assert.equal(alignedTable(3, 2), ' 1  2  3\n 2  4  6\n 3  6  9');
assert.equal(alignedTable(1, 1), '1');
assert.equal(alignedTable(4, 3), '  1   2   3   4\n  2   4   6   8\n  3   6   9  12\n  4   8  12  16'); // additional test
assert.equal(alignedTable(2, 4), '   1    2\n   2    4'); // edge case: a width larger than needed just adds spaces
console.log('Solution 22: all tests passed');
```

**Approach:** The structure is Problem 04's. The only change is that each product is first turned into text with `String(...)` and then padded on the left with `padStart(width)`, so every cell has the same length and the columns line up.

**Dry run:** the call `alignedTable(2, 2)`.

| Step | `row` | `column` | cell text | `line` afterwards |
|---|---|---|---|---|
| row 1 starts, `line` reset | 1 | (none) | | `''` |
| inner body | 1 | 1 | `' 1'` | `' 1'` |
| inner body | 1 | 2 | `' 2'` | `' 1  2'` |
| row 2 starts, `line` reset; newline added to `table` | 2 | (none) | | `''` |
| inner body | 2 | 1 | `' 2'` | `' 2'` |
| inner body | 2 | 2 | `' 4'` | `' 2  4'` |

`table` ends as `' 1  2\n 2  4'`.

**Time complexity:** O(size²) cells, each padded in constant time for a fixed width.

**Space complexity:** O(size² * width) for the returned text; O(1) beyond the output.

**Edge cases:** A number as wide as `width` gets no padding. A number wider than `width` would not be cut by `padStart`, which is why the problem promises a wide enough `width`.

**Additional test:** `alignedTable(4, 3)` returns four rows of width-3 cells (also asserted in the code above).

### Solution 23: Palindrome Times

```js
const assert = require('node:assert/strict');

function countPalindromeTimes(lastHour) {
  let mirrorTimes = 0;
  for (let hour = 0; hour <= lastHour; hour++) {
    for (let minute = 0; minute <= 59; minute++) {
      const hourTens = Math.floor(hour / 10);
      const hourOnes = hour % 10;
      const minuteTens = Math.floor(minute / 10);
      const minuteOnes = minute % 10;
      if (hourTens === minuteOnes && hourOnes === minuteTens) {
        mirrorTimes++;
      }
    }
  }
  return mirrorTimes;
}

assert.equal(countPalindromeTimes(0), 1);
assert.equal(countPalindromeTimes(9), 6);
assert.equal(countPalindromeTimes(23), 16); // additional test: a whole day
assert.equal(countPalindromeTimes(12), 9); // edge case: 00-05, 10, 11 and 12
console.log('Solution 23: all tests passed');
```

**Approach:** The loops give every time of day, 60 minutes for each hour. Dividing by 10 and rounding down gives the tens digit; the remainder after dividing by 10 gives the ones digit. The time `H1 H2 : M1 M2` reads the same backwards when the first digit equals the last and the second equals the third.

**Dry run:** the call `countPalindromeTimes(1)`. Only a few minutes matter.

| Step | `hour` | `minute` | digits | mirror? | `mirrorTimes` |
|---|---|---|---|---|---|
| inner body | 0 | 0 | 0 0 : 0 0 | **yes** | 1 |
| inner body (59 times) | 0 | 1 to 59 | the last two digits are never 0 0 | no | 1 |
| inner body | 1 | 0 to 9 | 0 1 : 0 x, needs minute tens digit 1 | no | 1 |
| inner body | 1 | 10 | 0 1 : 1 0 | **yes** | 2 |
| inner body | 1 | 11 to 59 | no match | no | 2 |

**Time complexity:** O(lastHour * 60), which is O(1) for a clock: at most 24 * 60 = 1,440 inner runs.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Hours 6 to 9, 16 to 19 and so on would need a minutes tens digit of 6 or more, which does not exist, so they contribute nothing. The inner body runs 60 times for every hour, whatever matches.

**Additional test:** `countPalindromeTimes(23)` returns `16` (also asserted in the code above).

### Solution 24: Stop the Row Early

```js
const assert = require('node:assert/strict');

function countProductsUnder(rows, columns, limit) {
  let cells = 0;
  for (let row = 1; row <= rows; row++) {
    for (let column = 1; column <= columns; column++) {
      if (row * column > limit) {
        break; // the rest of this row is even bigger; the outer loop carries on
      }
      cells++;
    }
  }
  return cells;
}

assert.equal(countProductsUnder(4, 4, 6), 10);
assert.equal(countProductsUnder(3, 3, 0), 0);
assert.equal(countProductsUnder(2, 100, 5), 7); // additional test: breaks long before column 100
assert.equal(countProductsUnder(3, 3, 100), 9); // edge case: no product is too big, so no break
console.log('Solution 24: all tests passed');
```

**Approach:** Within a row the products increase, so the first product above `limit` means every later one in that row is above it too. `break` ends the inner loop at that point, and the outer loop starts the next row with a fresh inner counter. The check comes *before* `cells++`, so a too-big product is never counted.

**Dry run:** the call `countProductsUnder(3, 3, 4)`.

| Step | `row` | `column` | product | action | `cells` |
|---|---|---|---|---|---|
| inner body | 1 | 1 | 1 | counted | 1 |
| inner body | 1 | 2 | 2 | counted | 2 |
| inner body | 1 | 3 | 3 | counted | 3 |
| inner body | 2 | 1 | 2 | counted | 4 |
| inner body | 2 | 2 | 4 | counted | 5 |
| inner body | 2 | 3 | 6 | above 4: `break` | 5 |
| inner body | 3 | 1 | 3 | counted | 6 |
| inner body | 3 | 2 | 6 | above 4: `break` | 6 |

**Time complexity:** Between O(rows) and O(rows * columns): a row costs about `limit / row` steps instead of `columns`. Real savings depend on `limit`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With a huge `columns` the loop still ends early in every row. When nothing exceeds the limit, `break` never runs and every cell is visited.

**Additional test:** `countProductsUnder(2, 100, 5)` returns `7` (also asserted in the code above).

### Solution 25: Return From Both Loops

```js
const assert = require('node:assert/strict');

function hasProductPair(maxValue, target) {
  for (let first = 1; first <= maxValue; first++) {
    for (let second = 1; second <= maxValue; second++) {
      if (first * second === target) {
        return true; // leaves both loops and the function
      }
    }
  }
  return false; // reached only when no pair matched
}

assert.equal(hasProductPair(10, 24), true);
assert.equal(hasProductPair(5, 7), false);
assert.equal(hasProductPair(10, 100), true); // additional test: only 10 x 10 works, found on the last pair
assert.equal(hasProductPair(10, 101), false);
assert.equal(hasProductPair(10, 0), false); // edge case: numbers start at 1, so a product of 0 is impossible
console.log('Solution 25: all tests passed');
```

**Approach:** A `return` ends the whole function, from any depth of loops, so no flag is needed. The `return false;` line sits after both loops: it runs only if every pair was tried and none matched.

**Dry run:** the call `hasProductPair(4, 6)`.

| Step | `first` | `second` | product | result |
|---|---|---|---|---|
| inner body | 1 | 1 to 4 | 1, 2, 3, 4 | no match |
| inner body | 2 | 1 | 2 | no match |
| inner body | 2 | 2 | 4 | no match |
| inner body | 2 | 3 | 6 | match: `return true;`, both loops end |

**Time complexity:** O(maxValue²) in the worst case (no match, or a match on the last pair). A match found early stops sooner.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target of 0 or a `maxValue` of 0 never matches. A target such as 101 (a prime larger than `maxValue`) cannot be made from numbers up to 10.

**Additional test:** `hasProductPair(10, 100)` returns `true` (also asserted in the code above).

### Solution 26: Fix the Break

```js
const assert = require('node:assert/strict');

function firstPairWithSum(maxValue, target) {
  let answer = 'none';
  let found = false;
  for (let first = 1; first <= maxValue; first++) {
    for (let second = first + 1; second <= maxValue; second++) {
      if (first + second === target) {
        answer = first + '+' + second;
        found = true;
        break; // leaves the inner loop only
      }
    }
    if (found) {
      break; // leaves the outer loop
    }
  }
  return answer;
}

assert.equal(firstPairWithSum(10, 11), '1+10');
assert.equal(firstPairWithSum(5, 100), 'none');
assert.equal(firstPairWithSum(10, 19), '9+10'); // additional test: the only pair, found in the last outer pass
assert.equal(firstPairWithSum(6, 2), 'none'); // edge case: 1 + 1 uses the same number twice
assert.equal(firstPairWithSum(10, 4), '1+3');
console.log('Solution 26: all tests passed');
```

**Approach:** The first `break` ends the inner loop, but the outer loop does not know that anything was found, so it starts the next pass and may overwrite the answer. The flag `found` carries the news outwards: right after the inner loop, the outer loop checks it and breaks as well. Note that the broken code passes any test with only one matching pair, which is why such a bug hides.

**Dry run:** the call `firstPairWithSum(10, 11)`.

| Step | `first` | `second` | sum | `found` | `answer` |
|---|---|---|---|---|---|
| start | (none) | (none) | | false | `'none'` |
| inner body | 1 | 2 to 9 | 3 to 10 | false | `'none'` |
| inner body | 1 | 10 | 11, match: record, `break` | true | `'1+10'` |
| after the inner loop | 1 | (gone) | `if (found)`: `break` | true | `'1+10'` |
| `return answer;` | (gone) | (gone) | | true | `'1+10'` |

**Time complexity:** O(n²) in the worst case, where n is `maxValue`. Stopping at the first match saves the rest of the pairs.

**Space complexity:** O(1) auxiliary.

**Edge cases:** When no pair matches, `found` stays false and the answer stays `'none'`. A target of 2 would need (1, 1), which the loop shape excludes.

#### Improved approach: return from inside the loops

```js
const assert = require('node:assert/strict');

function firstPairWithSum(maxValue, target) {
  for (let first = 1; first <= maxValue; first++) {
    for (let second = first + 1; second <= maxValue; second++) {
      if (first + second === target) {
        return first + '+' + second;
      }
    }
  }
  return 'none';
}

assert.equal(firstPairWithSum(10, 11), '1+10');
assert.equal(firstPairWithSum(5, 100), 'none');
assert.equal(firstPairWithSum(10, 19), '9+10');
console.log('Solution 26 (return version): all tests passed');
```

**Trade-offs:** `return` removes the flag, the second `break` and the `answer` variable, so there is less to get wrong. The flag version is still the tool to use when the code after the loops must run (for example, a count that is reported at the end), as in Problem 30.

**Additional test:** `firstPairWithSum(10, 19)` returns `'9+10'` (also asserted in the code above).

### Solution 27: Fix the Wrong Bound

```js
const assert = require('node:assert/strict');

function countRectangleCells(width, height) {
  let cells = 0;
  for (let row = 1; row <= height; row++) {
    for (let column = 1; column <= width; column++) {
      cells++;
    }
  }
  return cells;
}

assert.equal(countRectangleCells(5, 2), 10);
assert.equal(countRectangleCells(0, 5), 0);
assert.equal(countRectangleCells(3, 3), 9); // additional test: the square that hid the bug
assert.equal(countRectangleCells(1, 6), 6); // edge case: a single column
console.log('Solution 27: all tests passed');
```

**Approach:** The outer loop walks over rows, so its limit is the number of rows: `height`. The inner loop walks over columns, so its limit is the number of columns: `width`. The broken code used `height` for both, which equals the right answer only when `width` and `height` are equal.

**Dry run:** the call `countRectangleCells(3, 2)`. The broken inner limit would be 2 instead of 3.

| Step | `row` | `column` | inner limit | `cells` |
|---|---|---|---|---|
| inner body | 1 | 1 | 3 (width) | 1 |
| inner body | 1 | 2 | 3 | 2 |
| inner body | 1 | 3 | 3 | 3 |
| inner body | 2 | 1 | 3 | 4 |
| inner body | 2 | 2 | 3 | 5 |
| inner body | 2 | 3 | 3 | 6 |

With the broken limit of 2 the table would stop after 4 cells.

**Time complexity:** O(width * height).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A width of 0 gives 0 cells, however tall the grid. The habit to take away: use names such as `rows` and `columns`, and test with a rectangle whose sides differ.

**Additional test:** `countRectangleCells(3, 3)` returns `9` (also asserted in the code above).

### Solution 28: Digits All Different

```js
const assert = require('node:assert/strict');

function countDistinctDigitNumbers(digitLimit) {
  let numbers = 0;
  for (let hundreds = 1; hundreds <= digitLimit; hundreds++) {
    for (let tens = 0; tens <= digitLimit; tens++) {
      for (let ones = 0; ones <= digitLimit; ones++) {
        if (hundreds !== tens && hundreds !== ones && tens !== ones) {
          numbers++;
        }
      }
    }
  }
  return numbers;
}

assert.equal(countDistinctDigitNumbers(2), 4);
assert.equal(countDistinctDigitNumbers(9), 648);
assert.equal(countDistinctDigitNumbers(3), 18); // additional test: 3 x 3 x 2
assert.equal(countDistinctDigitNumbers(1), 0); // edge case: two digits cannot make three different ones
assert.equal(countDistinctDigitNumbers(0), 0); // edge case: no non-zero first digit exists
console.log('Solution 28: all tests passed');
```

**Approach:** Three loops, one per digit position. The hundreds loop starts at 1 so a number never starts with 0. The innermost body checks all three pairs of digits for equality; `&&` makes the number count only when all three tests pass.

**Dry run:** the call `countDistinctDigitNumbers(2)`. Hundreds can be 1 or 2.

| Step | `hundreds` | `tens` | `ones` | all different? | `numbers` |
|---|---|---|---|---|---|
| innermost body | 1 | 0 | 0, 1, 2 | only `1 0 2` | 1 |
| innermost body | 1 | 1 | 0, 1, 2 | none (1 repeats) | 1 |
| innermost body | 1 | 2 | 0, 1, 2 | only `1 2 0` | 2 |
| innermost body | 2 | 0 | 0, 1, 2 | only `2 0 1` | 3 |
| innermost body | 2 | 1 | 0, 1, 2 | only `2 1 0` | 4 |
| innermost body | 2 | 2 | 0, 1, 2 | none | 4 |

**Time complexity:** O(d³), where d is `digitLimit + 1`, the number of digits allowed. At most 9 * 10 * 10 = 900 runs.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With `digitLimit` 0 the hundreds loop `1 <= 0` never starts. With 1 only two digits exist, so three different digits are impossible.

**Additional test:** `countDistinctDigitNumbers(3)` returns `18` (also asserted in the code above).

### Solution 29: Shared Letters

```js
const assert = require('node:assert/strict');

function countSharedLetters(first, second) {
  let sharedPositions = 0;
  for (let i = 0; i < first.length; i++) {
    let isFound = false; // about one letter of first, so reset for every position
    for (let j = 0; j < second.length; j++) {
      if (first[i] === second[j]) {
        isFound = true;
        break; // no need to scan the rest of second
      }
    }
    if (isFound) {
      sharedPositions++;
    }
  }
  return sharedPositions;
}

assert.equal(countSharedLetters('hello', 'world'), 3);
assert.equal(countSharedLetters('abc', 'xyz'), 0);
assert.equal(countSharedLetters('aab', 'a'), 2); // additional test: both a's count
assert.equal(countSharedLetters('', 'abc'), 0); // edge case: nothing to look up
assert.equal(countSharedLetters('abc', ''), 0); // edge case: nothing to look in
assert.equal(countSharedLetters('Aa', 'a'), 1); // edge case: A and a are different letters
console.log('Solution 29: all tests passed');
```

**Approach:** The outer loop takes one letter of `first` at a time. The inner loop looks for that letter in `second`. The flag `isFound` is about that single letter, so it is set to `false` again at the start of every outer pass. The `break` ends the scan as soon as the letter is found, and the count is updated after the inner loop.

**Dry run:** the call `countSharedLetters('hello', 'world')`.

| Step | `i` | letter | scan of `'world'` | `isFound` | `sharedPositions` |
|---|---|---|---|---|---|
| outer pass | 0 | h | w, o, r, l, d: no match | false | 0 |
| outer pass | 1 | e | no match | false | 0 |
| outer pass | 2 | l | w, o, r, l: match at `j` = 3, `break` | true | 1 |
| outer pass | 3 | l | same scan, match | true | 2 |
| outer pass | 4 | o | w, o: match at `j` = 1, `break` | true | 3 |

**Time complexity:** O(n * m), where n is `first.length` and m is `second.length`, in the worst case (no letter found, so every scan is complete).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty `first` has no outer passes. An empty `second` means every scan is empty and `isFound` stays false. Capital letters differ from small letters under `===`.

**Additional test:** `countSharedLetters('aab', 'a')` returns `2` (also asserted in the code above).

### Solution 30: Count the Work Until Found

```js
const assert = require('node:assert/strict');

function stepsUntilProduct(maxValue, target) {
  let steps = 0;
  let found = false;
  for (let first = 1; first <= maxValue; first++) {
    for (let second = 1; second <= maxValue; second++) {
      steps++; // this pair is examined, matching or not
      if (first * second === target) {
        found = true;
        break;
      }
    }
    if (found) {
      break;
    }
  }
  return steps;
}

assert.equal(stepsUntilProduct(4, 6), 7);
assert.equal(stepsUntilProduct(3, 100), 9);
assert.equal(stepsUntilProduct(10, 100), 100); // additional test: the match is the very last pair
assert.equal(stepsUntilProduct(5, 1), 1); // edge case: the first pair matches
assert.equal(stepsUntilProduct(0, 1), 0); // edge case: no pairs exist
console.log('Solution 30: all tests passed');
```

**Approach:** `steps++` is the first line of the inner body, so every examined pair is counted, including the matching one. When the product matches, the flag and two `break` statements stop both loops. If nothing matches, the loops run to the end and `steps` equals `maxValue * maxValue`. A single return after the loops covers both outcomes, which is why a flag is used here and not `return` inside the loops.

**Dry run:** the call `stepsUntilProduct(4, 6)`.

| Step | `first` | `second` | product | `steps` | `found` |
|---|---|---|---|---|---|
| inner body | 1 | 1 | 1 | 1 | false |
| inner body | 1 | 2 | 2 | 2 | false |
| inner body | 1 | 3 | 3 | 3 | false |
| inner body | 1 | 4 | 4 | 4 | false |
| inner body | 2 | 1 | 2 | 5 | false |
| inner body | 2 | 2 | 4 | 6 | false |
| inner body | 2 | 3 | 6, match | 7 | true |

**Time complexity:** O(n²) in the worst case, where n is `maxValue`; fewer when a match comes early. The returned value is exactly that amount of work.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A `maxValue` of 0 has no pairs, so 0 steps. A target that cannot be reached returns `maxValue * maxValue`.

**Additional test:** `stepsUntilProduct(10, 100)` returns `100` (also asserted in the code above).

### Solution 31: Skip the Inner Loop

```js
const assert = require('node:assert/strict');

function totalOfRunningSums(n) {
  let total = 0;
  for (let i = 1; i <= n; i++) {
    let runningSum = 0; // about this i only, so it restarts every time
    for (let j = 1; j <= i; j++) {
      runningSum = runningSum + j;
    }
    total = total + runningSum;
  }
  return total;
}

assert.equal(totalOfRunningSums(4), 20);
assert.equal(totalOfRunningSums(0), 0);
assert.equal(totalOfRunningSums(10), 220); // additional test: 1 + 3 + 6 + ... + 55
assert.equal(totalOfRunningSums(1), 1); // edge case: a single running sum
console.log('Solution 31: all tests passed');
```

**Approach:** The straightforward version has an inner loop that builds `1 + 2 + ... + i` from scratch for every `i`. Its dependent bound (`j <= i`) makes the inner body run 1 + 2 + ... + n times in total. `runningSum` is about one pass of the outer loop, so it is reset inside it.

**Dry run:** the call `totalOfRunningSums(4)`.

| Step | `i` | inner passes | `runningSum` | `total` |
|---|---|---|---|---|
| outer pass | 1 | 1 | 1 | 1 |
| outer pass | 2 | 2 | 3 | 4 |
| outer pass | 3 | 3 | 6 | 10 |
| outer pass | 4 | 4 | 10 | 20 |

**Time complexity:** O(n²), because the inner body runs `n * (n + 1) / 2` times.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n` of 0 never starts the outer loop. For `n` = 1 the inner loop runs once.

#### Improved approach: a formula replaces the inner loop

```js
const assert = require('node:assert/strict');

function totalOfRunningSums(n) {
  let total = 0;
  for (let i = 1; i <= n; i++) {
    total = total + (i * (i + 1)) / 2; // 1 + 2 + ... + i, without a loop
  }
  return total;
}

assert.equal(totalOfRunningSums(4), 20);
assert.equal(totalOfRunningSums(0), 0);
assert.equal(totalOfRunningSums(1000), 167167000); // 1000 * 1001 * 1002 / 6
console.log('Solution 31 (formula version): all tests passed');
```

**Trade-offs:** The loop now runs only `n` times, so the work is O(n) instead of O(n²). For `n` = 1000 that is 1,000 steps instead of about 500,000. The price is knowing the formula and trusting it: when the inner part has no such formula, the nested loop is the honest solution.

**Additional test:** `totalOfRunningSums(10)` returns `220` (also asserted in the code above).

### Solution 32: Third Loop Not Needed

```js
const assert = require('node:assert/strict');

function countSumTriples(total) {
  let triples = 0;
  for (let a = 1; a <= total; a++) {
    for (let b = 1; b <= total; b++) {
      for (let c = 1; c <= total; c++) {
        if (a + b + c === total) {
          triples++;
        }
      }
    }
  }
  return triples;
}

assert.equal(countSumTriples(4), 3);
assert.equal(countSumTriples(2), 0);
assert.equal(countSumTriples(6), 10); // additional test
assert.equal(countSumTriples(3), 1); // edge case: only (1, 1, 1)
console.log('Solution 32: all tests passed');
```

**Approach:** The three-loop version tries every `(a, b, c)` and keeps those with the right sum. It works but is wasteful: for each `(a, b)` exactly one `c` could ever match.

**Dry run:** the call `countSumTriples(4)`, shown for the pairs `(a, b)`: in each, the innermost loop tries `c` = 1 to 4.

| `a` | `b` | `c` that works | `triples` |
|---|---|---|---|
| 1 | 1 | 2 | 1 |
| 1 | 2 | 1 | 2 |
| 1 | 3 or 4 | none (`c` would be 0 or negative) | 2 |
| 2 | 1 | 1 | 3 |
| 2 | 2 to 4 | none | 3 |
| 3 or 4 | 1 to 4 | none | 3 |

**Time complexity:** O(total³): the innermost body runs `total * total * total` times.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A `total` below 3 has no triples, because three numbers of at least 1 add up to at least 3. For a `total` of exactly 3 the only triple is (1, 1, 1).

#### Improved approach: compute `c` instead of looping over it

```js
const assert = require('node:assert/strict');

function countSumTriples(total) {
  let triples = 0;
  for (let a = 1; a <= total; a++) {
    for (let b = 1; b <= total; b++) {
      const c = total - a - b; // forced by the other two
      if (c >= 1) {
        triples++;
      }
    }
  }
  return triples;
}

assert.equal(countSumTriples(4), 3);
assert.equal(countSumTriples(2), 0);
assert.equal(countSumTriples(60), 1711);
console.log('Solution 32 (two-loop version): all tests passed');
```

**Trade-offs:** The work falls from O(total³) to O(total²), a huge saving: for `total` = 60 it is 3,600 steps instead of 216,000. Both give the same answers. The two-loop version relies on a fact about the problem (the sum fixes the third number), so it is something to look for before writing a third loop.

**Additional test:** `countSumTriples(6)` returns `10` (also asserted in the code above).

### Solution 33: Lattice Points

```js
const assert = require('node:assert/strict');

function countLatticePoints(radius) {
  let points = 0;
  for (let x = -radius; x <= radius; x++) {
    for (let y = -radius; y <= radius; y++) {
      if (x * x + y * y <= radius * radius) {
        points++;
      }
    }
  }
  return points;
}

assert.equal(countLatticePoints(1), 5);
assert.equal(countLatticePoints(0), 1);
assert.equal(countLatticePoints(2), 13); // additional test
assert.equal(countLatticePoints(10), 317); // edge case: a bigger circle, 441 points tested
console.log('Solution 33: all tests passed');
```

**Approach:** A circle of radius `r` fits inside the square from `-r` to `r` in both directions. The two loops visit every lattice point of that square, `(2r + 1)` per side, and the `if` keeps those whose squared distance from the centre is at most `r * r`. Squaring removes the sign, so no special case for negatives is needed.

**Dry run:** the call `countLatticePoints(1)`, so `x` and `y` run over -1, 0, 1.

| Step | `x` | `y` | `x*x + y*y` | inside? | `points` |
|---|---|---|---|---|---|
| inner body | -1 | -1 | 2 | no | 0 |
| inner body | -1 | 0 | 1 | yes | 1 |
| inner body | -1 | 1 | 2 | no | 1 |
| inner body | 0 | -1, 0, 1 | 1, 0, 1 | all three | 4 |
| inner body | 1 | -1 | 2 | no | 4 |
| inner body | 1 | 0 | 1 | yes | 5 |
| inner body | 1 | 1 | 2 | no | 5 |

**Time complexity:** O(r²): the inner body runs `(2r + 1)²` times.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Radius 0 gives the single point (0, 0), because `0 <= 0` holds. Points exactly on the circle (such as (1, 0) for radius 1) count because the test uses `<=`.

**Additional test:** `countLatticePoints(2)` returns `13` (also asserted in the code above).

### Solution 34: First Repeated Letter

```js
const assert = require('node:assert/strict');

function firstRepeatedLetter(text) {
  for (let i = 0; i < text.length; i++) {
    for (let j = 0; j < i; j++) {
      if (text[j] === text[i]) {
        return text[i];
      }
    }
  }
  return '';
}

assert.equal(firstRepeatedLetter('abcab'), 'a');
assert.equal(firstRepeatedLetter('abc'), '');
assert.equal(firstRepeatedLetter('hello'), 'l'); // additional test: the repeat is two positions apart in the middle
assert.equal(firstRepeatedLetter(''), ''); // edge case: no letters
assert.equal(firstRepeatedLetter('Aa'), ''); // edge case: capital and small letters differ
console.log('Solution 34: all tests passed');
```

**Approach:** Position `i` is a repeat when some earlier position `j < i` holds the same letter. Going through `i` from left to right and returning at the first repeat gives the letter that repeats earliest *as you read*. The inner bound `j < i` is dependent: position 0 looks at nothing, position 1 at one letter, and so on.

**Dry run:** the call `firstRepeatedLetter('abcab')`.

| Step | `i` | `text[i]` | `j` values tried | result |
|---|---|---|---|---|
| outer pass | 0 | a | none (`0 < 0` is false) | continue |
| outer pass | 1 | b | 0: a is not b | continue |
| outer pass | 2 | c | 0, 1: a, b are not c | continue |
| outer pass | 3 | a | 0: a equals a | `return 'a';` |

**Time complexity:** O(n²) in the worst case (no repeated letter), where n is `text.length`: the inner body runs `n * (n - 1) / 2` times. It stops early when a repeat comes early.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty text or all-different letters return `''`. For `'hello'` the answer is `l`, found at position 3 because position 2 holds the first `l`.

**Additional test:** `firstRepeatedLetter('hello')` returns `'l'` (also asserted in the code above).

### Solution 35: Remove Repeated Letters

```js
const assert = require('node:assert/strict');

function removeRepeatedLetters(text) {
  let result = '';
  for (let i = 0; i < text.length; i++) {
    let isNew = true; // about this one letter, so it restarts every time
    for (let j = 0; j < result.length; j++) {
      if (result[j] === text[i]) {
        isNew = false;
        break;
      }
    }
    if (isNew) {
      result = result + text[i];
    }
  }
  return result;
}

assert.equal(removeRepeatedLetters('banana'), 'ban');
assert.equal(removeRepeatedLetters('hello'), 'helo');
assert.equal(removeRepeatedLetters('abcabc'), 'abc'); // additional test
assert.equal(removeRepeatedLetters(''), ''); // edge case: nothing to keep
assert.equal(removeRepeatedLetters('AaAa'), 'Aa'); // edge case: capital and small letters are different
console.log('Solution 35: all tests passed');
```

**Approach:** `result` always holds the distinct letters seen so far, in order. For each letter of `text` the inner loop asks "is it already in `result`?" with a flag. Only a new letter is appended. Scanning `result` (not the original text) means the inner loop gets longer only as new letters are added.

**Dry run:** the call `removeRepeatedLetters('banana')`.

| Step | `i` | letter | scan of `result` | `isNew` | `result` afterwards |
|---|---|---|---|---|---|
| outer pass | 0 | b | empty | true | `'b'` |
| outer pass | 1 | a | b | true | `'ba'` |
| outer pass | 2 | n | b, a | true | `'ban'` |
| outer pass | 3 | a | b, a: match, `break` | false | `'ban'` |
| outer pass | 4 | n | b, a, n: match | false | `'ban'` |
| outer pass | 5 | a | b, a: match | false | `'ban'` |

**Time complexity:** O(n * k), where n is `text.length` and k is the number of distinct letters (`result.length` at most). Since k can be as large as n, the worst case is O(n²).

**Space complexity:** O(k) for the result; O(1) beyond the output.

**Edge cases:** An empty text gives `''`. Different capitalisation gives different letters, so `'AaAa'` keeps `'Aa'`.

**Additional test:** `removeRepeatedLetters('abcabc')` returns `'abc'` (also asserted in the code above).

### Solution 36: Squares in a Grid

```js
const assert = require('node:assert/strict');

function countSquaresInGrid(rows, columns) {
  let squares = 0;
  for (let row = 1; row <= rows; row++) {
    for (let column = 1; column <= columns; column++) {
      const roomBelow = rows - row + 1;
      const roomRight = columns - column + 1;
      let largestSide = roomBelow;
      if (roomRight < roomBelow) {
        largestSide = roomRight;
      }
      squares = squares + largestSide; // sides 1, 2, ..., largestSide all fit
    }
  }
  return squares;
}

assert.equal(countSquaresInGrid(2, 3), 8);
assert.equal(countSquaresInGrid(3, 3), 14);
assert.equal(countSquaresInGrid(4, 4), 30); // additional test: 16 + 9 + 4 + 1
assert.equal(countSquaresInGrid(1, 5), 5); // edge case: a single row holds only 1 by 1 squares
assert.equal(countSquaresInGrid(0, 5), 0); // edge case: no cells
console.log('Solution 36: all tests passed');
```

**Approach:** Every square has exactly one top-left cell, so counting squares by top-left cell counts each once. From the cell `(row, column)` a square of side `s` fits when `s` cells fit downwards and `s` fit to the right, that is, when `s` is at most `roomBelow` and at most `roomRight`. So the cell is the corner of `largestSide` different squares.

**Dry run:** the call `countSquaresInGrid(2, 3)`.

| Step | `row` | `column` | `roomBelow` | `roomRight` | `largestSide` | `squares` |
|---|---|---|---|---|---|---|
| inner body | 1 | 1 | 2 | 3 | 2 | 2 |
| inner body | 1 | 2 | 2 | 2 | 2 | 4 |
| inner body | 1 | 3 | 2 | 1 | 1 | 5 |
| inner body | 2 | 1 | 1 | 3 | 1 | 6 |
| inner body | 2 | 2 | 1 | 2 | 1 | 7 |
| inner body | 2 | 3 | 1 | 1 | 1 | 8 |

**Time complexity:** O(rows * columns), one constant-time step per cell.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A grid with 0 rows or 0 columns has no cells, so the answer is 0. In one row or one column, every cell contributes 1.

**Additional test:** `countSquaresInGrid(4, 4)` returns `30` (also asserted in the code above).

### Solution 37: Find Two Numbers

```js
const assert = require('node:assert/strict');

function findTwoNumbers(sum, product) {
  for (let a = 1; a <= 100; a++) {
    for (let b = a; b <= 100; b++) {
      if (a + b === sum && a * b === product) {
        return a + ',' + b;
      }
    }
  }
  return 'none';
}

assert.equal(findTwoNumbers(7, 12), '3,4');
assert.equal(findTwoNumbers(5, 7), 'none');
assert.equal(findTwoNumbers(4, 4), '2,2'); // additional test: the two numbers are equal
assert.equal(findTwoNumbers(101, 100), '1,100'); // edge case: the extreme pair
assert.equal(findTwoNumbers(100, 0), 'none'); // edge case: a product of 0 needs a 0, which is out of range
console.log('Solution 37: all tests passed');
```

**Approach:** Brute force: try every pair `a <= b` and stop at the first that satisfies both conditions. Starting `b` at `a` allows a pair of equal numbers, such as (2, 2). `a + ',' + b` joins a number, a comma and a number into text.

**Dry run:** the call `findTwoNumbers(7, 12)`. Only the pairs with sum 7 are shown; all other pairs fail the first test.

| Step | `a` | `b` | `a + b === 7`? | `a * b` | result |
|---|---|---|---|---|---|
| inner body | 1 | 6 | yes | 6, not 12 | continue |
| inner body | 2 | 5 | yes | 10, not 12 | continue |
| inner body | 3 | 4 | yes | 12, match | `return '3,4';` |

**Time complexity:** O(n²), where n is the largest allowed number (100 here); in the worst case all 5,050 pairs are tried.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A pair with equal numbers is found because `b` starts at `a`. A product of 0 is out of reach with numbers from 1. (Algebra would give the answer without a search, but the loops are the tool being practised.)

**Additional test:** `findTwoNumbers(4, 4)` returns `'2,2'` (also asserted in the code above).

### Solution 38: Sum of Factorials

```js
const assert = require('node:assert/strict');

function sumOfFactorials(n) {
  let total = 0;
  for (let k = 1; k <= n; k++) {
    let factorial = 1; // starts again for every k; multiplying from 0 would give 0
    for (let factor = 2; factor <= k; factor++) {
      factorial = factorial * factor;
    }
    total = total + factorial;
  }
  return total;
}

assert.equal(sumOfFactorials(4), 33);
assert.equal(sumOfFactorials(0), 0);
assert.equal(sumOfFactorials(5), 153); // additional test: 33 + 120
assert.equal(sumOfFactorials(1), 1); // edge case: the inner loop never runs, 1! is 1
console.log('Solution 38: all tests passed');
```

**Approach:** For each `k`, a new `factorial` starts at 1 and the inner loop multiplies it by 2, 3, ..., `k`. Then it is added to the total. For `k` = 1 the inner loop starts at 2 and does not run, which is right because 1! = 1.

**Dry run:** the call `sumOfFactorials(4)`.

| Step | `k` | inner multiplications | `factorial` | `total` |
|---|---|---|---|---|
| outer pass | 1 | none | 1 | 1 |
| outer pass | 2 | x2 | 2 | 3 |
| outer pass | 3 | x2, x3 | 6 | 9 |
| outer pass | 4 | x2, x3, x4 | 24 | 33 |

**Time complexity:** O(n²): the inner body runs 0 + 1 + 2 + ... + (n - 1) times.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n` of 0 gives 0. Factorials grow fast: 15! is about 1.3 trillion, still exact in a JavaScript number, which is why `n` stops at 15.

#### Improved approach: carry the previous factorial along

```js
const assert = require('node:assert/strict');

function sumOfFactorials(n) {
  let total = 0;
  let factorial = 1; // holds (k - 1)! before the multiplication, k! after it
  for (let k = 1; k <= n; k++) {
    factorial = factorial * k;
    total = total + factorial;
  }
  return total;
}

assert.equal(sumOfFactorials(4), 33);
assert.equal(sumOfFactorials(0), 0);
assert.equal(sumOfFactorials(10), 4037913);
console.log('Solution 38 (single loop): all tests passed');
```

**Trade-offs:** `k!` equals `(k - 1)! * k`, so one multiplication per pass is enough: O(n) time instead of O(n²), and the same O(1) space. The cost is that `factorial` now lives across passes, so it must be created *before* the loop and updated *in order*. The nested version is the easier one to see correct; the single loop is the one to prefer.

**Additional test:** `sumOfFactorials(5)` returns `153` (also asserted in the nested version above).

### Solution 39: Digit Totals

```js
const assert = require('node:assert/strict');

function sumOfAllDigits(limit) {
  let total = 0;
  for (let number = 1; number <= limit; number++) {
    let remaining = number; // a working copy, so the loop counter stays intact
    while (remaining > 0) {
      total = total + (remaining % 10);
      remaining = Math.floor(remaining / 10);
    }
  }
  return total;
}

assert.equal(sumOfAllDigits(12), 51);
assert.equal(sumOfAllDigits(0), 0);
assert.equal(sumOfAllDigits(99), 900); // additional test: every digit 0-9 appears 10 times in each position
assert.equal(sumOfAllDigits(100), 901); // edge case: 100 adds one more
console.log('Solution 39: all tests passed');
```

**Approach:** The `for` loop visits each number. For each, a fresh copy `remaining` is peeled digit by digit: `remaining % 10` is the last digit, and `Math.floor(remaining / 10)` removes it. The `while` loop stops when nothing is left. Because the copy is created inside the outer body, every number starts with its own full value.

**Dry run:** the call `sumOfAllDigits(12)`. Only the numbers 10 to 12 are shown in detail.

| Step | `number` | `remaining` while peeling | digits added | `total` |
|---|---|---|---|---|
| outer pass | 1 to 9 | one step each | 1 + 2 + ... + 9 | 45 |
| outer pass | 10 | 10, 1 | 0, then 1 | 46 |
| outer pass | 11 | 11, 1 | 1, then 1 | 48 |
| outer pass | 12 | 12, 1 | 2, then 1 | 51 |

**Time complexity:** O(limit * d), where d is the number of digits of `limit` (the `while` runs once per digit). For `limit` up to 100,000 that is at most 6 passes per number.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A `limit` of 0 never starts the outer loop. If the `while` loop worked on `number` itself, the outer counter would be destroyed and the loop would never end properly.

**Additional test:** `sumOfAllDigits(99)` returns `900` (also asserted in the code above).

### Solution 40: Compare the Comparisons

```js
const assert = require('node:assert/strict');

function compareComparisons(n) {
  let countA = 0;
  let countB = 0;
  let countC = 0;
  for (let i = 1; i <= n; i++) {
    for (let j = 1; j <= n; j++) {
      countA++;
    }
    for (let j = i; j <= n; j++) {
      countB++;
    }
    for (let j = i + 1; j <= n; j++) {
      countC++;
    }
  }
  return countA + ':' + countB + ':' + countC;
}

assert.equal(compareComparisons(4), '16:10:6');
assert.equal(compareComparisons(0), '0:0:0');
assert.equal(compareComparisons(5), '25:15:10'); // additional test
assert.equal(compareComparisons(1), '1:1:0'); // edge case: B still compares the item with itself
assert.equal(compareComparisons(10), '100:55:45');
console.log('Solution 40: all tests passed');
```

**Approach:** The three inner loops sit one after another inside the same outer loop, and each has its own counter. Their starting values are 1, `i` and `i + 1`, so they run `n`, `n - i + 1` and `n - i` times in pass `i`. Adding those up gives `n * n`, `n * (n + 1) / 2` and `n * (n - 1) / 2`.

**Dry run:** the call `compareComparisons(3)`.

| Step | `i` | passes of A | passes of B | passes of C | counts so far |
|---|---|---|---|---|---|
| outer pass | 1 | 3 | 3 | 2 | 3:3:2 |
| outer pass | 2 | 3 | 2 | 1 | 6:5:3 |
| outer pass | 3 | 3 | 1 | 0 | 9:6:3 |

**Time complexity:** O(n²) in all three programs, but with different constants: program C does about half the work of A. Big O hides that constant factor, yet it is still real time saved.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For `n` = 1, B compares the single item with itself (1 comparison) and C compares nothing. For large `n`, C approaches half of A: 45 against 100 at `n` = 10.

**Additional test:** `compareComparisons(5)` returns `'25:15:10'` (also asserted in the code above).

### Solution 41: Pythagorean Triples

```js
const assert = require('node:assert/strict');

function countPythagoreanTriples(limit) {
  let triples = 0;
  for (let a = 1; a <= limit; a++) {
    for (let b = a + 1; b <= limit; b++) {
      for (let c = b + 1; c <= limit; c++) {
        if (a * a + b * b === c * c) {
          triples++;
        }
      }
    }
  }
  return triples;
}

assert.equal(countPythagoreanTriples(5), 1);
assert.equal(countPythagoreanTriples(20), 6);
assert.equal(countPythagoreanTriples(30), 11); // additional test
assert.equal(countPythagoreanTriples(4), 0); // edge case: (3, 4, 5) needs a limit of at least 5
console.log('Solution 41: all tests passed');
```

**Approach:** Starting each loop just after the previous counter guarantees `a < b < c` and visits each set of three numbers once. The innermost test is the Pythagorean condition. It is a brute-force search: simple and correct, and fast enough for a limit of 100 (about 160,000 innermost runs).

**Dry run:** the call `countPythagoreanTriples(6)`.

| Pairs (`a`, `b`) | `a*a + b*b` | `c` values tried | match? | `triples` |
|---|---|---|---|---|
| (1, 2) to (1, 5) | 5, 10, 17, 26 | `c*c` from 9 to 36 | none equal | 0 |
| (2, 3) to (2, 5) | 13, 20, 29 | `c*c` from 16 to 36 | none equal | 0 |
| (3, 4) | 25 | `c` = 5, `c*c` = 25 | **yes** | 1 |
| (3, 5) | 34 | `c` = 6, `c*c` = 36 | no | 1 |
| (4, 5) | 41 | `c` = 6, `c*c` = 36 | no | 1 |

**Time complexity:** O(n³), where n is `limit`: the innermost body runs about `n³ / 6` times.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A limit below 5 has no triple. Scaled triples like (6, 8, 10) are counted as separate triples, as the problem says.

#### Improved approach: stop the `c` loop early

```js
const assert = require('node:assert/strict');

function countPythagoreanTriples(limit) {
  let triples = 0;
  for (let a = 1; a <= limit; a++) {
    for (let b = a + 1; b <= limit; b++) {
      const sumOfSquares = a * a + b * b;
      for (let c = b + 1; c <= limit; c++) {
        if (c * c > sumOfSquares) {
          break; // c only grows, so no later c can match
        }
        if (c * c === sumOfSquares) {
          triples++;
        }
      }
    }
  }
  return triples;
}

assert.equal(countPythagoreanTriples(5), 1);
assert.equal(countPythagoreanTriples(20), 6);
assert.equal(countPythagoreanTriples(100), 52);
console.log('Solution 41 (early stop): all tests passed');
```

**Trade-offs:** Since `c * c` grows with `c`, once it exceeds `a * a + b * b` no larger `c` can match, so `break` saves the rest of that inner loop. The answer is the same and the worst case is still O(n³) in the notation, but in practice far fewer innermost runs happen. The saving costs one extra line and a `const` that avoids recomputing the sum of squares.

**Additional test:** `countPythagoreanTriples(30)` returns `11` (also asserted in the first version above).

### Solution 42: Nugget Packs

```js
const assert = require('node:assert/strict');

function canBuyNuggets(count) {
  for (let sixPacks = 0; sixPacks * 6 <= count; sixPacks++) {
    for (let ninePacks = 0; ninePacks * 9 <= count; ninePacks++) {
      for (let twentyPacks = 0; twentyPacks * 20 <= count; twentyPacks++) {
        if (sixPacks * 6 + ninePacks * 9 + twentyPacks * 20 === count) {
          return true;
        }
      }
    }
  }
  return false;
}

assert.equal(canBuyNuggets(15), true);
assert.equal(canBuyNuggets(43), false);
assert.equal(canBuyNuggets(44), true); // additional test: 20 + 4 * 6
assert.equal(canBuyNuggets(0), true); // edge case: no packs at all
assert.equal(canBuyNuggets(7), false); // edge case: it lies between the 6-pack and the 9-pack
console.log('Solution 42: all tests passed');
```

**Approach:** Each loop counts packs of one size, starting from 0 (buying none of that size is allowed) and stopping when those packs alone would pass `count`. The innermost body checks the total. The first success returns `true`, leaving all three loops; `false` is returned only after every combination failed.

**Dry run:** the call `canBuyNuggets(15)`.

| Step | `sixPacks` | `ninePacks` | `twentyPacks` | total | result |
|---|---|---|---|---|---|
| innermost body | 0 | 0 | 0 | 0 | no |
| innermost body | 0 | 1 | 0 | 9 | no |
| innermost body | 1 | 0 | 0 | 6 | no |
| innermost body | 1 | 1 | 0 | 15 | `return true;` |

The `twentyPacks` loop runs only for 0, because `1 * 20` already exceeds 15.

**Time complexity:** O((count / 6) * (count / 9) * (count / 20)), at most a few hundred innermost runs for `count` up to 100. It grows with the cube of `count`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `count` of 0 is reached by buying nothing. The numbers 1 to 5, 7, 8, 10, 11 and several more cannot be made. 43 is the largest that cannot be made at all.

**Additional test:** `canBuyNuggets(44)` returns `true` (also asserted in the code above).

### Solution 43: Ways to Make Change

```js
const assert = require('node:assert/strict');

function countCoinWays(amount) {
  let ways = 0;
  for (let quarters = 0; quarters * 25 <= amount; quarters++) {
    for (let dimes = 0; dimes * 10 <= amount; dimes++) {
      for (let nickels = 0; nickels * 5 <= amount; nickels++) {
        const used = quarters * 25 + dimes * 10 + nickels * 5;
        if (used <= amount) {
          ways++; // the rest, amount - used, is paid with pennies
        }
      }
    }
  }
  return ways;
}

assert.equal(countCoinWays(10), 4);
assert.equal(countCoinWays(0), 1);
assert.equal(countCoinWays(25), 13); // additional test
assert.equal(countCoinWays(100), 242); // edge case: the classic "change for a dollar"
console.log('Solution 43: all tests passed');
```

**Approach:** Choosing the number of quarters, dimes and nickels decides everything, because pennies make up whatever is left: the number of pennies is `amount - used`, never negative as long as `used <= amount`. So each valid choice of the three loop counters is exactly one way to pay. Each loop stops when its own coins alone would exceed the amount, and the `if` rejects combinations that overshoot together.

**Dry run:** the call `countCoinWays(10)`. Quarters can only be 0.

| Step | `quarters` | `dimes` | `nickels` | `used` | way? | `ways` |
|---|---|---|---|---|---|---|
| innermost body | 0 | 0 | 0 | 0 | yes (10 pennies) | 1 |
| innermost body | 0 | 0 | 1 | 5 | yes (1 nickel, 5 pennies) | 2 |
| innermost body | 0 | 0 | 2 | 10 | yes (2 nickels) | 3 |
| innermost body | 0 | 1 | 0 | 10 | yes (1 dime) | 4 |
| innermost body | 0 | 1 | 1 | 15 | no, more than 10 | 4 |
| innermost body | 0 | 1 | 2 | 20 | no | 4 |

**Time complexity:** O((amount / 25) * (amount / 10) * (amount / 5)), at most 9 * 21 * 41 steps for `amount` 200. The pennies need no loop.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `amount` of 0 has exactly one way: no coins. Choosing which coin to loop over is a design decision: making pennies the "forced" coin saves a fourth loop.

**Additional test:** `countCoinWays(25)` returns `13` (also asserted in the code above).

### Solution 44: Rectangles in a Grid

```js
const assert = require('node:assert/strict');

function countRectangles(rows, columns) {
  let rectangles = 0;
  for (let top = 0; top <= rows; top++) {
    for (let bottom = top + 1; bottom <= rows; bottom++) {
      for (let left = 0; left <= columns; left++) {
        for (let right = left + 1; right <= columns; right++) {
          rectangles++;
        }
      }
    }
  }
  return rectangles;
}

assert.equal(countRectangles(2, 2), 9);
assert.equal(countRectangles(2, 3), 18);
assert.equal(countRectangles(3, 3), 36); // additional test
assert.equal(countRectangles(0, 5), 0); // edge case: a grid with no rows has no rectangles
assert.equal(countRectangles(1, 1), 1); // edge case: a single cell
console.log('Solution 44: all tests passed');
```

**Approach:** A rectangle is fixed by choosing two different horizontal lines (`top < bottom`) and two different vertical lines (`left < right`), so every choice of the four counters is one rectangle and the innermost body just counts it. The lines are numbered from 0, so there are `rows + 1` horizontal and `columns + 1` vertical lines.

**Dry run:** the call `countRectangles(1, 2)`. Horizontal lines 0 and 1, vertical lines 0, 1 and 2.

| Step | `top` | `bottom` | `left` | `right` | `rectangles` |
|---|---|---|---|---|---|
| innermost body | 0 | 1 | 0 | 1 | 1 |
| innermost body | 0 | 1 | 0 | 2 | 2 |
| innermost body | 0 | 1 | 1 | 2 | 3 |
| (all other loop passes have no inner body) | 1 | none | | | 3 |

**Time complexity:** O(rows² * columns²) for four loops, which for the maximum 20 by 20 is 44,100 innermost runs.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With 0 rows there is only one horizontal line (line 0), so no `bottom` exists and the answer is 0.

#### Improved approach: two independent pairs of loops

```js
const assert = require('node:assert/strict');

function countRectangles(rows, columns) {
  let horizontalChoices = 0;
  for (let top = 0; top <= rows; top++) {
    for (let bottom = top + 1; bottom <= rows; bottom++) {
      horizontalChoices++;
    }
  }
  let verticalChoices = 0;
  for (let left = 0; left <= columns; left++) {
    for (let right = left + 1; right <= columns; right++) {
      verticalChoices++;
    }
  }
  return horizontalChoices * verticalChoices;
}

assert.equal(countRectangles(2, 2), 9);
assert.equal(countRectangles(2, 3), 18);
assert.equal(countRectangles(20, 20), 44100);
console.log('Solution 44 (two pairs): all tests passed');
```

**Trade-offs:** The horizontal choice never affects the vertical one, so the counts multiply. Two separate pairs of loops cost O(rows² + columns²) instead of O(rows² * columns²): for 20 by 20 that is about 420 steps instead of 44,100. The reasoning "these choices are independent, so multiply" is worth looking for whenever loops are nested only to combine unrelated choices.

**Additional test:** `countRectangles(3, 3)` returns `36` (also asserted in the first version above).

### Solution 45: Repeated Digit

```js
const assert = require('node:assert/strict');

function hasRepeatedDigit(number) {
  let outerRest = number;
  while (outerRest > 0) {
    const digit = outerRest % 10;
    let innerRest = Math.floor(outerRest / 10); // fresh copy: the digits to the left of this one
    while (innerRest > 0) {
      if (innerRest % 10 === digit) {
        return true;
      }
      innerRest = Math.floor(innerRest / 10);
    }
    outerRest = Math.floor(outerRest / 10);
  }
  return false;
}

assert.equal(hasRepeatedDigit(1231), true);
assert.equal(hasRepeatedDigit(1234), false);
assert.equal(hasRepeatedDigit(100), true); // additional test: two zeros
assert.equal(hasRepeatedDigit(5), false); // edge case: one digit
assert.equal(hasRepeatedDigit(0), false); // edge case: the loops never run
assert.equal(hasRepeatedDigit(987654321), false); // edge case: nine different digits
console.log('Solution 45: all tests passed');
```

**Approach:** The outer loop takes the last digit of `outerRest` and then removes it. For that digit, `innerRest` is a brand-new copy of everything to its left, created *inside* the outer loop so it restarts each time. The inner loop compares each of those digits with the current one. `Math.floor(x / 10)` removes the last digit; `x % 10` reads it.

**Dry run:** the call `hasRepeatedDigit(1231)`.

| Step | `outerRest` | `digit` | `innerRest` | compare | result |
|---|---|---|---|---|---|
| outer pass starts | 1231 | 1 | 123 | | |
| inner body | 1231 | 1 | 123 | 3 vs 1: no | continue |
| inner body | 1231 | 1 | 12 | 2 vs 1: no | continue |
| inner body | 1231 | 1 | 1 | 1 vs 1: **yes** | `return true;` |

**Time complexity:** O(d²), where d is the number of digits of `number` (at most 10 here), because each digit is compared with the digits to its left.

**Space complexity:** O(1) auxiliary: a few numbers, no strings.

**Edge cases:** `0` and one-digit numbers skip the loops (or never reach the inner body) and give `false`. If `innerRest` were declared before the outer loop, it would be 0 after the first pass and later digits would never be compared.

**Additional test:** `hasRepeatedDigit(100)` returns `true` (also asserted in the code above).

### Solution 46: Find the Pattern

```js
const assert = require('node:assert/strict');

function countOccurrences(text, pattern) {
  let occurrences = 0;
  for (let start = 0; start + pattern.length <= text.length; start++) {
    let isMatch = true; // about this start position, so it restarts every time
    for (let offset = 0; offset < pattern.length; offset++) {
      if (text[start + offset] !== pattern[offset]) {
        isMatch = false;
        break;
      }
    }
    if (isMatch) {
      occurrences++;
    }
  }
  return occurrences;
}

assert.equal(countOccurrences('abababa', 'aba'), 3);
assert.equal(countOccurrences('abc', 'abcd'), 0);
assert.equal(countOccurrences('aaaa', 'aa'), 3); // additional test: overlapping matches
assert.equal(countOccurrences('', 'a'), 0); // edge case: empty text
assert.equal(countOccurrences('AbAb', 'ab'), 0); // edge case: capital letters differ
console.log('Solution 46: all tests passed');
```

**Approach:** Slide the pattern along the text. At each start position the inner loop compares the pattern with the text character by character; one mismatch ends the comparison (`break`), and the flag stays `false`. The condition `start + pattern.length <= text.length` stops the outer loop at the last start where the whole pattern still fits, so `text[start + offset]` never runs past the end.

**Dry run:** the call `countOccurrences('abab', 'ab')`.

| Step | `start` | `offset` | text char vs pattern char | `isMatch` | `occurrences` |
|---|---|---|---|---|---|
| inner body | 0 | 0 | a vs a | true | 0 |
| inner body | 0 | 1 | b vs b | true | 0 |
| after the inner loop | 0 | (gone) | all matched | true | 1 |
| inner body | 1 | 0 | b vs a: mismatch, `break` | false | 1 |
| inner body | 2 | 0 and 1 | a vs a, b vs b | true | 2 |

**Time complexity:** O(n * m) in the worst case, where n is `text.length` and m is `pattern.length` (for example `'aaaa...a'` searched for `'aaa...ab'`). Typical texts stop most comparisons at the first character.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A pattern longer than the text gives a first condition `0 + m <= n` that is false, so nothing runs. Overlaps are found because `start` moves by one each time.

**Additional test:** `countOccurrences('aaaa', 'aa')` returns `3` (also asserted in the code above).

### Solution 47: Longest Shared Piece

```js
const assert = require('node:assert/strict');

function longestCommonSubstringLength(first, second) {
  let best = 0;
  for (let i = 0; i < first.length; i++) {
    for (let j = 0; j < second.length; j++) {
      let length = 0; // about this (i, j) pair, so it restarts every time
      while (i + length < first.length && j + length < second.length && first[i + length] === second[j + length]) {
        length++;
      }
      if (length > best) {
        best = length;
      }
    }
  }
  return best;
}

assert.equal(longestCommonSubstringLength('abcdef', 'zcdez'), 3);
assert.equal(longestCommonSubstringLength('abc', 'xyz'), 0);
assert.equal(longestCommonSubstringLength('banana', 'ananas'), 5); // additional test: 'anana'
assert.equal(longestCommonSubstringLength('', 'abc'), 0); // edge case: empty string
assert.equal(longestCommonSubstringLength('aaa', 'aa'), 2); // edge case: the shorter string is inside the longer
console.log('Solution 47: all tests passed');
```

**Approach:** Every common piece starts at some position `i` of `first` and some position `j` of `second`. The two outer loops try all start pairs; the `while` loop measures how far the match extends. The first two parts of its condition stop the loop at the end of either string, *before* the characters are read, so no position outside a string is ever read.

**Dry run:** the call `longestCommonSubstringLength('abcd', 'bcx')`. Only some pairs are shown.

| Step | `i` | `j` | `while` comparisons | `length` | `best` |
|---|---|---|---|---|---|
| inner body | 0 | 0 to 2 | a vs b, a vs c, a vs x: all differ | 0 | 0 |
| inner body | 1 | 0 | b vs b yes, c vs c yes, d vs x no | 2 | 2 |
| inner body | 1 | 1 and 2 | b vs c, b vs x: differ | 0 | 2 |
| inner body | 2 | 0 | c vs b: differ | 0 | 2 |
| inner body | 2 | 1 | c vs c yes, d vs x no | 1 | 2 |
| inner body | 3 | 0 to 2 | d vs b, d vs c, d vs x: differ | 0 | 2 |

**Time complexity:** O(n * m * min(n, m)) in the worst case, where n and m are the two lengths: two start loops and a match that may extend up to the shorter length. For length 100 that is at most about a million steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If either string is empty, no loop body runs and the answer is 0. Strings with no common letter give 0 because every `while` stops at once.

**Additional test:** `longestCommonSubstringLength('banana', 'ananas')` returns `5` (also asserted in the code above).

### Solution 48: Palindromic Substrings

```js
const assert = require('node:assert/strict');

function countPalindromicSubstrings(text) {
  let count = 0;
  for (let start = 0; start < text.length; start++) {
    for (let end = start; end < text.length; end++) {
      let isPalindrome = true;
      let left = start;
      let right = end;
      while (left < right) {
        if (text[left] !== text[right]) {
          isPalindrome = false;
          break;
        }
        left++;
        right--;
      }
      if (isPalindrome) {
        count++;
      }
    }
  }
  return count;
}

assert.equal(countPalindromicSubstrings('aaa'), 6);
assert.equal(countPalindromicSubstrings('abba'), 6);
assert.equal(countPalindromicSubstrings('racecar'), 10); // additional test: 7 letters, cec, aceca, racecar
assert.equal(countPalindromicSubstrings(''), 0); // edge case: no substrings
assert.equal(countPalindromicSubstrings('abc'), 3); // edge case: only single letters
console.log('Solution 48: all tests passed');
```

**Approach:** Each pair `(start, end)` with `end >= start` is one substring. To test it, two pointers start at its ends and move towards each other, comparing characters; one mismatch settles it. Pieces of length 1 are palindromes automatically because `left < right` is false at once. The flag `isPalindrome` is about one substring, so it restarts for each.

**Dry run:** the call `countPalindromicSubstrings('aba')`.

| Step | `start` | `end` | piece | check | `count` |
|---|---|---|---|---|---|
| inner body | 0 | 0 | `a` | no comparison needed | 1 |
| inner body | 0 | 1 | `ab` | a vs b: differ | 1 |
| inner body | 0 | 2 | `aba` | a vs a equal; pointers meet | 2 |
| inner body | 1 | 1 | `b` | single | 3 |
| inner body | 1 | 2 | `ba` | b vs a: differ | 3 |
| inner body | 2 | 2 | `a` | single | 4 |

**Time complexity:** O(n³), where n is `text.length`: about `n²/2` substrings, each checked in up to `n/2` steps. For `n` = 100 that is under 250,000 steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty text gives 0. Every text of n different letters gives n.

#### Improved approach: expand around each centre

```js
const assert = require('node:assert/strict');

function countPalindromicSubstrings(text) {
  let count = 0;
  for (let center = 0; center < text.length; center++) {
    for (let extra = 0; extra <= 1; extra++) { // 0: odd length, 1: even length
      let left = center;
      let right = center + extra;
      while (left >= 0 && right < text.length && text[left] === text[right]) {
        count++; // this piece is a palindrome
        left--;
        right++;
      }
    }
  }
  return count;
}

assert.equal(countPalindromicSubstrings('aaa'), 6);
assert.equal(countPalindromicSubstrings('abba'), 6);
assert.equal(countPalindromicSubstrings('racecar'), 10);
console.log('Solution 48 (expand around centres): all tests passed');
```

**Trade-offs:** A palindrome is symmetric around its centre, so growing outwards finds each one directly and stops as soon as the ends differ. The worst case (`'aaaa...'`) is still O(n²), better than the O(n³) of the first version, and typical texts are much faster. The first version is easier to see correct.

**Additional test:** `countPalindromicSubstrings('racecar')` returns `10` (also asserted in the code above).

### Solution 49: Longest Collatz Chain

```js
const assert = require('node:assert/strict');

function longestCollatzStart(limit) {
  let bestStart = 1;
  let bestSteps = 0;
  for (let start = 1; start <= limit; start++) {
    let current = start; // a working copy for this start
    let steps = 0;
    while (current !== 1) {
      if (current % 2 === 0) {
        current = current / 2;
      } else {
        current = 3 * current + 1;
      }
      steps++;
    }
    if (steps > bestSteps) {
      bestSteps = steps;
      bestStart = start;
    }
  }
  return bestStart;
}

assert.equal(longestCollatzStart(10), 9);
assert.equal(longestCollatzStart(1), 1);
assert.equal(longestCollatzStart(30), 27); // additional test: 27 needs 111 steps
assert.equal(longestCollatzStart(6), 6); // edge case: a chain of 8 steps beats 3 (7 steps), 5 (5 steps) and the rest
assert.equal(longestCollatzStart(1000), 871); // edge case: a larger range, 871 needs 178 steps
console.log('Solution 49: all tests passed');
```

**Approach:** The `for` loop chooses a start. The `while` loop follows its chain: halve when even, otherwise triple and add 1, counting steps until the number is 1. `current` and `steps` are about one start, so they are created inside the `for` body. The best start so far is kept in `bestStart`, replaced only when `steps` is *strictly greater*, so a tie keeps the smaller start.

**Dry run:** the call `longestCollatzStart(6)`.

| Step | `start` | chain until 1 | `steps` | `bestSteps` | `bestStart` |
|---|---|---|---|---|---|
| outer pass | 1 | (already 1) | 0 | 0 | 1 |
| outer pass | 2 | 2, 1 | 1 | 1 | 2 |
| outer pass | 3 | 3, 10, 5, 16, 8, 4, 2, 1 | 7 | 7 | 3 |
| outer pass | 4 | 4, 2, 1 | 2 | 7 | 3 |
| outer pass | 5 | 5, 16, 8, 4, 2, 1 | 5 | 7 | 3 |
| outer pass | 6 | 6, 3, 10, 5, 16, 8, 4, 2, 1 | 8 | 8 | 6 |

**Time complexity:** O(limit * L), where L is the length of an average chain (up to a few hundred here). The exact growth of chain lengths is an open question in mathematics, so no tight general bound is known; for these limits the run is instant.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Starting at 1 gives 0 steps, so with a `limit` of 1 the initial `bestStart` of 1 is returned. Numbers in a chain can grow far above the start, but stay exact in JavaScript for these limits.

**Additional test:** `longestCollatzStart(30)` returns `27` (also asserted in the code above).

### Solution 50: Letters in Order

```js
const assert = require('node:assert/strict');

function countLetterPairsInOrder(text, first, second) {
  let pairs = 0;
  for (let i = 0; i < text.length; i++) {
    for (let j = i + 1; j < text.length; j++) {
      if (text[i] === first && text[j] === second) {
        pairs++;
      }
    }
  }
  return pairs;
}

assert.equal(countLetterPairsInOrder('abab', 'a', 'b'), 3);
assert.equal(countLetterPairsInOrder('baab', 'a', 'b'), 2);
assert.equal(countLetterPairsInOrder('aaa', 'a', 'a'), 3); // additional test: first and second are the same letter
assert.equal(countLetterPairsInOrder('abc', 'c', 'a'), 0); // edge case: no c comes before an a
assert.equal(countLetterPairsInOrder('', 'a', 'b'), 0); // edge case: empty text
console.log('Solution 50: all tests passed');
```

**Approach:** Every pair of positions with `i < j` is visited once (the inner loop starts at `i + 1`), and the pair counts when the earlier position holds `first` and the later one holds `second`. It works, but it examines all `n * (n - 1) / 2` pairs, though only a few can match.

**Dry run:** the call `countLetterPairsInOrder('abab', 'a', 'b')`.

| Step | `i` | `j` | characters | match? | `pairs` |
|---|---|---|---|---|---|
| inner body | 0 | 1 | a, b | yes | 1 |
| inner body | 0 | 2 | a, a | no | 1 |
| inner body | 0 | 3 | a, b | yes | 2 |
| inner body | 1 | 2 | b, a | no | 2 |
| inner body | 1 | 3 | b, b | no | 2 |
| inner body | 2 | 3 | a, b | yes | 3 |

**Time complexity:** O(n²), where n is `text.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty text, or a text with fewer than 2 characters, has no pairs. When `first` and `second` are the same letter, only pairs of different positions count, which `j = i + 1` guarantees.

#### Improved approach: one pass with a running count

```js
const assert = require('node:assert/strict');

function countLetterPairsInOrder(text, first, second) {
  let firstSeen = 0; // how many `first` letters appeared before the current position
  let pairs = 0;
  for (let i = 0; i < text.length; i++) {
    if (text[i] === second) {
      pairs = pairs + firstSeen; // pairs with every earlier `first`
    }
    if (text[i] === first) {
      firstSeen++; // update after the check, so a letter never pairs with itself
    }
  }
  return pairs;
}

assert.equal(countLetterPairsInOrder('abab', 'a', 'b'), 3);
assert.equal(countLetterPairsInOrder('baab', 'a', 'b'), 2);
assert.equal(countLetterPairsInOrder('aaa', 'a', 'a'), 3);
assert.equal(countLetterPairsInOrder('abcabcabc', 'a', 'c'), 6);
console.log('Solution 50 (one pass): all tests passed');
```

**Trade-offs:** The nested version asks, for every pair, whether it fits. The single pass notices that a `second` letter pairs with *all* earlier `first` letters at once, so it only needs their count. That cuts the time from O(n²) to O(n): for a text of 1,000 characters, about 1,000 steps instead of about 500,000. Writing the nested version first is still a good habit, because it is easy to trust and gives you answers to test the faster one against.

**Additional test:** `countLetterPairsInOrder('aaa', 'a', 'a')` returns `3` (also asserted in the nested version above).


