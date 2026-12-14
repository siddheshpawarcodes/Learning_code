# Input and Output

> **Phase 1 · Topic 13 of 14 · Level 1 · Estimated time: 8 hours**
> **Prerequisites:** [Objects and Object Properties](../12-objects-basics/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Every program has a front door and a back door. Information comes **in**, the program works on it, and the result goes **out**. Until now your functions got their inputs from lines you typed into the file and showed results with `console.log`. Real programs take input from outside (a keyboard, another program, words typed after the program's name) and must produce text that a person or another program can read.

Here is the whole idea in one picture. A tiny program that adds the numbers it is given:

```text
$ echo "3 4 5" | node sum.js
12
```

Where this skill shows up:

- **Real programs.** Command-line tools such as `git commit -m "fix"` read instructions from the words after the program name. Logs, reports and invoices are data turned into aligned text.
- **Coding challenges and interviews.** Sites such as HackerRank, Codeforces and Advent of Code feed your code text like `5` then `3 1 4 1 5` and compare what you print **character by character**. A correct algorithm fails if it prints one extra space or reads `'5'` as text. "Parse this log file" is a common interview opener.
- **Data structures and algorithms (DSA).** Every later algorithm is a function. Parsing turns raw text into the arrays and objects an algorithm needs; formatting turns its answer back into exact text.
- **Debugging and testing.** Printing is the oldest debugging tool. `console.error` keeps debug messages out of the results, and `console.table` shows records at a glance. This course tests code by calling functions with strings, so the habit you learn here makes any input/output program testable.

## B. Prerequisites

- Template literals, `padStart`, `padEnd`, `repeat` and `trim` ([Strings and Template Literals](../05-strings-and-template-literals/lesson.md)).
- `Number(...)` and `Number.isNaN(...)` for turning text into numbers ([Type Conversion and Coercion](../03-type-conversion-and-coercion/lesson.md)).
- `for` loops and `continue` ([Loops](../07-loops/lesson.md)).
- Functions, and the difference between `return` and `console.log` ([Functions](../09-functions/lesson.md)); arrow functions ([Scope and Arrow Functions](../10-scope-and-arrow-functions/lesson.md)).
- Arrays with `push`, `join` and `split` ([Arrays and Array Operations](../11-arrays-basics/lesson.md)).
- Objects, dot access and `JSON.stringify` ([Objects and Object Properties](../12-objects-basics/lesson.md)).

## C. Explanation from zero

### C1. Two doors, three pipes

Picture a bakery. A customer hands over an **order slip** (input), the baker works in the back, and bread comes out on the **counter** (output). If the oven breaks, the baker phones the **manager** instead of announcing it to the customers: problems travel on a separate channel.

A program in a terminal has the same arrangement. Node gives every program three channels, called **standard streams**. A **stream** is text flowing one way, like water in a pipe, and **standard** means every program gets them automatically.

| Stream | Short name | Number | Direction | Normally connected to | You use it with |
|---|---|---|---|---|---|
| standard input | stdin | 0 | into the program | the keyboard | `fs.readFileSync(0)`, `readline` |
| standard output | stdout | 1 | out of the program | the screen | `console.log` |
| standard error | stderr | 2 | out of the program | the screen | `console.error` |

Besides the streams there is a second front door: **command-line arguments**, the words typed after the program's name (`node tool.js add 3 4`). Use arguments for short settings (a mode, a name) and standard input for bulk data (a long list of numbers).

The terminal can rewire the pipes without touching your code. The symbol `|` (a **pipe**) feeds one program's output into the next program's input, and `<` feeds a file in. Your program cannot tell which it got:

```bash
echo "3 4 5" | node sum.js
node sum.js < numbers.txt
```

### C2. Keep thinking apart from talking

If one function reads the keyboard, does the maths and prints, you must type at it every time you test it. Split the work into two layers instead:

```text
raw input text  ->  [ pure function: parse, compute, format ]  ->  output text  ->  [ thin wrapper prints it ]
```

In this course a **pure function** is one that only turns its input into a return value: no printing, no reading. It is like a recipe you can test in the kitchen with no customers. The **thin wrapper** is the few lines at the bottom of the file that open the doors. Every solution here has this shape:

```text
function solve(inputText) {
  // parse the text, compute, build the answer text
  return outputText;
}
```

A test calls `solve('3 4 5')` and checks that it returns `'12'`. The wrapper (sections C5 and D4) feeds it real stdin. **Text in, text out** is how you test input and output code without a keyboard.

### C3. Showing output

`console.log` prints its arguments on one line separated by single spaces, then adds a newline. A **newline** is the invisible character that ends a line; in code you write it `\n`. Strings print without quotes, while arrays and objects print in a readable, quoted form:

```js
console.log('Score:', 90);
console.log('Names:', 'Ada', 'and', 'Linus');
console.log('first line\nsecond line');
console.log({ name: 'Ada', tags: ['math', 'code'] });
console.log(['red', 'green']);
```

```output
Score: 90
Names: Ada and Linus
first line
second line
{ name: 'Ada', tags: [ 'math', 'code' ] }
[ 'red', 'green' ]
```

An object inside a template literal does **not** print like that: `` `${{ a: 1 }}` `` gives `[object Object]`, the plain string form of any plain object. Pass the object to `console.log` as its own argument, or interpolate the fields you want.

`console.log` also understands **placeholders** in its first argument: each one is replaced by the next argument. `%s` is for text and `%d` for a number.

```js
console.log('%s scored %d points', 'Ada', 90);
```

```output
Ada scored 90 points
```

**Two channels.** `console.log` writes to standard output and `console.error` to standard error. On a plain screen they look the same, but a program (or a challenge site) that reads your output sees only stdout. Results go to stdout and problems to stderr, so they never mix. Only the first line below is on stdout, so only it appears in the verified output:

```js
console.log('result: 42');
console.error('warning: used the default setting');
```

```output
result: 42
```

**Other tools.** `console.table(rows)` draws an array of objects as a table (its box can look slightly different between Node versions). `process.stdout.write(text)` writes exactly the text you give it with **no** newline.

### C4. Building text

Output is a string, so good output means good strings. Two ideas matter most. **Columns:** `padStart(width)` adds spaces on the left until the text is `width` characters long, which lines numbers up on their right edge, and `padEnd(width)` pads on the right, which lines names up on their left edge. Every column in every report is made this way, with `repeat` for rules and `toFixed` for money (section D2 lists the tools). **One print:** build the whole text first, then print it once. Collect the lines in an array, join them with `\n`, and give the result to a single `console.log`.

### C5. Getting input

**Command-line arguments.** Node collects everything typed on the command line into the array `process.argv`. Its first two entries are the path of Node itself and the path of your script. Your own words start at index 2, and **every entry is a string**, even digits:

```text
$ node tool.js add 3 4
process.argv is  [ '/usr/local/bin/node', '/home/you/tool.js', 'add', '3', '4' ]
process.argv.slice(2) is  [ 'add', '3', '4' ]
```

(The first two paths differ on every computer.) `process.argv.slice(2)` is the list of **your** arguments.

**Standard input, all at once.** The simplest way reads everything that arrives on stdin into one string. It is wiring, so this course shows it as plain `text`, not as runnable code (the automatic checks have no keyboard to type on):

```text
const fs = require('node:fs');

const inputText = fs.readFileSync(0, 'utf8');
console.log(solve(inputText));
```

**Standard input, line by line.** `readline` is Node's tool for receiving lines as they arrive. It works with **events**: you leave an instruction, "when a line arrives, run this function", like telling a receptionist "when the bell rings, call me". A function handed over to be called later is a **callback**, and arrow functions are the usual way to write one.

```text
const readline = require('node:readline');

const reader = readline.createInterface({ input: process.stdin });
const lines = [];

reader.on('line', (line) => {
  lines.push(line);
});

reader.on('close', () => {
  console.log(solve(lines.join('\n')));
});
```

The `'line'` event fires once per line (newline removed). The `'close'` event fires when the input ends, which is the moment to give the collected text to `solve`. Both wirings run the **same** `solve`. The second style is common in online guides and suits reacting to each line as it arrives.

### C6. Parsing: from text to data

Input arrives as one long string. **Parsing** means cutting it into pieces and converting each piece into the value your algorithm needs:

1. **Cut into lines:** `text.split('\n')`.
2. **Cut each line into pieces:** `line.split(' ')`.
3. **Convert each piece:** `Number(piece)`, or build an object such as `{ name: ..., score: ... }`.

Real text is untidy, so expect leftovers: a newline at the very end (which gives `split('\n')` an empty last piece), blank lines, extra spaces, and on Windows an invisible `\r` stuck to each line. `trim()` removes spaces, tabs, `\r` and `\n` from both ends of a string, and `piece !== ''` skips empty pieces.

The reverse trip is **formatting**: data becomes text with `join`, padding, `toFixed` and template literals. The full journey is **parse, compute, format**, each step best written as its own small function.

## D. Syntax and rules

### D1. Output methods

| Call | Stream | Newline added? | Use it for |
|---|---|---|---|
| `console.log(a, b)` | stdout | yes | results |
| `console.info(a)` | stdout | yes | same as `log`, read as "information" |
| `console.error(a)` | stderr | yes | error messages |
| `console.warn(a)` | stderr | yes | warnings |
| `console.table(rows)` | stdout | draws a box | inspecting arrays of objects |
| `process.stdout.write(text)` | stdout | **no** | exact control over every character |

Placeholders in the **first** argument: `%s` text, `%d` number, `%i` whole number (drops decimals), `%f` decimal number, `%j` JSON text, `%%` a literal percent sign. Extra arguments with no placeholder are appended after a space. Only the first argument is scanned, so pass text such as `'100%'` as a later argument (`console.log('Done:', '100%')`).

### D2. Text-building tools

| Tool | Example | Result |
|---|---|---|
| `padStart(width, fill)` | `'7'.padStart(3, '0')` | `'007'` |
| `padEnd(width, fill)` | `'ab'.padEnd(5, '.')` | `'ab...'` |
| `repeat(count)` | `'=-'.repeat(3)` | `'=-=-=-'` |
| `toFixed(digits)` | `(3.14159).toFixed(2)` | `'3.14'` (a string) |
| `join(separator)` | `['a', 'b'].join('\n')` | `'a\nb'` |
| `trim()` | `'  hi \n'.trim()` | `'hi'` |
| escapes | `\n` newline, `\t` tab, `\\` one backslash | |

The default fill is a space. Padding never cuts: text already longer than `width` is returned unchanged. `toFixed` rounds the stored binary value, so a few results surprise (Mistake 5 below; the reason is in [Primitive Data Types](../02-primitive-data-types/lesson.md)).

### D3. Reading arguments

| You type | `process.argv.slice(2)` |
|---|---|
| `node tool.js` | `[]` |
| `node tool.js hello 3` | `['hello', '3']` |
| `node tool.js "Ada Lovelace"` | `['Ada Lovelace']` (quotes keep one argument) |

Rules: every element is a string; a missing argument reads as `undefined`, so check `args.length` first; convert with `Number(...)` before arithmetic.

### D4. Reading standard input

```text
const fs = require('node:fs');
const inputText = fs.readFileSync(0, 'utf8');
```

1. `require('node:fs')` loads Node's built-in file toolbox (`fs` is short for *file system*) into a `const` box.
2. `readFileSync` reads a whole "file" and waits until it is finished (`Sync` is short for *synchronous*: the program pauses until the data has arrived).
3. `0` is the number of standard input. Node treats the keyboard or pipe like a file, and stdin is file number 0.
4. `'utf8'` says how to turn raw bytes into text. Without it you get a different kind of value, a Buffer.

The result is one string with every line, newlines included, usually ending in `\n`. If `readFileSync(0)` misbehaves in some terminal (certain Windows setups), use the `readline` version. In Windows PowerShell, use `Get-Content numbers.txt | node sum.js`, because `<` is not supported there.

If you run `node sum.js` with **no** pipe, the program waits for you to type. Type your lines, then press **Ctrl+D** (Windows: **Ctrl+Z**, then Enter) to say "the input has ended".

### D5. The parsing idioms

| Task | Code | For the text `'3 4\n5\n'` |
|---|---|---|
| lines, careless | `text.split('\n')` | `['3 4', '5', '']` (empty last piece) |
| lines, careful | `text.trim().split('\n')` | `['3 4', '5']` |
| pieces of a line | `'3 4'.split(' ')` | `['3', '4']` |
| text to number | `Number('42')` | `42` |
| detect a bad number | `Number.isNaN(Number('abc'))` | `true` |
| numbers back to text | `[3, 4].join(' ')` | `'3 4'` |

Two traps hide here. `''.split(' ')` is `['']` (one empty piece, not zero pieces), and `Number('')` is `0`, not `NaN`. An empty line quietly becomes the number 0 unless you check for it first.

### D6. Exit codes and `process.exitCode`

When a program ends it reports a number to the terminal: `0` means success and anything else means failure. Setting `process.exitCode = 1;` reports failure without stopping early. Command-line tools combine it with `console.error`: print the reason to stderr, then set a non-zero exit code.

### D7. The testing helper

The guide's `captureLogs` replaces `console.log` for a moment, collects what was passed to it, and hands the lines back. This copy builds each line with Node's `format` function, so objects and `%s` placeholders come out as `console.log` would show them. Treat it as a ready-made tool: it uses ideas (`...args`, `try/finally`) from later lessons. The same trick works for `console.error` and `process.stdout.write`; the solutions paste those variants when they need them.

```js
const { format } = require('node:util');

// Testing helper: runs fn and returns the lines it passed to console.log.
function captureLogs(fn) {
  const lines = [];
  const originalLog = console.log;
  console.log = (...args) => {
    lines.push(format(...args));
  };
  try {
    fn();
  } finally {
    console.log = originalLog;
  }
  return lines;
}

const lines = captureLogs(() => {
  console.log('Hello,', 'Ada');
  console.log('%d items', 3);
});
console.log(lines);
```

```output
[ 'Hello, Ada', '3 items' ]
```

## E. Code examples

The same ideas, with assertions, are in [examples.js](./examples.js): run it with `node examples.js`.

### Example 1: Formatting a receipt (data to text)

**Problem in words.** Given a list of items with names and prices, build a receipt whose names are left-aligned and whose prices line up on their right edge, with a total underneath.

**Plan.**

```text
for each item: name padded to 12 characters + price (2 decimals) padded to 7 characters
add a rule of 19 dashes
add the total line in the same two columns
join all lines with a newline, and print once
```

```js
function buildReceipt(items) {
  const lines = [];
  let total = 0;
  for (const item of items) {
    lines.push(item.name.padEnd(12) + item.price.toFixed(2).padStart(7));
    total = total + item.price;
  }
  lines.push('-'.repeat(19));
  lines.push('Total'.padEnd(12) + total.toFixed(2).padStart(7));
  return lines.join('\n');
}

const items = [
  { name: 'Coffee', price: 3.5 },
  { name: 'Croissant', price: 2.75 },
  { name: 'Orange juice', price: 4 },
];
console.log(buildReceipt(items));
```

**Verified output.**

```output
Coffee          3.50
Croissant       2.75
Orange juice    4.00
-------------------
Total          10.25
```

**Line by line.**

1. `function buildReceipt(items) {` takes an array of objects.
2. `const lines = [];` will hold one string per receipt line, and `let total = 0;` is the running sum.
3. `for (const item of items) {` visits each object in turn.
4. `lines.push(item.name.padEnd(12) + item.price.toFixed(2).padStart(7));` builds one row: the name stretched to 12 characters, then the price text (`'3.50'`) stretched on the left to 7. Every row is 19 characters long.
5. `total = total + item.price;` adds the **number** price. (The text `'3.50'` was only for display.)
6. `lines.push('-'.repeat(19));` adds a rule as wide as a row, and the next `push` builds the total row the same way so the columns line up.
7. `return lines.join('\n');` glues the rows together with newlines between them and none at the end, because `console.log` adds one.

The function returns text and prints nothing. Only the last statement of the program prints.

### Example 2: Summing numbers in messy text (text to data to text)

**Problem in words.** The input is text with numbers separated by spaces and newlines, with stray extra spaces. Report how many numbers there are and their sum.

**Plan.** Three small functions: `parseNumbers` (text to array), `formatSummary` (array to text), `solveSummary` (the pipeline).

```js
function parseNumbers(text) {
  const numbers = [];
  const pieces = text.replaceAll('\n', ' ').split(' ');
  for (const piece of pieces) {
    if (piece.trim() !== '') {
      numbers.push(Number(piece));
    }
  }
  return numbers;
}

function formatSummary(numbers) {
  let sum = 0;
  for (const value of numbers) {
    sum = sum + value;
  }
  return `Count: ${numbers.length}\nSum: ${sum}`;
}

function solveSummary(inputText) {
  return formatSummary(parseNumbers(inputText));
}

console.log(solveSummary('  3 4\n5   6 \n'));
```

**Verified output.**

```output
Count: 4
Sum: 18
```

**Line by line.**

1. `text.replaceAll('\n', ' ')` turns every newline into a space, so lines and spaces need no separate handling.
2. `.split(' ')` cuts at every single space, and extra spaces create empty pieces: here `['', '', '3', '4', '5', '', '', '6', '', '']`.
3. `if (piece.trim() !== '')` skips the empty pieces. Without it `Number('')` would add a phantom `0` and the count would be wrong.
4. `numbers.push(Number(piece));` converts the text to a real number before storing it.
5. `formatSummary` adds the numbers and builds two lines with a template literal and a `\n`.
6. `solveSummary` chains the steps: parse, then format. A test (or the stdin wrapper) calls this one.

To run it on real input, put the three functions in `sum.js`, add the wrapper below them, and try it from the terminal:

```text
const fs = require('node:fs');
console.log(solveSummary(fs.readFileSync(0, 'utf8')));
```

```text
$ echo "3 4 5" | node sum.js
Count: 3
Sum: 12
```

### Example 3: Lines into objects, then a report

**Problem in words.** Each line of the input is a name and a score (`Ada 90`). Turn the lines into objects, show them as a table, and report the best score and the average.

**Plan.** `parseRecords` (text to array of objects), then compute, then print.

```js
function parseRecords(text) {
  const records = [];
  for (const line of text.split('\n')) {
    if (line.trim() === '') {
      continue;
    }
    const parts = line.trim().split(' ');
    records.push({ name: parts[0], score: Number(parts[1]) });
  }
  return records;
}

const records = parseRecords('Ada 90\nLinus 72\nGrace 85\n');
console.table(records);

let best = records[0];
let total = 0;
for (const record of records) {
  if (record.score > best.score) {
    best = record;
  }
  total = total + record.score;
}
console.log(`Best: ${best.name} (${best.score})`);
console.log(`Average: ${(total / records.length).toFixed(1)}`);
```

**Verified output.**

```output
┌─────────┬─────────┬───────┐
│ (index) │ name    │ score │
├─────────┼─────────┼───────┤
│ 0       │ 'Ada'   │ 90    │
│ 1       │ 'Linus' │ 72    │
│ 2       │ 'Grace' │ 85    │
└─────────┴─────────┴───────┘
Best: Ada (90)
Average: 82.3
```

**Line by line.**

1. `text.split('\n')` gives one piece per line; the trailing `\n` in the input leaves a last empty piece.
2. `if (line.trim() === '') { continue; }` skips blank lines, including that one.
3. `line.trim().split(' ')` cuts a line into `['Ada', '90']`.
4. `records.push({ name: parts[0], score: Number(parts[1]) });` builds an object, converting the score with `Number` so later comparisons use numbers.
5. `console.table(records);` draws the table: columns come from the property names, and strings show with quotes.
6. The loop remembers the highest-scoring record in `best` and adds every score to `total`.
7. `(total / records.length).toFixed(1)` is `247 / 3 = 82.333...`, shown as `'82.3'`.

### Example 4: Command-line arguments, and testing what is printed

**Problem in words.** Describe the arguments a program was given, then prove that a function which prints really prints the right lines.

**Plan.** Write the argument describer as a pure function that takes the `argv` array, so a test can pass a made-up array. Test the printing function with `captureLogs`.

```js
const { format } = require('node:util');
const assert = require('node:assert/strict');

function captureLogs(fn) {
  const lines = [];
  const originalLog = console.log;
  console.log = (...args) => {
    lines.push(format(...args));
  };
  try {
    fn();
  } finally {
    console.log = originalLog;
  }
  return lines;
}

function describeArguments(argv) {
  const args = argv.slice(2);
  if (args.length === 0) {
    return 'No arguments given.';
  }
  const lines = [];
  for (let i = 0; i < args.length; i += 1) {
    lines.push(`argument ${i + 1}: ${args[i]} (${typeof args[i]})`);
  }
  return lines.join('\n');
}

function printGreeting(name) {
  console.log('Hello,', name);
  console.log('Welcome!');
}

const sampleArgv = ['/usr/local/bin/node', '/home/you/tool.js', 'add', '3'];
console.log(describeArguments(sampleArgv));
console.log(describeArguments(sampleArgv.slice(0, 2)));

const printed = captureLogs(() => printGreeting('Ada'));
assert.deepEqual(printed, ['Hello, Ada', 'Welcome!']);
console.log('printGreeting printed:', printed);
```

**Verified output.**

```output
argument 1: add (string)
argument 2: 3 (string)
No arguments given.
printGreeting printed: [ 'Hello, Ada', 'Welcome!' ]
```

**Line by line.**

1. `captureLogs` is the helper from section D7, pasted so the block runs on its own.
2. `argv.slice(2)` drops Node's path and the script's path, leaving the user's arguments. An empty list means the user typed nothing, so the function returns a message.
3. The loop numbers arguments from 1 for people (`i + 1`) while indexing from 0. `typeof args[i]` shows that even `3` is a `'string'`.
4. Real code would pass `process.argv`; a made-up array stands in here, which is what makes the function testable.
5. `captureLogs(() => printGreeting('Ada'))` runs the printing function and returns what it printed. `assert.deepEqual` compares two arrays element by element.

## F. Manual dry runs

### Dry run 1: Parsing `'  3 4\n5   6 \n'`

This traces `parseNumbers` from Example 2. The line `text.replaceAll('\n', ' ')` first makes `'  3 4 5   6  '`, and `split(' ')` then gives ten pieces.

| Step | `piece` | `piece.trim() !== ''` | `numbers` afterwards |
|---|---|---|---|
| 1 | `''` | false (skipped) | `[]` |
| 2 | `''` | false (skipped) | `[]` |
| 3 | `'3'` | true | `[3]` |
| 4 | `'4'` | true | `[3, 4]` |
| 5 | `'5'` | true | `[3, 4, 5]` |
| 6 | `''` | false (skipped) | `[3, 4, 5]` |
| 7 | `''` | false (skipped) | `[3, 4, 5]` |
| 8 | `'6'` | true | `[3, 4, 5, 6]` |
| 9 | `''` | false (skipped) | `[3, 4, 5, 6]` |
| 10 | `''` | false (skipped) | `[3, 4, 5, 6]` |

Six of the ten pieces were empty. Without the guard, each would have become the number `0`.

### Dry run 2: One receipt row, `'Orange juice'` and `4`

| Step | Expression | Value | Length |
|---|---|---|---|
| 1 | `item.name` | `'Orange juice'` | 12 |
| 2 | `item.name.padEnd(12)` | `'Orange juice'` (already 12, nothing added) | 12 |
| 3 | `item.price.toFixed(2)` | `'4.00'` | 4 |
| 4 | `'4.00'.padStart(7)` | `'   4.00'` (3 spaces added on the left) | 7 |
| 5 | step 2 + step 4 | `'Orange juice   4.00'` | 19 |

For `'Coffee'` (6 characters) step 2 adds 6 spaces, which is why the prices line up. A name longer than 12 characters would be left alone by `padEnd` and its row would stick out; real report code measures the longest name first (Problem 32 does).

### Dry run 3: What `readline` does with the input `3 4\n5\n`

The wiring from C5, run as a sequence of events. `lines` is the collecting array.

| Step | Event | What the callback does | `lines` afterwards |
|---|---|---|---|
| 1 | program starts | creates `reader` and `lines`, registers two callbacks, then waits | `[]` |
| 2 | `'line'` with `'3 4'` | `lines.push('3 4')` | `['3 4']` |
| 3 | `'line'` with `'5'` | `lines.push('5')` | `['3 4', '5']` |
| 4 | input ends, `'close'` | `lines.join('\n')` is `'3 4\n5'`; `solve(...)` runs and its result is printed | `['3 4', '5']` |

The newline at the end of each line was removed before the callback saw it, which is why `join('\n')` puts it back. Nothing is computed until `'close'`, because only then is every line known.

## G. Common mistakes

### Mistake 1: Forgetting that input is text

**What you will see.** No error, a wrong answer:

```js
const args = ['2', '3'];
console.log(args[0] + args[1]);
console.log(Number(args[0]) + Number(args[1]));
```

```output
23
5
```

**Why.** Arguments and input lines are always strings, and `+` between two strings joins them. **Fix.** Convert with `Number(...)` as soon as you read a value that should be a number.

### Mistake 2: Reading the wrong slots of `process.argv`

**What you will see.** A program that treats `process.argv[0]` as its first argument shows a file path such as `/usr/local/bin/node`, or `NaN` after `Number(...)`.

**Why.** Node puts itself and your script first. **Fix.** Use `process.argv.slice(2)`, or read your first argument from `process.argv[2]`.

### Mistake 3: Leftovers from splitting

**What you will see.** One extra item, or a phantom `0`:

```js
console.log('1\n2\n3\n'.split('\n'));
console.log('1  2'.split(' '));
console.log(Number(''));
```

```output
[ '1', '2', '3', '' ]
[ '1', '', '2' ]
0
```

**Why.** Input normally ends with a newline, so the cut after the last line leaves an empty piece, and two spaces in a row leave one between them. `Number('')` is `0`, so an empty piece slips through as a valid number. On Windows each line also ends in an invisible `\r`. **Fix.** `trim()` the whole text and each line, and skip pieces that are `''` before converting.

### Mistake 4: Printing instead of returning

**What you will see.** The test sees `undefined`:

```js
function addAndPrint(a, b) {
  console.log(a + b);
}

const result = addAndPrint(2, 3);
console.log('result is', result);
```

```output
5
result is undefined
```

**Why.** `console.log` shows a value to a human and hands nothing back. The `5` came from inside the function, and `result` is `undefined`. **Fix.** Return the text and print it in the one wrapper at the bottom of the file. Only functions whose point is printing should print, and they are tested with `captureLogs`.

### Mistake 5: Treating `toFixed` as a number, or trusting its rounding

**What you will see.** Text arithmetic and a surprising rounding:

```js
console.log((0.5).toFixed(2) + (0.25).toFixed(2));
console.log((1.005).toFixed(2));
```

```output
0.500.25
1.00
```

**Why.** `toFixed` returns a string, so `+` joined two strings, and `1.005` is stored slightly below 1.005, so it rounds to `1.00`. **Fix.** Do arithmetic with numbers and call `toFixed` last, only for display. If you need a number back, write `Number(value.toFixed(2))`.

### Mistake 6: The program seems frozen

**What you will see.** You run `node sum.js` and nothing happens.

**Why.** The program is waiting for standard input, and the keyboard has not said "that is all" yet. Nothing is broken. **Fix.** Type your input and press **Ctrl+D** (Windows: Ctrl+Z, then Enter), or pipe input in with `echo "3 4 5" | node sum.js`.

## H. Guided exercises

### Guided exercise 1: Predict the arguments

A user types `node tool.js add 3 4` in the terminal. What is `process.argv.slice(2)`, what is `typeof` its second element, and what does `args[1] + args[2]` give?

<details>
<summary>Check your answer</summary>

`process.argv.slice(2)` is `['add', '3', '4']`. The second element is `'3'`, whose `typeof` is `'string'`. So `args[1] + args[2]` is the string `'34'`, not `7`. To add, write `Number(args[1]) + Number(args[2])`.

</details>

### Guided exercise 2: Find the bug

This function should return the largest number in a text. It works for `'3 9 4\n'` (the answer is `9`), but `largestInText('-5 -2\n')` returns `0`. Why, and how do you fix it?

```js
function largestInText(text) {
  const pieces = text.trim().split(' ');
  let largest = 0;
  for (const piece of pieces) {
    if (Number(piece) > largest) {
      largest = Number(piece);
    }
  }
  return largest;
}
```

<details>
<summary>Check your answer</summary>

`largest` starts at `0`, a number that was never in the input. When every number is negative, none beats `0`, so the invented starting value wins. Start from the first parsed number instead:

```js
function largestInText(text) {
  const pieces = text.trim().split(' ');
  let largest = Number(pieces[0]);
  for (const piece of pieces) {
    if (Number(piece) > largest) {
      largest = Number(piece);
    }
  }
  return largest;
}

console.log(largestInText('3 9 4\n'));
console.log(largestInText('-5 -2\n'));
```

```output
9
-2
```

Starting from a real value in the data, not from a guess, matters again in the counters-and-accumulators lesson. (`trim()` also removed the trailing newline.)

</details>

### Guided exercise 3: Format one row

Write `scoreRow(name, score)` so that `scoreRow('Ada', 90)` returns `'Ada       90'`: the name padded on the right to 8 characters, then the score padded on the left to 4.

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function scoreRow(name, score) {
  return name.padEnd(8) + String(score).padStart(4);
}

assert.equal(scoreRow('Ada', 90), 'Ada       90');
assert.equal(scoreRow('Grace', 100), 'Grace    100');
console.log('scoreRow works');
```

```output
scoreRow works
```

`'Ada'` plus five spaces is 8 characters; `'90'` with two spaces on the left is 4. A number has no `padStart`, so `String(score)` converts it first.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with a single `console.log` and grow into small command-line tools that parse text, compute and format their answers. Almost every solution is a function from text to text, tested with `assert`, so you never need a keyboard to check your work.

Suggested pacing: do **Problems 01 to 10** in one sitting (printing, arguments and lines), then re-read section G and do **11 to 20** (formatting and parsing). Problems **21 to 30** combine the two. For **31 to 50**, write the input and the expected output on paper first, and try the problem without hints. When you want the real thing, wrap a finished solution in the stdin wiring from section C5 and run it from the terminal.

## J. Mastery checklist

- [ ] I can explain the difference between standard input, standard output and standard error, and say which `console` method uses which.
- [ ] I can print values with `console.log`, placeholders and `console.table`, and explain why `console.error` is used for problems.
- [ ] I can format aligned columns and money with `padStart`, `padEnd`, `repeat` and `toFixed`.
- [ ] I can read my own command-line arguments with `process.argv.slice(2)` and convert them to numbers.
- [ ] I can write the stdin wiring with `fs.readFileSync(0, 'utf8')` and with `readline`, and say when the program stops waiting.
- [ ] I can parse numbers and lists out of untidy text, handling a trailing newline, blank lines and extra spaces.
- [ ] I can turn lines of text into an array of objects, and an array of objects back into text.
- [ ] I can write every program as a function from input text to output text, and test a printing function with `captureLogs`.

## K. Revision

### Recap

A program has two doors. **Input** arrives as command-line arguments (`process.argv`, from index 2) and as standard input (`fs.readFileSync(0, 'utf8')` or `readline`), always as **text**. **Output** leaves through `console.log` (stdout) or `console.error` (stderr), and good output means building strings with template literals, padding, `repeat`, `toFixed` and `join`. Keep the thinking in a pure function from input text to output text, and let a thin wrapper read and print. Parsing is cut, trim, skip empties, convert; formatting is the reverse.

### Rules to remember

- Input is always a string. Convert with `Number(...)` before arithmetic.
- `process.argv.slice(2)` holds your arguments; indexes 0 and 1 are Node and the script.
- Results go to `console.log`, problems to `console.error`.
- Build the whole output text, then print it once.
- `''.split(' ')` is `['']` and `Number('')` is `0`: guard against empty pieces.
- `trim()` removes the trailing newline and the Windows `\r`.
- `toFixed` gives a string; round only at the last step.
- A function that returns text can be tested directly; one that prints needs `captureLogs`.

### Self-test

**1.** Which of `console.log` and `console.error` writes to standard error, and why does the difference matter?

<details>
<summary>Answer</summary>

`console.error` does. A tool or challenge site that reads your program's output sees only standard output, so error messages sent to stderr never mix into the answer.

</details>

**2.** The user runs `node tool.js 10 20`. What does `process.argv.slice(2)` contain, and how do you add the two numbers?

<details>
<summary>Answer</summary>

It contains `['10', '20']`, both strings. Add them with `Number(args[0]) + Number(args[1])`, which is `30`. Without `Number`, `+` would join them into `'1020'`.

</details>

**3.** What does `'4 5\n6\n'.split('\n')` give, and what small change avoids the last piece?

<details>
<summary>Answer</summary>

It gives `['4 5', '6', '']`. The trailing newline leaves an empty last piece. Calling `trim()` first (`'4 5\n6\n'.trim().split('\n')`) gives `['4 5', '6']`.

</details>

**4.** What does `'7'.padStart(3, '0')` return, and where is that useful?

<details>
<summary>Answer</summary>

It returns `'007'`: the text padded on the left with `'0'` until it is 3 characters long. Zero-filled numbers such as clock digits and ticket numbers are made this way.

</details>

**5.** Why do the solutions in this course return text instead of printing it?

<details>
<summary>Answer</summary>

A function that returns text can be tested by calling it with a string and checking the result, with no keyboard or terminal. Reading and printing stay in a thin wrapper outside the tests.

</details>

**Previous:** [Objects and Object Properties](../12-objects-basics/lesson.md) · **Next:** [Error Handling and Debugging](../14-error-handling-and-debugging/lesson.md)
