# Error Handling and Debugging: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 1**
> **Prerequisites:** [Input and Output](../13-input-and-output/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Tell **syntax**, **runtime** and **logic** errors apart, and read an error message and a **stack trace** to find the first line of your own code.
- Write `try/catch/finally` and predict which blocks run, and in what order, including `return` and rethrow.
- `throw` the right kind of error (`Error`, `TypeError`, `RangeError`) with a message that says what was wrong, what was expected and what arrived.
- Guard functions against failures that raise nothing by themselves: `NaN`, empty text, `undefined`, out-of-range indexes and `Infinity`.
- Catch the failure you expect and **rethrow** the rest, wrap errors with a `cause`, and report problems as values when failure is normal.
- Test failures with `assert.throws`, and debug logic errors by shrinking the input, comparing two versions, labelled `console.log` breadcrumbs and conditional pause points.
- Build small tools from these ideas: a retry helper, an input shrinker, a mini test runner and a safe calculator.

## The concept in brief

Errors come in three kinds. A **syntax error** stops the file before it starts, a **runtime error** stops it partway with a message, and a **logic error** finishes with a wrong answer and no message. A **stack trace** lists the waiting calls newest first, so you read the message and then the first line from your own file. `try` runs risky lines, `catch` receives the error if one is **thrown**, and `finally` always runs. Many bad values (`10 / 0`, `Number('abc')`, `Number('')`, `list[99]`) raise nothing, so a trustworthy function checks its input at the door and **fails early with a clear message**. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
try { risky } catch (error) { handle } finally { cleanup }    catch and finally are each optional, but one is needed
catch { handle }                                              no error box, when you do not need it
throw new Error('what was wrong, what was expected, got X');  building an error does nothing until you throw it
throw error;                                                  inside catch: pass the same error on (rethrow)
new Error('outer message', { cause: innerError })             wrap an earlier error; read it back as error.cause
error.name   error.message   error.code   error.cause        the parts to test (never the wording of Node's own messages)
assert.throws(() => call(), { name: 'RangeError', message: '...' })
```

- Check the type first, then `NaN`/empty, then the range. Order matters: `'49' < 0` is meaningless.
- `TypeError` means the wrong kind of value; `RangeError` means the right kind outside its allowed range; plain `Error` for the rest.
- Do not compare the wording of messages that Node itself writes (`JSON.parse` complaints, for instance); they change between versions. Messages **you** write are exact, and each problem states them.
- `assert.throws` needs a function to run: write `() => yourFunction(input)`, never `yourFunction(input)`.
- Every function name in this file is different, so you can keep all your solutions in one folder.

## Worked examples

### Worked Example 1: Guard a Function

**Restate the task.** `safeAverage(numbers)` should return the average of an array of numbers, but refuse input for which an average makes no sense, with clear errors.

**Inputs and output.** `numbers` can be anything. Output: the average. A non-array is a `TypeError` ("numbers must be an array"), an empty array is a `RangeError` ("cannot average an empty array"), and an item that is not a finite number is a `TypeError` ("every item must be a finite number").

**Solve it by hand first.** `[2, 4, 6]`: add to get 12, divide by 3, giving 4. For `[]` the division would be `0 / 0`, which is `NaN` and raises nothing, so we must check for emptiness ourselves.

**Plan in pseudocode.**

```text
if numbers is not an array              throw TypeError
if numbers is empty                     throw RangeError
total = 0
for each number in numbers
    if number is not a finite number    throw TypeError
    total = total + number
return total / how many numbers
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function safeAverage(numbers) {
  if (!Array.isArray(numbers)) {
    throw new TypeError('numbers must be an array');
  }
  if (numbers.length === 0) {
    throw new RangeError('cannot average an empty array');
  }
  let total = 0;
  for (const number of numbers) {
    if (!Number.isFinite(number)) {
      throw new TypeError('every item must be a finite number');
    }
    total = total + number;
  }
  return total / numbers.length;
}

assert.equal(safeAverage([2, 4, 6]), 4);
assert.throws(() => safeAverage([]), { name: 'RangeError', message: 'cannot average an empty array' });
assert.throws(() => safeAverage('abc'), { name: 'TypeError', message: 'numbers must be an array' });
assert.throws(() => safeAverage([1, 'x']), { name: 'TypeError', message: 'every item must be a finite number' });
console.log('safeAverage works');
```

```output
safeAverage works
```

**Trace of `safeAverage([2, 'x'])`.**

| Step | What happens | `total` | `number` |
|---|---|---|---|
| 1 | `Array.isArray` is true and the length is 2, so both guards pass | 0 | |
| 2 | first item: `Number.isFinite(2)` is true, so `total` becomes 2 | 2 | 2 |
| 3 | second item: `Number.isFinite('x')` is false, so `throw new TypeError(...)` | 2 | `'x'` |
| 4 | the function ends at once; no average is returned | | |

**Why this shape?** Every guard sits above the work, and each throws its own kind of error. Reaching the last line proves the input was sound.

### Worked Example 2: Find the Bug by Shrinking

**Restate the task.** `averageOfPositives(numbers)` should average only the positive numbers and give `0` when there are none. A user says `[4, -2, 8]` gives `4`, but the answer should be `6`. There is no error message, so this is a logic error.

**Reproduce and shrink.**

```js
function averageOfPositives(numbers) {
  let total = 0;
  for (const number of numbers) {
    if (number > 0) {
      total = total + number;
    }
  }
  return total / numbers.length;
}

console.log(averageOfPositives([4, 8]));
console.log(averageOfPositives([4, -2]));
console.log(averageOfPositives([4, -2, 8]));
```

```output
6
2
4
```

`[4, 8]` is right. `[4, -2]` is the smallest input that fails (it should give `4`, not `2`), so the negative number matters.

**Hypothesis and test.** The total only adds positives (`4`), but the divisor `numbers.length` counts **every** item (`2`). A breadcrumb `console.log('total:', total, 'length:', numbers.length)` before the `return` prints `total: 4 length: 2`, which confirms it.

**Fix and test.** Count the positives and divide by that count, with a guard for "none".

```js
const assert = require('node:assert/strict');

function averageOfPositives(numbers) {
  let total = 0;
  let count = 0;
  for (const number of numbers) {
    if (number > 0) {
      total = total + number;
      count = count + 1;
    }
  }
  if (count === 0) {
    return 0;
  }
  return total / count;
}

assert.equal(averageOfPositives([4, 8]), 6);
assert.equal(averageOfPositives([4, -2]), 4);
assert.equal(averageOfPositives([4, -2, 8]), 6);
assert.equal(averageOfPositives([-5]), 0);
console.log('averageOfPositives works');
```

```output
averageOfPositives works
```

**Why this shape?** The shrunk input pointed at one line, and the permanent assertions keep the bug from returning.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C2, C5, C6 and G.
2. **Do the problems in order.** Problems 01 to 10 teach one idea each; later problems reuse them.
3. **For every problem:**
   - Read the description and the example, and work the example out **by hand** first.
   - Copy the starter into a new file (for example `problem-01.js`), add `const assert = require('node:assert/strict');` at the top, and write one assertion per example. For a function that should throw, use `assert.throws(() => call(), { name, message })`.
   - Run `node problem-01.js` and read any error from the top.
   - Stuck? Open **Hint 1** only, then **Hint 2**. Hint 3 gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the solution and compare. Read its trace table.
4. **Tick the Practice status boxes** as you go.
5. **Stack traces are plain text.** In Problems 02, 21, 22, 31 and 46 your function receives a stack trace as a string, with forward-slash paths and `'\n'` line breaks. Nothing crashes for real.
6. **Predict first.** In Problems 09, 35 and 47 the function is given; you write what it will return, check by hand, and only then run it.
7. **Functions as inputs.** In Problems 41 to 43 you receive a small function and call it yourself. A call such as `task()` runs it; your own `try/catch` decides what to do if it throws.
8. **Printing.** Only Problem 19 prints (to the error channel). The solutions check it with a ready-made capture helper, which you can treat as a black box.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Which Kind of Error? | Beginner | telling syntax, runtime and logic errors apart |
| 2 | Read the Headline | Beginner | the first line of a stack trace |
| 3 | Name the Missing Box | Beginner | reading a ReferenceError message |
| 4 | Parse With a Fallback | Beginner | try/catch around JSON.parse |
| 5 | Make Each Error Happen | Beginner | the four built-in error names |
| 6 | Refuse a Bad Amount | Beginner | throwing an Error |
| 7 | Pick the Right Error Type | Beginner | TypeError versus RangeError |
| 8 | Say What You Expected | Beginner | a message with expected and received |
| 9 | Predict the Order | Beginner | order of try, catch and finally |
| 10 | Stop at the Throw | Beginner | the rest of try is skipped |
| 11 | Catch Without a Variable | Beginner | catch with no error box |
| 12 | Throw an Error, Not a String | Beginner | fixing a thrown string |
| 13 | Attach a Code | Beginner | extra properties on an error |
| 14 | Division Does Not Complain | Beginner | a silent Infinity |
| 15 | Undefined From an Index | Beginner | a silent out-of-range index |
| 16 | NaN Sneaks Through | Beginner | checking a conversion result |
| 17 | Off by One at the End | Beginner | a loop bound that produces NaN |
| 18 | The Box That Vanished | Beginner | a ReferenceError caused by scope |
| 19 | Send Warnings to stderr | Beginner | console.error for diagnostics |
| 20 | Label Your Logs | Beginner | breadcrumbs that show value and type |
| 21 | Who Crashed? | Basic | the function name in the first frame |
| 22 | First Line of My Code | Basic | skipping node: frames |
| 23 | Always Close the Door | Basic | finally for cleanup |
| 24 | Keep Going After a Failure | Basic | try/catch inside a loop |
| 25 | Blank Is Not Zero | Basic | the Number('') trap |
| 26 | Whole Numbers Only | Basic | strict parsing that parseInt does not do |
| 27 | Rethrow What You Cannot Handle | Basic | catch one kind, rethrow the rest |
| 28 | Report Every Problem | Basic | collecting all validation messages |
| 29 | Guard the Chain | Basic | optional chaining against TypeError |
| 30 | Wrap With Context | Basic | error.cause |
| 31 | Follow the Calls | Intermediate | the chain of callers in a stack trace |
| 32 | Time Must Be Real | Intermediate | multi-step input validation |
| 33 | Check Every Element | Intermediate | validating an array and its items |
| 34 | Failure as a Value | Intermediate | result objects instead of throwing |
| 35 | What Does finally Return? | Intermediate | the return value is chosen before finally runs |
| 36 | Spot the Disagreement | Intermediate | comparing two versions |
| 37 | Shortest Failing Prefix | Intermediate | shrinking a failing input |
| 38 | Conditional Breakpoint | Intermediate | finding the first bad step |
| 39 | The map and parseInt Trap | Intermediate | a bug that hides in small inputs |
| 40 | Write Your Own Assert | Intermediate | an assertion helper |
| 41 | Retry Until It Works | Medium | a retry loop that keeps the last error |
| 42 | Shrink the Failing Input | Medium | automatic input shrinking |
| 43 | Build a Mini Test Runner | Medium | counting passes, failures and crashes |
| 44 | Insert With Bounds Checks | Medium | index preconditions |
| 45 | Sorted Before You Search | Medium | checking a precondition |
| 46 | Bug Report From a Stack | Medium | combining stack-trace parsing |
| 47 | Follow the Nested Handlers | Medium | nested try, catch, finally and a rethrow |
| 48 | Describe Anything That Was Thrown | Medium | a cause chain and non-Error values |
| 49 | Validate a Config | Medium | one error carrying many problems |
| 50 | Safe Calculator | Medium | expected versus unexpected failures |

## Problems

### Problem 01: Which Kind of Error?

- **Difficulty:** Beginner
- **Concepts:** syntax, runtime and logic errors, `if`, `return`
- **Problem description:** A teammate describes what happened when they ran a program. Fill in `classifyError` so that it names the kind of error from two facts: did the program start running at all, and did it stop partway with an error message? A **syntax error** means the program never starts. A **runtime error** means it starts and then stops with a message. A **logic error** means it runs to the end but gives a wrong answer.
- **Input:** `programStarts` (boolean) and `crashesWithMessage` (boolean).
- **Output:** the string `'syntax'`, `'runtime'` or `'logic'`.
- **Constraints:** if `programStarts` is `false`, then `crashesWithMessage` is also `false`, because a program that never starts cannot stop partway.
- **Example:**

  ```text
  Input:  classifyError(false, false)
  Output: 'syntax'
  Input:  classifyError(true, true)
  Output: 'runtime'
  Input:  classifyError(true, false)
  Output: 'logic'
  ```

- **Explanation:** A file with a missing bracket never starts, so it is a syntax error. A program that starts and then dies on `undefined.length` is a runtime error. A program that starts, finishes and prints `50.08` instead of `54` is a logic error: nothing complained.
- **Hints:**
  - **Hint 1:** One question settles a whole kind of error: does the program start?
  - **Hint 2:** Once it has started, the second fact separates the two remaining kinds.
  - **Hint 3:** If it does not start, return `'syntax'`. Otherwise, if it crashes, return `'runtime'`. Otherwise return `'logic'`.
- **Starter code:**

  ```js
  function classifyError(programStarts, crashesWithMessage) {
    // TODO: return 'syntax', 'runtime' or 'logic'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Read the Headline

- **Difficulty:** Beginner
- **Concepts:** stack trace anatomy, `indexOf`, `slice`
- **Problem description:** The first line of a stack trace is its **headline**: the error name, a colon and the message. Everything after the first line is the list of calls. Fill in `errorHeadline` so that it returns only the first line of the text, which is everything before the first newline character (`'\n'`). If the text has no newline, the whole text is the headline.
- **Input:** `stackText`, a string whose lines are separated by `'\n'`.
- **Output:** the first line, without the newline.
- **Constraints:** `stackText` is never empty and never contains `'\r'`.
- **Example:**

  ```text
  Input:  errorHeadline('TypeError: x is not a function\n    at run (/app/a.js:3:5)')
  Output: 'TypeError: x is not a function'
  Input:  errorHeadline('Error: boom')
  Output: 'Error: boom'
  ```

- **Explanation:** In the first call the first `'\n'` sits right after `function`, so everything before it is the headline. The second text has no newline at all, so the whole text is returned.
- **Hints:**
  - **Hint 1:** Where does the first line end? Something marks that place.
  - **Hint 2:** `indexOf('\n')` gives the position of the first newline, or `-1` when there is none.
  - **Hint 3:** If the position is `-1`, return the whole text. Otherwise return `slice(0, position)`.
- **Starter code:**

  ```js
  function errorHeadline(stackText) {
    // TODO: return the text before the first '\n' (or all of it when there is none)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Name the Missing Box

- **Difficulty:** Beginner
- **Concepts:** reading a `ReferenceError` message, `slice`, string length
- **Problem description:** A `ReferenceError` message always names the box that does not exist: `ReferenceError: total is not defined`. Fill in `missingName` so that it returns only the name (`'total'`). The message always starts with the fixed text `'ReferenceError: '` and ends with the fixed text `' is not defined'`, so cut those two pieces off.
- **Input:** `message`, a string of exactly that shape.
- **Output:** the name between the two fixed pieces.
- **Constraints:** the name has at least one character and contains no spaces.
- **Example:**

  ```text
  Input:  missingName('ReferenceError: total is not defined')
  Output: 'total'
  Input:  missingName('ReferenceError: a is not defined')
  Output: 'a'
  ```

- **Explanation:** `'ReferenceError: '` is 16 characters long, so the name starts at position 16. `' is not defined'` is 15 characters long, so the name ends 15 characters before the end of the message.
- **Hints:**
  - **Hint 1:** The name sits between two pieces of text you already know word for word.
  - **Hint 2:** A string's `length` tells you how many characters to skip at the start and at the end.
  - **Hint 3:** `message.slice(prefix.length, message.length - suffix.length)`, once `prefix` and `suffix` hold the two fixed texts.
- **Starter code:**

  ```js
  function missingName(message) {
    // TODO: return the name between 'ReferenceError: ' and ' is not defined'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Parse With a Fallback

- **Difficulty:** Beginner
- **Concepts:** `try`, `catch`, `JSON.parse`, `return` inside `try`
- **Problem description:** Settings often arrive as JSON text, and the text can be damaged. `JSON.parse` throws a `SyntaxError` when it cannot read the text. Fill in `parseJsonOrFallback` so that it returns the parsed value when the text is valid JSON and returns `fallback` when it is not.
- **Input:** `text` (a string) and `fallback` (any value).
- **Output:** the parsed value, or `fallback` when parsing throws.
- **Constraints:** the text `'null'` is valid JSON and parses to `null`, which is a real result, not a failure.
- **Example:**

  ```text
  Input:  parseJsonOrFallback('{"volume": 7}', {})
  Output: { volume: 7 }
  Input:  parseJsonOrFallback('{"volume": ', {})
  Output: {}
  Input:  parseJsonOrFallback('null', 5)
  Output: null
  ```

- **Explanation:** The first text is valid, so its object is returned. The second ends in the middle of the object, so `JSON.parse` throws and the fallback is returned. The third is valid, so `null` comes back and the fallback `5` is ignored.
- **Hints:**
  - **Hint 1:** What happens to the lines after `JSON.parse` when it throws?
  - **Hint 2:** Put the call in a `try` block, and the fallback in the `catch` block.
  - **Hint 3:** `try { return JSON.parse(text); } catch (error) { return fallback; }`, laid out over several lines.
- **Starter code:**

  ```js
  function parseJsonOrFallback(text, fallback) {
    // TODO: return JSON.parse(text), or fallback when parsing throws
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Make Each Error Happen

- **Difficulty:** Beginner
- **Concepts:** `SyntaxError`, `ReferenceError`, `TypeError`, `RangeError`, `error.name`
- **Problem description:** The best way to remember the four built-in error names is to cause each one on purpose. Fill in `triggerError` so that, for each kind it is given, it **causes** that kind of error inside a `try` block, catches it, and returns the error's `name`. For any other kind it causes nothing and returns `'none'`.
- **Input:** `kind`, one of the strings `'syntax'`, `'reference'`, `'type'`, `'range'`, or any other string.
- **Output:** `'SyntaxError'`, `'ReferenceError'`, `'TypeError'`, `'RangeError'` or `'none'`.
- **Constraints:** do not rely on the wording of messages, only on `error.name`.
- **Example:**

  ```text
  Input:  triggerError('type')
  Output: 'TypeError'
  Input:  triggerError('range')
  Output: 'RangeError'
  Input:  triggerError('sleep')
  Output: 'none'
  ```

- **Explanation:** For `'type'` the code reads a property of `undefined`, which raises a `TypeError`; the `catch` returns its name. The kind `'sleep'` matches nothing, so no error happens and the function reaches its last line.
- **Hints:**
  - **Hint 1:** Look back at the table in section C3 of the lesson for one trigger per kind.
  - **Hint 2:** `JSON.parse('{')` gives a syntax error, a name that was never declared gives a reference error, reading `.length` of `undefined` gives a type error, and `new Array(-1)` gives a range error.
  - **Hint 3:** One `try`, an `if / else if` chain inside it that causes the right error, `return 'none'` at the end of the `try`, and `return error.name` in the `catch`.
- **Starter code:**

  ```js
  function triggerError(kind) {
    // TODO: for 'syntax', 'reference', 'type' or 'range', cause that kind of
    // error inside a try block, catch it, and return its name.
    // For any other kind, return 'none'.
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Refuse a Bad Amount

- **Difficulty:** Beginner
- **Concepts:** `throw new Error`, guard clause
- **Problem description:** A shop function should never be asked to charge zero or a negative amount. Instead of quietly returning a strange value, fill in `requirePositive` so that it **stops with an error** when the amount is not above 0, and otherwise hands the amount back. Building an error does nothing by itself, so remember the word that raises it.
- **Input:** `amount`, a number.
- **Output:** `amount` itself when it is above 0. Otherwise the function throws `new Error('amount must be positive')`.
- **Constraints:** `amount` is a real number (never `NaN`).
- **Example:**

  ```text
  Input:  requirePositive(5)
  Output: 5
  Input:  requirePositive(0)
  Output: throws Error: amount must be positive
  Input:  requirePositive(-3)
  Output: throws Error: amount must be positive
  ```

- **Explanation:** 5 passes the check, so it is returned. 0 is not *above* 0, and -3 is below it, so both reach the `throw`, which ends the function at once.
- **Hints:**
  - **Hint 1:** Which values are *not* acceptable? Say the rule out loud as an `if`.
  - **Hint 2:** The pattern is `if (bad) { throw new Error('message'); }` at the top of the function.
  - **Hint 3:** If `amount <= 0`, throw the error with exactly the required message; otherwise `return amount;`.
- **Starter code:**

  ```js
  function requirePositive(amount) {
    // TODO: throw new Error('amount must be positive') unless amount is above 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Pick the Right Error Type

- **Difficulty:** Beginner
- **Concepts:** `TypeError`, `RangeError`, `Number.isFinite`, guard order
- **Problem description:** A music player has a volume from 0 to 10. Fill in `setVolume` so that it returns the level when it is valid and refuses two different mistakes with two different kinds of error. Text or `NaN` where a number belongs is the **wrong kind** of value (`TypeError`). A real number that is below 0 or above 10 is the right kind but **out of range** (`RangeError`).
- **Input:** `level`, any value.
- **Output:** `level` when it is a number from 0 to 10 (both ends allowed). Otherwise throw `new TypeError('level must be a number')` or `new RangeError('level must be between 0 and 10')`.
- **Constraints:** check the type first, then the range.
- **Example:**

  ```text
  Input:  setVolume(7)
  Output: 7
  Input:  setVolume('7')
  Output: throws TypeError: level must be a number
  Input:  setVolume(11)
  Output: throws RangeError: level must be between 0 and 10
  ```

- **Explanation:** `'7'` is text, so it fails the type check before any comparison happens. 11 is a real number, so it passes the type check and fails the range check. 0 and 10 are inside the range, so they are returned.
- **Hints:**
  - **Hint 1:** There are two separate questions: "is it a number?" and "is it in range?". Which should come first, and why?
  - **Hint 2:** `Number.isFinite(level)` is `false` for text, `NaN` and `Infinity`.
  - **Hint 3:** Two guards: not finite throws the `TypeError`; below 0 or above 10 throws the `RangeError`; then `return level;`.
- **Starter code:**

  ```js
  function setVolume(level) {
    // TODO: TypeError('level must be a number') for a non-number,
    // RangeError('level must be between 0 and 10') when out of range, else return level
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Say What You Expected

- **Difficulty:** Beginner
- **Concepts:** helpful messages, template literals, `Number.isInteger`
- **Problem description:** A restaurant menu shows numbered choices from 1 to `menuSize`. Fill in `pickMenuItem` so that it returns the zero-based position of the chosen item (choice 1 is position 0). When the choice is not a whole number from 1 to `menuSize`, throw a `RangeError` whose message says **what was expected and what arrived**: `choice must be between 1 and 5, but got 6`.
- **Input:** `menuSize` (a whole number of at least 1) and `choice` (any number).
- **Output:** `choice - 1` when valid. Otherwise throw `new RangeError(...)` with the message `choice must be between 1 and <menuSize>, but got <choice>`.
- **Constraints:** `choice` is always a number, but it may be negative or have decimals.
- **Example:**

  ```text
  Input:  pickMenuItem(5, 3)
  Output: 2
  Input:  pickMenuItem(5, 6)
  Output: throws RangeError: choice must be between 1 and 5, but got 6
  Input:  pickMenuItem(5, 2.5)
  Output: throws RangeError: choice must be between 1 and 5, but got 2.5
  ```

- **Explanation:** Choice 3 is the third item, which sits at position 2. Choice 6 is beyond the menu. A choice of 2.5 sits between two items, so it is not a valid whole-number choice either.
- **Hints:**
  - **Hint 1:** Three things must hold at once: whole number, at least 1, at most `menuSize`.
  - **Hint 2:** `Number.isInteger(choice)` covers "whole number"; combine the three with `&&`, and throw when the combined check fails.
  - **Hint 3:** The message is a template literal: `` `choice must be between 1 and ${menuSize}, but got ${choice}` ``.
- **Starter code:**

  ```js
  function pickMenuItem(menuSize, choice) {
    // TODO: return choice - 1, or throw a RangeError that names the allowed range and the value received
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Predict the Order

- **Difficulty:** Beginner
- **Concepts:** order of `try`, `catch`, `finally`, predicting before running
- **Problem description:** The function `stepsWithFinally` records what happens, in order, in a `try/catch/finally` statement. It is finished, and you must leave it exactly as given. **Work out by hand** what it returns for `false` and for `true`, and fill in the two prediction functions so that they return those arrays. Only then run your file to check yourself. Write the arrays before you look at the answer, because the prediction is the exercise.
- **Input:** none for the two prediction functions.
- **Output:** `predictWithoutFailure()` returns the array that `stepsWithFinally(false)` returns, and `predictWithFailure()` the array for `true`.
- **Constraints:** write the arrays out as literals; do not call `stepsWithFinally` inside them.
- **Example:**

  ```text
  Input:  predictWithoutFailure()
  Output: an array of 4 strings, ending with 'finally' and then 'after'
  Input:  predictWithFailure()
  Output: an array of 4 strings, whose second item starts with 'catch'
  ```

- **Explanation:** With no failure every line of `try` runs, `catch` is skipped, `finally` runs, then the code after the statement. With a failure the rest of `try` is skipped, `catch` runs, then `finally`, then the code after.
- **Hints:**
  - **Hint 1:** Walk through the function top to bottom for one value of `shouldFail`, writing down each `push`.
  - **Hint 2:** When `shouldFail` is `true`, `'try end'` is never pushed, because the `throw` leaves the `try` block.
  - **Hint 3:** The `catch` text is `'catch ' + error.message`, and the message is `'boom'`.
- **Starter code:**

  ```js
  function stepsWithFinally(shouldFail) {
    const steps = [];
    try {
      steps.push('try start');
      if (shouldFail) {
        throw new Error('boom');
      }
      steps.push('try end');
    } catch (error) {
      steps.push('catch ' + error.message);
    } finally {
      steps.push('finally');
    }
    steps.push('after');
    return steps;
  }

  function predictWithoutFailure() {
    // TODO: return the array that stepsWithFinally(false) returns
  }

  function predictWithFailure() {
    // TODO: return the array that stepsWithFinally(true) returns
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Stop at the Throw

- **Difficulty:** Beginner
- **Concepts:** the rest of `try` is skipped, a box declared before `try`, partial results
- **Problem description:** A report adds up readings until it meets one that is not a number, then stops and reports what it has so far. The helper `requireNumber` (given) throws a `TypeError` for a bad value. Fill in `sumUntilBad` so that it adds the values in order, using the helper, and returns the total of the numbers that came **before** the first bad value. The total must be declared **outside** the `try` block, or it would not be visible afterwards.
- **Input:** `values`, an array of any values.
- **Output:** the sum of the leading numbers; `0` when the first value is bad or the array is empty.
- **Constraints:** `NaN` never appears in the tests.
- **Example:**

  ```text
  Input:  sumUntilBad([1, 2, 3])
  Output: 6
  Input:  sumUntilBad([4, 5, 'x', 6])
  Output: 9
  Input:  sumUntilBad(['a', 1])
  Output: 0
  ```

- **Explanation:** In the second call, 4 and 5 are added (total 9). At `'x'` the helper throws, the rest of the loop is abandoned, and the 6 is never looked at. The `catch` hands back the total so far.
- **Hints:**
  - **Hint 1:** The loop should end the moment something throws. Which statement stops a loop when an error flies out of it?
  - **Hint 2:** Declare `let total = 0;` above the `try`, and put the whole loop inside the `try`.
  - **Hint 3:** In the loop add `requireNumber(value)` to the total; in `catch` return `total`; after the statement return `total` too.
- **Starter code:**

  ```js
  function requireNumber(value) {
    if (typeof value !== 'number') {
      throw new TypeError('not a number');
    }
    return value;
  }

  function sumUntilBad(values) {
    // TODO: add the values with requireNumber, stop at the first bad one, return the total so far
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Catch Without a Variable

- **Difficulty:** Beginner
- **Concepts:** `catch` without a variable, `JSON.parse`, boolean results
- **Problem description:** Sometimes you only need to know **whether** something failed, not why. Fill in `isValidJson` so that it returns `true` when `JSON.parse(text)` works and `false` when it throws. Because the error object is not needed, JavaScript lets you write `catch { ... }` with no parentheses and no box for the error.
- **Input:** `text`, a string.
- **Output:** `true` or `false`.
- **Constraints:** the answer must come from whether `JSON.parse` throws, not from guessing what the text looks like.
- **Example:**

  ```text
  Input:  isValidJson('{"id": 7}')
  Output: true
  Input:  isValidJson('{id: 7}')
  Output: false
  Input:  isValidJson('')
  Output: false
  ```

- **Explanation:** The first text follows JSON's rules. In the second, JSON requires the key to be inside double quotes. Empty text has nothing to read, so `JSON.parse` throws.
- **Hints:**
  - **Hint 1:** What does `JSON.parse` do with text it cannot read?
  - **Hint 2:** If the parse line finishes, the line after it can say `return true;`. A throw skips that line and lands in `catch`.
  - **Hint 3:** `try { parse; return true; } catch { return false; }`, with the pieces on separate lines.
- **Starter code:**

  ```js
  function isValidJson(text) {
    // TODO: return true when JSON.parse(text) works, false when it throws.
    // You do not need the error object, so write catch { ... } without parentheses.
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Throw an Error, Not a String

- **Difficulty:** Beginner
- **Concepts:** `throw` with an `Error` object, `error.message`, `error.stack`
- **Problem description:** This function was written in a hurry. When the name is blank it throws a plain **string**. A string has no `name`, no `message` and no `stack`, so a caller cannot tell what kind of failure it was or where it came from. Fix `rejectEmptyName` so that it throws a real `Error` with the message `name is empty`, and still returns the **trimmed** name when the name has content.
- **Input:** `name`, a string.
- **Output:** the name with surrounding spaces removed, or a thrown `Error('name is empty')` when nothing is left after trimming.
- **Constraints:** `name` is always a string.
- **Example:**

  ```text
  Input:  rejectEmptyName('  Maya ')
  Output: 'Maya'
  Input:  rejectEmptyName('   ')
  Output: throws Error: name is empty
  ```

- **Explanation:** After trimming, `'   '` is empty, so the guard fires. The fix keeps the same guard but throws an object that carries a message and a stack trace.
- **Hints:**
  - **Hint 1:** What does `throw 'name is empty';` actually throw? What can the caller read from it?
  - **Hint 2:** An error object is built with `new Error('...')`.
  - **Hint 3:** Replace the string with `new Error('name is empty')` and leave the rest alone.
- **Starter code:**

  ```js
  function rejectEmptyName(name) {
    if (name.trim() === '') {
      throw 'name is empty'; // TODO: this throws a string; throw a real Error instead
    }
    return name.trim();
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Attach a Code

- **Difficulty:** Beginner
- **Concepts:** error objects are ordinary objects, the `code` property
- **Problem description:** Callers should decide what to do by testing a short **code**, not by reading a human message that may change. Node does this itself (`'ENOENT'` for a missing file). Fill in `makeCodedError` so that it **builds** (but does not throw) an `Error` with the given message and a `code` property holding the given code. A function that builds errors is useful because many places can then throw errors of the same shape.
- **Input:** `code` (a short string such as `'E_EMPTY'`) and `message` (a string).
- **Output:** an `Error` object whose `message` is `message` and whose `code` is `code`.
- **Constraints:** the function must return the error, never throw it.
- **Example:**

  ```text
  Input:  makeCodedError('E_EMPTY', 'basket is empty').code
  Output: 'E_EMPTY'
  Input:  makeCodedError('E_EMPTY', 'basket is empty').message
  Output: 'basket is empty'
  ```

- **Explanation:** The returned value is an `Error` like any other, with one extra property. A caller that later catches it can write `error.code === 'E_EMPTY'`.
- **Hints:**
  - **Hint 1:** Start by building the error and keeping it in a `const`.
  - **Hint 2:** Objects accept new properties by assignment: `thing.label = 'x';`.
  - **Hint 3:** `const error = new Error(message);`, then `error.code = code;`, then `return error;`.
- **Starter code:**

  ```js
  function makeCodedError(code, message) {
    // TODO: build an Error with this message, give it a code property, and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Division Does Not Complain

- **Difficulty:** Beginner
- **Concepts:** silent failures, `Infinity`, `RangeError`
- **Problem description:** Many languages crash when you divide by zero. JavaScript does not: `10 / 0` is `Infinity` and `0 / 0` is `NaN`, and the odd value then travels through the rest of the program. Fill in `safeDivide` so that it refuses to divide by zero with a `RangeError` whose message is `cannot divide by zero`, and otherwise returns `top / bottom`.
- **Input:** `top` and `bottom`, both numbers.
- **Output:** the quotient, or a thrown `RangeError('cannot divide by zero')` when `bottom` is `0`.
- **Constraints:** `top` and `bottom` are real numbers (not `NaN`).
- **Example:**

  ```text
  Input:  safeDivide(10, 4)
  Output: 2.5
  Input:  safeDivide(0, 5)
  Output: 0
  Input:  safeDivide(5, 0)
  Output: throws RangeError: cannot divide by zero
  ```

- **Explanation:** Ten divided by four is 2.5. Zero divided by five is a perfectly good 0. Dividing 5 by 0 would give `Infinity` without any complaint, so the guard must stop it.
- **Hints:**
  - **Hint 1:** Which value of `bottom` is the problem?
  - **Hint 2:** Zero is the right kind of number, but not an allowed one for this job, so which error kind fits?
  - **Hint 3:** `if (bottom === 0) { throw new RangeError('cannot divide by zero'); }` then `return top / bottom;`.
- **Starter code:**

  ```js
  function safeDivide(top, bottom) {
    // TODO: throw RangeError('cannot divide by zero') when bottom is 0, else return top / bottom
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Undefined From an Index

- **Difficulty:** Beginner
- **Concepts:** out-of-range indexes, `Number.isInteger`, `RangeError`
- **Problem description:** Reading `scores[99]` from a three-item array does not raise anything: it quietly gives `undefined`, which then spreads. Fill in `scoreAt` so that it returns the score at `position`, and throws a `RangeError` when `position` is not a whole number inside the array. The message must be `position <position> is outside the list of <length> scores`.
- **Input:** `scores` (an array of numbers) and `position` (any number).
- **Output:** the score at that position, or a thrown `RangeError`.
- **Constraints:** a valid position is a whole number from 0 up to, but not including, `scores.length`.
- **Example:**

  ```text
  Input:  scoreAt([90, 80, 70], 1)
  Output: 80
  Input:  scoreAt([90, 80, 70], 3)
  Output: throws RangeError: position 3 is outside the list of 3 scores
  Input:  scoreAt([], 0)
  Output: throws RangeError: position 0 is outside the list of 0 scores
  ```

- **Explanation:** A list of three has positions 0, 1 and 2, so position 3 is one past the end. An empty list has no valid positions at all.
- **Hints:**
  - **Hint 1:** What are the smallest and the largest legal positions of an array with `length` items?
  - **Hint 2:** Positions must also be whole numbers: `scores[0.5]` is `undefined` too.
  - **Hint 3:** Valid means `Number.isInteger(position) && position >= 0 && position < scores.length`. If not valid, throw with the template-literal message.
- **Starter code:**

  ```js
  function scoreAt(scores, position) {
    // TODO: return scores[position], or throw a RangeError when position is not a legal index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: NaN Sneaks Through

- **Difficulty:** Beginner
- **Concepts:** `Number(...)`, `NaN`, `Number.isFinite`, `TypeError`
- **Problem description:** `Number('abc')` does not complain: it quietly gives `NaN`, and `NaN` then spoils every calculation it touches. Fill in `toNumberOrThrow` so that it converts text to a number and **refuses** text that does not make a real number, with a `TypeError` whose message is `"<text>" is not a number` (the text appears inside double quotes).
- **Input:** `text`, a string that is not blank (blank text is the job of Problem 25).
- **Output:** the number, or a thrown `TypeError`.
- **Constraints:** `NaN`, `Infinity` and `-Infinity` all count as "not a number" here.
- **Example:**

  ```text
  Input:  toNumberOrThrow('42')
  Output: 42
  Input:  toNumberOrThrow('3.5')
  Output: 3.5
  Input:  toNumberOrThrow('12px')
  Output: throws TypeError: "12px" is not a number
  ```

- **Explanation:** `Number('42')` is 42. `Number('12px')` is `NaN`, because the conversion is all-or-nothing; the guard turns the silent `NaN` into a loud error that quotes the offending text.
- **Hints:**
  - **Hint 1:** Convert first, then ask whether the conversion worked.
  - **Hint 2:** `NaN === NaN` is `false`, so use a tool made for the question: `Number.isFinite(value)` is `false` for `NaN` and `Infinity`.
  - **Hint 3:** `const number = Number(text);` then `if (!Number.isFinite(number)) { throw new TypeError(...); }` then `return number;`.
- **Starter code:**

  ```js
  function toNumberOrThrow(text) {
    // TODO: convert text with Number(...); throw TypeError('"<text>" is not a number') when the result is not finite
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Off by One at the End

- **Difficulty:** Beginner
- **Concepts:** loop bounds, `undefined` from an index, `NaN` as a symptom
- **Problem description:** `addAllScores` should add up every score, but it prints `NaN` and shows **no error message**. This is a logic error. Find the bug by tracing the last pass of the loop, and fix it. Think about which positions an array of `length` items really has.
- **Input:** `scores`, an array of numbers (possibly empty).
- **Output:** the sum of the scores (`0` for an empty array).
- **Constraints:** every item is a finite number.
- **Example:**

  ```text
  Input:  addAllScores([10, 20, 30])
  Output: 60
  Input:  addAllScores([])
  Output: 0
  ```

- **Explanation:** The right answer for `[10, 20, 30]` is 60. The buggy loop makes one pass too many: `scores[3]` is `undefined`, and `60 + undefined` is `NaN`.
- **Hints:**
  - **Hint 1:** For `[10, 20, 30]`, which numbers does `index` take, and which positions exist?
  - **Hint 2:** What does `scores[3]` give for a three-item array, and what is `60 + undefined`?
  - **Hint 3:** The loop must stop after the last real position, so the condition should be `index < scores.length`.
- **Starter code:**

  ```js
  function addAllScores(scores) {
    let total = 0;
    for (let index = 0; index <= scores.length; index = index + 1) { // TODO: this runs one pass too many
      total = total + scores[index];
    }
    return total;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: The Box That Vanished

- **Difficulty:** Beginner
- **Concepts:** `ReferenceError`, block scope, declaring an accumulator before a loop
- **Problem description:** `averageScore` should return the average of some scores, but it stops with `ReferenceError: total is not defined`. The box `total` is created with `let` **inside** the loop's curly braces, so it is made fresh on every pass and vanishes at the closing brace; the `return` line is outside those braces and cannot see it. Fix the function.
- **Input:** `scores`, a non-empty array of numbers.
- **Output:** the average of the scores.
- **Constraints:** the array is never empty.
- **Example:**

  ```text
  Input:  averageScore([2, 4, 6])
  Output: 4
  Input:  averageScore([5])
  Output: 5
  ```

- **Explanation:** For `[2, 4, 6]` the total must grow 2, 6, 12 across the passes and survive the loop, so it must be created **before** the loop. Then 12 divided by 3 is 4.
- **Hints:**
  - **Hint 1:** Where does the box `total` live, and where is it used?
  - **Hint 2:** A box declared inside `{ }` is invisible outside it, and a new one is created on each pass.
  - **Hint 3:** Move `let total = 0;` above the `for` loop, and leave only the addition inside.
- **Starter code:**

  ```js
  function averageScore(scores) {
    for (const score of scores) {
      let total = 0; // TODO: this box is created inside the loop and vanishes after it
      total = total + score;
    }
    return total / scores.length;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Send Warnings to stderr

- **Difficulty:** Beginner
- **Concepts:** `console.error`, results versus diagnostics
- **Problem description:** A program has two output channels. Results belong on standard output (`console.log`), and warnings and problems belong on standard error (`console.error`), so that a tool reading the results never sees a warning mixed in. Fill in `checkTemperature` so that it returns the temperature unchanged, and when the temperature is above 100 it also sends the line `warning: <celsius> is above boiling` to `console.error`. It must never use `console.log`.
- **Input:** `celsius`, a number.
- **Output:** `celsius`, always. Side effect: one `console.error` line when `celsius > 100`.
- **Constraints:** exactly 100 is not a warning.
- **Example:**

  ```text
  Input:  checkTemperature(50)
  Output: 50   (nothing is printed)
  Input:  checkTemperature(120)
  Output: 120  (stderr shows: warning: 120 is above boiling)
  ```

- **Explanation:** The returned value is the same in both calls. Only the second adds a diagnostic on the error channel. In a terminal both channels look alike, so run it and check the line appears.
- **Hints:**
  - **Hint 1:** The function does two jobs: it may print a warning, and it always returns the value.
  - **Hint 2:** `console.error` takes the same kind of arguments as `console.log`, and a template literal builds the line.
  - **Hint 3:** `if (celsius > 100) { console.error(`warning: ${celsius} is above boiling`); }` then `return celsius;`.
- **Starter code:**

  ```js
  function checkTemperature(celsius) {
    // TODO: when celsius is above 100, send "warning: <celsius> is above boiling" to console.error.
    // Always return celsius. Do not use console.log.
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Label Your Logs

- **Difficulty:** Beginner
- **Concepts:** debugging breadcrumbs, `JSON.stringify`, `typeof`, template literals
- **Problem description:** A good debugging line shows a **label**, the **value** and its **type**, because `5` and `'5'` look the same in a bare `console.log(5)`. Fill in `describeValue` so that it returns a line of the form `<label> = <value as JSON> (<typeof value>)`. Strings keep their double quotes, because that is how `JSON.stringify` writes them, which makes `'5'` and `5` easy to tell apart.
- **Input:** `label` (a string) and `value` (any value).
- **Output:** the described line as a string.
- **Constraints:** `value` is never a function. `undefined` must work: `JSON.stringify(undefined)` is `undefined`, which a template literal prints as the text `undefined`.
- **Example:**

  ```text
  Input:  describeValue('count', 5)
  Output: 'count = 5 (number)'
  Input:  describeValue('count', '5')
  Output: 'count = "5" (string)'
  Input:  describeValue('missing', undefined)
  Output: 'missing = undefined (undefined)'
  ```

- **Explanation:** Both counts are the character `5`, but the quotes and the type tell you which one reached the code. The same format shows arrays and objects on one line.
- **Hints:**
  - **Hint 1:** The result has three parts: the label, the value, and the type.
  - **Hint 2:** `JSON.stringify(value)` writes the value as text, and `typeof value` names its type.
  - **Hint 3:** A template literal with three placeholders: `` `${label} = ${...} (${...})` ``.
- **Starter code:**

  ```js
  function describeValue(label, value) {
    // TODO: return `<label> = <value as JSON> (<typeof value>)`
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Who Crashed?

- **Difficulty:** Basic
- **Concepts:** reading stack-trace frames, `split`, `trim`, `startsWith`, `indexOf`
- **Problem description:** In a stack trace, every line after the headline is a **frame** that looks like `    at functionName (location)`. The first frame is the function that was running when the error happened. Some frames have no function name and look like `    at location`. Fill in `topFunctionName` so that it returns the function name from the first frame.
- **Input:** `stackText`, a string whose lines are separated by `'\n'`. The first line is the headline; the frames follow. Paths use forward slashes.
- **Output:** the function name of the first frame, `'<anonymous>'` when that frame has no name, or `''` (empty text) when there are no frames at all.
- **Constraints:** the headline is a single line. Frame lines are indented and start with `at `.
- **Example:**

  ```text
  Input:  topFunctionName('TypeError: x\n    at countItems (/app/receipt.js:2:17)\n    at buildReceipt (/app/receipt.js:6:17)')
  Output: 'countItems'
  Input:  topFunctionName('Error: boom\n    at /app/run.js:9:1')
  Output: '<anonymous>'
  Input:  topFunctionName('Error: boom')
  Output: ''
  ```

- **Explanation:** In the first text the first frame names `countItems`, so that function was running. In the second, the frame is just a location, so there is no name. The third text has only a headline.
- **Hints:**
  - **Hint 1:** Split the text into lines and ignore the headline, which is line 0.
  - **Hint 2:** After `trim()`, a frame line starts with `'at '`. A name, when present, ends where `' ('` begins.
  - **Hint 3:** Take `frame = trimmed.slice(3)`. If `frame.indexOf(' (')` is `-1` return `'<anonymous>'`; otherwise return `frame.slice(0, thatPosition)`. If no frame is found, return `''`.
- **Starter code:**

  ```js
  function topFunctionName(stackText) {
    // TODO: return the function name in the first "at ..." frame
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: First Line of My Code

- **Difficulty:** Basic
- **Concepts:** skipping Node's own frames, frame parsing, early `return`
- **Problem description:** When Node itself throws an error (for example from `fs.readFileSync`), the first frames belong to Node, with locations that start with `node:`. You want the first frame inside **your** code. Fill in `yourCodeLocation` so that it returns the location (`file:line:column`) of the first frame whose location does **not** start with `node:`. A location is the text inside the final parentheses of `at name (location)`, or the whole text after `at ` when the frame has no name.
- **Input:** `stackText`, the same shape as in Problem 21.
- **Output:** the location string, or `''` when every frame belongs to Node (or there are none).
- **Constraints:** forward-slash paths; the headline is one line.
- **Example:**

  ```text
  Input:  yourCodeLocation('Error: ENOENT\n    at Object.openSync (node:fs:573:18)\n    at readNote (/app/notes.js:4:12)\n    at /app/main.js:9:1')
  Output: '/app/notes.js:4:12'
  Input:  yourCodeLocation('Error: x\n    at node:internal/main:1:1')
  Output: ''
  ```

- **Explanation:** The first frame is Node's own (`node:fs`), so it is skipped. The next frame, `readNote`, has the location `/app/notes.js:4:12`, which does not start with `node:`, so that is the answer. In the second text the only frame is Node's.
- **Hints:**
  - **Hint 1:** Walk through the frames from the first to the last, and decide for each one whether it is yours.
  - **Hint 2:** A named frame holds its location between `' ('` and the final `')'`; an unnamed frame is the location itself.
  - **Hint 3:** For each frame work out `location`, then `return location` as soon as `location.startsWith('node:')` is false. After the loop return `''`.
- **Starter code:**

  ```js
  function yourCodeLocation(stackText) {
    // TODO: return the location of the first frame that is not inside Node (node:...)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Always Close the Door

- **Difficulty:** Basic
- **Concepts:** `finally`, cleanup, an error that keeps travelling
- **Problem description:** A resource such as a file or a connection must be closed even when the work fails; otherwise it stays open forever. Here the resource is a plain object `{ isOpen: false, uses: 0 }`. Fill in `useResource` so that it opens the resource (`isOpen` becomes `true`), does the work (`uses` goes up by 1, and when `shouldFail` is `true` it throws `new Error('work failed')`), returns `'done'` on success, and **always** closes the resource (`isOpen` back to `false`), whether the work succeeded or threw.
- **Input:** `resource` (an object with `isOpen` and `uses`) and `shouldFail` (boolean).
- **Output:** `'done'` on success. On failure the error must still reach the caller (do not swallow it), but the resource must be closed.
- **Constraints:** the resource is closed when the function ends, in both cases.
- **Example:**

  ```text
  Input:  useResource(door, false)   (door starts as { isOpen: false, uses: 0 })
  Output: 'done'; afterwards door is { isOpen: false, uses: 1 }
  Input:  useResource(door, true)
  Output: throws Error: work failed; afterwards door is { isOpen: false, uses: 2 }
  ```

- **Explanation:** In both calls the door is closed at the end, even though the second call ended with an error. That guarantee is exactly what `finally` provides.
- **Hints:**
  - **Hint 1:** Where would a plain `resource.isOpen = false;` line fail to run?
  - **Hint 2:** Put the work in `try` and the closing line in `finally`. You do not need a `catch`.
  - **Hint 3:** Open the resource, then `try { uses + 1; maybe throw; return 'done'; } finally { close }`.
- **Starter code:**

  ```js
  function useResource(resource, shouldFail) {
    // TODO: open the resource, do the work, and make sure it is closed afterwards in every case
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Keep Going After a Failure

- **Difficulty:** Basic
- **Concepts:** `try/catch` inside a loop, collecting results and failures
- **Problem description:** A program reads a column of text that should be numbers, and a few cells are junk. One bad cell must not stop the others. The helper `parseOrThrow` (given) throws a `TypeError` for text that is not a number. Fill in `parseAllNumbers` so that it tries every text, and returns an object `{ numbers, rejected }`: `numbers` holds the successful conversions in order, and `rejected` holds the original texts that failed, in order.
- **Input:** `texts`, an array of non-blank strings.
- **Output:** an object with two arrays, `numbers` and `rejected`.
- **Constraints:** the `try/catch` must sit **inside** the loop, so that a failure affects one item only.
- **Example:**

  ```text
  Input:  parseAllNumbers(['4', 'x', '2.5', '9z'])
  Output: { numbers: [4, 2.5], rejected: ['x', '9z'] }
  Input:  parseAllNumbers([])
  Output: { numbers: [], rejected: [] }
  ```

- **Explanation:** `'4'` and `'2.5'` convert, so they go to `numbers`. `'x'` and `'9z'` make the helper throw, so they go to `rejected`, and the loop carries on to the next item each time.
- **Hints:**
  - **Hint 1:** What would happen to the remaining items if the whole loop sat inside one `try`?
  - **Hint 2:** The loop body is the place for the `try`: each pass has its own safety net.
  - **Hint 3:** `for (const text of texts) { try { numbers.push(parseOrThrow(text)); } catch (error) { rejected.push(text); } }`, over several lines.
- **Starter code:**

  ```js
  function parseOrThrow(text) {
    const number = Number(text);
    if (Number.isNaN(number)) {
      throw new TypeError(`"${text}" is not a number`);
    }
    return number;
  }

  function parseAllNumbers(texts) {
    // TODO: return { numbers, rejected }, trying every text even after a failure
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Blank Is Not Zero

- **Difficulty:** Basic
- **Concepts:** the `Number('')` trap, `trim`, ordered guards
- **Problem description:** A shopper leaves the amount field empty. `Number('')` does not complain: it quietly returns `0`, and `Number('   ')` does too, so an empty field would be taken as a genuine zero. Fill in `readAmount` so that blank text (nothing but spaces, or nothing at all) is refused with `new Error('amount is blank')`, text that is not a finite number is refused with `new TypeError('amount must be a number, but got "<text>"')`, and anything else is converted and returned. A real `'0'` is a valid amount.
- **Input:** `text`, a string.
- **Output:** the number, or a thrown `Error` or `TypeError` with the exact messages above.
- **Constraints:** check for blankness first, then convert.
- **Example:**

  ```text
  Input:  readAmount('19.99')
  Output: 19.99
  Input:  readAmount('   ')
  Output: throws Error: amount is blank
  Input:  readAmount('ten')
  Output: throws TypeError: amount must be a number, but got "ten"
  ```

- **Explanation:** The spaces trim down to nothing, so the blank guard fires before any conversion. `'ten'` is not blank but converts to `NaN`, so the second guard fires. `'0'` converts to a genuine 0 and is returned.
- **Hints:**
  - **Hint 1:** Which value would `Number('   ')` give, and why is that dangerous here?
  - **Hint 2:** `text.trim() === ''` asks whether anything is left after removing spaces.
  - **Hint 3:** Guard 1: blank throws `Error`. Convert. Guard 2: `!Number.isFinite(number)` throws `TypeError` with the text in quotes. Then return.
- **Starter code:**

  ```js
  function readAmount(text) {
    // TODO: refuse blank text, refuse non-numbers, otherwise return the number
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Whole Numbers Only

- **Difficulty:** Basic
- **Concepts:** strict validation, looping over characters, partial-parse trap
- **Problem description:** `parseInt('12abc')` returns `12`: it reads as far as it can and ignores the rest, so a typo goes unnoticed. For an age or a quantity you want the **whole** text to be a whole number. Fill in `parseStrictInteger` without using `parseInt`: accept an optional leading `-` followed by one or more digits (`0` to `9`) and nothing else, and return the number. For anything else, throw `new Error('not a whole number: "<text>"')`.
- **Input:** `text`, a string.
- **Output:** the integer, or a thrown `Error` with the message above (the text appears inside double quotes).
- **Constraints:** no decimals, no `+` sign, no spaces, no exponent. A lone `-` and the empty text are errors.
- **Example:**

  ```text
  Input:  parseStrictInteger('123')
  Output: 123
  Input:  parseStrictInteger('-45')
  Output: -45
  Input:  parseStrictInteger('12abc')
  Output: throws Error: not a whole number: "12abc"
  ```

- **Explanation:** Every character of `'-45'` after the minus sign is a digit, so it is accepted. In `'12abc'` the character `'a'` is not a digit, so the whole text is refused, even though it begins with a valid number.
- **Hints:**
  - **Hint 1:** Decide where the digits must start: position 0, or position 1 when the text begins with `-`.
  - **Hint 2:** Walk from that position to the end, and test each character: it must not be below `'0'` or above `'9'`.
  - **Hint 3:** Throw when there are no digits at all (the start position equals the length), or when any character fails the digit test; after the loop `return Number(text);`.
- **Starter code:**

  ```js
  function parseStrictInteger(text) {
    // TODO: accept only an optional leading '-' followed by digits; otherwise throw the Error
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Rethrow What You Cannot Handle

- **Difficulty:** Basic
- **Concepts:** catching one kind of error, `error.name`, `throw error;`
- **Problem description:** The helper `findPrice` (given) throws a `RangeError` when an item is not in the price list. A missing item is a normal situation for the caller, who wants a price of `0` instead. But **any other error**, such as a price list that is `null`, is a genuine bug and must not be hidden. Fill in `priceOrZero` so that it returns the price, returns `0` for an unknown item, and lets every other error keep travelling.
- **Input:** `prices` (an object mapping item names to numbers) and `item` (a string).
- **Output:** the price, or `0` when `findPrice` throws a `RangeError`. Any other error is rethrown unchanged.
- **Constraints:** decide by `error.name`, not by the wording of the message.
- **Example:**

  ```text
  Input:  priceOrZero({ apple: 3 }, 'apple')
  Output: 3
  Input:  priceOrZero({ apple: 3 }, 'pear')
  Output: 0
  Input:  priceOrZero(null, 'apple')
  Output: throws TypeError (reading a property of null)
  ```

- **Explanation:** `'pear'` is missing, so `findPrice` throws a `RangeError`, which the function turns into 0. With `null` as the price list, reading `null['apple']` throws a `TypeError`, which is not the expected kind, so it must escape.
- **Hints:**
  - **Hint 1:** Which errors do you expect, and which would mean something is really wrong?
  - **Hint 2:** Inside `catch`, look at `error.name`. Handle the expected one; for the rest, `throw error;`.
  - **Hint 3:** `try { return findPrice(...); } catch (error) { if (error.name === 'RangeError') { return 0; } throw error; }`.
- **Starter code:**

  ```js
  function findPrice(prices, item) {
    const price = prices[item];
    if (price === undefined) {
      throw new RangeError(`unknown item: ${item}`);
    }
    return price;
  }

  function priceOrZero(prices, item) {
    // TODO: return the price, 0 for an unknown item (RangeError), and rethrow anything else
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Report Every Problem

- **Difficulty:** Basic
- **Concepts:** collecting all problems instead of stopping at the first, objects, `typeof`
- **Problem description:** A sign-up form should tell the user **everything** that is wrong at once, not one problem per attempt. Fill in `validateSignup` so that it checks three fields, in this order, and returns an array of messages (empty when the form is fine). Username: a string with at least 3 characters after trimming, otherwise `username must have at least 3 characters`. Age: a whole number from 13 to 120, otherwise `age must be a whole number from 13 to 120`. Email: contains an `@` that is not the first character, and after it a `.` that is neither the first nor the last character of the rest, otherwise `email must look like name@site.com`.
- **Input:** `form`, an object that may be missing any of the three fields.
- **Output:** an array of the failing messages, in the order above.
- **Constraints:** a missing field simply fails its check. The function never throws.
- **Example:**

  ```text
  Input:  validateSignup({ username: 'maya', age: 30, email: 'maya@site.com' })
  Output: []
  Input:  validateSignup({ username: 'al', age: 12, email: 'nope' })
  Output: ['username must have at least 3 characters', 'age must be a whole number from 13 to 120', 'email must look like name@site.com']
  ```

- **Explanation:** The first form passes every rule. The second breaks all three, and all three messages are collected rather than stopping at the first. For emails, `maya@site.com` passes, while `@site.com`, `maya@site` and `maya@.com` do not.
- **Hints:**
  - **Hint 1:** Start with an empty array of problems, and add to it instead of throwing.
  - **Hint 2:** Check the type before using string methods: `typeof form.username !== 'string'` is true for a missing username.
  - **Hint 3:** For the email, find the `@` with `indexOf`, slice the rest, and test where its first `.` sits.
- **Starter code:**

  ```js
  function validateSignup(form) {
    // TODO: return an array with one message for each failing rule
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Guard the Chain

- **Difficulty:** Basic
- **Concepts:** optional chaining `?.`, nullish coalescing `??`, avoiding `TypeError`
- **Problem description:** `user.address.city` stops with a `TypeError` as soon as `user` or `address` is missing, because a dot after `undefined` has nothing to read. Fill in `cityOf` so that it returns the user's city, and the text `'unknown'` whenever the user, the address or the city is missing. Only a **missing** city counts as unknown: an empty-text city is still a value and must be returned as it is, so use `??` and not `||`.
- **Input:** `user`, an object, `null` or `undefined`. The object may have an `address` object, which may have a `city` string.
- **Output:** the city, or `'unknown'`.
- **Constraints:** the function never throws.
- **Example:**

  ```text
  Input:  cityOf({ address: { city: 'Lima' } })
  Output: 'Lima'
  Input:  cityOf({ address: {} })
  Output: 'unknown'
  Input:  cityOf(null)
  Output: 'unknown'
  ```

- **Explanation:** With `?.` a missing step gives `undefined` instead of an error, and `?? 'unknown'` replaces `undefined` (and `null`) with the fallback. A city of `''` is neither, so it comes back as it is.
- **Hints:**
  - **Hint 1:** Which steps of `user.address.city` may be missing?
  - **Hint 2:** Put `?.` before each dot that follows something that may be missing.
  - **Hint 3:** `return user?.address?.city ?? 'unknown';`
- **Starter code:**

  ```js
  function cityOf(user) {
    // TODO: return the city, or 'unknown' when user, address or city is missing
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Wrap With Context

- **Difficulty:** Basic
- **Concepts:** `error.cause`, translating a low-level error into a higher-level one
- **Problem description:** A raw `SyntaxError` from `JSON.parse` tells the user nothing about *which* file or step failed. A common habit is to catch the low-level error and throw a new, friendlier one that **keeps the original** as its `cause`. Fill in `loadSettings` so that it returns the parsed object for valid text, and for invalid text throws `new Error('settings are damaged', { cause: error })`, where `error` is the caught error.
- **Input:** `text`, a string that should be JSON.
- **Output:** the parsed value, or a thrown `Error` with the message `settings are damaged` whose `cause` is the original error.
- **Constraints:** do not lose the original error: it must be reachable as `error.cause`.
- **Example:**

  ```text
  Input:  loadSettings('{"theme": "dark"}')
  Output: { theme: 'dark' }
  Input:  loadSettings('{ broken')
  Output: throws Error: settings are damaged   (its cause is a SyntaxError)
  ```

- **Explanation:** The caller sees a message in the vocabulary of the application ("settings"), and a developer who needs the technical reason can read `error.cause`.
- **Hints:**
  - **Hint 1:** Which line can fail, and what should happen to the error it throws?
  - **Hint 2:** `new Error(message, { cause: original })` stores the original error under the name `cause`.
  - **Hint 3:** `try { return JSON.parse(text); } catch (error) { throw new Error('settings are damaged', { cause: error }); }`.
- **Starter code:**

  ```js
  function loadSettings(text) {
    // TODO: parse the text, or throw Error('settings are damaged') with the original error as its cause
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Follow the Calls

- **Difficulty:** Intermediate
- **Concepts:** the chain of callers in a stack trace, building an array
- **Problem description:** The frames of a stack trace, read from top to bottom, show the chain of calls from where the error happened back to where it started. Fill in `callChain` so that it returns the **names** of the functions in that chain, innermost first. Include only frames that have a name and that belong to your own code: skip unnamed frames and frames whose location starts with `node:`.
- **Input:** `stackText`, in the shape of Problem 21: a one-line headline, then frames `    at name (location)` or `    at location`.
- **Output:** an array of names, in the order the frames appear.
- **Constraints:** forward-slash paths; the array is empty when no frame qualifies.
- **Example:**

  ```text
  Input:  callChain('TypeError: x\n    at countItems (/app/r.js:2:17)\n    at buildReceipt (/app/r.js:6:17)\n    at Object.<anonymous> (/app/r.js:10:13)\n    at Module._compile (node:internal/modules/cjs/loader:1554:14)')
  Output: ['countItems', 'buildReceipt', 'Object.<anonymous>']
  Input:  callChain('Error: x\n    at /app/main.js:1:1')
  Output: []
  ```

- **Explanation:** The first three frames are named and live in `/app/r.js`. The fourth is named, but its location starts with `node:`, so it is Node's own machinery. In the second text the only frame has no name.
- **Hints:**
  - **Hint 1:** For each frame, ask two questions: does it have a name, and is its location inside Node?
  - **Hint 2:** A named frame contains `' ('`: the name is before it, and the location sits between it and the final `')'`.
  - **Hint 3:** Start with an empty array; for each qualifying frame `push` its name; return the array.
- **Starter code:**

  ```js
  function callChain(stackText) {
    // TODO: return the names of the named, non-Node frames, innermost first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Time Must Be Real

- **Difficulty:** Intermediate
- **Concepts:** multi-step validation, `Error` versus `RangeError`, ordered guards
- **Problem description:** Fill in `parseClockTime` so that it turns a 24-hour time such as `'07:45'` into the number of minutes since midnight (`7 * 60 + 45 = 465`). Refuse bad input in three stages, in this order. **Shape:** the text must be exactly five characters, digits except for a `:` in the middle; otherwise throw `new Error('time must look like HH:MM, but got "<text>"')`. **Hours:** 0 to 23; otherwise `new RangeError('hour must be between 0 and 23, but got <hours>')`. **Minutes:** 0 to 59; otherwise `new RangeError('minutes must be between 0 and 59, but got <minutes>')`.
- **Input:** `text`, a string.
- **Output:** minutes since midnight, or a thrown error with the exact message above.
- **Constraints:** do not use `parseInt` or regular expressions; check characters yourself.
- **Example:**

  ```text
  Input:  parseClockTime('07:45')
  Output: 465
  Input:  parseClockTime('24:00')
  Output: throws RangeError: hour must be between 0 and 23, but got 24
  Input:  parseClockTime('7:45')
  Output: throws Error: time must look like HH:MM, but got "7:45"
  ```

- **Explanation:** `'07:45'` has the right shape, 7 is a legal hour and 45 a legal minute. `'24:00'` has the right shape but hour 24 does not exist. `'7:45'` has only four characters, so it fails the shape test before any number is read.
- **Hints:**
  - **Hint 1:** Order matters: you cannot judge hours before you know the text has hours in it.
  - **Hint 2:** A small helper that answers "is this character a digit?" keeps the shape test readable. Positions 0, 1, 3 and 4 must be digits and position 2 must be `':'`.
  - **Hint 3:** Once the shape is right, `Number(text.slice(0, 2))` is the hours and `Number(text.slice(3, 5))` the minutes.
- **Starter code:**

  ```js
  function parseClockTime(text) {
    // TODO: validate the shape, then the hours, then the minutes; return hours * 60 + minutes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Check Every Element

- **Difficulty:** Intermediate
- **Concepts:** `Array.isArray`, validating items with their position, `for` loop with an index
- **Problem description:** A sum is only meaningful when the input really is an array of real numbers, and a good error says **where** the bad item is. Fill in `totalOfNumbers` so that it returns the sum of the array. A value that is not an array throws `new TypeError('values must be an array')`. The first item that is not a finite number throws `new TypeError('item at position <index> is not a number')`. An empty array sums to `0`.
- **Input:** `values`, any value.
- **Output:** the sum, or a thrown `TypeError` with one of the two messages.
- **Constraints:** report only the first bad item, the one with the smallest position.
- **Example:**

  ```text
  Input:  totalOfNumbers([1, 2, 3])
  Output: 6
  Input:  totalOfNumbers([1, 'x', 3])
  Output: throws TypeError: item at position 1 is not a number
  Input:  totalOfNumbers('abc')
  Output: throws TypeError: values must be an array
  ```

- **Explanation:** The text `'abc'` is not an array (even though it has a `length`). In `[1, 'x', 3]` the item at position 1 is text, so the position is reported. `NaN` is also refused, because it is not finite.
- **Hints:**
  - **Hint 1:** Two different things can be wrong: the container, or one of its items.
  - **Hint 2:** `Array.isArray(values)` answers the first question; `Number.isFinite(item)` the second.
  - **Hint 3:** Guard the container first; then loop with an `index`, check each item, throw with the index in the message, and add it to a total.
- **Starter code:**

  ```js
  function totalOfNumbers(values) {
    // TODO: validate the array and every item, then return the sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Failure as a Value

- **Difficulty:** Intermediate
- **Concepts:** result objects, expected failure, `split`, `trim`
- **Problem description:** When failure is **normal**, such as a person typing a point incorrectly, throwing is awkward: the caller just wants to print a friendly reason. Fill in `readCoordinate` so that it never throws, and returns a **result object**. For text like `'3,4'` it returns `{ ok: true, x: 3, y: 4 }`. Otherwise it returns `{ ok: false, reason }`. If the text does not split on commas into exactly two parts, the reason is `expected two numbers separated by a comma`. If a part (after trimming spaces) is empty or not a finite number, the reason is `"<part>" is not a number`, checking the x part before the y part.
- **Input:** `text`, a string.
- **Output:** the result object described above.
- **Constraints:** the empty text between commas is not zero: `',5'` fails.
- **Example:**

  ```text
  Input:  readCoordinate(' 2.5 , -1 ')
  Output: { ok: true, x: 2.5, y: -1 }
  Input:  readCoordinate('3,x')
  Output: { ok: false, reason: '"x" is not a number' }
  Input:  readCoordinate('1,2,3')
  Output: { ok: false, reason: 'expected two numbers separated by a comma' }
  ```

- **Explanation:** The spaces around the numbers are trimmed away. `'x'` converts to `NaN`, so its reason names it. Three parts is the wrong shape. Because the function returns a value instead of throwing, the caller can print `reason` without any `try/catch`.
- **Hints:**
  - **Hint 1:** First decide what the text must look like, then what each part must look like.
  - **Hint 2:** `text.split(',')` gives an array; its `length` must be 2. A part that trims to `''` would convert to `0`, so test for it explicitly.
  - **Hint 3:** A small helper that turns one part into a number or `NaN` keeps the main function short; `return { ok: false, reason: ... }` at each failure.
- **Starter code:**

  ```js
  function readCoordinate(text) {
    // TODO: return { ok: true, x, y } or { ok: false, reason }; never throw
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: What Does finally Return?

- **Difficulty:** Intermediate
- **Concepts:** `finally` and `return`, the value is chosen before `finally` runs, `return` inside `finally`
- **Problem description:** The two functions below are finished; leave them exactly as given. `readThenBump` returns `counter.value` inside `try`, and its `finally` then changes `counter.value`. `overrideInFinally` has a `return` in **both** `try` and `finally`. **Work out by hand** what each does, and fill in `predictFinallyResults` so that it returns an object with three facts, written as literals, for a counter that starts at `{ value: 0 }`: `returned` (what `readThenBump(counter)` returns), `valueAfterwards` (`counter.value` after that call), and `overridden` (what `overrideInFinally()` returns).
- **Input:** none.
- **Output:** `{ returned, valueAfterwards, overridden }`.
- **Constraints:** do not call the two functions inside your answer; predict, then run your file to check.
- **Example:**

  ```text
  Input:  predictFinallyResults()
  Output: an object whose keys are returned, valueAfterwards and overridden
  ```

- **Explanation:** `return counter.value;` works out its value **first** and sets it aside; `finally` then runs and changes the box, but the value already set aside is what the caller receives. A `return` inside `finally` replaces whatever was set aside, which is why linters warn against writing one.
- **Hints:**
  - **Hint 1:** Write the order of events for `readThenBump`: which line works out the returned value, and which line runs next?
  - **Hint 2:** The value that was set aside is a copy of the number 0. Changing the box later does not reach the copy.
  - **Hint 3:** `returned` is the old value, `valueAfterwards` is the old value plus 10, and `overridden` is the text from the `finally`.
- **Starter code:**

  ```js
  function readThenBump(counter) {
    try {
      return counter.value;
    } finally {
      counter.value = counter.value + 10;
    }
  }

  function overrideInFinally() {
    try {
      return 'from try';
    } finally {
      return 'from finally';
    }
  }

  function predictFinallyResults() {
    // TODO: for a counter { value: 0 }, return { returned, valueAfterwards, overridden } as literals
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Spot the Disagreement

- **Difficulty:** Intermediate
- **Concepts:** comparing two versions of a function, finding a failing input, loops with early `return`
- **Problem description:** A teammate rewrote the leap-year rule, and nobody is sure the old and new versions always agree. Both are in the starter. When two versions of a function exist, the inputs where they **disagree** are the interesting ones, because at least one of the two is wrong there. Fill in `firstDisagreement` so that it checks every year from `startYear` to `endYear` (both included) and returns the **first** year where the two versions give different answers, or `-1` if they agree everywhere.
- **Input:** `startYear` and `endYear`, whole numbers with `startYear <= endYear`.
- **Output:** the first disagreeing year, or `-1`.
- **Constraints:** leave the two given functions exactly as they are.
- **Example:**

  ```text
  Input:  firstDisagreement(1890, 1910)
  Output: 1900
  Input:  firstDisagreement(1990, 2010)
  Output: -1
  ```

- **Explanation:** The old rule says every multiple of 4 is a leap year; the new one adds the century rule. They differ at 1900 (a multiple of 4 and of 100, but not of 400). Working 1900 out by hand shows which version is right: 1900 was not a leap year. Between 1990 and 2010 the two agree, including at 2000.
- **Hints:**
  - **Hint 1:** What would you do by hand: try one year after another and compare the two answers?
  - **Hint 2:** Walk through the years with a `for` loop, and compare the two results with `!==`.
  - **Hint 3:** Return the year as soon as the answers differ; after the loop return `-1`.
- **Starter code:**

  ```js
  function isLeapYearOld(year) {
    return year % 4 === 0;
  }

  function isLeapYearNew(year) {
    return (year % 4 === 0 && year % 100 !== 0) || year % 400 === 0;
  }

  function firstDisagreement(startYear, endYear) {
    // TODO: return the first year in the range where the two versions differ, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Shortest Failing Prefix

- **Difficulty:** Intermediate
- **Concepts:** shrinking a failing input, `slice`, `try/catch` inside a loop
- **Problem description:** A bug report says `riskyTotal` (given) crashes on a long list, but nobody wants to debug a list of 500 numbers. The first move is to **shrink** the input. Fill in `shortestFailingPrefix` so that it finds the smallest number of leading items (a **prefix**) for which `riskyTotal` still throws, and returns that number. Try the prefixes of length 1, 2, 3, and so on, and stop at the first one that throws.
- **Input:** `numbers`, an array of numbers.
- **Output:** the length of the shortest prefix for which `riskyTotal` throws, or `-1` if no prefix throws.
- **Constraints:** call `riskyTotal` on `numbers.slice(0, count)`; do not copy its rule into your answer.
- **Example:**

  ```text
  Input:  shortestFailingPrefix([5, -2, -4, 10])
  Output: 3
  Input:  shortestFailingPrefix([1, 2, 3])
  Output: -1
  Input:  shortestFailingPrefix([-1])
  Output: 1
  ```

- **Explanation:** The prefix `[5, -2]` keeps the running total at 3, but `[5, -2, -4]` takes it to -1, so `riskyTotal` throws: the shortest failing prefix has 3 items. The 10 at the end is irrelevant, and the 5 and -2 before it are needed.
- **Hints:**
  - **Hint 1:** Which lengths could the answer have? Try them in order, smallest first.
  - **Hint 2:** For each length, run `riskyTotal` on the prefix inside a `try`; a throw means "this prefix fails".
  - **Hint 3:** `for (let count = 1; count <= numbers.length; ...)`, `try { riskyTotal(numbers.slice(0, count)); } catch (error) { return count; }`, and `return -1` after the loop.
- **Starter code:**

  ```js
  function riskyTotal(numbers) {
    let total = 0;
    for (const number of numbers) {
      total = total + number;
      if (total < 0) {
        throw new RangeError('total went negative');
      }
    }
    return total;
  }

  function shortestFailingPrefix(numbers) {
    // TODO: return the smallest prefix length for which riskyTotal throws, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Conditional Breakpoint

- **Difficulty:** Intermediate
- **Concepts:** finding the first bad step, running totals, the `debugger` statement
- **Problem description:** When a running total goes wrong somewhere in a long loop, pausing the debugger on every pass would take forever. You want to pause only at the moment the total first goes over a limit: a **conditional breakpoint**, which in code is `if (total > limit) { debugger; }`. Fill in `firstIndexOverLimit` so that it finds that same moment: the position in the array where the running total first becomes **greater than** `limit`.
- **Input:** `values` (an array of numbers) and `limit` (a number).
- **Output:** the index of the first value after which the running total is above `limit`, or `-1` if it never is.
- **Constraints:** a total exactly equal to the limit is not above it.
- **Example:**

  ```text
  Input:  firstIndexOverLimit([3, 4, 5, 6], 10)
  Output: 2
  Input:  firstIndexOverLimit([5, 5], 10)
  Output: -1
  Input:  firstIndexOverLimit([5, -3, 9], 8)
  Output: 2
  ```

- **Explanation:** In the first call the running totals are 3, 7, 12, so the limit 10 is first exceeded at index 2. In the second the total reaches exactly 10, which is not above it. In the third the totals are 5, 2, 11, so the answer is index 2.
- **Hints:**
  - **Hint 1:** Keep a running total and look at it after every value.
  - **Hint 2:** Compare `total > limit` right after adding each value; the index where it first becomes true is the answer.
  - **Hint 3:** Return `index` from inside the loop as soon as the test is true; `return -1` after the loop.
- **Starter code:**

  ```js
  function firstIndexOverLimit(values, limit) {
    let total = 0;
    for (let index = 0; index < values.length; index = index + 1) {
      total = total + values[index];
      // TODO: a debugger would pause here with: if (total > limit) { debugger; }
      // Return the index instead.
    }
    return -1;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: The map and parseInt Trap

- **Difficulty:** Intermediate
- **Concepts:** a bug that hides in small inputs, callback arguments, `parseInt` and its second argument
- **Problem description:** `['1', '2', '3'].map(parseInt)` looks like it should give `[1, 2, 3]`, but it gives `[1, NaN, NaN]`, with no error. The array method `map` calls its function with **three** arguments: the item, its **index**, and the whole array. `parseInt` treats its second argument as the number **base**, so for the item at index 1 it tries base 1 (impossible, so `NaN`) and at index 2 base 2 (where the digit 3 does not exist). With one item the index is 0, which means "default base", so a one-item test **hides the bug**. Fix `parseDigits` so that it returns the whole numbers (base 10) for any array of numeric texts.
- **Input:** `texts`, an array of strings that hold whole numbers.
- **Output:** an array of the same length, holding the numbers.
- **Constraints:** a result containing `NaN` is wrong.
- **Example:**

  ```text
  Input:  parseDigits(['1', '2', '3'])
  Output: [1, 2, 3]
  Input:  parseDigits(['7'])
  Output: [7]
  Input:  parseDigits([])
  Output: []
  ```

- **Explanation:** The three-item input exposes the bug, and shrinking it to `['7']` makes the bug vanish, which is a clue worth noticing: the failure depends on the **position** of an item, not on its value. Giving `parseInt` its base explicitly (`10`) removes the dependence on the index.
- **Hints:**
  - **Hint 1:** Which values does `parseInt` receive when `map` calls it directly?
  - **Hint 2:** Wrap the call so that only the item and the base are passed: `(text) => parseInt(text, 10)`.
  - **Hint 3:** `return texts.map((text) => parseInt(text, 10));`
- **Starter code:**

  ```js
  function parseDigits(texts) {
    return texts.map(parseInt); // TODO: this passes the index to parseInt as its base
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Write Your Own Assert

- **Difficulty:** Intermediate
- **Concepts:** assertions as tripwires, setting `error.name`, `JSON.stringify` in messages
- **Problem description:** Every `assert.equal(actual, expected)` you have written is a function that does nothing when two values match and throws when they differ. Write your own small version. Fill in `assertEqual` so that it returns nothing when `actual === expected`, and otherwise throws an error whose `name` is `'AssertionError'` and whose message is `expected <expected as JSON> but got <actual as JSON>`.
- **Input:** `actual` and `expected`, each a number, string, boolean, `null` or `undefined`.
- **Output:** nothing when they match; otherwise a thrown error with the name and message above.
- **Constraints:** compare with `===`. `NaN` never appears in the tests. Using `JSON.stringify` keeps the quotes on strings, so `"b"` and `b` look different.
- **Example:**

  ```text
  Input:  assertEqual(2 + 2, 4)
  Output: (nothing, the check passes)
  Input:  assertEqual('a', 'b')
  Output: throws AssertionError: expected "b" but got "a"
  Input:  assertEqual(undefined, 0)
  Output: throws AssertionError: expected 0 but got undefined
  ```

- **Explanation:** The first check passes silently, like all passing assertions. In the second, the actual value `'a'` is not the expected `'b'`, so the message names both. `JSON.stringify(undefined)` is `undefined`, and a template literal prints that as the word `undefined`.
- **Hints:**
  - **Hint 1:** The function has only two outcomes: return, or throw.
  - **Hint 2:** Build the error with `new Error(message)`, then set its `name` property by assignment.
  - **Hint 3:** `if (actual !== expected) { const error = new Error(`expected ${...} but got ${...}`); error.name = 'AssertionError'; throw error; }`
- **Starter code:**

  ```js
  function assertEqual(actual, expected) {
    // TODO: throw an error named 'AssertionError' with the message `expected <expected> but got <actual>` when they differ
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Retry Until It Works

- **Difficulty:** Medium
- **Concepts:** `try/catch` in a loop, keeping the last error, a function received as an argument
- **Problem description:** Some failures are temporary: a busy server, a locked file. A **retry helper** runs a task again until it succeeds, but gives up after a fixed number of attempts. Fill in `retryTask` so that it calls `task()` up to `maxAttempts` times. The first call that does not throw ends the function and its result is returned. If **every** attempt throws, the function throws the **last** error it saw. A `maxAttempts` that is not a whole number of at least 1 throws `new RangeError('maxAttempts must be at least 1')` before the task is ever called.
- **Input:** `task`, a function that takes no arguments (call it as `task()`), and `maxAttempts`, a number.
- **Output:** the first successful result, or a thrown error as described.
- **Constraints:** call `task` no more times than needed. To test your function, make your own task: a function that counts its calls in a `let` box declared outside it, and throws until the count is high enough.
- **Example:**

  ```text
  Input:  retryTask(flaky, 5)    where flaky fails on calls 1 and 2 and returns 'ok' on call 3
  Output: 'ok'   (flaky was called 3 times)
  Input:  retryTask(broken, 3)   where broken always throws Error('attempt N failed')
  Output: throws Error: attempt 3 failed   (broken was called 3 times)
  Input:  retryTask(flaky, 0)
  Output: throws RangeError: maxAttempts must be at least 1
  ```

- **Explanation:** In the first call the first two throws are caught and ignored, and the third attempt succeeds, so no more calls are made. In the second call the `catch` remembers each error, and after the third failure the last one is thrown.
- **Hints:**
  - **Hint 1:** What must the function remember between attempts, in case all of them fail?
  - **Hint 2:** Declare `let lastError;` before the loop; inside the loop put `return task();` in a `try`, and store the caught error.
  - **Hint 3:** Validate `maxAttempts` first. After the loop, `throw lastError;`.
- **Starter code:**

  ```js
  function retryTask(task, maxAttempts) {
    // TODO: call task() up to maxAttempts times; return the first success or throw the last error
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Shrink the Failing Input

- **Difficulty:** Medium
- **Concepts:** automatic input shrinking, `slice` and `concat`, a function received as an argument
- **Problem description:** A bug appears for a long list. To debug it you want the **smallest** list that still shows the bug. Fill in `shrinkFailingInput` so that it shrinks the list automatically. It receives the list and a function `stillFails(list)` that returns `true` when the bug still shows for that list. Try removing one item at a time: if the list without that item still fails, keep it removed; if not, put the item back and move on to the next position. Return the shrunk list. If the original list does not fail at all, throw `new Error('the input does not fail')`.
- **Input:** `numbers` (an array) and `stillFails` (a function that takes an array and returns a boolean).
- **Output:** a **new** array in which removing any single remaining item makes `stillFails` return `false`. The original array must not change.
- **Constraints:** call `stillFails(list)` as an ordinary function; do not modify `numbers`.
- **Example:**

  ```text
  Input:  shrinkFailingInput([4, 7, 9, -1, 3], (list) => list.includes(7) && list.includes(-1))
  Output: [7, -1]
  Input:  shrinkFailingInput([-5, 2, 3], (list) => list.length > 0 && list[0] < 0)
  Output: [-5]
  Input:  shrinkFailingInput([1, 2], () => false)
  Output: throws Error: the input does not fail
  ```

- **Explanation:** In the first call the bug needs both a 7 and a -1; the other items (4, 9, 3) can be removed without hiding it, so they go. In the second, only a negative first item matters. The third list does not fail, so there is nothing to shrink.
- **Hints:**
  - **Hint 1:** Do the shrinking by hand on the first example, one item at a time, and write down each attempt.
  - **Hint 2:** Build the candidate list without position `index` with `slice` and `concat`. If it still fails, make it the current list and **do not** move the index forward.
  - **Hint 3:** Use a `while (index < current.length)` loop; when the candidate does not fail, add 1 to `index`.
- **Starter code:**

  ```js
  function shrinkFailingInput(numbers, stillFails) {
    // TODO: remove items one at a time while stillFails stays true; return the shrunk copy
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Build a Mini Test Runner

- **Difficulty:** Medium
- **Concepts:** telling a failed check from a crash, `error.name`, loops with `try/catch`
- **Problem description:** Test frameworks do one thing well: they run every test, even after one breaks, and report three different outcomes. A test that returns normally **passed**. A test that throws an error whose `name` is `'AssertionError'` (what `assert` throws) **failed**: the code ran but gave a wrong answer. A test that throws any other error **errored**: the code itself crashed. Fill in `runAllTests` so that it runs every case and returns `{ passed, failed, errored, problemNames }`, where the counts are numbers and `problemNames` lists, in order, the names of the cases that failed or errored.
- **Input:** `cases`, an array of objects `{ name, run }`, where `run` is a function to call as `run()`.
- **Output:** the summary object.
- **Constraints:** one broken case must never stop the others.
- **Example:**

  ```text
  Input:  runAllTests([
            { name: 'adds',  run: () => assert.equal(1 + 1, 2) },
            { name: 'wrong', run: () => assert.equal(1 + 1, 3) },
            { name: 'crash', run: () => undefined.length },
            { name: 'plain', run: () => { throw new Error('boom'); } },
          ])
  Output: { passed: 1, failed: 1, errored: 2, problemNames: ['wrong', 'crash', 'plain'] }
  ```

- **Explanation:** `adds` returns normally. `wrong` makes `assert.equal` throw an `AssertionError`, so it failed. `crash` throws a `TypeError` and `plain` throws a plain `Error`, so both errored.
- **Hints:**
  - **Hint 1:** Three outcomes need three counters, all starting at zero.
  - **Hint 2:** Wrap `run()` in a `try/catch` **inside** the loop, so each case has its own safety net.
  - **Hint 3:** In `catch`, compare `error.name` with `'AssertionError'` to choose between `failed` and `errored`; push the case's name onto `problemNames` in both.
- **Starter code:**

  ```js
  function runAllTests(cases) {
    // TODO: run every case(run()) and return { passed, failed, errored, problemNames }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Insert With Bounds Checks

- **Difficulty:** Medium
- **Concepts:** index preconditions, `Array.isArray`, `slice` and `concat`, leaving the input unchanged
- **Problem description:** Inserting into a list needs a valid position, and bad positions often fail silently: with some tools an insert far past the end just appends. Fill in `insertAtChecked` so that it returns a **new** array with `value` inserted at `index`, and refuses bad input. `items` that is not an array throws `new TypeError('items must be an array')`. An `index` that is not a whole number from `0` up to **and including** `items.length` (inserting at the end is allowed) throws `new RangeError('index must be between 0 and <length>, but got <index>')`.
- **Input:** `items` (should be an array), `index` (any number), `value` (anything).
- **Output:** a new array, or a thrown error with the exact messages above.
- **Constraints:** the original array must stay unchanged.
- **Example:**

  ```text
  Input:  insertAtChecked([1, 2, 3], 1, 9)
  Output: [1, 9, 2, 3]
  Input:  insertAtChecked([1, 2, 3], 3, 9)
  Output: [1, 2, 3, 9]
  Input:  insertAtChecked([1, 2, 3], 4, 9)
  Output: throws RangeError: index must be between 0 and 3, but got 4
  ```

- **Explanation:** Inserting at position 1 puts the 9 before the old item at position 1. Position 3 equals the length, which means "at the end", so it is legal. Position 4 would leave a gap, so it is refused.
- **Hints:**
  - **Hint 1:** The legal positions are one more than for reading an item. Why?
  - **Hint 2:** Check the container first, then the index (`Number.isInteger`, at least 0, at most `items.length`).
  - **Hint 3:** The new array is the items before `index`, then the value, then the items from `index` on: `items.slice(0, index).concat([value], items.slice(index))`.
- **Starter code:**

  ```js
  function insertAtChecked(items, index, value) {
    // TODO: validate, then return a new array with value inserted at index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Sorted Before You Search

- **Difficulty:** Medium
- **Concepts:** preconditions, early failure, reporting the first offending position
- **Problem description:** Fast searching techniques, such as binary search, only work when the data is **sorted**. On unsorted data they give wrong answers without any error. A function that relies on that promise can check it first. Fill in `checkSortedAscending` so that it returns `true` when the numbers are in non-decreasing order (equal neighbours are fine), and otherwise throws a `RangeError` that names the first offending pair: `not sorted: <a> is followed by <b> at position <index>`, where `index` is the position of the larger value. A value that is not an array throws `new TypeError('numbers must be an array')`.
- **Input:** `numbers`, any value.
- **Output:** `true`, or a thrown error with the exact messages above.
- **Constraints:** report only the **first** problem; empty and one-item arrays are sorted.
- **Example:**

  ```text
  Input:  checkSortedAscending([1, 2, 2, 5])
  Output: true
  Input:  checkSortedAscending([1, 3, 2, 4])
  Output: throws RangeError: not sorted: 3 is followed by 2 at position 1
  Input:  checkSortedAscending('abc')
  Output: throws TypeError: numbers must be an array
  ```

- **Explanation:** Comparing each item with the next one finds the problem: 3 is bigger than the 2 after it. The pair sits at position 1 (the position of the 3). Two equal neighbours, as in `[1, 2, 2, 5]`, are allowed.
- **Hints:**
  - **Hint 1:** Sorted means no item is bigger than the one after it. How many pairs must you compare?
  - **Hint 2:** Loop `index` from 0 while `index + 1 < numbers.length`, and compare `numbers[index]` with `numbers[index + 1]`.
  - **Hint 3:** Throw at the first pair with `numbers[index] > numbers[index + 1]`; if the loop ends, `return true;`.
- **Starter code:**

  ```js
  function checkSortedAscending(numbers) {
    // TODO: return true, or throw a RangeError naming the first pair that is out of order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Bug Report From a Stack

- **Difficulty:** Medium
- **Concepts:** combining stack-trace parsing: headline, first frame in your code, `break`
- **Problem description:** A bug-tracker form wants four facts from a stack trace: the error **name**, the **message**, the **function** where it happened in your code, and the **location**. Fill in `bugReport` so that it returns them in one line, joined as `<name> | <message> | <function> | <location>`. The name and message come from the headline, split at its first `': '`. The function and location come from the first frame whose location does **not** start with `node:` (an unnamed frame has the function `'<anonymous>'`). If there is no such frame, both the function and the location are `(none)`.
- **Input:** `stackText`, in the shape of Problem 21. The headline always contains `': '`.
- **Output:** the report line.
- **Constraints:** forward-slash paths; the headline is a single line.
- **Example:**

  ```text
  Input:  bugReport('ReferenceError: total is not defined\n    at calculate (/app/shop.js:12:9)\n    at /app/main.js:3:1')
  Output: 'ReferenceError | total is not defined | calculate | /app/shop.js:12:9'
  Input:  bugReport('Error: ENOENT: no such file\n    at Object.openSync (node:fs:573:18)\n    at /app/main.js:9:1')
  Output: 'Error | ENOENT: no such file | <anonymous> | /app/main.js:9:1'
  Input:  bugReport('Error: x')
  Output: 'Error | x | (none) | (none)'
  ```

- **Explanation:** Only the **first** `': '` splits the headline, so the colon inside `ENOENT: no such file` stays in the message. In the second example the first frame belongs to Node and is skipped, and the frame that remains has no name.
- **Hints:**
  - **Hint 1:** Break the job into two pieces: the headline, and the first frame of your own code.
  - **Hint 2:** `indexOf(': ')` finds the split in the headline. For the frames, reuse what you did in Problems 21 and 22.
  - **Hint 3:** Start with `functionName` and `location` set to `'(none)'`; in the loop over frames, replace both and `break` at the first frame outside Node.
- **Starter code:**

  ```js
  function bugReport(stackText) {
    // TODO: return `<name> | <message> | <function> | <location>`
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Follow the Nested Handlers

- **Difficulty:** Medium
- **Concepts:** nested `try/catch/finally`, a rethrow inside `catch`, predicting before running
- **Problem description:** The function `nestedFlow` records what happens, in order, when a `try/catch/finally` sits inside another one. It is finished: leave it exactly as given. When `failAt` is `'inner'`, the inner `try` throws, the inner `catch` handles it **and then throws a new error**, and the outer handlers deal with that. **Work out by hand** what `nestedFlow('none')` and `nestedFlow('inner')` return, and fill in the two prediction functions so that they return those arrays. Run your file only afterwards, to check yourself.
- **Input:** none for the prediction functions.
- **Output:** `predictNestedNone()` returns the array for `'none'`; `predictNestedInner()` the array for `'inner'`.
- **Constraints:** write the arrays as literals; do not call `nestedFlow` inside them.
- **Example:**

  ```text
  Input:  predictNestedNone()
  Output: 7 entries, beginning 'outer try', 'inner try' and ending 'outer finally', 'after'
  Input:  predictNestedInner()
  Output: 7 entries, including 'inner catch: inner failed' and 'outer catch: rethrown'
  ```

- **Explanation:** A throw inside the inner `catch` leaves the inner statement **after** the inner `finally` has run, then continues outwards to the first handler that can catch it: the outer `catch`. The rest of the outer `try` is skipped, and the outer `finally` still runs.
- **Hints:**
  - **Hint 1:** For each call, walk the function from the top and write down every `push` in the order it happens.
  - **Hint 2:** After a throw, which line runs next: the next line of the same block, a `catch`, or a `finally`? A `finally` always runs on the way out.
  - **Hint 3:** In the `'inner'` run, `'outer try end'` is never pushed, because the rethrown error skips the rest of the outer `try`.
- **Starter code:**

  ```js
  function nestedFlow(failAt) {
    const log = [];
    try {
      log.push('outer try');
      try {
        log.push('inner try');
        if (failAt === 'inner') {
          throw new Error('inner failed');
        }
        log.push('inner try end');
      } catch (error) {
        log.push('inner catch: ' + error.message);
        throw new Error('rethrown');
      } finally {
        log.push('inner finally');
      }
      log.push('outer try end');
    } catch (error) {
      log.push('outer catch: ' + error.message);
    } finally {
      log.push('outer finally');
    }
    log.push('after');
    return log;
  }

  function predictNestedNone() {
    // TODO: return the array that nestedFlow('none') returns
  }

  function predictNestedInner() {
    // TODO: return the array that nestedFlow('inner') returns
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Describe Anything That Was Thrown

- **Difficulty:** Medium
- **Concepts:** anything can be thrown, defensive checks on the caught value, following a `cause` chain with a loop
- **Problem description:** JavaScript lets you `throw` any value, so a `catch` block may receive an `Error`, a string, a number, `null`, or a plain object, and reading `.message` from some of those fails or gives `undefined`. A logging helper must cope with all of them. Fill in `describeThrown` so that it returns one line of text. For an error-like object (an object with a string `message`) it is `<name>: <message>`, using `'Error'` if `name` is not a string. For a string, number or boolean it is `thrown <type>: <value>`. For `null` or `undefined` it is `thrown null` or `thrown undefined`. For anything else it is `thrown <type>`. When the value has a `cause`, follow the chain with a loop and join the descriptions with `' <- '`.
- **Input:** `thrown`, any value.
- **Output:** the described line.
- **Constraints:** a cause chain never loops back on itself. A `cause` of `undefined` ends the chain.
- **Example:**

  ```text
  Input:  describeThrown(new TypeError('bad type'))
  Output: 'TypeError: bad type'
  Input:  describeThrown('oops')
  Output: 'thrown string: oops'
  Input:  describeThrown(new Error('settings are damaged', { cause: new SyntaxError('bad json') }))
  Output: 'Error: settings are damaged <- SyntaxError: bad json'
  Input:  describeThrown({ code: 7 })
  Output: 'thrown object'
  ```

- **Explanation:** The error objects carry a `name` and a `message`. The string does not, so it is described by its type and value. In the chain, the outer error comes first and each cause follows after `<-`, so the reader sees the story from the symptom to the origin.
- **Hints:**
  - **Hint 1:** First write a helper that describes **one** value, covering every kind of input.
  - **Hint 2:** An error-like value is `typeof value === 'object' && value !== null && typeof value.message === 'string'`.
  - **Hint 3:** Put the first description in an array, then `while` the current value is an object with a `cause` that is not `undefined`, move to the cause and add its description. Finish with `join(' <- ')`.
- **Starter code:**

  ```js
  function describeThrown(thrown) {
    // TODO: describe the thrown value, and every cause behind it, in one line
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Validate a Config

- **Difficulty:** Medium
- **Concepts:** one error carrying many problems, extra properties on an error, singular and plural messages
- **Problem description:** A program reads its settings from an object and wants to report **every** mistake at once, through a single error that a caller can inspect. Fill in `validateConfig` so that it returns the config unchanged when it is valid, and otherwise throws one error. First, a `config` that is not a plain object (it may be `null`, a number or an array) throws `new TypeError('config must be an object')` at once. Otherwise check, in this order: `host` must be a string with something in it (after trimming), message `host must be a non-empty string`; `port` must be a whole number from 1 to 65535, message `port must be a whole number from 1 to 65535`; `debug` is optional, but when present it must be `true` or `false`, message `debug must be true or false`. If any check fails, throw an `Error` whose `name` is `'ConfigError'`, whose `problems` property is the array of messages, and whose message is `Invalid config: 1 problem` or `Invalid config: <n> problems`.
- **Input:** `config`, any value.
- **Output:** `config` itself when valid, or a thrown error as described.
- **Constraints:** an array is not a valid config object.
- **Example:**

  ```text
  Input:  validateConfig({ host: 'localhost', port: 8080 })
  Output: the same object (debug is optional)
  Input:  validateConfig({ host: '', port: 70000 })
  Output: throws ConfigError: Invalid config: 2 problems   (problems: the host and port messages)
  Input:  validateConfig({ host: 'x', port: 80, debug: 'yes' })
  Output: throws ConfigError: Invalid config: 1 problem
  ```

- **Explanation:** The second config breaks two rules, so both messages are collected into `problems`, and the summary line says `2 problems`. The third breaks one rule, so the singular `1 problem` is used.
- **Hints:**
  - **Hint 1:** Two kinds of failure behave differently: a wrong kind of config is thrown at once; field problems are collected first.
  - **Hint 2:** Build the error with `new Error(message)`, then set `error.name` and `error.problems` by assignment.
  - **Hint 3:** After the three checks, `if (problems.length > 0)` build the message with a conditional: `problems.length === 1 ? 'problem' : 'problems'`.
- **Starter code:**

  ```js
  function validateConfig(config) {
    // TODO: return config when valid; otherwise throw a ConfigError that carries every problem
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Safe Calculator

- **Difficulty:** Medium
- **Concepts:** expected versus unexpected failures, catching only your own errors, text in and text out
- **Problem description:** A command-line calculator reads one line such as `12 / 4` and prints either the result or a friendly message. Fill in `runCalculator` so that it never lets a **user mistake** crash the program, but does not hide a **programming mistake** either. The line is split on spaces (extra spaces are ignored) and must have exactly three words: number, operator (`+ - * /`), number. Check, in this order: the word count, the left number, the right number, the operator, and division by zero. A user mistake returns the text `Error: <reason>`: `expected "number operator number"`, `"<word>" is not a number`, `unknown operator "<word>"`, or `cannot divide by zero`. A success returns the result as text. If `inputLine` is not a string at all, that is a bug in the calling code: throw `new TypeError('input must be text')`.
- **Input:** `inputLine`, normally a string.
- **Output:** the result text, or `Error: ...` text. Only a non-string input throws.
- **Constraints:** results are converted with `String(result)`.
- **Example:**

  ```text
  Input:  runCalculator('12 / 4')
  Output: '3'
  Input:  runCalculator('7 ^ 2')
  Output: 'Error: unknown operator "^"'
  Input:  runCalculator('ten + 2')
  Output: 'Error: "ten" is not a number'
  Input:  runCalculator(42)
  Output: throws TypeError: input must be text
  ```

- **Explanation:** In the first call both numbers are valid, the operator is known and the divisor is not zero, so the answer 3 is returned as text. In the second the operator is unknown. The last call is different in kind: nobody can *type* the number 42 into a text field, so it means the program itself is wrong, and the error is allowed to escape.
- **Hints:**
  - **Hint 1:** Sort every possible problem into "the user typed something wrong" or "our code is wrong".
  - **Hint 2:** Write the checks as `throw`s of one recognisable kind of error (give those errors a special `name`), and have the main function catch **only** that name.
  - **Hint 3:** In `catch`, `if (error.name === 'CalculatorError') { return 'Error: ' + error.message; }` and otherwise `throw error;`.
- **Starter code:**

  ```js
  function runCalculator(inputLine) {
    // TODO: return the result text, or 'Error: <reason>' for a user mistake; throw for a non-string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Before you leave this file, tick the lines you can do without looking anything up.

- [ ] I can say, from how and when it shows up, whether a problem is a syntax, runtime or logic error.
- [ ] I can read a stack trace and point at the error name, the message, the first line from my own file and the chain of callers.
- [ ] I can predict the output of `try/catch/finally`, including a `return` inside `try` and a rethrow inside `catch`.
- [ ] I can write guards that stop `NaN`, blank text, `undefined`, bad indexes and division by zero, each with a message that says what was wrong, what was expected and what arrived.
- [ ] I can catch the error I expect and rethrow every other one.
- [ ] I can test a failure with `assert.throws(() => call(), { name, message })`.
- [ ] I can shrink a failing input to the smallest one that still fails, and say what that told me.
- [ ] I can decide when to throw, when to return a result object, and when to let the program crash.

## Solutions and Explanations

### Solution 01: Which Kind of Error?

```js
const assert = require('node:assert/strict');

function classifyError(programStarts, crashesWithMessage) {
  if (!programStarts) {
    return 'syntax';
  }
  if (crashesWithMessage) {
    return 'runtime';
  }
  return 'logic';
}

assert.equal(classifyError(false, false), 'syntax');
assert.equal(classifyError(true, true), 'runtime');
assert.equal(classifyError(true, false), 'logic'); // additional test: the silent kind
console.log('Solution 01: all tests passed');
```

**Approach:** The three kinds differ by *when* and *how* you find out. If the program never starts, nothing else can be true, so that question comes first. Among programs that did start, the only difference left is whether an error message appeared. Each `if` ends in a `return`, so later lines never see inputs that were already handled.

**Dry run:** the call `classifyError(true, false)`.

| Step | Line | `programStarts` | `crashesWithMessage` | Result |
|---|---|---|---|---|
| 1 | the call starts | true | false | |
| 2 | `if (!programStarts)` | true | false | `!true` is false, skip |
| 3 | `if (crashesWithMessage)` | true | false | false, skip |
| 4 | `return 'logic';` | true | false | hands back `'logic'` |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** `(false, true)` cannot happen (see the constraints); this function would answer `'syntax'`, which is the sensible reading.

**Additional test:** `classifyError(true, false)` returns `'logic'` (also asserted in the code above).

### Solution 02: Read the Headline

```js
const assert = require('node:assert/strict');

function errorHeadline(stackText) {
  const lineEnd = stackText.indexOf('\n');
  if (lineEnd === -1) {
    return stackText;
  }
  return stackText.slice(0, lineEnd);
}

assert.equal(errorHeadline('TypeError: x is not a function\n    at run (/app/a.js:3:5)'), 'TypeError: x is not a function');
assert.equal(errorHeadline('Error: boom'), 'Error: boom'); // edge case: no newline at all
assert.equal(errorHeadline('RangeError: too big\n'), 'RangeError: too big'); // additional test: newline at the very end
console.log('Solution 02: all tests passed');
```

**Approach:** The headline ends where the first newline begins. `indexOf('\n')` finds that position, and `slice(0, position)` keeps everything before it. When there is no newline, `indexOf` answers `-1`, which is not a position, so that case must be handled first and the whole text returned.

**Dry run:** the call `errorHeadline('Error: boom\n    at run')`.

| Step | What happens | `lineEnd` | Result |
|---|---|---|---|
| 1 | the call starts | (not yet set) | |
| 2 | `stackText.indexOf('\n')`: `'Error: boom'` has 11 characters, so the newline is at position 11 | 11 | |
| 3 | `lineEnd === -1` is false, skip the early return | 11 | |
| 4 | `stackText.slice(0, 11)` keeps positions 0 to 10 | 11 | `'Error: boom'` |

**Time complexity:** O(n), where n is the length of `stackText`: `indexOf` may scan to the newline and `slice` copies the first line.

**Space complexity:** O(n) auxiliary in the worst case, for the new string returned (total space also counts the input).

**Edge cases:** No newline returns the whole text. A newline at the very end returns the text without it.

**Additional test:** `errorHeadline('RangeError: too big\n')` returns `'RangeError: too big'` (also asserted in the code above).

### Solution 03: Name the Missing Box

```js
const assert = require('node:assert/strict');

function missingName(message) {
  const prefix = 'ReferenceError: ';
  const suffix = ' is not defined';
  return message.slice(prefix.length, message.length - suffix.length);
}

assert.equal(missingName('ReferenceError: total is not defined'), 'total');
assert.equal(missingName('ReferenceError: a is not defined'), 'a'); // edge case: one-letter name
assert.equal(missingName('ReferenceError: $price is not defined'), '$price'); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** The two fixed pieces never change, so their lengths are known: the name begins right after the prefix and ends right before the suffix. Keeping the pieces in named boxes (`prefix`, `suffix`) avoids magic numbers such as 16 and 15. `slice(start, end)` keeps the characters from `start` up to, but not including, `end`.

**Dry run:** the call `missingName('ReferenceError: a is not defined')`.

| Step | What happens | Value |
|---|---|---|
| 1 | `prefix.length` | 16 |
| 2 | `suffix.length` | 15 |
| 3 | the message has 32 characters, so `message.length - suffix.length` | 17 |
| 4 | `message.slice(16, 17)` keeps position 16 only | `'a'` |

**Time complexity:** O(n), where n is the length of the message (copying the slice).

**Space complexity:** O(n) auxiliary for the returned string; the two constants are O(1).

**Edge cases:** A one-letter name gives a one-character slice. `$` and `_` are legal in names and are kept.

**Additional test:** `missingName('ReferenceError: $price is not defined')` returns `'$price'` (also asserted in the code above).

### Solution 04: Parse With a Fallback

```js
const assert = require('node:assert/strict');

function parseJsonOrFallback(text, fallback) {
  try {
    return JSON.parse(text);
  } catch (error) {
    return fallback;
  }
}

assert.deepEqual(parseJsonOrFallback('{"volume": 7}', {}), { volume: 7 });
assert.deepEqual(parseJsonOrFallback('{"volume": ', {}), {}); // broken text uses the fallback
assert.equal(parseJsonOrFallback('null', 5), null); // edge case: valid JSON that happens to be null
assert.equal(parseJsonOrFallback('', 'none'), 'none'); // additional test: empty text is not valid JSON
console.log('Solution 04: all tests passed');
```

**Approach:** `JSON.parse` either returns a value or throws. Putting it inside `try` means a throw jumps to `catch`, which returns the fallback instead. The `return` inside `try` leaves the function with the parsed value, and the `catch` never runs. The function decides by *whether it threw*, not by looking at the result, which is why a real `null` is not mistaken for failure.

**Dry run:** the call `parseJsonOrFallback('{"volume": ', {})`.

| Step | What happens | Result |
|---|---|---|
| 1 | enter `try` | |
| 2 | `JSON.parse('{"volume": ')`: the text stops after the colon, so a `SyntaxError` is thrown | the rest of `try` is skipped |
| 3 | `catch (error)` runs; the box `error` is created but not needed | |
| 4 | `return fallback;` | hands back `{}` |

**Time complexity:** O(n), where n is the length of the text (parsing reads it).

**Space complexity:** O(n) auxiliary for the parsed structure (total space also counts the input).

**Edge cases:** The text `'null'` is valid and returns `null`. Empty text is not valid JSON and returns the fallback.

**Additional test:** `parseJsonOrFallback('', 'none')` returns `'none'` (also asserted in the code above).

### Solution 05: Make Each Error Happen

```js
const assert = require('node:assert/strict');

function triggerError(kind) {
  try {
    if (kind === 'syntax') {
      JSON.parse('{');
    } else if (kind === 'reference') {
      return neverDeclaredAnywhere;
    } else if (kind === 'type') {
      const nothing = undefined;
      return nothing.length;
    } else if (kind === 'range') {
      return new Array(-1);
    }
    return 'none';
  } catch (error) {
    return error.name;
  }
}

assert.equal(triggerError('syntax'), 'SyntaxError');
assert.equal(triggerError('reference'), 'ReferenceError');
assert.equal(triggerError('type'), 'TypeError');
assert.equal(triggerError('range'), 'RangeError');
assert.equal(triggerError('sleep'), 'none'); // edge case: an unknown kind causes nothing
console.log('Solution 05: all tests passed');
```

**Approach:** Each branch does something JavaScript refuses to do, and the `catch` turns whatever was thrown into its name. The `return` in the `catch` is what hands the name back. Notice that `return 'none'` sits at the end of the `try`: it is reached only when no branch threw, which is exactly the "unknown kind" case. We return `error.name` rather than the message, because Node's wording differs between versions while the names stay the same.

**Dry run:** the call `triggerError('range')`.

| Step | What happens | Result |
|---|---|---|
| 1 | enter `try`; the three `if` tests for `'syntax'`, `'reference'` and `'type'` are false | |
| 2 | `kind === 'range'` is true, so `new Array(-1)` runs: a length of -1 is not allowed, so a `RangeError` is thrown | rest of `try` skipped |
| 3 | `catch (error)` runs | |
| 4 | `return error.name;` | hands back `'RangeError'` |

**Time complexity:** O(1). A fixed number of comparisons and one operation.

**Space complexity:** O(1) auxiliary. One error object is created and discarded.

**Edge cases:** An unknown kind skips every branch and returns `'none'` from inside the `try`.

**Additional test:** `triggerError('sleep')` returns `'none'` (also asserted in the code above).

### Solution 06: Refuse a Bad Amount

```js
const assert = require('node:assert/strict');

function requirePositive(amount) {
  if (amount <= 0) {
    throw new Error('amount must be positive');
  }
  return amount;
}

assert.equal(requirePositive(5), 5);
assert.throws(() => requirePositive(0), { name: 'Error', message: 'amount must be positive' }); // edge case: zero
assert.throws(() => requirePositive(-3), { name: 'Error', message: 'amount must be positive' });
assert.equal(requirePositive(0.01), 0.01); // additional test: tiny but positive
console.log('Solution 06: all tests passed');
```

**Approach:** A guard clause at the top states the unacceptable case and stops the function with `throw`. `new Error('...')` builds the error object and `throw` raises it, which ends the function immediately, so the final `return amount;` is reached only by acceptable amounts. The test wraps the call in `() => requirePositive(0)` so that `assert.throws` can run it inside its own safety net.

**Dry run:** the call `requirePositive(0)`.

| Step | Line | `amount` | What happens |
|---|---|---|---|
| 1 | the call starts | 0 | |
| 2 | `if (amount <= 0)` | 0 | `0 <= 0` is true, enter the block |
| 3 | `throw new Error('amount must be positive');` | 0 | the function ends; no value is returned |

**Time complexity:** O(1). One comparison.

**Space complexity:** O(1) auxiliary. At most one error object.

**Edge cases:** Exactly 0 is rejected because the rule says "above 0"; 0.01 is accepted.

**Additional test:** `requirePositive(0.01)` returns `0.01` (also asserted in the code above).

### Solution 07: Pick the Right Error Type

```js
const assert = require('node:assert/strict');

function setVolume(level) {
  if (!Number.isFinite(level)) {
    throw new TypeError('level must be a number');
  }
  if (level < 0 || level > 10) {
    throw new RangeError('level must be between 0 and 10');
  }
  return level;
}

assert.equal(setVolume(7), 7);
assert.throws(() => setVolume('7'), { name: 'TypeError', message: 'level must be a number' });
assert.throws(() => setVolume(11), { name: 'RangeError', message: 'level must be between 0 and 10' });
assert.equal(setVolume(0), 0); // edge case: both ends are allowed
assert.equal(setVolume(10), 10);
assert.throws(() => setVolume(NaN), { name: 'TypeError' }); // additional test: NaN is the wrong kind of value
console.log('Solution 07: all tests passed');
```

**Approach:** The type check comes first because comparing text or `NaN` with 0 and 10 gives meaningless answers (`'abc' < 0` is simply `false`, so `'abc'` would slip through). `Number.isFinite` rejects text, `NaN` and `Infinity` in one test. Only a value that is a real number reaches the range check, which uses `RangeError`: the right kind of value, outside what is allowed.

**Dry run:** the call `setVolume(11)`.

| Step | Line | `level` | What happens |
|---|---|---|---|
| 1 | the call starts | 11 | |
| 2 | `!Number.isFinite(level)` | 11 | `isFinite` is true, so `!` makes it false: skip |
| 3 | `level < 0 \|\| level > 10` | 11 | `11 > 10` is true: enter the block |
| 4 | `throw new RangeError(...)` | 11 | the function ends with a `RangeError` |

**Time complexity:** O(1). Three comparisons at most.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 0 and 10 are valid. `NaN` and `Infinity` fail the type check; `Infinity` could also be argued to be a range problem, but "not a finite number" is the simplest rule to state.

**Additional test:** `setVolume(NaN)` throws a `TypeError` (also asserted in the code above).

### Solution 08: Say What You Expected

```js
const assert = require('node:assert/strict');

function pickMenuItem(menuSize, choice) {
  const isValid = Number.isInteger(choice) && choice >= 1 && choice <= menuSize;
  if (!isValid) {
    throw new RangeError(`choice must be between 1 and ${menuSize}, but got ${choice}`);
  }
  return choice - 1;
}

assert.equal(pickMenuItem(5, 3), 2);
assert.throws(() => pickMenuItem(5, 6), { name: 'RangeError', message: 'choice must be between 1 and 5, but got 6' });
assert.throws(() => pickMenuItem(5, 2.5), { name: 'RangeError', message: 'choice must be between 1 and 5, but got 2.5' });
assert.equal(pickMenuItem(5, 1), 0); // edge case: first and last choices
assert.equal(pickMenuItem(5, 5), 4);
assert.throws(() => pickMenuItem(5, 0), { message: 'choice must be between 1 and 5, but got 0' }); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** The three requirements are joined into one yes-or-no box, `isValid`, so the `if` reads like the rule. The message is built from the **same values** the check used, so it can never disagree with the check: it says what range was expected (`1` to `menuSize`) and what arrived (`choice`). A reader of a log line such as `but got 2.5` knows the problem without opening the code.

**Dry run:** the call `pickMenuItem(5, 2.5)`.

| Step | What happens | `menuSize` | `choice` | `isValid` |
|---|---|---|---|---|
| 1 | the call starts | 5 | 2.5 | (not yet set) |
| 2 | `Number.isInteger(2.5)` is false, so `&&` stops there | 5 | 2.5 | false |
| 3 | `!isValid` is true, so the template literal builds the message | 5 | 2.5 | false |
| 4 | `throw new RangeError('choice must be between 1 and 5, but got 2.5')` | 5 | 2.5 | false |

**Time complexity:** O(1). A fixed number of comparisons.

**Space complexity:** O(1) auxiliary. One short message string.

**Edge cases:** The first choice (1) maps to position 0 and the last (`menuSize`) to `menuSize - 1`. 0 and negatives fail the `>= 1` test.

**Additional test:** `pickMenuItem(5, 0)` throws with the message `choice must be between 1 and 5, but got 0` (also asserted in the code above).

### Solution 09: Predict the Order

```js
const assert = require('node:assert/strict');

function stepsWithFinally(shouldFail) {
  const steps = [];
  try {
    steps.push('try start');
    if (shouldFail) {
      throw new Error('boom');
    }
    steps.push('try end');
  } catch (error) {
    steps.push('catch ' + error.message);
  } finally {
    steps.push('finally');
  }
  steps.push('after');
  return steps;
}

function predictWithoutFailure() {
  return ['try start', 'try end', 'finally', 'after'];
}

function predictWithFailure() {
  return ['try start', 'catch boom', 'finally', 'after'];
}

assert.deepEqual(predictWithoutFailure(), stepsWithFinally(false));
assert.deepEqual(predictWithFailure(), stepsWithFinally(true));
assert.equal(predictWithFailure().includes('try end'), false); // additional test: the throw skipped the rest of try
assert.equal(predictWithoutFailure().length, 4); // edge case: finally and after run in both cases
console.log('Solution 09: all tests passed');
```

**Approach:** Follow the four-step rule from the lesson. With no failure: all of `try`, skip `catch`, run `finally`, continue after the statement. With a failure: `try` stops at the `throw`, `catch` runs and uses the message `'boom'`, `finally` runs, then the code after. In both runs the last two entries are `'finally'` and `'after'`, because `finally` always runs and the error was handled, so the function carries on.

**Dry run:** the call `stepsWithFinally(true)`.

| Step | Line that runs | `steps` afterwards |
|---|---|---|
| 1 | `steps.push('try start');` | `['try start']` |
| 2 | `throw new Error('boom');` (rest of `try` skipped) | `['try start']` |
| 3 | `steps.push('catch ' + error.message);` | `['try start', 'catch boom']` |
| 4 | `steps.push('finally');` | `['try start', 'catch boom', 'finally']` |
| 5 | `steps.push('after');` | `['try start', 'catch boom', 'finally', 'after']` |

**Time complexity:** O(1). The number of steps is fixed.

**Space complexity:** O(1) auxiliary. The array always holds four short strings.

**Edge cases:** `'try end'` appears only in the no-failure run; `'finally'` and `'after'` appear in both.

**Additional test:** `predictWithFailure()` does not contain `'try end'` (also asserted in the code above).

### Solution 10: Stop at the Throw

```js
const assert = require('node:assert/strict');

function requireNumber(value) {
  if (typeof value !== 'number') {
    throw new TypeError('not a number');
  }
  return value;
}

function sumUntilBad(values) {
  let total = 0;
  try {
    for (const value of values) {
      total = total + requireNumber(value);
    }
  } catch (error) {
    return total; // a bad value means "stop here": total holds the answer so far
  }
  return total;
}

assert.equal(sumUntilBad([1, 2, 3]), 6);
assert.equal(sumUntilBad([4, 5, 'x', 6]), 9);
assert.equal(sumUntilBad(['a', 1]), 0); // edge case: the first value is already bad
assert.equal(sumUntilBad([]), 0);
assert.equal(sumUntilBad([2, null, 5]), 2); // additional test: null is not a number either
console.log('Solution 10: all tests passed');
```

**Approach:** `total` is declared **before** the `try`, because a box made inside `try { }` would not exist in `catch` or after it. When `requireNumber` throws, the whole loop is abandoned and control jumps to `catch`, where `total` still holds everything added so far. Returning from the `catch` is deliberate: the failure is the signal to stop. If nothing throws, the loop finishes and the last line returns the full sum.

**Dry run:** the call `sumUntilBad([4, 5, 'x', 6])`.

| Step | `value` | What happens | `total` |
|---|---|---|---|
| 1 | | `let total = 0;`, enter `try` | 0 |
| 2 | 4 | `requireNumber(4)` returns 4 | 4 |
| 3 | 5 | `requireNumber(5)` returns 5 | 9 |
| 4 | `'x'` | `requireNumber('x')` throws a `TypeError`; the loop is abandoned | 9 |
| 5 | | `catch` runs: `return total;` | hands back 9 |

**Time complexity:** O(k), where k is the number of values processed before the first bad one (at most the length of the array).

**Space complexity:** O(1) auxiliary. One accumulator.

**Edge cases:** A bad first value gives 0; an empty array gives 0; `null` has type `'object'`, so it counts as bad.

**Additional test:** `sumUntilBad([2, null, 5])` returns `2` (also asserted in the code above).

### Solution 11: Catch Without a Variable

```js
const assert = require('node:assert/strict');

function isValidJson(text) {
  try {
    JSON.parse(text);
    return true;
  } catch {
    return false;
  }
}

assert.equal(isValidJson('{"id": 7}'), true);
assert.equal(isValidJson('{id: 7}'), false);
assert.equal(isValidJson(''), false); // edge case: empty text
assert.equal(isValidJson('null'), true);
assert.equal(isValidJson('[1, 2,]'), false); // additional test: a trailing comma is not allowed in JSON
console.log('Solution 11: all tests passed');
```

**Approach:** The only fact needed is "did the parse throw?". `return true;` sits on the line **after** the parse, so it runs only when the parse succeeded. A throw skips it and lands in `catch`, which returns `false`. Because `catch` never reads the error, the parentheses and the error box are left out.

**Dry run:** the call `isValidJson('{id: 7}')`.

| Step | What happens | Result |
|---|---|---|
| 1 | enter `try` | |
| 2 | `JSON.parse('{id: 7}')`: the key `id` has no quotes, so a `SyntaxError` is thrown | `return true;` is skipped |
| 3 | `catch { ... }` runs (no error box is created) | |
| 4 | `return false;` | hands back `false` |

**Time complexity:** O(n), where n is the length of the text (the parse reads it).

**Space complexity:** O(n) auxiliary, because the parser builds the parsed value even though it is discarded.

**Edge cases:** `'null'` is valid JSON, so the answer is `true` even though the parsed value is `null`.

**Additional test:** `isValidJson('[1, 2,]')` returns `false` (also asserted in the code above).

### Solution 12: Throw an Error, Not a String

```js
const assert = require('node:assert/strict');

function rejectEmptyName(name) {
  const trimmed = name.trim();
  if (trimmed === '') {
    throw new Error('name is empty');
  }
  return trimmed;
}

assert.equal(rejectEmptyName('  Maya '), 'Maya');
assert.throws(() => rejectEmptyName('   '), { name: 'Error', message: 'name is empty' });
assert.throws(() => rejectEmptyName(''), { message: 'name is empty' }); // edge case: completely empty

let thrown;
try {
  rejectEmptyName('');
} catch (error) {
  thrown = error;
}
assert.equal(typeof thrown.stack, 'string'); // additional test: a real Error carries a stack trace
console.log('Solution 12: all tests passed');
```

**Approach:** `throw` can send any value, but only an `Error` object brings a `name`, a `message` and a `stack` (the list of calls that led here). With the original `throw 'name is empty'` the test `assert.throws(..., { message: ... })` would fail, because a string has no `message`. The fix swaps the string for `new Error(...)`. Trimming once into `trimmed` also avoids calling `trim()` twice.

**Dry run:** the call `rejectEmptyName('   ')`.

| Step | Line | `name` | `trimmed` |
|---|---|---|---|
| 1 | the call starts | `'   '` | (not yet set) |
| 2 | `const trimmed = name.trim();` | `'   '` | `''` |
| 3 | `if (trimmed === '')` is true | `'   '` | `''` |
| 4 | `throw new Error('name is empty');` | `'   '` | `''` |

**Time complexity:** O(n), where n is the length of the name (`trim` scans it).

**Space complexity:** O(n) auxiliary for the trimmed copy.

**Edge cases:** A name of only spaces and an empty name both throw; a name with inner spaces (`'Ada Lovelace'`) is returned whole.

**Additional test:** the caught error has a `stack` of type `'string'` (also asserted in the code above).

### Solution 13: Attach a Code

```js
const assert = require('node:assert/strict');

function makeCodedError(code, message) {
  const error = new Error(message);
  error.code = code;
  return error;
}

const sample = makeCodedError('E_EMPTY', 'basket is empty');
assert.equal(sample.code, 'E_EMPTY');
assert.equal(sample.message, 'basket is empty');
assert.equal(sample.name, 'Error'); // edge case: it is still an ordinary Error
assert.throws(
  () => {
    throw makeCodedError('E_FULL', 'basket is full');
  },
  { code: 'E_FULL', message: 'basket is full' }
); // additional test: the built error can be thrown later
console.log('Solution 13: all tests passed');
```

**Approach:** An error is an ordinary object, so you can add a property by assigning to it. The function **builds and returns** the error; the caller decides where to `throw` it. Callers can then decide by `error.code`, which stays stable even if somebody rewrites the wording of the message. The assertion at the end passes an object with `code` and `message` to `assert.throws`, which compares each listed property.

**Dry run:** the call `makeCodedError('E_EMPTY', 'basket is empty')`.

| Step | Line | `error` |
|---|---|---|
| 1 | the call starts | (not yet set) |
| 2 | `const error = new Error(message);` | an Error with message `'basket is empty'` |
| 3 | `error.code = code;` | the same Error, now with `code` `'E_EMPTY'` |
| 4 | `return error;` | handed back, not thrown |

**Time complexity:** O(1). One object and one assignment.

**Space complexity:** O(1) auxiliary (the returned error is the output).

**Edge cases:** The `name` stays `'Error'`, and building the error raises nothing.

**Additional test:** throwing a built error later and matching its `code` and `message` (also asserted in the code above).

### Solution 14: Division Does Not Complain

```js
const assert = require('node:assert/strict');

function safeDivide(top, bottom) {
  if (bottom === 0) {
    throw new RangeError('cannot divide by zero');
  }
  return top / bottom;
}

assert.equal(safeDivide(10, 4), 2.5);
assert.equal(safeDivide(0, 5), 0); // edge case: zero on top is fine
assert.equal(safeDivide(-6, 3), -2);
assert.throws(() => safeDivide(5, 0), { name: 'RangeError', message: 'cannot divide by zero' });
assert.throws(() => safeDivide(0, 0), { name: 'RangeError' }); // additional test: 0 / 0 would be NaN
assert.equal(10 / 0, Infinity); // the reason the guard is needed
console.log('Solution 14: all tests passed');
```

**Approach:** Division by zero is not an error in JavaScript: `10 / 0` is `Infinity` and `0 / 0` is `NaN`, and both would flow into later calculations unnoticed. So the function checks the one bad input before dividing. `RangeError` fits because the divisor is the right kind of value (a number) that happens to be outside what the job allows. The last assertion documents *why* the guard is needed.

**Dry run:** the call `safeDivide(5, 0)`.

| Step | Line | `top` | `bottom` | What happens |
|---|---|---|---|---|
| 1 | the call starts | 5 | 0 | |
| 2 | `if (bottom === 0)` | 5 | 0 | true, enter the block |
| 3 | `throw new RangeError(...)` | 5 | 0 | the function ends; `top / bottom` is never worked out |

**Time complexity:** O(1). One comparison and one division.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `-0 === 0` is `true`, so negative zero is rejected too. Zero as the top value is fine.

**Additional test:** `safeDivide(0, 0)` throws a `RangeError` (also asserted in the code above).

### Solution 15: Undefined From an Index

```js
const assert = require('node:assert/strict');

function scoreAt(scores, position) {
  const isLegalPosition = Number.isInteger(position) && position >= 0 && position < scores.length;
  if (!isLegalPosition) {
    throw new RangeError(`position ${position} is outside the list of ${scores.length} scores`);
  }
  return scores[position];
}

assert.equal(scoreAt([90, 80, 70], 1), 80);
assert.throws(() => scoreAt([90, 80, 70], 3), { name: 'RangeError', message: 'position 3 is outside the list of 3 scores' });
assert.throws(() => scoreAt([], 0), { message: 'position 0 is outside the list of 0 scores' }); // edge case: empty list
assert.throws(() => scoreAt([90], -1), { name: 'RangeError' });
assert.throws(() => scoreAt([90, 80], 0.5), { name: 'RangeError' }); // additional test: not a whole number
console.log('Solution 15: all tests passed');
```

**Approach:** Valid positions are whole numbers from `0` to `length - 1`, which is the same as "at least 0 and less than `length`". Without the guard, `scores[3]` would hand back `undefined` and the failure would show up much later. Naming the combined test `isLegalPosition` lets the `if` read like the rule, and the message reports both the position that arrived and the size of the list.

**Dry run:** the call `scoreAt([90, 80, 70], 3)`.

| Step | Check | Value | Result |
|---|---|---|---|
| 1 | `Number.isInteger(3)` | true | keep going |
| 2 | `3 >= 0` | true | keep going |
| 3 | `3 < scores.length` (3 < 3) | false | `isLegalPosition` is false |
| 4 | `throw new RangeError(...)` | | message `position 3 is outside the list of 3 scores` |

**Time complexity:** O(1). A fixed number of comparisons and one read.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list has no legal position. Negative positions and positions with decimals are rejected.

**Additional test:** `scoreAt([90, 80], 0.5)` throws a `RangeError` (also asserted in the code above).

### Solution 16: NaN Sneaks Through

```js
const assert = require('node:assert/strict');

function toNumberOrThrow(text) {
  const number = Number(text);
  if (!Number.isFinite(number)) {
    throw new TypeError(`"${text}" is not a number`);
  }
  return number;
}

assert.equal(toNumberOrThrow('42'), 42);
assert.equal(toNumberOrThrow('3.5'), 3.5);
assert.equal(toNumberOrThrow('-7'), -7);
assert.throws(() => toNumberOrThrow('12px'), { name: 'TypeError', message: '"12px" is not a number' });
assert.throws(() => toNumberOrThrow('abc'), { name: 'TypeError', message: '"abc" is not a number' });
assert.throws(() => toNumberOrThrow('Infinity'), { name: 'TypeError' }); // additional test: Infinity is not a usable number here
console.log('Solution 16: all tests passed');
```

**Approach:** Convert first, then ask whether the result is usable. `Number('12px')` is `NaN` and raises nothing, so without the guard the `NaN` would travel on. `NaN` is not equal to anything, not even itself, so `number === NaN` can never help; `Number.isFinite` answers the question directly and also rejects `Infinity`. The message repeats the offending text in quotes, so the person reading it can see exactly what arrived.

**Dry run:** the call `toNumberOrThrow('12px')`.

| Step | Line | `text` | `number` | What happens |
|---|---|---|---|---|
| 1 | the call starts | `'12px'` | (not yet set) | |
| 2 | `const number = Number(text);` | `'12px'` | `NaN` | the conversion fails silently |
| 3 | `!Number.isFinite(number)` | `'12px'` | `NaN` | `isFinite(NaN)` is false, so the test is true |
| 4 | `throw new TypeError('"12px" is not a number')` | `'12px'` | `NaN` | the function ends |

**Time complexity:** O(n), where n is the length of the text (the conversion reads it).

**Space complexity:** O(1) auxiliary apart from the message string.

**Edge cases:** `'-7'` and `'3.5'` convert fine. `'Infinity'` converts to `Infinity`, which this function rejects. Blank text is deliberately left to Problem 25.

**Additional test:** `toNumberOrThrow('Infinity')` throws a `TypeError` (also asserted in the code above).

### Solution 17: Off by One at the End

```js
const assert = require('node:assert/strict');

function addAllScores(scores) {
  let total = 0;
  for (let index = 0; index < scores.length; index = index + 1) {
    total = total + scores[index];
  }
  return total;
}

assert.equal(addAllScores([10, 20, 30]), 60);
assert.equal(addAllScores([]), 0); // edge case: no passes at all
assert.equal(addAllScores([5]), 5);
assert.equal(Number.isNaN(addAllScores([1, 2])), false); // additional test: no stray NaN
console.log('Solution 17: all tests passed');
```

**Approach:** An array of `length` items has positions `0` to `length - 1`. The buggy condition `index <= scores.length` allows one more pass, and `scores[length]` is `undefined`. Adding `undefined` to a number gives `NaN`, with no error to point at the cause. Changing `<=` to `<` stops the loop after the last real position. The symptom (`NaN`) appeared at the end of the run, but the cause was the loop condition; tracing the *last* pass shows it.

**Dry run:** the call `addAllScores([10, 20])` with the fixed code. The note in the last row shows what the buggy condition would do.

| Step | `index` | `index < scores.length` | `scores[index]` | `total` after |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | 0 | `0 < 2` true | 10 | 10 |
| 2 | 1 | `1 < 2` true | 20 | 30 |
| 3 | 2 | `2 < 2` false: the loop ends | | 30 |
| (bug) | 2 | `2 <= 2` true | `undefined` | `30 + undefined` is `NaN` |

**Time complexity:** O(n), where n is the number of scores: one pass.

**Space complexity:** O(1) auxiliary. One accumulator and one counter.

**Edge cases:** An empty array makes the condition false at once and returns 0. A one-item array runs once.

**Additional test:** `addAllScores([1, 2])` is not `NaN` (also asserted in the code above).

### Solution 18: The Box That Vanished

```js
const assert = require('node:assert/strict');

function averageScore(scores) {
  let total = 0;
  for (const score of scores) {
    total = total + score;
  }
  return total / scores.length;
}

assert.equal(averageScore([2, 4, 6]), 4);
assert.equal(averageScore([5]), 5); // edge case: one score
assert.equal(averageScore([0, 10]), 5);
assert.equal(averageScore([-3, 3]), 0); // additional test: negatives cancel
console.log('Solution 18: all tests passed');
```

**Approach:** A box made with `let` or `const` belongs to the **block**, the curly braces, where it is declared. Declared inside the loop body, `total` is created from scratch on every pass (and reset to 0 each time) and disappears at the closing brace, so the `return` line finds no box of that name: `ReferenceError`. Declaring `let total = 0;` once above the loop gives a box that lives for the whole function and keeps its value between passes.

**Dry run:** the call `averageScore([2, 4, 6])`.

| Step | `score` | `total` after | Note |
|---|---|---|---|
| before the loop | | 0 | the box exists for the whole function |
| 1 | 2 | 2 | `0 + 2` |
| 2 | 4 | 6 | `2 + 4` |
| 3 | 6 | 12 | `6 + 6` |
| return | | 12 | `12 / 3` is handed back: 4 |

**Time complexity:** O(n), where n is the number of scores.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The constraints promise a non-empty array; an empty array would give `0 / 0`, which is `NaN` (Worked Example 1 shows how to guard that).

**Additional test:** `averageScore([-3, 3])` returns `0` (also asserted in the code above).

### Solution 19: Send Warnings to stderr

```js
const assert = require('node:assert/strict');

function checkTemperature(celsius) {
  if (celsius > 100) {
    console.error(`warning: ${celsius} is above boiling`);
  }
  return celsius;
}

// Testing helper (treat it as a black box for now): runs fn and returns the lines
// that were sent to the chosen console method ('log' or 'error').
function captureConsole(method, fn) {
  const lines = [];
  const original = console[method];
  console[method] = (...args) => lines.push(args.join(' '));
  try {
    fn();
  } finally {
    console[method] = original;
  }
  return lines;
}

let result;
let errorLines;
const logLines = captureConsole('log', () => {
  errorLines = captureConsole('error', () => {
    result = checkTemperature(120);
  });
});
assert.equal(result, 120);
assert.deepEqual(errorLines, ['warning: 120 is above boiling']);
assert.deepEqual(logLines, []); // nothing reaches standard output

assert.deepEqual(captureConsole('error', () => checkTemperature(100)), []); // edge case: exactly 100
assert.equal(checkTemperature(50), 50); // additional test: a normal value prints nothing
console.log('Solution 19: all tests passed');
```

**Approach:** The function returns the value in every case, so callers always get their result. Only the unusual case adds a diagnostic, and it goes to `console.error`, the channel meant for problems. A tool that reads the program's results sees only the standard output, so the warning never pollutes them. The testing helper replaces `console.log` or `console.error` for a moment to collect what was sent, then restores it in `finally` so that a failure inside cannot leave the console broken.

**Dry run:** the call `checkTemperature(120)`.

| Step | Line | `celsius` | What happens |
|---|---|---|---|
| 1 | the call starts | 120 | |
| 2 | `if (celsius > 100)` | 120 | true |
| 3 | `console.error(...)` | 120 | one line goes to the error channel: `warning: 120 is above boiling` |
| 4 | `return celsius;` | 120 | hands back 120 |

**Time complexity:** O(1). One comparison and at most one print.

**Space complexity:** O(1) auxiliary (the testing helper keeps a small array, which is not part of the solution).

**Edge cases:** Exactly 100 is not above boiling, so there is no warning. Negative temperatures pass through unchanged.

**Additional test:** `checkTemperature(50)` returns `50` and prints nothing (also asserted in the code above).

### Solution 20: Label Your Logs

```js
const assert = require('node:assert/strict');

function describeValue(label, value) {
  return `${label} = ${JSON.stringify(value)} (${typeof value})`;
}

assert.equal(describeValue('count', 5), 'count = 5 (number)');
assert.equal(describeValue('count', '5'), 'count = "5" (string)');
assert.equal(describeValue('missing', undefined), 'missing = undefined (undefined)'); // edge case
assert.equal(describeValue('list', [1, 2]), 'list = [1,2] (object)');
assert.equal(describeValue('flag', null), 'flag = null (object)'); // additional test: null reports as an object
console.log('Solution 20: all tests passed');
```

**Approach:** Three facts make a useful breadcrumb: which variable (`label`), what it holds (`JSON.stringify(value)`), and what kind it is (`typeof value`). `JSON.stringify` keeps the quotes on strings, which separates `'5'` from `5` at a glance. For `undefined` it returns `undefined` (not text), and the template literal prints that as the word `undefined`, so no special case is needed. `typeof null` is `'object'`, an old JavaScript quirk, so the line for `null` reads `(object)`.

**Dry run:** the call `describeValue('count', '5')`.

| Step | Placeholder | Value |
|---|---|---|
| 1 | `${label}` | `count` |
| 2 | `${JSON.stringify(value)}` | `"5"` (the quotes are part of the JSON text) |
| 3 | `${typeof value}` | `string` |
| 4 | the finished template | `count = "5" (string)` |

**Time complexity:** O(n), where n is the size of the value being written as JSON (O(1) for simple values).

**Space complexity:** O(n) for the resulting string.

**Edge cases:** `undefined` prints as the word `undefined`; `null` reports `object`; arrays also report `object`.

**Additional test:** `describeValue('flag', null)` returns `'flag = null (object)'` (also asserted in the code above).

### Solution 21: Who Crashed?

```js
const assert = require('node:assert/strict');

function topFunctionName(stackText) {
  const lines = stackText.split('\n');
  for (let index = 1; index < lines.length; index = index + 1) {
    const trimmed = lines[index].trim();
    if (trimmed.startsWith('at ')) {
      const frame = trimmed.slice(3);
      const open = frame.indexOf(' (');
      if (open === -1) {
        return '<anonymous>';
      }
      return frame.slice(0, open);
    }
  }
  return '';
}

const trace = 'TypeError: x\n    at countItems (/app/receipt.js:2:17)\n    at buildReceipt (/app/receipt.js:6:17)';
assert.equal(topFunctionName(trace), 'countItems');
assert.equal(topFunctionName('Error: boom\n    at /app/run.js:9:1'), '<anonymous>');
assert.equal(topFunctionName('Error: boom'), ''); // edge case: a headline and no frames
assert.equal(topFunctionName('Error: x\n    at Object.<anonymous> (/app/main.js:10:13)'), 'Object.<anonymous>'); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** Line 0 is the headline, so the search starts at line 1. The first line that begins with `at ` (after trimming the indentation) is the first frame. A named frame looks like `name (location)`, so the name ends where the first `' ('` starts; an unnamed frame has no such pair and is just a location. Returning from inside the loop at the first frame is correct, because the first frame is the only one the question asks about.

**Dry run:** the first example.

| Step | `index` | `trimmed` | What happens |
|---|---|---|---|
| 1 | 1 | `'at countItems (/app/receipt.js:2:17)'` | it starts with `'at '` |
| 2 | 1 | | `frame` is `'countItems (/app/receipt.js:2:17)'` (the first 3 characters removed) |
| 3 | 1 | | `frame.indexOf(' (')` is 10, because `countItems` has 10 letters |
| 4 | 1 | | not `-1`, so `return frame.slice(0, 10)`: `'countItems'` |

**Time complexity:** O(n), where n is the length of `stackText`; the loop stops at the first frame, but `split` reads the whole text.

**Space complexity:** O(n) auxiliary for the array of lines.

**Edge cases:** No frames returns `''`. An unnamed frame returns `'<anonymous>'`. Names with dots, such as `Object.<anonymous>`, are returned whole.

**Additional test:** the `Object.<anonymous>` trace returns `'Object.<anonymous>'` (also asserted in the code above).

### Solution 22: First Line of My Code

```js
const assert = require('node:assert/strict');

function yourCodeLocation(stackText) {
  const lines = stackText.split('\n');
  for (let index = 1; index < lines.length; index = index + 1) {
    const trimmed = lines[index].trim();
    if (trimmed.startsWith('at ')) {
      const frame = trimmed.slice(3);
      const open = frame.indexOf(' (');
      const location = open === -1 ? frame : frame.slice(open + 2, frame.length - 1);
      if (!location.startsWith('node:')) {
        return location;
      }
    }
  }
  return '';
}

const trace = 'Error: ENOENT\n    at Object.openSync (node:fs:573:18)\n    at readNote (/app/notes.js:4:12)\n    at /app/main.js:9:1';
assert.equal(yourCodeLocation(trace), '/app/notes.js:4:12');
assert.equal(yourCodeLocation('Error: x\n    at node:internal/main:1:1'), ''); // edge case: only Node frames
assert.equal(yourCodeLocation('Error: x\n    at /app/main.js:9:1'), '/app/main.js:9:1'); // an unnamed frame
assert.equal(yourCodeLocation('Error: x'), ''); // additional test: no frames at all
console.log('Solution 22: all tests passed');
```

**Approach:** Each frame is turned into a `location`: for `name (location)` that is the text between `' ('` and the last character (the closing parenthesis); for a nameless frame it is the whole frame text. A location that starts with `node:` belongs to Node's own machinery, so the loop moves on; the first location that does not is the first line of your own code, and the function returns it at once. If the loop ends without finding one, the answer is `''`.

**Dry run:** the first example.

| Step | `trimmed` (shortened) | `location` | `startsWith('node:')`? | Result |
|---|---|---|---|---|
| 1 | `at Object.openSync (node:fs:573:18)` | `'node:fs:573:18'` | true | skip |
| 2 | `at readNote (/app/notes.js:4:12)` | `'/app/notes.js:4:12'` | false | `return` it |

(For step 1, `frame.indexOf(' (')` is 15, so the location is `frame.slice(17, frame.length - 1)`.)

**Time complexity:** O(n), where n is the length of `stackText`.

**Space complexity:** O(n) auxiliary for the array of lines.

**Edge cases:** Only Node frames, or no frames at all, give `''`. A frame without a name is its own location.

**Additional test:** `yourCodeLocation('Error: x')` returns `''` (also asserted in the code above).

### Solution 23: Always Close the Door

```js
const assert = require('node:assert/strict');

function useResource(resource, shouldFail) {
  resource.isOpen = true;
  try {
    resource.uses = resource.uses + 1;
    if (shouldFail) {
      throw new Error('work failed');
    }
    return 'done';
  } finally {
    resource.isOpen = false;
  }
}

const door = { isOpen: false, uses: 0 };
assert.equal(useResource(door, false), 'done');
assert.deepEqual(door, { isOpen: false, uses: 1 });
assert.throws(() => useResource(door, true), { name: 'Error', message: 'work failed' }); // the error still reaches the caller
assert.deepEqual(door, { isOpen: false, uses: 2 }); // edge case: closed even after the failure
assert.equal(door.isOpen, false); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** `finally` runs on every way out of the `try`: normal completion, a `return`, or a thrown error. Putting `resource.isOpen = false;` there guarantees the cleanup. There is no `catch`, so the error is not handled here: it continues up to the caller (as `assert.throws` shows), but only after the `finally` has run. A plain closing line placed after the `try` would never run when the work throws.

**Dry run:** the call `useResource(door, true)` with `door` starting as `{ isOpen: false, uses: 1 }`.

| Step | Line | `isOpen` | `uses` | What happens |
|---|---|---|---|---|
| 1 | `resource.isOpen = true;` | true | 1 | opened |
| 2 | `resource.uses = resource.uses + 1;` | true | 2 | the work counts a use |
| 3 | `throw new Error('work failed');` | true | 2 | the rest of `try` is skipped |
| 4 | `finally`: `resource.isOpen = false;` | false | 2 | cleanup runs before the error leaves |
| 5 | the error continues to the caller | false | 2 | `assert.throws` catches it |

**Time complexity:** O(1). A fixed number of assignments.

**Space complexity:** O(1) auxiliary.

**Edge cases:** On success the `return 'done'` is set aside while `finally` runs, then handed back. The resource is closed in both cases.

**Additional test:** after the failing call, `door.isOpen` is `false` (also asserted in the code above).

### Solution 24: Keep Going After a Failure

```js
const assert = require('node:assert/strict');

function parseOrThrow(text) {
  const number = Number(text);
  if (Number.isNaN(number)) {
    throw new TypeError(`"${text}" is not a number`);
  }
  return number;
}

function parseAllNumbers(texts) {
  const numbers = [];
  const rejected = [];
  for (const text of texts) {
    try {
      numbers.push(parseOrThrow(text));
    } catch (error) {
      rejected.push(text);
    }
  }
  return { numbers, rejected };
}

assert.deepEqual(parseAllNumbers(['4', 'x', '2.5', '9z']), { numbers: [4, 2.5], rejected: ['x', '9z'] });
assert.deepEqual(parseAllNumbers([]), { numbers: [], rejected: [] }); // edge case: nothing to do
assert.deepEqual(parseAllNumbers(['a', 'b']), { numbers: [], rejected: ['a', 'b'] }); // additional test: all bad
assert.deepEqual(parseAllNumbers(['-1', '1e2']), { numbers: [-1, 100], rejected: [] });
console.log('Solution 24: all tests passed');
```

**Approach:** The `try/catch` is inside the loop body, so each pass has its own safety net. When `parseOrThrow` throws for one text, only that pass is interrupted: the `catch` records the text and the loop moves to the next item. With one `try` around the whole loop, the first failure would abandon every remaining text. The `catch` is not empty: it does the deliberate job of remembering what was rejected.

**Dry run:** the call `parseAllNumbers(['4', 'x', '2.5'])`.

| Step | `text` | What happens | `numbers` | `rejected` |
|---|---|---|---|---|
| start | | both arrays created | `[]` | `[]` |
| 1 | `'4'` | `parseOrThrow` returns 4, pushed | `[4]` | `[]` |
| 2 | `'x'` | `parseOrThrow` throws; `catch` pushes `'x'` | `[4]` | `['x']` |
| 3 | `'2.5'` | returns 2.5, pushed | `[4, 2.5]` | `['x']` |
| return | | the object with both arrays | `[4, 2.5]` | `['x']` |

**Time complexity:** O(n) conversions, where n is the number of texts (each text is short).

**Space complexity:** O(n) for the two result arrays together.

**Edge cases:** An empty input gives two empty arrays. Every text bad gives an empty `numbers`. Texts such as `'1e2'` are valid numbers (100).

**Additional test:** `parseAllNumbers(['a', 'b'])` rejects both (also asserted in the code above).

### Solution 25: Blank Is Not Zero

```js
const assert = require('node:assert/strict');

function readAmount(text) {
  if (text.trim() === '') {
    throw new Error('amount is blank');
  }
  const number = Number(text);
  if (!Number.isFinite(number)) {
    throw new TypeError(`amount must be a number, but got "${text}"`);
  }
  return number;
}

assert.equal(readAmount('19.99'), 19.99);
assert.equal(readAmount('  5 '), 5);
assert.throws(() => readAmount('   '), { name: 'Error', message: 'amount is blank' });
assert.throws(() => readAmount(''), { message: 'amount is blank' }); // edge case: completely empty
assert.throws(() => readAmount('ten'), { name: 'TypeError', message: 'amount must be a number, but got "ten"' });
assert.equal(readAmount('0'), 0); // additional test: a typed zero is a real zero
console.log('Solution 25: all tests passed');
```

**Approach:** The order matters. `Number('')` and `Number('   ')` are both `0`, a perfectly good number, so the blank test must run **before** the conversion; afterwards there is no way to tell "typed 0" from "typed nothing". Once the text is known to have content, `Number` plus `Number.isFinite` catches text such as `'ten'`. Each failure has its own message so the caller can see which rule was broken.

**Dry run:** the call `readAmount('   ')`.

| Step | Line | `text` | What happens |
|---|---|---|---|
| 1 | the call starts | `'   '` | |
| 2 | `text.trim() === ''` | `'   '` | `trim()` gives `''`, so the test is true |
| 3 | `throw new Error('amount is blank');` | `'   '` | the function ends before any conversion |

**Time complexity:** O(n), where n is the length of the text.

**Space complexity:** O(n) auxiliary for the trimmed copy.

**Edge cases:** `'0'` is returned as 0, while `''` and `'   '` throw. Surrounding spaces are fine for numbers: `'  5 '` is 5.

**Additional test:** `readAmount('0')` returns `0` (also asserted in the code above).

### Solution 26: Whole Numbers Only

```js
const assert = require('node:assert/strict');

function parseStrictInteger(text) {
  const message = `not a whole number: "${text}"`;
  const firstDigit = text.startsWith('-') ? 1 : 0;
  if (firstDigit === text.length) {
    throw new Error(message); // nothing but a minus sign, or empty text
  }
  for (let index = firstDigit; index < text.length; index = index + 1) {
    const character = text[index];
    if (character < '0' || character > '9') {
      throw new Error(message);
    }
  }
  return Number(text);
}

assert.equal(parseStrictInteger('123'), 123);
assert.equal(parseStrictInteger('-45'), -45);
assert.equal(parseStrictInteger('007'), 7);
assert.throws(() => parseStrictInteger('12abc'), { name: 'Error', message: 'not a whole number: "12abc"' });
assert.throws(() => parseStrictInteger(''), { message: 'not a whole number: ""' }); // edge case: empty
assert.throws(() => parseStrictInteger('-'), { name: 'Error' }); // edge case: a lone minus
assert.throws(() => parseStrictInteger('3.5'), { name: 'Error' }); // additional test: a decimal point is not a digit
console.log('Solution 26: all tests passed');
```

**Approach:** The text must be an optional `-` and then **only** digits. `firstDigit` is where the digits should begin. If that position is already the end of the text, there are no digits (empty text or a lone minus). Each remaining character is compared with `'0'` and `'9'`; a single character below `'0'` or above `'9'` is not a digit. Only when every character passes is `Number(text)` safe to call. Unlike `parseInt`, which stops at the first bad character and ignores the rest, this refuses the whole text.

**Dry run:** the call `parseStrictInteger('12abc')`.

| Step | `index` | `character` | Test | Result |
|---|---|---|---|---|
| start | | | `firstDigit` is 0 (no minus), and `0 === 5` is false | continue |
| 1 | 0 | `'1'` | not below `'0'`, not above `'9'` | ok |
| 2 | 1 | `'2'` | same | ok |
| 3 | 2 | `'a'` | `'a' > '9'` is true | `throw new Error('not a whole number: "12abc"')` |

**Time complexity:** O(n), where n is the length of the text: one pass over the characters.

**Space complexity:** O(n) auxiliary for the message string (O(1) apart from that).

**Edge cases:** `''` and `'-'` have no digits and throw. A leading `+`, spaces, a decimal point and an exponent all fail the digit test. Leading zeros are allowed (`'007'` is 7).

**Additional test:** `parseStrictInteger('3.5')` throws (also asserted in the code above).

### Solution 27: Rethrow What You Cannot Handle

```js
const assert = require('node:assert/strict');

function findPrice(prices, item) {
  const price = prices[item];
  if (price === undefined) {
    throw new RangeError(`unknown item: ${item}`);
  }
  return price;
}

function priceOrZero(prices, item) {
  try {
    return findPrice(prices, item);
  } catch (error) {
    if (error.name === 'RangeError') {
      return 0;
    }
    throw error;
  }
}

assert.equal(priceOrZero({ apple: 3 }, 'apple'), 3);
assert.equal(priceOrZero({ apple: 3 }, 'pear'), 0);
assert.throws(() => priceOrZero(null, 'apple'), { name: 'TypeError' }); // the unexpected error escapes
assert.equal(priceOrZero({ apple: 0 }, 'apple'), 0); // edge case: a real price of 0
assert.equal(priceOrZero({}, 'anything'), 0); // additional test: an empty price list
console.log('Solution 27: all tests passed');
```

**Approach:** A `catch` block catches **everything**, so the first job inside it is to check which error arrived. A `RangeError` is the expected "unknown item" signal and becomes `0`. Every other error is a surprise, and hiding it would turn a real bug into a quiet `0`. `throw error;` passes the same error object on, unchanged, with its original stack trace. Deciding by `error.name` rather than message text keeps the function working if somebody rewords the message.

**Dry run:** the call `priceOrZero(null, 'apple')`.

| Step | What happens | Result |
|---|---|---|
| 1 | enter `try`, call `findPrice(null, 'apple')` | |
| 2 | `prices[item]` reads a property of `null`: Node throws a `TypeError` | `findPrice` ends |
| 3 | `catch (error)` receives the `TypeError` | |
| 4 | `error.name === 'RangeError'` is false | skip the block |
| 5 | `throw error;` | the same `TypeError` leaves `priceOrZero` |

**Time complexity:** O(1). One lookup and a few comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A genuine price of 0 is returned as 0 by the normal path. An empty price list makes every item unknown.

**Additional test:** `priceOrZero({}, 'anything')` returns `0` (also asserted in the code above).

### Solution 28: Report Every Problem

```js
const assert = require('node:assert/strict');

function looksLikeEmail(email) {
  if (typeof email !== 'string') {
    return false;
  }
  const at = email.indexOf('@');
  if (at < 1) {
    return false; // no @, or it is the first character
  }
  const domain = email.slice(at + 1);
  const dot = domain.indexOf('.');
  return dot > 0 && dot < domain.length - 1;
}

function validateSignup(form) {
  const problems = [];
  if (typeof form.username !== 'string' || form.username.trim().length < 3) {
    problems.push('username must have at least 3 characters');
  }
  if (!Number.isInteger(form.age) || form.age < 13 || form.age > 120) {
    problems.push('age must be a whole number from 13 to 120');
  }
  if (!looksLikeEmail(form.email)) {
    problems.push('email must look like name@site.com');
  }
  return problems;
}

assert.deepEqual(validateSignup({ username: 'maya', age: 30, email: 'maya@site.com' }), []);
assert.deepEqual(validateSignup({ username: 'al', age: 12, email: 'nope' }), [
  'username must have at least 3 characters',
  'age must be a whole number from 13 to 120',
  'email must look like name@site.com',
]);
assert.equal(validateSignup({}).length, 3); // edge case: every field missing
assert.deepEqual(validateSignup({ username: '  ab ', age: 20, email: 'a@b.co' }), ['username must have at least 3 characters']);
assert.equal(looksLikeEmail('maya@site.'), false); // additional test: the dot must not be last
assert.equal(looksLikeEmail('@site.com'), false);
console.log('Solution 28: all tests passed');
```

**Approach:** Instead of throwing at the first bad field, each rule that fails **adds a message** to the `problems` array, and the function returns the whole list at the end; an empty list means the form is fine. Each check puts the `typeof` test first, so a missing field is judged "bad" instead of crashing on `undefined.trim()` (the `||` stops at the first true part). The email rule lives in a small helper, so the main function stays a flat list of rules.

**Dry run:** the call `validateSignup({ username: 'al', age: 12, email: 'nope' })`.

| Step | Rule | Value | Passes? | `problems` afterwards |
|---|---|---|---|---|
| start | | | | `[]` |
| 1 | username length (after trim) at least 3 | `'al'` has 2 | no | `['username must have at least 3 characters']` |
| 2 | age is a whole number from 13 to 120 | 12 | no (`12 < 13`) | two messages |
| 3 | `looksLikeEmail('nope')`: `indexOf('@')` is -1, and `-1 < 1` | `'nope'` | no | three messages |
| return | | | | the three messages in order |

**Time complexity:** O(n), where n is the length of the strings (trim and the email scan); the number of rules is fixed.

**Space complexity:** O(1) auxiliary apart from the returned array (at most 3 short strings).

**Edge cases:** An empty form fails all three rules. A username of spaces counts as too short. `'maya@site.'` fails because the dot is the last character.

**Additional test:** `looksLikeEmail('maya@site.')` is `false` (also asserted in the code above).

### Solution 29: Guard the Chain

```js
const assert = require('node:assert/strict');

function cityOf(user) {
  return user?.address?.city ?? 'unknown';
}

assert.equal(cityOf({ address: { city: 'Lima' } }), 'Lima');
assert.equal(cityOf({ address: {} }), 'unknown');
assert.equal(cityOf({}), 'unknown');
assert.equal(cityOf(null), 'unknown'); // edge case: no user at all
assert.equal(cityOf(undefined), 'unknown');
assert.equal(cityOf({ address: { city: '' } }), ''); // additional test: empty text is still a value
console.log('Solution 29: all tests passed');
```

**Approach:** `user?.address` means "if `user` is `null` or `undefined`, stop and give `undefined`; otherwise read `address`". Each `?.` protects the dot that follows it, so a missing step ends the chain quietly instead of raising a `TypeError`. The final `?? 'unknown'` replaces `undefined` and `null` with the fallback. It leaves `''` and `0` alone, which `||` would not: `'' || 'unknown'` is `'unknown'`.

**Dry run:** the call `cityOf({ address: {} })`.

| Step | Expression | Value |
|---|---|---|
| 1 | `user` | `{ address: {} }` |
| 2 | `user?.address` | `{}` (it exists, so the chain goes on) |
| 3 | `user?.address?.city` | `undefined` (the object has no `city`) |
| 4 | `undefined ?? 'unknown'` | `'unknown'` |

**Time complexity:** O(1). A few property reads.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `null` and `undefined` users are covered by the first `?.`. An empty-text city is returned as it is.

**Additional test:** `cityOf({ address: { city: '' } })` returns `''` (also asserted in the code above).

### Solution 30: Wrap With Context

```js
const assert = require('node:assert/strict');

function loadSettings(text) {
  try {
    return JSON.parse(text);
  } catch (error) {
    throw new Error('settings are damaged', { cause: error });
  }
}

assert.deepEqual(loadSettings('{"theme": "dark"}'), { theme: 'dark' });
assert.throws(() => loadSettings('{ broken'), { name: 'Error', message: 'settings are damaged' });

let caught;
try {
  loadSettings('');
} catch (error) {
  caught = error;
}
assert.equal(caught.message, 'settings are damaged'); // edge case: empty text is damaged too
assert.equal(caught.cause.name, 'SyntaxError'); // additional test: the original error is kept as the cause
console.log('Solution 30: all tests passed');
```

**Approach:** The `catch` translates a technical failure (`SyntaxError`) into one in the program's own words (`settings are damaged`), and the second argument `{ cause: error }` attaches the original so nothing is lost. A developer can read `error.cause` (or see it in the printed stack trace), while the user-facing message stays friendly. Throwing inside `catch` is allowed: the new error leaves the function exactly as any other thrown error would.

**Dry run:** the call `loadSettings('{ broken')`.

| Step | What happens | Result |
|---|---|---|
| 1 | enter `try`; `JSON.parse('{ broken')` throws a `SyntaxError` | the `return` is skipped |
| 2 | `catch (error)`: `error` holds the `SyntaxError` | |
| 3 | `new Error('settings are damaged', { cause: error })` builds the wrapper | `wrapper.cause` is the `SyntaxError` |
| 4 | `throw` it | `loadSettings` ends with the wrapper |

**Time complexity:** O(n), where n is the length of the text.

**Space complexity:** O(n) auxiliary for the parsed value on success, or O(1) on failure (one error object keeps a reference to the other).

**Edge cases:** Empty text is damaged settings. Valid JSON that is not an object (`'42'`) simply parses and is returned.

**Additional test:** `caught.cause.name` is `'SyntaxError'` (also asserted in the code above).

### Solution 31: Follow the Calls

```js
const assert = require('node:assert/strict');

function callChain(stackText) {
  const names = [];
  const lines = stackText.split('\n');
  for (let index = 1; index < lines.length; index = index + 1) {
    const trimmed = lines[index].trim();
    if (trimmed.startsWith('at ')) {
      const frame = trimmed.slice(3);
      const open = frame.indexOf(' (');
      if (open !== -1) {
        const name = frame.slice(0, open);
        const location = frame.slice(open + 2, frame.length - 1);
        if (!location.startsWith('node:')) {
          names.push(name);
        }
      }
    }
  }
  return names;
}

const trace = [
  'TypeError: x',
  '    at countItems (/app/r.js:2:17)',
  '    at buildReceipt (/app/r.js:6:17)',
  '    at Object.<anonymous> (/app/r.js:10:13)',
  '    at Module._compile (node:internal/modules/cjs/loader:1554:14)',
].join('\n');
assert.deepEqual(callChain(trace), ['countItems', 'buildReceipt', 'Object.<anonymous>']);
assert.deepEqual(callChain('Error: x\n    at /app/main.js:1:1'), []); // unnamed frame only
assert.deepEqual(callChain('Error: x'), []); // edge case: no frames
assert.deepEqual(callChain('Error: x\n    at a (/p.js:1:1)\n    at /p.js:2:2\n    at b (/p.js:3:3)'), ['a', 'b']); // additional test
console.log('Solution 31: all tests passed');
```

**Approach:** Each frame is split into a name and a location, exactly as in Problems 21 and 22. A frame without `' ('` has no name and is skipped. A named frame is kept only when its location does not start with `node:`. Because the frames are visited from top to bottom and pushed in that order, the result is innermost first, which reads as "who was running, who called it, who called that".

**Dry run:** the sample trace (shortened).

| Step | Frame | `name` | `location` | Kept? | `names` afterwards |
|---|---|---|---|---|---|
| 1 | `at countItems (/app/r.js:2:17)` | `countItems` | `/app/r.js:2:17` | yes | `['countItems']` |
| 2 | `at buildReceipt (/app/r.js:6:17)` | `buildReceipt` | `/app/r.js:6:17` | yes | two names |
| 3 | `at Object.<anonymous> (/app/r.js:10:13)` | `Object.<anonymous>` | `/app/r.js:10:13` | yes | three names |
| 4 | `at Module._compile (node:internal/modules/cjs/loader:1554:14)` | `Module._compile` | `node:internal/modules/cjs/loader:1554:14` | no (starts with `node:`) | unchanged |

**Time complexity:** O(n), where n is the length of `stackText`.

**Space complexity:** O(n) auxiliary: the array of lines plus the result.

**Edge cases:** Unnamed frames and Node frames are skipped. A trace with no frames gives `[]`.

**Additional test:** a mix of named and unnamed frames gives `['a', 'b']` (also asserted in the code above).

### Solution 32: Time Must Be Real

```js
const assert = require('node:assert/strict');

function isDigit(character) {
  return character >= '0' && character <= '9';
}

function parseClockTime(text) {
  const hasShape =
    text.length === 5 && isDigit(text[0]) && isDigit(text[1]) && text[2] === ':' && isDigit(text[3]) && isDigit(text[4]);
  if (!hasShape) {
    throw new Error(`time must look like HH:MM, but got "${text}"`);
  }
  const hours = Number(text.slice(0, 2));
  const minutes = Number(text.slice(3, 5));
  if (hours > 23) {
    throw new RangeError(`hour must be between 0 and 23, but got ${hours}`);
  }
  if (minutes > 59) {
    throw new RangeError(`minutes must be between 0 and 59, but got ${minutes}`);
  }
  return hours * 60 + minutes;
}

assert.equal(parseClockTime('07:45'), 465);
assert.equal(parseClockTime('00:00'), 0); // edge case: midnight
assert.equal(parseClockTime('23:59'), 1439); // edge case: the last minute of the day
assert.throws(() => parseClockTime('24:00'), { name: 'RangeError', message: 'hour must be between 0 and 23, but got 24' });
assert.throws(() => parseClockTime('12:75'), { name: 'RangeError', message: 'minutes must be between 0 and 59, but got 75' });
assert.throws(() => parseClockTime('7:45'), { name: 'Error', message: 'time must look like HH:MM, but got "7:45"' });
assert.throws(() => parseClockTime('ab:cd'), { name: 'Error' }); // additional test: letters are not digits
console.log('Solution 32: all tests passed');
```

**Approach:** Validation happens in stages, because each stage depends on the one before. Stage one proves the *shape*: five characters, digits in positions 0, 1, 3 and 4, a colon in position 2. Only then does it make sense to read numbers, so stage two converts both parts (they cannot be `NaN` now). Stages three and four check the ranges: these are `RangeError`, because the values are the right kind (numbers) but outside what a clock allows. The lower bound needs no check, since digits cannot make a negative number.

**Dry run:** the call `parseClockTime('12:75')`.

| Step | What happens | Value |
|---|---|---|
| 1 | shape: length 5; `'1'`, `'2'` digits; `text[2]` is `':'`; `'7'`, `'5'` digits | `hasShape` is true |
| 2 | `hours = Number('12')` | 12 |
| 3 | `minutes = Number('75')` | 75 |
| 4 | `hours > 23`? `12 > 23` | false, continue |
| 5 | `minutes > 59`? `75 > 59` | true: `throw new RangeError('minutes must be between 0 and 59, but got 75')` |

**Time complexity:** O(1). The text has a fixed length of five once the first test passes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `'00:00'` is 0 and `'23:59'` is 1439. Text of any other length fails the shape test.

**Additional test:** `parseClockTime('ab:cd')` throws an `Error` (also asserted in the code above).

### Solution 33: Check Every Element

```js
const assert = require('node:assert/strict');

function totalOfNumbers(values) {
  if (!Array.isArray(values)) {
    throw new TypeError('values must be an array');
  }
  let total = 0;
  for (let index = 0; index < values.length; index = index + 1) {
    if (!Number.isFinite(values[index])) {
      throw new TypeError(`item at position ${index} is not a number`);
    }
    total = total + values[index];
  }
  return total;
}

assert.equal(totalOfNumbers([1, 2, 3]), 6);
assert.equal(totalOfNumbers([]), 0); // edge case: empty array
assert.throws(() => totalOfNumbers([1, 'x', 3]), { name: 'TypeError', message: 'item at position 1 is not a number' });
assert.throws(() => totalOfNumbers('abc'), { name: 'TypeError', message: 'values must be an array' });
assert.throws(() => totalOfNumbers([NaN]), { message: 'item at position 0 is not a number' }); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** Two layers of checking: first the container (`Array.isArray`, because a string such as `'abc'` also has a `length` and would otherwise sneak through), then each item. The loop uses an `index` instead of `for...of` so the error message can say *where* the bad item is. Checking each item right before adding it means a bad item is reported before it can poison the total with `NaN`.

#### Improved approach: validate first, then add

```js
const assert = require('node:assert/strict');

function totalOfNumbersTwoPass(values) {
  if (!Array.isArray(values)) {
    throw new TypeError('values must be an array');
  }
  for (let index = 0; index < values.length; index = index + 1) {
    if (!Number.isFinite(values[index])) {
      throw new TypeError(`item at position ${index} is not a number`);
    }
  }
  let total = 0;
  for (const value of values) {
    total = total + value;
  }
  return total;
}

assert.equal(totalOfNumbersTwoPass([1, 2, 3]), 6);
assert.throws(() => totalOfNumbersTwoPass([1, 'x']), { message: 'item at position 1 is not a number' });
assert.equal(totalOfNumbersTwoPass([]), 0);
console.log('Solution 33 (two passes): all tests passed');
```

**Trade-offs:** Both versions are O(n) time and O(1) auxiliary space. The two-pass version separates "is the input sound?" from "do the work", which reads clearly when the work is long or expensive (nothing is computed for bad input). The single-pass version is shorter and touches each item once. For a plain sum either is fine.

**Dry run:** the call `totalOfNumbers([1, 'x', 3])`.

| Step | `index` | `values[index]` | `Number.isFinite`? | `total` |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | 0 | 1 | true | 1 |
| 2 | 1 | `'x'` | false: `throw new TypeError('item at position 1 is not a number')` | 1 |

**Time complexity:** O(n), where n is the length of the array (stops early at a bad item).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns 0. `NaN` and `Infinity` are refused, and the reported position is the **first** bad one.

**Additional test:** `totalOfNumbers([NaN])` throws with the message `item at position 0 is not a number` (also asserted in the code above).

### Solution 34: Failure as a Value

```js
const assert = require('node:assert/strict');

function partToNumber(part) {
  const trimmed = part.trim();
  if (trimmed === '') {
    return NaN; // empty text would otherwise convert to 0
  }
  return Number(trimmed);
}

function readCoordinate(text) {
  const parts = text.split(',');
  if (parts.length !== 2) {
    return { ok: false, reason: 'expected two numbers separated by a comma' };
  }
  const x = partToNumber(parts[0]);
  if (!Number.isFinite(x)) {
    return { ok: false, reason: `"${parts[0].trim()}" is not a number` };
  }
  const y = partToNumber(parts[1]);
  if (!Number.isFinite(y)) {
    return { ok: false, reason: `"${parts[1].trim()}" is not a number` };
  }
  return { ok: true, x, y };
}

assert.deepEqual(readCoordinate(' 2.5 , -1 '), { ok: true, x: 2.5, y: -1 });
assert.deepEqual(readCoordinate('3,x'), { ok: false, reason: '"x" is not a number' });
assert.deepEqual(readCoordinate('1,2,3'), { ok: false, reason: 'expected two numbers separated by a comma' });
assert.deepEqual(readCoordinate(',5'), { ok: false, reason: '"" is not a number' }); // edge case: empty is not 0
assert.deepEqual(readCoordinate('7'), { ok: false, reason: 'expected two numbers separated by a comma' }); // additional test
console.log('Solution 34: all tests passed');
```

**Approach:** The function returns one of two shapes, and the `ok` flag tells the caller which. Every failure is a plain `return`, so nothing is thrown and the caller can write `if (!result.ok) console.log(result.reason)`. This style suits **expected** failures (user typing); throwing suits failures the caller is not expected to handle. The helper turns an empty part into `NaN` on purpose, so that the blank text is rejected instead of silently becoming `0`.

**Dry run:** the call `readCoordinate('3,x')`.

| Step | What happens | Value |
|---|---|---|
| 1 | `'3,x'.split(',')` | `['3', 'x']` |
| 2 | `parts.length !== 2`? | false, continue |
| 3 | `x = partToNumber('3')` | 3 |
| 4 | `Number.isFinite(3)` | true, continue |
| 5 | `y = partToNumber('x')`: `Number('x')` | `NaN` |
| 6 | `!Number.isFinite(NaN)` is true | `return { ok: false, reason: '"x" is not a number' }` |

**Time complexity:** O(n), where n is the length of the text.

**Space complexity:** O(n) auxiliary for the split pieces.

**Edge cases:** A single value (`'7'`) and too many values both fail the shape test. Empty parts are rejected, and surrounding spaces are fine.

**Additional test:** `readCoordinate('7')` reports the wrong shape (also asserted in the code above).

### Solution 35: What Does finally Return?

```js
const assert = require('node:assert/strict');

function readThenBump(counter) {
  try {
    return counter.value;
  } finally {
    counter.value = counter.value + 10;
  }
}

function overrideInFinally() {
  try {
    return 'from try';
  } finally {
    return 'from finally';
  }
}

function predictFinallyResults() {
  return { returned: 0, valueAfterwards: 10, overridden: 'from finally' };
}

const counter = { value: 0 };
const returned = readThenBump(counter);
assert.deepEqual(predictFinallyResults(), { returned, valueAfterwards: counter.value, overridden: overrideInFinally() });
assert.equal(returned, 0); // the value was chosen before finally ran
assert.equal(counter.value, 10); // finally still changed the box afterwards
assert.equal(overrideInFinally(), 'from finally'); // additional test: a return in finally wins
console.log('Solution 35: all tests passed');
```

**Approach:** When a function reaches `return counter.value;`, JavaScript works out the value (0) and **sets it aside**. Then `finally` runs, and it may change boxes, but it cannot change the value already set aside, so the caller receives 0 even though `counter.value` is 10 by then. A `return` inside `finally` is different: it replaces the set-aside value, so `overrideInFinally` hands back `'from finally'`. Programmers avoid that second pattern, because it can also swallow a thrown error; use `finally` for cleanup only.

**Dry run:** the call `readThenBump({ value: 0 })`.

| Step | Line | `counter.value` | Set aside for the caller |
|---|---|---|---|
| 1 | the call starts | 0 | |
| 2 | `return counter.value;` works out 0 | 0 | 0 |
| 3 | `finally`: `counter.value = counter.value + 10;` | 10 | 0 |
| 4 | the function ends and hands over the set-aside value | 10 | the caller receives 0 |

**Time complexity:** O(1). A fixed number of steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If `finally` itself contained a `return` (as in `overrideInFinally`), that value would win.

**Additional test:** `overrideInFinally()` returns `'from finally'` (also asserted in the code above).

### Solution 36: Spot the Disagreement

```js
const assert = require('node:assert/strict');

function isLeapYearOld(year) {
  return year % 4 === 0;
}

function isLeapYearNew(year) {
  return (year % 4 === 0 && year % 100 !== 0) || year % 400 === 0;
}

function firstDisagreement(startYear, endYear) {
  for (let year = startYear; year <= endYear; year = year + 1) {
    if (isLeapYearOld(year) !== isLeapYearNew(year)) {
      return year;
    }
  }
  return -1;
}

assert.equal(firstDisagreement(1890, 1910), 1900);
assert.equal(firstDisagreement(1990, 2010), -1);
assert.equal(firstDisagreement(2090, 2110), 2100);
assert.equal(firstDisagreement(2000, 2000), -1); // edge case: a one-year range, and 2000 is a leap year in both
assert.equal(firstDisagreement(1901, 1903), -1); // additional test: ordinary years agree
console.log('Solution 36: all tests passed');
```

**Approach:** Checking one input at a time and comparing two implementations is a quick way to find a bug without knowing where it is. The loop visits each year, and the first year with different answers is returned at once, because the question asks for the first. That year is then a small, concrete case to work out by hand: 1900 is divisible by 100 but not by 400, so it was not a leap year, which proves the old rule is the faulty one.

**Dry run:** the call `firstDisagreement(1896, 1900)`.

| Step | `year` | `isLeapYearOld` | `isLeapYearNew` | Same? |
|---|---|---|---|---|
| 1 | 1896 | true | true | yes |
| 2 | 1897 | false | false | yes |
| 3 | 1898 | false | false | yes |
| 4 | 1899 | false | false | yes |
| 5 | 1900 | true | false | **no**: `return 1900` |

**Time complexity:** O(n), where n is the number of years in the range (each check is O(1)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single-year range works. If the two versions agree throughout, the loop ends and `-1` is returned.

**Additional test:** `firstDisagreement(1901, 1903)` returns `-1` (also asserted in the code above).

### Solution 37: Shortest Failing Prefix

```js
const assert = require('node:assert/strict');

function riskyTotal(numbers) {
  let total = 0;
  for (const number of numbers) {
    total = total + number;
    if (total < 0) {
      throw new RangeError('total went negative');
    }
  }
  return total;
}

function shortestFailingPrefix(numbers) {
  for (let count = 1; count <= numbers.length; count = count + 1) {
    try {
      riskyTotal(numbers.slice(0, count));
    } catch (error) {
      return count;
    }
  }
  return -1;
}

assert.equal(shortestFailingPrefix([5, -2, -4, 10]), 3);
assert.equal(shortestFailingPrefix([1, 2, 3]), -1);
assert.equal(shortestFailingPrefix([-1]), 1);
assert.equal(shortestFailingPrefix([]), -1); // edge case: nothing to try
assert.equal(shortestFailingPrefix([4, -5, 6]), 2); // additional test: the failure is at the second item
console.log('Solution 37: all tests passed');
```

**Approach:** Trying prefixes from the shortest upwards guarantees that the first failure found is the shortest. Each attempt runs `riskyTotal` inside its own `try/catch`, so a throw simply means "this prefix fails" and the loop can return the length. A prefix that does not throw is silently accepted and the loop tries a longer one. The result tells you that items after position `count` are irrelevant to this particular crash, which is the whole point of shrinking.

**Dry run:** the call `shortestFailingPrefix([5, -2, -4, 10])`.

| Step | `count` | Prefix | Running totals inside `riskyTotal` | Result |
|---|---|---|---|---|
| 1 | 1 | `[5]` | 5 | no throw, try a longer prefix |
| 2 | 2 | `[5, -2]` | 5, 3 | no throw |
| 3 | 3 | `[5, -2, -4]` | 5, 3, -1 | throws `RangeError`; `catch` returns 3 |

**Time complexity:** O(n²) in the worst case, where n is the length of the array: n prefixes, each processed from scratch with up to n items.

**Space complexity:** O(n) auxiliary for the copied prefix (`slice`).

**Edge cases:** An empty array returns `-1`. A failure at the very first item returns 1.

**Additional test:** `shortestFailingPrefix([4, -5, 6])` returns `2` (also asserted in the code above).

### Solution 38: Conditional Breakpoint

```js
const assert = require('node:assert/strict');

function firstIndexOverLimit(values, limit) {
  let total = 0;
  for (let index = 0; index < values.length; index = index + 1) {
    total = total + values[index];
    // In a debugger session this is where you would write: if (total > limit) { debugger; }
    if (total > limit) {
      return index;
    }
  }
  return -1;
}

assert.equal(firstIndexOverLimit([3, 4, 5, 6], 10), 2);
assert.equal(firstIndexOverLimit([5, 5], 10), -1);
assert.equal(firstIndexOverLimit([5, -3, 9], 8), 2);
assert.equal(firstIndexOverLimit([20], 10), 0); // edge case: the very first value is enough
assert.equal(firstIndexOverLimit([], 0), -1); // additional test: no values
console.log('Solution 38: all tests passed');
```

**Approach:** After adding each value, the running total describes "the state of the program at this step". Testing it against the limit and returning the **index** at the first moment it is true gives the exact step where the situation changes, the same step at which a conditional breakpoint would stop the debugger. From there you can inspect that single iteration (its `index`, its `values[index]` and the previous total) instead of reading hundreds of passes.

**Dry run:** the call `firstIndexOverLimit([3, 4, 5, 6], 10)`.

| Step | `index` | `values[index]` | `total` after adding | `total > 10`? |
|---|---|---|---|---|
| start | | | 0 | |
| 1 | 0 | 3 | 3 | no |
| 2 | 1 | 4 | 7 | no |
| 3 | 2 | 5 | 12 | **yes**: `return 2` |

**Time complexity:** O(n), where n is the number of values (stops early when the limit is passed).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A total exactly equal to the limit does not count. Negative values can lower the total again, so only the *first* crossing is reported. An empty array returns `-1`.

**Additional test:** `firstIndexOverLimit([], 0)` returns `-1` (also asserted in the code above).

### Solution 39: The map and parseInt Trap

```js
const assert = require('node:assert/strict');

function parseDigits(texts) {
  return texts.map((text) => parseInt(text, 10));
}

assert.deepEqual(parseDigits(['1', '2', '3']), [1, 2, 3]);
assert.deepEqual(parseDigits(['7']), [7]);
assert.deepEqual(parseDigits([]), []); // edge case: empty input
assert.deepEqual(parseDigits(['10', '20']), [10, 20]);
assert.deepEqual(['1', '2', '3'].map(parseInt), [1, NaN, NaN]); // additional test: the bug this fixes
console.log('Solution 39: all tests passed');
```

**Approach:** `texts.map(parseInt)` hands `parseInt` the item **and** the index, so the index becomes the base: base 0 (the default) for position 0, base 1 (invalid) for position 1, base 2 for position 2, and in base 2 the character `'3'` is not a digit. The wrapper `(text) => parseInt(text, 10)` receives all three arguments from `map` but passes on only the two that `parseInt` should see, with the base fixed at 10. Notice how a lucky one-item test would have passed: bugs that depend on position often hide in tiny inputs, which is why a test needs more than one item.

**Dry run:** `map` over `['1', '2', '3']`.

| Step | `text` | Index | Buggy call `parseInt(text, index)` | Fixed call `parseInt(text, 10)` |
|---|---|---|---|---|
| 1 | `'1'` | 0 | `parseInt('1', 0)` is 1 (base 0 means the default) | 1 |
| 2 | `'2'` | 1 | `parseInt('2', 1)` is `NaN` (base 1 does not exist) | 2 |
| 3 | `'3'` | 2 | `parseInt('3', 2)` is `NaN` (no digit 3 in base 2) | 3 |

**Time complexity:** O(n), where n is the number of texts (each text is short).

**Space complexity:** O(n) for the result array.

**Edge cases:** An empty array maps to an empty array. A leading zero such as `'08'` is read as the decimal 8 because the base is explicit.

**Additional test:** `['1', '2', '3'].map(parseInt)` really is `[1, NaN, NaN]` (also asserted in the code above).

### Solution 40: Write Your Own Assert

```js
const assert = require('node:assert/strict');

function assertEqual(actual, expected) {
  if (actual !== expected) {
    const error = new Error(`expected ${JSON.stringify(expected)} but got ${JSON.stringify(actual)}`);
    error.name = 'AssertionError';
    throw error;
  }
}

assert.equal(assertEqual(2 + 2, 4), undefined); // a passing check returns nothing
assert.throws(() => assertEqual('a', 'b'), { name: 'AssertionError', message: 'expected "b" but got "a"' });
assert.throws(() => assertEqual(undefined, 0), { name: 'AssertionError', message: 'expected 0 but got undefined' });
assert.throws(() => assertEqual(null, undefined), { message: 'expected undefined but got null' }); // edge case
assert.throws(() => assertEqual(1, '1'), { name: 'AssertionError' }); // additional test: strict, so no coercion
console.log('Solution 40: all tests passed');
```

**Approach:** An assertion is a guard clause with a standard message. When `actual !== expected`, the function builds an error that shows both values and sets its `name` so that callers (and Problem 43's test runner) can recognise a *failed check* as different from a *crash*. `JSON.stringify` keeps the quotes on strings and writes `null` for `null`; for `undefined` it returns `undefined`, which the template literal prints as the word. Strict `!==` means `1` and `'1'` differ, just like `assert.equal` in strict mode.

**Dry run:** the call `assertEqual('a', 'b')`.

| Step | Line | Value |
|---|---|---|
| 1 | `actual !== expected` | `'a' !== 'b'` is true: enter the block |
| 2 | `JSON.stringify(expected)` | `"b"` |
| 3 | `JSON.stringify(actual)` | `"a"` |
| 4 | the message | `expected "b" but got "a"` |
| 5 | `error.name = 'AssertionError'; throw error;` | the function ends with the named error |

**Time complexity:** O(1) for simple values.

**Space complexity:** O(1) auxiliary (one error object and one short message).

**Edge cases:** `null` and `undefined` are different (`null !== undefined`). `NaN` is excluded because `NaN !== NaN` would make every check on it fail.

**Additional test:** `assertEqual(1, '1')` throws, because `===` does not convert types (also asserted in the code above).

### Solution 41: Retry Until It Works

```js
const assert = require('node:assert/strict');

function retryTask(task, maxAttempts) {
  if (!Number.isInteger(maxAttempts) || maxAttempts < 1) {
    throw new RangeError('maxAttempts must be at least 1');
  }
  let lastError;
  for (let attempt = 1; attempt <= maxAttempts; attempt = attempt + 1) {
    try {
      return task();
    } catch (error) {
      lastError = error;
    }
  }
  throw lastError;
}

let flakyCalls = 0;
const flaky = () => {
  flakyCalls = flakyCalls + 1;
  if (flakyCalls < 3) {
    throw new Error(`attempt ${flakyCalls} failed`);
  }
  return 'ok';
};
assert.equal(retryTask(flaky, 5), 'ok');
assert.equal(flakyCalls, 3); // it stopped as soon as an attempt succeeded

let brokenCalls = 0;
const broken = () => {
  brokenCalls = brokenCalls + 1;
  throw new Error(`attempt ${brokenCalls} failed`);
};
assert.throws(() => retryTask(broken, 3), { message: 'attempt 3 failed' }); // the LAST error is thrown
assert.equal(brokenCalls, 3);

assert.throws(() => retryTask(flaky, 0), { name: 'RangeError', message: 'maxAttempts must be at least 1' }); // edge case
assert.equal(retryTask(() => 'first try', 1), 'first try'); // additional test: success on the first attempt
console.log('Solution 41: all tests passed');
```

**Approach:** The loop gives the task up to `maxAttempts` chances. `return task();` inside `try` leaves the whole function on the first success, so nothing runs afterwards. A throw lands in `catch`, which stores the error in `lastError` (declared **outside** the loop so that it survives between attempts) and lets the loop try again. If the loop ends, every attempt failed, so the most recent error is thrown, because it is the freshest evidence of what is wrong. Validating `maxAttempts` first avoids a loop that never runs and then throws `undefined`.

**Dry run:** the call `retryTask(flaky, 5)`, where `flaky` fails twice and then returns `'ok'`.

| Step | `attempt` | What `task()` does | `lastError` afterwards |
|---|---|---|---|
| start | | `maxAttempts` is valid | `undefined` |
| 1 | 1 | throws `Error('attempt 1 failed')`; `catch` stores it | attempt 1's error |
| 2 | 2 | throws `Error('attempt 2 failed')`; `catch` stores it | attempt 2's error |
| 3 | 3 | returns `'ok'`; `return` leaves the function | (not used) |

**Time complexity:** O(k) task calls, where k is at most `maxAttempts` (the cost of each call is the task's own).

**Space complexity:** O(1) auxiliary: one stored error.

**Edge cases:** `maxAttempts` of 1 means "no retry". Zero, negative and fractional values are refused before any call.

**Additional test:** `retryTask(() => 'first try', 1)` returns `'first try'` (also asserted in the code above).

### Solution 42: Shrink the Failing Input

```js
const assert = require('node:assert/strict');

function shrinkFailingInput(numbers, stillFails) {
  if (!stillFails(numbers)) {
    throw new Error('the input does not fail');
  }
  let current = numbers.slice(); // work on a copy
  let index = 0;
  while (index < current.length) {
    const without = current.slice(0, index).concat(current.slice(index + 1));
    if (stillFails(without)) {
      current = without; // the item was not needed: keep it removed, look at the same position again
    } else {
      index = index + 1; // the item is needed: move on
    }
  }
  return current;
}

const original = [4, 7, 9, -1, 3];
const needsSevenAndMinusOne = (list) => list.includes(7) && list.includes(-1);
assert.deepEqual(shrinkFailingInput(original, needsSevenAndMinusOne), [7, -1]);
assert.deepEqual(original, [4, 7, 9, -1, 3]); // the original is untouched
assert.deepEqual(shrinkFailingInput([-5, 2, 3], (list) => list.length > 0 && list[0] < 0), [-5]);
assert.deepEqual(shrinkFailingInput([1, 2, 3, 4], (list) => list.length >= 2), [3, 4]); // additional test
assert.throws(() => shrinkFailingInput([1, 2], () => false), { message: 'the input does not fail' }); // edge case
console.log('Solution 42: all tests passed');
```

**Approach:** This is how debugging tools minimise a failing input automatically. For each position, try the list **without** that item. If the bug still shows, the item was irrelevant: keep it removed and look at the same position again (a new item has slid into it). If the bug disappears, the item matters: keep it and move to the next position. When the loop ends, removing any single remaining item would hide the bug. `slice(0, index).concat(current.slice(index + 1))` builds the candidate without touching `current` or the original. The up-front check refuses an input that does not fail, which would otherwise be "shrunk" to nothing.

**Dry run:** the call with `[4, 7, 9, -1, 3]` and the test "contains 7 and -1".

| Step | `index` | Candidate without that item | `stillFails`? | `current` afterwards |
|---|---|---|---|---|
| 1 | 0 | `[7, 9, -1, 3]` | yes | `[7, 9, -1, 3]` |
| 2 | 0 | `[9, -1, 3]` | no (the 7 is gone) | unchanged, `index` becomes 1 |
| 3 | 1 | `[7, -1, 3]` | yes | `[7, -1, 3]` |
| 4 | 1 | `[7, 3]` | no | unchanged, `index` becomes 2 |
| 5 | 2 | `[7, -1]` | yes | `[7, -1]` |
| 6 | 2 | | `2 < 2` is false: the loop ends | `[7, -1]` |

**Time complexity:** O(n²) in the worst case, where n is the length of the list: up to about 2n candidate lists, each built in O(n), plus the cost of `stillFails`.

**Space complexity:** O(n) auxiliary for the copy and one candidate.

**Edge cases:** An input that does not fail throws before any shrinking. A list where every item is needed comes back unchanged (as a copy).

**Additional test:** shrinking `[1, 2, 3, 4]` with "at least two items" gives `[3, 4]` (also asserted in the code above).

### Solution 43: Build a Mini Test Runner

```js
const assert = require('node:assert/strict');

function runAllTests(cases) {
  let passed = 0;
  let failed = 0;
  let errored = 0;
  const problemNames = [];
  for (const testCase of cases) {
    try {
      testCase.run();
      passed = passed + 1;
    } catch (error) {
      if (error.name === 'AssertionError') {
        failed = failed + 1;
      } else {
        errored = errored + 1;
      }
      problemNames.push(testCase.name);
    }
  }
  return { passed, failed, errored, problemNames };
}

const cases = [
  { name: 'adds', run: () => assert.equal(1 + 1, 2) },
  { name: 'wrong', run: () => assert.equal(1 + 1, 3) },
  {
    name: 'crash',
    run: () => {
      const nothing = undefined;
      return nothing.length;
    },
  },
  {
    name: 'plain',
    run: () => {
      throw new Error('boom');
    },
  },
];
assert.deepEqual(runAllTests(cases), { passed: 1, failed: 1, errored: 2, problemNames: ['wrong', 'crash', 'plain'] });
assert.deepEqual(runAllTests([]), { passed: 0, failed: 0, errored: 0, problemNames: [] }); // edge case: no tests
assert.deepEqual(runAllTests([cases[0], cases[0]]), { passed: 2, failed: 0, errored: 0, problemNames: [] }); // additional test
console.log('Solution 43: all tests passed');
```

**Approach:** The `try/catch` sits **inside** the loop, so every case gets its own safety net and one broken test cannot stop the rest. A case that returns normally increments `passed`. In `catch`, the error's `name` tells the two bad outcomes apart: `'AssertionError'` means a check disagreed with the code (a **failure**), and anything else means the code itself crashed (an **error**). That difference matters when debugging: a failure points at a wrong answer, an error at a crash with a stack trace to read. Both add the case's name to `problemNames`, in the order the cases ran.

**Dry run:** the four cases above.

| Step | Case | What `run()` does | `error.name` | Counts afterwards (passed / failed / errored) |
|---|---|---|---|---|
| 1 | `adds` | returns normally | | 1 / 0 / 0 |
| 2 | `wrong` | `assert.equal(2, 3)` throws | `AssertionError` | 1 / 1 / 0 |
| 3 | `crash` | reads `.length` of `undefined` | `TypeError` | 1 / 1 / 1 |
| 4 | `plain` | `throw new Error('boom')` | `Error` | 1 / 1 / 2 |

`problemNames` ends as `['wrong', 'crash', 'plain']`.

**Time complexity:** O(c) test runs, where c is the number of cases (each costs whatever the test costs).

**Space complexity:** O(p) auxiliary, where p is the number of problem names collected.

**Edge cases:** No cases gives all zeros. Duplicate names are reported as many times as they fail.

**Additional test:** two passing cases give `{ passed: 2, failed: 0, errored: 0, problemNames: [] }` (also asserted in the code above).

### Solution 44: Insert With Bounds Checks

```js
const assert = require('node:assert/strict');

function insertAtChecked(items, index, value) {
  if (!Array.isArray(items)) {
    throw new TypeError('items must be an array');
  }
  if (!Number.isInteger(index) || index < 0 || index > items.length) {
    throw new RangeError(`index must be between 0 and ${items.length}, but got ${index}`);
  }
  return items.slice(0, index).concat([value], items.slice(index));
}

const original = [1, 2, 3];
assert.deepEqual(insertAtChecked(original, 1, 9), [1, 9, 2, 3]);
assert.deepEqual(insertAtChecked(original, 3, 9), [1, 2, 3, 9]); // inserting at the end is legal
assert.deepEqual(insertAtChecked([], 0, 'a'), ['a']); // edge case: empty array
assert.deepEqual(original, [1, 2, 3]); // the original is untouched
assert.throws(() => insertAtChecked(original, 4, 9), { name: 'RangeError', message: 'index must be between 0 and 3, but got 4' });
assert.throws(() => insertAtChecked([1], 1.5, 0), { message: 'index must be between 0 and 1, but got 1.5' });
assert.throws(() => insertAtChecked('abc', 0, 'x'), { name: 'TypeError', message: 'items must be an array' }); // additional test
console.log('Solution 44: all tests passed');
```

**Approach:** There are `length + 1` legal insertion points, from "before the first item" (0) to "after the last item" (`length`), which is why the upper limit is `items.length` and not `items.length - 1`. The guards check the container, then the position. The result is assembled from three pieces: the items before the position, the new value (wrapped in `[value]` so that a value that is itself an array is inserted as **one** item), and the items from the position onward. `slice` and `concat` build new arrays, so the input is never modified.

**Dry run:** the call `insertAtChecked([1, 2, 3], 1, 9)`.

| Step | Expression | Value |
|---|---|---|
| 1 | `Array.isArray(items)` | true: skip the first guard |
| 2 | index 1 is a whole number, `1 >= 0`, `1 <= 3` | valid: skip the second guard |
| 3 | `items.slice(0, 1)` | `[1]` |
| 4 | the arguments of `concat`: `[value]` and `items.slice(1)` | `[9]` and `[2, 3]` |
| 5 | `[1].concat([9], [2, 3])` joins the three pieces | `[1, 9, 2, 3]` |

**Time complexity:** O(n), where n is the length of the array (the pieces are copied).

**Space complexity:** O(n) for the new array; the input is not changed.

**Edge cases:** Inserting into an empty array at 0 works. Position `length` appends. Negative, fractional and too-large positions are refused with the allowed range in the message.

**Additional test:** a string instead of an array throws `TypeError` (also asserted in the code above).

### Solution 45: Sorted Before You Search

```js
const assert = require('node:assert/strict');

function checkSortedAscending(numbers) {
  if (!Array.isArray(numbers)) {
    throw new TypeError('numbers must be an array');
  }
  for (let index = 0; index + 1 < numbers.length; index = index + 1) {
    if (numbers[index] > numbers[index + 1]) {
      throw new RangeError(`not sorted: ${numbers[index]} is followed by ${numbers[index + 1]} at position ${index}`);
    }
  }
  return true;
}

assert.equal(checkSortedAscending([1, 2, 2, 5]), true);
assert.equal(checkSortedAscending([]), true); // edge case: empty
assert.equal(checkSortedAscending([7]), true); // edge case: one item
assert.throws(() => checkSortedAscending([1, 3, 2, 4]), { name: 'RangeError', message: 'not sorted: 3 is followed by 2 at position 1' });
assert.throws(() => checkSortedAscending('abc'), { name: 'TypeError', message: 'numbers must be an array' });
assert.throws(() => checkSortedAscending([5, 4, 3]), { message: 'not sorted: 5 is followed by 4 at position 0' }); // additional test: first pair only
console.log('Solution 45: all tests passed');
```

**Approach:** An array is sorted when no item is bigger than its right-hand neighbour, so one pass over the **pairs** is enough. The loop condition `index + 1 < numbers.length` stops one item early, so that `numbers[index + 1]` always exists (an off-by-one here would compare with `undefined`). Throwing at the first offending pair gives the caller an exact place to look, and a `RangeError` fits because the values are the right kind but arranged outside what the next step requires. A function such as binary search can call this check on entry during development.

**Dry run:** the call `checkSortedAscending([1, 3, 2, 4])`.

| Step | `index` | `numbers[index]` | `numbers[index + 1]` | `>`? |
|---|---|---|---|---|
| 1 | 0 | 1 | 3 | no |
| 2 | 1 | 3 | 2 | **yes**: `throw new RangeError('not sorted: 3 is followed by 2 at position 1')` |

**Time complexity:** O(n), where n is the length of the array (it stops at the first problem).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-item arrays have no pairs, so the loop never runs and `true` is returned. Equal neighbours are allowed.

**Additional test:** `[5, 4, 3]` reports the first pair only (position 0), as asserted above.

### Solution 46: Bug Report From a Stack

```js
const assert = require('node:assert/strict');

function bugReport(stackText) {
  const lines = stackText.split('\n');
  const headline = lines[0];
  const colon = headline.indexOf(': ');
  const name = headline.slice(0, colon);
  const message = headline.slice(colon + 2);

  let functionName = '(none)';
  let location = '(none)';
  for (let index = 1; index < lines.length; index = index + 1) {
    const trimmed = lines[index].trim();
    if (trimmed.startsWith('at ')) {
      const frame = trimmed.slice(3);
      const open = frame.indexOf(' (');
      const frameLocation = open === -1 ? frame : frame.slice(open + 2, frame.length - 1);
      if (!frameLocation.startsWith('node:')) {
        functionName = open === -1 ? '<anonymous>' : frame.slice(0, open);
        location = frameLocation;
        break;
      }
    }
  }
  return `${name} | ${message} | ${functionName} | ${location}`;
}

const trace1 = 'ReferenceError: total is not defined\n    at calculate (/app/shop.js:12:9)\n    at /app/main.js:3:1';
assert.equal(bugReport(trace1), 'ReferenceError | total is not defined | calculate | /app/shop.js:12:9');
const trace2 = 'Error: ENOENT: no such file\n    at Object.openSync (node:fs:573:18)\n    at /app/main.js:9:1';
assert.equal(bugReport(trace2), 'Error | ENOENT: no such file | <anonymous> | /app/main.js:9:1');
assert.equal(bugReport('Error: x'), 'Error | x | (none) | (none)'); // edge case: no frames
assert.equal(bugReport('RangeError: y\n    at node:internal/main:1:1'), 'RangeError | y | (none) | (none)'); // additional test
console.log('Solution 46: all tests passed');
```

**Approach:** Two small parsers combined. The headline is split at its **first** `': '`, which is why `ENOENT: no such file` stays whole in the message (a later colon is part of the message). Then the frames are scanned from the top and the loop stops at the first one outside Node, using `break`; that frame supplies the function (or `'<anonymous>'`) and the location. The two boxes are initialised to `'(none)'`, so a trace with no suitable frame still produces a complete line without any special case at the end.

**Dry run:** the call `bugReport(trace2)`.

| Step | What happens | Value |
|---|---|---|
| 1 | headline `Error: ENOENT: no such file`; first `': '` is at position 5 | `name` is `'Error'`, `message` is `'ENOENT: no such file'` |
| 2 | frame 1 `at Object.openSync (node:fs:573:18)`: location `node:fs:573:18` starts with `node:` | skipped |
| 3 | frame 2 `at /app/main.js:9:1`: no `' ('`, so the location is the whole text | `/app/main.js:9:1`, not Node: take it |
| 4 | `functionName` is `'<anonymous>'`; `break` leaves the loop | |
| 5 | the template joins the four parts | `Error \| ENOENT: no such file \| <anonymous> \| /app/main.js:9:1` |

**Time complexity:** O(n), where n is the length of `stackText`.

**Space complexity:** O(n) auxiliary for the array of lines.

**Edge cases:** No frames, or only Node frames, give `(none) | (none)`. A named first frame gives its name.

**Additional test:** a trace with only a Node frame gives `'RangeError | y | (none) | (none)'` (also asserted in the code above).

### Solution 47: Follow the Nested Handlers

```js
const assert = require('node:assert/strict');

function nestedFlow(failAt) {
  const log = [];
  try {
    log.push('outer try');
    try {
      log.push('inner try');
      if (failAt === 'inner') {
        throw new Error('inner failed');
      }
      log.push('inner try end');
    } catch (error) {
      log.push('inner catch: ' + error.message);
      throw new Error('rethrown');
    } finally {
      log.push('inner finally');
    }
    log.push('outer try end');
  } catch (error) {
    log.push('outer catch: ' + error.message);
  } finally {
    log.push('outer finally');
  }
  log.push('after');
  return log;
}

function predictNestedNone() {
  return ['outer try', 'inner try', 'inner try end', 'inner finally', 'outer try end', 'outer finally', 'after'];
}

function predictNestedInner() {
  return [
    'outer try',
    'inner try',
    'inner catch: inner failed',
    'inner finally',
    'outer catch: rethrown',
    'outer finally',
    'after',
  ];
}

assert.deepEqual(predictNestedNone(), nestedFlow('none'));
assert.deepEqual(predictNestedInner(), nestedFlow('inner'));
assert.equal(predictNestedInner().includes('outer try end'), false); // the rethrow skipped the rest of the outer try
assert.equal(predictNestedNone().includes('outer catch: rethrown'), false); // edge case: no error, no outer catch
assert.equal(predictNestedInner().length, 7); // additional test: both runs log seven entries
console.log('Solution 47: all tests passed');
```

**Approach:** Apply three rules in order. (1) A throw abandons the rest of its block and goes to the nearest enclosing `catch`. (2) Every `finally` runs on the way out of its statement, whatever happened. (3) A throw **inside** a `catch` leaves that statement too (after its `finally`) and travels to the next enclosing handler. With no error, both `catch` blocks are skipped and both `finally` blocks run, inner first. With `'inner'`, the inner `catch` logs and rethrows, the inner `finally` logs, the outer `catch` receives the *new* error (message `'rethrown'`, not the original), and the outer `finally` logs.

**Dry run:** the call `nestedFlow('inner')`.

| Step | Line that runs | `log` gets |
|---|---|---|
| 1 | `log.push('outer try')` | `'outer try'` |
| 2 | `log.push('inner try')` | `'inner try'` |
| 3 | `throw new Error('inner failed')`: rest of inner `try` skipped | |
| 4 | inner `catch`: `log.push(...)`, then `throw new Error('rethrown')` | `'inner catch: inner failed'` |
| 5 | inner `finally` runs before the new error leaves | `'inner finally'` |
| 6 | outer `try` is abandoned (`'outer try end'` skipped); outer `catch` receives `'rethrown'` | `'outer catch: rethrown'` |
| 7 | outer `finally`, then the line after the statement | `'outer finally'`, `'after'` |

**Time complexity:** O(1). Seven pushes, whatever the input.

**Space complexity:** O(1) auxiliary. A fixed-size array.

**Edge cases:** The `'none'` run never creates an error, so `'outer catch: ...'` never appears.

**Additional test:** both runs log exactly seven entries (also asserted in the code above).

### Solution 48: Describe Anything That Was Thrown

```js
const assert = require('node:assert/strict');

function describeOne(value) {
  if (typeof value === 'object' && value !== null && typeof value.message === 'string') {
    const name = typeof value.name === 'string' ? value.name : 'Error';
    return `${name}: ${value.message}`;
  }
  if (value === null || value === undefined) {
    return `thrown ${String(value)}`;
  }
  if (typeof value === 'string' || typeof value === 'number' || typeof value === 'boolean') {
    return `thrown ${typeof value}: ${value}`;
  }
  return `thrown ${typeof value}`;
}

function describeThrown(thrown) {
  const parts = [describeOne(thrown)];
  let current = thrown;
  while (typeof current === 'object' && current !== null && current.cause !== undefined) {
    current = current.cause;
    parts.push(describeOne(current));
  }
  return parts.join(' <- ');
}

assert.equal(describeThrown(new TypeError('bad type')), 'TypeError: bad type');
assert.equal(describeThrown('oops'), 'thrown string: oops');
assert.equal(describeThrown(42), 'thrown number: 42');
assert.equal(describeThrown(null), 'thrown null');
assert.equal(describeThrown(undefined), 'thrown undefined'); // edge case
assert.equal(describeThrown({ code: 7 }), 'thrown object');
assert.equal(
  describeThrown(new Error('settings are damaged', { cause: new SyntaxError('bad json') })),
  'Error: settings are damaged <- SyntaxError: bad json'
);
assert.equal(describeThrown(new Error('outer', { cause: 'disk full' })), 'Error: outer <- thrown string: disk full'); // additional test
console.log('Solution 48: all tests passed');
```

**Approach:** The work splits into two jobs. `describeOne` handles a single value of any kind, always checking that a value is an object (and not `null`) before it reads `.message`, which would crash on `null` and `undefined`. `describeThrown` collects the first description, then follows `cause` links in a `while` loop; the loop condition itself guards against stepping into a non-object. A cause that is not an error (a string, say) is still described, and then the loop ends because a string has no `cause`. This is the kind of helper that goes inside a top-level `catch` so that *whatever* was thrown can be logged safely.

**Dry run:** the call `describeThrown(new Error('outer', { cause: 'disk full' }))`.

| Step | `current` | `current.cause` | Action | `parts` afterwards |
|---|---|---|---|---|
| 1 | the outer error | | `describeOne` gives `'Error: outer'` | `['Error: outer']` |
| 2 | the outer error | `'disk full'` | condition true; `current = 'disk full'`; add `describeOne('disk full')` | two entries |
| 3 | `'disk full'` | | `typeof` is not `'object'`: the loop ends | |
| 4 | | | `parts.join(' <- ')` | `Error: outer <- thrown string: disk full` |

**Time complexity:** O(k), where k is the number of links in the cause chain.

**Space complexity:** O(k) auxiliary for the `parts` array.

**Edge cases:** `null` and `undefined` are described without reading any property. A plain object without a string `message` is `thrown object`. A `cause` of `null` is described as `thrown null` and ends the chain.

**Additional test:** an error whose cause is a string (also asserted in the code above).

### Solution 49: Validate a Config

```js
const assert = require('node:assert/strict');

function validateConfig(config) {
  if (typeof config !== 'object' || config === null || Array.isArray(config)) {
    throw new TypeError('config must be an object');
  }
  const problems = [];
  if (typeof config.host !== 'string' || config.host.trim() === '') {
    problems.push('host must be a non-empty string');
  }
  if (!Number.isInteger(config.port) || config.port < 1 || config.port > 65535) {
    problems.push('port must be a whole number from 1 to 65535');
  }
  if (config.debug !== undefined && typeof config.debug !== 'boolean') {
    problems.push('debug must be true or false');
  }
  if (problems.length > 0) {
    const noun = problems.length === 1 ? 'problem' : 'problems';
    const error = new Error(`Invalid config: ${problems.length} ${noun}`);
    error.name = 'ConfigError';
    error.problems = problems;
    throw error;
  }
  return config;
}

const good = { host: 'localhost', port: 8080 };
assert.equal(validateConfig(good), good); // the very same object comes back

let caught;
try {
  validateConfig({ host: '', port: 70000 });
} catch (error) {
  caught = error;
}
assert.equal(caught.name, 'ConfigError');
assert.equal(caught.message, 'Invalid config: 2 problems');
assert.deepEqual(caught.problems, ['host must be a non-empty string', 'port must be a whole number from 1 to 65535']);

assert.throws(() => validateConfig({ host: 'x', port: 80, debug: 'yes' }), { name: 'ConfigError', message: 'Invalid config: 1 problem' });
assert.equal(validateConfig({ host: 'x', port: 80, debug: false }).debug, false); // edge case: false is a valid debug value
assert.throws(() => validateConfig(null), { name: 'TypeError', message: 'config must be an object' }); // additional test
assert.throws(() => validateConfig([]), { name: 'TypeError' });
console.log('Solution 49: all tests passed');
```

**Approach:** A wrong *kind* of config is a different failure from wrong *fields*: with `null` there is nothing to check, so that case throws immediately. Otherwise each rule that fails adds a message, and **one** error is thrown at the end, carrying all of them in a `problems` property, so a caller can print a list while a human reads the one-line message. The error's `name` is changed to `'ConfigError'` so that callers can recognise it. The optional `debug` field is checked only when present (`!== undefined`), and `false` is a legal value that must not be mistaken for "missing". The singular/plural noun is chosen with a conditional expression.

**Dry run:** the call `validateConfig({ host: '', port: 70000 })`.

| Step | Check | Result | `problems` afterwards |
|---|---|---|---|
| 1 | object, not `null`, not an array | passes | `[]` |
| 2 | `host.trim() === ''` | true: problem | `['host must be a non-empty string']` |
| 3 | `port` is an integer but `70000 > 65535` | problem | two messages |
| 4 | `debug` is `undefined` | skipped | two messages |
| 5 | `problems.length > 0`: the noun is `'problems'` | build and throw | message `Invalid config: 2 problems` |

**Time complexity:** O(1). A fixed number of checks.

**Space complexity:** O(1) auxiliary (at most three short messages).

**Edge cases:** `null`, numbers, strings and arrays are rejected at once. `debug: false` is valid. One problem uses the singular noun.

**Additional test:** `validateConfig(null)` throws a `TypeError` (also asserted in the code above).

### Solution 50: Safe Calculator

```js
const assert = require('node:assert/strict');

function userMistake(reason) {
  const error = new Error(reason);
  error.name = 'CalculatorError';
  return error;
}

function splitWords(line) {
  const words = [];
  for (const piece of line.split(' ')) {
    if (piece !== '') {
      words.push(piece);
    }
  }
  return words;
}

function calculate(line) {
  const words = splitWords(line);
  if (words.length !== 3) {
    throw userMistake('expected "number operator number"');
  }
  const left = Number(words[0]);
  if (!Number.isFinite(left)) {
    throw userMistake(`"${words[0]}" is not a number`);
  }
  const right = Number(words[2]);
  if (!Number.isFinite(right)) {
    throw userMistake(`"${words[2]}" is not a number`);
  }
  const operator = words[1];
  if (operator === '+') {
    return left + right;
  }
  if (operator === '-') {
    return left - right;
  }
  if (operator === '*') {
    return left * right;
  }
  if (operator === '/') {
    if (right === 0) {
      throw userMistake('cannot divide by zero');
    }
    return left / right;
  }
  throw userMistake(`unknown operator "${operator}"`);
}

function runCalculator(inputLine) {
  if (typeof inputLine !== 'string') {
    throw new TypeError('input must be text'); // a bug in the calling code, not a user mistake
  }
  try {
    return String(calculate(inputLine));
  } catch (error) {
    if (error.name === 'CalculatorError') {
      return 'Error: ' + error.message;
    }
    throw error;
  }
}

assert.equal(runCalculator('12 / 4'), '3');
assert.equal(runCalculator('2 * 3.5'), '7');
assert.equal(runCalculator('  8   -  10 '), '-2'); // extra spaces are ignored
assert.equal(runCalculator('7 / 0'), 'Error: cannot divide by zero');
assert.equal(runCalculator('7 ^ 2'), 'Error: unknown operator "^"');
assert.equal(runCalculator('ten + 2'), 'Error: "ten" is not a number');
assert.equal(runCalculator('1 +'), 'Error: expected "number operator number"');
assert.equal(runCalculator(''), 'Error: expected "number operator number"'); // edge case: empty line
assert.throws(() => runCalculator(42), { name: 'TypeError', message: 'input must be text' }); // additional test
console.log('Solution 50: all tests passed');
```

**Approach:** Failures are sorted into two groups. **User mistakes** (wrong word count, bad number, unknown operator, zero divisor) are *expected*: `calculate` throws them as errors named `CalculatorError`, and `runCalculator` turns exactly those into `Error: ...` text. **Programming mistakes** (a non-string input) are *unexpected*: they are thrown before the `try`, and any other error that reaches the `catch` is rethrown, so a real bug in `calculate` itself would crash loudly instead of printing a misleading `Error:` line. The checks run in the stated order, so the first problem found is the one reported. The function is a pure text-in, text-out core that a thin wrapper could connect to the keyboard.

**Dry run:** the call `runCalculator('7 ^ 2')`.

| Step | What happens | Value |
|---|---|---|
| 1 | `typeof inputLine` is `'string'` | continue |
| 2 | `splitWords('7 ^ 2')` | `['7', '^', '2']`: three words |
| 3 | `left = Number('7')`, finite | 7 |
| 4 | `right = Number('2')`, finite | 2 |
| 5 | `operator` is `'^'`: none of `+ - * /` matches | `throw userMistake('unknown operator "^"')` |
| 6 | `catch`: `error.name === 'CalculatorError'` | `return 'Error: unknown operator "^"'` |

**Time complexity:** O(n), where n is the length of the input line.

**Space complexity:** O(n) auxiliary for the word array.

**Edge cases:** An empty or one-word line has the wrong word count. A zero divisor is refused, while `0 / 5` works. A non-string input throws instead of being turned into text.

**Additional test:** `runCalculator(42)` throws a `TypeError` (also asserted in the code above).
