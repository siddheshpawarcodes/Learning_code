# Input and Output: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 1**
> **Prerequisites:** [Objects and Object Properties](../12-objects-basics/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Print with `console.log` (several arguments, `%s` and `%d` placeholders), send problems to `console.error`, and write text with `process.stdout.write`.
- Build aligned, readable text with template literals, `padStart`, `padEnd`, `repeat`, `toFixed` and `join`.
- Read command-line arguments from `process.argv.slice(2)` and turn them into numbers, flags and options.
- Cut input text into lines and pieces, and survive trailing newlines, blank lines, extra spaces and Windows `\r`.
- Turn text into arrays and objects (records, settings, CSV, JSON) and turn data back into text (reports, tables, histograms).
- Handle input formats used by coding challenges: a count line, several test cases, groups separated by blank lines, a stop marker, a command stream.
- Write every program as a **function from input text to output text**, test it with `assert`, and test printing with a capture helper.
- Handle bad input with messages and exit codes, without crashing.

## The concept in brief

A program takes **input** (command-line arguments and standard input, always text) and produces **output** (standard output for results, standard error for problems). The working method of this whole file is **parse, compute, format**: cut the input text into data, work on the data, and build the output text. Put all three steps in a pure function that **returns** text, and keep the real `process.argv`, standard input and printing in a thin wrapper that the tests never touch. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
console.log(a, b)               stdout, arguments joined by single spaces
console.log('%s is %d', s, n)   placeholders: %s text, %d number
console.error(text)             stderr (problems, not results)
process.stdout.write(text)      stdout, no newline added
text.split('\n')                lines (a trailing newline leaves an empty last piece)
text.trim()                     removes spaces, tabs, \r and \n from both ends
Number(piece)                   text to number ('' becomes 0, junk becomes NaN)
padStart(w) padEnd(w)           pad to width w; never cuts
number.toFixed(2)               text with 2 decimals (a string)
process.argv.slice(2)           your command-line arguments (strings)
```

**The wiring you never test.** Your solutions are functions from text to text. To run one on real input, add one of these at the bottom of the file:

```text
const fs = require('node:fs');
console.log(solve(fs.readFileSync(0, 'utf8')));
```

```bash
echo "3 4 5" | node my-solution.js
node my-solution.js < numbers.txt
```

**Testing.** Compare strings with `assert.equal(actual, expected)` and arrays or objects with `assert.deepEqual(actual, expected)`. When the point of a problem is **printing**, the problem tells you so, and you test it by capturing what was printed. Copy these ready-made helpers next to your function. They use ideas from later lessons (`...args`, `try/finally`), so treat them as black boxes for now:

```js
const { format } = require('node:util');

// Runs fn and returns what it passed to console.log and console.error, as lines.
function captureConsole(fn) {
  const result = { logs: [], errors: [] };
  const originalLog = console.log;
  const originalError = console.error;
  console.log = (...args) => {
    result.logs.push(format(...args));
  };
  console.error = (...args) => {
    result.errors.push(format(...args));
  };
  try {
    fn();
  } finally {
    console.log = originalLog;
    console.error = originalError;
  }
  return result;
}

// Runs fn and returns everything it wrote with process.stdout.write, as one string.
function captureWrites(fn) {
  const chunks = [];
  const originalWrite = process.stdout.write;
  process.stdout.write = (chunk) => {
    chunks.push(String(chunk));
    return true;
  };
  try {
    fn();
  } finally {
    process.stdout.write = originalWrite;
  }
  return chunks.join('');
}

// Runs fn and returns the data it passed to console.table, one entry per call.
function captureTables(fn) {
  const tables = [];
  const originalTable = console.table;
  console.table = (data) => {
    tables.push(data);
  };
  try {
    fn();
  } finally {
    console.table = originalTable;
  }
  return tables;
}
```

Usage: `captureConsole(() => printWelcome()).logs` is the array of printed lines, and `.errors` holds what went to `console.error`.

## Worked examples

### Worked Example 1: Average of a Line of Scores

**Restate the task.** The input text is a line of scores separated by spaces, possibly with extra spaces and a newline at the end. Return `Average: ` followed by the average with two decimals, or `No scores` when the line holds no numbers.

**Inputs and output.** Input: `inputText` (a string). Output: a string. Nothing is printed inside the function.

**Solve it by hand first.** For `'80 95 70\n'`: remove the newline, cut at the spaces to get `80`, `95`, `70`; the total is 245 and there are 3 scores, so the average is `245 / 3 = 81.666...`, which shows as `81.67`. For `'\n'` there are no scores at all, and dividing by a count of 0 would be a mistake, so that case gets its own answer.

**Plan in pseudocode.**

```text
pieces = trim(inputText) split at spaces
total = 0, count = 0
for each piece that is not empty:
    total = total + Number(piece); count = count + 1
if count is 0: return "No scores"
return "Average: " + (total / count) with 2 decimals
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function averageOfScores(inputText) {
  const pieces = inputText.trim().split(' ');
  let total = 0;
  let count = 0;
  for (const piece of pieces) {
    if (piece !== '') {
      total = total + Number(piece);
      count = count + 1;
    }
  }
  if (count === 0) {
    return 'No scores';
  }
  return 'Average: ' + (total / count).toFixed(2);
}

assert.equal(averageOfScores('80 95 70\n'), 'Average: 81.67');
assert.equal(averageOfScores('  90   100 '), 'Average: 95.00');
assert.equal(averageOfScores('\n'), 'No scores');
console.log(averageOfScores('80 95 70\n'));
```

```output
Average: 81.67
```

**Trace of the first call.** After `trim()` the text is `'80 95 70'` and `split(' ')` gives `['80', '95', '70']`.

| Step | `piece` | `piece !== ''` | `total` | `count` |
|---|---|---|---|---|
| start | | | 0 | 0 |
| 1 | `'80'` | true | 80 | 1 |
| 2 | `'95'` | true | 175 | 2 |
| 3 | `'70'` | true | 245 | 3 |
| end | | | 245 | 3 |

The last line returns `'Average: ' + (245 / 3).toFixed(2)`, which is `'Average: 81.67'`. To use it for real, add the wiring from above and run `echo "80 95 70" | node average.js`; it prints the same line. The empty-piece check is not decoration: the second test has repeated spaces, and each empty piece would otherwise count as a score of `0`.

### Worked Example 2: Greeting from Arguments, and Testing the Print

**Restate the task.** A tool is run as `node greet.js Ada Lovelace` and prints `Hello, Ada Lovelace!`. With no name it prints `Hello, stranger!`.

**Inputs and output.** `buildGreeting(argv)` receives the whole `process.argv` array and **returns** the greeting. A second function, `runGreeting(argv)`, prints it. Splitting the job lets the tests check both layers.

**Solve it by hand first.** `['node', 'greet.js', 'Ada', 'Lovelace']`: skip the first two entries, leaving `['Ada', 'Lovelace']`. Join the words with a space and wrap them: `Hello, Ada Lovelace!`. With nothing left, answer `Hello, stranger!`.

**Code and test.**

```js
const assert = require('node:assert/strict');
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

function buildGreeting(argv) {
  const args = argv.slice(2);
  if (args.length === 0) {
    return 'Hello, stranger!';
  }
  return 'Hello, ' + args.join(' ') + '!';
}

function runGreeting(argv) {
  console.log(buildGreeting(argv));
}

const fakeArgv = ['node', 'greet.js', 'Ada', 'Lovelace'];
assert.equal(buildGreeting(fakeArgv), 'Hello, Ada Lovelace!');
assert.equal(buildGreeting(['node', 'greet.js']), 'Hello, stranger!');
assert.deepEqual(captureLogs(() => runGreeting(fakeArgv)), ['Hello, Ada Lovelace!']);
console.log(buildGreeting(fakeArgv));
```

```output
Hello, Ada Lovelace!
```

**Trace of `buildGreeting(fakeArgv)`.**

| Step | What happens | `args` | Result |
|---|---|---|---|
| 1 | `argv.slice(2)` skips `'node'` and `'greet.js'` | `['Ada', 'Lovelace']` | |
| 2 | `args.length === 0` is false | `['Ada', 'Lovelace']` | |
| 3 | `args.join(' ')` joins with one space | `['Ada', 'Lovelace']` | `'Ada Lovelace'` |
| 4 | the `return` wraps it | | `'Hello, Ada Lovelace!'` |

In a real file the last line would be `runGreeting(process.argv);`, and `node greet.js Ada Lovelace` prints the greeting. Three layers are visible: the `argv` array goes in, a pure function returns the text, and one tiny function prints it.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, D and G.
2. **Do the problems in order.** Problems 01 to 10 take one idea each (printing, arguments, lines). Later problems combine them, so skipping ahead makes things harder.
3. **For every problem:**
   - Read the description and the examples. Work an example out **by hand** before typing.
   - Copy the starter code into a new file (for example `problem-01.js`), add `const assert = require('node:assert/strict');` at the top, and write one assertion per example.
   - Write your code in place of the `TODO`, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only, then **Hint 2**. Hint 3 gives the idea but never the finished code.
   - Open the solution only after a passing version or an honest attempt, and compare the dry run with your own trace.
4. **Problems that print:** 01, 02, 04, 05, 06, 28 and 35. Their problem text says how to test them with the helpers above.
5. **Try the real thing.** For Problems 22, 30 and 37, add the wiring from "Syntax and important rules" and run your solution from the terminal with a pipe or an input file. For Problem 50 (arguments, stdin and an exit code), the solution shows the complete wrapper. Reading and printing are the only things the tests skip.
6. **Decimals.** Examples use numbers such as `2.5` and `0.25`, which a computer stores exactly. Money is shown with `toFixed(2)`.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Print One Line | Beginner | `console.log` writes one line to stdout |
| 2 | Label and Value | Beginner | several arguments are joined by spaces |
| 3 | Newline Escapes | Beginner | `\n` builds a multi-line string |
| 4 | Errors Go Elsewhere | Beginner | `console.error` versus `console.log` |
| 5 | No Newline, Please | Beginner | `process.stdout.write` |
| 6 | Fill in the Blanks | Beginner | `%s` and `%d` placeholders |
| 7 | Show Money | Beginner | `toFixed(2)` for display |
| 8 | Skip the First Two | Beginner | the shape of `process.argv` |
| 9 | Arguments Are Strings | Beginner | `Number()` on command-line text |
| 10 | Text into Lines | Beginner | `split('\n')` |
| 11 | Right-Align a Number | Beginner | `padStart` and number to string |
| 12 | Dot Leaders | Beginner | filling a gap with `padEnd` or `repeat` |
| 13 | Bar of Hashes | Beginner | `repeat` for a text bar |
| 14 | Percent Text | Beginner | a ratio shown as `25.0%` |
| 15 | Words from a Messy Line | Beginner | empty pieces from repeated spaces |
| 16 | Numbers from a Line | Beginner | `Number('')` is 0, so guard the empty line |
| 17 | Trim Every Line | Beginner | `\r`, trailing newline and blank lines |
| 18 | Default Argument | Beginner | a missing argument gets a default |
| 19 | Join Lines Back | Beginner | array to numbered multi-line text |
| 20 | Objects in Template Literals | Beginner | `[object Object]` and how to fix it |
| 21 | Blank Is Not Zero | Basic | safe number parsing returns `null` |
| 22 | Totals Report | Basic | parse, compute, format with an empty case |
| 23 | Names With Spaces | Basic | splitting a line at its last space |
| 24 | Key and Value Lines | Basic | splitting at the first `=` into an object |
| 25 | Flag Parser | Basic | `--flag` and `--name=value` into an object |
| 26 | Option with a Value | Basic | the value that follows an option |
| 27 | Script Name from a Path | Basic | taking the last path segment from `argv[1]` |
| 28 | Rows for console.table | Basic | the shape of data `console.table` wants |
| 29 | Pad a Table | Basic | fixed-width columns with a header and a rule |
| 30 | Header Count | Basic | a first line that says how many lines follow |
| 31 | Dot-Leader Invoice | Intermediate | data to aligned text with computed gaps |
| 32 | Auto-Width Table | Intermediate | column widths measured from the data |
| 33 | Thousands Separators | Intermediate | grouping digits by hand |
| 34 | Clock Text | Intermediate | `Math.floor`, `%` and zero padding |
| 35 | Print Once | Intermediate | one `console.log` call instead of many |
| 36 | CSV with a Header | Intermediate | header row to object keys |
| 37 | Several Test Cases | Intermediate | the challenge-site multi-case format |
| 38 | Blank-Line Groups | Intermediate | groups of lines separated by blank lines |
| 39 | Stop at Zero | Intermediate | a sentinel line that ends the input |
| 40 | Round-Trip JSON | Intermediate | `JSON.parse`, reshape, `JSON.stringify` |
| 41 | Word Counts Report | Medium | counting words, sorted report |
| 42 | Command Stream | Medium | one command per line with a running state |
| 43 | Histogram | Medium | counts turned into labelled bars |
| 44 | Mini Calculator | Medium | argument validation and dispatch |
| 45 | Report Card | Medium | records to a formatted report with grades |
| 46 | Sort Numerically | Medium | numbers from text, sorted as numbers |
| 47 | Validation Messages | Medium | line-numbered messages for bad input |
| 48 | Nested Inventory Printer | Medium | nested data to indented text |
| 49 | Handle One Line at a Time | Medium | a handler that remembers state between lines |
| 50 | Full Command-Line Tool | Medium | arguments, stdin text, stdout, stderr and exit code |

## Problems

### Problem 01: Print One Line

- **Difficulty:** Beginner
- **Concepts:** `console.log`, standard output
- **Problem description:** This first problem is about **printing**. Write `printWelcome` so that it prints exactly one line, `Welcome to Node!`, to standard output with `console.log`. The function shows text to a human and returns nothing. To test it, capture what was printed with `captureConsole(...).logs` (the helpers are in "Syntax and important rules").
- **Input:** none.
- **Output:** prints one line, `Welcome to Node!`. Nothing is returned.
- **Constraints:** call `console.log` once per call; spelling, capital letters and the exclamation mark all count.
- **Example:**

  ```text
  Call:    printWelcome()
  Prints:  Welcome to Node!
  Call:    printWelcome() twice
  Prints:  Welcome to Node!   (two lines, one per call)
  ```

- **Explanation:** Each call to `console.log` writes its text followed by a newline, so one call is one line.
- **Hints:**
  - **Hint 1:** The tool that shows text on the screen is `console.log`.
  - **Hint 2:** The text goes inside quotes, inside the parentheses.
  - **Hint 3:** One line of code: `console.log(` the sentence in quotes `);`.
- **Starter code:**

  ```js
  function printWelcome() {
    // TODO: print the line Welcome to Node! with console.log
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Label and Value

- **Difficulty:** Beginner
- **Concepts:** `console.log` with several arguments
- **Problem description:** Write `printScoreLine` so that it prints one line such as `Ada scored 90`. Give `console.log` **three separate arguments** (the name, the text `scored`, and the score) and let it put a single space between them. You do not need to type any spaces yourself.
- **Input:** `name` (a string) and `score` (a number).
- **Output:** prints one line: the name, `scored`, then the score, separated by single spaces.
- **Constraints:** one `console.log` call; the score may be a decimal.
- **Example:**

  ```text
  Call:    printScoreLine('Ada', 90)
  Prints:  Ada scored 90
  Call:    printScoreLine('Linus', 72.5)
  Prints:  Linus scored 72.5
  ```

- **Explanation:** `console.log` joins its arguments with one space each, and a number is shown the way it is written, so `72.5` stays `72.5`.
- **Hints:**
  - **Hint 1:** Separate the things to print with commas inside the parentheses.
  - **Hint 2:** The middle argument is the string `'scored'`; the other two are the input boxes, without quotes.
  - **Hint 3:** `console.log(name, 'scored', score);`
- **Starter code:**

  ```js
  function printScoreLine(name, score) {
    // TODO: print the name, the word scored and the score as one line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Newline Escapes

- **Difficulty:** Beginner
- **Concepts:** `\n`, template literal, returning text
- **Problem description:** The two-character sequence `\n` inside a string stands for one **newline**, the character that ends a line. Write `buildThreeLineNote` so that it **returns** one string that shows as three lines when printed: `Hello, <name>!`, then `You are invited.`, then `See you soon.`. Return the string; do not print it.
- **Input:** `name`, a string.
- **Output:** one string containing the three lines separated by newline characters, with no newline at the very end.
- **Constraints:** an empty name is allowed and simply leaves the name out.
- **Example:**

  ```text
  Input:  buildThreeLineNote('Maya')
  Output: 'Hello, Maya!\nYou are invited.\nSee you soon.'   (prints as three lines)
  Input:  buildThreeLineNote('')
  Output: 'Hello, !\nYou are invited.\nSee you soon.'
  ```

- **Explanation:** The result is one string. When it is printed, every `\n` starts a new line, giving three lines. The empty name leaves `Hello, !` because nothing is inserted between the comma-space and the exclamation mark.
- **Hints:**
  - **Hint 1:** A template literal uses backticks and `${name}` to insert the name.
  - **Hint 2:** Write `\n` wherever one line should end and the next begin.
  - **Hint 3:** `` return `Hello, ${name}!\n...`; `` with the remaining two lines after their own `\n`.
- **Starter code:**

  ```js
  function buildThreeLineNote(name) {
    // TODO: return the three-line note as one string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Errors Go Elsewhere

- **Difficulty:** Beginner
- **Concepts:** `console.error`, standard output versus standard error
- **Problem description:** A tool prints good news on **standard output** and bad news on **standard error**, so a program that reads its output never mistakes a problem for a result. Write `reportOutcome` so that when `isSuccess` is `true` it prints the message with `console.log`, and when `isSuccess` is `false` it prints the message with `console.error`. Test it with `captureConsole`, which returns `{ logs, errors }`.
- **Input:** `isSuccess` (a boolean) and `message` (a string).
- **Output:** prints the message once, on stdout for success or on stderr for failure. Nothing is returned.
- **Constraints:** never print the message on both streams.
- **Example:**

  ```text
  Call:    reportOutcome(true, 'Saved')
  Stdout:  Saved          Stderr: (nothing)
  Call:    reportOutcome(false, 'Disk full')
  Stdout:  (nothing)      Stderr: Disk full
  ```

- **Explanation:** The two streams look the same on a plain screen, but they are separate channels. The first call uses only stdout; the second uses only stderr.
- **Hints:**
  - **Hint 1:** The answer depends on a yes-or-no input, so this needs a decision (`if` / `else`).
  - **Hint 2:** `console.log` is stdout. Which `console` method is stderr?
  - **Hint 3:** `if (isSuccess) { console.log(message); } else { console.error(message); }`
- **Starter code:**

  ```js
  function reportOutcome(isSuccess, message) {
    // TODO: success goes to console.log, failure goes to console.error
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: No Newline, Please

- **Difficulty:** Beginner
- **Concepts:** `process.stdout.write`, building one line in pieces
- **Problem description:** `console.log` always adds a newline, but `process.stdout.write(text)` writes **exactly** the text you give it. Write `printCountdown` so that it writes the numbers from `start` down to 1, each followed by one space, and then writes `Go!` followed by a newline. The whole countdown appears on a single line. Test it with `captureWrites`, which returns everything written as one string.
- **Input:** `start`, a whole number.
- **Output:** writes `start`, `start - 1`, ... `1`, each followed by a space, then `Go!\n`. Nothing is returned.
- **Constraints:** `0 <= start <= 20`. Use `process.stdout.write`, not `console.log`.
- **Example:**

  ```text
  Call:    printCountdown(3)
  Writes:  3 2 1 Go!        (the text '3 2 1 Go!\n')
  Call:    printCountdown(0)
  Writes:  Go!              (the text 'Go!\n')
  ```

- **Explanation:** For 3 the loop writes `3 `, `2 `, `1 ` without any newline, and the last write adds `Go!` and the newline. For 0 the loop writes nothing.
- **Hints:**
  - **Hint 1:** You need to repeat a write, counting down.
  - **Hint 2:** A `for` loop can start at `start` and use `n -= 1` while `n >= 1`.
  - **Hint 3:** Inside the loop, `process.stdout.write(n + ' ');` and after the loop `process.stdout.write('Go!\n');`.
- **Starter code:**

  ```js
  function printCountdown(start) {
    // TODO: write start down to 1, each followed by a space, then Go! and a newline
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Fill in the Blanks

- **Difficulty:** Beginner
- **Concepts:** `console.log` placeholders `%s` and `%d`
- **Problem description:** `console.log` can fill in blanks. If its **first** argument contains `%s`, that spot is replaced by the next argument as text, and `%d` is replaced by the next argument as a number. Write `printReceiptLine` so that it prints `<item> x <quantity>` using one placeholder of each kind, for example `Tea x 2`. Test it with `captureConsole(...).logs`.
- **Input:** `item` (a string) and `quantity` (a number).
- **Output:** prints one line, the item, a space, the letter `x`, a space and the quantity. Nothing is returned.
- **Constraints:** use one `console.log` call whose first argument contains `%s` and `%d`.
- **Example:**

  ```text
  Call:    printReceiptLine('Tea', 2)
  Prints:  Tea x 2
  Call:    printReceiptLine('Bread', 0)
  Prints:  Bread x 0
  ```

- **Explanation:** In `'%s x %d'`, the first marker takes the first extra argument (`'Tea'`) and the second marker takes the next one (`2`). Everything else in the first argument is printed as written.
- **Hints:**
  - **Hint 1:** The blanks live inside the first string, and the values come after it, separated by commas.
  - **Hint 2:** `%s` is for text and `%d` is for numbers, in the order the values are given.
  - **Hint 3:** `console.log('%s x %d', item, quantity);`
- **Starter code:**

  ```js
  function printReceiptLine(item, quantity) {
    // TODO: print "<item> x <quantity>" using the %s and %d placeholders
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Show Money

- **Difficulty:** Beginner
- **Concepts:** `toFixed`, joining text
- **Problem description:** Prices are shown with a currency sign and exactly two digits after the decimal point: `3.5` should appear as `$3.50` and `12` as `$12.00`. Write `formatPrice` so that it **returns** that text. `toFixed(2)` gives a number's text with exactly two decimals, and a string can be joined to another with `+`.
- **Input:** `amount`, a number.
- **Output:** a string made of `$` followed by the amount with two decimals.
- **Constraints:** `0 <= amount < 100000`, and the amount has at most two decimal digits (for example `19.99` or `0.5`).
- **Example:**

  ```text
  Input:  formatPrice(3.5)
  Output: $3.50
  Input:  formatPrice(12)
  Output: $12.00
  Input:  formatPrice(0)
  Output: $0.00
  ```

- **Explanation:** `(3.5).toFixed(2)` is the text `'3.50'`, with a zero added to reach two decimals, and the `$` is joined on the front.
- **Hints:**
  - **Hint 1:** First make the number into text with exactly two decimals.
  - **Hint 2:** `amount.toFixed(2)` does that, and it returns a string.
  - **Hint 3:** Join `'$'` and the result of `toFixed(2)` with `+`, then `return` it.
- **Starter code:**

  ```js
  function formatPrice(amount) {
    // TODO: return a dollar sign followed by the amount with two decimals
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Skip the First Two

- **Difficulty:** Beginner
- **Concepts:** the shape of `process.argv`, `slice`
- **Problem description:** When Node runs `node tool.js add 3 4`, `process.argv` is an array of **strings**: first the path of Node, then the path of the script, then the words the user typed. Write `extractArguments` so that it receives such an array and **returns only the user's words**. The function takes the array as a parameter (instead of reading `process.argv` itself) so that a test can hand it any sample.
- **Input:** `argv`, an array of strings with at least two entries.
- **Output:** a new array holding the entries from index 2 onward.
- **Constraints:** do not change the original array.
- **Example:**

  ```text
  Input:  extractArguments(['/usr/bin/node', '/home/me/tool.js', 'add', '3', '4'])
  Output: ['add', '3', '4']
  Input:  extractArguments(['/usr/bin/node', '/home/me/tool.js'])
  Output: []
  ```

- **Explanation:** Indexes 0 and 1 are Node and the script, so everything from index 2 on is the user's input. With nothing typed there is nothing after index 1, giving an empty array.
- **Hints:**
  - **Hint 1:** Which indexes belong to Node and the script, and which to the user?
  - **Hint 2:** An array method copies a part of an array without changing the original.
  - **Hint 3:** `argv.slice(2)` copies everything from index 2 to the end.
- **Starter code:**

  ```js
  function extractArguments(argv) {
    // TODO: return only the arguments the user typed (from index 2 onward)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Arguments Are Strings

- **Difficulty:** Beginner
- **Concepts:** `Number()`, text versus number
- **Problem description:** **Predict first:** what is `'3' + '4'`? Command-line arguments are always strings, so a tool that adds two arguments with a plain `+` joins them. Write `addTwoArguments` so that it receives the user's two arguments (already cut out of `process.argv`) and returns their **numeric** sum.
- **Input:** `args`, an array of exactly two strings, each holding a number.
- **Output:** the sum, as a number.
- **Constraints:** each string is a valid number, such as `'3'`, `'-4'` or `'0.5'`.
- **Example:**

  ```text
  Input:  addTwoArguments(['3', '4'])
  Output: 7
  Input:  addTwoArguments(['10', '-4'])
  Output: 6
  Input:  addTwoArguments(['0.5', '0.25'])
  Output: 0.75
  ```

- **Explanation:** Without conversion `'3' + '4'` is `'34'`. After `Number('3')` and `Number('4')` the two values are numbers and `+` adds them.
- **Hints:**
  - **Hint 1:** What kind of value is `args[0]`?
  - **Hint 2:** `Number(text)` turns a piece of text into a number.
  - **Hint 3:** Convert both, then add: `Number(args[0]) + Number(args[1])`.
- **Starter code:**

  ```js
  function addTwoArguments(args) {
    // TODO: convert both arguments to numbers and return their sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Text into Lines

- **Difficulty:** Beginner
- **Concepts:** `split('\n')`
- **Problem description:** Standard input arrives as one string with a newline character between lines. Write `splitIntoLines` so that it returns the lines as an array, one string per line. A blank line in the middle is a line with nothing in it and must be kept.
- **Input:** `text`, a string whose lines are separated by `\n`. It does not end with a newline.
- **Output:** an array of strings, one per line.
- **Constraints:** `text` may be empty, in which case it counts as one empty line.
- **Example:**

  ```text
  Input:  splitIntoLines('a\nb\nc')
  Output: ['a', 'b', 'c']
  Input:  splitIntoLines('only')
  Output: ['only']
  Input:  splitIntoLines('x\n\ny')
  Output: ['x', '', 'y']
  ```

- **Explanation:** Cutting at each `\n` gives the pieces between the cuts. In `'x\n\ny'` the two newlines in a row have nothing between them, so the middle piece is the empty string.
- **Hints:**
  - **Hint 1:** You want to cut the string wherever a newline occurs.
  - **Hint 2:** A string method cuts at a separator and returns an array of pieces.
  - **Hint 3:** `text.split('\n')`
- **Starter code:**

  ```js
  function splitIntoLines(text) {
    // TODO: return the lines of text as an array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Right-Align a Number

- **Difficulty:** Beginner
- **Concepts:** `padStart`, number to string
- **Problem description:** In a column of numbers, the digits line up on the **right**. Write `alignRight` so that it returns the value as text, padded with spaces on the left until it is `width` characters long. `padStart` belongs to strings, not numbers, so convert the value to text first (`String(value)`).
- **Input:** `value` (a number) and `width` (a whole number, at least 1).
- **Output:** a string of at least `width` characters, with the digits at the right end.
- **Constraints:** if the value's text is already `width` characters or longer, return it unchanged. Padding never cuts text.
- **Example:**

  ```text
  Input:  alignRight(7, 3)
  Output: '  7'
  Input:  alignRight(1234, 3)
  Output: '1234'
  Input:  alignRight(0, 1)
  Output: '0'
  ```

- **Explanation:** `'7'` is one character, so two spaces are added in front to reach 3. `'1234'` is already longer than 3, so nothing changes and nothing is cut off.
- **Hints:**
  - **Hint 1:** The padding goes on the left of the text, so the digits end up on the right.
  - **Hint 2:** `padStart(width)` pads on the left, but only strings have it.
  - **Hint 3:** `String(value).padStart(width)`
- **Starter code:**

  ```js
  function alignRight(value, width) {
    // TODO: return the value as text, padded on the left to the given width
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Dot Leaders

- **Difficulty:** Beginner
- **Concepts:** `repeat` or `padEnd` with a fill character
- **Problem description:** Menus and receipts often join a label and a price with a row of dots so the eye can follow the line: `Tea.......$2.50`. Write `dotLeader` so that it **returns** the label, then enough dots, then the price text, so that the whole line is exactly `width` characters long.
- **Input:** `label` (a string), `priceText` (a string such as `'$2.50'`) and `width` (a whole number).
- **Output:** a string of exactly `width` characters: the label, the dots, then `priceText`.
- **Constraints:** `label.length + priceText.length < width`, so there is always at least one dot.
- **Example:**

  ```text
  Input:  dotLeader('Tea', '$2.50', 15)
  Output: 'Tea.......$2.50'
  Input:  dotLeader('Cake', '$4.00', 12)
  Output: 'Cake...$4.00'
  ```

- **Explanation:** For the first call, 3 characters of label and 5 of price leave `15 - 3 - 5 = 7` positions for dots. For the second, `12 - 4 - 5 = 3`.
- **Hints:**
  - **Hint 1:** Work out how many dots are needed by subtracting the two lengths from the width.
  - **Hint 2:** `'.'.repeat(count)` makes a row of dots.
  - **Hint 3:** `label + '.'.repeat(width - label.length - priceText.length) + priceText`
- **Starter code:**

  ```js
  function dotLeader(label, priceText, width) {
    // TODO: return label + dots + priceText, exactly width characters long
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Bar of Hashes

- **Difficulty:** Beginner
- **Concepts:** `repeat`, text bars
- **Problem description:** A text bar chart draws each value as a row of `#` characters. Write `buildBar` so that it returns the label, a space, a `|`, and then `count` hash characters, such as `Mon |###`. Return the text; do not print it.
- **Input:** `label` (a string) and `count` (a whole number, 0 or more).
- **Output:** a string: the label, then ` |`, then `count` copies of `#`.
- **Constraints:** `0 <= count <= 50`.
- **Example:**

  ```text
  Input:  buildBar('Mon', 3)
  Output: 'Mon |###'
  Input:  buildBar('Tue', 0)
  Output: 'Tue |'
  Input:  buildBar('Sun', 5)
  Output: 'Sun |#####'
  ```

- **Explanation:** The bar is the character `#` repeated `count` times. For a count of 0 the bar is empty, so only the label and the `|` remain.
- **Hints:**
  - **Hint 1:** You need one character repeated many times.
  - **Hint 2:** `'#'.repeat(count)` builds the bar, and `repeat(0)` gives an empty string.
  - **Hint 3:** A template literal such as `` `${label} |${bar}` `` joins the pieces.
- **Starter code:**

  ```js
  function buildBar(label, count) {
    // TODO: return the label, a space, a | and count hash characters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Percent Text

- **Difficulty:** Beginner
- **Concepts:** ratio, `toFixed(1)`, joining text
- **Problem description:** A progress report says `25.0%`, not `0.25`. Write `formatPercent` so that it returns `part` as a percentage of `total`, shown with exactly one decimal digit and a `%` sign. Return the text; do not print it.
- **Input:** `part` and `total`, numbers.
- **Output:** a string such as `'25.0%'`.
- **Constraints:** `total > 0` and `0 <= part <= total`.
- **Example:**

  ```text
  Input:  formatPercent(1, 4)
  Output: '25.0%'
  Input:  formatPercent(1, 3)
  Output: '33.3%'
  Input:  formatPercent(0, 5)
  Output: '0.0%'
  ```

- **Explanation:** `1 / 4` is `0.25`, and times 100 that is `25`; `toFixed(1)` shows it as `25.0`. For `1 / 3` the exact value `33.333...` is rounded to one decimal, `33.3`.
- **Hints:**
  - **Hint 1:** A percentage is the part divided by the total, times 100.
  - **Hint 2:** Use `toFixed(1)` at the very end, because it returns text.
  - **Hint 3:** `(part / total * 100).toFixed(1) + '%'`
- **Starter code:**

  ```js
  function formatPercent(part, total) {
    // TODO: return part as a percentage of total, one decimal digit, with a % sign
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Words from a Messy Line

- **Difficulty:** Beginner
- **Concepts:** `split(' ')`, empty pieces
- **Problem description:** People type extra spaces, and `split(' ')` makes an **empty piece** for every extra space. Write `splitWords` so that it returns only the real words of a line, in order, ignoring any number of spaces at the start, between words and at the end.
- **Input:** `line`, a string containing letters and spaces (no tabs or newlines).
- **Output:** an array of the words, with no empty strings in it.
- **Constraints:** a line of only spaces, or an empty line, gives an empty array.
- **Example:**

  ```text
  Input:  splitWords('  the   quick fox ')
  Output: ['the', 'quick', 'fox']
  Input:  splitWords('one')
  Output: ['one']
  Input:  splitWords('   ')
  Output: []
  ```

- **Explanation:** Cutting at every single space turns each extra space into an empty piece. Keeping only the pieces that are not empty leaves the words.
- **Hints:**
  - **Hint 1:** First cut the line at the spaces and look at what comes out.
  - **Hint 2:** Start an empty array, loop over the pieces, and decide for each one whether to keep it.
  - **Hint 3:** `if (piece !== '') { words.push(piece); }`
- **Starter code:**

  ```js
  function splitWords(line) {
    // TODO: return the words of the line as an array, ignoring extra spaces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Numbers from a Line

- **Difficulty:** Beginner
- **Concepts:** `split(' ')`, `Number()`, the empty-line trap
- **Problem description:** **Predict first:** what are `''.split(' ')` and `Number('')`? Write `parseNumberLine` so that it turns a line such as `'3 -4 2.5'` into the array of numbers `[3, -4, 2.5]`. The numbers are separated by single spaces. An **empty line** must give an empty array, not `[0]`.
- **Input:** `line`, a string of numbers separated by single spaces, possibly empty.
- **Output:** an array of numbers.
- **Constraints:** every non-empty line holds valid numbers (negative and decimal allowed), with no extra spaces.
- **Example:**

  ```text
  Input:  parseNumberLine('3 -4 2.5')
  Output: [3, -4, 2.5]
  Input:  parseNumberLine('7')
  Output: [7]
  Input:  parseNumberLine('')
  Output: []
  ```

- **Explanation:** Each piece between spaces is converted with `Number`. For the empty line, `''.split(' ')` is `['']` (one empty piece) and `Number('')` is `0`, so a naive solution answers `[0]`. The empty line has to be handled on its own.
- **Hints:**
  - **Hint 1:** Check for the empty line first and return early.
  - **Hint 2:** For the rest, cut at spaces and convert each piece before storing it.
  - **Hint 3:** `if (line.trim() === '') { return []; }`, then loop over `line.split(' ')` and `numbers.push(Number(piece))`.
- **Starter code:**

  ```js
  function parseNumberLine(line) {
    // TODO: return the numbers on the line as an array of numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Trim Every Line

- **Difficulty:** Beginner
- **Concepts:** `trim`, `\r\n`, trailing newline, blank lines
- **Problem description:** Real input is untidy: lines may carry spaces at either end, Windows files end each line with `\r\n` (an invisible `\r` stays stuck to the line after splitting at `\n`), and the text usually ends with a newline. Write `cleanLines` so that it returns the **non-blank** lines, each trimmed, in order.
- **Input:** `text`, a string of lines separated by `\n`.
- **Output:** an array of trimmed lines. Lines that are empty after trimming are dropped.
- **Constraints:** `text` may be empty.
- **Example:**

  ```text
  Input:  cleanLines('a  \r\n b\n\n')
  Output: ['a', 'b']
  Input:  cleanLines('x\ny')
  Output: ['x', 'y']
  Input:  cleanLines('\n\n')
  Output: []
  ```

- **Explanation:** Splitting `'a  \r\n b\n\n'` at `\n` gives `['a  \r', ' b', '', '']`. Trimming removes the spaces and the `\r`, giving `['a', 'b', '', '']`, and the two empty lines are dropped.
- **Hints:**
  - **Hint 1:** Split into lines first, then deal with each line.
  - **Hint 2:** `trim()` removes spaces, tabs, `\r` and `\n` from both ends of one string.
  - **Hint 3:** Loop over the lines, set `const clean = line.trim();`, and push it only when `clean !== ''`.
- **Starter code:**

  ```js
  function cleanLines(text) {
    // TODO: return the trimmed, non-blank lines of the text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Default Argument

- **Difficulty:** Beginner
- **Concepts:** missing arguments, `length`, a default value
- **Problem description:** A greeting tool is run as `node greet.js Ada` and prints `Hello, Ada!`. If the user types **no** name, it should still work and greet `friend`. Write `greetFromArguments` so that it receives the user's arguments (already cut from `process.argv`) and **returns** the greeting. Only the first argument is used.
- **Input:** `args`, an array of strings (possibly empty).
- **Output:** `Hello, <first argument>!`, or `Hello, friend!` when `args` is empty.
- **Constraints:** extra arguments after the first are ignored.
- **Example:**

  ```text
  Input:  greetFromArguments(['Ada'])
  Output: 'Hello, Ada!'
  Input:  greetFromArguments([])
  Output: 'Hello, friend!'
  Input:  greetFromArguments(['Ada', 'Linus'])
  Output: 'Hello, Ada!'
  ```

- **Explanation:** With `['Ada']` the first argument is `'Ada'`. With `[]` there is no first argument (`args[0]` would be `undefined`), so the default is used. With two names, only the first counts.
- **Hints:**
  - **Hint 1:** What does `args.length` tell you about whether the user typed anything?
  - **Hint 2:** Decide between the user's name and the default with an `if`, then build one greeting.
  - **Hint 3:** `const name = args.length === 0 ? 'friend' : args[0];` or an `if` that assigns a `let` box.
- **Starter code:**

  ```js
  function greetFromArguments(args) {
    // TODO: return a greeting for the first argument, or for "friend" if there is none
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Join Lines Back

- **Difficulty:** Beginner
- **Concepts:** array to text, `join('\n')`
- **Problem description:** The reverse of splitting into lines is joining them. Write `numberLines` so that it takes an array of strings and **returns** one multi-line string in which each line starts with its number, a dot and a space: `1. apple`, `2. pear`. Lines are separated by `\n` with no newline at the very end.
- **Input:** `items`, an array of strings.
- **Output:** one string with a numbered line per item; the empty string when `items` is empty.
- **Constraints:** numbering starts at 1.
- **Example:**

  ```text
  Input:  numberLines(['apple', 'pear'])
  Output: '1. apple\n2. pear'
  Input:  numberLines(['solo'])
  Output: '1. solo'
  Input:  numberLines([])
  Output: ''
  ```

- **Explanation:** Each item becomes a line with its position (starting at 1) in front, and `join('\n')` places a newline between the lines but not after the last. An empty array has no lines, so the joined text is empty.
- **Hints:**
  - **Hint 1:** Build one new string for each item, in a new array.
  - **Hint 2:** Position `i` of the array is line number `i + 1`.
  - **Hint 3:** Push `` `${i + 1}. ${items[i]}` `` for each index, then `return lines.join('\n');`.
- **Starter code:**

  ```js
  function numberLines(items) {
    // TODO: return the items as numbered lines joined by newlines
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Objects in Template Literals

- **Difficulty:** Beginner
- **Concepts:** `[object Object]`, object to text
- **Problem description:** **Fix a described bug.** A report line is built from a user object, but it shows `User: [object Object]` instead of the details. A template literal turns a value into text, and the text of a plain object is the unhelpful label `[object Object]`. Fix `describeUser` so that it returns `<name> is <age> years old`, using the object's properties.
- **Input:** `user`, an object with a string `name` and a number `age`.
- **Output:** a string such as `'Ada is 36 years old'`.
- **Constraints:** always write `years`, whatever the age.
- **Example:**

  ```text
  Input:  describeUser({ name: 'Ada', age: 36 })
  Output: 'Ada is 36 years old'
  Input:  describeUser({ name: 'Zed', age: 1 })
  Output: 'Zed is 1 years old'
  ```

- **Explanation:** Interpolating `${user}` converts the whole object. Interpolating `${user.name}` and `${user.age}` converts just the two values we want.
- **Hints:**
  - **Hint 1:** What does the template literal in the starter code receive: a string, a number, or an object?
  - **Hint 2:** Reach into the object with dot access.
  - **Hint 3:** `` `${user.name} is ${user.age} years old` ``
- **Starter code:**

  ```js
  function describeUser(user) {
    // TODO: this returns "User: [object Object]"; make it return "<name> is <age> years old"
    return `User: ${user}`;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Blank Is Not Zero

- **Difficulty:** Basic
- **Concepts:** safe number parsing, `Number('')`, `Number.isNaN`
- **Problem description:** A form field may be empty, contain a number with spaces around it, or contain words. Write `parseAmount` so that it returns the number when the text holds one and `null` when it does not. Two traps: `Number('')` is `0` (an empty field must not become the amount 0), and `Number('abc')` is `NaN`, a value that is not equal even to itself, which `Number.isNaN` detects.
- **Input:** `text`, a string.
- **Output:** a number, or `null` for blank or non-numeric text.
- **Constraints:** the text is blank, a plain decimal number with optional spaces around it, or ordinary words.
- **Example:**

  ```text
  Input:  parseAmount(' 42 ')
  Output: 42
  Input:  parseAmount('3.5')
  Output: 3.5
  Input:  parseAmount('')
  Output: null
  Input:  parseAmount('12px')
  Output: null
  ```

- **Explanation:** `' 42 '` trims to `'42'`, which converts to `42`. The empty text is rejected before conversion, because converting it would give `0`. `'12px'` is not a complete number, so `Number('12px')` is `NaN` and the answer is `null`.
- **Hints:**
  - **Hint 1:** Trim the text first, then check for an empty result before converting anything.
  - **Hint 2:** Convert with `Number(trimmed)` and test the result with `Number.isNaN(...)`.
  - **Hint 3:** Return `null` in the blank case and the NaN case, otherwise return the number.
- **Starter code:**

  ```js
  function parseAmount(text) {
    // TODO: return the number in the text, or null when it is blank or not a number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Totals Report

- **Difficulty:** Basic
- **Concepts:** parse, compute, format; an empty-input case
- **Problem description:** The input is text holding numbers separated by any mix of spaces and newlines. Write `summarizeNumbers` so that it returns a three-line report: `Count: <how many>`, `Sum: <total>`, `Average: <average with two decimals>`. If the text holds no numbers at all, return `No numbers` (an average of nothing would divide by zero).
- **Input:** `text`, a string of numbers separated by spaces and/or newlines, possibly with extra whitespace.
- **Output:** the three-line report joined with `\n`, or `No numbers`.
- **Constraints:** every non-empty piece is a valid number.
- **Example:**

  ```text
  Input:  summarizeNumbers('3 4 5')
  Output: 'Count: 3\nSum: 12\nAverage: 4.00'
  Input:  summarizeNumbers('1\n2')
  Output: 'Count: 2\nSum: 3\nAverage: 1.50'
  Input:  summarizeNumbers('  \n')
  Output: 'No numbers'
  ```

- **Explanation:** For `'3 4 5'` there are 3 numbers with a sum of 12, and `12 / 3` is `4`, shown as `4.00`. The whitespace-only text has no numbers, so the special answer is returned before any division.
- **Hints:**
  - **Hint 1:** Turn the newlines into spaces so there is one kind of separator, then cut at spaces.
  - **Hint 2:** Skip empty pieces while adding up, and count the pieces you keep.
  - **Hint 3:** After the loop, `if (count === 0) { return 'No numbers'; }`, then build the report with a template literal and `toFixed(2)`.
- **Starter code:**

  ```js
  function summarizeNumbers(text) {
    // TODO: return the Count, Sum and Average report, or "No numbers"
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Names With Spaces

- **Difficulty:** Basic
- **Concepts:** `lastIndexOf`, `slice`, building objects from lines
- **Problem description:** Each line of the input is a player's name followed by a score: `Ada Lovelace 90`. The name may contain spaces, so cutting at every space would break it. The score is whatever comes after the **last** space. Write `parseScoreLines` so that it returns an array of objects `{ name, score }`, with the score converted to a number. Blank lines are ignored.
- **Input:** `text`, lines separated by `\n`.
- **Output:** an array of `{ name: string, score: number }`, in input order.
- **Constraints:** every non-blank line has a name, at least one space, and a numeric score at the end.
- **Example:**

  ```text
  Input:  parseScoreLines('Ada Lovelace 90\nLinus 72\n')
  Output: [{ name: 'Ada Lovelace', score: 90 }, { name: 'Linus', score: 72 }]
  Input:  parseScoreLines('')
  Output: []
  ```

- **Explanation:** In `'Ada Lovelace 90'` the last space comes just before `90`. Everything before it is the name, and everything after it is the score text, which `Number` converts. The trailing newline leaves a blank piece, which is skipped.
- **Hints:**
  - **Hint 1:** Which space always separates the name from the score?
  - **Hint 2:** `lastIndexOf(' ')` gives that position, and `slice` cuts the two parts.
  - **Hint 3:** `name = line.slice(0, lastSpace)` and `score = Number(line.slice(lastSpace + 1))`, after trimming the line.
- **Starter code:**

  ```js
  function parseScoreLines(text) {
    // TODO: return an array of { name, score } objects, one per non-blank line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Key and Value Lines

- **Difficulty:** Basic
- **Concepts:** `indexOf`, splitting at the first `=`, building an object
- **Problem description:** A settings text has one `key=value` pair per line. Write `parseSettings` so that it returns an object with those pairs. Split at the **first** `=` only, because a value may contain more of them (a web address such as `http://x.com/?a=1`). Trim spaces around keys and values. Blank lines and lines with no `=` are ignored. Values stay strings.
- **Input:** `text`, lines separated by `\n`.
- **Output:** an object mapping each key to its value (a string).
- **Constraints:** every line that contains an `=` has a non-empty key. If a key appears twice, the later value wins.
- **Example:**

  ```text
  Input:  parseSettings('name=Ada\nage=36')
  Output: { name: 'Ada', age: '36' }
  Input:  parseSettings('url=http://x.com/?a=1\n')
  Output: { url: 'http://x.com/?a=1' }
  Input:  parseSettings(' mode = fast \n\nnoise')
  Output: { mode: 'fast' }
  ```

- **Explanation:** The first `=` in the `url` line separates the key from the value, and the second `=` belongs to the value. In the third example the blank line and the line `noise` (with no `=`) are skipped.
- **Hints:**
  - **Hint 1:** Find where the first `=` is in each line.
  - **Hint 2:** `indexOf('=')` returns `-1` when there is none. Keep the part before and the part after the position.
  - **Hint 3:** `settings[key] = value;` where `key = line.slice(0, at).trim()` and `value = line.slice(at + 1).trim()`.
- **Starter code:**

  ```js
  function parseSettings(text) {
    // TODO: return an object with one property per key=value line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Flag Parser

- **Difficulty:** Basic
- **Concepts:** command-line flags, `startsWith`, `indexOf`, objects
- **Problem description:** Command-line tools take **flags**: `--verbose` switches something on, and `--name=Ada` gives a value. Write `parseFlags` so that it receives the user's arguments and returns an object: a flag with no `=` gets the value `true`, and a flag with `=` gets the text after the **first** `=`. Arguments that do not start with `--` are ignored.
- **Input:** `args`, an array of strings.
- **Output:** an object of flags.
- **Constraints:** every flag has at least one character after `--`.
- **Example:**

  ```text
  Input:  parseFlags(['--verbose', '--name=Ada', 'file.txt'])
  Output: { verbose: true, name: 'Ada' }
  Input:  parseFlags([])
  Output: {}
  Input:  parseFlags(['--level=3=high'])
  Output: { level: '3=high' }
  ```

- **Explanation:** `file.txt` does not start with `--`, so it is skipped. `--verbose` has no `=`, so it becomes `true`. In the last example the first `=` ends the name `level`, and the rest, `3=high`, is the value.
- **Hints:**
  - **Hint 1:** First decide whether an argument is a flag at all.
  - **Hint 2:** Remove the leading `--` with `slice(2)`, then look for an `=` with `indexOf`.
  - **Hint 3:** If the position is `-1`, store `true` under the whole name; otherwise store the text after the `=` under the text before it.
- **Starter code:**

  ```js
  function parseFlags(args) {
    // TODO: return an object: --name becomes true, --name=value becomes "value"
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Option with a Value

- **Difficulty:** Basic
- **Concepts:** `indexOf` on an array, the argument after an option
- **Problem description:** Some tools take options whose value is the **next** argument, as in `node tool.js --count 5 --mode fast`. Write `getOptionValue` so that it looks for `optionName` in the arguments and returns the argument right after it. If the option is missing, or it is the last argument and has no value after it, return `fallback`.
- **Input:** `args` (an array of strings), `optionName` (a string such as `'--count'`) and `fallback` (any value).
- **Output:** the argument following the first occurrence of the option, or `fallback`.
- **Constraints:** the value is returned as the string it is; do not convert it.
- **Example:**

  ```text
  Input:  getOptionValue(['--count', '5', '--mode', 'fast'], '--count', '1')
  Output: '5'
  Input:  getOptionValue(['--mode', 'fast'], '--count', '1')
  Output: '1'
  Input:  getOptionValue(['--count'], '--count', '1')
  Output: '1'
  ```

- **Explanation:** In the first call `--count` is at index 0, so its value is at index 1. In the second the option is absent. In the third it is present but nothing follows it, so there is no value.
- **Hints:**
  - **Hint 1:** First find where the option is in the array.
  - **Hint 2:** `args.indexOf(optionName)` gives the position, or `-1` when it is absent.
  - **Hint 3:** If the position is `-1`, or `position + 1` is not less than `args.length`, return the fallback; otherwise return `args[position + 1]`.
- **Starter code:**

  ```js
  function getOptionValue(args, optionName, fallback) {
    // TODO: return the argument after optionName, or fallback when there is none
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Script Name from a Path

- **Difficulty:** Basic
- **Concepts:** `process.argv[1]`, `lastIndexOf`, `slice`, `Math.max`
- **Problem description:** Usage messages say `Usage: tool.js <file>`, using the script's **file name**, but `process.argv[1]` holds the whole path. Write `scriptNameFromPath` so that it returns the part after the last separator. Paths on Mac and Linux use `/`, and paths on Windows use `\`, so accept either. A path with no separator is already just a name.
- **Input:** `scriptPath`, a string.
- **Output:** the file name after the last `/` or `\`.
- **Constraints:** the path does not end with a separator.
- **Example:**

  ```text
  Input:  scriptNameFromPath('/home/you/tool.js')
  Output: 'tool.js'
  Input:  scriptNameFromPath('tool.js')
  Output: 'tool.js'
  Input:  scriptNameFromPath('C:\\Users\\Ada\\tool.js')    (a Windows path, each \ written \\ in code)
  Output: 'tool.js'
  ```

- **Explanation:** The name starts one position after the last separator. If there is no separator, `lastIndexOf` gives `-1`, and `-1 + 1` is `0`, so the slice starts at the beginning and keeps everything.
- **Hints:**
  - **Hint 1:** Find the position of the last `/` and the position of the last `\`.
  - **Hint 2:** In code, one backslash is written `'\\'`. Whichever position is larger is the real last separator (`Math.max`).
  - **Hint 3:** `scriptPath.slice(lastSeparator + 1)`
- **Starter code:**

  ```js
  function scriptNameFromPath(scriptPath) {
    // TODO: return the file name after the last / or \
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Rows for console.table

- **Difficulty:** Basic
- **Concepts:** `console.table`, array of objects
- **Problem description:** `console.table(rows)` draws an array of objects as a table: each object is a row, and each property name is a column. Write `printGradeTable` so that it receives a list of students, each with a name and a list of scores, and calls `console.table` **once** with an array of rows `{ name, average }`, where `average` is the mean of that student's scores (as a number, not rounded). Test it with `captureTables`, which returns what was passed to `console.table`.
- **Input:** `students`, an array of `{ name: string, scores: number[] }`, each with at least one score.
- **Output:** one call to `console.table` with the rows, in the same order. Nothing is returned.
- **Constraints:** call `console.table` once, even for an empty list.
- **Example:**

  ```text
  Input:  printGradeTable([{ name: 'Ada', scores: [90, 80] }, { name: 'Linus', scores: [70, 75] }])
  Table:  [{ name: 'Ada', average: 85 }, { name: 'Linus', average: 72.5 }]
  Input:  printGradeTable([])
  Table:  []
  ```

- **Explanation:** Ada's average is `(90 + 80) / 2 = 85` and Linus's is `(70 + 75) / 2 = 72.5`. The table gets one row per student, and the two column headings come from the property names `name` and `average`.
- **Hints:**
  - **Hint 1:** Build the array of rows first, then print it with a single call.
  - **Hint 2:** For each student, add up the scores with an inner loop and divide by `scores.length`.
  - **Hint 3:** `rows.push({ name: student.name, average: sum / student.scores.length });` then `console.table(rows);`
- **Starter code:**

  ```js
  function printGradeTable(students) {
    // TODO: call console.table once with rows of { name, average }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Pad a Table

- **Difficulty:** Basic
- **Concepts:** fixed-width columns, `padEnd`, `padStart`, header and rule
- **Problem description:** Write `formatScoreTable` so that it **returns** a text table. The first line is the header `Name` padded on the right to 10 characters followed by `Score` padded on the left to 5. The second line is a rule of 15 dashes. Then comes one line per record, built the same way: the name padded to 10 on the right, the score padded to 5 on the left. Lines are joined with `\n`, with no newline at the end.
- **Input:** `records`, an array of `{ name: string, score: number }`.
- **Output:** the table as one string.
- **Constraints:** names are at most 10 characters and scores at most 5 characters.
- **Example:**

  ```text
  Input:  formatScoreTable([{ name: 'Ada', score: 90 }, { name: 'Grace', score: 100 }])
  Output: 'Name      Score\n---------------\nAda          90\nGrace       100'
          (as lines:)
          Name      Score
          ---------------
          Ada          90
          Grace       100
  Input:  formatScoreTable([])
  Output: 'Name      Score\n---------------'
  ```

- **Explanation:** Every line is 15 characters wide, 10 for the name column and 5 for the score column, so the right edges of the scores line up under `Score`.
- **Hints:**
  - **Hint 1:** Every row is built by the same rule, including the header, so one expression can serve all of them.
  - **Hint 2:** `padEnd(10)` for the name, `padStart(5)` for the score (convert a number with `String(...)` first).
  - **Hint 3:** Start `lines` with the header and `'-'.repeat(15)`, push a row for each record, and `join('\n')`.
- **Starter code:**

  ```js
  function formatScoreTable(records) {
    // TODO: return the header, a rule of dashes and one padded row per record
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Header Count

- **Difficulty:** Basic
- **Concepts:** an input format with a count line, `Number`, a counted loop
- **Problem description:** Many challenge inputs start with a line that says **how many lines follow**. Write `sumCountedNumbers` so that it reads such a text: the first line holds a number `n`, and the next `n` lines each hold one number. Return the sum of those `n` numbers as a string. Lines after the `n`-th are ignored, and blank lines and surrounding spaces should not matter.
- **Input:** `text`, the whole input as one string.
- **Output:** the sum, as a string.
- **Constraints:** `0 <= n`, and the text holds at least `n` number lines after the count.
- **Example:**

  ```text
  Input:  sumCountedNumbers('3\n10\n20\n30\n')
  Output: '60'
  Input:  sumCountedNumbers('0\n')
  Output: '0'
  Input:  sumCountedNumbers('2\n5\n7\n999\n')
  Output: '12'
  ```

- **Explanation:** In the first example the header says 3, so the three following lines are added. In the last example the header says 2, so `999` is beyond the counted lines and is ignored.
- **Hints:**
  - **Hint 1:** Split into lines and throw away the blank ones, as in Problem 17.
  - **Hint 2:** The first line is the count: convert it with `Number`. The counted lines start at index 1.
  - **Hint 3:** `for (let i = 1; i <= n; i += 1) { sum = sum + Number(lines[i]); }`, then `return String(sum);`
- **Starter code:**

  ```js
  function sumCountedNumbers(text) {
    // TODO: read the count from the first line, add the next that many numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Dot-Leader Invoice

- **Difficulty:** Intermediate
- **Concepts:** data to aligned text, computed gaps, a running total
- **Problem description:** Write `buildInvoice` so that it **returns** an invoice as text. Each item is one line: its name, enough dots, and its price written as `$` plus two decimals, so the line is exactly `width` characters long. After the items comes a rule of `width` dashes, and then a `TOTAL` line built the same way with the sum of the prices. Lines are joined with `\n`, with no newline at the end. (You solved the dots part for one line in Problem 12.)
- **Input:** `items`, an array of `{ name: string, price: number }`, and `width`, a whole number.
- **Output:** the invoice as one string.
- **Constraints:** every line fits with at least one dot. Prices are multiples of `0.25` so the totals are exact. An empty `items` array is allowed.
- **Example:**

  ```text
  Input:  buildInvoice([{ name: 'Tea', price: 2.5 }, { name: 'Cake', price: 4 }], 20)
  Output: 'Tea............$2.50\nCake...........$4.00\n--------------------\nTOTAL..........$6.50'
  Input:  buildInvoice([], 14)
  Output: '--------------\nTOTAL....$0.00'
  ```

- **Explanation:** In the first line, `Tea` (3) and `$2.50` (5) leave `20 - 3 - 5 = 12` dots. The total is `2.5 + 4 = 6.5`, shown as `$6.50`. With no items, the total is `$0.00` and only the rule and the `TOTAL` line remain.
- **Hints:**
  - **Hint 1:** The item lines and the total line follow the same rule, so write that rule once as a small helper function.
  - **Hint 2:** Add each price to a running total while building the item lines.
  - **Hint 3:** `lines.push(dotLine(item.name, '$' + item.price.toFixed(2), width))` for each item, then the rule, then the `TOTAL` line, then `join('\n')`.
- **Starter code:**

  ```js
  function buildInvoice(items, width) {
    // TODO: return item lines with dot leaders, a rule, and a TOTAL line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Auto-Width Table

- **Difficulty:** Intermediate
- **Concepts:** measuring column widths, `padEnd`, nested loops over rows and columns
- **Problem description:** In Problem 29 the column widths were fixed. Real tables measure their data. Write `formatTable` so that it receives rows of strings (the first row is the header) and **returns** a text table in which each column is as wide as its longest cell. In each line the cells are padded on the right to their column width and joined with `' | '`, **except the last column, which is not padded** (so lines have no trailing spaces). After the header comes a rule: one run of dashes per column, as wide as the column, joined with `'-+-'`.
- **Input:** `rows`, an array of arrays of non-empty strings. All rows have the same length, and there is at least the header row.
- **Output:** the table as one string, lines joined with `\n`.
- **Constraints:** at least one column.
- **Example:**

  ```text
  Input:  formatTable([['Name', 'Qty'], ['Apple', '3'], ['Fig', '12']])
  Output: 'Name  | Qty\n------+----\nApple | 3\nFig   | 12'
          (as lines:)
          Name  | Qty
          ------+----
          Apple | 3
          Fig   | 12
  Input:  formatTable([['Solo']])
  Output: 'Solo\n----'
  ```

- **Explanation:** Column 0 holds `Name`, `Apple` and `Fig`, so its width is 5 (the length of `Apple`). Column 1 is 3 wide (`Qty`). The rule is `-----` and `---` joined with `-+-`, giving `------+----`.
- **Hints:**
  - **Hint 1:** Do it in two passes: first measure every column, then build the lines.
  - **Hint 2:** For each column index, loop over all rows and keep the largest `cell.length`.
  - **Hint 3:** When building a line, pad every cell except the last with `padEnd(widths[col])`, collect the cells in an array, and `join(' | ')`. After row 0, add the rule built with `'-'.repeat(width)` and `join('-+-')`.
- **Starter code:**

  ```js
  function formatTable(rows) {
    // TODO: measure each column, then return the padded table with a rule under the header
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Thousands Separators

- **Difficulty:** Intermediate
- **Concepts:** grouping digits by hand, building a string from the right
- **Problem description:** Large numbers are easier to read with commas: `1234567` becomes `1,234,567`. Write `addThousandsSeparators` so that it **returns** that text for a non-negative whole number, **without** using `toLocaleString` (the point is to work out the grouping yourself). Walk through the digits from the right, and put a comma before every group of three.
- **Input:** `number`, a whole number.
- **Output:** a string with commas between groups of three digits.
- **Constraints:** `0 <= number < 1000000000000000`.
- **Example:**

  ```text
  Input:  addThousandsSeparators(1234567)
  Output: '1,234,567'
  Input:  addThousandsSeparators(999)
  Output: '999'
  Input:  addThousandsSeparators(1000)
  Output: '1,000'
  Input:  addThousandsSeparators(0)
  Output: '0'
  ```

- **Explanation:** Reading `1234567` from the right in groups of three gives `567`, `234` and `1`. A comma goes between groups, and never at the very start.
- **Hints:**
  - **Hint 1:** Work on the digits as text: `String(number)`.
  - **Hint 2:** Loop from the last character to the first, building the result by putting each new digit in **front** of what you have. Count digits since the last comma.
  - **Hint 3:** Before adding a digit, if the count is already 3, put a comma in front and reset the count to 0; then put the digit in front and add 1 to the count.
- **Starter code:**

  ```js
  function addThousandsSeparators(number) {
    // TODO: return the number as text with a comma before every group of three digits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Clock Text

- **Difficulty:** Intermediate
- **Concepts:** `Math.floor`, `%`, `padStart(2, '0')`
- **Problem description:** A timer shows elapsed time as `HH:MM:SS`, with every part padded to at least two digits with zeros. Write `formatClock` so that it **returns** that text for a number of seconds. Work out the hours, the minutes left over, and the seconds left over, then pad each with a zero in front. Hours may exceed 99, in which case they simply show all their digits.
- **Input:** `totalSeconds`, a whole number of seconds.
- **Output:** a string such as `'01:02:05'`.
- **Constraints:** `0 <= totalSeconds < 1000000`.
- **Example:**

  ```text
  Input:  formatClock(3725)
  Output: '01:02:05'
  Input:  formatClock(0)
  Output: '00:00:00'
  Input:  formatClock(86399)
  Output: '23:59:59'
  Input:  formatClock(360000)
  Output: '100:00:00'
  ```

- **Explanation:** `3725` seconds is 1 hour (3600) with 125 seconds left, which is 2 minutes (120) with 5 seconds left: `01:02:05`. Padding never cuts, so 100 hours shows as `100`.
- **Hints:**
  - **Hint 1:** How many whole hours fit into `totalSeconds`? Use division and `Math.floor`.
  - **Hint 2:** The remainder operator `%` gives what is left after the hours. Repeat the idea for minutes and seconds.
  - **Hint 3:** `String(part).padStart(2, '0')` for each of the three parts, joined with `:` in a template literal.
- **Starter code:**

  ```js
  function formatClock(totalSeconds) {
    // TODO: return the time as HH:MM:SS with zero padding
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Print Once

- **Difficulty:** Intermediate
- **Concepts:** one `console.log` call versus many, counting operations
- **Problem description:** **Compare two versions and count.** Version A prints each line with its own `console.log` call, so for 3 lines it makes 3 calls. Version B joins the lines with `\n` and prints the result with **one** call. The terminal output looks the same, but every call is a separate write to the output stream, so for a large output one big write is usually much faster than thousands of small ones (exact timings depend on your computer and terminal). Write `printAllAtOnce` as version B. Test it with `captureConsole(...).logs`, whose length is the number of calls.
- **Input:** `lines`, an array of strings.
- **Output:** exactly one `console.log` call, whose text is the lines joined by `\n`. Nothing is returned.
- **Constraints:** an empty array still makes one call, printing an empty line.
- **Example:**

  ```text
  Input:  printAllAtOnce(['a', 'b', 'c'])
  Calls:  1 call, with the text 'a\nb\nc'
  Input:  printAllAtOnce([])
  Calls:  1 call, with the text ''
  ```

- **Explanation:** `['a', 'b', 'c'].join('\n')` is the single string `'a\nb\nc'`. When printed it shows three lines, but it was handed to `console.log` in one piece. Version A would make 3 calls for the same picture.
- **Hints:**
  - **Hint 1:** Build one string that already contains all the line breaks.
  - **Hint 2:** An array method joins elements with a separator you choose.
  - **Hint 3:** `console.log(lines.join('\n'));`
- **Starter code:**

  ```js
  function printAllAtOnce(lines) {
    // TODO: print all the lines with a single console.log call
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: CSV with a Header

- **Difficulty:** Intermediate
- **Concepts:** header row to object keys, `split(',')`, records
- **Problem description:** **CSV** (comma-separated values) is a plain-text table: the first line names the columns, and every other line is one record with its values separated by commas. Write `parseCsvRecords` so that it returns an array of objects, one per record, using the header names as the property names. Trim spaces around every cell, skip blank lines, and keep every value as a string.
- **Input:** `text`, a CSV text.
- **Output:** an array of objects, in input order. A text with only a header, or an empty text, gives `[]`.
- **Constraints:** no cell contains a comma or a quote, and every record has as many cells as the header.
- **Example:**

  ```text
  Input:  parseCsvRecords('name,age\nAda,36\nLinus,54\n')
  Output: [{ name: 'Ada', age: '36' }, { name: 'Linus', age: '54' }]
  Input:  parseCsvRecords('id,title\n')
  Output: []
  Input:  parseCsvRecords(' a , b \n 1 , 2 ')
  Output: [{ a: '1', b: '2' }]
  ```

- **Explanation:** The first line gives the keys `name` and `age`. Each later line is cut at the commas, and cell number `col` goes under header number `col`. The values stay strings (`'36'`), because the file does not say that `age` is a number.
- **Hints:**
  - **Hint 1:** First collect the non-blank lines. The first one is special.
  - **Hint 2:** Cut the header line at commas to get the list of keys, trimming each.
  - **Hint 3:** For every other line, make an empty object and for each column index set `record[headers[col]] = cells[col].trim();`.
- **Starter code:**

  ```js
  function parseCsvRecords(text) {
    // TODO: return an array of objects, one per CSV record, keyed by the header names
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Several Test Cases

- **Difficulty:** Intermediate
- **Concepts:** the multi-case input format, a moving line pointer
- **Problem description:** Challenge sites often give **several independent test cases** in one input. The first line holds the number of cases `T`. Each case takes two lines: a line with `n`, and a line with `n` integers. Write `solveTestCases` so that it returns one output line per case, `Case #<number>: <largest integer>`, with cases numbered from 1, joined by `\n`.
- **Input:** `text`, the whole input.
- **Output:** the result lines joined with `\n` (no trailing newline); the empty string when `T` is 0.
- **Constraints:** `n >= 1` for every case, numbers may be negative, and extra spaces or a trailing newline may appear.
- **Example:**

  ```text
  Input:  solveTestCases('2\n3\n4 9 2\n2\n-5 -1\n')
  Output: 'Case #1: 9\nCase #2: -1'
  Input:  solveTestCases('0\n')
  Output: ''
  Input:  solveTestCases('1\n1\n7\n')
  Output: 'Case #1: 7'
  ```

- **Explanation:** The first line says 2 cases. Case 1 has `n = 3` and the numbers `4 9 2`, whose largest is 9. Case 2 has `n = 2` and `-5 -1`, whose largest is `-1` (start from the first number, not from 0).
- **Hints:**
  - **Hint 1:** Clean the lines first (trim, drop blanks) so the structure is easy to index.
  - **Hint 2:** Keep a position that starts at 1 and moves forward by 2 after each case.
  - **Hint 3:** For each case, read `n` at `lines[position]`, the numbers from `lines[position + 1]`, and start `best` from the first number.
- **Starter code:**

  ```js
  function solveTestCases(text) {
    // TODO: return "Case #i: largest" for each test case, joined by newlines
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Blank-Line Groups

- **Difficulty:** Intermediate
- **Concepts:** groups separated by blank lines, running total, reset
- **Problem description:** Some inputs come in **groups**: lines of numbers, with a blank line between one group and the next. (Each group might be the calories one person is carrying.) Write `largestGroupTotal` so that it returns the biggest group total, as a string. Add the numbers of a group together, compare the total when the group ends, and start again after a blank line.
- **Input:** `text`, groups of positive whole numbers, one per line, separated by blank lines. The text may or may not end with a newline.
- **Output:** the largest group total, as a string.
- **Constraints:** every number is positive, and there is at least one group.
- **Example:**

  ```text
  Input:  largestGroupTotal('1\n2\n\n10\n\n3\n4\n5\n')
  Output: '12'
  Input:  largestGroupTotal('5\n')
  Output: '5'
  Input:  largestGroupTotal('7\n\n7')
  Output: '7'
  ```

- **Explanation:** The groups in the first example are `1 + 2 = 3`, `10`, and `3 + 4 + 5 = 12`, so the largest is 12. In the third example the last group has no blank line after it, so the total must also be checked **after** the loop.
- **Hints:**
  - **Hint 1:** Keep two boxes: the total of the current group, and the best total so far.
  - **Hint 2:** A blank line ends a group: compare, then reset the current total to 0.
  - **Hint 3:** After the loop, compare the current total once more, because the last group may not be followed by a blank line.
- **Starter code:**

  ```js
  function largestGroupTotal(text) {
    // TODO: return the largest group total, as a string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Stop at Zero

- **Difficulty:** Intermediate
- **Concepts:** a sentinel (stop marker), `break`, early exit
- **Problem description:** Some inputs have no count line. Instead, a special **sentinel** value tells the program to stop reading. Write `sumUntilZero` so that it reads one number per line and adds them up until it meets a line holding `0`. The zero line, and everything after it, is ignored. If there is no zero, every number is added. Blank lines are ignored. Return the sum as a string.
- **Input:** `text`, one number per line.
- **Output:** the sum of the numbers before the first zero, as a string.
- **Constraints:** every non-blank line is a valid number.
- **Example:**

  ```text
  Input:  sumUntilZero('5\n7\n0\n100\n')
  Output: '12'
  Input:  sumUntilZero('4\n6\n')
  Output: '10'
  Input:  sumUntilZero('0\n9\n')
  Output: '0'
  ```

- **Explanation:** In the first example `5 + 7 = 12`, and the `0` ends the reading, so `100` never counts. In the second there is no zero, so both lines count. In the third the very first line is the zero.
- **Hints:**
  - **Hint 1:** Loop over the lines and decide for each one: blank, the stop marker, or a number to add.
  - **Hint 2:** `continue` skips a blank line, and `break` leaves the loop at the sentinel.
  - **Hint 3:** `const value = Number(clean); if (value === 0) { break; } sum = sum + value;`
- **Starter code:**

  ```js
  function sumUntilZero(text) {
    // TODO: add the numbers before the first 0 line and return the sum as a string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Round-Trip JSON

- **Difficulty:** Intermediate
- **Concepts:** `JSON.parse`, reshaping data, `JSON.stringify` with indentation
- **Problem description:** **JSON** is the standard text format for data. Write `reshapeJson` so that it takes JSON text holding an array of people, `{ first, last, age }`, and **returns** JSON text for an array of `{ fullName, isAdult }`: the first and last name joined by a space, and `isAdult` true when the age is 18 or more. Print it in the readable form with two-space indentation (`JSON.stringify(value, null, 2)`).
- **Input:** `jsonText`, a valid JSON string.
- **Output:** a pretty-printed JSON string (with newlines).
- **Constraints:** the input is always valid JSON of the described shape, and may be an empty array.
- **Example:**

  ```text
  Input:  reshapeJson('[{"first":"Ada","last":"Lovelace","age":36}]')
  Output: the text of these lines (joined by \n):
          [
            {
              "fullName": "Ada Lovelace",
              "isAdult": true
            }
          ]
  Input:  reshapeJson('[]')
  Output: '[]'
  ```

- **Explanation:** `JSON.parse` turns the text into an array of objects. Each object is replaced by a new one with the two new properties, and `JSON.stringify` turns the new array back into text. The third argument, `2`, asks for two spaces of indentation per level.
- **Hints:**
  - **Hint 1:** Three steps: parse the text, build the new array, stringify it.
  - **Hint 2:** Build each new object with `fullName: person.first + ' ' + person.last` and `isAdult: person.age >= 18`.
  - **Hint 3:** `return JSON.stringify(result, null, 2);`
- **Starter code:**

  ```js
  function reshapeJson(jsonText) {
    // TODO: parse the JSON, build { fullName, isAdult } objects, return pretty JSON text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Word Counts Report

- **Difficulty:** Medium
- **Concepts:** text to counts to a sorted report, objects as counters
- **Problem description:** Write `wordCountReport` so that it counts how many times each word appears in a text and **returns** a report with one line per word, `<word>: <count>`, in alphabetical order. Words are separated by spaces and/or newlines, and capital letters do not matter (`The` and `the` are the same word). Use an object to keep the counts, then sort its keys.
- **Input:** `text`, a string of words made of letters.
- **Output:** the report lines joined with `\n`; the empty string for a text with no words.
- **Constraints:** words are separated by spaces and newlines only. Check the word `constructor` too: it is an ordinary word here, even though every object already knows a property of that name.
- **Example:**

  ```text
  Input:  wordCountReport('the cat The dog\nthe end')
  Output: 'cat: 1\ndog: 1\nend: 1\nthe: 3'
  Input:  wordCountReport('')
  Output: ''
  Input:  wordCountReport('constructor constructor')
  Output: 'constructor: 2'
  ```

- **Explanation:** After lowercasing, `the` appears three times and every other word once. The keys are sorted, so `cat` comes before `dog`. The last example would break a careless solution: the lookup `counts['constructor']` finds a built-in function instead of "not counted yet".
- **Hints:**
  - **Hint 1:** Make everything lowercase and cut into words first, skipping empty pieces.
  - **Hint 2:** To ask whether the object **itself** already has a key, use `Object.hasOwn(counts, word)`. Then add 1, or start at 1.
  - **Hint 3:** `Object.keys(counts).sort()` gives the words in alphabetical order; build one line per word and `join('\n')`.
- **Starter code:**

  ```js
  function wordCountReport(text) {
    // TODO: count the words (ignoring capitals) and return "word: count" lines in alphabetical order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Command Stream

- **Difficulty:** Medium
- **Concepts:** one command per line, a running state, `if / else if` dispatch
- **Problem description:** Write `runCommands` so that it runs a little program given as text, one command per line, with a running total that starts at 0. `ADD n` adds `n`, `SUB n` subtracts `n`, `RESET` sets the total back to 0, and `SHOW` records the line `Total: <total>` in the output. Any other command records `Unknown command: ` followed by the whole trimmed line. Blank lines are ignored. Return the recorded lines joined with `\n`.
- **Input:** `text`, one command per line.
- **Output:** the recorded lines joined by `\n`; the empty string if nothing was recorded.
- **Constraints:** `ADD` and `SUB` are always followed by a number. Commands are case-sensitive and written in capitals.
- **Example:**

  ```text
  Input:  runCommands('ADD 5\nADD 3\nSHOW\nSUB 2\nSHOW\nRESET\nSHOW\nJUMP\n')
  Output: 'Total: 8\nTotal: 6\nTotal: 0\nUnknown command: JUMP'
  Input:  runCommands('ADD 1\n')
  Output: ''
  ```

- **Explanation:** The total goes 5, 8 (first `SHOW` prints 8), 6 (second `SHOW`), then `RESET` makes it 0 (third `SHOW`), and `JUMP` is not a command. In the second example nothing ever asks to show the total, so nothing is recorded.
- **Hints:**
  - **Hint 1:** Keep the total in a `let` box and the recorded lines in an array.
  - **Hint 2:** Cut each line at its first space: the first piece is the command and the second is the argument.
  - **Hint 3:** One `if` / `else if` per command, and a final `else` for the unknown ones.
- **Starter code:**

  ```js
  function runCommands(text) {
    // TODO: run ADD, SUB, RESET and SHOW commands, and report unknown ones
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Histogram

- **Difficulty:** Medium
- **Concepts:** counting into an array, labelled text bars
- **Problem description:** Write `buildHistogram` so that it counts how often each value from 1 to `maxValue` appears in a text of whole numbers, and **returns** one line per value: the value, ` | `, a bar of `#` characters as long as the count, a space, and the count in parentheses, such as `3 | ### (3)`. Values with a count of 0 still get a line (with an empty bar). The numbers are separated by spaces and/or newlines.
- **Input:** `text` (numbers separated by whitespace, possibly empty) and `maxValue` (a whole number, at least 1).
- **Output:** `maxValue` lines joined with `\n`, in order from 1 to `maxValue`.
- **Constraints:** every number in the text is between 1 and `maxValue`.
- **Example:**

  ```text
  Input:  buildHistogram('1 3 3 2 3 1', 3)
  Output: '1 | ## (2)\n2 | # (1)\n3 | ### (3)'
  Input:  buildHistogram('', 2)
  Output: '1 |  (0)\n2 |  (0)'
  ```

- **Explanation:** In the first example `1` appears twice, `2` once and `3` three times. In the second example nothing appears, so each line has an empty bar: the text is `1 | ` followed by ` (0)`, which leaves two spaces in a row.
- **Hints:**
  - **Hint 1:** Keep one counter per value, in an array of `maxValue` zeros. Value `v` uses index `v - 1`.
  - **Hint 2:** Parse the numbers first (skip empty pieces), and add 1 to the right counter for each.
  - **Hint 3:** Then build each line with `'#'.repeat(count)` in a template literal, and `join('\n')`.
- **Starter code:**

  ```js
  function buildHistogram(text, maxValue) {
    // TODO: count each value from 1 to maxValue and return one bar line per value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Mini Calculator

- **Difficulty:** Medium
- **Concepts:** argument validation, ordered checks, dispatch on a word
- **Problem description:** A tool is run as `node calc.js add 3 4`. Write `calculateFromArgs` so that it receives the user's arguments and **returns** the text to print. The three arguments are an operation (`add`, `sub`, `mul` or `div`) and two numbers. Check things **in this order**, and return the first message that applies: (1) not exactly 3 arguments: `Usage: calc <add|sub|mul|div> <a> <b>`; (2) a number argument that is not a number: `Error: not a number: <that argument>` (check the first number, then the second); (3) an unknown operation: `Unknown operation: <operation>`; (4) division by zero: `Error: cannot divide by zero`. Otherwise return the result as text.
- **Input:** `args`, an array of strings.
- **Output:** a string.
- **Constraints:** an argument is never blank.
- **Example:**

  ```text
  Input:  calculateFromArgs(['add', '3', '4'])
  Output: '7'
  Input:  calculateFromArgs(['div', '7', '2'])
  Output: '3.5'
  Input:  calculateFromArgs(['div', '1', '0'])
  Output: 'Error: cannot divide by zero'
  Input:  calculateFromArgs(['pow', '2', '3'])
  Output: 'Unknown operation: pow'
  Input:  calculateFromArgs(['add', 'x', '4'])
  Output: 'Error: not a number: x'
  ```

- **Explanation:** The first two calls pass every check and compute. The third passes checks 1 to 3 and fails the last. The fourth has valid numbers but an operation the tool does not know. The last has a word where the first number should be.
- **Hints:**
  - **Hint 1:** Write the checks as a sequence of early `return`s, in the order given.
  - **Hint 2:** Convert both numbers with `Number` and test each with `Number.isNaN`.
  - **Hint 3:** After the checks, one `if` / `else if` per operation, and `return String(result)`.
- **Starter code:**

  ```js
  function calculateFromArgs(args) {
    // TODO: validate the arguments in order, then compute and return the result as text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Report Card

- **Difficulty:** Medium
- **Concepts:** parsing records, averages, grades, aligned report lines
- **Problem description:** Each input line is a student's name followed by test scores: `Ada 90 95 100`. Write `buildReportCard` so that it **returns** a report with one line per student: the name padded on the right to 8 characters, the average with one decimal padded on the left to 6, two spaces, and a letter grade. After the student lines add `Best: <name>`, naming the student with the highest average (the first one if there is a tie). A grade is `A` for an average of 90 or more, `B` for 80 or more, `C` for 70 or more, and `D` otherwise. Pick the grade from the exact average, not from the rounded text. With no students at all, return `No students`.
- **Input:** `text`, lines separated by `\n`, possibly with blank lines.
- **Output:** the report lines joined by `\n`.
- **Constraints:** names are single words of at most 8 characters, and every student has at least one score.
- **Example:**

  ```text
  Input:  buildReportCard('Ada 90 95 100\nLinus 70 75\nGrace 85 80 90\n')
  Output: (lines joined by \n)
          Ada       95.0  A
          Linus     72.5  C
          Grace     85.0  B
          Best: Ada
  Input:  buildReportCard('\n')
  Output: 'No students'
  ```

- **Explanation:** Ada's scores average `285 / 3 = 95`, Linus's `145 / 2 = 72.5`, and Grace's `255 / 3 = 85`. The highest average is Ada's.
- **Hints:**
  - **Hint 1:** Handle one line at a time: cut it into pieces, the first is the name, the rest are numbers.
  - **Hint 2:** Keep the best average and its name in two `let` boxes, updating them only on a strictly higher average.
  - **Hint 3:** `name.padEnd(8) + average.toFixed(1).padStart(6) + '  ' + grade` builds each line.
- **Starter code:**

  ```js
  function buildReportCard(text) {
    // TODO: return one formatted line per student, then a Best line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Sort Numerically

- **Difficulty:** Medium
- **Concepts:** numbers from text, `sort` with a comparison function
- **Problem description:** **Predict first:** what does `[10, 9, 1].sort()` return? Without help, `sort` compares the items **as text**, so `'10'` comes before `'9'` (the character `1` is smaller than `9`). Write `sortedNumbersLine` so that it reads numbers from a text (separated by spaces and/or newlines), sorts them **numerically** from smallest to largest, and returns them as one line separated by single spaces. For this problem, `sort` is the right tool; give it a comparison function.
- **Input:** `text`, numbers separated by whitespace, possibly empty. Negative numbers are allowed.
- **Output:** the sorted numbers joined by single spaces; the empty string if there are none.
- **Constraints:** every non-empty piece is a valid whole number.
- **Example:**

  ```text
  Input:  sortedNumbersLine('10 9 1 25')
  Output: '1 9 10 25'
  Input:  sortedNumbersLine('-3 2 -10')
  Output: '-10 -3 2'
  Input:  sortedNumbersLine('')
  Output: ''
  ```

- **Explanation:** Converted to numbers, `10 9 1 25` sort to `1 9 10 25`. A text-based sort would have given `1 10 25 9`. A comparison function `(a, b) => a - b` returns a negative number when `a` should come first, which sorts numbers from smallest to largest.
- **Hints:**
  - **Hint 1:** First parse into an array of numbers, skipping empty pieces.
  - **Hint 2:** `numbers.sort((a, b) => a - b)` sorts in place, numerically.
  - **Hint 3:** `numbers.join(' ')` makes the output line.
- **Starter code:**

  ```js
  function sortedNumbersLine(text) {
    // TODO: parse the numbers, sort them numerically, return them joined by spaces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Validation Messages

- **Difficulty:** Medium
- **Concepts:** line numbers, checking input, reporting problems without crashing
- **Problem description:** Before a program uses its input, it should check it and say **which line** is wrong. Write `checkNumberLines` so that it examines a text that should contain one number per line, and returns an array of messages, one for each bad line, in line order. A line that is empty (after trimming) gives `Line <n>: line is empty`. A line that is not empty and not a number gives `Line <n>: "<line>" is not a number`, where `<line>` is the trimmed text. Line numbers start at 1. The final newline at the very end of the text is not a line of its own. If everything is fine, return an empty array.
- **Input:** `text`, a string.
- **Output:** an array of message strings.
- **Constraints:** none beyond the above; any text is allowed.
- **Example:**

  ```text
  Input:  checkNumberLines('5\nabc\n7')
  Output: ['Line 2: "abc" is not a number']
  Input:  checkNumberLines('1\n\n3\n')
  Output: ['Line 2: line is empty']
  Input:  checkNumberLines('1\n2\n')
  Output: []
  ```

- **Explanation:** In the first example only line 2 fails the number test. In the second, line 2 is blank, and the empty piece after the final newline is not counted as line 4. In the third every line is a number.
- **Hints:**
  - **Hint 1:** Split into lines, and remove the last piece if it is empty because the text ended with a newline.
  - **Hint 2:** Loop with an index, because the message needs the line number (`i + 1`).
  - **Hint 3:** Check for the empty line **before** converting (`Number('')` is `0`), then use `Number.isNaN(Number(clean))`.
- **Starter code:**

  ```js
  function checkNumberLines(text) {
    // TODO: return a message for every line that is empty or not a number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Nested Inventory Printer

- **Difficulty:** Medium
- **Concepts:** nested data to indented text, `Object.entries`, aggregation
- **Problem description:** An inventory is an object whose keys are categories and whose values are arrays of items `{ name, qty }`. Write `formatInventory` so that it **returns** a text report. Each category gets a header line `<category> (<total quantity> items):`, followed by one line per item, indented by two spaces: `  - <name> x<qty>`. Categories appear in the object's order, and items in their array order. A category with no items has only its header (with a total of 0). An empty inventory gives the empty string.
- **Input:** `inventory`, an object mapping category names to arrays of `{ name: string, qty: number }`.
- **Output:** the report lines joined by `\n`.
- **Constraints:** quantities are non-negative whole numbers.
- **Example:**

  ```text
  Input:  formatInventory({ fruit: [{ name: 'apple', qty: 3 }, { name: 'pear', qty: 2 }], veg: [{ name: 'kale', qty: 1 }] })
  Output: (lines joined by \n)
          fruit (5 items):
            - apple x3
            - pear x2
          veg (1 items):
            - kale x1
  Input:  formatInventory({ toys: [] })
  Output: 'toys (0 items):'
  ```

- **Explanation:** The fruit total is `3 + 2 = 5`. Its items appear underneath with two spaces of indentation, then the next category starts at the left edge again.
- **Hints:**
  - **Hint 1:** The outer loop is over categories, and an inner loop is over that category's items.
  - **Hint 2:** `Object.entries(inventory)` gives `[category, items]` pairs in order.
  - **Hint 3:** Compute the category total with an inner loop first, push the header line, then push one `  - name xqty` line per item.
- **Starter code:**

  ```js
  function formatInventory(inventory) {
    // TODO: return a header line per category and an indented line per item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Handle One Line at a Time

- **Difficulty:** Medium
- **Concepts:** a handler that remembers state between lines, closures, `readline` events
- **Problem description:** With `readline`, your code receives input **one line at a time**, through a function that is called again for every line, so anything that must be remembered between lines has to live outside that function. Write `makeRunningTotal` so that it **returns a handler function**. The handler takes one line of text: a number adds to a running total and returns `Total: <total>`; the line `reset` sets the total back to 0 and returns `Total reset`; a blank line returns `null` (nothing to print). Each handler made by `makeRunningTotal()` keeps its own total.
- **Input:** `makeRunningTotal()` takes nothing. The handler takes `line`, a string.
- **Output:** `makeRunningTotal()` returns a function; the function returns a string or `null`.
- **Constraints:** every line is `reset`, blank, or a valid number.
- **Example:**

  ```text
  const handle = makeRunningTotal();
  handle('5')      returns 'Total: 5'
  handle('7')      returns 'Total: 12'
  handle('reset')  returns 'Total reset'
  handle('4')      returns 'Total: 4'
  handle('')       returns null
  const other = makeRunningTotal();
  other('1')       returns 'Total: 1'      (separate total)
  ```

- **Explanation:** The total is a box created once, inside `makeRunningTotal`, and the returned function can still read and change it every time it is called (this is the closure idea from the scope lesson). A second call to `makeRunningTotal` creates a second box.
- **Hints:**
  - **Hint 1:** Where must the `total` box be created so that it survives from one line to the next, and so that each handler has its own?
  - **Hint 2:** Create it with `let` inside `makeRunningTotal`, before the handler, and declare the handler inside too.
  - **Hint 3:** `return handleLine;` hands the handler back. Inside it, decide between blank, `reset` and a number.
- **Starter code:**

  ```js
  function makeRunningTotal() {
    // TODO: create the running total, and return a function that handles one line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Full Command-Line Tool

- **Difficulty:** Medium
- **Concepts:** arguments plus stdin text in, stdout, stderr and an exit code out
- **Problem description:** Put everything together in a small statistics tool run as `node stats.js --sum`, with the numbers on standard input. Write `runStatsTool` so that it receives the user's arguments and the input text, and **returns** an object `{ stdout, stderr, exitCode }` that describes the tool's output, so a test can check all three. Rules, in this order: (1) the first argument must be `--sum`, `--max`, `--min` or `--average`, otherwise return `stderr: 'Usage: stats --sum|--max|--min|--average'`; (2) the input holds numbers separated by spaces and/or newlines, and if a piece is not a number, return `stderr: 'Error: "<piece>" is not a number'` for the first bad piece; (3) if there are no numbers, return `stderr: 'Error: no numbers in input'`. Every failure has `stdout: ''` and `exitCode: 1`. On success, `stdout` is the result as text (`--average` with two decimals), `stderr` is `''` and `exitCode` is `0`.
- **Input:** `args` (an array of strings) and `inputText` (a string).
- **Output:** an object `{ stdout: string, stderr: string, exitCode: number }`.
- **Constraints:** only the first argument is looked at.
- **Example:**

  ```text
  Input:  runStatsTool(['--sum'], '3 4 5\n')
  Output: { stdout: '12', stderr: '', exitCode: 0 }
  Input:  runStatsTool(['--average'], '1 2\n')
  Output: { stdout: '1.50', stderr: '', exitCode: 0 }
  Input:  runStatsTool(['--max'], '4 x 9')
  Output: { stdout: '', stderr: 'Error: "x" is not a number', exitCode: 1 }
  Input:  runStatsTool([], '1 2')
  Output: { stdout: '', stderr: 'Usage: stats --sum|--max|--min|--average', exitCode: 1 }
  Input:  runStatsTool(['--min'], '  \n')
  Output: { stdout: '', stderr: 'Error: no numbers in input', exitCode: 1 }
  ```

- **Explanation:** The first two calls succeed. The third fails rule 2 at the piece `x`. The fourth has no option at all, so rule 1 fires before the input is even read. The last has valid input syntax but no numbers.
- **Hints:**
  - **Hint 1:** Write the rules as early `return`s in the order given, each returning an object with all three fields.
  - **Hint 2:** Parse the input with a loop: for each non-empty piece, convert it with `Number` and stop at the first `NaN`.
  - **Hint 3:** After the checks, pick the answer with an `if` per option. For the real tool, a thin wrapper would pass `process.argv.slice(2)` and the stdin text, print `stdout` with `console.log` and `stderr` with `console.error`, and set `process.exitCode`.
- **Starter code:**

  ```js
  function runStatsTool(args, inputText) {
    // TODO: return { stdout, stderr, exitCode } following the rules in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can print with `console.log`, placeholders and `process.stdout.write`, and say which stream `console.error` uses.
- [ ] I can format money, percentages, clock digits and aligned columns.
- [ ] I can read `process.argv.slice(2)`, convert arguments to numbers, and parse flags and options.
- [ ] I can parse lines of numbers, records, settings and CSV, ignoring blank lines, extra spaces and a trailing newline.
- [ ] I can handle input formats with a count line, several test cases, groups, a stop marker and commands.
- [ ] I can produce tables, histograms and indented reports from data.
- [ ] I can write a function from input text to output text, and test it with `assert`.
- [ ] I can test a printing function with a capture helper.
- [ ] I can report bad input with a message and an exit code instead of crashing.

## Solutions and Explanations

### Solution 01: Print One Line

```js
const assert = require('node:assert/strict');
const { format } = require('node:util');

// Testing helper (treat it as a black box for now): runs fn and returns the lines it printed.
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

function printWelcome() {
  console.log('Welcome to Node!');
}

assert.deepEqual(captureLogs(printWelcome), ['Welcome to Node!']);
assert.deepEqual(captureLogs(() => {
  printWelcome();
  printWelcome();
}), ['Welcome to Node!', 'Welcome to Node!']); // additional test: one line per call
let returned = 'not set';
captureLogs(() => {
  returned = printWelcome();
});
assert.equal(returned, undefined); // edge case: printing is not returning
console.log('Solution 01: all tests passed');
```

**Approach:** `console.log` writes its argument to standard output followed by a newline, so one call prints one line. The function has no `return`, because its job is to show text, not to hand a value back. In the test, `captureLogs` swaps `console.log` for a collector for a moment, so the printed line is gathered into an array instead of appearing on screen.

**Dry run:**

| Step | What happens | Printed |
|---|---|---|
| 1 | `printWelcome()` is called; there are no inputs. | |
| 2 | `console.log('Welcome to Node!')` writes the text and a newline to stdout. | `Welcome to Node!` |
| 3 | The function ends with no `return`, so the call evaluates to `undefined`. | |

**Time complexity:** O(1). One statement runs whatever happens around it.

**Space complexity:** O(1) auxiliary. The function creates no boxes.

**Edge cases:** Calling it twice prints two lines. The call itself evaluates to `undefined`, which is why the next problems return text whenever they can.

**Additional test:** two calls collect `['Welcome to Node!', 'Welcome to Node!']` (asserted above).

### Solution 02: Label and Value

```js
const assert = require('node:assert/strict');
const { format } = require('node:util');

// Testing helper (treat it as a black box for now): runs fn and returns the lines it printed.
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

function printScoreLine(name, score) {
  console.log(name, 'scored', score);
}

assert.deepEqual(captureLogs(() => printScoreLine('Ada', 90)), ['Ada scored 90']);
assert.deepEqual(captureLogs(() => printScoreLine('Linus', 72.5)), ['Linus scored 72.5']); // additional test
assert.deepEqual(captureLogs(() => printScoreLine('Zed', 0)), ['Zed scored 0']); // edge case: a score of 0 still prints
console.log('Solution 02: all tests passed');
```

**Approach:** When `console.log` receives several arguments, it prints them side by side with exactly one space between each pair. So `console.log(name, 'scored', score)` needs no hand-typed spaces, and the number `score` is shown as the number it is. Quotes appear only around `'scored'`, because that one is fixed text, while `name` and `score` are boxes to read.

**Dry run:** for `printScoreLine('Ada', 90)`.

| Step | Argument given to `console.log` | Shown as |
|---|---|---|
| 1 | first: the box `name` holds `'Ada'` | `Ada` |
| 2 | second: the literal `'scored'` | `scored` |
| 3 | third: the box `score` holds `90` | `90` |
| 4 | joined with one space each, plus a newline | `Ada scored 90` |

**Time complexity:** O(1). Three arguments are joined, a fixed amount of work.

**Space complexity:** O(1) auxiliary. No boxes are created.

**Edge cases:** A score of `0` still prints (`Zed scored 0`); `console.log` does not hide falsy values. Decimals print as written.

**Additional test:** `printScoreLine('Linus', 72.5)` prints `Linus scored 72.5` (asserted above).

### Solution 03: Newline Escapes

```js
const assert = require('node:assert/strict');

function buildThreeLineNote(name) {
  return `Hello, ${name}!\nYou are invited.\nSee you soon.`;
}

assert.equal(buildThreeLineNote('Maya'), 'Hello, Maya!\nYou are invited.\nSee you soon.');
assert.equal(buildThreeLineNote('Ada').split('\n').length, 3); // additional test: exactly three lines
assert.equal(buildThreeLineNote(''), 'Hello, !\nYou are invited.\nSee you soon.'); // edge case: empty name
console.log('Solution 03: all tests passed');
```

**Approach:** A template literal inserts the name with `${name}`, and each `\n` is an escape: two characters in the code that become **one** newline character in the string. The function returns the whole three-line text and prints nothing, so a test can compare it directly. There is no `\n` after the last line, because the code that prints it (`console.log`) adds its own.

**Dry run:** for `buildThreeLineNote('Maya')`.

| Step | What happens | Characters so far |
|---|---|---|
| 1 | The literal starts: `Hello, ` | `Hello, ` |
| 2 | `${name}` is replaced by the box's text | `Hello, Maya` |
| 3 | `!` then `\n` (one newline character) | `Hello, Maya!` newline |
| 4 | `You are invited.` then `\n` | ... `You are invited.` newline |
| 5 | `See you soon.` ends the string | three lines in one string |

**Time complexity:** O(n), where n is the length of `name` (the characters are copied into the result).

**Space complexity:** O(n) auxiliary for the result string.

**Edge cases:** An empty name gives `Hello, !`, and a name that already contains `\n` would add an extra line, which the problem does not allow.

**Additional test:** `buildThreeLineNote('Ada').split('\n').length` is `3` (asserted above).

### Solution 04: Errors Go Elsewhere

```js
const assert = require('node:assert/strict');
const { format } = require('node:util');

// Testing helper (treat it as a black box for now): runs fn and returns what it printed
// with console.log (logs) and console.error (errors).
function captureConsole(fn) {
  const result = { logs: [], errors: [] };
  const originalLog = console.log;
  const originalError = console.error;
  console.log = (...args) => {
    result.logs.push(format(...args));
  };
  console.error = (...args) => {
    result.errors.push(format(...args));
  };
  try {
    fn();
  } finally {
    console.log = originalLog;
    console.error = originalError;
  }
  return result;
}

function reportOutcome(isSuccess, message) {
  if (isSuccess) {
    console.log(message);
  } else {
    console.error(message);
  }
}

assert.deepEqual(captureConsole(() => reportOutcome(true, 'Saved')), { logs: ['Saved'], errors: [] });
assert.deepEqual(captureConsole(() => reportOutcome(false, 'Disk full')), { logs: [], errors: ['Disk full'] });
assert.deepEqual(captureConsole(() => {
  reportOutcome(true, 'A');
  reportOutcome(false, 'B');
}), { logs: ['A'], errors: ['B'] }); // additional test: each message uses only its own stream
assert.deepEqual(captureConsole(() => reportOutcome(true, '')), { logs: [''], errors: [] }); // edge case: empty message
console.log('Solution 04: all tests passed');
```

**Approach:** The two streams are chosen by two different methods, so the function decides with an `if`/`else`: success calls `console.log` (stdout) and failure calls `console.error` (stderr). A program that reads this tool's output sees only the successes, and an operator watching the screen still sees both. The test helper replaces both methods and sorts the printed lines into two arrays.

**Dry run:**

| Step | Call | `isSuccess` | Branch taken | Lands in |
|---|---|---|---|---|
| 1 | `reportOutcome(true, 'Saved')` | `true` | `console.log(message)` | `logs: ['Saved']` |
| 2 | `reportOutcome(false, 'Disk full')` | `false` | `console.error(message)` | `errors: ['Disk full']` |

**Time complexity:** O(1). One comparison and one print.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty message prints an empty line on whichever stream is chosen. The function never prints on both streams.

**Additional test:** one success and one failure in a single run gives `{ logs: ['A'], errors: ['B'] }` (asserted above).

### Solution 05: No Newline, Please

```js
const assert = require('node:assert/strict');

// Testing helper (treat it as a black box for now): runs fn and returns everything it wrote
// with process.stdout.write, as one string.
function captureWrites(fn) {
  const chunks = [];
  const originalWrite = process.stdout.write;
  process.stdout.write = (chunk) => {
    chunks.push(String(chunk));
    return true;
  };
  try {
    fn();
  } finally {
    process.stdout.write = originalWrite;
  }
  return chunks.join('');
}

function printCountdown(start) {
  for (let n = start; n >= 1; n -= 1) {
    process.stdout.write(n + ' ');
  }
  process.stdout.write('Go!\n');
}

assert.equal(captureWrites(() => printCountdown(3)), '3 2 1 Go!\n');
assert.equal(captureWrites(() => printCountdown(1)), '1 Go!\n'); // additional test
assert.equal(captureWrites(() => printCountdown(0)), 'Go!\n'); // edge case: nothing to count down
console.log('Solution 05: all tests passed');
```

**Approach:** `process.stdout.write` adds nothing to the text you give it, so several writes build one line. The loop counts down from `start` to 1, writing each number plus one space. After the loop a final write adds `Go!` and the newline that ends the line. For `start` of 0 the loop condition `n >= 1` is false at once, so only `Go!` is written.

**Dry run:** for `printCountdown(3)`.

| Step | `n` | `n >= 1` | Text written | Written so far |
|---|---|---|---|---|
| start | 3 | true | `'3 '` | `'3 '` |
| after `n -= 1` | 2 | true | `'2 '` | `'3 2 '` |
| after `n -= 1` | 1 | true | `'1 '` | `'3 2 1 '` |
| after `n -= 1` | 0 | false (loop ends) | | `'3 2 1 '` |
| after the loop | | | `'Go!\n'` | `'3 2 1 Go!\n'` |

**Time complexity:** O(start). One write per number, plus one.

**Space complexity:** O(1) auxiliary for the function (the test helper stores the chunks).

**Edge cases:** `start` of 0 writes only `Go!\n`. A student who used `console.log` inside the loop would produce a newline after every number, and the assertion on the whole string would fail.

**Additional test:** `printCountdown(1)` writes `'1 Go!\n'` (asserted above).

### Solution 06: Fill in the Blanks

```js
const assert = require('node:assert/strict');
const { format } = require('node:util');

// Testing helper (treat it as a black box for now): runs fn and returns the lines it printed.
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

function printReceiptLine(item, quantity) {
  console.log('%s x %d', item, quantity);
}

assert.deepEqual(captureLogs(() => printReceiptLine('Tea', 2)), ['Tea x 2']);
assert.deepEqual(captureLogs(() => printReceiptLine('Milk', 12)), ['Milk x 12']); // additional test
assert.deepEqual(captureLogs(() => printReceiptLine('Bread', 0)), ['Bread x 0']); // edge case: zero quantity
console.log('Solution 06: all tests passed');
```

**Approach:** The first argument is a template with two blanks. `console.log` scans it from left to right and replaces `%s` with the next extra argument shown as text, then `%d` with the next one shown as a number. The text between the markers (` x `) is copied unchanged. This is useful when the sentence is fixed and only the values change.

**Dry run:** for `printReceiptLine('Tea', 2)`.

| Step | Part of the first argument | Replaced by | Output so far |
|---|---|---|---|
| 1 | `%s` | the next argument, `'Tea'`, as text | `Tea` |
| 2 | ` x ` | nothing: copied as written | `Tea x ` |
| 3 | `%d` | the next argument, `2`, as a number | `Tea x 2` |

**Time complexity:** O(1). A fixed template with two substitutions.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A quantity of `0` still prints (`Bread x 0`). Placeholders are only read in the **first** argument, so the item text itself is never scanned.

**Additional test:** `printReceiptLine('Milk', 12)` prints `Milk x 12` (asserted above).

### Solution 07: Show Money

```js
const assert = require('node:assert/strict');

function formatPrice(amount) {
  return '$' + amount.toFixed(2);
}

assert.equal(formatPrice(3.5), '$3.50');
assert.equal(formatPrice(12), '$12.00');
assert.equal(formatPrice(19.99), '$19.99'); // additional test: already two decimals
assert.equal(formatPrice(0), '$0.00'); // edge case: zero
console.log('Solution 07: all tests passed');
```

**Approach:** `amount.toFixed(2)` returns a string with exactly two digits after the decimal point, adding zeros when needed. Joining it to `'$'` with `+` is string joining, because both sides are strings. The function returns the text and prints nothing. Display rounding belongs at the very end: the original `amount` was never changed.

**Dry run:** for `formatPrice(3.5)`.

| Step | Expression | Value |
|---|---|---|
| 1 | `amount` | `3.5` |
| 2 | `amount.toFixed(2)` | `'3.50'` |
| 3 | `'$' + '3.50'` | `'$3.50'` |

**Time complexity:** O(1). The number has a fixed size.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0` gives `'$0.00'` and a whole number gains `.00`. Amounts with more than two decimals would be rounded by `toFixed`; the constraints promise at most two.

**Additional test:** `formatPrice(19.99)` returns `'$19.99'` (asserted above).

### Solution 08: Skip the First Two

```js
const assert = require('node:assert/strict');

function extractArguments(argv) {
  return argv.slice(2);
}

const sample = ['/usr/bin/node', '/home/me/tool.js', 'add', '3', '4'];
assert.deepEqual(extractArguments(sample), ['add', '3', '4']);
assert.deepEqual(extractArguments(['/usr/bin/node', '/home/me/tool.js']), []); // edge case: nothing typed
assert.equal(sample.length, 5); // additional test: the original array was not changed
console.log('Solution 08: all tests passed');
```

**Approach:** Node always puts two entries in front of the user's words: the path of Node itself (index 0) and the path of the script (index 1). `slice(2)` copies from index 2 to the end into a new array. `slice` never changes the original, so the same function works on a made-up sample in a test and on the real `process.argv` in a program.

**Dry run:** for the `sample` array.

| Index | Entry | Kept by `slice(2)`? |
|---|---|---|
| 0 | `'/usr/bin/node'` | no |
| 1 | `'/home/me/tool.js'` | no |
| 2 | `'add'` | yes |
| 3 | `'3'` | yes |
| 4 | `'4'` | yes |

**Time complexity:** O(n), where n is the number of entries (they are copied).

**Space complexity:** O(n) auxiliary for the new array.

**Edge cases:** With only two entries `slice(2)` is the empty array `[]`, not an error. The result still holds strings, so numbers need `Number(...)` later.

**Additional test:** the original `sample` still has length `5` afterwards (asserted above).

### Solution 09: Arguments Are Strings

```js
const assert = require('node:assert/strict');

function addTwoArguments(args) {
  return Number(args[0]) + Number(args[1]);
}

assert.equal(addTwoArguments(['3', '4']), 7);
assert.equal(addTwoArguments(['10', '-4']), 6);
assert.equal(addTwoArguments(['0.5', '0.25']), 0.75); // additional test: decimals
assert.equal(addTwoArguments(['0', '0']), 0); // edge case: zeros
assert.equal('3' + '4', '34'); // the trap that the conversion avoids
console.log('Solution 09: all tests passed');
```

**Approach:** The two pieces of text are converted with `Number(...)` before the `+`. With two strings, `+` joins (`'3' + '4'` is `'34'`); with two numbers it adds. Converting at the point where the value is read, not later, means nothing downstream ever sees the wrong type.

**Dry run:** for `addTwoArguments(['10', '-4'])`.

| Step | Expression | Value |
|---|---|---|
| 1 | `args[0]` | `'10'` (a string) |
| 2 | `Number(args[0])` | `10` |
| 3 | `Number(args[1])` | `-4` |
| 4 | `10 + -4` | `6` |

**Time complexity:** O(1). Two conversions and one addition.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A `'0'` argument converts to `0`, which is fine here. Text that is not a number would become `NaN`; Problem 21 deals with that.

**Additional test:** `addTwoArguments(['0.5', '0.25'])` returns `0.75` (asserted above).

### Solution 10: Text into Lines

```js
const assert = require('node:assert/strict');

function splitIntoLines(text) {
  return text.split('\n');
}

assert.deepEqual(splitIntoLines('a\nb\nc'), ['a', 'b', 'c']);
assert.deepEqual(splitIntoLines('only'), ['only']);
assert.deepEqual(splitIntoLines('x\n\ny'), ['x', '', 'y']); // additional test: the blank line is kept
assert.deepEqual(splitIntoLines(''), ['']); // edge case: empty text is one empty line
console.log('Solution 10: all tests passed');
```

**Approach:** `split('\n')` cuts the string at every newline character and returns the pieces between the cuts. Nothing is dropped, so a blank line shows up as an empty string, and text with no newline at all comes back as a one-element array. That also explains the `['']` result for empty text: there is one piece, and it is empty.

**Dry run:** for `'x\n\ny'`.

| Step | What `split('\n')` sees | Piece produced |
|---|---|---|
| 1 | `x` up to the first `\n` | `'x'` |
| 2 | nothing between the first and second `\n` | `''` |
| 3 | `y` after the last `\n` | `'y'` |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(n) auxiliary for the array of pieces.

**Edge cases:** Text that ends with a newline would add a final empty piece; the constraints exclude it here, and Problem 17 handles it.

**Additional test:** `splitIntoLines('x\n\ny')` returns `['x', '', 'y']` (asserted above).

### Solution 11: Right-Align a Number

```js
const assert = require('node:assert/strict');

function alignRight(value, width) {
  return String(value).padStart(width);
}

assert.equal(alignRight(7, 3), '  7');
assert.equal(alignRight(1234, 3), '1234'); // additional test: padding never cuts
assert.equal(alignRight(0, 1), '0');
assert.equal(alignRight(-5, 4), '  -5'); // edge case: the minus sign counts as a character
console.log('Solution 11: all tests passed');
```

**Approach:** Numbers do not have `padStart`, so `String(value)` makes text first. `padStart(width)` then adds spaces on the **left** until the text has `width` characters. Because the new characters go in front, the last digit always sits in the same column, which is how a column of numbers stays lined up. If the text is already long enough, `padStart` returns it unchanged.

**Dry run:** for `alignRight(7, 3)`.

| Step | Expression | Value | Length |
|---|---|---|---|
| 1 | `String(7)` | `'7'` | 1 |
| 2 | `'7'.padStart(3)` | `'  7'` (two spaces added in front) | 3 |

**Time complexity:** O(width), the work to build the padded string.

**Space complexity:** O(width) auxiliary for the result.

**Edge cases:** A value wider than `width` is returned whole. A negative number's `-` is one of its characters, so `-5` takes two of the four positions.

**Additional test:** `alignRight(1234, 3)` returns `'1234'` (asserted above).

### Solution 12: Dot Leaders

```js
const assert = require('node:assert/strict');

function dotLeader(label, priceText, width) {
  const dotCount = width - label.length - priceText.length;
  return label + '.'.repeat(dotCount) + priceText;
}

assert.equal(dotLeader('Tea', '$2.50', 15), 'Tea.......$2.50');
assert.equal(dotLeader('Cake', '$4.00', 12), 'Cake...$4.00');
assert.equal(dotLeader('A', 'B', 3), 'A.B'); // edge case: exactly one dot
assert.equal(dotLeader('Tea', '$2.50', 15).length, 15); // additional test: the width is exact
console.log('Solution 12: all tests passed');
```

**Approach:** The line has three parts, and two of them have known lengths. The dots fill whatever is left, so their count is `width - label.length - priceText.length`. `'.'.repeat(dotCount)` makes them. (An equivalent one-liner is `label.padEnd(width - priceText.length, '.') + priceText`, because `padEnd` accepts a fill character.) Naming the count in a `const` keeps the arithmetic readable.

**Dry run:** for `dotLeader('Tea', '$2.50', 15)`.

| Step | Expression | Value |
|---|---|---|
| 1 | `label.length` | 3 |
| 2 | `priceText.length` | 5 |
| 3 | `dotCount = 15 - 3 - 5` | 7 |
| 4 | `'.'.repeat(7)` | `'.......'` |
| 5 | `'Tea' + '.......' + '$2.50'` | `'Tea.......$2.50'` (15 characters) |

**Time complexity:** O(width), building the result.

**Space complexity:** O(width) auxiliary.

**Edge cases:** With `width` equal to the two lengths plus one, there is exactly one dot. A count of zero or less is excluded by the constraints (`repeat` would give an empty string for 0 and throw an error for a negative number).

**Additional test:** the result of the first example has length `15` (asserted above).

### Solution 13: Bar of Hashes

```js
const assert = require('node:assert/strict');

function buildBar(label, count) {
  const bar = '#'.repeat(count);
  return `${label} |${bar}`;
}

assert.equal(buildBar('Mon', 3), 'Mon |###');
assert.equal(buildBar('Sun', 5), 'Sun |#####'); // additional test
assert.equal(buildBar('Tue', 0), 'Tue |'); // edge case: an empty bar
console.log('Solution 13: all tests passed');
```

**Approach:** The bar is a single character repeated, and `repeat` does exactly that. Storing it in `bar` first names the idea, and the template literal then joins the label, the fixed ` |` divider and the bar. `repeat(0)` is allowed and gives the empty string, so a zero count needs no special case.

**Dry run:** for `buildBar('Mon', 3)`.

| Step | Expression | Value |
|---|---|---|
| 1 | `'#'.repeat(3)` | `'###'` |
| 2 | `` `${label} |${bar}` `` | `'Mon |###'` |

**Time complexity:** O(count), one character per hash.

**Space complexity:** O(count) auxiliary for the bar.

**Edge cases:** A count of `0` gives `'Tue |'`, and the label may be any length. Negative counts are excluded by the constraints.

**Additional test:** `buildBar('Sun', 5)` returns `'Sun |#####'` (asserted above).

### Solution 14: Percent Text

```js
const assert = require('node:assert/strict');

function formatPercent(part, total) {
  const percent = part / total * 100;
  return percent.toFixed(1) + '%';
}

assert.equal(formatPercent(1, 4), '25.0%');
assert.equal(formatPercent(1, 3), '33.3%');
assert.equal(formatPercent(0, 5), '0.0%'); // edge case: nothing done yet
assert.equal(formatPercent(5, 5), '100.0%'); // additional test: everything done
assert.equal(formatPercent(2, 3), '66.7%'); // rounding goes up
console.log('Solution 14: all tests passed');
```

**Approach:** Divide first, multiply by 100 second, and format last. Keeping the number a number until the final `toFixed(1)` means the rounding happens once, at the end, only for display. `toFixed` returns text, so the `%` joins on with `+`.

**Dry run:** for `formatPercent(1, 3)`.

| Step | Expression | Value |
|---|---|---|
| 1 | `part / total` | `0.3333...` |
| 2 | `* 100` | `33.333...` |
| 3 | `percent.toFixed(1)` | `'33.3'` |
| 4 | `'33.3' + '%'` | `'33.3%'` |

**Time complexity:** O(1). A few arithmetic operations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `part` of `0` gives `'0.0%'`; `part` equal to `total` gives `'100.0%'`. A `total` of `0` is excluded, because dividing by zero would give `NaN` or `Infinity`.

**Additional test:** `formatPercent(5, 5)` returns `'100.0%'` (asserted above).

### Solution 15: Words from a Messy Line

```js
const assert = require('node:assert/strict');

function splitWords(line) {
  const words = [];
  for (const piece of line.split(' ')) {
    if (piece !== '') {
      words.push(piece);
    }
  }
  return words;
}

assert.deepEqual(splitWords('  the   quick fox '), ['the', 'quick', 'fox']);
assert.deepEqual(splitWords('one'), ['one']);
assert.deepEqual(splitWords('   '), []); // edge case: only spaces
assert.deepEqual(splitWords(''), []); // additional test: an empty line
console.log('Solution 15: all tests passed');
```

**Approach:** `split(' ')` cuts at **every** single space, so two spaces in a row leave an empty piece between them, and spaces at the ends leave empty pieces at the ends. The loop keeps a piece only when it is not the empty string. The words keep their original order.

**Dry run:** for `'  the   quick fox '`, whose `split(' ')` gives eight pieces.

| Step | `piece` | `piece !== ''` | `words` afterwards |
|---|---|---|---|
| 1 | `''` | false | `[]` |
| 2 | `''` | false | `[]` |
| 3 | `'the'` | true | `['the']` |
| 4 | `''` | false | `['the']` |
| 5 | `''` | false | `['the']` |
| 6 | `'quick'` | true | `['the', 'quick']` |
| 7 | `'fox'` | true | `['the', 'quick', 'fox']` |
| 8 | `''` | false | `['the', 'quick', 'fox']` |

**Time complexity:** O(n), where n is the number of characters in `line`.

**Space complexity:** O(n) auxiliary for the pieces and the result.

**Edge cases:** `''.split(' ')` is `['']`, one empty piece, and the loop rejects it, so the result is `[]`. This is the same trap as `Number('')` being `0`.

**Additional test:** `splitWords('')` returns `[]` (asserted above).

### Solution 16: Numbers from a Line

```js
const assert = require('node:assert/strict');

function parseNumberLine(line) {
  if (line.trim() === '') {
    return [];
  }
  const numbers = [];
  for (const piece of line.trim().split(' ')) {
    numbers.push(Number(piece));
  }
  return numbers;
}

assert.deepEqual(parseNumberLine('3 -4 2.5'), [3, -4, 2.5]);
assert.deepEqual(parseNumberLine('7'), [7]);
assert.deepEqual(parseNumberLine(''), []); // edge case: the trap is [0]
assert.deepEqual(parseNumberLine('   '), []); // additional test: spaces only
console.log('Solution 16: all tests passed');
```

**Approach:** `''.split(' ')` is `['']`, one empty piece, and `Number('')` is `0`, so skipping the check would turn an empty line into `[0]`, a number nobody typed. The early `return []` stops that. For a line with content, each piece is converted with `Number` before it is stored, so the result holds real numbers, negative and decimal ones included.

**Dry run:** for `'3 -4 2.5'`.

| Step | `piece` | `Number(piece)` | `numbers` afterwards |
|---|---|---|---|
| check | | `line.trim() === ''` is false | `[]` |
| 1 | `'3'` | `3` | `[3]` |
| 2 | `'-4'` | `-4` | `[3, -4]` |
| 3 | `'2.5'` | `2.5` | `[3, -4, 2.5]` |

**Time complexity:** O(n), where n is the number of characters in `line`.

**Space complexity:** O(k) auxiliary, where k is the number of numbers on the line.

**Edge cases:** The empty line and the spaces-only line both give `[]`. A single number gives a one-element array.

**Additional test:** `parseNumberLine('   ')` returns `[]` (asserted above).

### Solution 17: Trim Every Line

```js
const assert = require('node:assert/strict');

function cleanLines(text) {
  const lines = [];
  for (const line of text.split('\n')) {
    const clean = line.trim();
    if (clean !== '') {
      lines.push(clean);
    }
  }
  return lines;
}

assert.deepEqual(cleanLines('a  \r\n b\n\n'), ['a', 'b']);
assert.deepEqual(cleanLines('x\ny'), ['x', 'y']);
assert.deepEqual(cleanLines('\n\n'), []); // edge case: nothing but newlines
assert.deepEqual(cleanLines(''), []); // additional test: empty text
console.log('Solution 17: all tests passed');
```

**Approach:** Split at `\n`, then clean each line on its own. `trim()` removes spaces and tabs at both ends and also an invisible `\r` left by Windows line endings. A line that is empty after trimming (a blank line, or the empty piece after a final newline) is not stored. The order of the remaining lines is unchanged.

**Dry run:** for `'a  \r\n b\n\n'`, which splits into four pieces.

| Step | `line` | `clean` | Stored? | `lines` afterwards |
|---|---|---|---|---|
| 1 | `'a  \r'` | `'a'` | yes | `['a']` |
| 2 | `' b'` | `'b'` | yes | `['a', 'b']` |
| 3 | `''` | `''` | no | `['a', 'b']` |
| 4 | `''` | `''` | no | `['a', 'b']` |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(n) auxiliary for the result.

**Edge cases:** `''` gives `[]` (it splits into one empty piece, which is dropped). Text with a trailing newline behaves exactly like text without it.

**Additional test:** `cleanLines('')` returns `[]` (asserted above).

### Solution 18: Default Argument

```js
const assert = require('node:assert/strict');

function greetFromArguments(args) {
  let name = 'friend';
  if (args.length > 0) {
    name = args[0];
  }
  return `Hello, ${name}!`;
}

assert.equal(greetFromArguments(['Ada']), 'Hello, Ada!');
assert.equal(greetFromArguments([]), 'Hello, friend!');
assert.equal(greetFromArguments(['Ada', 'Linus']), 'Hello, Ada!'); // additional test: extras ignored
assert.equal(greetFromArguments(['']), 'Hello, !'); // edge case: an empty first argument is still an argument
console.log('Solution 18: all tests passed');
```

**Approach:** Start with the default in a `let` box, and replace it only when the user supplied something. `args.length > 0` is the honest test for "did the user type anything", since reading `args[0]` from an empty array gives `undefined`. Building the greeting once at the end keeps the sentence in one place.

**Dry run:** for `greetFromArguments([])`.

| Step | What happens | `name` |
|---|---|---|
| 1 | `let name = 'friend';` | `'friend'` |
| 2 | `args.length > 0` is `0 > 0`, false: the `if` body is skipped | `'friend'` |
| 3 | `return` builds the greeting | `'friend'`, giving `'Hello, friend!'` |

With `['Ada']` step 2 is true, so the body runs and `name` becomes `'Ada'`.

**Time complexity:** O(1). One comparison and one string.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty-string argument counts as an argument and is used as it is (`'Hello, !'`). Checking `args[0] === undefined` would work too, but `length` states the intent directly.

**Additional test:** `greetFromArguments(['Ada', 'Linus'])` returns `'Hello, Ada!'` (asserted above).

### Solution 19: Join Lines Back

```js
const assert = require('node:assert/strict');

function numberLines(items) {
  const lines = [];
  for (let i = 0; i < items.length; i += 1) {
    lines.push(`${i + 1}. ${items[i]}`);
  }
  return lines.join('\n');
}

assert.equal(numberLines(['apple', 'pear']), '1. apple\n2. pear');
assert.equal(numberLines(['solo']), '1. solo');
assert.equal(numberLines([]), ''); // edge case: no items, no lines
assert.equal(numberLines(['a', 'b', 'c']).split('\n').length, 3); // additional test: one line per item
console.log('Solution 19: all tests passed');
```

**Approach:** Array positions start at 0 but people count from 1, so item `i` becomes line number `i + 1`. Each numbered line is stored in an array, and `join('\n')` glues them with a newline **between** lines only, which is why the result has no trailing newline. The caller can print it with a single `console.log`.

**Dry run:** for `['apple', 'pear']`.

| Step | `i` | `items[i]` | Line pushed | `lines` afterwards |
|---|---|---|---|---|
| 1 | 0 | `'apple'` | `'1. apple'` | `['1. apple']` |
| 2 | 1 | `'pear'` | `'2. pear'` | `['1. apple', '2. pear']` |
| end | 2 | loop stops | | `join('\n')` gives `'1. apple\n2. pear'` |

**Time complexity:** O(n), where n is the total number of characters in the items.

**Space complexity:** O(n) auxiliary for the lines and the joined text.

**Edge cases:** An empty array joins to `''` (the loop never runs and `[].join('\n')` is the empty string). A single item has no newline at all.

**Additional test:** three items give three lines when split again (asserted above).

### Solution 20: Objects in Template Literals

```js
const assert = require('node:assert/strict');

function describeUser(user) {
  return `${user.name} is ${user.age} years old`;
}

const ada = { name: 'Ada', age: 36 };
assert.equal(describeUser(ada), 'Ada is 36 years old');
assert.equal(describeUser({ name: 'Zed', age: 1 }), 'Zed is 1 years old');
assert.equal(`User: ${ada}`, 'User: [object Object]'); // the bug, shown on purpose
assert.equal(JSON.stringify(ada), '{"name":"Ada","age":36}'); // additional test: the whole object as text
console.log('Solution 20: all tests passed');
```

**Approach:** Interpolation (`${...}`) converts whatever is inside to a string. For a plain object that conversion produces `[object Object]`, because JavaScript has no idea which properties you care about. The fix is to interpolate the **properties** you want, with dot access: `user.name` is a string and `user.age` is a number, and both convert to text cleanly. If you do want the whole object as text, `JSON.stringify(user)` produces `{"name":"Ada","age":36}`, and `console.log(user)` shows it in readable form.

**Dry run:** for `describeUser({ name: 'Ada', age: 36 })`.

| Step | Expression | Value |
|---|---|---|
| 1 | `user.name` | `'Ada'` |
| 2 | `user.age` | `36` |
| 3 | the template joins `'Ada'`, ` is `, `36`, ` years old` | `'Ada is 36 years old'` |

**Time complexity:** O(1). Two property reads and one string.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An age of `1` still gives `years` (the problem allows that). A user with a missing property would show the word `undefined`, which the constraints exclude.

**Additional test:** `JSON.stringify(ada)` returns `'{"name":"Ada","age":36}'` (asserted above).

### Solution 21: Blank Is Not Zero

```js
const assert = require('node:assert/strict');

function parseAmount(text) {
  const trimmed = text.trim();
  if (trimmed === '') {
    return null;
  }
  const value = Number(trimmed);
  if (Number.isNaN(value)) {
    return null;
  }
  return value;
}

assert.equal(parseAmount(' 42 '), 42);
assert.equal(parseAmount('3.5'), 3.5);
assert.equal(parseAmount(''), null); // edge case: Number('') would be 0
assert.equal(parseAmount('   '), null);
assert.equal(parseAmount('12px'), null); // additional test: only part of the text is a number
assert.equal(parseAmount('-0.5'), -0.5);
console.log('Solution 21: all tests passed');
```

**Approach:** Two different failures need two different checks. The blank text must be caught **before** conversion, because `Number('')` quietly gives `0`, a believable but invented answer. Any other junk converts to `NaN`, and `Number.isNaN` is the reliable test for it (`value === NaN` is always `false`). Returning `null` means "there is no number here", which a caller can tell apart from a real `0`.

**Dry run:**

| Input | `trimmed` | `trimmed === ''` | `Number(trimmed)` | `Number.isNaN` | Returns |
|---|---|---|---|---|---|
| `' 42 '` | `'42'` | false | `42` | false | `42` |
| `''` | `''` | true | not reached | not reached | `null` |
| `'12px'` | `'12px'` | false | `NaN` | true | `null` |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(1) auxiliary besides the trimmed copy.

**Edge cases:** Blank and spaces-only text give `null`; a real `0` (`'0'`) gives `0`, because `'0'` is not blank. `parseInt('12px')` would answer `12` and hide the junk; `Number` is stricter.

**Additional test:** `parseAmount('12px')` returns `null` (asserted above).

### Solution 22: Totals Report

```js
const assert = require('node:assert/strict');

function summarizeNumbers(text) {
  const pieces = text.replaceAll('\n', ' ').split(' ');
  let count = 0;
  let sum = 0;
  for (const piece of pieces) {
    if (piece.trim() !== '') {
      sum = sum + Number(piece);
      count = count + 1;
    }
  }
  if (count === 0) {
    return 'No numbers';
  }
  const average = sum / count;
  return `Count: ${count}\nSum: ${sum}\nAverage: ${average.toFixed(2)}`;
}

assert.equal(summarizeNumbers('3 4 5'), 'Count: 3\nSum: 12\nAverage: 4.00');
assert.equal(summarizeNumbers('1\n2'), 'Count: 2\nSum: 3\nAverage: 1.50');
assert.equal(summarizeNumbers('  \n'), 'No numbers'); // edge case: no numbers at all
assert.equal(summarizeNumbers('7\n'), 'Count: 1\nSum: 7\nAverage: 7.00'); // additional test: one number, trailing newline
console.log('Solution 22: all tests passed');
```

**Approach:** Replace each newline with a space, so lines and spaces become one kind of separator, and then cut at spaces. Empty pieces (from extra spaces or the final newline) are skipped, and the pieces that remain are counted and summed as numbers. If the count is 0 the function returns `No numbers` **before** dividing, because `0 / 0` is `NaN`. The average is rounded only in the last line, for display.

**Dry run:** for `'1\n2'`, which becomes `'1 2'` and splits into `['1', '2']`.

| Step | `piece` | Kept? | `sum` | `count` |
|---|---|---|---|---|
| start | | | 0 | 0 |
| 1 | `'1'` | yes | 1 | 1 |
| 2 | `'2'` | yes | 3 | 2 |
| end | | | 3 | 2 |

Then `average` is `3 / 2 = 1.5`, and the report is `'Count: 2\nSum: 3\nAverage: 1.50'`.

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(n) auxiliary for the pieces.

**Edge cases:** Whitespace-only text has `count` 0 and returns `No numbers`. A trailing newline produces one empty piece that is skipped.

**Additional test:** `summarizeNumbers('7\n')` returns `'Count: 1\nSum: 7\nAverage: 7.00'` (asserted above).

### Solution 23: Names With Spaces

```js
const assert = require('node:assert/strict');

function parseScoreLines(text) {
  const players = [];
  for (const line of text.split('\n')) {
    const trimmed = line.trim();
    if (trimmed === '') {
      continue;
    }
    const lastSpace = trimmed.lastIndexOf(' ');
    const name = trimmed.slice(0, lastSpace).trim();
    const score = Number(trimmed.slice(lastSpace + 1));
    players.push({ name: name, score: score });
  }
  return players;
}

assert.deepEqual(parseScoreLines('Ada Lovelace 90\nLinus 72\n'), [
  { name: 'Ada Lovelace', score: 90 },
  { name: 'Linus', score: 72 },
]);
assert.deepEqual(parseScoreLines(''), []); // edge case: no lines
assert.deepEqual(parseScoreLines('Mary Jane Watson   88'), [{ name: 'Mary Jane Watson', score: 88 }]); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** Cutting at every space would split `Ada Lovelace` in two. The one space that is always there is the one **before the score**, which is the last space in the line. `lastIndexOf(' ')` finds it, `slice(0, lastSpace)` is the name and `slice(lastSpace + 1)` is the score text. Trimming the line first removes stray ends, and trimming the name again handles several spaces before the score. Converting the score to a number here means later code can compare scores directly.

**Dry run:** for the line `'Ada Lovelace 90'`.

| Step | Expression | Value |
|---|---|---|
| 1 | `trimmed` | `'Ada Lovelace 90'` |
| 2 | `trimmed.lastIndexOf(' ')` | `12` (the space before `90`) |
| 3 | `trimmed.slice(0, 12).trim()` | `'Ada Lovelace'` |
| 4 | `trimmed.slice(13)` | `'90'` |
| 5 | `Number('90')` | `90` |
| 6 | pushed object | `{ name: 'Ada Lovelace', score: 90 }` |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(n) auxiliary for the result objects and their strings.

**Edge cases:** The empty text and the blank piece after a final newline are skipped. Extra spaces before the score do not leak into the name.

**Additional test:** `'Mary Jane Watson   88'` gives the name `'Mary Jane Watson'` and score `88` (asserted above).

### Solution 24: Key and Value Lines

```js
const assert = require('node:assert/strict');

function parseSettings(text) {
  const settings = {};
  for (const line of text.split('\n')) {
    const equalsAt = line.indexOf('=');
    if (equalsAt === -1) {
      continue;
    }
    const key = line.slice(0, equalsAt).trim();
    const value = line.slice(equalsAt + 1).trim();
    settings[key] = value;
  }
  return settings;
}

assert.deepEqual(parseSettings('name=Ada\nage=36'), { name: 'Ada', age: '36' });
assert.deepEqual(parseSettings('url=http://x.com/?a=1\n'), { url: 'http://x.com/?a=1' });
assert.deepEqual(parseSettings(' mode = fast \n\nnoise'), { mode: 'fast' }); // edge case: blank and malformed lines
assert.deepEqual(parseSettings('a=1\na=2'), { a: '2' }); // additional test: the later value wins
assert.deepEqual(parseSettings(''), {});
console.log('Solution 24: all tests passed');
```

**Approach:** `indexOf('=')` finds only the **first** `=`, which is exactly where the key ends. Everything after it, further `=` signs included, is the value. A result of `-1` means the line has no `=` (a blank line or a stray word), so it is skipped. Assigning `settings[key] = value` with square brackets uses the text in `key` as the property name, and assigning the same key again simply replaces the earlier value. Values stay strings, because the text cannot tell us whether `36` should be a number.

**Dry run:** for `'url=http://x.com/?a=1'`.

| Step | Expression | Value |
|---|---|---|
| 1 | `line.indexOf('=')` | `3` |
| 2 | `line.slice(0, 3).trim()` | `'url'` |
| 3 | `line.slice(4).trim()` | `'http://x.com/?a=1'` |
| 4 | `settings['url'] = ...` | `{ url: 'http://x.com/?a=1' }` |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(n) auxiliary for the object and its strings.

**Edge cases:** Blank lines and lines without `=` are skipped; empty text gives `{}`. Spaces around the key and value are trimmed.

**Additional test:** `parseSettings('a=1\na=2')` returns `{ a: '2' }` (asserted above).

### Solution 25: Flag Parser

```js
const assert = require('node:assert/strict');

function parseFlags(args) {
  const flags = {};
  for (const arg of args) {
    if (!arg.startsWith('--')) {
      continue;
    }
    const body = arg.slice(2);
    const equalsAt = body.indexOf('=');
    if (equalsAt === -1) {
      flags[body] = true;
    } else {
      flags[body.slice(0, equalsAt)] = body.slice(equalsAt + 1);
    }
  }
  return flags;
}

assert.deepEqual(parseFlags(['--verbose', '--name=Ada', 'file.txt']), { verbose: true, name: 'Ada' });
assert.deepEqual(parseFlags([]), {}); // edge case: no arguments
assert.deepEqual(parseFlags(['--level=3=high']), { level: '3=high' }); // additional test: first = only
assert.deepEqual(parseFlags(['a', '-v']), {}); // single-dash and plain words are not flags here
console.log('Solution 25: all tests passed');
```

**Approach:** Each argument is judged on its own. One that does not start with `--` is not a flag and is skipped. For a flag, `slice(2)` removes the dashes, and `indexOf('=')` decides which kind it is: with no `=` it is a switch, stored as `true`, and with an `=` the text before it is the name and the text after is the value. Splitting only at the first `=` lets values contain `=` themselves.

**Dry run:** for `['--verbose', '--name=Ada', 'file.txt']`.

| Step | `arg` | `body` | `equalsAt` | Effect on `flags` |
|---|---|---|---|---|
| 1 | `'--verbose'` | `'verbose'` | -1 | `{ verbose: true }` |
| 2 | `'--name=Ada'` | `'name=Ada'` | 4 | `{ verbose: true, name: 'Ada' }` |
| 3 | `'file.txt'` | skipped: no `--` | | unchanged |

**Time complexity:** O(n), where n is the total number of characters in all arguments.

**Space complexity:** O(f) auxiliary, where f is the size of the result object.

**Edge cases:** No arguments gives `{}`. A value may be empty (`--name=` stores `''`).

**Additional test:** `parseFlags(['--level=3=high'])` returns `{ level: '3=high' }` (asserted above).

### Solution 26: Option with a Value

```js
const assert = require('node:assert/strict');

function getOptionValue(args, optionName, fallback) {
  const position = args.indexOf(optionName);
  if (position === -1 || position + 1 >= args.length) {
    return fallback;
  }
  return args[position + 1];
}

assert.equal(getOptionValue(['--count', '5', '--mode', 'fast'], '--count', '1'), '5');
assert.equal(getOptionValue(['--mode', 'fast'], '--count', '1'), '1');
assert.equal(getOptionValue(['--count'], '--count', '1'), '1'); // edge case: option with no value after it
assert.equal(getOptionValue(['--count', '5', '--mode', 'fast'], '--mode', 'slow'), 'fast'); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** `args.indexOf(optionName)` returns the position of the first match, or `-1`. Two things can make a value impossible: the option is absent (`-1`), or it sits at the end of the array so that `position + 1` falls off the end (`position + 1 >= args.length`). In both cases the fallback is returned. Otherwise the value is the argument right after the option. It stays a string, so the caller decides whether to convert it.

**Dry run:** for `getOptionValue(['--count'], '--count', '1')`.

| Step | Expression | Value |
|---|---|---|
| 1 | `args.indexOf('--count')` | `0` |
| 2 | `position === -1` | false |
| 3 | `position + 1 >= args.length` is `1 >= 1` | true: there is nothing after the option |
| 4 | `return fallback` | `'1'` |

**Time complexity:** O(n), where n is the number of arguments (`indexOf` may scan them all).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A missing option and a valueless option both give the fallback. If the option appears twice, the first one wins because `indexOf` finds the first.

**Additional test:** `getOptionValue([...], '--mode', 'slow')` returns `'fast'` (asserted above).

### Solution 27: Script Name from a Path

```js
const assert = require('node:assert/strict');

function scriptNameFromPath(scriptPath) {
  const lastSlash = scriptPath.lastIndexOf('/');
  const lastBackslash = scriptPath.lastIndexOf('\\');
  const lastSeparator = Math.max(lastSlash, lastBackslash);
  return scriptPath.slice(lastSeparator + 1);
}

assert.equal(scriptNameFromPath('/home/you/tool.js'), 'tool.js');
assert.equal(scriptNameFromPath('tool.js'), 'tool.js'); // edge case: no separator at all
assert.equal(scriptNameFromPath('C:\\Users\\Ada\\tool.js'), 'tool.js'); // additional test: a Windows path
assert.equal(scriptNameFromPath('/tool.js'), 'tool.js');
console.log('Solution 27: all tests passed');
```

**Approach:** The file name is everything after the last separator, so the job is to find that position. A path may use `/` or `\` (written `'\\'` in code, because a backslash starts an escape), so the function looks for the last of each and takes the larger position with `Math.max`. When a separator is missing, `lastIndexOf` answers `-1`. If both are missing, the maximum is `-1`, and `slice(-1 + 1)` is `slice(0)`, which keeps the whole text. That is exactly right for a bare name.

**Dry run:** for `'/home/you/tool.js'`.

| Step | Expression | Value |
|---|---|---|
| 1 | `lastIndexOf('/')` | `9` |
| 2 | `lastIndexOf('\\')` | `-1` (no backslash) |
| 3 | `Math.max(9, -1)` | `9` |
| 4 | `slice(10)` | `'tool.js'` |

**Time complexity:** O(n), where n is the length of the path.

**Space complexity:** O(n) auxiliary for the returned name.

**Edge cases:** A bare name keeps all its characters. A path that mixes both separators still works, because the later one wins.

**Additional test:** the Windows path `'C:\\Users\\Ada\\tool.js'` gives `'tool.js'` (asserted above).

### Solution 28: Rows for console.table

```js
const assert = require('node:assert/strict');

// Testing helper (treat it as a black box for now): runs fn and returns the data it passed
// to console.table, one entry per call.
function captureTables(fn) {
  const tables = [];
  const originalTable = console.table;
  console.table = (data) => {
    tables.push(data);
  };
  try {
    fn();
  } finally {
    console.table = originalTable;
  }
  return tables;
}

function printGradeTable(students) {
  const rows = [];
  for (const student of students) {
    let sum = 0;
    for (const score of student.scores) {
      sum = sum + score;
    }
    rows.push({ name: student.name, average: sum / student.scores.length });
  }
  console.table(rows);
}

const students = [
  { name: 'Ada', scores: [90, 80] },
  { name: 'Linus', scores: [70, 75] },
];
assert.deepEqual(captureTables(() => printGradeTable(students)), [
  [{ name: 'Ada', average: 85 }, { name: 'Linus', average: 72.5 }],
]);
assert.deepEqual(captureTables(() => printGradeTable([])), [[]]); // edge case: one call, no rows
assert.deepEqual(captureTables(() => printGradeTable([{ name: 'Zed', scores: [100] }])), [
  [{ name: 'Zed', average: 100 }],
]); // additional test: one score
console.log('Solution 28: all tests passed');
```

**Approach:** `console.table` wants an **array of objects**: it draws one row per object and one column per property name. So the job is to build that array first. For each student an inner loop adds the scores, and the average is `sum / student.scores.length`. The numbers are not rounded; rounding belongs to display code, and `console.table` shows numbers as they are. The single call at the end is what the test checks, using a helper that records the argument instead of drawing a table.

**Dry run:** for the two students above.

| Step | `student.name` | Scores added | `sum` | `average` | `rows` afterwards |
|---|---|---|---|---|---|
| 1 | `'Ada'` | 90, 80 | 170 | 85 | `[{ name: 'Ada', average: 85 }]` |
| 2 | `'Linus'` | 70, 75 | 145 | 72.5 | both rows |
| end | | | | | `console.table(rows)` is called once |

**Time complexity:** O(t), where t is the total number of scores over all students.

**Space complexity:** O(s) auxiliary, where s is the number of students (one row each).

**Edge cases:** An empty list still makes one `console.table([])` call. Every student must have at least one score, or the average would be `0 / 0`.

**Additional test:** one student with the single score `100` gives `[{ name: 'Zed', average: 100 }]` (asserted above).

### Solution 29: Pad a Table

```js
const assert = require('node:assert/strict');

function formatScoreTable(records) {
  const lines = [];
  lines.push('Name'.padEnd(10) + 'Score'.padStart(5));
  lines.push('-'.repeat(15));
  for (const record of records) {
    lines.push(record.name.padEnd(10) + String(record.score).padStart(5));
  }
  return lines.join('\n');
}

const expected = [
  'Name      Score',
  '---------------',
  'Ada          90',
  'Grace       100',
].join('\n');
assert.equal(formatScoreTable([{ name: 'Ada', score: 90 }, { name: 'Grace', score: 100 }]), expected);
assert.equal(formatScoreTable([]), 'Name      Score\n---------------'); // edge case: header only
assert.equal(formatScoreTable([{ name: 'Zed', score: 5 }]).split('\n')[2].length, 15); // additional test: every row is 15 wide
console.log('Solution 29: all tests passed');
```

**Approach:** A table is a set of lines that all follow the same rule: the name column is `padEnd(10)` (text on the left) and the score column is `padStart(5)` (numbers on the right). The header uses the same rule as the data rows, so its columns line up with theirs. `'-'.repeat(15)` draws a rule as wide as 10 + 5. All lines are collected and joined with `\n`, so the function returns the table and prints nothing.

**Dry run:** for the record `{ name: 'Grace', score: 100 }`.

| Step | Expression | Value |
|---|---|---|
| 1 | `'Grace'.padEnd(10)` | `'Grace'` plus 5 spaces (10 characters) |
| 2 | `String(100).padStart(5)` | `'  100'` (2 spaces, 5 characters) |
| 3 | step 1 + step 2 | `'Grace       100'` (15 characters) |

**Time complexity:** O(r), where r is the number of records (each row has a fixed width).

**Space complexity:** O(r) auxiliary for the lines.

**Edge cases:** With no records the result is the header and the rule. A name longer than 10 characters would stick out, which the constraints exclude (Problem 32 measures the widths instead).

**Additional test:** every row has length `15` (asserted above).

### Solution 30: Header Count

```js
const assert = require('node:assert/strict');

function sumCountedNumbers(text) {
  const lines = [];
  for (const line of text.split('\n')) {
    const clean = line.trim();
    if (clean !== '') {
      lines.push(clean);
    }
  }
  const count = Number(lines[0]);
  let sum = 0;
  for (let i = 1; i <= count; i += 1) {
    sum = sum + Number(lines[i]);
  }
  return String(sum);
}

assert.equal(sumCountedNumbers('3\n10\n20\n30\n'), '60');
assert.equal(sumCountedNumbers('0\n'), '0'); // edge case: a count of zero
assert.equal(sumCountedNumbers('2\n5\n7\n999\n'), '12'); // additional test: extra lines are ignored
assert.equal(sumCountedNumbers(' 1 \r\n 4 \r\n'), '4'); // Windows line endings and spaces
console.log('Solution 30: all tests passed');
```

**Approach:** The first line is a promise about the rest, so the code reads it first. Cleaning the lines as in Problem 17 (trim, drop blanks) makes index 0 the count and indexes 1 to `count` the numbers. The loop runs from index 1 up to and including `count`, adding `Number(lines[i])`. Anything after that is never looked at, which is how a program honours "the next n lines". The sum becomes text only at the end, because the function's answer is text.

**Dry run:** for `'2\n5\n7\n999\n'`; the cleaned lines are `['2', '5', '7', '999']`.

| Step | `i` | `i <= count` | `lines[i]` | `sum` afterwards |
|---|---|---|---|---|
| setup | | | `count` is `Number('2')`, which is 2 | 0 |
| 1 | 1 | true | `'5'` | 5 |
| 2 | 2 | true | `'7'` | 12 |
| 3 | 3 | false: the loop stops | `'999'` is never read | 12 |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(n) auxiliary for the cleaned lines.

**Edge cases:** A count of `0` makes the loop run zero times, so the answer is `'0'`. Windows `\r` and spaces are removed by `trim`.

**Additional test:** `sumCountedNumbers('2\n5\n7\n999\n')` returns `'12'` (asserted above).

### Solution 31: Dot-Leader Invoice

```js
const assert = require('node:assert/strict');

// One line: label, dots, then the price text, exactly width characters long.
function dotLine(label, priceText, width) {
  return label + '.'.repeat(width - label.length - priceText.length) + priceText;
}

function buildInvoice(items, width) {
  const lines = [];
  let total = 0;
  for (const item of items) {
    lines.push(dotLine(item.name, '$' + item.price.toFixed(2), width));
    total = total + item.price;
  }
  lines.push('-'.repeat(width));
  lines.push(dotLine('TOTAL', '$' + total.toFixed(2), width));
  return lines.join('\n');
}

const items = [
  { name: 'Tea', price: 2.5 },
  { name: 'Cake', price: 4 },
];
assert.equal(buildInvoice(items, 20), 'Tea............$2.50\nCake...........$4.00\n--------------------\nTOTAL..........$6.50');
assert.equal(buildInvoice([], 14), '--------------\nTOTAL....$0.00'); // edge case: no items
assert.equal(buildInvoice([{ name: 'Jam', price: 0.25 }], 12), 'Jam....$0.25\n------------\nTOTAL..$0.25'); // additional test
console.log('Solution 31: all tests passed');
```

**Approach:** The item lines and the total line obey one rule, so that rule lives in the helper `dotLine`: the number of dots is whatever is left after the label and the price text. The main function keeps a running `total` as a **number** and formats it only when it builds the `TOTAL` line. The numbers are formatted with `toFixed(2)` for display, never for adding. Lines go into an array and are joined once, so the result has no trailing newline.

**Dry run:** for the two items above with `width` 20.

| Step | `item` | `priceText` | Dots (`20 - label - price`) | `total` afterwards |
|---|---|---|---|---|
| 1 | Tea | `'$2.50'` | 20 - 3 - 5 = 12 | 2.5 |
| 2 | Cake | `'$4.00'` | 20 - 4 - 5 = 11 | 6.5 |
| 3 | the rule | | `'-'.repeat(20)` | 6.5 |
| 4 | TOTAL | `'$6.50'` | 20 - 5 - 5 = 10 | 6.5 |

**Time complexity:** O(n × w), where n is the number of items and w is `width` (each line is built to `width` characters).

**Space complexity:** O(n × w) auxiliary for the lines.

**Edge cases:** With no items, the total is `0` and the result is the rule and the `TOTAL` line. The constraints promise at least one dot per line (a negative count would make `repeat` fail).

**Additional test:** one item `Jam` at `0.25` with width 12 gives `Jam....$0.25` and a `TOTAL..$0.25` line (asserted above).

### Solution 32: Auto-Width Table

```js
const assert = require('node:assert/strict');

function formatTable(rows) {
  const columnCount = rows[0].length;
  const widths = [];
  for (let col = 0; col < columnCount; col += 1) {
    let widest = 0;
    for (const row of rows) {
      if (row[col].length > widest) {
        widest = row[col].length;
      }
    }
    widths.push(widest);
  }

  const lines = [];
  for (let r = 0; r < rows.length; r += 1) {
    const cells = [];
    for (let col = 0; col < columnCount; col += 1) {
      if (col === columnCount - 1) {
        cells.push(rows[r][col]);
      } else {
        cells.push(rows[r][col].padEnd(widths[col]));
      }
    }
    lines.push(cells.join(' | '));
    if (r === 0) {
      const dashes = [];
      for (const width of widths) {
        dashes.push('-'.repeat(width));
      }
      lines.push(dashes.join('-+-'));
    }
  }
  return lines.join('\n');
}

assert.equal(
  formatTable([['Name', 'Qty'], ['Apple', '3'], ['Fig', '12']]),
  'Name  | Qty\n------+----\nApple | 3\nFig   | 12',
);
assert.equal(formatTable([['Solo']]), 'Solo\n----'); // edge case: one column, header only
assert.equal(
  formatTable([['Item', 'Price', 'Note'], ['Tea', '2.50', 'hot']]),
  'Item | Price | Note\n-----+-------+-----\nTea  | 2.50  | hot',
); // additional test: three columns
console.log('Solution 32: all tests passed');
```

**Approach:** Two passes. The first pass visits each column and loops over **all** rows to find the longest cell, saving the result in `widths`. The second pass builds each line: every cell but the last is padded to its column width with `padEnd`, and the cells are joined with `' | '`. The last column is left unpadded so that lines have no trailing spaces. After the header row, a rule is made from one run of dashes per column, joined with `'-+-'` so the `+` sits under each ` | ` separator.

**Dry run:** for the first example. Pass 1 finds the widths `[5, 3]`: column 0 holds `Name` (4), `Apple` (5), `Fig` (3); column 1 holds `Qty` (3), `3` (1), `12` (2).

| Row `r` | Cells after padding | Line produced |
|---|---|---|
| 0 | `'Name '`, `'Qty'` (last, unpadded) | `'Name  | Qty'`, then the rule `'------+----'` |
| 1 | `'Apple'`, `'3'` | `'Apple | 3'` |
| 2 | `'Fig  '`, `'12'` | `'Fig   | 12'` |

**Time complexity:** O(r × c), where r is the number of rows and c the number of columns (each cell is visited a constant number of times; padding adds the cell's width).

**Space complexity:** O(r × c) auxiliary for the lines and cells.

**Edge cases:** A single column works because that column is the last one and is never padded. Empty cells in the last column would leave trailing spaces after the `|`, which is why the problem asks for non-empty cells.

**Additional test:** a three-column table is asserted above.

### Solution 33: Thousands Separators

```js
const assert = require('node:assert/strict');

function addThousandsSeparators(number) {
  const digits = String(number);
  let result = '';
  let countInGroup = 0;
  for (let i = digits.length - 1; i >= 0; i -= 1) {
    if (countInGroup === 3) {
      result = ',' + result;
      countInGroup = 0;
    }
    result = digits[i] + result;
    countInGroup = countInGroup + 1;
  }
  return result;
}

assert.equal(addThousandsSeparators(1234567), '1,234,567');
assert.equal(addThousandsSeparators(999), '999');
assert.equal(addThousandsSeparators(1000), '1,000');
assert.equal(addThousandsSeparators(0), '0'); // edge case: zero
assert.equal(addThousandsSeparators(1000000), '1,000,000'); // additional test: groups of zeros
console.log('Solution 33: all tests passed');
```

**Approach:** Groups of three are counted from the **right**, so the loop walks the digits from the last to the first and builds the answer by putting each digit in front of what it already has. `countInGroup` says how many digits the current group holds. When it reaches 3 and another digit is about to be added, a comma is placed first and the count restarts. Checking *before* adding the digit means no comma is ever placed at the very start of the number.

**Dry run:** for `1234567` (digits `'1234567'`, walked from index 6 down to 0).

| `i` | `countInGroup` before | Comma added? | `result` afterwards |
|---|---|---|---|
| 6 | 0 | no | `'7'` |
| 5 | 1 | no | `'67'` |
| 4 | 2 | no | `'567'` |
| 3 | 3 | yes, then count resets | `'4,567'` |
| 2 | 1 | no | `'34,567'` |
| 1 | 2 | no | `'234,567'` |
| 0 | 3 | yes, then count resets | `'1,234,567'` |

**Time complexity:** O(d²) in the simple model, where d is the number of digits, because putting a character in front can copy the string each time. Real engines often make this cheaper, and d is at most 15 here, so it is instant. Collecting the pieces in an array and reversing it would be O(d).

**Space complexity:** O(d) auxiliary for the result.

**Edge cases:** `0` has one digit and no comma. A number with exactly 3 digits (999) never reaches the comma step. Exactly 4 digits gives one comma.

**Additional test:** `addThousandsSeparators(1000000)` returns `'1,000,000'` (asserted above).

### Solution 34: Clock Text

```js
const assert = require('node:assert/strict');

function twoDigits(part) {
  return String(part).padStart(2, '0');
}

function formatClock(totalSeconds) {
  const hours = Math.floor(totalSeconds / 3600);
  const minutes = Math.floor((totalSeconds % 3600) / 60);
  const seconds = totalSeconds % 60;
  return `${twoDigits(hours)}:${twoDigits(minutes)}:${twoDigits(seconds)}`;
}

assert.equal(formatClock(3725), '01:02:05');
assert.equal(formatClock(0), '00:00:00'); // edge case: zero
assert.equal(formatClock(86399), '23:59:59');
assert.equal(formatClock(360000), '100:00:00'); // additional test: padding never cuts the hours
assert.equal(formatClock(59), '00:00:59');
console.log('Solution 34: all tests passed');
```

**Approach:** Peel the time apart from the biggest unit down. `Math.floor(totalSeconds / 3600)` counts whole hours; `totalSeconds % 3600` is what is left after those hours, and dividing that by 60 (rounded down) counts whole minutes; `totalSeconds % 60` is the seconds. Each part becomes text and is padded on the left with `'0'` to two characters. The small helper `twoDigits` names that idea so the final line stays readable.

**Dry run:** for `3725`.

| Step | Expression | Value |
|---|---|---|
| 1 | `Math.floor(3725 / 3600)` | `1` hour |
| 2 | `3725 % 3600` | `125` seconds left after the hour |
| 3 | `Math.floor(125 / 60)` | `2` minutes |
| 4 | `3725 % 60` | `5` seconds |
| 5 | `twoDigits(1)`, `twoDigits(2)`, `twoDigits(5)` | `'01'`, `'02'`, `'05'` |
| 6 | the template literal joins them with `:` | `'01:02:05'` |

**Time complexity:** O(1). A fixed number of arithmetic operations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `0` gives `00:00:00`. Hours above 99 keep all their digits, because `padStart` never cuts. `3600` gives `01:00:00`.

**Additional test:** `formatClock(360000)` returns `'100:00:00'` (asserted above).

### Solution 35: Print Once

```js
const assert = require('node:assert/strict');
const { format } = require('node:util');

// Testing helper (treat it as a black box for now): runs fn and returns the lines it printed.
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

function printAllAtOnce(lines) {
  console.log(lines.join('\n'));
}

// Version A, for comparison: one call per line.
function printLineByLine(lines) {
  for (const line of lines) {
    console.log(line);
  }
}

assert.deepEqual(captureLogs(() => printAllAtOnce(['a', 'b', 'c'])), ['a\nb\nc']);
assert.deepEqual(captureLogs(() => printAllAtOnce([])), ['']); // edge case: still one call
assert.equal(captureLogs(() => printLineByLine(['a', 'b', 'c'])).length, 3); // version A makes 3 calls
assert.equal(
  captureLogs(() => printLineByLine(['a', 'b', 'c'])).join('\n'),
  captureLogs(() => printAllAtOnce(['a', 'b', 'c']))[0],
); // additional test: both versions show the same picture
console.log('Solution 35: all tests passed');
```

**Approach:** `join('\n')` turns the array into one string that already contains every line break, and a single `console.log` writes it. Printed, it looks exactly like version A (a call per line), because a `\n` inside a string starts a new line just as the newline that `console.log` adds after each call does. What changes is the number of calls: 1 instead of n.

**Dry run:** for `['a', 'b', 'c']`.

| Step | What happens | Calls to `console.log` so far |
|---|---|---|
| 1 | `lines.join('\n')` builds `'a\nb\nc'` | 0 |
| 2 | `console.log('a\nb\nc')` prints three lines | 1 |

Version A would make one call per element: 1, 2, then 3.

**Time complexity:** O(c), where c is the total number of characters in all the lines (building the joined string). The number of **output calls** is 1 for version B and n for version A.

**Space complexity:** O(c) auxiliary, because the joined string holds all the text at once. That is the trade-off: version A prints in small pieces without a big string.

**Edge cases:** An empty array joins to `''`, so one call prints one empty line. Printing nothing at all would need an `if` that skips the call.

**Additional test:** the output of both versions, rejoined, is the same text (asserted above).

### Solution 36: CSV with a Header

```js
const assert = require('node:assert/strict');

function parseCsvRecords(text) {
  const lines = [];
  for (const line of text.split('\n')) {
    if (line.trim() !== '') {
      lines.push(line);
    }
  }
  if (lines.length === 0) {
    return [];
  }

  const headers = [];
  for (const name of lines[0].split(',')) {
    headers.push(name.trim());
  }

  const records = [];
  for (let row = 1; row < lines.length; row += 1) {
    const cells = lines[row].split(',');
    const record = {};
    for (let col = 0; col < headers.length; col += 1) {
      record[headers[col]] = cells[col].trim();
    }
    records.push(record);
  }
  return records;
}

assert.deepEqual(parseCsvRecords('name,age\nAda,36\nLinus,54\n'), [
  { name: 'Ada', age: '36' },
  { name: 'Linus', age: '54' },
]);
assert.deepEqual(parseCsvRecords('id,title\n'), []); // edge case: header only
assert.deepEqual(parseCsvRecords(' a , b \n 1 , 2 '), [{ a: '1', b: '2' }]); // additional test: spaces around cells
assert.deepEqual(parseCsvRecords(''), []);
console.log('Solution 36: all tests passed');
```

**Approach:** The first line is a recipe for reading the others. After dropping blank lines, the header is cut at commas to give the keys. For every following line, the cells are cut the same way, and cell number `col` is stored under the key `headers[col]`, using square brackets so that the key's **text** becomes the property name. Cells are trimmed, and all values stay strings.

**Dry run:** for `'name,age\nAda,36\nLinus,54\n'`; the non-blank lines are three.

| Step | What happens | Result |
|---|---|---|
| 1 | header `'name,age'` split at commas, trimmed | `headers` is `['name', 'age']` |
| 2 | row 1: `'Ada,36'` gives cells `['Ada', '36']` | `record` is `{ name: 'Ada', age: '36' }` |
| 3 | row 2: `'Linus,54'` gives cells `['Linus', '54']` | `record` is `{ name: 'Linus', age: '54' }` |
| 4 | no more lines | `records` has both objects |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(n) auxiliary for the lines, cells and records.

**Edge cases:** A header with no records, or empty text, gives `[]`. A record with fewer cells than the header would make `cells[col]` undefined and crash `.trim()`; the constraints rule that out.

**Additional test:** `' a , b \n 1 , 2 '` gives `[{ a: '1', b: '2' }]` (asserted above).

### Solution 37: Several Test Cases

```js
const assert = require('node:assert/strict');

function solveTestCases(text) {
  const lines = [];
  for (const line of text.split('\n')) {
    const clean = line.trim();
    if (clean !== '') {
      lines.push(clean);
    }
  }

  const caseCount = Number(lines[0]);
  const results = [];
  let position = 1;
  for (let caseNumber = 1; caseNumber <= caseCount; caseNumber += 1) {
    const n = Number(lines[position]);
    const numbers = [];
    for (const piece of lines[position + 1].split(' ')) {
      if (piece !== '') {
        numbers.push(Number(piece));
      }
    }
    let largest = numbers[0];
    for (let k = 1; k < n; k += 1) {
      if (numbers[k] > largest) {
        largest = numbers[k];
      }
    }
    results.push(`Case #${caseNumber}: ${largest}`);
    position = position + 2;
  }
  return results.join('\n');
}

assert.equal(solveTestCases('2\n3\n4 9 2\n2\n-5 -1\n'), 'Case #1: 9\nCase #2: -1');
assert.equal(solveTestCases('0\n'), ''); // edge case: no cases
assert.equal(solveTestCases('1\n1\n7\n'), 'Case #1: 7');
assert.equal(solveTestCases('1\n3\n 1   5  2 \n'), 'Case #1: 5'); // additional test: extra spaces
console.log('Solution 37: all tests passed');
```

**Approach:** After cleaning, the input is a list of lines with a regular structure: line 0 is `T`, then pairs of lines. A `position` pointer starts at 1 and jumps by 2 per case, so the code reads `n` at `position` and the numbers at `position + 1`. The largest starts as the **first** number, not as 0, so all-negative cases work. `n` bounds the scan, and the result is built as text with the case number, joined with `\n`.

**Dry run:** for `'2\n3\n4 9 2\n2\n-5 -1\n'`, whose cleaned lines are `['2', '3', '4 9 2', '2', '-5 -1']`.

| Case | `position` | `n` | `numbers` | `largest` | Result line |
|---|---|---|---|---|---|
| 1 | 1 | 3 | `[4, 9, 2]` | 9 | `Case #1: 9` |
| 2 | 3 | 2 | `[-5, -1]` | -1 | `Case #2: -1` |

**Time complexity:** O(c), where c is the number of characters in `text`.

**Space complexity:** O(c) auxiliary for the lines and numbers.

**Edge cases:** `T = 0` gives an empty result. Extra spaces between numbers produce empty pieces that are skipped. A single-number case never runs the inner `for`.

**Additional test:** `'1\n3\n 1   5  2 \n'` returns `'Case #1: 5'` (asserted above).

### Solution 38: Blank-Line Groups

```js
const assert = require('node:assert/strict');

function largestGroupTotal(text) {
  let best = 0;
  let current = 0;
  for (const line of text.split('\n')) {
    if (line.trim() === '') {
      if (current > best) {
        best = current;
      }
      current = 0;
    } else {
      current = current + Number(line);
    }
  }
  if (current > best) {
    best = current;
  }
  return String(best);
}

assert.equal(largestGroupTotal('1\n2\n\n10\n\n3\n4\n5\n'), '12');
assert.equal(largestGroupTotal('5\n'), '5');
assert.equal(largestGroupTotal('7\n\n7'), '7'); // edge case: no blank line after the last group
assert.equal(largestGroupTotal('1\n1\n1\n\n2'), '3'); // additional test: the last group is not the largest
console.log('Solution 38: all tests passed');
```

**Approach:** Two boxes tell the whole story: `current` is the total of the group being read, and `best` is the largest total of any finished group. A blank line finishes a group, so the code compares, then resets `current` to 0. A non-blank line adds to `current`. The last group may end at the end of the text with no blank line after it, so one more comparison happens after the loop. Starting `best` at 0 is safe only because all numbers are positive.

**Dry run:** for `'1\n2\n\n10\n'`, which splits into `['1', '2', '', '10', '']`.

| Step | `line` | Action | `current` | `best` |
|---|---|---|---|---|
| 1 | `'1'` | add | 1 | 0 |
| 2 | `'2'` | add | 3 | 0 |
| 3 | `''` | group ends: 3 > 0, so `best` is 3; reset | 0 | 3 |
| 4 | `'10'` | add | 10 | 3 |
| 5 | `''` | group ends: 10 > 3, so `best` is 10; reset | 0 | 10 |

After the loop, `0 > 10` is false, and the answer is `'10'`.

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(n) auxiliary for the array of lines.

**Edge cases:** Without a trailing newline the final group is closed only by the check after the loop (the `'7\n\n7'` test). Two blank lines in a row just reset to 0 again.

**Additional test:** `'1\n1\n1\n\n2'` returns `'3'` (asserted above).

### Solution 39: Stop at Zero

```js
const assert = require('node:assert/strict');

function sumUntilZero(text) {
  let sum = 0;
  for (const line of text.split('\n')) {
    const clean = line.trim();
    if (clean === '') {
      continue;
    }
    const value = Number(clean);
    if (value === 0) {
      break;
    }
    sum = sum + value;
  }
  return String(sum);
}

assert.equal(sumUntilZero('5\n7\n0\n100\n'), '12');
assert.equal(sumUntilZero('4\n6\n'), '10');
assert.equal(sumUntilZero('0\n9\n'), '0'); // edge case: the zero comes first
assert.equal(sumUntilZero('3\n\n4\n0'), '7'); // additional test: a blank line in the middle
console.log('Solution 39: all tests passed');
```

**Approach:** Each line is one of three things: blank (skip it with `continue`), the sentinel `0` (stop with `break`), or a number to add. The order of the checks matters: the blank check comes first, because `Number('')` is `0` and an empty line would otherwise be mistaken for the stop marker. The `break` leaves the loop at once, so nothing after the zero is read.

**Dry run:** for `'5\n7\n0\n100\n'`.

| Step | `clean` | `value` | Action | `sum` |
|---|---|---|---|---|
| 1 | `'5'` | 5 | add | 5 |
| 2 | `'7'` | 7 | add | 12 |
| 3 | `'0'` | 0 | sentinel: `break` | 12 |

`'100'` and the empty piece at the end are never looked at.

**Time complexity:** O(n), where n is the number of characters read (at most the whole text).

**Space complexity:** O(n) auxiliary for the array of lines.

**Edge cases:** A leading zero gives `'0'`. With no zero, every line counts, including the last one with no newline. Blank lines are skipped, not treated as zero.

**Additional test:** `'3\n\n4\n0'` returns `'7'` (asserted above).

### Solution 40: Round-Trip JSON

```js
const assert = require('node:assert/strict');

function reshapeJson(jsonText) {
  const people = JSON.parse(jsonText);
  const result = [];
  for (const person of people) {
    result.push({
      fullName: person.first + ' ' + person.last,
      isAdult: person.age >= 18,
    });
  }
  return JSON.stringify(result, null, 2);
}

const input = '[{"first":"Ada","last":"Lovelace","age":36},{"first":"Tim","last":"Kid","age":9}]';
const expected = [
  '[',
  '  {',
  '    "fullName": "Ada Lovelace",',
  '    "isAdult": true',
  '  },',
  '  {',
  '    "fullName": "Tim Kid",',
  '    "isAdult": false',
  '  }',
  ']',
].join('\n');
assert.equal(reshapeJson(input), expected);
assert.equal(reshapeJson('[]'), '[]'); // edge case: no people
assert.equal(JSON.parse(reshapeJson(input))[1].isAdult, false); // additional test: the output is valid JSON again
assert.equal(reshapeJson('[{"first":"A","last":"B","age":18}]').includes('"isAdult": true'), true); // 18 counts as an adult
console.log('Solution 40: all tests passed');
```

**Approach:** Three steps that mirror the lesson's parse, compute, format. `JSON.parse` turns the text into real arrays and objects. A loop builds a new object for each person (`age >= 18` is already a boolean, so it needs no `if`). `JSON.stringify(result, null, 2)` turns the new array back into text: the middle argument (`null`) means "keep every property", and the last one means "indent by two spaces per level", which makes the output readable and gives it its newlines.

**Dry run:** for the first person, `{ first: 'Ada', last: 'Lovelace', age: 36 }`.

| Step | Expression | Value |
|---|---|---|
| 1 | `JSON.parse(jsonText)` | an array of two objects |
| 2 | `person.first + ' ' + person.last` | `'Ada Lovelace'` |
| 3 | `person.age >= 18` | `true` |
| 4 | `result` after the loop | `[{ fullName: 'Ada Lovelace', isAdult: true }, { fullName: 'Tim Kid', isAdult: false }]` |
| 5 | `JSON.stringify(result, null, 2)` | the ten-line text in `expected` |

**Time complexity:** O(n), where n is the number of characters in `jsonText` (parsing and writing are each linear).

**Space complexity:** O(n) auxiliary for the parsed data, the new objects and the output text.

**Edge cases:** `'[]'` parses to an empty array and stringifies to `'[]'`. An age of exactly 18 counts as adult. Text that is not valid JSON would make `JSON.parse` stop with an error; the next lesson shows how to handle that.

**Additional test:** the output can itself be parsed again, and `isAdult` of the second person is `false` (asserted above).

### Solution 41: Word Counts Report

```js
const assert = require('node:assert/strict');

function wordCountReport(text) {
  const counts = {};
  const pieces = text.toLowerCase().replaceAll('\n', ' ').split(' ');
  for (const word of pieces) {
    if (word === '') {
      continue;
    }
    if (Object.hasOwn(counts, word)) {
      counts[word] = counts[word] + 1;
    } else {
      counts[word] = 1;
    }
  }

  const lines = [];
  for (const word of Object.keys(counts).sort()) {
    lines.push(`${word}: ${counts[word]}`);
  }
  return lines.join('\n');
}

assert.equal(wordCountReport('the cat The dog\nthe end'), 'cat: 1\ndog: 1\nend: 1\nthe: 3');
assert.equal(wordCountReport(''), ''); // edge case: no words
assert.equal(wordCountReport('constructor constructor'), 'constructor: 2'); // a name every object already knows
assert.equal(wordCountReport('b a  b\n'), 'a: 1\nb: 2'); // additional test: extra spaces, trailing newline
console.log('Solution 41: all tests passed');
```

**Approach:** An object works as a set of counters: each word is a key and its count is the value. Lowercasing first makes `The` and `the` one key, and changing newlines to spaces gives a single separator. For each word, `Object.hasOwn(counts, word)` asks whether the object **itself** has that key yet. A plain `counts[word]` lookup would be fooled by names every object inherits, such as `constructor`. Then `Object.keys(...).sort()` lists the words alphabetically, and one line per word is built and joined.

**Dry run:** for `'the cat The dog\nthe end'`, which becomes the words `the cat the dog the end`.

| Step | `word` | `hasOwn`? | `counts` afterwards |
|---|---|---|---|
| 1 | `'the'` | no | `{ the: 1 }` |
| 2 | `'cat'` | no | `{ the: 1, cat: 1 }` |
| 3 | `'the'` | yes | `{ the: 2, cat: 1 }` |
| 4 | `'dog'` | no | `{ the: 2, cat: 1, dog: 1 }` |
| 5 | `'the'` | yes | `{ the: 3, cat: 1, dog: 1 }` |
| 6 | `'end'` | no | `{ the: 3, cat: 1, dog: 1, end: 1 }` |

Sorted keys: `cat`, `dog`, `end`, `the`.

**Time complexity:** O(n + k log k), where n is the number of characters in `text` and k is the number of distinct words (the sort).

**Space complexity:** O(n) auxiliary for the pieces, plus O(k) for the counts.

**Edge cases:** Empty text has no keys, so the result is `''`. The word `constructor` is counted correctly because of `hasOwn`. The default `sort()` orders text by character codes, which is alphabetical for lowercase words.

**Additional test:** `'b a  b\n'` returns `'a: 1\nb: 2'` (asserted above).

### Solution 42: Command Stream

```js
const assert = require('node:assert/strict');

function runCommands(text) {
  let total = 0;
  const output = [];
  for (const line of text.split('\n')) {
    const clean = line.trim();
    if (clean === '') {
      continue;
    }
    const parts = clean.split(' ');
    const command = parts[0];
    if (command === 'ADD') {
      total = total + Number(parts[1]);
    } else if (command === 'SUB') {
      total = total - Number(parts[1]);
    } else if (command === 'RESET') {
      total = 0;
    } else if (command === 'SHOW') {
      output.push(`Total: ${total}`);
    } else {
      output.push(`Unknown command: ${clean}`);
    }
  }
  return output.join('\n');
}

assert.equal(
  runCommands('ADD 5\nADD 3\nSHOW\nSUB 2\nSHOW\nRESET\nSHOW\nJUMP\n'),
  'Total: 8\nTotal: 6\nTotal: 0\nUnknown command: JUMP',
);
assert.equal(runCommands('ADD 1\n'), ''); // edge case: nothing is ever shown
assert.equal(runCommands('SHOW'), 'Total: 0'); // additional test: the total starts at 0
assert.equal(runCommands('add 1\nJUMP 3'), 'Unknown command: add 1\nUnknown command: JUMP 3'); // case-sensitive
console.log('Solution 42: all tests passed');
```

**Approach:** This is a tiny interpreter. The box `total` is the program's **state**: it lives across lines, which is why it is declared before the loop. Each line is cut at its first space into a command word and an argument, and an `if` / `else if` chain picks the action. Only `SHOW` and unknown commands add to the output, so state changes (`ADD`, `SUB`, `RESET`) leave no trace. The recorded lines are joined once at the end.

**Dry run:** for `'ADD 5\nADD 3\nSHOW\nSUB 2\nSHOW\nRESET\nSHOW\nJUMP\n'`.

| Step | Line | Action | `total` | Recorded |
|---|---|---|---|---|
| 1 | `ADD 5` | add 5 | 5 | |
| 2 | `ADD 3` | add 3 | 8 | |
| 3 | `SHOW` | record | 8 | `Total: 8` |
| 4 | `SUB 2` | subtract 2 | 6 | |
| 5 | `SHOW` | record | 6 | `Total: 6` |
| 6 | `RESET` | set to 0 | 0 | |
| 7 | `SHOW` | record | 0 | `Total: 0` |
| 8 | `JUMP` | unknown: record | 0 | `Unknown command: JUMP` |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(n) auxiliary for the lines and the output.

**Edge cases:** Blank lines are skipped, and the empty piece after a trailing newline falls into that rule. Lowercase `add` is not `ADD`, so it is reported as unknown.

**Additional test:** `runCommands('SHOW')` returns `'Total: 0'` (asserted above).

### Solution 43: Histogram

```js
const assert = require('node:assert/strict');

function buildHistogram(text, maxValue) {
  const counts = [];
  for (let value = 1; value <= maxValue; value += 1) {
    counts.push(0);
  }

  for (const piece of text.replaceAll('\n', ' ').split(' ')) {
    if (piece !== '') {
      const value = Number(piece);
      counts[value - 1] = counts[value - 1] + 1;
    }
  }

  const lines = [];
  for (let value = 1; value <= maxValue; value += 1) {
    const count = counts[value - 1];
    lines.push(`${value} | ${'#'.repeat(count)} (${count})`);
  }
  return lines.join('\n');
}

assert.equal(buildHistogram('1 3 3 2 3 1', 3), '1 | ## (2)\n2 | # (1)\n3 | ### (3)');
assert.equal(buildHistogram('', 2), '1 |  (0)\n2 |  (0)'); // edge case: nothing counted
assert.equal(buildHistogram('2\n2\n2', 2), '1 |  (0)\n2 | ### (3)'); // additional test: values on separate lines
assert.equal(buildHistogram('1', 1), '1 | # (1)');
console.log('Solution 43: all tests passed');
```

**Approach:** Value `v` gets its own counter at index `v - 1`, so the counters are an array of `maxValue` zeros built with a loop. A second loop reads every number from the text and adds 1 to its counter. A third loop turns each counter into a line: the value, a bar made with `repeat(count)`, and the count in parentheses. Counting first and formatting afterwards keeps the two jobs separate, so a value that never occurred still gets its line.

**Dry run:** for `'1 3 3 2 3 1'` with `maxValue` 3; `counts` starts as `[0, 0, 0]`.

| Step | `piece` | Counter changed | `counts` afterwards |
|---|---|---|---|
| 1 | `'1'` | index 0 | `[1, 0, 0]` |
| 2 | `'3'` | index 2 | `[1, 0, 1]` |
| 3 | `'3'` | index 2 | `[1, 0, 2]` |
| 4 | `'2'` | index 1 | `[1, 1, 2]` |
| 5 | `'3'` | index 2 | `[1, 1, 3]` |
| 6 | `'1'` | index 0 | `[2, 1, 3]` |

The lines are then `1 | ## (2)`, `2 | # (1)` and `3 | ### (3)`.

**Time complexity:** O(n + m + b), where n is the number of characters in `text`, m is `maxValue`, and b is the total bar length (at most the number of values).

**Space complexity:** O(m) auxiliary for the counters, plus the output.

**Edge cases:** An empty text leaves every counter at 0, so each line has the empty bar and `(0)`. A value outside `1..maxValue` would write to a missing index, which the constraints exclude.

**Additional test:** `buildHistogram('2\n2\n2', 2)` returns `'1 |  (0)\n2 | ### (3)'` (asserted above).

### Solution 44: Mini Calculator

```js
const assert = require('node:assert/strict');

function calculateFromArgs(args) {
  if (args.length !== 3) {
    return 'Usage: calc <add|sub|mul|div> <a> <b>';
  }
  const operation = args[0];
  const a = Number(args[1]);
  const b = Number(args[2]);
  if (Number.isNaN(a)) {
    return `Error: not a number: ${args[1]}`;
  }
  if (Number.isNaN(b)) {
    return `Error: not a number: ${args[2]}`;
  }

  let result = 0;
  if (operation === 'add') {
    result = a + b;
  } else if (operation === 'sub') {
    result = a - b;
  } else if (operation === 'mul') {
    result = a * b;
  } else if (operation === 'div') {
    if (b === 0) {
      return 'Error: cannot divide by zero';
    }
    result = a / b;
  } else {
    return `Unknown operation: ${operation}`;
  }
  return String(result);
}

assert.equal(calculateFromArgs(['add', '3', '4']), '7');
assert.equal(calculateFromArgs(['div', '7', '2']), '3.5');
assert.equal(calculateFromArgs(['div', '1', '0']), 'Error: cannot divide by zero');
assert.equal(calculateFromArgs(['pow', '2', '3']), 'Unknown operation: pow');
assert.equal(calculateFromArgs(['add', 'x', '4']), 'Error: not a number: x');
assert.equal(calculateFromArgs(['add', '3']), 'Usage: calc <add|sub|mul|div> <a> <b>'); // edge case: too few arguments
assert.equal(calculateFromArgs(['mul', '2.5', '4']), '10'); // additional test: a decimal factor
console.log('Solution 44: all tests passed');
```

**Approach:** Validation is a series of gates, and the order is part of the specification. Each gate returns early with its own message, so the later code can assume everything before it was fine. Count first (so `args[1]` exists), then each number, then the operation, and the division-by-zero check lives inside the `div` branch, since only division cares. The final `String(result)` makes the answer text, ready to print.

**Dry run:**

| Call | Gate that fires | Returned |
|---|---|---|
| `['add', '3', '4']` | none; `3 + 4` | `'7'` |
| `['add', '3']` | length is 2, not 3 | the usage text |
| `['add', 'x', '4']` | `Number('x')` is `NaN` | `'Error: not a number: x'` |
| `['pow', '2', '3']` | numbers fine; no operation matches | `'Unknown operation: pow'` |
| `['div', '1', '0']` | inside `div`: `b === 0` | `'Error: cannot divide by zero'` |

**Time complexity:** O(1). A fixed number of checks on a fixed number of arguments.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Results print as JavaScript prints numbers (`0.1 + 0.2` would show `0.30000000000000004`). Because the numbers are checked before the operation, `['pow', 'x', '3']` reports the bad number, as the specification requires.

**Additional test:** `calculateFromArgs(['mul', '2.5', '4'])` returns `'10'` (asserted above).

### Solution 45: Report Card

```js
const assert = require('node:assert/strict');

function gradeFor(average) {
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

function buildReportCard(text) {
  const lines = [];
  let bestName = '';
  let bestAverage = -1;
  for (const line of text.split('\n')) {
    const clean = line.trim();
    if (clean === '') {
      continue;
    }
    const parts = clean.split(' ');
    const name = parts[0];
    let sum = 0;
    for (let i = 1; i < parts.length; i += 1) {
      sum = sum + Number(parts[i]);
    }
    const average = sum / (parts.length - 1);
    lines.push(name.padEnd(8) + average.toFixed(1).padStart(6) + '  ' + gradeFor(average));
    if (average > bestAverage) {
      bestAverage = average;
      bestName = name;
    }
  }
  if (lines.length === 0) {
    return 'No students';
  }
  lines.push('Best: ' + bestName);
  return lines.join('\n');
}

const expected = [
  'Ada       95.0  A',
  'Linus     72.5  C',
  'Grace     85.0  B',
  'Best: Ada',
].join('\n');
assert.equal(buildReportCard('Ada 90 95 100\nLinus 70 75\nGrace 85 80 90\n'), expected);
assert.equal(buildReportCard('\n'), 'No students'); // edge case: no students
assert.equal(buildReportCard('Zed 50\nAmy 50\n'), 'Zed       50.0  D\nAmy       50.0  D\nBest: Zed'); // additional test: a tie keeps the first
assert.equal(buildReportCard('Bo 89 90 90'), 'Bo        89.7  B\nBest: Bo');
console.log('Solution 45: all tests passed');
```

**Approach:** Each line goes through parse, compute, format. The line is cut into the name and the scores, the scores are summed in a loop that starts at index 1 (index 0 is the name), and the average divides by the number of scores, `parts.length - 1`. The grade comes from the exact average through a small helper, and only then is the average rounded to one decimal for display. `bestAverage` starts at `-1` (below any real average), and the strict `>` means that in a tie the first student stays best.

**Dry run:** for `'Ada 90 95 100\nLinus 70 75\n'`.

| Step | `parts` | `sum` | `average` | Line built | `bestName` |
|---|---|---|---|---|---|
| 1 | `['Ada', '90', '95', '100']` | 285 | 285 / 3 = 95 | `Ada       95.0  A` | `Ada` |
| 2 | `['Linus', '70', '75']` | 145 | 145 / 2 = 72.5 | `Linus     72.5  C` | `Ada` (72.5 is not above 95) |

At the end the line `Best: Ada` is added.

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(n) auxiliary for the lines.

**Edge cases:** Blank input gives `No students`. A tie keeps the earlier student. An average such as 89.67 shows as `89.7` but is graded `B`, because the grade uses the exact value.

**Additional test:** a tie `'Zed 50\nAmy 50\n'` gives `Best: Zed` (asserted above).

### Solution 46: Sort Numerically

```js
const assert = require('node:assert/strict');

function sortedNumbersLine(text) {
  const numbers = [];
  for (const piece of text.replaceAll('\n', ' ').split(' ')) {
    if (piece.trim() !== '') {
      numbers.push(Number(piece));
    }
  }
  numbers.sort((a, b) => a - b);
  return numbers.join(' ');
}

assert.equal(sortedNumbersLine('10 9 1 25'), '1 9 10 25');
assert.equal(sortedNumbersLine('-3 2 -10'), '-10 -3 2');
assert.equal(sortedNumbersLine(''), ''); // edge case: no numbers
assert.equal(sortedNumbersLine('5\n3\n'), '3 5'); // additional test: numbers on separate lines
assert.deepEqual([10, 9, 1].sort(), [1, 10, 9]); // the trap: the default sort compares text
console.log('Solution 46: all tests passed');
```

**Approach:** Parse first, so the array holds real numbers. Without arguments `sort` converts the items to text and compares those, which is why `10` lands before `9`. The comparison function `(a, b) => a - b` fixes that: `sort` calls it with two items, and a **negative** result means `a` goes first, **positive** means `b` goes first, and zero means they are equal. For numbers, `a - b` is exactly that signal. `join(' ')` then makes the output line. (`sort` changes the array it is called on, which is fine here because the array is our own.)

**Dry run:** for `'10 9 1 25'`. The parsed array is `[10, 9, 1, 25]`. The engine decides which pairs to compare; these are typical ones.

| Pair `(a, b)` | `a - b` | Meaning |
|---|---|---|
| `(10, 9)` | 1 | positive: `9` goes before `10` |
| `(10, 1)` | 9 | positive: `1` goes before `10` |
| `(9, 1)` | 8 | positive: `1` goes before `9` |
| `(1, 25)` | -24 | negative: `1` stays before `25` |

The result is `[1, 9, 10, 25]`, joined as `'1 9 10 25'`.

**Time complexity:** O(n log n), where n is the number of values (the sort dominates; parsing is linear in the characters).

**Space complexity:** O(n) auxiliary for the array and the output text.

**Edge cases:** Empty text gives an empty array, and `[].join(' ')` is `''`. Negative numbers sort correctly because the comparison uses their values.

**Additional test:** `sortedNumbersLine('5\n3\n')` returns `'3 5'` (asserted above).

### Solution 47: Validation Messages

```js
const assert = require('node:assert/strict');

function checkNumberLines(text) {
  const lines = text.split('\n');
  if (lines[lines.length - 1] === '') {
    lines.pop();
  }
  const messages = [];
  for (let i = 0; i < lines.length; i += 1) {
    const clean = lines[i].trim();
    if (clean === '') {
      messages.push(`Line ${i + 1}: line is empty`);
    } else if (Number.isNaN(Number(clean))) {
      messages.push(`Line ${i + 1}: "${clean}" is not a number`);
    }
  }
  return messages;
}

assert.deepEqual(checkNumberLines('5\nabc\n7'), ['Line 2: "abc" is not a number']);
assert.deepEqual(checkNumberLines('1\n\n3\n'), ['Line 2: line is empty']);
assert.deepEqual(checkNumberLines('1\n2\n'), []);
assert.deepEqual(checkNumberLines(''), []); // edge case: empty text has no lines to complain about
assert.deepEqual(checkNumberLines('x\n\ny'), [
  'Line 1: "x" is not a number',
  'Line 2: line is empty',
  'Line 3: "y" is not a number',
]); // additional test: several problems, reported in order
console.log('Solution 47: all tests passed');
```

**Approach:** A text that ends with a newline splits into one extra empty piece, which is not a real line, so it is removed with `pop()` (only when it is empty, so a missing final newline is fine). The loop uses an index because the message must say which line is wrong, and `i + 1` turns the 0-based index into the 1-based number a person reads. The blank check comes first, because `Number('')` is `0` and would pass the number test. The function **returns** the problems instead of stopping, so a caller can show all of them at once.

**Dry run:** for `'5\nabc\n7'`; the lines are `['5', 'abc', '7']` (no final empty piece to remove).

| `i` | `clean` | Empty? | `Number.isNaN(Number(clean))` | Message added |
|---|---|---|---|---|
| 0 | `'5'` | no | false | none |
| 1 | `'abc'` | no | true | `Line 2: "abc" is not a number` |
| 2 | `'7'` | no | false | none |

**Time complexity:** O(n), where n is the number of characters in `text`.

**Space complexity:** O(n) auxiliary for the lines and messages.

**Edge cases:** Empty text splits into `['']`, which is popped, leaving no lines. A text of just `'\n'` is one empty line, so it yields the message for line 1. Windows `\r` is removed by `trim`.

**Additional test:** three bad lines produce three messages in order (asserted above).

### Solution 48: Nested Inventory Printer

```js
const assert = require('node:assert/strict');

function formatInventory(inventory) {
  const lines = [];
  for (const [category, items] of Object.entries(inventory)) {
    let totalQuantity = 0;
    for (const item of items) {
      totalQuantity = totalQuantity + item.qty;
    }
    lines.push(`${category} (${totalQuantity} items):`);
    for (const item of items) {
      lines.push(`  - ${item.name} x${item.qty}`);
    }
  }
  return lines.join('\n');
}

const inventory = {
  fruit: [{ name: 'apple', qty: 3 }, { name: 'pear', qty: 2 }],
  veg: [{ name: 'kale', qty: 1 }],
};
assert.equal(
  formatInventory(inventory),
  'fruit (5 items):\n  - apple x3\n  - pear x2\nveg (1 items):\n  - kale x1',
);
assert.equal(formatInventory({ toys: [] }), 'toys (0 items):'); // edge case: a category with no items
assert.equal(formatInventory({}), ''); // additional test: an empty inventory
console.log('Solution 48: all tests passed');
```

**Approach:** Nested data produces nested loops. The outer loop walks the categories with `Object.entries`, which gives `[key, value]` pairs in the object's order, and the destructuring `[category, items]` names the two parts. For each category, a first inner loop adds the quantities (the header needs the total **before** the items are listed), then a second inner loop writes the indented item lines. Indentation is just two spaces in the template literal.

**Dry run:** for the `inventory` above.

| Step | Where we are | Total so far | Line added |
|---|---|---|---|
| 1 | category `fruit` | apple 3, pear 2: total 5 | `fruit (5 items):` |
| 2 | item `apple` | | `  - apple x3` |
| 3 | item `pear` | | `  - pear x2` |
| 4 | category `veg` | kale 1: total 1 | `veg (1 items):` |
| 5 | item `kale` | | `  - kale x1` |

**Time complexity:** O(c + i), where c is the number of categories and i is the total number of items (each item is visited twice).

**Space complexity:** O(c + i) auxiliary for the output lines.

**Edge cases:** A category with an empty array gets only its header, with a total of 0. An empty object gives `''`, because `[].join('\n')` is the empty string.

**Additional test:** `formatInventory({})` returns `''` (asserted above).

### Solution 49: Handle One Line at a Time

```js
const assert = require('node:assert/strict');

function makeRunningTotal() {
  let total = 0;
  function handleLine(line) {
    const clean = line.trim();
    if (clean === '') {
      return null;
    }
    if (clean === 'reset') {
      total = 0;
      return 'Total reset';
    }
    total = total + Number(clean);
    return `Total: ${total}`;
  }
  return handleLine;
}

const handle = makeRunningTotal();
assert.equal(handle('5'), 'Total: 5');
assert.equal(handle('7'), 'Total: 12');
assert.equal(handle('reset'), 'Total reset');
assert.equal(handle('4'), 'Total: 4');
assert.equal(handle(''), null); // edge case: a blank line prints nothing
const other = makeRunningTotal();
assert.equal(other('1'), 'Total: 1'); // additional test: a separate total
assert.equal(handle('1'), 'Total: 5'); // the first handler is unaffected
console.log('Solution 49: all tests passed');
```

**Approach:** `readline` calls your function once per line, so the total cannot live inside it: it would be created fresh every time. Putting `let total = 0;` in the **outer** function, and the handler inside, gives the handler a box that survives between calls. This is a closure: the returned function remembers the variables around where it was created. Each call to `makeRunningTotal()` creates a new `total`, so handlers are independent. The handler **returns** what should be printed (or `null`) instead of printing, which keeps it testable.

The real wiring (shown here, not executed) hands each line to the handler and prints the non-null answers:

```text
const readline = require('node:readline');

const handle = makeRunningTotal();
const reader = readline.createInterface({ input: process.stdin });
reader.on('line', (line) => {
  const answer = handle(line);
  if (answer !== null) {
    console.log(answer);
  }
});
```

```text
$ printf '5\n7\nreset\n4\n' | node running-total.js
Total: 5
Total: 12
Total reset
Total: 4
```

**Dry run:**

| Call | `clean` | Branch | `total` afterwards | Returned |
|---|---|---|---|---|
| `handle('5')` | `'5'` | number: `0 + 5` | 5 | `'Total: 5'` |
| `handle('7')` | `'7'` | number: `5 + 7` | 12 | `'Total: 12'` |
| `handle('reset')` | `'reset'` | reset | 0 | `'Total reset'` |
| `handle('4')` | `'4'` | number: `0 + 4` | 4 | `'Total: 4'` |
| `handle('')` | `''` | blank | 4 | `null` |

**Time complexity:** O(1) per line, apart from reading the characters of the line.

**Space complexity:** O(1) auxiliary: one number is kept between calls.

**Edge cases:** A blank line changes nothing and returns `null`. `reset` on a fresh handler returns `'Total reset'` and leaves the total at 0.

**Additional test:** a second handler starts at 0 and does not disturb the first (asserted above).

### Solution 50: Full Command-Line Tool

```js
const assert = require('node:assert/strict');

function runStatsTool(args, inputText) {
  const option = args[0];
  if (option !== '--sum' && option !== '--max' && option !== '--min' && option !== '--average') {
    return { stdout: '', stderr: 'Usage: stats --sum|--max|--min|--average', exitCode: 1 };
  }

  const numbers = [];
  for (const piece of inputText.replaceAll('\n', ' ').split(' ')) {
    const clean = piece.trim();
    if (clean === '') {
      continue;
    }
    const value = Number(clean);
    if (Number.isNaN(value)) {
      return { stdout: '', stderr: `Error: "${clean}" is not a number`, exitCode: 1 };
    }
    numbers.push(value);
  }
  if (numbers.length === 0) {
    return { stdout: '', stderr: 'Error: no numbers in input', exitCode: 1 };
  }

  let sum = 0;
  let largest = numbers[0];
  let smallest = numbers[0];
  for (const value of numbers) {
    sum = sum + value;
    if (value > largest) {
      largest = value;
    }
    if (value < smallest) {
      smallest = value;
    }
  }

  let stdout = '';
  if (option === '--sum') {
    stdout = String(sum);
  } else if (option === '--max') {
    stdout = String(largest);
  } else if (option === '--min') {
    stdout = String(smallest);
  } else {
    stdout = (sum / numbers.length).toFixed(2);
  }
  return { stdout: stdout, stderr: '', exitCode: 0 };
}

assert.deepEqual(runStatsTool(['--sum'], '3 4 5\n'), { stdout: '12', stderr: '', exitCode: 0 });
assert.deepEqual(runStatsTool(['--average'], '1 2\n'), { stdout: '1.50', stderr: '', exitCode: 0 });
assert.deepEqual(runStatsTool(['--max'], '4 x 9'), { stdout: '', stderr: 'Error: "x" is not a number', exitCode: 1 });
assert.deepEqual(runStatsTool([], '1 2'), {
  stdout: '',
  stderr: 'Usage: stats --sum|--max|--min|--average',
  exitCode: 1,
});
assert.deepEqual(runStatsTool(['--min'], '  \n'), { stdout: '', stderr: 'Error: no numbers in input', exitCode: 1 }); // edge case
assert.deepEqual(runStatsTool(['--min', 'extra'], '-5 3\n2'), { stdout: '-5', stderr: '', exitCode: 0 }); // additional test
console.log('Solution 50: all tests passed');
```

**Approach:** The function is the whole tool with its doors removed: arguments and input text come in as parameters, and the three outputs go back in one object, so a test can check stdout, stderr and the exit code without a terminal. The rules are early returns in the order the specification gives, so the code after each gate may assume the gate passed. Parsing stops at the first bad piece and reports it. The numbers are summarised in one pass (sum, largest, smallest), and the option picks which result to show. The thin wrapper (not executed) connects the real doors:

```text
const fs = require('node:fs');

const result = runStatsTool(process.argv.slice(2), fs.readFileSync(0, 'utf8'));
if (result.stdout !== '') {
  console.log(result.stdout);
}
if (result.stderr !== '') {
  console.error(result.stderr);
}
process.exitCode = result.exitCode;
```

```text
$ echo "3 4 5" | node stats.js --sum
12
$ echo "3 4 x" | node stats.js --max
Error: "x" is not a number
$ echo $?
1
```

(`$?` shows the exit code of the last command on macOS and Linux.)

**Dry run:** for `runStatsTool(['--max'], '4 x 9')`.

| Step | What happens | Result so far |
|---|---|---|
| 1 | `option` is `'--max'`: a known option, so the usage gate is passed | |
| 2 | piece `'4'`: `Number` gives 4, which is stored | `numbers` is `[4]` |
| 3 | piece `'x'`: `Number('x')` is `NaN` | return the error object |
| 4 | the piece `'9'` is never reached | `{ stdout: '', stderr: 'Error: "x" is not a number', exitCode: 1 }` |

For the first example (`--sum`, `'3 4 5\n'`) all gates pass, `numbers` is `[3, 4, 5]`, the sum is 12 and the object is `{ stdout: '12', stderr: '', exitCode: 0 }`.

**Time complexity:** O(n), where n is the number of characters in `inputText`.

**Space complexity:** O(k) auxiliary, where k is the number of numbers in the input (plus the output strings).

**Edge cases:** The option is checked before the input is read, so a missing option reports usage even when the input is also bad. Whitespace-only input has no numbers. Extra arguments after the first are ignored.

**Additional test:** `runStatsTool(['--min', 'extra'], '-5 3\n2')` returns stdout `'-5'` (asserted above).
