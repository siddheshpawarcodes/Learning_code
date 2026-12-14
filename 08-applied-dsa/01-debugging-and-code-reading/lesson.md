# Debugging and Reading Unfamiliar Code

> **Phase 8 · Topic 1 of 5 · Level 3 · Estimated time: 10 hours**
> **Prerequisites:** [Monotonic Stacks and Queues (Introduction)](../../07-problem-solving-patterns/16-monotonic-stacks-and-queues/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Every earlier lesson asked you to write code from a blank page. Real work almost never starts that way. A programmer opens a file somebody else wrote last year, or a file they wrote themselves and have forgotten, and one of three things is true: it crashes, it gives a wrong answer, or somebody wants it changed. In all three cases the first job is **reading**, and the second is **finding the exact line that disagrees with the specification**.

Think of a mechanic given a car that "makes a noise". A good mechanic does not replace parts at random. They ask when the noise happens, listen, rule out whole sections of the car, and only then touch a bolt. Debugging code is the same craft.

You will use it in:

- **Interviews.** A common format hands you a function and says "this fails on one test, find out why". Another asks you to explain what a short unfamiliar function does. Both reward calm tracing more than speed.
- **Your own DSA solutions.** Almost every wrong answer on a coding site comes from the same short list of slips: a loop that stops one step early, a starting value that is wrong for negative numbers, a sort that changes the caller's array, a missing base case, a leftover value from a previous call. After this topic you will recognise the list.
- **Teams.** Code review is code reading. Fixing a bug without breaking something else is the daily job.

This topic has no new algorithm. Every problem gives you a **specification** (what the code must do) and **starter code that contains at least one bug**, or code you must understand. The data structures and patterns are the ones you already know: arrays, stacks, queues, linked lists, trees, heaps, graphs, binary search, two pointers, sliding window, prefix sums, intervals, memoization and monotonic stacks.

## B. Prerequisites

- Tracing code by hand in a table: [Problem Statements, Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).
- Reading error messages, `console.log`, and the idea of a bug: [Error Handling and Debugging](../../01-javascript-fundamentals/14-error-handling-and-debugging/lesson.md).
- Edge cases and boundaries: [Test Cases, Edge Cases and Boundary Conditions](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md).
- Arrays that are shared by reference and copies that are not deep: [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Sorting with a comparator, and the surprises of coercion: [Sorting Basics](../../03-javascript-for-dsa/03-sorting-basics/lesson.md) and [JavaScript Pitfalls](../../03-javascript-for-dsa/12-javascript-pitfalls/lesson.md).
- The data structures and patterns used as raw material: [Linked Lists](../../05-data-structures/03-linked-lists/lesson.md), [Stacks](../../05-data-structures/04-stacks/lesson.md), [Two Pointers](../../07-problem-solving-patterns/02-two-pointers/lesson.md), [Sliding Window](../../07-problem-solving-patterns/03-sliding-window/lesson.md) and [Monotonic Stacks and Queues](../../07-problem-solving-patterns/16-monotonic-stacks-and-queues/lesson.md).

## C. Explanation from zero

### C.1 What a bug is

A **bug** is a difference between what the code does and what the specification says it should do. Two words matter:

- The **symptom** is what you can see: a wrong return value, a crash, an endless loop.
- The **cause** is the line (or missing line) that made it happen.

The symptom and the cause are often far apart. A function that returns `NaN` (symptom) may have started with an unset variable ten lines earlier (cause). Fixing the symptom, for example by writing `if (result !== result) return 0`, hides the problem and leaves the cause alive for the next input.

### C.2 The debugging loop

Follow the same six steps every time. The analogy is a doctor: hear the complaint, reproduce it, form a theory, test the theory, treat the cause, then check the patient again.

```text
1. REPRODUCE   Find the smallest input that shows the symptom, and run it.
2. SHRINK      Cut the input down (3 items, not 3,000) until removing anything hides the bug.
3. TRACE       Walk through the code by hand with that small input. Write what each variable holds.
4. SUSPECT     The first row where the table disagrees with what you expected is where to look.
5. FIX         Change the cause, one thing at a time.
6. RE-TEST     Run the failing input again, then your earlier passing inputs, then the edge cases.
```

Why one change at a time? If you change three things and the output becomes right, you do not know which change mattered, and one of them may be wrong. Why re-run the old tests? A fix can break something that used to work. This is called a **regression**.

### C.3 Reading code you did not write

Reading is a skill with its own steps. Do them before you run anything.

1. **Read the signature and any comments.** What goes in, what comes out? Is the input allowed to be empty?
2. **Find the shape of the code.** One loop? A loop inside a loop? Recursion? A stack or a map? Name the pattern: "this is a sliding window", "this is a depth-first search".
3. **List the variables that survive between steps.** These are the **state**: counters, pointers, stacks, sets. The rest are temporary.
4. **Rename mentally.** Replace `m`, `x`, `a` with names that say what they hold (`countOf`, `item`, `items`). Renaming is often the moment you understand the function.
5. **Trace a tiny input.** Two or three items, including one tricky case.
6. **State the invariant.** An **invariant** is a sentence that is true before the loop and after every pass: "everything before `writeIndex` is finished". Code is usually buggy exactly where the invariant is broken.

### C.4 The ten families of bug

Almost all bugs in coding-challenge code fall into a few **families**. Knowing the family tells you where to look. The right column is the question to ask.

| Family | What it looks like | Question to ask |
|---|---|---|
| Off-by-one | loop starts or ends one step away; `<` instead of `<=`; `length` instead of `length - 1` | What are the first and last indexes I touch? |
| Wrong loop bound | looping over rows when the answer is columns; a pointer that can leave the array | Can any index be less than 0 or at least `length`? |
| Wrong initial value | `let best = 0` when all numbers may be negative; `total = 1`; a count that is `undefined` | What is the correct answer for an empty input? |
| Mutation of input | `sort`, `reverse`, `splice`, `push` or `pop` on a parameter; a shallow copy of nested arrays | Does the caller's data change? |
| Missing base case | recursion with no stopping rule, or a stopping rule that misses `0` or `null` | What is the smallest input, and does it stop? |
| Wrong comparator | `sort()` with no comparator; a comparator that returns a boolean; `<` where `<=` is needed | What happens with equal items? |
| Shadowed variable | an inner `let total` hides the outer `total` | Does the same name appear twice? |
| Coercion | `'2' + '3'` is `'23'`; object keys are always strings; `'10' < '9'` | What types do I really hold? |
| Early return | `return` inside a loop that should only run after the loop | Is this decision final after one item? |
| Missed edge case or stale state | empty input, one item, duplicates; a variable declared outside the function that keeps old values | What did the previous call leave behind? |

### C.5 Narrowing the search

When the code is long, do not read all of it again. **Bisect**: print or assert the value halfway through, and decide whether the bug is before or after that point. In a pipeline (filter, then map, then total) check the output of each stage on the same small input. The first stage whose output is wrong contains the bug. This is the same idea as binary search, used on code instead of data.

Useful tools, none of them new:

- `console.log('label', value)` with a label so you know which line printed. For arrays and objects, `console.log(JSON.stringify(value))` or `value.join(' ')` shows the state at that moment, whereas logging the array itself may show a later state if the code changes it afterwards.
- `assert.equal(actual, expected)` to turn a doubt into a yes or no.
- A tiny copy of the function in a scratch file, so you can break it freely.

## D. Syntax and rules

There is no new syntax. These are the working rules.

**Rules of the debugging loop**

1. Reproduce before you theorise. A bug you cannot reproduce cannot be proved fixed.
2. Shrink the input. A three-item failure is traceable by hand; a three-thousand-item failure is not.
3. Trace with a table: one row per step, one column per variable that changes.
4. The first wrong row is the clue. Everything before it behaved.
5. Fix the cause, not the symptom. Ask "why was that value wrong?" until you reach a line of code.
6. After the fix, re-run the failing input, the earlier passing inputs, and the empty input.

**Safe habits that prevent whole families**

| Habit | Prevents |
|---|---|
| Copy before changing: `numbers.slice()` or `[...numbers]` | mutation of input |
| Declare state inside the function that owns it | stale state |
| Start `best` from the first element or `-Infinity`, not `0` | wrong initial value |
| Pass a comparator that returns a number: `(a, b) => a - b` | default string sort, boolean comparator |
| Convert once, at the door: `Number(text)` | coercion |
| Write the loop's first and last index on paper | off-by-one |
| Test empty, one item, two items, duplicates, negatives | missed edge cases |

**Rules for reading**

- Never guess what a loop does. Trace it on a tiny input.
- Treat comments as claims to check, not facts.
- Change names before changing logic; a rename cannot break behaviour.

## E. Code examples

### Example 1: An off-by-one found with a trace

**Problem.** `countRises(numbers)` counts how many times a number is larger than the one just before it. For `[1, 2, 3]` the answer is 2. The starter code answers 1.

**Plan.** Reproduce with `[1, 2, 3]`. Trace the loop and write down which indexes it visits. Compare with the indexes the specification needs (every position from 1 to the last).

```js
function countRisesBuggy(numbers) {
  let rises = 0;
  for (let index = 1; index < numbers.length - 1; index += 1) {
    if (numbers[index] > numbers[index - 1]) {
      rises += 1;
    }
  }
  return rises;
}

function countRises(numbers) {
  let rises = 0;
  for (let index = 1; index < numbers.length; index += 1) {
    if (numbers[index] > numbers[index - 1]) {
      rises += 1;
    }
  }
  return rises;
}

console.log('buggy:', countRisesBuggy([1, 2, 3]), 'fixed:', countRises([1, 2, 3]));
console.log('one item:', countRises([7]));
```

```output
buggy: 1 fixed: 2
one item: 0
```

1. `let rises = 0;` starts the counter at zero, which is right for an empty or one-item list.
2. `index = 1` starts at the second item because each item is compared with the one before it.
3. `index < numbers.length - 1` is the bug: it stops before the last item, so the final comparison never happens. For three items the loop visits only index 1.
4. `index < numbers.length` is the fix: the last valid index is `length - 1`, so "less than length" visits it.
5. The one-item call shows the loop body never runs, so the answer stays 0.

### Example 2: Reading unfamiliar code and renaming it

**Problem.** What does this function do?

```text
function f(a) { const m = new Map(); for (const x of a) m.set(x, (m.get(x) || 0) + 1); for (const x of a) if (m.get(x) === 1) return x; return null; }
```

**Plan.** Follow the reading steps: signature, shape, surviving state, rename, trace.

```js
function firstUniqueItem(items) {
  const countOf = new Map();
  for (const item of items) {
    countOf.set(item, (countOf.get(item) || 0) + 1);
  }
  for (const item of items) {
    if (countOf.get(item) === 1) {
      return item;
    }
  }
  return null;
}

console.log(firstUniqueItem([4, 5, 4, 6, 5]), firstUniqueItem([1, 1]), firstUniqueItem(['a', 'b', 'a']));
```

```output
6 null b
```

1. `new Map()` is the surviving state; renamed `countOf`, it is a tally of how often each item appears.
2. The first loop fills the tally. `(countOf.get(item) || 0) + 1` means "the old count, or 0 if this item is new, plus one".
3. The second loop walks the **original order** and returns the first item whose count is exactly 1. That is why the answer is the first unique item, not just any.
4. `return null` handles the case where every item repeats, such as `[1, 1]`.
5. After renaming, the function explained itself: shape is two passes, a frequency counter then a scan.

### Example 3: Stale state and a changed input

**Problem.** `hasRepeat(items)` should say whether any value appears twice. Calling it twice on the same list must give the same answer. A second function, `sortedCopy`, should return a sorted list without changing the caller's list.

**Plan.** Run each twice. A function whose answer changes between identical calls is keeping state somewhere. A function whose caller sees a changed array has mutated its input.

```js
const seenBefore = new Set();
function hasRepeatBuggy(items) {
  for (const item of items) {
    if (seenBefore.has(item)) {
      return true;
    }
    seenBefore.add(item);
  }
  return false;
}

function hasRepeat(items) {
  const seen = new Set();
  for (const item of items) {
    if (seen.has(item)) {
      return true;
    }
    seen.add(item);
  }
  return false;
}

function sortedBuggy(numbers) {
  return numbers.sort((a, b) => a - b);
}

function sortedCopy(numbers) {
  return numbers.slice().sort((a, b) => a - b);
}

console.log('buggy twice:', hasRepeatBuggy([1, 2, 3]), hasRepeatBuggy([1, 2, 3]));
console.log('fixed twice:', hasRepeat([1, 2, 3]), hasRepeat([1, 2, 3]));
const mine = [3, 1, 2];
sortedBuggy(mine);
console.log('after sortedBuggy:', mine.join(' '));
const yours = [3, 1, 2];
sortedCopy(yours);
console.log('after sortedCopy:', yours.join(' '));
```

```output
buggy twice: false true
fixed twice: false false
after sortedBuggy: 1 2 3
after sortedCopy: 3 1 2
```

1. `seenBefore` is declared **outside** the function, so it lives on between calls. The first call fills it; the second call finds every number already there and answers `true`.
2. Inside `hasRepeat`, `const seen = new Set()` is created fresh on every call. State that belongs to one call should be created in that call.
3. `numbers.sort(...)` sorts the array it is called on, which is the caller's array, because arrays are passed by reference.
4. `numbers.slice()` makes a shallow copy first, and the sort changes only the copy.
5. Printing with `join` shows the array as it is at that moment.

### Example 4: Checking each stage of a pipeline

**Problem.** `averageOfEvens(numbers)` keeps the even numbers, adds them up and divides by how many there were. For `[1, 2, 3, 4, 5, 6]` the answer should be 4, but the whole pipeline gives 4.333... The code is split into small helpers, so we test them one at a time.

```js
function keepEvens(numbers) {
  const evens = [];
  for (const value of numbers) {
    if (value % 2 === 0) {
      evens.push(value);
    }
  }
  return evens;
}

function totalOfBuggy(numbers) {
  let total = 1;
  for (const value of numbers) {
    total += value;
  }
  return total;
}

function totalOf(numbers) {
  let total = 0;
  for (const value of numbers) {
    total += value;
  }
  return total;
}

function averageOfEvens(numbers) {
  const evens = keepEvens(numbers);
  return evens.length === 0 ? 0 : totalOf(evens) / evens.length;
}

const sample = [1, 2, 3, 4, 5, 6];
console.log('stage 1:', keepEvens(sample).join(' '));
console.log('stage 2 buggy:', totalOfBuggy([2, 4, 6]), 'fixed:', totalOf([2, 4, 6]));
console.log('average:', averageOfEvens(sample), 'no evens:', averageOfEvens([1, 3]));
```

```output
stage 1: 2 4 6
stage 2 buggy: 13 fixed: 12
average: 4 no evens: 0
```

1. Stage 1 returns `2 4 6`, exactly what we expect, so the bug is not there.
2. Stage 2 gives 13 for numbers that add to 12. The surplus of exactly 1 points at the starting value: `let total = 1` should be `0`, the neutral value for addition.
3. `evens.length === 0 ? 0 : ...` guards the division. Without it, `[1, 3]` would compute `0 / 0`, which is `NaN`.
4. Checking each stage on one small input located the bug without reading the whole program twice.

## F. Manual dry runs

### Dry run 1: `countRisesBuggy([1, 2, 3])`

The loop starts at index 1 and continues while `index < 3 - 1`, which is `index < 2`.

| Step | index | check `index < 2` | numbers[index] > numbers[index - 1] | rises |
|---|---|---|---|---|
| start | 1 | true | 2 > 1 is true | 0 |
| after pass 1 | 2 | false, loop ends | not evaluated | 1 |
| return | | | | 1 |

The comparison `3 > 2` was never made. The first row that disagrees with the expectation (we wanted a pass for index 2) is the row where the loop condition said `false`. That points at the condition.

### Dry run 2: `hasRepeatBuggy` called twice with `[1, 2, 3]`

| Step | item | `seenBefore` before | `seenBefore.has(item)` | `seenBefore` after |
|---|---|---|---|---|
| call 1, item 1 | 1 | { } | false | { 1 } |
| call 1, item 2 | 2 | { 1 } | false | { 1, 2 } |
| call 1, item 3 | 3 | { 1, 2 } | false | { 1, 2, 3 } |
| call 1 returns | | | | `false` |
| call 2, item 1 | 1 | { 1, 2, 3 } | **true** | unchanged |
| call 2 returns | | | | `true` |

The first wrong row is "call 2, item 1": the set should have been empty at the start of a new call. The cause is where the set is declared.

## G. Common mistakes

### Mistake 1: Changing code before reproducing the bug

You will see: a "fix" that makes the code look nicer and a bug that is still there. It happens because you formed a theory from reading and trusted it. Fix: run the failing input first, write down the actual output, and only then change a line.

### Mistake 2: Patching the symptom

You will see: a special case such as `if (numbers.length === 3) return 2`. It happens because the symptom was visible and the cause was not. Fix: ask "why was this value wrong?" until you reach a line, then fix that line. A correct fix works for inputs you have not tried.

### Mistake 3: Stopping at the first bug

You will see: the failing test now passes but another input fails. Real code often has two bugs that hide each other. Fix: after every fix, re-run **all** your tests, including empty and one-item inputs, before you declare victory.

### Mistake 4: Debugging with a large input

You will see: a table with 200 rows nobody can read. It happens because the bug was found on real data. Fix: shrink. Remove items while the bug still shows. Three to five items is usually enough.

### Mistake 5: Trusting a logged array that changed later

You will see: a log line that shows a sorted array although the code printed it before sorting. Browsers and Node print the live object when you expand it. Fix: log `JSON.stringify(value)` or `value.join(' ')` at the moment you care about.

### Mistake 6: Fixing the test instead of the code

You will see: the expected value in an `assert` edited until the run goes green. Fix: decide the correct answer from the specification, by hand, before running anything. The expected value comes from the spec, never from the output.

## H. Guided exercises

### Guided exercise 1: Predict the symptom

`largestValue(numbers)` starts with `let best = 0;` and then replaces `best` whenever it sees something bigger. What does it return for `[-4, -2, -9]`, and which family of bug is it?

<details><summary>Check your answer</summary>

It returns `0`, which is not even in the list. The family is **wrong initial value**. No item is bigger than 0, so `best` is never replaced. Fix: start `best` from the first item (`numbers[0]`) and loop from index 1, or start from `-Infinity`.

</details>

### Guided exercise 2: Which stage is wrong?

`topScores(records)` does three steps: `records.map(Number)`, then a sort with `(a, b) => a - b`, then `slice(0, 3)`. For `['5', '40', '9']` it returns `[5, 9, 40]` but the specification says "the three highest, highest first", so `[40, 9, 5]` is expected. Which stage do you suspect, and what is the minimal fix?

<details><summary>Check your answer</summary>

Print the output after each stage. Stage 1 gives `[5, 40, 9]`, correct. Stage 2 gives `[5, 9, 40]`, which is ascending, so the **comparator** is the cause. Stage 3 only cuts. Fix: use `(a, b) => b - a` so larger numbers come first. Nothing needs to change in stages 1 or 3.

</details>

### Guided exercise 3: Name the invariant

`compactSorted(numbers)` removes duplicates in place from a sorted array and returns the number of distinct values. The loop reads index `readIndex` and writes at `writeIndex`. State one sentence that is true after every pass.

<details><summary>Check your answer</summary>

"The first `writeIndex` positions of the array hold the distinct values seen so far, in order." If a bug makes that sentence false (for example the writer starts at 1 on an empty array), the output will be wrong exactly there.

</details>

## I. Practice problems

Open [problems.md](./problems.md). Each problem has a specification, an example with the correct answer (and often what the buggy starter returns), and starter code. Do not run the starter code first. Read it, predict the output of the example by hand, then run it to compare, then find the cause. Suggested pacing: problems 01-10 (one bug, small code), then re-read section G; 11-30 (data-structure and pattern code); 31-40 (subtler bugs and several families); 41-50 (two bugs at once, reading, and a pipeline). Use the debugging loop from C.2 on every problem.

## J. Mastery checklist

- [ ] I can state the six steps of the debugging loop in order and say why each is there.
- [ ] I can reduce a failing input to the smallest one that still fails.
- [ ] I can trace a loop with a table and name the first row that disagrees with the specification.
- [ ] I can name the family of a bug (off-by-one, wrong initial value, mutation, missing base case, wrong comparator, shadowing, coercion, early return, missed edge case, stale state) from its symptom.
- [ ] I can tell a symptom from a cause, and explain why patching the symptom is not a fix.
- [ ] I can find the faulty stage in a pipeline by checking each stage on one input.
- [ ] I can read an unfamiliar function, rename its variables and state its invariant.
- [ ] I can write a copy-before-change version of a function that was mutating its input.
- [ ] I can list five inputs (empty, one item, duplicates, negatives, large) to test any function against.

## K. Revision

### Recap

Debugging is a method, not a talent: reproduce, shrink, trace, suspect the first wrong row, fix one cause, re-test everything. Reading unfamiliar code uses a similar method: signature, shape, state, rename, trace, invariant. Most bugs belong to a handful of families, and each family comes with a question that finds it quickly.

### Rules to remember

- A bug is the gap between the specification and the behaviour; decide the expected answer by hand first.
- Reproduce, then shrink, then trace.
- The first wrong row of the trace points at the cause.
- Change one thing at a time; re-run old tests after every fix.
- Copy before you change a parameter; keep state inside the function that owns it.
- Check the empty input, one item, duplicates and negatives.
- Never patch a symptom; ask "why was that value wrong?" until you reach a line.

### Self-test

1. What is the difference between a symptom and a cause?

<details><summary>Answer</summary>

A symptom is what you observe (a wrong value, a crash). A cause is the line or missing line that produced it. They can be far apart, and a fix must change the cause.

</details>

2. A function returns `0` for `[-3, -1]` when the largest value is `-1`. Which family, and what is the fix?

<details><summary>Answer</summary>

Wrong initial value (`best` starts at `0`). Start from the first item or from `-Infinity`.

</details>

3. Why should you re-run old tests after a fix?

<details><summary>Answer</summary>

A fix can break something that used to work (a regression), and the failing input alone cannot show that.

</details>

4. `sortedByScore(list)` returns the right order but the caller's `list` is now sorted too. What is wrong and what is the smallest change?

<details><summary>Answer</summary>

`sort` mutated the parameter. Sort a copy: `list.slice().sort(...)`.

</details>

5. A pipeline of three helpers gives a wrong final answer. How do you find the faulty helper?

<details><summary>Answer</summary>

Run all three on one small input and check each helper's output against what you expect by hand. The first helper whose output is wrong contains the bug.

</details>

**Previous:** [Monotonic Stacks and Queues (Introduction)](../../07-problem-solving-patterns/16-monotonic-stacks-and-queues/lesson.md) · **Next:** [Mixed Array and String Interview Problems](../02-array-and-string-interview-problems/lesson.md)
