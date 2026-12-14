# Phase 1 Checkpoint: JavaScript Fundamentals

> **Time:** about 90 minutes · **Pass mark:** 36 out of 45 points, and every coding task attempted
> **Covers:** all 14 topics of [Phase 1](../01-javascript-fundamentals/README.md)
> **Back to:** [all assessments](phase-assessments.md)

## How this checkpoint works

1. Do **Part A** on paper without looking at the lessons. Write each answer in your own words, and when a question asks what some code prints, write your prediction first.
2. Do **Part B** in your editor and terminal. Save each task in its own file (for example `my-practice/phase-1/task-1.js`), write your own tests from the examples, and run them with `node`.
3. Only then open the [answer key](#answer-key) and mark yourself.
4. Be honest when marking. The point is to find out what to revisit before Phase 2 builds on it.

## Part A: Knowledge check (15 points, 1 point each)

1. What happens when you run `const x = 5; x = 6;`? What would you write instead if the value must change?
2. What does `typeof null` print, and why is `0.1 + 0.2 === 0.3` false?
3. What do `Number('')`, `Number('abc')`, `'5' + 3` and `'5' - 3` give?
4. What do `7 % 3`, `-7 % 3`, `2 ** 3` and `null ?? 'x'` give?
5. What do `'hello'.slice(1, 3)`, `'abc'.at(-1)` and `` `${1 + 2}!` `` give?
6. Why is `if (x = 5)` almost always a bug? What does a `switch` case do if it has no `break`?
7. How many times does the body of `for (let i = 1; i <= 10; i += 3)` run, and with which values of `i`?
8. An outer loop runs 4 times and, inside it, an inner loop runs 5 times. How many times does the inner body run in total?
9. What is the difference between `return` and `console.log`? What does a function without a `return` statement give back?
10. Where is a variable declared with `let` inside an `if { ... }` block visible? What is `x => x * 2` shorthand for?
11. Which of `push` and `slice` changes the array it is called on? What does `[1, 2, 3].push(4)` give back?
12. What is the difference between `obj.key` and `obj[key]`? What does `Object.keys(obj)` return?
13. How do you turn the text `'3 4 5'` into the array of numbers `[3, 4, 5]`?
14. What do `try`, `catch` and `finally` each do? Which part of an error message and stack trace do you read first?
15. You see `TypeError: Cannot read properties of undefined (reading 'name')`. What does it mean, and where do you start looking?

## Part B: Coding tasks (30 points, 5 points each)

For every task, write your own tests first, using the examples given, and run them with `node:assert/strict`.

### Task 1: Describe an order

Write `describeOrder(item, quantity, unitPrice)` that returns a text such as `3 x pen = 4.50`: the quantity, the letter `x`, the item name, an equals sign, and the total price with exactly two decimals.

```text
describeOrder('pen', 3, 1.5)   ->  '3 x pen = 4.50'
describeOrder('ruler', 1, 2)   ->  '1 x ruler = 2.00'
```

### Task 2: Grade letter with validation

Write `gradeLetter(score)`: 90 or more is `'A'`, 80 or more `'B'`, 70 or more `'C'`, 60 or more `'D'`, anything lower `'F'`. If `score` is not a number between 0 and 100 (inclusive), throw a `RangeError`.

```text
gradeLetter(95)     ->  'A'
gradeLetter(89.5)   ->  'B'
gradeLetter(59)     ->  'F'
gradeLetter(101)    ->  throws RangeError
gradeLetter('85')   ->  throws RangeError   (it is text, not a number)
```

### Task 3: Count the pairs

Write `countPairsWithSum(n, target)` that counts the pairs of whole numbers `a` and `b` with `1 <= a < b <= n` and `a + b === target`. Use loops, not a formula.

```text
countPairsWithSum(10, 11)   ->  5      (1+10, 2+9, 3+8, 4+7, 5+6)
countPairsWithSum(4, 100)   ->  0
countPairsWithSum(1, 2)     ->  0
```

### Task 4: Summarise a list

Write `summarize(numbers)` that takes an array of numbers and returns an object with the properties `min`, `max`, `total` and `average`. If the array is empty, throw a `RangeError`. Do not use `Math.min`, `Math.max` or `reduce`: write the loop yourself.

```text
summarize([4, 8, 6])    ->  { min: 4, max: 8, total: 18, average: 6 }
summarize([5])          ->  { min: 5, max: 5, total: 5, average: 5 }
summarize([])           ->  throws RangeError
```

### Task 5: Group words by length

Write `groupByLength(words)` that takes an array of words and returns an object whose keys are word lengths and whose values are arrays of the words with that length, in the original order.

```text
groupByLength(['a', 'bb', 'c', 'dd', 'eee'])   ->  { 1: ['a', 'c'], 2: ['bb', 'dd'], 3: ['eee'] }
groupByLength([])                              ->  {}
```

### Task 6: Parse and add

Write `parseAndSum(text)` where `text` is a line of values separated by commas, for example `'3, 4, x, 5'`. Add up every value that is a valid number, and ignore anything that is empty or not a number. Spaces around a value do not matter.

```text
parseAndSum('3, 4, x, 5')   ->  12
parseAndSum(' 2.5 ,2.5')    ->  5
parseAndSum('')             ->  0
parseAndSum('a,b')          ->  0
```

## Scoring and pass criteria

- **Part A:** 1 point per question answered correctly in substance.
- **Part B:** 5 points per task: 2 for giving the right result on all the examples, 2 for handling the edge cases the task mentions or implies (empty input, boundaries, invalid input), 1 for being able to explain, line by line, how it works.
- **Pass:** 36 or more points out of 45, with every coding task attempted.

### If you did not pass

| If you lost points on | Revisit |
|---|---|
| Question 1; Task 1 | [Values, Literals, Expressions and Variables](../01-javascript-fundamentals/01-values-and-variables/lesson.md) |
| Question 2 | [Primitive Data Types](../01-javascript-fundamentals/02-primitive-data-types/lesson.md) |
| Question 3; Task 6 | [Type Conversion and Coercion](../01-javascript-fundamentals/03-type-conversion-and-coercion/lesson.md) |
| Question 4 | [Operators](../01-javascript-fundamentals/04-operators/lesson.md) |
| Question 5; Task 1 | [Strings and Template Literals](../01-javascript-fundamentals/05-strings-and-template-literals/lesson.md) |
| Question 6; Task 2 | [Conditional Statements](../01-javascript-fundamentals/06-conditionals/lesson.md) |
| Question 7; Task 3 | [Loops](../01-javascript-fundamentals/07-loops/lesson.md) |
| Question 8; Task 3 | [Nested Loops](../01-javascript-fundamentals/08-nested-loops/lesson.md) |
| Question 9; Tasks 1-6 (if the function itself was the problem) | [Functions](../01-javascript-fundamentals/09-functions/lesson.md) |
| Question 10 | [Scope and Arrow Functions](../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md) |
| Question 11; Tasks 4, 5 | [Arrays and Array Operations](../01-javascript-fundamentals/11-arrays-basics/lesson.md) |
| Question 12; Tasks 4, 5 | [Objects and Object Properties](../01-javascript-fundamentals/12-objects-basics/lesson.md) |
| Question 13; Task 6 | [Input and Output](../01-javascript-fundamentals/13-input-and-output/lesson.md) |
| Questions 14, 15; Tasks 2, 4 | [Error Handling and Debugging](../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md) |

Re-read the lesson's "Common mistakes", redo problems 21-40 of the topic without hints, wait a couple of days, and retake only the questions you missed.

## Answer Key

### Part A answers

1. A `TypeError: Assignment to constant variable.` A `const` name cannot be pointed at a new value. Declare it with `let` instead.
2. `typeof null` prints `'object'` (a long-standing quirk of the language). `0.1 + 0.2` is `0.30000000000000004`, because many decimal fractions cannot be stored exactly in binary floating point, so compare with a small tolerance instead of `===`.
3. `Number('')` is `0`, `Number('abc')` is `NaN`, `'5' + 3` is `'53'` (the `+` joins text), and `'5' - 3` is `2` (`-` converts to numbers).
4. `7 % 3` is `1`; `-7 % 3` is `-1` (the sign follows the left side); `2 ** 3` is `8`; `null ?? 'x'` is `'x'` (`??` uses the right side only for `null` or `undefined`).
5. `'hello'.slice(1, 3)` is `'el'` (from index 1 up to but not including 3); `'abc'.at(-1)` is `'c'`; `` `${1 + 2}!` `` is `'3!'`.
6. `x = 5` assigns 5 to `x` and the result (5) is always true, instead of comparing. Use `===`. A `switch` case without `break` falls through and also runs the next case's statements.
7. Four times, with `i` equal to 1, 4, 7 and 10.
8. 4 x 5 = 20 times.
9. `return` hands a value back to the caller and ends the function; `console.log` only prints text to the screen. A function without a `return` gives back `undefined`.
10. Only inside that block, between its curly braces. `x => x * 2` is shorthand for a function that takes `x` and returns `x * 2`, the same as `function (x) { return x * 2; }`.
11. `push` changes the array (it adds to the end) and gives back the new length, so `[1, 2, 3].push(4)` gives `4`. `slice` leaves the array alone and returns a new array.
12. `obj.key` looks for a property literally named `key`; `obj[key]` uses the value stored in the variable `key` as the property name. `Object.keys(obj)` returns an array of the object's own property names.
13. `'3 4 5'.split(' ').map(Number)` gives `[3, 4, 5]`.
14. `try` holds code that might throw; `catch` runs if an error is thrown and receives the error; `finally` runs afterwards in every case. Read the first line of the message first (error kind and explanation), then the first `at` line (file name and line number).
15. A `TypeError`: the code tried to read the property `name` from a value that is `undefined`. Look at the line number it shows, find which variable is `undefined` there, and trace back to where it should have been set (a missing return, a wrong index, or a missing property).

### Part B solutions

Each solution is a complete program with assertions. The validator runs them all.

**Task 1.** Template literals make the text readable, and `toFixed(2)` gives exactly two decimals (it returns text):

```js
const assert = require('node:assert/strict');

function describeOrder(item, quantity, unitPrice) {
  const total = quantity * unitPrice;
  return `${quantity} x ${item} = ${total.toFixed(2)}`;
}

assert.equal(describeOrder('pen', 3, 1.5), '3 x pen = 4.50');
assert.equal(describeOrder('ruler', 1, 2), '1 x ruler = 2.00');
assert.equal(describeOrder('gum', 0, 0.99), '0 x gum = 0.00');
console.log('Task 1 passed');
```

```output
Task 1 passed
```

**Task 2.** Check for invalid input first, then work from the highest grade down so each `if` only has to test one boundary:

```js
const assert = require('node:assert/strict');

function gradeLetter(score) {
  if (typeof score !== 'number' || Number.isNaN(score) || score < 0 || score > 100) {
    throw new RangeError(`Score must be a number from 0 to 100, got ${score}`);
  }
  if (score >= 90) {
    return 'A';
  }
  if (score >= 80) {
    return 'B';
  }
  if (score >= 70) {
    return 'C';
  }
  if (score >= 60) {
    return 'D';
  }
  return 'F';
}

assert.equal(gradeLetter(95), 'A');
assert.equal(gradeLetter(90), 'A');
assert.equal(gradeLetter(89.5), 'B');
assert.equal(gradeLetter(60), 'D');
assert.equal(gradeLetter(59), 'F');
assert.equal(gradeLetter(0), 'F');
assert.equal(gradeLetter(100), 'A');
assert.throws(() => gradeLetter(101), RangeError);
assert.throws(() => gradeLetter(-1), RangeError);
assert.throws(() => gradeLetter('85'), RangeError);
assert.throws(() => gradeLetter(NaN), RangeError);
console.log('Task 2 passed');
```

```output
Task 2 passed
```

**Task 3.** The inner loop starts at `a + 1`, so every pair is counted once and `a < b` always holds:

```js
const assert = require('node:assert/strict');

function countPairsWithSum(n, target) {
  let count = 0;
  for (let a = 1; a <= n; a += 1) {
    for (let b = a + 1; b <= n; b += 1) {
      if (a + b === target) {
        count += 1;
      }
    }
  }
  return count;
}

assert.equal(countPairsWithSum(10, 11), 5);
assert.equal(countPairsWithSum(4, 100), 0);
assert.equal(countPairsWithSum(1, 2), 0);
assert.equal(countPairsWithSum(2, 3), 1);
assert.equal(countPairsWithSum(0, 5), 0);
console.log('Task 3 passed');
```

```output
Task 3 passed
```

**Task 4.** Start `min` and `max` with the first element (not with 0, which would be wrong for lists of only negative or only large numbers), and keep a running total:

```js
const assert = require('node:assert/strict');

function summarize(numbers) {
  if (numbers.length === 0) {
    throw new RangeError('summarize needs at least one number');
  }
  let min = numbers[0];
  let max = numbers[0];
  let total = 0;
  for (const value of numbers) {
    if (value < min) {
      min = value;
    }
    if (value > max) {
      max = value;
    }
    total += value;
  }
  return { min, max, total, average: total / numbers.length };
}

assert.deepEqual(summarize([4, 8, 6]), { min: 4, max: 8, total: 18, average: 6 });
assert.deepEqual(summarize([5]), { min: 5, max: 5, total: 5, average: 5 });
assert.deepEqual(summarize([-2, -8]), { min: -8, max: -2, total: -10, average: -5 });
assert.throws(() => summarize([]), RangeError);
console.log('Task 4 passed');
```

```output
Task 4 passed
```

**Task 5.** The object is the lookup table: for each word, make sure its length has an array, then add the word:

```js
const assert = require('node:assert/strict');

function groupByLength(words) {
  const groups = {};
  for (const word of words) {
    const length = word.length;
    if (!(length in groups)) {
      groups[length] = [];
    }
    groups[length].push(word);
  }
  return groups;
}

assert.deepEqual(groupByLength(['a', 'bb', 'c', 'dd', 'eee']), { 1: ['a', 'c'], 2: ['bb', 'dd'], 3: ['eee'] });
assert.deepEqual(groupByLength([]), {});
assert.deepEqual(groupByLength(['hi']), { 2: ['hi'] });
console.log('Task 5 passed');
```

```output
Task 5 passed
```

**Task 6.** Split on commas, trim each piece, skip empty pieces (because `Number('')` is `0`, which would silently be accepted), convert, and skip `NaN`:

```js
const assert = require('node:assert/strict');

function parseAndSum(text) {
  let total = 0;
  for (const piece of text.split(',')) {
    const trimmed = piece.trim();
    if (trimmed === '') {
      continue;
    }
    const value = Number(trimmed);
    if (!Number.isNaN(value)) {
      total += value;
    }
  }
  return total;
}

assert.equal(parseAndSum('3, 4, x, 5'), 12);
assert.equal(parseAndSum(' 2.5 ,2.5'), 5);
assert.equal(parseAndSum(''), 0);
assert.equal(parseAndSum('a,b'), 0);
assert.equal(parseAndSum('-3, 3'), 0);
assert.equal(parseAndSum('7,,7'), 14);
console.log('Task 6 passed');
```

```output
Task 6 passed
```

### Marking Part B

For each task, award 2 points if all the examples give the right result, 2 if the edge cases you can think of (empty input, boundaries, invalid input) are handled the way the answer key handles them, and 1 if you can explain it line by line. Add up your points for Parts A and B and compare with the pass mark.

**Next:** [Phase 2: Logic Building](../02-logic-building/README.md)
