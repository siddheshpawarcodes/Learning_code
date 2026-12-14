# Clean Code, Refactoring and Explaining Solutions

> **Phase 8 · Topic 5 of 5 · Level 3 · Estimated time: 10 hours**
> **Prerequisites:** [Mixed Algorithm and Pattern Interview Problems](../04-algorithm-and-pattern-interview-problems/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Imagine inheriting a recipe card that says "add some of the white stuff, then the other thing for a while". The dish might be good, but nobody can repeat it, fix it or double it. Code written in a hurry reads like that card. It works today, and next month nobody (including its author) dares to touch it.

Where this shows up:

- **Working in a team.** Programmers spend far more time reading code than writing it. A function named `p` with variables `a`, `b`, `c` costs every reader minutes, every time.
- **Interviews.** The interviewer reads your code while you are still talking. Clear names, small helpers and early returns make a correct answer look correct. They also make a bug easy to see, and easy for you to find.
- **Data-structure and algorithm code.** Stack, queue, heap and graph code is full of index arithmetic and special cases. When that arithmetic is hidden inside one long function, off-by-one mistakes hide with it.
- **Safe change.** If a function is split into small named steps and you have tests, you can speed it up or extend it without fear.

This topic is the last of Phase 8. You have already solved mixed problems. Now you practise three habits that turn a solution into a good solution: **refactoring** (improving the shape of code without changing what it does), **writing clean code** in the first place, and **explaining a solution aloud** in a form an interviewer can follow.

## B. Prerequisites

You should be comfortable with these ideas:

- Functions, default parameters and returning values: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md).
- Conditionals and early `return`: [Conditional Statements](../../01-javascript-fundamentals/06-conditionals/lesson.md).
- Arrays, objects, destructuring and optional chaining: [Arrays](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Objects](../../01-javascript-fundamentals/12-objects-basics/lesson.md).
- Lookup tables, `Map` and `Set`: [Objects as Lookup Tables](../../03-javascript-for-dsa/05-objects-as-lookup-tables/lesson.md) and [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md).
- Copying versus changing the caller's data: [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Small helpers, callbacks and composition: [Reusable Helpers and Function Composition](../../03-javascript-for-dsa/10-helpers-and-function-composition/lesson.md).
- Writing tests and edge cases, and reading unfamiliar code: [Test Cases and Edge Cases](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md) and [Debugging and Reading Unfamiliar Code](../01-debugging-and-code-reading/lesson.md).
- The data-structure code from Phase 5 and the patterns from Phase 7, because many problems here tidy that code.
- The repository's [coding conventions](../../docs/coding-conventions.md).

## C. Explanation from zero

### C.1 What refactoring means

**Refactoring** means changing the *inside* of code to make it clearer while its *behaviour* stays exactly the same. Behaviour means: for every input, the same output (and the same changes to anything else the code touches).

Real-life analogy: tidying a kitchen. You move the knives to one drawer and label the jars. You have not changed what you can cook, but now finding things is quick and nobody grabs salt instead of sugar. If tidying a kitchen also removed the oven, that would be a renovation, not tidying. In the same way, a refactor must **not** add features, fix unrelated bugs or change results. Those are separate jobs, done in separate steps.

> Refactoring is a loop of **tiny change, run the checks, tiny change, run the checks**. If a check fails, you know the last tiny change caused it.

### C.2 The safety net comes first

You cannot know that behaviour is unchanged unless you can *test* it. Before touching messy code:

1. Write down what it should do for typical inputs, boundary inputs (empty, zero, one item) and odd inputs.
2. Run the messy code on those inputs and record the results. These are **characterization tests**: they describe what the code *does*, even if that is not what the original author intended.
3. Keep a copy of the old version next to the new one while you work. A helper can then compare both on many inputs. That is exactly what the solutions in this topic do: each has a `before` function, an `after` function and assertions showing they agree.

If you find a real bug while refactoring, note it, finish the refactor, and fix the bug afterwards as its own change.

### C.3 A catalogue of small moves

Each move has a name, a smell it cures, and a rule of thumb. A **code smell** is a pattern that is not wrong by itself but often signals trouble.

| Smell (what you see) | Move | Result |
|---|---|---|
| Names like `a`, `tmp`, `data2`, `flag` | **Rename** to say what the value *is* | Reader needs no comment |
| Bare numbers or strings like `0.9`, `86400` | **Named constant** | One place to change, and it explains itself |
| `if` nested four levels deep | **Guard clauses**: handle the bad or special cases first and `return` | The main path sits at the left edge |
| `if (x) return true; else return false;` | **Return the condition** | One line |
| Long `if / else if` ladder mapping a value to a value | **Lookup table** (object, `Map`, or array of rules) | Data instead of code |
| A long condition with `&&` and `||` | **Named boolean** or helper (`isEligible`) | The condition reads like a sentence |
| The same lines pasted twice | **Extract a helper** | A bug is fixed once |
| Two near-identical functions that differ in one rule | Helper that **takes the rule** as a parameter (a callback) | One loop, many uses |
| A flag variable set inside a loop and tested after it | **Early return** | No state to track |
| A function that validates, calculates and prints | **Split by job** | Each piece is testable |
| A function that changes its argument | **Copy first**, or return a new value | No surprise for the caller |
| Two arrays kept in step (`names[i]`, `scores[i]`) | **Records** (array of objects) | Related values travel together |
| A counter that duplicates `array.length` | **Remove redundant state** | Nothing to get out of sync |
| A loop inside a loop that rescans data | **Better structure** (`Set`, `Map`, prefix sums) | Often O(n^2) down to O(n) |

You will notice that most moves do one of three things: give something a **name**, give something a **single home**, or make the code **flatter**.

### C.4 Naming: the cheapest refactor

A good name answers "what is this?" without a comment.

- Variables are nouns: `unitPrice`, `visitedCities`. Functions are verb phrases: `countVowels`, `mergeSorted`. Booleans start with `is`, `has`, `can` or `should`.
- Name by *meaning*, not by type: `ages` beats `numberArray`.
- Use `i` and `j` only as short loop counters. `left`, `right`, `mid`, `slow`, `fast`, `prev` and `current` are fine in algorithms, because they are the standard vocabulary.
- If you need a comment to explain a name, improve the name. Keep comments for *why* something is done.

### C.5 Structure: flat, small, single-purpose

- **Flat beats nested.** Each level of indentation is one more thing the reader holds in mind. Guard clauses and `continue` remove levels.
- **Small beats long.** If you can describe a block with a verb phrase ("skip non-letters", "check the pair"), it is a candidate for a helper with that name.
- **One home for each fact.** A tax rate, a direction list or a bracket-pairing rule should be written once.
- **Data over branches.** A table of rules is easier to read and extend than a ladder of `if`s, and the loop that reads the table never changes.

### C.6 Refactoring is not always optimizing, but sometimes it is

Some messy code is slow because of its *structure*: a nested loop that rescans, a `shift()` in a loop, a total recomputed on every pass. Replacing it with a `Set` or `Map` changes the shape **and** the Big O, while the answers stay the same. State the new complexity (name what `n` is) whenever the structure changes. Do not call code "optimized" when you only renamed things.

### C.7 Explaining a solution aloud

In an interview, silence is expensive. Use four short steps, spoken in this order:

1. **Restate:** the input, the output and one example, in your own words.
2. **Approach:** the idea, and why it works (the invariant, or the key observation).
3. **Complexity:** time and space, and what `n` is.
4. **Test:** two or three inputs you would run: typical, boundary, tricky.

For a refactor, add a fifth sentence: "I kept the behaviour the same by comparing the old and new versions on these inputs." The solutions to problems 31 to 50 end with a short *Say it aloud* paragraph in exactly this shape. Practise saying it out loud, not only reading it.

## D. Syntax and rules

There is no new syntax. The skill is choosing among tools you already have. These are the exact forms the problems use.

**Guard clause**

```js
function nestedStyle(user) {
  if (user) {
    if (user.age >= 18) {
      return 'adult';
    }
  }
  return 'not allowed';
}

function guardStyle(user) {
  if (!user || user.age < 18) {
    return 'not allowed';
  }
  return 'adult';
}
```

**Lookup table.** Use `Map` or an object when the keys are known exact values, and an array of rules when keys are ranges (check them in order):

```js
const SHIPPING_RULES = [
  { upToKg: 1, cost: 4 },
  { upToKg: 5, cost: 9 },
];
```

**Callback parameter** (a function passed in as the "rule"): `countMatching(items, (item) => item.length > 3)`.

**Copy before you change:** `[...items].sort(compare)` or `{ ...settings, theme: 'dark' }`.

**Rules and reasons**

1. Never change behaviour while refactoring, because then a failing check has two possible causes.
2. Make one small change at a time and run the checks after each, because you want to know which change broke things.
3. Keep the public function's name and parameters unless the problem allows renaming, because other code calls it.
4. Do not add cleverness. A refactor that needs a comment to be understood has failed its purpose.
5. Do not refactor inside code you cannot test. Write the characterization tests first.
6. Keep a helper small enough that its name says everything it does.
7. Prefer returning values over printing, because only returned values can be asserted.

## E. Code examples

### Example 1: names, constants and guard clauses

**Problem.** A shop function computes an order total: nothing if the price or quantity is not positive, a 10% member discount, and a 5 rebate on totals above 100. The code works but reads badly.

**Plan.**

```text
1. Record results of the messy version on typical and edge inputs.
2. Rename: a -> unitPrice, b -> quantity, c -> isMember, r -> total.
3. Constants for 0.9, 100 and 5.
4. Guard clause for the "nothing" case, then the main path.
5. Compare old and new on every recorded input.
```

```js
const assert = require('node:assert/strict');

function pBefore(a, b, c) {
  let r;
  if (a > 0) {
    if (b >= 1) {
      if (c === true) { r = a * b * 0.9; } else { r = a * b; }
      if (r > 100) { r = r - 5; }
    } else { r = 0; }
  } else { r = 0; }
  return r;
}

const MEMBER_DISCOUNT_FACTOR = 0.9;
const BIG_ORDER_THRESHOLD = 100;
const BIG_ORDER_REBATE = 5;

function orderTotal(unitPrice, quantity, isMember) {
  if (unitPrice <= 0 || quantity < 1) {
    return 0;
  }
  const baseTotal = unitPrice * quantity;
  const total = isMember ? baseTotal * MEMBER_DISCOUNT_FACTOR : baseTotal;
  return total > BIG_ORDER_THRESHOLD ? total - BIG_ORDER_REBATE : total;
}

const cases = [[10, 3, false], [10, 3, true], [50, 4, true], [0, 5, true], [5, 0, false]];
for (const [price, qty, member] of cases) {
  assert.equal(orderTotal(price, qty, member), pBefore(price, qty, member));
}
console.log(orderTotal(50, 4, true));
console.log(orderTotal(0, 5, true));
```

```output
175
0
```

**Line by line.**

1. `pBefore` is kept only as the reference for the comparison; it has three nesting levels and the same `r = 0` written twice.
2. The three `const` lines give the numbers a name, so `0.9` is now "the member discount factor".
3. `if (unitPrice <= 0 || quantity < 1)` is one guard that replaces both `else { r = 0 }` branches. It is the negation of the original two conditions combined.
4. `baseTotal` names the intermediate product, so the discount line reads "member: discounted, otherwise the same".
5. The last line applies the rebate with a conditional expression instead of reassigning `r`, so no variable changes after it is created.
6. The loop asserts the clean version equals the messy one on every recorded input. This is the safety net.

### Example 2: nested loops become a `Set`

**Problem.** Does a list contain any repeated item? The first version compares every pair.

**Plan.** Walk once, keeping a `Set` of items already seen. If the current item is in the set, answer `true`. Otherwise add it. If the walk ends, answer `false`.

```js
const assert = require('node:assert/strict');

function dupBefore(list) {
  for (let i = 0; i < list.length; i++) {
    for (let j = 0; j < list.length; j++) {
      if (i !== j && list[i] === list[j]) {
        return true;
      }
    }
  }
  return false;
}

function hasRepeatedItem(items) {
  const seen = new Set();
  for (const item of items) {
    if (seen.has(item)) {
      return true;
    }
    seen.add(item);
  }
  return false;
}

for (const list of [[1, 2, 3], [1, 2, 1], [], ['a', 'b', 'a'], [7]]) {
  assert.equal(hasRepeatedItem(list), dupBefore(list));
}
console.log(hasRepeatedItem([1, 2, 1]));
console.log(hasRepeatedItem([1, 2, 3]));
```

```output
true
false
```

**Line by line.**

1. `dupBefore` tests all pairs, so with `n` items it does about n x n comparisons: O(n^2) time, O(1) extra space.
2. `const seen = new Set();` is the new data model: "items met so far".
3. `if (seen.has(item))` is the early return that replaces the `i !== j` bookkeeping. A hit means a repeat.
4. `seen.add(item);` records the item for later checks.
5. After the walk, no repeat was found, so `false`.
6. The new version is O(n) time on average and O(n) extra space, a trade of memory for speed. The loop asserts both versions agree on empty, single-item, string and repeated lists.

### Example 3: one helper that takes the rule

**Problem.** Two pasted loops count short words (3 letters or fewer) and long words.

**Plan.** Write one `countMatching(items, shouldCount)` helper. The two kinds become two small rules passed to it.

```js
const assert = require('node:assert/strict');

const MAX_SHORT_LENGTH = 3;

function countMatching(items, shouldCount) {
  let count = 0;
  for (const item of items) {
    if (shouldCount(item)) {
      count += 1;
    }
  }
  return count;
}

function countWordsOfKind(words, kind) {
  const isShort = (word) => word.length <= MAX_SHORT_LENGTH;
  return kind === 'short'
    ? countMatching(words, isShort)
    : countMatching(words, (word) => !isShort(word));
}

const words = ['a', 'tree', 'is', 'tall', 'oak'];
assert.equal(countWordsOfKind(words, 'short'), 3);
assert.equal(countWordsOfKind(words, 'long'), 2);
assert.equal(countWordsOfKind([], 'short'), 0);
console.log(countWordsOfKind(words, 'short'), countWordsOfKind(words, 'long'));
```

```output
3 2
```

**Line by line.**

1. `MAX_SHORT_LENGTH` is written once. Change it to 4 and both kinds follow.
2. `countMatching` owns the loop and the counter. It does not know *what* it counts.
3. `isShort` is a named rule. The word `short` now appears in code, not in a comment.
4. The "long" rule is the negation of the short rule, so the two can never disagree about words of exactly 3 letters.
5. The assertions pin the typical case, the other kind and the empty list.

### Example 4: do not change the caller's data

**Problem.** `topScoresBefore` sorts the caller's array in place, so the caller's list is silently reordered.

```js
const assert = require('node:assert/strict');

function topScoresBefore(scores, count) {
  scores.sort((a, b) => b - a);
  return scores.slice(0, count);
}

function topScores(scores, count) {
  return [...scores].sort((a, b) => b - a).slice(0, count);
}

const original = [3, 9, 4];
assert.deepEqual(topScores(original, 2), [9, 4]);
console.log(original.join(' '));
topScoresBefore(original, 2);
console.log(original.join(' '));
```

```output
3 9 4
9 4 3
```

Both return `[9, 4]`, but only the clean version leaves `original` alone. This is a refactor that keeps the *returned* value and removes a *side effect* nobody asked for. Your safety net must therefore check the input after the call, not only the result.

## F. Manual dry runs

### Dry run 1: the guard clause version of `orderTotal(50, 4, true)`

| Step | Code line | unitPrice | quantity | baseTotal | total | Result |
|---|---|---|---|---|---|---|
| 1 | call | 50 | 4 | n/a | n/a | n/a |
| 2 | guard `50 <= 0 \|\| 4 < 1` | 50 | 4 | n/a | n/a | false, continue |
| 3 | `baseTotal = 50 * 4` | 50 | 4 | 200 | n/a | n/a |
| 4 | member, so `200 * 0.9` | 50 | 4 | 200 | 180 | n/a |
| 5 | `180 > 100`, so `180 - 5` | 50 | 4 | 200 | 180 | 175 |

### Dry run 2: `hasRepeatedItem([4, 7, 4])`

| Step | item | `seen` before | `seen.has(item)` | Action |
|---|---|---|---|---|
| 1 | 4 | {} | false | add 4 |
| 2 | 7 | {4} | false | add 7 |
| 3 | 4 | {4, 7} | true | return `true` |

The old version needed 3 passes of the outer loop in the worst case, each scanning the whole list. The new one stops at the third item.

## G. Common mistakes

### Mistake 1: changing behaviour while "cleaning"

**What you see:** the new function passes your own tests but a teammate's input gives a different answer. **Why:** you "fixed" something (for example, a boundary `>` became `>=`) without recording it. **Fix:** compare old and new on boundary inputs first, and treat every difference as a bug in the refactor.

### Mistake 2: refactoring without any tests

**What you see:** a long cleanup, then a vague feeling that "something is off". **Why:** nothing pinned the old behaviour. **Fix:** write characterization tests first, or keep the old function beside the new one and compare them.

### Mistake 3: wrongly flipping a condition when adding a guard

**What you see:** the guard returns early in the wrong cases. **Why:** negating `a && b` gives `!a || !b`, not `!a && !b`. **Fix:** write the negation on paper (De Morgan's laws) and test one case on each side of every condition.

### Mistake 4: extracting a helper that hides, not clarifies

**What you see:** helpers called `step1`, `doStuff` or `helper2`. **Why:** the code was cut at arbitrary lines, not at ideas. **Fix:** cut where you can name the block by what it achieves, and the name should make the calling code read like a summary.

### Mistake 5: an over-clever one-liner

**What you see:** a chain of `reduce`, ternaries and `&&` that nobody can trace. **Why:** shorter was mistaken for clearer. **Fix:** prefer three plain lines with named steps. Brevity is a side effect of clarity, not the goal.

### Mistake 6: mutating shared data in the "clean" version

**What you see:** the answer is right once, then wrong on the second call. **Why:** the new code reuses a default array or sorts the caller's array. **Fix:** create the working copy inside the function and assert the input is unchanged.

### Mistake 7: a table that is checked in the wrong order

**What you see:** a range rule table (`upTo: 5` before `upTo: 1`) gives wrong prices. **Why:** rules are tested top to bottom and the first match wins. **Fix:** order rules from the narrowest to the widest, and assert one value on each side of every boundary.

## H. Guided exercises

### Guided exercise 1: return the condition

Rewrite without the `if`/`else`, keeping the behaviour:

```js
function isTeenager(age) {
  if (age >= 13 && age <= 19) {
    return true;
  } else {
    return false;
  }
}
```

<details><summary>Check your answer</summary>

```js
function isTeenager(age) {
  return age >= 13 && age <= 19;
}
```

The comparison already produces `true` or `false`, so returning it is the same. Check ages 12, 13, 19 and 20 against the old version.

</details>

### Guided exercise 2: flatten with guards

Flatten this function using guard clauses, keeping every result the same:

```js
function describeScore(score) {
  let message;
  if (typeof score === 'number') {
    if (score >= 0 && score <= 100) {
      if (score >= 50) { message = 'pass'; } else { message = 'fail'; }
    } else { message = 'out of range'; }
  } else { message = 'not a number'; }
  return message;
}
```

<details><summary>Check your answer</summary>

```js
function describeScore(score) {
  if (typeof score !== 'number') {
    return 'not a number';
  }
  if (score < 0 || score > 100) {
    return 'out of range';
  }
  return score >= 50 ? 'pass' : 'fail';
}
```

Each guard handles one bad case in the same order as the original nesting. Test `'7'`, `-1`, `101`, `49` and `50`.

</details>

### Guided exercise 3: spot the safety net

You have to refactor `function f(list)`, which you have never seen. Name three inputs you would run through it *before* changing anything.

<details><summary>Check your answer</summary>

An empty list, a one-item list, and a typical list with a repeat or a negative value (anything that exercises the branches you can see). Record the outputs, and also record whether `list` was changed afterwards. Those results are your characterization tests.

</details>

## I. Practice problems

Open [problems.md](./problems.md). Every problem gives working but messy code. Rewrite it so that it behaves exactly the same and reads better, then compare with the solution. Suggested pacing: problems 1-10 (single moves) after re-reading C.3, problems 11-20 after section G, problems 21-30 (data models and rescans), then problems 31-40 (tidying stacks, queues, trees, graphs, windows and DP code from earlier topics). Finish with 41-50. From problem 31 on, speak your own *Say it aloud* paragraph before you open each solution.

## J. Mastery checklist

- [ ] I can state in one sentence what refactoring is and what it must not change.
- [ ] I can write characterization tests for code I did not write before changing it.
- [ ] I can replace a nested `if` with guard clauses and show with an assertion that the results are identical.
- [ ] I can replace an `if / else if` ladder with a lookup table or a list of rules.
- [ ] I can extract a repeated block into a helper with a descriptive verb name, passing a rule as a callback when needed.
- [ ] I can replace a nested-loop rescan with a `Set` or `Map` and state the old and new time complexity.
- [ ] I can spot code that changes its argument and make it return a new value instead.
- [ ] I can rename the variables of a stack, queue, heap or graph routine so the algorithm's invariant is readable.
- [ ] I can explain a finished solution aloud in four steps: restate, approach, complexity, tests.

## K. Revision

### Recap

Refactoring changes the shape of code, never its behaviour. You first build a safety net of tests (or keep the old version beside the new one), then apply small, named moves: rename, constant, guard clause, return the condition, lookup table, helper, copy first, records, better data structure. Each move gives something a name, a single home, or a flatter shape. Finally, you explain the result aloud in four steps: restate, approach, complexity, tests.

### Rules to remember

- Behaviour stays identical; fix bugs and add features in separate steps.
- Tests (or the old version) come before the first edit.
- One small change, then run the checks.
- Names say what a value is; comments say why.
- Handle bad cases first and return; keep the main path flat.
- Write each fact (rate, rule, direction list) once.
- Do not change the caller's data unless the task says to.
- A structure change (nested loop to `Set`) should come with the new Big O and what `n` is.
- Say the solution in four steps: restate, approach, complexity, tests.

### Self-test

1. What is the difference between refactoring and rewriting?

<details><summary>Answer</summary>

Refactoring keeps behaviour identical and only improves the structure. A rewrite is allowed to change behaviour, so it needs new tests and new decisions.

</details>

2. Why must you write tests before refactoring code you did not write?

<details><summary>Answer</summary>

Without them, you cannot tell whether a change preserved behaviour. The tests record what the code does today, including its odd cases.

</details>

3. Rewrite `if (a && b) return false; return true;` as one return statement.

<details><summary>Answer</summary>

`return !(a && b);`, which is also `return !a || !b;`.

</details>

4. A function loops over `names` and `scores` using the same index `i`. Which move cures this, and why?

<details><summary>Answer</summary>

Replace the parallel arrays with an array of records such as `{ name, score }`. Related values then stay together and cannot get out of step when one array is changed.

</details>

5. Name the four steps of explaining a solution aloud.

<details><summary>Answer</summary>

Restate the problem, describe the approach and why it works, give the time and space complexity (saying what `n` is), and name the tests you would run.

</details>

**Previous:** [Mixed Algorithm and Pattern Interview Problems](../04-algorithm-and-pattern-interview-problems/lesson.md) · **Next:** [Phase 8 checkpoint](../../assessments/phase-8-checkpoint.md)
