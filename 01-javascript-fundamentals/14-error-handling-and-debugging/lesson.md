# Error Handling and Debugging

> **Phase 1 · Topic 14 of 14 · Level 1 · Estimated time: 9 hours**
> **Prerequisites:** [Input and Output](../13-input-and-output/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Until now you chose every input yourself. Real programs run on inputs that other people and other programs choose, and some of those inputs are wrong: a form field that holds `abc` where an age belongs, a settings file with a missing comma, a request for item 12 of a list that has ten items. A program needs a plan for those moments. Without one it either **crashes** with a message nobody can read or, worse, keeps going and prints a **wrong answer** that nobody notices.

This lesson teaches two linked skills:

- **Error handling** is planning for failure ahead of time: check inputs, stop with a clear message when something is wrong, and recover when recovery makes sense.
- **Debugging** is finding the cause when something fails that you did *not* plan for.

Where they show up:

- **In real programs.** A web server must not shut down because one visitor typed nonsense, and a game must survive a damaged save file.
- **In data structures and algorithms (DSA).** An empty array has no first item, an index can fall outside an array, and binary search only works on sorted data. Interviewers ask "what if the input is empty, negative or the wrong type?", and the answer is a guard at the top of your function.
- **In every test you write.** `assert.equal` stops your program with an `AssertionError` when a claim is false, and `assert.throws` checks that a function fails *on purpose*.

## B. Prerequisites

- Functions with parameters and `return`, and guard clauses ([Functions](../09-functions/lesson.md), [Conditionals](../06-conditionals/lesson.md)).
- A box made inside curly braces lives only there ([Scope](../10-scope-and-arrow-functions/lesson.md)). This matters for `try` and `catch`.
- `Number.isNaN`, `Number.isFinite` and `Number(...)` ([Primitive types](../02-primitive-data-types/lesson.md), [Type conversion](../03-type-conversion-and-coercion/lesson.md)).
- Arrays, objects, `?.` and `JSON.parse` ([Arrays](../11-arrays-basics/lesson.md), [Objects](../12-objects-basics/lesson.md)).
- `console.error` ([Input and Output](../13-input-and-output/lesson.md)) and the six-step debugging loop ([Phase 0 habits](../../00-getting-started/03-debugging-and-problem-solving-habits.md)).

## C. Explanation from zero

### C1. Three kinds of errors

Think of cooking from a recipe card. Three different things can go wrong.

| Kind | In the kitchen | In JavaScript | When you find out |
|---|---|---|---|
| **Syntax error** | a line is smudged and cannot be read | the code is not valid JavaScript (a bracket is never closed) | before anything runs: the program never starts |
| **Runtime error** | the card says "pour from the jar" but there is no jar | the code is valid, but one step cannot be done (reading a property of `undefined`) | while running: the program stops halfway with a message |
| **Logic error** | the card says 2 tablespoons of salt, not 2 pinches | everything runs, but the answer is wrong | after it finishes: **no message at all** |

A runtime error is also called an **exception**, and when one is raised we say it was **thrown**.

A syntax error stops the file before line 1 runs:

```text
syn.js:1
const total = (3 + 4;
                    ^

SyntaxError: Unexpected token ';'
```

The `^` marks where JavaScript gave up, which can be just after the real mistake (here, a bracket never closed). A runtime error is, for example, `undefined.length`, which stops with `TypeError: Cannot read properties of undefined (reading 'length')`.

A logic error is the sneaky one. This function should add a percentage to a price:

```js
function priceWithTax(price, taxPercent) {
  return price + taxPercent / 100;
}

console.log(priceWithTax(50, 8));
```

```output
50.08
```

Nothing complains, yet 8 percent of 50 is 4, so the answer should be `54`. The code added `0.08` instead of a percentage *of the price*. Only someone who knows the right answer can notice, which is why this course asks you to solve an example by hand first and to check functions with `assert`.

Each kind needs a different reaction: read the message and fix the typo (syntax), prevent or handle the failure (runtime), investigate with a method (logic). The `try/catch` tool below helps with runtime errors only.

### C2. Reading an error message and a stack trace

Picture a chain of requests in a shop. The owner asks the manager for last week's receipts, the manager asks a clerk to open drawer 4, and the drawer is jammed. The clerk reports the whole chain, from the jammed drawer back up to the owner.

A program works the same way. In this file (called `receipt.js`), `buildReceipt` calls `countItems`, and `buildReceipt` **waits** until `countItems` finishes:

```text
function countItems(prices) {
  return prices.length * 2;
}

function buildReceipt(prices) {
  const count = countItems(prices);
  return `Items: ${count}`;
}

console.log(buildReceipt());
```

The list of calls currently waiting is the **call stack** (like a stack of plates, newest on top). The call on the last line forgets to pass `prices`, so when `countItems` reads `prices.length`, Node prints the call stack at that moment: the **stack trace**.

```text
/home/maya/shop/receipt.js:2
  return prices.length * 2;
                ^

TypeError: Cannot read properties of undefined (reading 'length')
    at countItems (/home/maya/shop/receipt.js:2:17)
    at buildReceipt (/home/maya/shop/receipt.js:6:17)
    at Object.<anonymous> (/home/maya/shop/receipt.js:10:13)
    at Module._compile (node:internal/modules/cjs/loader:1554:14)
```

Read it in this order:

1. **The first line, `receipt.js:2`,** is the line that failed. The `^` sits under the spot.
2. **`TypeError: Cannot read ...`** is the error's **name**, a colon, and its **message**. The name is the kind of failure; the message holds the details (`undefined` has no property `length`).
3. **The `at` lines** list the waiting calls, newest first. `at countItems (receipt.js:2:17)` means "inside the function `countItems`, in this file, line 2, column 17". The next line says who called it (`buildReceipt`, line 6), and so on up to `Object.<anonymous>`, which is the top level of your own file.
4. **Lines containing `node:internal`** are Node's own machinery. Skip them and find the **first line that names your file**.

> The message says **what** went wrong. The first line from your file says **where**. The lines below say **how you got there**.

The failing line is inside `countItems`, but the cause sits further down the chain: the call `buildReceipt()` on the last line gave `buildReceipt` no `prices`, and it passed that nothing along. The place where a bad value is *used* is not always where it *went wrong*, so follow the chain to the callers. Wording, numbers and paths differ between Node versions and computers; the shape stays the same.

### C3. The built-in kinds of error

Every error object has a **name** that says what kind it is. These four cover almost everything you will meet in Phase 1.

| Name | Plain meaning | Typical trigger | Usual fix |
|---|---|---|---|
| `SyntaxError` | code, or text you asked JavaScript to read as JSON, is badly shaped | a missing bracket; `JSON.parse('{')` | fix the typo; check text before parsing |
| `ReferenceError` | you used a name that has no box, or whose box is not ready | a typo; a box made inside braces used outside them; a `let` used above its line | check spelling and scope |
| `TypeError` | the value is the wrong *kind* for what you did to it | reading `.length` of `undefined`; calling something that is not a function (`user.name()`); changing a `const` | find out what the value really is, then guard |
| `RangeError` | the right kind of value, but outside what is allowed | `new Array(-1)`; `'ab'.repeat(-1)`; `(1).toFixed(101)`; a function that calls itself forever (`Maximum call stack size exceeded`) | check the limits first |

`Error` is the general-purpose kind you create yourself. Errors about the computer, such as a missing file, are plain `Error` objects that carry a **`code`**, for example `'ENOENT'` ("no such file or directory").

### C4. Not every failure throws

Some bad actions raise nothing. They hand back a special value that then **travels silently** through the program.

| Action | Result (and no error) |
|---|---|
| `10 / 0` | `Infinity` |
| `Number('abc')` | `NaN` |
| `Number('')` | `0` (empty text becomes zero) |
| `[5, 6][99]` (index past the end) | `undefined` |
| `person.nmae` (a typo in a property) | `undefined` |
| a function that forgets `return` | `undefined` |

Each of these can blow up much later, far from its cause, as `NaN` on a receipt. The cure is to check **at the door**, before the value travels (section C7).

### C5. try, catch and finally

Think of a kitchen. You **try** to cook. If a pan catches fire, you **catch** it with a fire blanket. And **finally**, whether dinner went well or burned, you switch off the stove.

This is how the computer follows a `try` statement:

1. Run the lines inside `try`, one after another.
2. If a line **throws**, abandon the rest of the `try` at once and jump to `catch`, handing it the error.
3. If no line throws, skip `catch`.
4. Either way, run `finally`, then carry on after the whole statement.

```js
try {
  console.log('1. before');
  JSON.parse('{ not json');
  console.log('2. never printed');
} catch (error) {
  console.log('3. caught', error.name);
} finally {
  console.log('4. finally');
}
console.log('5. after');
```

```output
1. before
3. caught SyntaxError
4. finally
5. after
```

`JSON.parse` could not read the text and threw, so line 2 was skipped. The error was *handled*, so the program carries on and reaches line 5. Without the `try`, line 5 would never run.

### C6. throw and Error objects

`throw` is the fire alarm. `throw new Error('message')` does two things. `new Error('message')` builds an **error object**, a small object holding a `name`, a `message` and a `stack`. Then `throw` sounds the alarm.

Like `return`, `throw` ends the current function at once. Unlike `return`, it hands nothing to the caller. The alarm travels **up the call stack**, ending each waiting function in turn, until it meets a `try/catch`. If it reaches the top without one, the program stops and prints the stack trace: an **uncaught** error.

Why throw instead of `return -1` or `return null`? A special return value can be ignored by accident, and then the wrong value keeps travelling. A thrown error cannot be ignored: somebody must handle it, or the program stops.

Choose the kind that fits: `TypeError` when the value is the wrong kind (text where a number belongs), `RangeError` when it is the right kind but outside the allowed range (an age of 200), and plain `Error` otherwise.

An error is an ordinary object, so you can attach extra facts: a `code`, the `field` that was wrong, or your own `name`. Classes are not taught yet, so we build such errors with a small function:

```js
function makeValidationError(field, message) {
  const error = new Error(message);
  error.name = 'ValidationError';
  error.field = field;
  return error;
}

const problem = makeValidationError('age', 'age is required');
console.log(problem.name, '|', problem.field, '|', problem.message);
```

```output
ValidationError | age | age is required
```

Later, when you meet classes, the same idea is usually written like this (preview only, not run):

```text
class ValidationError extends Error {
  constructor(field, message) {
    super(message);
    this.name = 'ValidationError';
    this.field = field;
  }
}
```

### C7. Validating input and failing clearly

Four habits turn a fragile function into a trustworthy one.

1. **Check at the door.** Put the checks at the top of the function (guard clauses), before any real work, so bad data never gets inside.
2. **Check the silent traps** from C4: the type, `NaN`, empty text, the range, missing properties.
3. **Fail early, loudly and specifically.** A good message answers three questions: what was wrong, what was expected, what arrived. `age must be between 0 and 150, but got 200` beats `bad age`.
4. **Pick the right reaction.** *Expected* failures, such as a person typing nonsense, are normal: report them politely, either by throwing and catching at the edge of the program or by returning a result such as `{ ok: false, reason: '...' }`. *Unexpected* failures, where your own code did something impossible, are bugs: let them stop the program with a clear error so you can find them. **Handle what you expect; let the rest crash.**

### C8. The debugging toolkit

When a function gives a wrong answer, or crashes for reasons you do not understand, work through these tools. They extend the six-step loop from Phase 0.

1. **Reproduce, then shrink.** Make the bug happen every time, then cut the input down while the bug stays: half of it, then half again, like finding a dead bulb in a string of lights by testing one half at a time. A function that fails for `[-3]` but works for `[3]` has told you something about negative numbers (Example 5).
2. **Breadcrumbs with `console.log`.** Print a **label** with each value: `console.log('total:', total)`. Print `typeof value` when `'5'` versus `5` is a suspect. Pass objects as separate arguments, because joining with `+` prints `[object Object]` (Mistake 6). Send debug lines to `console.error` so they never mix with results, and remove them afterwards. (`console.trace('here')` prints the call stack without stopping.)
3. **Assertions as tripwires.** `assert(total >= 0, 'total went negative')` stops the program at the first moment a belief about your data is false, not 100 lines later.
4. **Trace tables.** Write down what every variable holds after every line. The step where your table and the program disagree is the bug.
5. **The debugger.** It pauses the program at a line you choose, shows every variable, and steps one line at a time. The statement `debugger;` is a built-in pause point: under a debugger the program stops there, and otherwise it does nothing.

```bash
node inspect practice.js
```

```text
debug> n        run the next line
debug> s        step into the function call on this line
debug> c        continue until the next "debugger;" or the end
debug> repl     type a variable name to see its value (Ctrl+C returns)
```

Editors such as VS Code do the same with clicks (a breakpoint beside the line number, then F5). Remove `debugger;` lines before you share your code.

## D. Syntax and rules

### D1. try, catch and finally, piece by piece

```js
try {
  // lines that might throw
} catch (error) {
  // runs only when a line in try threw
} finally {
  // always runs
}
```

1. **`try { ... }`** holds the protected lines. The curly braces are required, even for one line.
2. **`catch (error) { ... }`** runs only after a throw. The parentheses create a new box named `error` that holds whatever was thrown. The name is yours (`error`, `err` and `e` are common), and the box exists **only inside the catch braces**. If you do not need the error, write `catch { ... }` without parentheses.
3. **`finally { ... }`** is optional and runs no matter what, even when `try` contains a `return`. Use it for cleanup: closing what you opened, resetting a flag.
4. A `try` needs at least one of `catch` and `finally`.

| Situation | `try` | `catch` | `finally` | Code after the statement |
|---|---|---|---|---|
| nothing throws | runs fully | skipped | runs | runs |
| a line in `try` throws | runs up to that line | runs | runs | runs |
| `catch` throws again (a **rethrow**) | up to the throw | up to the rethrow | runs | **skipped**: the error keeps travelling |
| `try` reaches a `return` | up to the `return` | skipped | runs **before** the function hands back its value | not reached |

A box made with `const` or `let` inside `try { }` is not visible after the closing brace. If you need the value afterwards, declare the box before the `try`:

```js
let parsed;
try {
  parsed = JSON.parse(text);
} catch (error) {
  parsed = null;
}
```

### D2. Error objects: the parts you will use

| Piece | Meaning |
|---|---|
| `new Error(message)`, `new TypeError(message)`, `new RangeError(message)` | **builds** an error object. It does not throw. |
| `throw value;` | raises the alarm (always throw an `Error` object) |
| `error.name` | the kind: `'Error'`, `'TypeError'`, `'RangeError'`, ... |
| `error.message` | the human-readable text |
| `error.stack` | a text block: header plus the call chain. For people to read, not for code to test. |
| `error.code` | a short code such as `'ENOENT'` (set by Node for system errors, or by you) |
| `new Error(message, { cause: earlier })` | wraps an earlier error; read it back as `error.cause` |

Rules and reasons:

- **Building is not throwing.** `new RangeError('bad');` with no `throw` builds an object and discards it (Mistake 2).
- **Decide on `name` or `code`, never on message text.** Messages are for people and can change between versions. (Checking *your own* messages in tests is fine.)
- **Rethrow what you cannot handle.** Inside `catch`, `throw error;` passes the same error on: handle the failure you expect and let the rest continue upward.
- **Keep a `try` block small.** A big one catches mistakes you never meant to hide (Mistake 4).
- **Use `try/catch` when the language itself throws** (`JSON.parse`, reading a file). "Is this text a number?" is an ordinary `if`.

### D3. The defensive-check toolbelt

| Question | Tool |
|---|---|
| a real number (not `NaN`, not `Infinity`)? | `Number.isFinite(x)` (also `false` for text such as `'5'`) |
| a whole number? | `Number.isInteger(x)` |
| an array? | `Array.isArray(x)` |
| text with something in it? | `typeof x === 'string' && x.trim() !== ''` |
| missing (`null` or `undefined`)? | `x === null \|\| x === undefined` |
| a safe deep read? | `user?.address?.city` |
| a default only when missing? | `value ?? fallback` |
| a legal array position? | `Number.isInteger(i) && i >= 0 && i < items.length` |

### D4. Testing failures with assert

```js
const assert = require('node:assert/strict');

function requirePositive(number) {
  if (number <= 0) {
    throw new RangeError('number must be positive');
  }
  return number;
}

assert.throws(() => requirePositive(-1), { name: 'RangeError', message: 'number must be positive' });
assert.equal(requirePositive(5), 5);
console.log('both checks passed');
```

```output
both checks passed
```

`assert.throws(action, expected)` runs `action` inside its own safety net and passes only if it throws something matching `expected` (here: the same `name` and `message`). It needs a **function** to run, so we wrap the call in a small arrow function, `() => requirePositive(-1)`. If you wrote `assert.throws(requirePositive(-1), ...)`, the call would run first, outside the net, and the error would crash your test. An `AssertionError` is itself an ordinary error whose name is `'AssertionError'`.

## E. Code examples

Each example below states the problem, the plan, the code, the verified output and a line-by-line explanation. The same ideas, with checks, are collected in [examples.js](./examples.js).

### Example 1: Reading settings text safely

**Problem in words.** A settings file arrives as JSON text. If the text is broken, the program should fall back to a default theme instead of crashing, and it should always report that reading has finished.

**Plan.** Put `JSON.parse` in a `try`, return the default from `catch`, and put the "finished" message in `finally`.

```js
function readSettings(text) {
  try {
    const settings = JSON.parse(text);
    console.log('parsed ok');
    return settings;
  } catch (error) {
    console.log('could not parse:', error.name);
    return { theme: 'light' };
  } finally {
    console.log('finished reading');
  }
}

console.log(readSettings('{"theme": "dark"}'));
console.log(readSettings('{"theme": dark'));
```

```output
parsed ok
finished reading
{ theme: 'dark' }
could not parse: SyntaxError
finished reading
{ theme: 'light' }
```

**Line by line.**

1. `try {` starts the protected zone. `JSON.parse(text)` turns the text into an object, or throws a `SyntaxError` if the text is broken.
2. `console.log('parsed ok');` and `return settings;` run only when the parse worked.
3. `catch (error)` runs only after a throw. We print `error.name` rather than the message because messages change between Node versions.
4. `return { theme: 'light' };` hands back the safe default.
5. `finally` prints `finished reading` on both paths, even though a `return` was already reached.
6. In the output, `finally` prints *before* the caller prints the returned object, because the function must finish first.

### Example 2: Validate, then fail clearly

**Problem in words.** `parseAge(text)` must turn text such as `'42'` into the number 42 and refuse everything else with a message that says what was wrong.

**Plan.** Guard against each silent trap in turn (wrong type, empty text, not a whole number, out of range), then return. Catch the errors at the edge, in the loop that calls it.

```js
function parseAge(text) {
  if (typeof text !== 'string') {
    throw new TypeError(`age must be text, but got ${typeof text}`);
  }
  const cleaned = text.trim();
  if (cleaned === '') {
    throw new Error('age is empty');
  }
  const age = Number(cleaned);
  if (!Number.isInteger(age)) {
    throw new Error(`age must be a whole number, but got "${cleaned}"`);
  }
  if (age < 0 || age > 150) {
    throw new RangeError(`age must be between 0 and 150, but got ${age}`);
  }
  return age;
}

const inputs = ['42', '  7 ', '', 'abc', '3.5', '200', 41];
for (const input of inputs) {
  try {
    console.log('ok:', parseAge(input));
  } catch (error) {
    console.log(`${error.name}: ${error.message}`);
  }
}
```

```output
ok: 42
ok: 7
Error: age is empty
Error: age must be a whole number, but got "abc"
Error: age must be a whole number, but got "3.5"
RangeError: age must be between 0 and 150, but got 200
TypeError: age must be text, but got number
```

**Line by line.**

1. `typeof text !== 'string'` rejects numbers, `undefined` and the rest, and the message names what arrived.
2. `text.trim()` removes spaces, so `'  7 '` is accepted. `cleaned === ''` catches blank text, which `Number` would silently turn into `0`.
3. `Number.isInteger(age)` is `false` for `NaN` (from `'abc'`) and for `3.5`, so one test covers both. The range check uses `RangeError`: right type, wrong size.
4. Every guard ends in `throw`, so reaching `return age;` proves all four checks passed.
5. The `try/catch` inside the `for` loop sits at the **edge** of the program: one bad entry is reported and the loop carries on.

### Example 3: An error travelling up the call stack

**Problem in words.** The owner asks the manager for a drawer, the manager asks the clerk, and the clerk opens it. Show what happens when the drawer does not exist, and where `finally` fits in.

**Plan.** Throw in the deepest function, give the middle one a `try/finally` with no `catch`, and catch at the top.

```js
function openDrawer(drawerNumber) {
  if (drawerNumber > 3) {
    throw new RangeError(`there is no drawer ${drawerNumber}`);
  }
  return `drawer ${drawerNumber} contents`;
}

function clerkFetches(drawerNumber) {
  console.log('clerk: fetching drawer', drawerNumber);
  const contents = openDrawer(drawerNumber);
  console.log('clerk: got it');
  return contents;
}

function managerRequests(drawerNumber) {
  try {
    return clerkFetches(drawerNumber);
  } finally {
    console.log('manager: tidying up');
  }
}

try {
  console.log(managerRequests(2));
  console.log(managerRequests(9));
} catch (error) {
  console.log('boss caught:', error.message);
}
```

```output
clerk: fetching drawer 2
clerk: got it
manager: tidying up
drawer 2 contents
clerk: fetching drawer 9
manager: tidying up
boss caught: there is no drawer 9
```

**Line by line.**

1. `openDrawer` throws for drawers above 3. A `throw` ends the function immediately.
2. `clerkFetches` has no `try`, so the alarm passes straight through it. That is why `clerk: got it` never prints for drawer 9.
3. `managerRequests` has `try ... finally` and no `catch`. It cannot handle the error, but `finally` still runs on the way out, so `manager: tidying up` prints for both drawers.
4. The top-level `catch` receives the error and reports `error.message`. Dry run 2 follows this step by step.

### Example 4: Handle what you expect, rethrow the rest

**Problem in words.** Read a note from a file. A missing file is normal (there is simply no note yet). Anything else is a bug and must not be hidden.

**Plan.** Catch everything, check `error.code`, handle only `'ENOENT'`, and rethrow the rest with `throw error;`.

```js
const fs = require('node:fs');

function readNoteOrDefault(path) {
  try {
    return fs.readFileSync(path, 'utf8');
  } catch (error) {
    if (error.code === 'ENOENT') {
      return '(no note yet)';
    }
    throw error;
  }
}

console.log(readNoteOrDefault('no-such-note.txt'));

try {
  readNoteOrDefault(null);
} catch (error) {
  console.log('rethrown:', error.name, error.code);
}
```

```output
(no note yet)
rethrown: TypeError ERR_INVALID_ARG_TYPE
```

**Line by line.**

1. `fs.readFileSync(path, 'utf8')` reads a whole file as text. For a missing file it throws an `Error` whose `code` is `'ENOENT'`.
2. `error.code === 'ENOENT'` is the one failure we expect, so it becomes a friendly default. `throw error;` re-raises anything else with its original stack trace.
3. Passing `null` is a mistake in *our* code, not a missing file. Node throws a `TypeError` with a different code, our `if` does not match, and the error escapes to the outer `try`.

### Example 5: Shrinking and breadcrumbs on a logic error

**Problem in words.** A user reports: "`largestOf` says the largest of my temperatures is `0`." There is no error message, so this is a logic error.

**Plan.** Reproduce, shrink the input, form a hypothesis, confirm it with a breadcrumb, fix it, and add an assertion.

```js
function largestOf(numbers) {
  let largest = 0;
  for (const number of numbers) {
    if (number > largest) {
      largest = number;
    }
  }
  return largest;
}

console.log(largestOf([4, 9, 2]));
console.log(largestOf([-8, -3, -5, -20]));
console.log(largestOf([-3]));
```

```output
9
0
0
```

The third call is the **smallest input that still fails**. Compare `[3]` (works) with `[-3]` (fails): negative numbers are involved. Hypothesis: `largest` *starts* at `0`, and no negative number is bigger than `0`. A breadcrumb in the loop, `console.log('number:', number, 'largest:', largest);`, would print `number: -3 largest: 0` and confirm it. The fix is to start from the first item, and to refuse an empty array, which has no largest item:

```js
const assert = require('node:assert/strict');

function largestOf(numbers) {
  if (numbers.length === 0) {
    throw new RangeError('largestOf needs at least one number');
  }
  let largest = numbers[0];
  for (const number of numbers) {
    if (number > largest) {
      largest = number;
    }
  }
  return largest;
}

assert.equal(largestOf([4, 9, 2]), 9);
assert.equal(largestOf([-8, -3, -5, -20]), -3);
assert.equal(largestOf([-3]), -3);
assert.throws(() => largestOf([]), { name: 'RangeError' });
console.log('largestOf works');
```

```output
largestOf works
```

**Line by line.**

1. The `if (numbers.length === 0)` guard throws a `RangeError`: an empty array is the right kind of value but has no largest item.
2. `let largest = numbers[0];` starts the champion as a real item, so negative numbers can win.
3. The loop replaces the champion whenever a bigger `number` appears. (The first comparison is `numbers[0]` against itself and changes nothing.)
4. The first three assertions are the cases from the investigation, kept so the bug cannot return unnoticed. The fourth checks the new error.

## F. Manual dry runs

### Dry run 1: try, catch and finally

This traces `readSettings('{"theme": dark')` from Example 1.

| Step | Line that runs | What happens | Printed |
|---|---|---|---|
| 1 | call `readSettings(...)`, enter `try` | the function starts | |
| 2 | `const settings = JSON.parse(text);` | `dark` is not valid JSON: a `SyntaxError` is thrown and the rest of `try` is skipped | |
| 3 | `catch (error)` | the box `error` holds the `SyntaxError` | |
| 4 | `console.log('could not parse:', error.name);` | prints the name | `could not parse: SyntaxError` |
| 5 | `return { theme: 'light' };` | the value is set aside, but the function may not leave yet | |
| 6 | `finally` block | prints | `finished reading` |
| 7 | the function ends | the set-aside value is handed back and the caller prints it | `{ theme: 'light' }` |

### Dry run 2: the alarm climbs the stack

This traces `managerRequests(9)` from Example 3, inside the top-level `try`.

| Step | What happens | Call stack (newest first) | Printed |
|---|---|---|---|
| 1 | the top-level `try` calls `managerRequests(9)`, which enters its own `try` | `managerRequests` | |
| 2 | it calls `clerkFetches(9)`, which prints, then calls `openDrawer(9)` | `openDrawer`, `clerkFetches`, `managerRequests` | `clerk: fetching drawer 9` |
| 3 | `9 > 3`, so `throw new RangeError(...)`. `openDrawer` ends at once. | `clerkFetches`, `managerRequests` | |
| 4 | `clerkFetches` has no `try`, so the alarm ends it too; `clerk: got it` is skipped | `managerRequests` | |
| 5 | `managerRequests` has `try/finally` with no `catch`: `finally` runs, then the alarm keeps going | (leaving) | `manager: tidying up` |
| 6 | the top-level `catch` receives the error | (none) | `boss caught: there is no drawer 9` |

### Dry run 3: why the buggy largestOf returns 0

This traces `largestOf([-8, -3, -5])` with the original code (`let largest = 0;`).

| Step | `number` | `largest` before | `number > largest`? | `largest` after |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | -8 | 0 | `-8 > 0` is false | 0 |
| 2 | -3 | 0 | `-3 > 0` is false | 0 |
| 3 | -5 | 0 | `-5 > 0` is false | 0 |
| return | | | | 0 |

The champion `0` was never an item of the array, so no item could ever beat it. Re-reading the code rarely shows that as clearly as the table does.

## G. Common mistakes

### Mistake 1: Throwing a string

**What you will see.** The error has no useful parts:

```js
try {
  throw 'name is empty';
} catch (error) {
  console.log(typeof error);
  console.log(error.name);
  console.log(error.message);
  console.log(typeof error.stack);
}
```

```output
string
undefined
undefined
undefined
```

**Why.** A string is not an error object. It carries no `name`, no `message` and no `stack`, so tools and callers cannot tell where it came from.

**Fix.** `throw new Error('name is empty');`

### Mistake 2: Building an error and forgetting to throw it

**What you will see.** No error at all, and the program carries on with bad data:

```js
function requireName(name) {
  if (name === '') {
    new Error('name is required');
  }
  return name;
}

console.log('[' + requireName('') + ']');
```

```output
[]
```

**Why.** `new Error(...)` only builds the object. Nothing sounds the alarm until `throw` is written.

**Fix.** `throw new Error('name is required');`

### Mistake 3: An empty catch that hides the failure

**What you will see.** A wrong or missing result, with no message to explain it:

```js
function loadScore(text) {
  try {
    return JSON.parse(text).score;
  } catch (error) {
    // nothing here
  }
}

console.log(loadScore('{"score": 90'));
```

```output
undefined
```

**Why.** The `catch` swallowed the `SyntaxError`, and the function quietly returned `undefined`. The failure is still there, but now invisible.

**Fix.** Decide what the failure should mean: return a clear fallback, throw a clearer error (`throw new Error('score data is damaged', { cause: error })`), or at least report it with `console.error`. A `catch` should do something deliberate.

### Mistake 4: A try block so wide that it hides a typo

**What you will see.** A harmless-looking `0` for every input, even good ones:

```js
function readCount(text) {
  try {
    const count = JSON.parse(text).count;
    return cuont * 2;
  } catch (error) {
    return 0;
  }
}

console.log(readCount('{"count": 5}'));
```

```output
0
```

**Why.** The catch-all was meant for bad JSON, but it also caught the `ReferenceError` from the typo `cuont`. The bug reported itself, and the `catch` threw the report away.

**Fix.** Keep the `try` around only the risky line, and handle only what you expect. Here the typo is also corrected, and a similar typo outside the `try` would now crash loudly instead of printing `0`:

```js
function readCountFixed(text) {
  let data;
  try {
    data = JSON.parse(text);
  } catch (error) {
    if (error.name === 'SyntaxError') {
      return 0;
    }
    throw error;
  }
  return data.count * 2;
}

console.log(readCountFixed('{"count": 5}'));
console.log(readCountFixed('{"count": '));
```

```output
10
0
```

### Mistake 5: Letting a silent value travel

**What you will see.** `NaN` appears far from where it was born:

```js
function priceWithTip(price, tipText) {
  return price + Number(tipText);
}

console.log(priceWithTip(20, '4,5'));
```

```output
NaN
```

**Why.** `Number('4,5')` is `NaN` (a comma is not a decimal point), and `NaN` infects every calculation it touches. Nothing was thrown, so nothing points at `tipText`.

**Fix.** Check at the door, and say what was wrong:

```js
function priceWithTipFixed(price, tipText) {
  const tip = Number(tipText);
  if (Number.isNaN(tip)) {
    throw new TypeError(`tip must be a number, but got "${tipText}"`);
  }
  return price + tip;
}

console.log(priceWithTipFixed(20, '4.5'));
```

```output
24.5
```

### Mistake 6: Gluing an object onto a label

**What you will see.** A debugging line that tells you nothing:

```js
const order = { id: 7, items: 3 };
console.log('order: ' + order);
console.log('order:', order);
console.log('order: ' + JSON.stringify(order));
```

```output
order: [object Object]
order: { id: 7, items: 3 }
order: {"id":7,"items":3}
```

**Why.** The `+` turns the object into text first, and the default text for an object is `[object Object]`.

**Fix.** Pass the object as a separate argument (second line), or turn it into JSON text yourself (third line).

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does this print? Write the order of the lines before you decide.

```js
function openAndRead(shouldFail) {
  console.log('open');
  try {
    console.log('read');
    if (shouldFail) {
      throw new Error('disk problem');
    }
    return 'done';
  } catch (error) {
    console.log('caught', error.message);
    return 'recovered';
  } finally {
    console.log('close');
  }
}

console.log(openAndRead(false));
console.log(openAndRead(true));
```

<details>
<summary>Check your answer</summary>

```output
open
read
close
done
open
read
caught disk problem
close
recovered
```

In the first call nothing throws, so `catch` is skipped: `return 'done'` is set aside, `finally` prints `close`, and only then does the caller print `done`. In the second call the throw skips `return 'done'`, `catch` sets aside `recovered`, and `finally` still prints `close` before the caller sees the value.

</details>

### Guided exercise 2: Add the guards

Complete the function so that it refuses bad input in the right order, then check it with the assertions.

```js
const assert = require('node:assert/strict');

function squareRootOf(number) {
  // TODO: throw a TypeError('number must be a number') unless number is a finite number
  // TODO: throw a RangeError('number must not be negative') when number is below 0
  // TODO: otherwise return Math.sqrt(number)
}

assert.equal(squareRootOf(49), 7);
assert.throws(() => squareRootOf('49'), { name: 'TypeError' });
assert.throws(() => squareRootOf(-1), { name: 'RangeError' });
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function squareRootOf(number) {
  if (!Number.isFinite(number)) {
    throw new TypeError('number must be a number');
  }
  if (number < 0) {
    throw new RangeError('number must not be negative');
  }
  return Math.sqrt(number);
}

assert.equal(squareRootOf(49), 7);
assert.equal(squareRootOf(0), 0);
assert.throws(() => squareRootOf('49'), { name: 'TypeError', message: 'number must be a number' });
assert.throws(() => squareRootOf(-1), { name: 'RangeError', message: 'number must not be negative' });
console.log('squareRootOf works');
```

```output
squareRootOf works
```

The type check comes first, because comparing `'49' < 0` is meaningless. `Number.isFinite` is `false` for text, `NaN` and `Infinity`, so it covers all three. The range check second, then the work.

</details>

### Guided exercise 3: Read the trace

A program stops with this message. Which file and line do you open first, what kind of problem is it, and what do you check next?

```text
/home/dev/grades.js:5
  return scores[index].toFixed(1);
                      ^

TypeError: Cannot read properties of undefined (reading 'toFixed')
    at formatScore (/home/dev/grades.js:5:23)
    at printReport (/home/dev/grades.js:12:5)
    at Object.<anonymous> (/home/dev/grades.js:16:1)
    at Module._compile (node:internal/modules/cjs/loader:1554:14)
```

<details>
<summary>Check your answer</summary>

It is a `TypeError`: `scores[index]` was `undefined`, the classic result of an index past the end of an array. Open `grades.js` line 5 first (the first `at` line from your own file), then look at the caller, `printReport` at line 12, and check which `index` it passes. An off-by-one (`<=` instead of `<`) is the likeliest reason.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They start with kinds of error and reading messages, move through `try/catch/finally`, `throw` and validation, and end with small tools: a retry helper, a mini test runner and a safe calculator.

Suggested pacing: do **Problems 01 to 10**, then re-read sections C2 and C5. Do **11 to 20**, then re-read section G. Use a pencil for **21 to 30**, since several ask you to read stack-trace text. Try **31 to 50** without hints first, and when a test fails, shrink the input before you change any code.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can sort a problem into syntax, runtime or logic error from how and when it shows up.
- [ ] I can read a stack trace aloud: the error name, the message, the first line from my own file and the chain of callers.
- [ ] I can write `try/catch/finally` and say, for a throwing and a non-throwing run, which blocks execute and in what order.
- [ ] I can throw `TypeError`, `RangeError` or `Error` with a message that says what was wrong, what was expected and what arrived.
- [ ] I can guard a function against silent failures: `NaN`, empty text, `undefined` and out-of-range indexes.
- [ ] I can catch the error I expect, handle it, and rethrow every other one.
- [ ] I can check a failure with `assert.throws(() => ..., { name, message })` and explain why the arrow function is needed.
- [ ] I can shrink a failing input and use `console.log` breadcrumbs or a `debugger` pause to locate a logic error.

## K. Revision

### Recap

Errors come in three kinds: **syntax** (the program never starts), **runtime** (it stops with a message) and **logic** (a wrong answer and no message). In a stack trace, read the message, then the first line from your own file. `try/catch/finally` runs risky lines, jumps to `catch` at the first throw, and always runs `finally`. `throw new Error(...)` climbs the call stack until something catches it. Good functions check input at the door and fail early with specific messages, because `NaN`, `undefined` and `Infinity` raise nothing on their own. To find a logic error, reproduce, shrink, print labelled breadcrumbs, assert and trace.

### Rules to remember

- `new Error(...)` only builds the error; `throw` raises it. Always throw `Error` objects, never strings.
- `TypeError` means the wrong kind of value; `RangeError` means the right kind outside the allowed range.
- `finally` always runs, and it runs before a function hands back its value.
- Catch only what you can handle, rethrow the rest with `throw error;`, and keep `try` blocks small.
- Decide on `error.name` or `error.code`, not on message wording.
- `10 / 0`, `Number('abc')`, `Number('')` and out-of-range indexes do not throw: check them yourself.
- Test failures with `assert.throws(() => call(), { name, message })`.
- Debug in this order: reproduce, shrink, label your logs, assert, trace, then change one thing at a time.

### Self-test

**1.** Which of the three kinds of error gives no message, and how do you find it?

<details>
<summary>Answer</summary>

A **logic error**. The program finishes with a wrong answer. You find it by knowing the right answer in advance (work an example by hand) and comparing, which is what `assert` does.

</details>

**2.** In `try { A(); B(); C(); } catch (error) { D(); } finally { F(); }`, `B` throws. Which functions run, and in what order?

<details>
<summary>Answer</summary>

`A`, then `B` (which throws), then `D`, then `F`. `C` is skipped because the rest of the `try` is abandoned at the throw. Code after the whole statement then runs normally.

</details>

**3.** Why is `throw new Error('bad')` better than `throw 'bad'`?

<details>
<summary>Answer</summary>

An `Error` object carries a `name`, a `message` and a `stack` (where it happened and how the program got there). A plain string carries none of these.

</details>

**4.** One of these checks is wrong. Which one, and why?

```text
assert.throws(() => parseAge('abc'), { name: 'Error' });
assert.throws(parseAge('abc'), { name: 'Error' });
```

<details>
<summary>Answer</summary>

The second one. `parseAge('abc')` runs *before* `assert.throws` starts, outside its safety net, so the error crashes the test. The first version hands over a function that `assert.throws` calls inside its own `try/catch`.

</details>

**5.** A trace shows `at formatScore (grades.js:5:23)`, then `at printReport (grades.js:12:5)`, then several `node:internal` lines. Which line do you read first, and which function probably passed the bad value?

<details>
<summary>Answer</summary>

The first line that names your file: `formatScore` at line 5, column 23. The bad value most likely came from its caller, `printReport` at line 12, so check what it passed in. The `node:internal` lines can be skipped.

</details>

**Previous:** [Input and Output](../13-input-and-output/lesson.md) · **Next:** [Phase 1 checkpoint](../../assessments/phase-1-checkpoint.md)
