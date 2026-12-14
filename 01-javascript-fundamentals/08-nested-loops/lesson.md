# Nested Loops

> **Phase 1 · Topic 8 of 14 · Level 1 · Estimated time: 9 hours**
> **Prerequisites:** [Loops: for, while, do...while, break and continue](../07-loops/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

A single loop walks along **one line**: the numbers 1 to 10, or the characters of a word. A **nested loop** is a loop inside the body of another loop, and it walks **two directions at once**: every row and, within each row, every column; every item compared with every other item.

Here is the idea in a tiny timetable program:

```js
for (let day = 1; day <= 2; day++) {
  for (let slot = 1; slot <= 3; slot++) {
    console.log('Day ' + day + ', slot ' + slot);
  }
}
```

```output
Day 1, slot 1
Day 1, slot 2
Day 1, slot 3
Day 2, slot 1
Day 2, slot 2
Day 2, slot 3
```

Two loops, six lines. Where you will meet the same shape:

- **In real programs.** A spreadsheet or game board has rows and columns; a calendar has months and days; a cinema has rows and seats; a league has every team playing every other team.
- **In data structures and algorithms (DSA).** "Check every pair" is the first idea for many problems: does a number appear twice, which two numbers add up to a target, where does a word occur inside a longer text. Bubble sort has a loop inside a loop, and grids are always walked with nested loops.
- **In interviews.** "What is the time complexity of this code?" is answered by counting how many times the **inner body** runs.
- **In debugging.** Most nested-loop bugs come down to one question: *which values start fresh on every outer pass, and which must not?*

## B. Prerequisites

- You can write `for` and `while` loops and use `break` and `continue` ([Loops](../07-loops/lesson.md)).
- You can read the characters of a string with `text.length` and `text[index]` ([Strings and template literals](../05-strings-and-template-literals/lesson.md)).
- You can write an `if` with `&&` ([Conditionals](../06-conditionals/lesson.md)).
- You know the practice template and `assert.equal` ([Values and variables](../01-values-and-variables/lesson.md)). This lesson does not explain them again.
- You can build a trace table: one column per variable, one row per step.

## C. Explanation from zero

### C1. A loop inside a loop: the hotel inspector

An inspector visits a hotel with 3 floors and 4 rooms on each floor. Her plan: for each floor, walk along its corridor and check every room. She never leaves floor 1 until all 4 rooms there are checked, and only then goes up to floor 2.

- Going from floor to floor is the **outer loop**: it runs 3 times.
- Walking along one corridor is the **inner loop**: it runs 4 times *on every floor*.
- Checking one room is the **inner body**: it runs 3 floors times 4 rooms, which is 12 times.

```text
for each floor:                <- outer loop: 3 passes
    for each room:             <- inner loop: 4 passes on every floor
        check the room         <- inner body: 3 x 4 = 12 runs in total
```

One rule explains almost everything in this lesson:

> **The inner loop runs completely, from its start to its end, every single time the outer body runs once.**

A car's odometer shows the same thing: the last digit spins through 0 to 9 for every single tick of the digit beside it.

### C2. The order in which things happen

Take 2 floors and 3 rooms. The pairs (floor, room) appear in this order:

| Step | `floor` | `room` |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 1 | 2 |
| 3 | 1 | 3 |
| 4 | 2 | 1 |
| 5 | 2 | 2 |
| 6 | 2 | 3 |

Read the columns: `floor` stays put for three steps while `room` moves; then `floor` moves one step and `room` **starts again from 1**. The inner counter changes fastest, the outer slowest.

### C3. How many times does the inner body run?

When the inner loop always runs the same number of times, the answer is a multiplication:

| Outer passes | Inner passes each time | Inner body runs in total |
|---|---|---|
| 3 | 4 | 12 |
| 1 | 100 | 100 |
| 10 | 10 | 100 |
| 0 | 5 | 0 (the outer body never runs) |
| 5 | 0 | 0 (the inner loop starts five times, but its body never runs) |

You can confirm it with a counter. A **counter** is a variable that goes up by one each time something happens. This one sits in the inner body, and a second one sits in the outer body:

```js
let outerRuns = 0;
let innerRuns = 0;
for (let floor = 1; floor <= 3; floor++) {
  outerRuns++;
  for (let room = 1; room <= 4; room++) {
    innerRuns++;
  }
}
console.log('outer body: ' + outerRuns + ', inner body: ' + innerRuns);
```

```output
outer body: 3, inner body: 12
```

The outer body ran 3 times and the inner body 12 times.

### C4. When the inner loop depends on the outer counter

Often the inner loop does not run equally often on every pass. Imagine 4 people who each shake hands with everyone *after* them in the line, so no pair shakes twice: person 1 shakes 3 hands, person 2 shakes 2, person 3 shakes 1, and person 4 has nobody left.

| Outer counter (person) | Inner loop runs from... to... | Inner passes |
|---|---|---|
| 1 | 2 to 4 | 3 |
| 2 | 3 to 4 | 2 |
| 3 | 4 to 4 | 1 |
| 4 | 5 to 4 | 0 |

The start of the inner loop, `person + 1`, uses the outer counter. This is a **dependent bound** (the start or limit of the inner loop depends on the outer counter). The multiplication shortcut no longer works: you **add up** the inner passes, 3 + 2 + 1 + 0 = 6. A sum like 1 + 2 + ... + n is called a **triangular number**, and it equals `n * (n + 1) / 2`.

### C5. What must start fresh on every outer pass?

The inspector keeps a clipboard. She takes a **new sheet for each floor**, but keeps **one running tally for the whole hotel**. Ask of every variable: *is it about the whole job, or about one pass of the outer loop?*

- **About the whole job** (a grand total, an overall count): create it **before** the outer loop.
- **About one pass of the outer loop** (one row's total, one row's text, "have I found it in this row?"): create or reset it **inside the outer body, before the inner loop**.
- **The inner counter itself:** a `for` header starts it fresh automatically. With a `while` as the inner loop, **you** must put its counter inside the outer body.

Forgetting this is the most common nested-loop bug (section G). The same rule places statements: those in the outer body before the inner loop run once per pass at the start, and those after it run once per pass at the end.

### C6. Leaving early: `break`, flags and `return`

A `break` leaves **only the loop it is written in**. In the inner loop, it ends that corridor and the outer loop carries on with the next floor. It is like leaving a room: you are in the corridor, not outside the building.

To stop everything you have three tools:

1. **A flag.** A **flag** is a boolean variable (`found`) that records "I have what I wanted." The inner loop sets it and breaks; right after the inner loop, the outer loop checks it and breaks too.
2. **`return`.** Inside a function, `return` ends the whole function at once, from any depth of loops. It is the cleanest way out when the function was asked a question ("is there a pair?").
3. **A labelled `break`**, which you will see in other people's code. This course prefers a flag or `return` because they read more plainly.

### C7. Nested loops over the positions of a string

A string has positions 0 up to `length - 1`. Two nested loops over positions give every **pair of positions**, and the dependent bound `second = first + 1` visits each pair once. For the text `'abca'`:

| `first` | `second` | letters compared | same? |
|---|---|---|---|
| 0 | 1 | a, b | no |
| 0 | 2 | a, c | no |
| 0 | 3 | a, a | **yes** |
| 1 | 2 | b, c | no |
| 1 | 3 | b, a | no |
| 2 | 3 | c, a | no |

Six pairs for four letters (4 * 3 / 2). This is how a program learns that a word repeats a letter, or finds a short word inside a long text: compare positions with positions.

### C8. How much work is that?

Count the inner body. Two loops of 10 give 100 runs; of 1,000 give 1,000,000; three loops of 1,000 give a billion. A computer does very roughly a hundred million simple steps a second, so a million is instant and a billion is slow. **Each extra level multiplies the work.** Phase 4 turns this into Big O. For now, count the inner body runs for a small input and ask whether some could be avoided, for example by starting the inner loop later so no pair is visited twice.

## D. Syntax and rules

### D1. The skeleton, piece by piece

```js
for (let row = 1; row <= 2; row++) {
  for (let column = 1; column <= 3; column++) {
    // inner body
  }
}
```

1. **`for (let row = 1; row <= 2; row++) {`** is the outer loop's header: its own counter `row`, its own condition, its own update. The `{` opens the **outer body**.
2. The first thing *inside* the outer body is the inner loop, indented two more spaces. **Indentation shows depth.**
3. **`for (let column = 1; column <= 3; column++) {`** is the inner loop's header, and the `{` opens the **inner body**.
4. **`// inner body`** is where the work goes. It can read both `row` and `column`.
5. The first `}` closes the inner body, the second the outer body: braces close from the inside out.

### D2. The rules

1. **Every loop has its own counter with its own name.** Use meaning (`row` and `column`), or the maths habit `i`, `j`, `k` for the outer, middle and third loop.
2. **The inner counter is created again each time the inner loop starts**, so it begins at its first value on every outer pass.
3. **The inner loop can use the outer counter** (in its bounds or body). The outer loop **cannot** use the inner counter after the inner loop ends, because a counter declared in a `for` header exists only inside that loop.
4. **Total inner runs** are the sum of the inner passes. If every pass is the same size, multiply.
5. **`break` and `continue` act on the loop they are written directly inside.**
6. **`return` leaves every loop and the function.**
7. **Any loops can nest:** a `for` in a `for`, a `while` in a `for`, a `for` in a `while`.

### D3. The dependent-bound shapes

Four shapes of inner loop, with `i` the outer counter (1 to `n`) and `j` the inner counter. The last column counts inner body runs for `n` = 4.

| Inner loop | Pairs it visits | Inner body runs (n = 4) |
|---|---|---|
| `for (let j = 1; j <= n; j++)` | every (i, j), both orders, and i with itself | 16 |
| `for (let j = 1; j <= i; j++)` | j up to i, including j equal to i | 10 |
| `for (let j = i + 1; j <= n; j++)` | each unordered pair of different numbers once | 6 |
| `for (let j = 1; j <= n; j++)` with `if (i !== j)` | all ordered pairs of different numbers | 12 |

One character, `j = i` versus `j = i + 1`, changes the answer from 10 to 6. Decide first what you want to include (a pair with itself? both orders?), then choose the shape.

### D4. The flag pattern

```js
let found = false;
for (let i = 1; i <= 9; i++) {
  for (let j = 1; j <= 9; j++) {
    if (i * j === 24) {
      found = true;
      break; // leaves the inner loop only
    }
  }
  if (found) {
    break; // leaves the outer loop
  }
}
```

The second `break` stops the outer loop. (Writing the outer condition as `i <= 9 && !found` does the same.) A **labelled break** (`break search;` jumps out of a loop marked `search:`) also exists, but this course uses flags and `return`.

### D5. A `while` inside a `for`

Nested loops need not be the same kind. When the number of inner passes depends on a value (such as how many digits a number has), a `while` is the natural inner loop, and its counter goes inside the outer body:

```js
for (let number = 8; number <= 11; number++) {
  let remaining = number;
  let digitCount = 0;
  while (remaining > 0) {
    digitCount++;
    remaining = Math.floor(remaining / 10);
  }
  console.log(number + ' has ' + digitCount + ' digit(s)');
}
```

```output
8 has 1 digit(s)
9 has 1 digit(s)
10 has 2 digit(s)
11 has 2 digit(s)
```

`remaining` and `digitCount` are created *inside* the outer body, so each number gets fresh ones. Dividing by 10 and rounding down chops off the last digit; the loop ends when nothing is left.

## E. Code examples

Each example gives the problem, the plan, the code, a line-by-line explanation and the verified output. The same ideas, with checks, are in [examples.js](./examples.js): run it with `node examples.js`.

### Example 1: Rooms checked per floor and in total

**Problem in words.** An inspector checks 3 rooms on each of 2 floors. Print how many rooms she checked on each floor, then the total.

**Plan.** The total is about the whole job, so it lives before the outer loop; the per-floor count is reset at the start of the outer body.

```js
let totalChecked = 0;
for (let floor = 1; floor <= 2; floor++) {
  let checkedOnThisFloor = 0;
  for (let room = 1; room <= 3; room++) {
    checkedOnThisFloor++;
    totalChecked++;
  }
  console.log('Floor ' + floor + ': ' + checkedOnThisFloor + ' rooms');
}
console.log('Total: ' + totalChecked);
```

**Line by line.**

1. `let totalChecked = 0;` makes the whole-job tally, once, before any loop.
2. `for (let floor = 1; floor <= 2; floor++) {` starts the outer loop: two passes.
3. `let checkedOnThisFloor = 0;` runs at the start of **every** outer pass, so each floor gets a fresh sheet.
4. `for (let room = 1; room <= 3; room++) {` starts the inner loop: three passes per floor.
5. `checkedOnThisFloor++;` and `totalChecked++;` run on every inner pass. The first is wiped at the next floor; the second never is.
6. The first `console.log` is *after* the inner loop, so it runs once per floor; the last one prints the total once.

**Verified output.**

```output
Floor 1: 3 rooms
Floor 2: 3 rooms
Total: 6
```

### Example 2: An addition table as text

**Problem in words.** Print a table with 3 rows and 4 columns where each cell is `row + column`.

**Plan.** For each row, start an empty line, add each cell to it (a space before every cell except the first), and print the line when the row is complete.

```js
for (let row = 1; row <= 3; row++) {
  let line = '';
  for (let column = 1; column <= 4; column++) {
    if (column > 1) {
      line = line + ' ';
    }
    line = line + (row + column);
  }
  console.log(line);
}
```

**Line by line.**

1. `for (let row = 1; row <= 3; row++) {` is the outer loop: one pass per row.
2. `let line = '';` is a fresh, empty line. It is **inside** the outer body, so it is emptied on every row.
3. `for (let column = 1; column <= 4; column++) {` is the inner loop: one pass per cell.
4. `if (column > 1) { line = line + ' '; }` puts a space *between* cells, never before the first.
5. `line = line + (row + column);` adds the number. The parentheses make JavaScript add the two numbers first; without them `line + row` would join text and glue the column on after it.
6. `console.log(line);` is after the inner loop: the row is complete.

**Verified output.**

```output
2 3 4 5
3 4 5 6
4 5 6 7
```

### Example 3: Every pair of letters

**Problem in words.** Four friends are named A, B, C and D. List every pair once.

**Plan.** Walk over the positions of the string `'ABCD'`. For each `first` position, pair it only with positions **after** it (`second` starts at `first + 1`), so AB appears but BA does not.

```js
const team = 'ABCD';
let pairs = '';
let pairCount = 0;
for (let first = 0; first < team.length; first++) {
  for (let second = first + 1; second < team.length; second++) {
    if (pairCount > 0) {
      pairs = pairs + ' ';
    }
    pairs = pairs + team[first] + team[second];
    pairCount++;
  }
}
console.log(pairs);
console.log(pairCount + ' pairs');
```

**Line by line.**

1. `const team = 'ABCD';` is the text whose positions we walk (0 to 3). `pairs` and `pairCount` are whole-job variables, made before the loops.
2. The outer loop picks `first`; `first < team.length` stops after position 3.
3. The inner loop starts at `first + 1`, the dependent bound. When `first` is 3 it starts at 4, so its body never runs.
4. `if (pairCount > 0)` adds a space between pairs but not before the first.
5. `team[first] + team[second]` joins the two letters; `pairCount++;` counts the pair.

**Verified output.**

```output
AB AC AD BC BD CD
6 pairs
```

### Example 4: Stopping at the first match

**Problem in words.** Find the smallest two-digit number whose digits add up to a target. Answer `-1` if no two-digit number works.

**Plan.** Try numbers in increasing order: the tens digit (1 to 9) in the outer loop and the ones digit (0 to 9) in the inner loop. The first pair that fits is the smallest number, so return it immediately.

```js
function firstWithDigitSum(target) {
  for (let tens = 1; tens <= 9; tens++) {
    for (let ones = 0; ones <= 9; ones++) {
      if (tens + ones === target) {
        return tens * 10 + ones;
      }
    }
  }
  return -1;
}

console.log(firstWithDigitSum(15));
console.log(firstWithDigitSum(2));
console.log(firstWithDigitSum(30));
```

**Line by line.**

1. `function firstWithDigitSum(target) {` is the practice template; `target` is the wanted digit sum.
2. The outer loop tries tens digits 1 to 9 (a two-digit number cannot start with 0); the inner loop tries ones digits 0 to 9.
3. `return tens * 10 + ones;` builds the number (tens 6, ones 9 gives 60 + 9) and ends the function. No flag is needed: `return` leaves both loops.
4. `return -1;` is reached only if all 90 pairs were tried without a match.
5. The calls ask for digit sum 15 (first match 69), 2 (first match 11) and 30 (impossible: the biggest sum is 9 + 9).

**Verified output.**

```output
69
11
-1
```

## F. Manual dry runs

### Dry run 1: Rooms checked (Example 1)

`(gone)` means the counter no longer exists because its loop has ended.

| Step | What happens | `floor` | `room` | `checkedOnThisFloor` | `totalChecked` |
|---|---|---|---|---|---|
| 1 | `let totalChecked = 0;` | (none) | (none) | (none) | 0 |
| 2 | outer pass starts; the sheet is reset | 1 | (none) | 0 | 0 |
| 3 | inner body, first room | 1 | 1 | 1 | 1 |
| 4 | inner body | 1 | 2 | 2 | 2 |
| 5 | inner body | 1 | 3 | 3 | 3 |
| 6 | `4 <= 3` is false, inner loop ends; prints `Floor 1: 3 rooms` | 1 | (gone) | 3 | 3 |
| 7 | outer pass starts; the sheet is reset again | 2 | (none) | 0 | 3 |
| 8 | inner body | 2 | 1 | 1 | 4 |
| 9 | inner body | 2 | 2 | 2 | 5 |
| 10 | inner body | 2 | 3 | 3 | 6 |
| 11 | inner loop ends, prints `Floor 2: 3 rooms`; then the outer loop ends and prints `Total: 6` | (gone) | (gone) | (gone) | 6 |

See `room` start again at 1 on step 8, and `checkedOnThisFloor` drop to 0 on step 7 while `totalChecked` carries on.

### Dry run 2: Every pair of letters (Example 3)

This traces Example 3 with `team` equal to `'ABCD'` (length 4).

| Step | `first` | `second` | `second < 4`? | Pair added | `pairs` afterwards |
|---|---|---|---|---|---|
| 1 | 0 | 1 | yes | AB | `AB` |
| 2 | 0 | 2 | yes | AC | `AB AC` |
| 3 | 0 | 3 | yes | AD | `AB AC AD` |
| 4 | 0 | 4 | no: inner ends | none | `AB AC AD` |
| 5 | 1 | 2 | yes | BC | `AB AC AD BC` |
| 6 | 1 | 3 | yes | BD | `AB AC AD BC BD` |
| 7 | 1 | 4 | no: inner ends | none | same |
| 8 | 2 | 3 | yes | CD | `AB AC AD BC BD CD` |
| 9 | 2 | 4 | no: inner ends | none | same |
| 10 | 3 | 4 | no: inner body never runs | none | same |

Then `first` becomes 4, `4 < 4` is false, and the outer loop ends. The inner body ran 3, then 2, then 1, then 0 times: 6 in all, the triangular count from section C4.

### Dry run 3: A flag stops both loops

Here is the flag version of the digit-sum search, looking for a digit sum of 2:

```js
let target = 2;
let answer = -1;
let found = false;
for (let tens = 1; tens <= 9; tens++) {
  for (let ones = 0; ones <= 9; ones++) {
    if (tens + ones === target) {
      answer = tens * 10 + ones;
      found = true;
      break;
    }
  }
  if (found) {
    break;
  }
}
console.log(answer);
```

```output
11
```

| Step | What happens | `tens` | `ones` | `found` | `answer` |
|---|---|---|---|---|---|
| 1 | setup | (none) | (none) | false | -1 |
| 2 | `1 + 0 === 2`? No | 1 | 0 | false | -1 |
| 3 | `1 + 1 === 2`? Yes: record 11, `found` = true, `break` leaves the inner loop | 1 | 1 | true | 11 |
| 4 | `if (found)` is true, so `break` leaves the outer loop; prints 11 | 1 | (gone) | true | 11 |

Without the second `break`, the outer loop would go on to `tens` equal to 2, where `2 + 0 === 2` is also true, and replace the answer with 20.

## G. Common mistakes

### Mistake 1: A `while` counter that is never reset

**What you will see.** The inner loop works for the first row and then does nothing for every other row:

```js
let column = 1;
for (let row = 1; row <= 3; row++) {
  while (column <= 3) {
    console.log(row + ',' + column);
    column++;
  }
}
```

```output
1,1
1,2
1,3
```

**Why.** `column` was created once, before the outer loop. After row 1 it holds 4 and is never put back to 1, so for rows 2 and 3 the condition `4 <= 3` is false at once. A `for` header would have reset it for free; a `while` does not.

**Fix.** Move `let column = 1;` **inside** the outer loop, just before the `while`.

### Mistake 2: One name for both counters

**What you will see.** No error, but the outer counter seems to vanish:

```js
for (let i = 1; i <= 2; i++) {
  for (let i = 1; i <= 3; i++) {
    console.log('outer ' + i + ', inner ' + i);
  }
}
```

```output
outer 1, inner 1
outer 2, inner 2
outer 3, inner 3
outer 1, inner 1
outer 2, inner 2
outer 3, inner 3
```

**Why.** Each `let i` makes a new box labelled `i`. Inside the inner loop the name `i` finds the *inner* box first, so the outer `i` cannot be reached.

**Fix.** Give the two counters different names, such as `outer` and `inner`, or `row` and `column`.

### Mistake 3: A per-row total that is never reset

**What you will see.** Totals that keep growing from row to row:

```js
let rowTotal = 0;
for (let row = 1; row <= 3; row++) {
  for (let column = 1; column <= 3; column++) {
    rowTotal = rowTotal + row * column;
  }
  console.log('Row ' + row + ': ' + rowTotal);
}
```

```output
Row 1: 6
Row 2: 18
Row 3: 36
```

**Why.** The correct totals are 6, 12 and 18. `rowTotal` is about one row but was created before the outer loop, so row 2 starts from 6 (6 + 12 = 18) and row 3 from 18.

**Fix.** Declare `let rowTotal = 0;` as the first line **inside** the outer loop.

### Mistake 4: Expecting `break` to leave both loops

**What you will see.** The search "keeps going" after finding its answer:

```js
for (let first = 1; first <= 3; first++) {
  for (let second = 1; second <= 3; second++) {
    if (first * second === 2) {
      console.log('found ' + first + ' x ' + second);
      break;
    }
  }
}
```

```output
found 1 x 2
found 2 x 1
```

**Why.** The `break` ended only the inner loop (for `first` equal to 1). The outer loop moved on, and `first` equal to 2 found another pair.

**Fix.** Set a flag and `break` again after the inner loop, or put the loops in a function and `return`.

### Mistake 5: Off by one in a dependent bound

**What you will see.** A count that is too big, because every item is paired with itself:

```js
let handshakes = 0;
for (let first = 1; first <= 4; first++) {
  for (let second = first; second <= 4; second++) {
    handshakes++;
  }
}
console.log(handshakes);
```

```output
10
```

**Why.** Four people make 6 handshakes. Starting at `first` instead of `first + 1` also counts (1, 1), (2, 2), (3, 3) and (4, 4): four handshakes that cannot happen.

**Fix.** Start at `first + 1`. When a count looks wrong, trace a tiny case (3 or 4 items) in a table.

### Mistake 6: Mixing up which bound belongs to which loop

**What you will see.** The result is right for square grids and wrong for rectangles:

```js
let cells = 0;
for (let row = 1; row <= 2; row++) {
  for (let column = 1; column <= 2; column++) {
    cells++;
  }
}
console.log(cells);
```

```output
4
```

**Why.** This was meant to count a grid of 2 rows and 3 columns (6 cells), but the inner condition used the 2 (the rows) where the columns' 3 belonged. A square test would never reveal it.

**Fix.** Name your limits (`rows`, `columns`) and test with a rectangle whose sides differ.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does this print? Make a table with a row per inner pass before you decide.

```js
for (let i = 1; i <= 2; i++) {
  for (let j = 1; j <= 3; j++) {
    if (j === 2) {
      continue;
    }
    console.log(i + '-' + j);
  }
}
```

<details>
<summary>Check your answer</summary>

| `i` | `j` | `j === 2`? | Prints |
|---|---|---|---|
| 1 | 1 | no | `1-1` |
| 1 | 2 | yes, `continue` skips the rest of this inner pass | nothing |
| 1 | 3 | no | `1-3` |
| 2 | 1 | no | `2-1` |
| 2 | 2 | yes | nothing |
| 2 | 3 | no | `2-3` |

```js
for (let i = 1; i <= 2; i++) {
  for (let j = 1; j <= 3; j++) {
    if (j === 2) {
      continue;
    }
    console.log(i + '-' + j);
  }
}
```

```output
1-1
1-3
2-1
2-3
```

`continue` skips one inner pass; the outer loop is not affected.

</details>

### Guided exercise 2: Count the runs

How many times does `outerRuns++` run, and how many times `innerRuns++`? Work it out from a table of inner passes per outer pass, then check by running it.

```js
let outerRuns = 0;
let innerRuns = 0;
for (let i = 1; i <= 4; i++) {
  outerRuns++;
  for (let j = i; j <= 4; j++) {
    innerRuns++;
  }
}
console.log(outerRuns + ' ' + innerRuns);
```

<details>
<summary>Check your answer</summary>

It prints `4 10`.

| `i` | Inner loop runs from... to... | Inner passes |
|---|---|---|
| 1 | 1 to 4 | 4 |
| 2 | 2 to 4 | 3 |
| 3 | 3 to 4 | 2 |
| 4 | 4 to 4 | 1 |

The outer body runs 4 times and the inner body 4 + 3 + 2 + 1 = 10 times. Because `j` starts at `i` (not `i + 1`), each pass includes a number paired with itself.

```js
let outerRuns = 0;
let innerRuns = 0;
for (let i = 1; i <= 4; i++) {
  outerRuns++;
  for (let j = i; j <= 4; j++) {
    innerRuns++;
  }
}
console.log(outerRuns + ' ' + innerRuns);
```

```output
4 10
```

</details>

### Guided exercise 3: Fill in the template

A chessboard has `size` rows and `size` columns. A square is **light** when its row number plus its column number is even. Complete `countLightSquares` so it returns how many light squares there are. `countLightSquares(2)` must return `2`.

```js
function countLightSquares(size) {
  // TODO: loop over every row and column, count the squares where (row + column) % 2 === 0
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function countLightSquares(size) {
  let lightSquares = 0;
  for (let row = 1; row <= size; row++) {
    for (let column = 1; column <= size; column++) {
      if ((row + column) % 2 === 0) {
        lightSquares++;
      }
    }
  }
  return lightSquares;
}

assert.equal(countLightSquares(2), 2);
assert.equal(countLightSquares(8), 32);
assert.equal(countLightSquares(1), 1);
console.log('countLightSquares works');
```

```output
countLightSquares works
```

`lightSquares` is about the whole job, so it lives before the loops. For size 2 the squares (1,1) and (2,2) have even sums. If a check printed `undefined !== 2`, look for a missing `return`.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They start with counting how often the inner body runs, move through tables, pairs and dependent bounds, then leaving loops early and walking over string positions, and finish with small search problems.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. Draw a trace table whenever a loop has a dependent bound or a `break` (**21 to 30**). Plan **31 to 50** on paper first, and try each without hints. Test with `assert.equal`, and open a solution only after a passing version or an honest attempt.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can say how many times the inner body runs for loops of `rows` and `columns` passes, and why.
- [ ] I can trace two nested loops in a table with one column per counter.
- [ ] I can build a text table with a fresh line for each row and the right separators.
- [ ] I can choose between `j = 1`, `j = i`, `j = i + 1` and `i !== j`, and say how many pairs each visits.
- [ ] I can decide whether a variable goes before the outer loop or inside the outer body.
- [ ] I can explain what `break` and `continue` do in a nested loop, and leave both loops with a flag or `return`.
- [ ] I can compare every pair of positions in a string without visiting a pair twice.
- [ ] I can nest three loops and count how often the innermost body runs.
- [ ] I can put a `while` loop inside a `for` loop and declare its counter in the right place.

## K. Revision

### Recap

A **nested loop** is a loop inside another loop's body. The inner loop runs completely for every pass of the outer loop, so the inner body runs *outer passes times inner passes*, or a sum when the inner loop has a **dependent bound**. Anything about one outer pass (a row's total, a line of text, a found-it flag, a `while` counter) is created or reset inside the outer body, before the inner loop. `break` and `continue` affect only their own loop; a flag or `return` leaves everything. Each extra level multiplies the work.

### Rules to remember

- The inner loop runs from start to end on every outer pass. The inner counter changes fastest.
- Equal passes: multiply. Dependent bound: add up the passes.
- `second = first + 1` visits each pair once; `second = first` includes a pair with itself; `if (i !== j)` visits both orders.
- Whole-job variables go before the loops. One-pass variables go inside the outer body, before the inner loop.
- Use different names for the counters, and test with a rectangle, not just a square.
- `break` and `continue` act on one loop. Leave both with a flag or `return`.

### Self-test

**1.** An outer loop runs 6 times and the inner loop 7 times on every pass. How often does the inner body run?

<details>
<summary>Answer</summary>

42. Every pass is the same size, so multiply: 6 * 7.

</details>

**2.** How many times does `count++` run?

```js
let count = 0;
for (let i = 1; i <= 4; i++) {
  for (let j = i + 1; j <= 4; j++) {
    count++;
  }
}
```

<details>
<summary>Answer</summary>

6. The inner loop runs 3, 2, 1 and 0 times for `i` equal to 1, 2, 3 and 4. Add them up: 3 + 2 + 1 + 0 = 6.

</details>

**3.** A `break` sits in the inner loop of two nested loops. Which loop(s) does it stop?

<details>
<summary>Answer</summary>

Only the inner loop, and only for the current outer pass. The outer loop goes on and starts the inner loop again. To stop both, set a flag and break again after the inner loop, or `return` from the function.

</details>

**4.** You print the total of each row's cells. Where does `let rowTotal = 0;` go, and what if it goes before the outer loop?

<details>
<summary>Answer</summary>

Inside the outer body, before the inner loop, so each row starts from 0. Before the outer loop, the total carries over: each later row also includes all earlier rows' cells.

</details>

**5.** Three nested loops each run 10 times. How often does the innermost body run, and what changes if the middle loop starts at the outer counter?

<details>
<summary>Answer</summary>

10 * 10 * 10 = 1,000 times. If the middle loop starts at the outer counter, its pass count falls as the outer counter grows (10, 9, 8, ...), so you add up the passes instead of multiplying.

</details>

**Previous:** [Loops: for, while, do...while, break and continue](../07-loops/lesson.md) · **Next:** [Functions: Parameters, Arguments and Return Values](../09-functions/lesson.md)
