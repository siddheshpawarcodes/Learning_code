# Test Cases, Edge Cases and Boundary Conditions

> **Phase 2 · Topic 9 of 9 · Level 2 · Estimated time: 9 hours**
> **Prerequisites:** [Basic Recursion Intuition](../08-recursion-intuition/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Every function you have written so far worked on the example in the problem statement. Real programs fail on the inputs nobody wrote down: the empty list, the age exactly on the edge between two prices, the page number one past the end. A function that is right for the example and wrong for the edge is not finished.

This lesson teaches how to **choose** the questions you ask a function, and how to have the computer ask them again whenever you change the code.

- **In real programs.** A shop shows ten items per page, so 100 items need 10 pages, but a careless formula adds an eleventh, empty page. An average of an empty basket prints `NaN` on a receipt. A leap-year rule that forgets 1900 prints a wrong calendar.
- **In data structures and algorithms (DSA).** Every later topic asks: what if the array is empty, has one item, has two items, has duplicates, is already sorted? Binary search, linked lists and two-pointer loops break first at the first item, the last item or the empty case.
- **In interviews and online judges.** Most hidden tests are edge cases. "Wrong answer on test 12" usually means an input you did not imagine.
- **When you make code faster.** You write a slow version you trust, then a fast one, and compare them on well-chosen inputs.

## B. Prerequisites

- Functions, loops, arrays and objects ([Functions](../../01-javascript-fundamentals/09-functions/lesson.md), [Loops](../../01-javascript-fundamentals/07-loops/lesson.md), [Arrays](../../01-javascript-fundamentals/11-arrays-basics/lesson.md), [Objects](../../01-javascript-fundamentals/12-objects-basics/lesson.md)).
- `throw`, `try/catch`, `assert.equal` and `assert.throws` ([Error handling and debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md)).
- Working an example by hand with a trace table ([Pseudocode and dry runs](../01-pseudocode-and-dry-runs/lesson.md)).
- "Best so far" variables and counters ([Counters, accumulators and flags](../02-counters-accumulators-flags/lesson.md)).
- A loop version beside a recursive version of the same function ([Recursion intuition](../08-recursion-intuition/lesson.md)).

## C. Explanation from zero

### C1. What a test case is

A **test case** is one question whose answer you already know: "if I hand the function *this*, it must give back *that*." It has three parts.

- The **input**: what you hand over.
- The **expected result**: the value that must come back, or the kind of error that must be thrown.
- A **name**: a few words saying why the case exists (`exactly 12 years old`).

Think of a driving test. The examiner follows a checklist built from the places where learners go wrong: starting on a hill, reversing round a corner, an emergency stop. A set of test cases is a checklist of the situations where programs go wrong, and **testing** means running the function on each and comparing.

Passing tests proves only that the function survived the questions you thought to ask. Tests can show that a bug exists, never that none exists, so the real skill is choosing questions likely to expose one.

### C2. Where the expected answer comes from

The expected result comes from the **requirement** and your own hand calculation, never from running the function you are testing. If you paste whatever the code printed into the test, the test agrees with the code even when the code is wrong. That is marking your homework by copying your own answers (Mistake 1).

### C3. From a requirement to test cases

Take a small requirement.

> A cinema sells tickets by age. Under 12 pay 5. Ages 12 to 64 pay 9. Ages 65 and over pay 6. An age must be a whole number from 0 to 120. Anything else is refused.

1. **Underline every rule and number.** Here: 12, 64, 65, 0, 120, "whole number", "refused".
2. **Copy the statement's own examples** into cases. They come first, not only.
3. **Find the groups.** A **group** is a set of inputs the function treats the same way. Here: ages 0 to 11, 12 to 64, 65 to 120, and everything outside. Pick one typical input per group.
4. **Find the borders** between groups. Each border becomes boundary cases (C4).
5. **Ask what must be refused** and write one case per kind of bad input.
6. **Walk down the edge-case checklist** (C5) and add what applies.
7. **Work out each expected result by hand,** and name every case.

You do not test every age from 0 to 120. One input per group plus the borders covers every rule with about ten cases.

### C4. Typical, boundary and invalid inputs

Every test input belongs to one of three families.

| Family | Meaning | Cinema example |
|---|---|---|
| **Typical** | an ordinary input well inside a group | 8, 30, 80 |
| **Boundary** | an input on a border, where behaviour changes, or the smallest or largest allowed value | 0, 11, 12, 64, 65, 120 |
| **Invalid** | an input the requirement says to refuse | -1, 121, 7.5, `'30'` |

Think of the sign in a lift: "Maximum 8 people". An inspector does not only ride with 3 people. They try 8, the limit, and check that a 9th person is refused. They also try an empty lift.

Bugs gather on borders because people choose `<` or `<=` by feel. For every border use the **three-point rule**: test the value just below it, on it, and just above it. For the border between children and adults that is 11, 12 and 13. Each point catches a different bug (Mistake 7).

Also **decide which side owns the border**. "Under 12" means 12 belongs to the adults. If a requirement does not say, it has a gap: ask, or write your assumption down as a test.

### C5. The edge-case checklist

Some inputs are edge cases for almost every function.

| Kind of input | Cases to try | What they tend to break |
|---|---|---|
| **Numbers** | `0`, `1`, `-1`, smallest and largest allowed, one step outside them, a decimal, a huge number | `<` versus `<=`, division by zero, signs, results past the safe-integer limit |
| **Text** | `''`, one character, one space, only spaces, spaces at the ends, capitals versus small letters | `text[0]` of an empty text, trimming, case-sensitive comparison |
| **Arrays** | `[]`, one item, two items, all equal, duplicates, negatives, ascending, descending, the key item first or last | loops that assume a first item, comparing neighbours at the ends, `let best = 0` seeds |
| **Ranges and counts** | start equals end, start after end, a step bigger than the range, a count of 0 | fence-post errors, loops that never run or run once too often |
| **Records (objects)** | missing property, extra property, empty object, wrong type in a field | reading `undefined`, `NaN` from `undefined * 2` |

Three habits follow. **Try sizes 0, 1 and 2 first**: tiny inputs are cheap to check by hand and expose most loop mistakes. **Test the first and last position**, where "compare with the neighbour" loops fall off the array. **Test duplicates and already-sorted input** whenever order or equality matters, because a typical-looking list rarely has them.

### C6. Off-by-one errors

An **off-by-one error** is an answer wrong by exactly one: one item too many, one too few, one step early. It is the most common bug in programming, and it has well-known sources.

| Source | Example | Input that exposes it |
|---|---|---|
| `<` versus `<=` | a loop meant to include `limit` stops at `limit - 1` | `limit` of 0 and 1 |
| Counting both ends | the whole numbers from 5 to 9 are 5 numbers, not `9 - 5 = 4` | a range holding one number |
| Fence posts | 3 gaps need 4 posts; 3 items need only 2 commas | lists of 0, 1 and 2 items |
| Zero-based positions | the last index is `length - 1`, not `length` | an empty and a one-item array |
| Exclusive end | `slice(1, 3)` keeps indexes 1 and 2, not 3 | slices that touch the end |

The **fence-post** picture is the one to remember. A fence with 3 panels needs 4 posts, so "one post per panel" is one short, and a comma after every item of a list is one too many. When you see "between" or "gaps", ask whether you are counting the items or the spaces between them.

To hunt an off-by-one, run sizes 0, 1 and 2, then trace the **first** and the **last** trip of the loop by hand, asking "which values does the index take?".

### C7. Edge cases hiding in constraints and in numbers

A **constraint** is a promise about the input, such as `1 <= n <= 1000`. Each constraint hands you two edge cases: the smallest and the largest allowed value. Add their inside neighbours (`1`, `2`, `999`, `1000`) and, when the function must reject bad input, the first value outside (`0`, `1001`). When constraints combine, try the extreme corner: every value smallest, then every value largest, because totals and products are biggest there.

JavaScript's numbers add edge cases of their own.

```js
console.log(Number.MAX_SAFE_INTEGER);
console.log(Number.MAX_SAFE_INTEGER + 1 === Number.MAX_SAFE_INTEGER + 2);
console.log(0.1 + 0.2);
console.log(0.1 + 0.2 === 0.3);
console.log(-5 % 5);
console.log(10 / 0);
```

```output
9007199254740991
true
0.30000000000000004
false
-0
Infinity
```

- Whole numbers are exact only up to `Number.MAX_SAFE_INTEGER`, about nine quadrillion. Above it, two different sums can print as the same number (line 2).
- Decimals are stored in binary and are slightly off, so compare them with a small allowed difference, never `===` (lines 3 and 4).
- `-5 % 5` is **negative zero**. It prints `-0`, equals `0` under `===`, and still fails `assert.equal(-5 % 5, 0)`, because `assert.equal` treats `-0` and `0` as different values.
- Dividing by zero does not crash. It gives `Infinity`, which then travels silently.

### C8. Invalid input: refuse clearly

A function must decide, in writing, what it does with input it cannot handle. For a mistake by the *caller* the usual answer is to **refuse**: throw an error whose message says what was wrong, what was expected and what arrived, for example `age must be a whole number from 0 to 120, but got 121`. Use `TypeError` for the wrong kind of value and `RangeError` for the right kind outside its range.

Every guard clause needs its **own test**, checking the error name and message. Check the *type* before the *range*, because `'30' < 0` means nothing.

The other honest choice is a **defined answer**, such as "the longest word of an empty list is the empty text". What is not acceptable is leaving the case undefined, so that a `NaN` or `undefined` escapes and surfaces three functions later.

### C9. Many cases, one runner

`assert.equal` stops the program at the first wrong answer, which is a poor report when five cases are wrong. A **test runner** is a function that runs every case, catches each failure and returns a summary. It needs three decisions.

1. **What a case looks like.** A plain object `{ name, args, expected }`, where `args` is an array of the arguments to pass.
2. **What counts as failure.** A wrong answer, and also a crash inside the function, reported as `threw TypeError`.
3. **What it returns.** A report object `{ passed, failed, failures }`, not printed text, so the runner can be tested and reused. Printing is a separate, later step.

Professional tools do the same job with more features. Writing the small version shows you what they do.

### C10. A second opinion: the slower trusted version

You cannot list the right answer for hundreds of inputs by hand. Instead write a **trusted version**: a way to compute the same answer so plain that it is almost certainly right, even if slow. A loop instead of a formula. Trying every divisor instead of stopping at the square root. A built-in such as `n.toString(2)` to check your own binary conversion. Then run both on many inputs and look for the first disagreement.

- **Exhaustive check.** For small whole-number inputs, test *every* input in a range such as 0 to 1000. Most bugs show on small inputs, so this beats ten hand-picked cases.
- **Seeded random check.** For larger inputs, use a **seeded** random generator: one that gives the same numbers whenever it starts from the same **seed** (a starting number). A failure can then be repeated exactly.
- **Property check.** With no trusted version, test something that must always hold: a sorted result has the input's length; reversing twice gives the original; converting a number to text and back gives the same number.

If both versions share one misunderstanding of the requirement they agree and are both wrong, so keep a few hand-computed cases too. When they disagree, one is wrong, and the smallest disagreeing input is the best clue.

## D. Syntax and rules

### D1. The assert toolkit

```js
const assert = require('node:assert/strict');
```

| Call | Passes when | Notes |
|---|---|---|
| `assert.equal(actual, expected, message)` | the two are the same value | `NaN` equals `NaN`; `-0` does **not** equal `0`; two arrays are equal only if they are the very same array |
| `assert.deepEqual(actual, expected)` | arrays or objects hold the same contents in the same order | `[1, 2]` and `[2, 1]` differ |
| `assert.notEqual(actual, other)` | the values differ | for "this must have changed" |
| `assert.ok(condition, message)` | `condition` is truthy | for yes/no checks such as `Number.isInteger(x)` |
| `assert.throws(() => call(), { name, message })` | the call throws a matching error | wrap the call in an arrow function so `assert` can run it inside its own safety net |

The optional `message` is shown when the check fails. Passing the case name there gives "exactly 12: expected 9 but got 5" instead of an anonymous mismatch. A failing check throws an `AssertionError`, an ordinary error whose `name` is `'AssertionError'`, so a runner can catch it.

### D2. A test table and the three dots

A **test table** is an array of case objects run by one loop. Adding a case is one new line, and the loop never changes.

```js
const cases = [
  { name: 'typical child', args: [8], expected: 5 },
  { name: 'exactly 12', args: [12], expected: 9 },
];
```

To call a function with an array of arguments, write three dots before the array: `fn(...testCase.args)`. The dots **spread** the array into separate arguments. They are the same three dots you used to copy objects with `{ ...card }`.

```js
function add(first, second) {
  return first + second;
}

const args = [3, 4];
console.log(add(...args));
console.log(Math.max(...[3, 9, 4]));
```

```output
7
9
```

`add(...args)` means `add(3, 4)`, and `Math.max(...[3, 9, 4])` means `Math.max(3, 9, 4)`. With this one runner can test functions of any number of parameters.

### D3. Number helpers for edge cases

| Tool | Answers |
|---|---|
| `Number.isInteger(x)` | is `x` a whole number? (`false` for `'5'`, `NaN`, `2.5`) |
| `Number.isSafeInteger(x)` | is `x` a whole number small enough to be exact? |
| `Object.is(x, -0)` | is `x` negative zero? (`x === 0` cannot tell) |
| `Math.abs(a - b) <= tolerance` | are two decimals close enough? |
| `((a % n) + n) % n` | the remainder as a value from `0` to `n - 1`, even for a negative `a` |

### D4. Rules and their reasons

1. **Expected values come from the requirement,** so a wrong function cannot approve itself.
2. **One reason per case, with a name that states it,** so a failing name tells you what broke.
3. **Test both sides of every border,** and sizes 0, 1 and 2 for anything that loops over its input.
4. **Every guard clause has a test** of the error name and message.
5. **Run all cases from a table,** so one failure never hides the others, and make the runner complain when it ran nothing (Mistake 6).
6. **Use seeded randomness, never real randomness,** so a failing run can be repeated.

## E. Code examples

Each example states the problem, the plan, the code, the verified output and a line-by-line explanation. The same ideas, with checks, are collected in [examples.js](./examples.js).

### Example 1: From a requirement to a test table

**Problem in words.** Implement the cinema rule from C3 and test it with typical, boundary and invalid cases.

**Plan.** Write the guards first (type, then range), then the three price groups. Put valid and invalid cases in two tables, with one loop each.

```js
const assert = require('node:assert/strict');

function ticketPrice(age) {
  if (typeof age !== 'number') {
    throw new TypeError(`age must be a number, but got ${typeof age}`);
  }
  if (!Number.isInteger(age) || age < 0 || age > 120) {
    throw new RangeError(`age must be a whole number from 0 to 120, but got ${age}`);
  }
  if (age < 12) {
    return 5;
  }
  if (age < 65) {
    return 9;
  }
  return 6;
}

const validCases = [
  { name: 'typical child', age: 8, expected: 5 },
  { name: 'typical adult', age: 30, expected: 9 },
  { name: 'typical senior', age: 80, expected: 6 },
  { name: 'lowest age allowed', age: 0, expected: 5 },
  { name: 'just below 12', age: 11, expected: 5 },
  { name: 'exactly 12', age: 12, expected: 9 },
  { name: 'just below 65', age: 64, expected: 9 },
  { name: 'exactly 65', age: 65, expected: 6 },
  { name: 'highest age allowed', age: 120, expected: 6 },
];

for (const testCase of validCases) {
  assert.equal(ticketPrice(testCase.age), testCase.expected, testCase.name);
}
console.log(`${validCases.length} valid cases passed`);

const invalidCases = [
  { name: 'below the lowest age', age: -1, errorName: 'RangeError' },
  { name: 'above the highest age', age: 121, errorName: 'RangeError' },
  { name: 'not a whole number', age: 7.5, errorName: 'RangeError' },
  { name: 'text instead of a number', age: '30', errorName: 'TypeError' },
];

for (const testCase of invalidCases) {
  assert.throws(() => ticketPrice(testCase.age), { name: testCase.errorName }, testCase.name);
}
console.log(`${invalidCases.length} invalid cases refused`);
```

```output
9 valid cases passed
4 invalid cases refused
```

**Line by line.**

1. The `typeof` guard comes first, so text never reaches the numeric comparisons. `Number.isInteger` rejects `7.5` and `NaN`; the two comparisons reject `-1` and `121`.
2. `age < 12` is tested before `age < 65`, so the second test only has to ask about the upper border.
3. `validCases` holds three typical cases (one per group) and six boundary cases (both ends of every group, with 11 and 64 as the "just below" points).
4. `assert.equal(..., testCase.name)` passes the name as the failure message.
5. `assert.throws(() => ticketPrice(testCase.age), ...)` wraps the call in an arrow function. Here we check only the error `name`; a stricter test would also check `message`.

### Example 2: A tiny test runner

**Problem in words.** Write `runTests(fn, cases)` that runs every case and reports all failures. Use it to expose a boundary bug in a copy of `ticketPrice` that says `age <= 12`, and show what happens when the function crashes.

**Plan.** Call `fn(...args)` inside `try/catch` for each case: a throw is a failure. Otherwise compare with `assert.deepEqual`, asked as a yes/no question by a helper `isSame`. Collect the results in a report.

```js
const assert = require('node:assert/strict');

function isSame(actual, expected) {
  try {
    assert.deepEqual(actual, expected);
    return true;
  } catch (error) {
    return false;
  }
}

function show(value) {
  if (typeof value === 'number' || value === undefined) {
    return String(value);
  }
  return JSON.stringify(value);
}

function runTests(fn, cases) {
  const report = { passed: 0, failed: 0, failures: [] };
  for (const testCase of cases) {
    let actual;
    try {
      actual = fn(...testCase.args);
    } catch (error) {
      report.failed += 1;
      report.failures.push(`${testCase.name}: threw ${error.name}`);
      continue;
    }
    if (isSame(actual, testCase.expected)) {
      report.passed += 1;
    } else {
      report.failed += 1;
      report.failures.push(`${testCase.name}: expected ${show(testCase.expected)} but got ${show(actual)}`);
    }
  }
  return report;
}

// A version with a boundary bug: it uses <= where the rule says "under 12".
function ticketPriceBuggy(age) {
  if (age <= 12) {
    return 5;
  }
  if (age < 65) {
    return 9;
  }
  return 6;
}

const cases = [
  { name: 'typical child', args: [8], expected: 5 },
  { name: 'typical adult', args: [30], expected: 9 },
  { name: 'typical senior', args: [80], expected: 6 },
  { name: 'just below 12', args: [11], expected: 5 },
  { name: 'exactly 12', args: [12], expected: 9 },
  { name: 'exactly 65', args: [65], expected: 6 },
];

const report = runTests(ticketPriceBuggy, cases);
console.log(`passed: ${report.passed}, failed: ${report.failed}`);
for (const failure of report.failures) {
  console.log(failure);
}

function firstLetterUpper(text) {
  return text[0].toUpperCase();
}

const crashReport = runTests(firstLetterUpper, [{ name: 'empty text', args: [''], expected: '' }]);
console.log(crashReport.failures[0]);
```

```output
passed: 5, failed: 1
exactly 12: expected 9 but got 5
empty text: threw TypeError
```

**Line by line.**

1. `isSame` turns `assert.deepEqual`, which throws on a mismatch, into a function that answers `true` or `false`.
2. `show` prints numbers and `undefined` with `String`, and everything else with `JSON.stringify`, so text shows in quotes.
3. `let actual;` sits **outside** the `try`, so the code after the `try` can still read it.
4. If `fn` throws, we count a failure, store `threw` plus the error name, and `continue`. One crash does not stop the run.
5. Only `exactly 12` fails. The typical cases cannot see a bug that sits on a border.
6. `firstLetterUpper('')` reads `''[0]`, which is `undefined`, and `undefined.toUpperCase()` throws. The runner reports it.

### Example 3: Hunting an off-by-one with sizes 0, 1 and 2

**Problem in words.** `joinWithCommas(items)` should return the items separated by commas with no comma at the end: `['a', 'b']` becomes `'a,b'`. A first attempt adds a comma after every item. Find the bug with small sizes, then fix it.

**Plan.** Run sizes 0 to 3 and look at the results. Then use the fence-post idea: put the comma *before* every item except the first.

```js
function joinWithCommas(items) {
  let text = '';
  for (let index = 0; index < items.length; index += 1) {
    text += items[index] + ',';
  }
  return text;
}

console.log(JSON.stringify(joinWithCommas([])));
console.log(JSON.stringify(joinWithCommas(['a'])));
console.log(JSON.stringify(joinWithCommas(['a', 'b'])));
console.log(JSON.stringify(joinWithCommas(['a', 'b', 'c'])));
```

```output
""
"a,"
"a,b,"
"a,b,c,"
```

Size 0 is right, and every other size has one comma too many. Three items have only two gaps, but the code adds three commas. The fix:

```js
const assert = require('node:assert/strict');

function joinWithCommas(items) {
  let text = '';
  for (let index = 0; index < items.length; index += 1) {
    if (index > 0) {
      text += ',';
    }
    text += items[index];
  }
  return text;
}

assert.equal(joinWithCommas([]), '');
assert.equal(joinWithCommas(['a']), 'a');
assert.equal(joinWithCommas(['a', 'b']), 'a,b');
assert.equal(joinWithCommas(['a', 'b', 'c']), 'a,b,c');
console.log('joinWithCommas works for sizes 0 to 3');
```

```output
joinWithCommas works for sizes 0 to 3
```

**Line by line.**

1. `JSON.stringify` adds the quotes, so the trailing comma and the empty text are visible.
2. The first version adds a comma `items.length` times, but there are only `items.length - 1` gaps.
3. In the fix, `if (index > 0)` skips the comma before the first item, so commas are added `items.length - 1` times, and none for an empty list.
4. The four assertions stay in the file so the bug cannot return unnoticed.

### Example 4: A fast formula against a slow trusted loop

**Problem in words.** A friend offers a formula for `1 + 2 + ... + limit`. Check it against the plain loop on every limit from 0 to 100.

**Plan.** The loop is the trusted version, because it adds exactly what the requirement says. Write `firstDisagreement(fast, trusted, low, high)` that tries every input and returns the first one where the two differ, or `null`.

```js
function sumUpToSlow(limit) {
  let total = 0;
  for (let number = 1; number <= limit; number += 1) {
    total += number;
  }
  return total;
}

function sumUpToFast(limit) {
  return (limit * (limit - 1)) / 2;
}

function firstDisagreement(fast, trusted, low, high) {
  for (let input = low; input <= high; input += 1) {
    if (fast(input) !== trusted(input)) {
      return { input: input, fast: fast(input), trusted: trusted(input) };
    }
  }
  return null;
}

console.log(firstDisagreement(sumUpToFast, sumUpToSlow, 0, 100));

function sumUpToFixed(limit) {
  return (limit * (limit + 1)) / 2;
}

console.log(firstDisagreement(sumUpToFixed, sumUpToSlow, 0, 100));
```

```output
{ input: 1, fast: 0, trusted: 1 }
null
```

**Line by line.**

1. `sumUpToSlow` adds one number at a time, so it is easy to believe. It is slow for huge limits, but we only use it to check.
2. `sumUpToFast` has an off-by-one: the formula needs `limit + 1`, not `limit - 1`.
3. For `limit` 0 the fast version gives `-0`, and `-0 !== 0` is `false`, so nothing is reported. The first real disagreement is 1: the fast version gives 0, the loop gives 1.
4. After the fix nothing disagrees and the answer is `null`: all 101 inputs agree, which is far stronger evidence than three hand-picked cases.

## F. Manual dry runs

### Dry run 1: the runner on five cases

This traces `runTests(ticketPriceBuggy, cases)` on the first five cases of Example 2. The report starts as `{ passed: 0, failed: 0, failures: [] }`.

| Step | Case | `actual` | Expected | Same? | `passed` | `failed` |
|---|---|---|---|---|---|---|
| 1 | typical child (8) | 5 | 5 | yes | 1 | 0 |
| 2 | typical adult (30) | 9 | 9 | yes | 2 | 0 |
| 3 | typical senior (80) | 6 | 6 | yes | 3 | 0 |
| 4 | just below 12 (11) | 5 | 5 | yes | 4 | 0 |
| 5 | exactly 12 (12) | 5 | 9 | **no** | 4 | 1 |

At step 5 the text `exactly 12: expected 9 but got 5` is pushed onto `failures`, and the runner carries on with `exactly 65`, which passes. A plain `assert.equal` would have stopped the whole program at step 5.

### Dry run 2: the comma bug on sizes 0, 1 and 2

This traces the first (buggy) `joinWithCommas`.

| Input | Loop trips (`index`) | `text` after each trip | Returned | Correct |
|---|---|---|---|---|
| `[]` | none | `''` | `''` | `''` |
| `['a']` | 0 | `'a,'` | `'a,'` | `'a'` |
| `['a', 'b']` | 0, 1 | `'a,'`, `'a,b,'` | `'a,b,'` | `'a,b'` |

Every non-empty input gets one comma per item, but has one fewer gap than items. Size 0 passed only because the loop never ran.

## G. Common mistakes

### Mistake 1: Copying the expected value from the code's own output

**What you will see.** A test that passes while the function is wrong.

```js
function averageOf(numbers) {
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  return total / (numbers.length + 1);
}

console.log(averageOf([2, 4, 6]));
```

```output
3
```

**Why.** The average of 2, 4 and 6 is 4 (12 divided by 3 items). The function printed 3 because it divides by `length + 1`. Writing `assert.equal(averageOf([2, 4, 6]), 3)` makes the test approve the bug for ever.

**Fix.** Work out the answer by hand from the requirement first, then compare. The expected value is what you trust, and the function is what you doubt.

### Mistake 2: Testing only the example from the statement

**What you will see.** Every test passes and users still report wrong answers.

```js
function isLeapYear(year) {
  return year % 4 === 0;
}

console.log(isLeapYear(2024));
console.log(isLeapYear(1900));
```

```output
true
true
```

The requirement says a century year counts only when divisible by 400, so the first answer (2024) is right and the second (1900) is wrong.

**Why.** `1900 % 4 === 0` is `true`. The example year 2024 hides the bug, and only a case chosen on purpose (a century year) exposes it.

**Fix.** Add cases from the rules, not only from the example: 1900 (century, not leap), 2000 (century divisible by 400, leap) and 2023 (ordinary, not leap).

### Mistake 3: Using `assert.equal` on arrays and objects

**What you will see.** A failing test whose two sides look identical.

```js
const assert = require('node:assert/strict');

try {
  assert.equal([1, 2], [1, 2]);
} catch (error) {
  console.log(error.name);
}
assert.deepEqual([1, 2], [1, 2]);
console.log('deepEqual passes');
```

```output
AssertionError
deepEqual passes
```

**Why.** `assert.equal` asks "are these the same array?", not "do these hold the same items?". Two separate arrays are two different things.

**Fix.** Use `assert.deepEqual` for arrays and objects.

### Mistake 4: Comparing decimals with `===`

**What you will see.** `0.1 + 0.2` fails against `0.3`.

**Why.** Decimals are stored in binary and are slightly off (section C7).

**Fix.** Compare with a tolerance: `Math.abs(actual - expected) <= 0.000001`. Or avoid decimals: keep money in whole cents and convert only when printing.

### Mistake 5: Negative zero fails `assert.equal`

**What you will see.** A remainder that "equals 0" yet fails a test.

```js
const assert = require('node:assert/strict');

const remainder = -4 % 2;
console.log(remainder === 0);
console.log(Object.is(remainder, -0));

try {
  assert.equal(remainder, 0);
} catch (error) {
  console.log(error.name);
}
```

```output
true
true
AssertionError
```

**Why.** `-4 % 2` takes the sign of the left side, so the result is `-0`. The operator `===` ignores the sign of zero, but strict `assert.equal` does not.

**Fix.** Make the function return a plain `0`, for example `((a % n) + n) % n`, or add `+ 0` to the result (`-0 + 0` is `0`).

### Mistake 6: A test run that tested nothing

**What you will see.** A green report with no cases in it.

```js
function runTestsNaive(fn, cases) {
  let failed = 0;
  for (const testCase of cases) {
    if (fn(...testCase.args) !== testCase.expected) {
      failed += 1;
    }
  }
  return failed;
}

console.log(runTestsNaive(Math.abs, []));
```

```output
0
```

**Why.** With an empty table the loop never runs, and "0 failed" looks like success. A misspelled table name, a filter that removes every case, or a forgotten call all end the same way.

**Fix.** Report how many cases **ran** (`passed + failed`), and make the runner throw an error when the table is empty.

### Mistake 7: Testing a border on one side only

**What you will see.** A boundary test that passes while the border is still wrong. Rule: "under 12 pays 5". Two buggy conditions, tried on 11, 12 and 13:

| Condition in the code | 11 (should be 5) | 12 (should be 9) | 13 (should be 9) | Caught by |
|---|---|---|---|---|
| correct: `age < 12` | 5 | 9 | 9 | nothing to catch |
| bug A: `age <= 12` | 5 | **5** | 9 | the case on the border (12) |
| bug B: `age < 11` | **9** | 9 | 9 | the case just below (11) |

**Why.** A bug that moves the border by one is caught only on the side where it moved. Testing 12 alone misses bug B, and testing 11 alone misses bug A.

**Fix.** Use the three-point rule on every border.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Boundary cases from a rule

A shop says: "Delivery is free when the basket total is 50 or more. A basket total is a whole number from 0 to 1000." List the inputs you would test and the expected result for each (`'free'` or `'paid'`).

<details>
<summary>Check your answer</summary>

```text
Input   Why                       Expected
0       lowest total allowed      paid
25      typical, paid group       paid
49      just below the border     paid
50      exactly on the border     free
51      just above the border     free
500     typical, free group       free
1000    highest total allowed     free
```

The border is 50, so the three-point rule gives 49, 50 and 51. The constraint gives the two extremes, 0 and 1000. If bad input must be refused, add -1 and 1001 as invalid cases.

</details>

### Guided exercise 2: Predict the report

This function is meant to say whether a year is a leap year: "divisible by 4, except centuries, which count only when divisible by 400". Which of the five cases fail? Decide before you run anything.

```js
function isLeapYearBuggy(year) {
  return year % 4 === 0;
}

const cases = [
  { name: 'ordinary leap year', year: 2024, expected: true },
  { name: 'ordinary year', year: 2023, expected: false },
  { name: 'century that is not a leap year', year: 1900, expected: false },
  { name: 'century divisible by 400', year: 2000, expected: true },
  { name: 'next century', year: 2100, expected: false },
];
```

<details>
<summary>Check your answer</summary>

```js
function isLeapYearBuggy(year) {
  return year % 4 === 0;
}

const cases = [
  { name: 'ordinary leap year', year: 2024, expected: true },
  { name: 'ordinary year', year: 2023, expected: false },
  { name: 'century that is not a leap year', year: 1900, expected: false },
  { name: 'century divisible by 400', year: 2000, expected: true },
  { name: 'next century', year: 2100, expected: false },
];

for (const testCase of cases) {
  if (isLeapYearBuggy(testCase.year) !== testCase.expected) {
    console.log(testCase.name);
  }
}
```

```output
century that is not a leap year
next century
```

The function ignores the century rule. 1900 and 2100 are divisible by 4 but not by 400, so it wrongly says `true`. The other three cases agree with the correct rule by accident, which is why the two century cases earn their place in the table.

</details>

### Guided exercise 3: Find the off-by-one

`countNumbersBetween(low, high)` should count the whole numbers from `low` to `high`, both included. Which case exposes the bug in this version, what does it return there, and how do you fix it?

```js
function countNumbersBetween(low, high) {
  return high - low;
}
```

<details>
<summary>Check your answer</summary>

"Both ends included" means 5 to 9 holds 5 numbers, but `9 - 5` is 4, so the function is one short for every input. The sharpest case is `low === high`: `countNumbersBetween(5, 5)` must be 1 (the single number 5), and the function returns 0. The fix is `return high - low + 1;`. After it, `(5, 9)` gives 5 and `(5, 5)` gives 1. If `low` can exceed `high`, also decide the answer (probably 0) and test it.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They begin with boundary values and first assertions, move through off-by-one repairs, validation and test tables, and end with test runners, comparisons against trusted versions, property checks and a small test-suite builder. Each has three hints, a starter and a solution with its own tests.

Suggested pacing: do **Problems 01 to 10**, then re-read C4 and C5. Do **11 to 20**, then re-read C6 and section G. Take **21 to 30** with a pencil, writing expected values by hand before you run anything. Try **31 to 50** without hints first, and when a comparison fails, find the smallest disagreeing input before you change any code.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can turn a written requirement into groups of inputs and choose one typical case per group.
- [ ] I can list the three-point boundary cases (just below, on, just above) for any border in a rule.
- [ ] I can name the edge cases for numbers, text, arrays and ranges: empty, one item, two items, zero, negative, duplicates, sorted and reversed.
- [ ] I can find an off-by-one error by running sizes 0, 1 and 2 and tracing the first and last loop trips by hand.
- [ ] I can derive edge cases from a constraint such as `1 <= n <= 1000`, including the extreme corner for totals.
- [ ] I can write a guard clause with a clear message and an `assert.throws` test that checks its name and message.
- [ ] I can write a test table of `{ name, args, expected }` objects and a runner that returns `{ passed, failed, failures }`.
- [ ] I can check a fast function against a slower trusted one on every small input and read the smallest disagreement.
- [ ] I can explain why `assert.equal` fails for `[1]` against `[1]` and for `-0` against `0`.

## K. Revision

### Recap

A test case is an input, an expected result worked out by hand, and a name. Group inputs by how the function treats them, pick one typical case per group, and test every border on three points. Add the checklist edges (empty, one, two, zero, negative, duplicates, sorted, large) and hunt off-by-one errors with sizes 0, 1 and 2. Refuse bad input with a clear error and test every guard. Run a table of cases through a runner that reports all failures, and check a fast function against a slow trusted one.

### Rules to remember

- Expected values come from the requirement, never from the code under test.
- Test each border on three points, and try sizes 0, 1 and 2 first.
- A constraint gives two free edge cases: its smallest and largest allowed value.
- `assert.deepEqual` compares contents. Strict `assert.equal` fails for equal-looking arrays and for `-0` against `0`.
- Compare decimals with a tolerance, not `===`.
- A runner collects all failures, counts crashes as failures, and complains when it ran nothing.
- A slow trusted version plus an exhaustive check on small inputs finds bugs that hand-picked cases miss.

### Self-test

**1.** A requirement says "orders of 100 or more get 10 percent off". Which three order totals test the border?

<details>
<summary>Answer</summary>

99, 100 and 101. 99 gets no discount, and 100 and 101 both get it. Testing 100 alone would miss a bug that moved the border to 101.

</details>

**2.** Why must the expected value not come from running the function?

<details>
<summary>Answer</summary>

If the function is wrong, its output is wrong too, and copying it into the test makes the test approve the bug. The expected value must come from the requirement and a hand calculation.

</details>

**3.** `joinWithCommas(['a', 'b', 'c'])` returns `'a,b,c,'`. Which small inputs show the pattern, and what is the mistake?

<details>
<summary>Answer</summary>

Sizes 0, 1 and 2: `[]` gives `''` (correct), `['a']` gives `'a,'` and `['a', 'b']` gives `'a,b,'`. The code adds a comma after every item, but there is one fewer gap than items (a fence-post error). Add the comma before every item except the first.

</details>

**4.** Why does `assert.equal(-4 % 2, 0)` fail, and how do you make it pass?

<details>
<summary>Answer</summary>

`-4 % 2` is `-0`, and strict `assert.equal` treats `-0` and `0` as different values even though `-0 === 0` is `true`. Make the function return a plain `0`, for example `((a % n) + n) % n`, or add `+ 0` to the result.

</details>

**5.** A fast function and a slow trusted one agree on ten hand-picked inputs. Why is that not enough, and what do you do next?

<details>
<summary>Answer</summary>

Hand-picked inputs reflect what you already thought of, and the bug may sit in a case you did not imagine. Run both on every input of a small range, or on many seeded random inputs, and study the smallest disagreeing input. Keep a few hand-computed cases too, in case both versions misread the requirement in the same way.

</details>

**Previous:** [Basic Recursion Intuition](../08-recursion-intuition/lesson.md) · **Next:** [Phase 2 checkpoint](../../assessments/phase-2-checkpoint.md)
