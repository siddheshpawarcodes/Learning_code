# Problem Statements, Pseudocode and Dry Runs

> **Phase 2 · Topic 1 of 9 · Level 1 · Estimated time: 9 hours**
> **Prerequisites:** [Error Handling and Debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md) (and everything before it in Phase 1)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

You now know the tools: variables, conditions, loops, functions, arrays and objects. Yet many beginners still stare at a new problem and cannot start. The missing skill is not more syntax. It is the **routine** from [Phase 0](../../00-getting-started/03-debugging-and-problem-solving-habits.md): read the problem carefully, solve a small case by hand, write the steps in plain English, and only then write code. This topic makes that routine a habit, with three tools:

- **pseudocode**: the steps of a solution in plain, structured English;
- **text flowcharts**: the same steps drawn as boxes and arrows;
- **trace tables** (also called **dry runs**): a hand-written record of what every variable holds at every step.

You will use them everywhere:

- **In real programs.** Every feature starts as a written request ("free shipping over 50 dollars"). Many bugs are misreadings of that request: does "over 50" include 50?
- **In interviews.** Interviewers watch you restate the problem, try an example and talk through the steps. "Walk me through your code on this input" is a dry run.
- **In DSA.** Searching, sorting, linked lists and recursion are all explained as pseudocode and then traced on a small input. You will read those traces and write your own.
- **In debugging.** The fastest way to find a bug is to trace by hand and find the first row of the table that disagrees with the program.

```text
words --> restate --> solve by hand --> pseudocode --> JavaScript --> trace and test
(the problem) (4 boxes)  (small example)   (the steps)    (one step at a time)
```

## B. Prerequisites

- Variables and assignment, where `score = score + 1;` works out the right side first ([Values and Variables](../../01-javascript-fundamentals/01-values-and-variables/lesson.md)).
- `if` / `else if` / `else` ([Conditionals](../../01-javascript-fundamentals/06-conditionals/lesson.md)); `for`, `while`, `do...while`, `break`, `continue` ([Loops](../../01-javascript-fundamentals/07-loops/lesson.md)) and [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md).
- Functions with parameters and `return` ([Functions](../../01-javascript-fundamentals/09-functions/lesson.md)).
- Arrays, `push` and `for...of` ([Arrays](../../01-javascript-fundamentals/11-arrays-basics/lesson.md)); simple objects ([Objects](../../01-javascript-fundamentals/12-objects-basics/lesson.md)).
- Reading an error message and checking a result with `assert` ([Error Handling and Debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md)).
- The nine-step routine in [Phase 0, section 6](../../00-getting-started/03-debugging-and-problem-solving-habits.md).

## C. Explanation from zero

### C1. The nine steps, and where this lesson teaches each

| Step | Question | Taught in |
|---|---|---|
| 1 | What exactly is the problem asking? | C2 |
| 2 | What information is given? | C2 |
| 3 | What output is expected? | C2 |
| 4 | What rules or limits apply? | C2 |
| 5 | How would I solve it by hand? | C3, C4 |
| 6 | What are the steps? (pseudocode) | C5, C6 |
| 7 | How do I turn each step into JavaScript? | D1 |
| 8 | How do I test it? | C7, C8 |
| 9 | Can it be improved? | C8 |

Think of building a bookshelf: you read the instruction sheet and count the screws (steps 1 to 4), try one joint on spare wood (step 5), plan the order (step 6), and only then pick up the drill (step 7). Afterwards you check that it stands level (steps 8 and 9). Example 1 walks through all nine steps.

### C2. Reading a problem: given, expected, rules, constraints

A good waiter repeats your order back: "One soup, no onions, and a tea?" That is **restating**: saying the request again, in your own words, in a form you can check. For a programming problem, restate it as four boxes:

| Box | Question it answers |
|---|---|
| **Given** | What does the function receive? |
| **Expected** | What must come back (or be printed), in exactly what form? |
| **Rules** | How does the answer depend on the input? Every condition and exception. |
| **Constraints** | What may we assume about the inputs (ranges, never empty)? |

Problem: *"A school gives a pass to students who score 50 or more points out of 100. Write a function that tells whether a score is a pass."*

```text
Given:        score, a whole number of points
Expected:     true for a pass, false otherwise (a boolean, not the word "pass")
Rules:        50 or more is a pass ("or more" includes 50 itself)
Constraints:  0 <= score <= 100
Examples:     score 50 -> true,  score 49 -> false
```

The wording decided the rule, and restating forced us to notice. Some phrases hide a comparison:

| Words in the problem | Does 50 count? | JavaScript |
|---|---|---|
| at least, 50 or more, no fewer than | yes | `>= 50` |
| more than, over, above | **no** | `> 50` |
| at most, 50 or fewer, no more than | yes | `<= 50` |
| fewer than, under, below | **no** | `< 50` |
| exactly | only 50 | `=== 50` |
| "between 10 and 20" | unclear: ask, or let the examples decide | |

**Examples are part of the problem.** If the wording is unclear, `score 50 -> true` settles it. If wording and examples disagree, ask which is wrong; never guess silently. Then ask the boundary questions: what if the input is zero, empty, the smallest or the largest allowed value? Put each answer in a box before any code exists.

### C3. Solving it by hand

You cannot write down the steps of something you have not done. To teach a friend to sort laundry, you first sort a few socks and notice what you do. So take a **small example** and do the task on paper.

Problem: *you save 5 dollars in week 1, and every later week 2 dollars more than the week before. In which week does your total first reach 40 dollars?*

```text
week 1: save 5,  total 5
week 2: save 7,  total 12
week 3: save 9,  total 21
week 4: save 11, total 32
week 5: save 13, total 45   <- at least 40, so the answer is week 5
```

Now study what you did. Three things had to be **remembered** from week to week: the week number, this week's saving and the running total. Those become variables. The **repeated move** was: next week, add the saving to the total, write the row, raise the saving by 2. The **stopping rule** was: stop once the total reaches the goal. Pick the smallest example that shows the rule (a goal of 40, not 1,000,000), then a second tiny one at an edge, such as a goal already reached.

### C4. Breaking a problem into smaller problems

Cooking dinner is not one task; it is rice, curry and salad, each with a few steps you can taste separately. Splitting a problem into named pieces is called **decomposition**. Each piece becomes a function with one job you can say as a verb phrase ("work out the average", "choose the letter grade"). Write the **big picture first**, as steps that call pieces you have not written yet, then **test each piece alone**, so that you can tell which one is at fault. A step you cannot yet turn into code is a smaller problem: run the whole routine on it. Example 4 shows this.

### C5. Pseudocode

**Pseudocode** ("false code") is the steps of a solution in plain English, laid out like code but meant for **people**. Think of directions to a friend: "walk to the corner, turn left at the bakery". You do not describe how to lift a foot. A computer cannot run pseudocode, so it cannot have a syntax error, and you can think about the **steps** without fighting the language. The same plan three ways:

```text
Plain sentence:  Add up the prices; if the total is over 100, take 10 off.

Pseudocode:      SET total TO 0
                 FOR EACH price IN prices
                     SET total TO total + price
                 IF total > 100
                     SET total TO total - 10
                 RETURN total
```

and then the JavaScript (step 7), line for line:

```js
function finalTotal(prices) {
  let total = 0;
  for (const price of prices) {
    total = total + price;
  }
  if (total > 100) {
    total = total - 10;
  }
  return total;
}
```

Good pseudocode is **precise enough** that two people would write the same program from it, and **loose enough** that no bracket matters. It uses the same few keywords every time (table D1), names every variable, and shows what belongs inside a loop or an `IF` by **indentation**. A vague step such as "process the prices" is not pseudocode yet; it is a smaller problem waiting to be split.

### C6. Text flowcharts

A **flowchart** draws the plan as boxes joined by arrows, like a subway map: put a finger on the start and follow the arrows. In text we draw three kinds of box:

```text
( START )   rounded: where the plan starts and ends
[ step ]    rectangle: do something (set, calculate, show, return); one arrow leaves
< test? >   diamond: ask a yes/no question; exactly TWO arrows leave, labelled yes and no
```

A diamond is an `if`, or the condition of a `while`. A **loop** is an arrow that goes **back** to an earlier box. The savings plan from C3:

```text
        ( START )
            |
            v
 [ week = 0, saving = 5, total = 0 ]
            |
            v
   +-->< total < goal ? >--no--> [ RETURN rows ] --> ( END )
   |        | yes
   |        v
   |  [ week = week + 1 ]
   |        |
   |        v
   |  [ total = total + saving ]
   |        |
   |        v
   |  [ RECORD [week, saving, total] ]
   |        |
   |        v
   |  [ saving = saving + 2 ]
   |        |
   +--------+
```

Follow it with a finger. The question is asked first, and again each time the back arrow returns. While the answer is yes, the four boxes run; when it is no, the plan leaves. That is a `while (total < goal)` loop. Flowcharts help most when a plan has many branches or an exit in the middle of a loop.

### C7. Dry runs and trace tables

Computers forget: after a line runs, the old value is gone. A **dry run** (or **trace**) runs the program by hand, one step at a time, writing down what every variable holds. The writing matters. When you only "run it in your head", you tend to see the program doing what you meant; the paper shows what the code says.

A **trace table** has one **column per variable** (plus the step number, and often the test that was asked) and one **row per step**. The rules:

1. One column for every variable that changes, and one for each test you want to see.
2. Fill in the **starting values** first.
3. Go through the code **one line at a time**, writing values **after** each line, copied from your table, not from memory.
4. For a loop, write **one row per trip**. For a `while`, also write **the check that fails**: it is what ends the loop.
5. For an `if`, write which **branch** ran.
6. Read the answer off the last row.

The savings loop for goal 40, with the check made before each trip:

| Check | `total` before | `total < 40`? | `week` after | `saving` used | `total` after |
|---|---|---|---|---|---|
| 1 | 0 | yes | 1 | 5 | 5 |
| 2 | 5 | yes | 2 | 7 | 12 |
| 3 | 12 | yes | 3 | 9 | 21 |
| 4 | 21 | yes | 4 | 11 | 32 |
| 5 | 32 | yes | 5 | 13 | 45 |
| 6 | 45 | **no** | 5 | | 45 |

Row 6 is the check that ended the loop; the answer is the `week` in row 5. A table is also data: in the practice problems your functions **return** trace tables as arrays of rows, such as `[[1, 5, 5], [2, 7, 12]]`, so a test can compare them with the table you drew.

### C8. Checking and improving

Steps 8 and 9 are two jobs, in a strict order. **Test first.** The by-hand answers from step 5 are your first tests: you already know that a goal of 40 gives week 5. Add the edge examples (goal 0, one item, the exact boundary), then run. If the program disagrees, do not change code at random. Print the same columns as your trace table and compare **row by row**; the **first row that differs** is where the code and your plan part ways (Dry run 2). **Then improve.** Only a correct program deserves tuning: fewer steps, clearer names, less repeated work. A trace table also shows waste: if the same calculation appears in every row, it can be done once. Problems 33 and 34 practise this.

## D. Syntax and rules

### D1. The course pseudocode, and its JavaScript

Pseudocode has no official grammar. These are the keywords this course uses, so every problem reads the same way.

| Pseudocode | Meaning | JavaScript |
|---|---|---|
| `SET total TO 0` | make a box, or put a new value in it | `let total = 0;` the first time, `total = 0;` after |
| `SHOW value` | print it | `console.log(value);` |
| `RETURN value` | hand the answer back and end | `return value;` |
| `RECORD [a, b]` | add one row to the trace table | `rows.push([a, b]);` |
| `IF` / `ELSE IF` / `ELSE` | choose one branch; the first true test wins | `if` / `else if` / `else` |
| `FOR i FROM a TO b` | `i` is a, a+1, ..., **b** (both ends included) | `for (let i = a; i <= b; i++)` |
| `REPEAT n TIMES` | do the indented lines n times | `for (let trip = 1; trip <= n; trip++)` |
| `WHILE test` | check **first**; repeat while the test is true | `while (test)` |
| `REPEAT ... UNTIL test` | run the lines **first**, then check; stop when the test is true | `do { ... } while (!(test));` |
| `FOR EACH item IN list` | visit every item in order | `for (const item of list)` |
| `STOP THE LOOP` / `SKIP TO THE NEXT TRIP` | leave the loop / jump to the next trip | `break;` / `continue;` |
| indentation | indented lines belong to the line above | `{ ... }` |

Two traps. `FOR i FROM 1 TO n` includes `n`, so the JavaScript uses `<=`. And `REPEAT ... UNTIL` stops when its test becomes **true**, the reverse of `do...while`, which continues while its test is true.

### D2. Rules for writing pseudocode

1. **One action per line**, written as a command: `SET`, `SHOW`, `RETURN`.
2. **Name every box** when first used, and keep the name the same everywhere.
3. **Say what changes**: `SET total TO total + price`, not "update the total".
4. **Indent** whatever belongs inside an `IF`, a loop or a function.
5. **No language details**: no semicolons, `let` or `===`. Write `IF score >= 50`, not `if (score >= 50) {`.
6. **No vague verbs** ("handle", "process"). If you cannot say it precisely, split it into smaller steps.

For flowcharts: one `( START )`, every `[ step ]` has one arrow out, every `< test? >` has two (yes and no), and every arrow goes somewhere. The order of the boxes along a path is the order of the code.

### D3. Trace tables as data

A table is an array of rows, and each row is an array of values. A function builds it with `push` and returns it:

```js
function traceCountdown(start) {
  const rows = [];
  let number = start;
  while (number > 0) {
    rows.push([number, number * number]);
    number = number - 1;
  }
  return rows;
}
```

Two arrays are never `===` equal unless they are the very same array, so tests use `assert.deepEqual(actual, expected)`, which compares element by element: `assert.deepEqual(traceCountdown(2), [[2, 4], [1, 1]]);` passes, while `assert.equal` on the same call would fail. Each `RECORD` in a problem's pseudocode is one `rows.push([...])`.

## E. Code examples

Each example gives the problem, the plan, the code with its verified output, and a line-by-line explanation. The same ideas, with checks, are in [examples.js](./examples.js): run it with `node examples.js`.

### Example 1: A taxi fare, with all nine steps

**Problem in words.** A taxi charges 3 dollars plus 2 dollars per kilometre, and every ride costs at least 8 dollars. Write `taxiFare(km)`.

**Plan (steps 1 to 6).**

1. *Asking:* work out the price of one ride.
2. *Given:* `km`, a whole number of kilometres.
3. *Expected:* the fare in dollars, a number.
4. *Rules:* 3 + 2 per km, but at least 8. *Constraints:* `0 <= km <= 200`.
5. *By hand:* 1 km is 3 + 2 = 5, raised to 8. 3 km is 9. 10 km is 23. 0 km is 3, raised to 8.
6. *Steps:*

```text
FUNCTION taxiFare(km)
    SET fare TO 3 + 2 * km
    IF fare < 8
        SET fare TO 8
    RETURN fare
```

**Steps 7 and 8, code and tests.**

```js
function taxiFare(km) {
  let fare = 3 + 2 * km;
  if (fare < 8) {
    fare = 8;
  }
  return fare;
}

console.log('1 km:', taxiFare(1), '| 3 km:', taxiFare(3), '| 10 km:', taxiFare(10));
```

```output
1 km: 8 | 3 km: 9 | 10 km: 23
```

**Line by line.**

1. `let fare = 3 + 2 * km;` is `SET fare TO 3 + 2 * km`. It is `let` because the box may change later.
2. `if (fare < 8) {` is `IF fare < 8`. It is `<` because "below 8" does not include 8.
3. `fare = 8;` is the indented `SET`, with no `let` because the box already exists.
4. `return fare;` sits after the `if`, so it runs for every ride.
5. The printed 8, 9 and 23 equal the by-hand answers from step 5.

**Step 9.** The code is already short. All the thinking happened in steps 1 to 6; the code was a translation.

### Example 2: A loop that returns its own trace table

**Problem in words.** The savings problem from C3: return the trace table (week, saving, total) up to the week the total reaches `goal`.

**Plan.** The pseudocode is the flowchart from C6:

```text
SET week TO 0
SET saving TO 5
SET total TO 0
WHILE total < goal
    SET week TO week + 1
    SET total TO total + saving
    RECORD [week, saving, total]
    SET saving TO saving + 2
RETURN rows
```

```js
function savingsTrace(goal) {
  const rows = [];
  let week = 0;
  let saving = 5;
  let total = 0;
  while (total < goal) {
    week = week + 1;
    total = total + saving;
    rows.push([week, saving, total]);
    saving = saving + 2;
  }
  return rows;
}

for (const row of savingsTrace(40)) {
  console.log(row.join(' | '));
}
console.log('rows for goal 0:', savingsTrace(0).length);
```

```output
1 | 5 | 5
2 | 7 | 12
3 | 9 | 21
4 | 11 | 32
5 | 13 | 45
rows for goal 0: 0
```

**Line by line.**

1. `const rows = [];` is the empty table. It is `const` because we only add rows, never replace the array.
2. The three `let` lines are the three things C3 said must be remembered, with their starting values.
3. `while (total < goal) {` is the diamond: the loop runs while the answer is yes.
4. `rows.push([week, saving, total]);` is `RECORD`. It comes **before** `saving` grows, so the row shows the saving used this week.
5. `saving = saving + 2;` is the last box, so the next trip starts with the bigger saving.
6. The rows equal the table from C3. With `goal` 0 the first check fails: zero trips, zero rows.

### Example 3: A flowchart whose exit is in the middle

**Problem in words.** A hiker climbs `climbPerDay` metres each day and slides back `slidePerNight` metres each night, **except** that on the day the top is reached the hiker stops. How many days to reach a hill of `hillHeight` metres? *Constraints:* `hillHeight >= 1` and `climbPerDay > slidePerNight` (otherwise the hiker may never get higher).

**Plan.** The exit is in the middle of the loop, so a flowchart shows it better than words:

```text
          ( START )
              |
              v
   [ height = 0, days = 0 ]
              |
              v
   +--> [ days = days + 1 ]
   |          |
   |          v
   |   [ height = height + climbPerDay ]
   |          |
   |          v
   |   < height >= hillHeight ? >--yes--> [ RETURN days ] --> ( END )
   |          | no
   |          v
   |   [ height = height - slidePerNight ]
   |          |
   +----------+
```

The question is not at the top of the loop, so a plain `while (height < hillHeight)` would be wrong: it would slide the hiker back on the final day too. Here a yes/no variable, called a **flag**, lets the middle test end the loop:

```js
function daysToTop(hillHeight, climbPerDay, slidePerNight) {
  let height = 0;
  let days = 0;
  let atTop = false;
  while (atTop === false) {
    days = days + 1;
    height = height + climbPerDay;
    if (height >= hillHeight) {
      atTop = true;
    } else {
      height = height - slidePerNight;
    }
  }
  return days;
}

console.log('10 m hill, 4 up, 1 back:', daysToTop(10, 4, 1));
console.log('3 m hill:', daysToTop(3, 4, 1));
```

```output
10 m hill, 4 up, 1 back: 3
3 m hill: 1
```

**Line by line.**

1. `let atTop = false;` is a flag meaning "not at the top yet"; the loop continues while it is `false`.
2. `days = days + 1;` and `height = height + climbPerDay;` are the first two boxes, in the flowchart's order.
3. `if (height >= hillHeight) {` is the diamond. `>=` because standing exactly on the top counts ("at least").
4. `atTop = true;` is the `yes` arrow: we leave before the slide. The `else` is the `no` arrow: slide, then the back arrow starts the next day.
5. For a 10 m hill: day 1 reaches 4 and slides to 3, day 2 reaches 7 and slides to 6, day 3 reaches 10. The answer is 3, where "net 3 metres a day" would wrongly suggest 4.

### Example 4: Decomposition into small functions

**Problem in words.** Build a report line such as `Maya: B (84.5)` from a name and a list of scores. The letter is A for an average of 90 or more, B for 80 or more, C for 70 or more, otherwise D.

**Plan.** The big picture first; its two middle steps are pieces not yet written:

```text
FUNCTION reportLine(name, scores)
    SET average TO averageOf(scores)
    SET letter TO letterFor(average)
    RETURN name, ": ", letter, " (", average to one decimal place, ")"
```

```js
function averageOf(scores) {
  let total = 0;
  for (const score of scores) {
    total = total + score;
  }
  return total / scores.length;
}

function letterFor(average) {
  if (average >= 90) {
    return 'A';
  }
  if (average >= 80) {
    return 'B';
  }
  if (average >= 70) {
    return 'C';
  }
  return 'D';
}

function reportLine(name, scores) {
  const average = averageOf(scores);
  const letter = letterFor(average);
  return name + ': ' + letter + ' (' + average.toFixed(1) + ')';
}

console.log(reportLine('Maya', [90, 78, 85, 85]));
console.log(reportLine('Leo', [60, 71]));
```

```output
Maya: B (84.5)
Leo: D (65.5)
```

**Line by line.**

1. `averageOf` has one job: add the scores with a loop and divide by how many there are.
2. `letterFor` has one job. Each `return` ends the function, so the tests run top to bottom and the first true one wins, like `IF` / `ELSE IF`.
3. `reportLine` reads like its pseudocode; `average.toFixed(1)` gives one decimal place.
4. Maya: 338 / 4 = 84.5, at least 80 but under 90, so `B`. Leo: 131 / 2 = 65.5, under 70, so `D`.

## F. Manual dry runs

### Dry run 1: A branch inside a loop

This traces `daysToTop(10, 4, 1)` from Example 3. A dry run records the value **after** each line runs, and the `if` records which branch ran.

| Trip | `days` | `height` after climbing | `height >= 10`? | Branch | `height` after the branch |
|---|---|---|---|---|---|
| start | 0 | 0 | | | 0 |
| 1 | 1 | 4 | no | `else` | 3 |
| 2 | 2 | 7 | no | `else` | 6 |
| 3 | 3 | 10 | **yes** | `atTop = true` | 10 |
| check | | | | `atTop === false`? no | |

The loop ends and `return days` hands back 3. The line `height = height - slidePerNight` ran twice, not three times, which is why the branch column matters.

### Dry run 2: Comparing a hand table with a buggy program

A ticket costs 10 dollars on day 1, rises 10 dollars a day, and must never go above 35. A program printed `10, 20, 30, 40, 45`. The hand table (first the rise, then the cap) and the program's output, row by row:

| Day | Hand: after the rise | Hand: after the cap | Program printed |
|---|---|---|---|
| 1 | 10 | 10 | 10 |
| 2 | 20 | 20 | 20 |
| 3 | 30 | 30 | 30 |
| 4 | 40 | **35** | **40** |
| 5 | 45 | 35 | 45 |

The first three rows agree, so the first three trips are right. Row 4 is the first to differ. The program tested `price > 35` while the price was still 30, so the cap did nothing, and the rise to 40 came afterwards: the cap must come **after** the rise. We found the bug by reading one row, not the whole program. [examples.js](./examples.js) contains the buggy program and a short loop that finds the first differing row automatically.

## G. Common mistakes

### Mistake 1: Coding before restating

**What you will see:** your function passes your own tests but fails a boundary example from the problem, for instance `qualifies(200)` returns `true` where the example says `false`.

**Why it happens:** the wording was read once and the boundary guessed. "Orders from 100 up to 200" may or may not include 200; only the examples can say.

**How to fix it:** write the four boxes before the first line of code, put the boundary examples in the Rules box, and test them first.

### Mistake 2: Pseudocode that is too vague

**What you will see:** you write a plan, start coding, and reach a step you cannot translate.

```text
SET result TO process the scores
RETURN result
```

**Why it happens:** "process" hides the real work, so the plan carries no information.

**How to fix it:** split the step into commands that each name a variable and say what changes (D2, rules 3 and 6):

```text
SET total TO 0
FOR EACH score IN scores
    SET total TO total + score
SET result TO total / (number of scores)
```

### Mistake 3: Tracing what you meant, not what the code says

**What you will see:** your table gives the right answer, but the program prints a different one.

**Why it happens:** you read the code and "saw" your intention; the eye skips the `<` that should be `<=`.

**How to fix it:** cover the code with a card so only the current line shows. Write the new value in the table **before** reading the next line, and copy old values from the table, not from memory.

### Mistake 4: Leaving out the first or the last row

**What you will see:** your table cannot explain why a loop ran zero times, or why it ended when it did.

**Why it happens:** the starting values and the failing check do not feel like steps, but they begin and end the loop.

**How to fix it:** write the **start row** first and, for a `while`, the **last, false check**. If the first check is false, the table is a start row and a false check: zero trips.

### Mistake 5: Updating boxes in the wrong order

**What you will see:** every value in a trace is slightly off from the first trip on.

```text
SET position TO position + speed
SET speed TO speed - 1
```

Written the other way round, the position would use the already reduced speed.

**Why it happens:** two boxes depend on each other, so the order of the lines is part of the meaning.

**How to fix it:** trace **one line per row**, using only what the previous line left behind. To change the order, change the pseudocode first, then the code.

## H. Guided exercises

### Guided exercise 1: Restate the problem

*"A video game gives a bonus life for every full 1000 points. Write a function that says how many bonus lives a score has earned."* Fill in the four boxes and list boundary examples.

<details>
<summary>Check your answer</summary>

```text
Given:        points, a whole number
Expected:     the number of bonus lives, a whole number
Rules:        one life for each FULL 1000 points
Constraints:  points >= 0
Examples:     999 -> 0, 1000 -> 1, 2500 -> 2, 0 -> 0
```

The word "full" is the rule that matters: 2500 has two full thousands and a half left over, which earns nothing extra. The examples 999 and 1000 test that boundary.

</details>

### Guided exercise 2: Complete the trace table

Trace this pseudocode with one row per check. Use the columns `x` before the check, the test, `x` after and `count` after.

```text
SET x TO 2
SET count TO 0
WHILE x < 50
    SET x TO x * 3
    SET count TO count + 1
RETURN count
```

<details>
<summary>Check your answer</summary>

| Check | `x` before | `x < 50`? | `x` after | `count` after |
|---|---|---|---|---|
| 1 | 2 | yes | 6 | 1 |
| 2 | 6 | yes | 18 | 2 |
| 3 | 18 | yes | 54 | 3 |
| 4 | 54 | no | 54 | 3 |

It returns 3. The last check fails because 54 is not below 50, even though 18 was.

</details>

### Guided exercise 3: Find the first wrong row

A friend traced this pseudocode and wrote one row per trip: `45`, `17.5`, `8.75`, `4.375`. Which row is the first wrong one, and what did the friend forget?

```text
SET n TO 100
REPEAT 4 TIMES
    SET n TO n / 2 - 5
```

<details>
<summary>Check your answer</summary>

Trip 1 is `100 / 2 - 5 = 45` (right). Trip 2 is `45 / 2 - 5 = 17.5` (right). Trip 3 is `17.5 / 2 - 5 = 3.75`, but the friend wrote `8.75`, which is `17.5 / 2` with the `- 5` left out. **Row 3 is the first wrong row.** Row 4 is also wrong, but only because it was built from row 3. The correct fourth row is `3.75 / 2 - 5 = -3.125`.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with translating a few lines of pseudocode and filling in small trace tables, and grow into simulations, flowcharts and a tiny machine that runs its own programs. Each has three hints and a full solution with a trace.

Suggested pacing: do **Problems 01 to 10** in one sitting, then re-read section G and do **11 to 20**. In **21 to 30** draw each trace table on paper first. Write the four boxes for every problem in **31 to 50** before you type. When your solution fails a test, find the first row where your trace and your program differ.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can restate a problem as given, expected, rules and constraints, and list its boundary examples.
- [ ] I can say what "at least", "more than", "at most" and "fewer than" mean as comparisons.
- [ ] I can solve a small example by hand and say which values I had to remember and which move repeated.
- [ ] I can write pseudocode with `SET`, `IF`, `WHILE`, `FOR`, `RETURN` and indentation, with no vague steps.
- [ ] I can translate pseudocode into JavaScript line by line, including `FOR i FROM a TO b` with `<=`.
- [ ] I can draw a text flowchart with a decision and a loop-back arrow, and turn it into code.
- [ ] I can fill in a trace table for a loop (one row per trip, plus the failing check for a `while`) and record which branch of an `if` ran.
- [ ] I can return a trace table as an array of rows and test it with `assert.deepEqual`.
- [ ] I can compare my hand table with a program's output and name the first row that differs.
- [ ] I can split a problem into small named functions and test each one alone.

## K. Revision

### Recap

Before you code, **restate** the problem as given, expected, rules and constraints, and let the examples settle unclear wording. **Solve a small example by hand** to find what must be remembered and what repeats. Split a big problem into small named pieces. Write the steps as **pseudocode** (or draw a **text flowchart**) and translate one line at a time. Check the code with a **trace table**: one row per step, one column per variable, the start row first, and for a `while` the failing check last. When the program and your table disagree, the **first differing row** shows where to look. Improve only after the program is correct.

### Rules to remember

- Restate first: given, expected, rules, constraints. Examples beat wording.
- "At least" is `>=`, "more than" is `>`, "at most" is `<=`, "fewer than" is `<`.
- Solve a small example by hand before writing any steps.
- One action per line, every variable named, indentation for what is inside.
- `FOR i FROM a TO b` includes `b`: write `<=`.
- A flowchart decision has exactly two exits; a loop is an arrow going back.
- A trace table: start row first, one row per step, the failing check last, values copied from the table.
- The first row that differs between two tables is where the bug is.
- Test, then improve. Never tune code that gives wrong answers.

### Self-test

**1.** Name the four boxes of a restatement and what each answers.

<details>
<summary>Answer</summary>

**Given**: what the function receives. **Expected**: what must come back, and in what form. **Rules**: how the answer depends on the input, including every exception. **Constraints**: what we may assume about the inputs.

</details>

**2.** A rule says "orders of at least 50 dollars ship free". Write the condition. Does an order of exactly 50 ship free?

<details>
<summary>Answer</summary>

`orderTotal >= 50`. Yes, exactly 50 ships free, because "at least 50" includes 50. "More than 50" would be `> 50` and would exclude it.

</details>

**3.** In the trace of a `while` loop, why does the table end with a row where the test is false?

<details>
<summary>Answer</summary>

The loop ends only because a check fails, so that check is the last thing that happens. Writing it shows why the loop stopped. If the first check fails, the table is just the start row and that false check: zero trips.

</details>

**4.** Which flowchart shape asks a question, how many arrows leave it, and what does an arrow that goes back to an earlier box mean?

<details>
<summary>Answer</summary>

The diamond asks the question. Exactly two arrows leave it, labelled yes and no. An arrow back to an earlier box is a loop: the boxes between the target and the arrow repeat.

</details>

**5.** Your hand table says the answer is 12 but the program returns 14. What do you do first?

<details>
<summary>Answer</summary>

Do not change code yet. Print the program's values in the same columns as your table, compare row by row, and find the **first row that differs**. The bug is at or just before it. Also check that your hand table followed what the code says, not what you meant.

</details>

**Previous:** [Error Handling and Debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md) · **Next:** [Counters, Accumulators, Flags and State Variables](../02-counters-accumulators-flags/lesson.md)
