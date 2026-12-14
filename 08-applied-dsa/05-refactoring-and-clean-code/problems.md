# Clean Code, Refactoring and Explaining Solutions: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 8** · **Level 3**
> **Prerequisites:** [Mixed Algorithm and Pattern Interview Problems](../04-algorithm-and-pattern-interview-problems/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Rewrite working but messy code so that it reads clearly and behaves **exactly** the same.
- Choose the right small move: rename, named constant, guard clause, returned condition, lookup table, helper, copy first, records, or a better data structure.
- Build a safety net (the old function beside the new one, plus assertions) before and during every change.
- Spot when a structural change also changes the Big O, and state the new time and space with `n` defined.
- Tidy the stack, queue, search, window, tree, graph and DP code you wrote in earlier topics.
- Explain a finished solution aloud in four steps: restate, approach, complexity, tests.

## The concept in brief

**Refactoring** means improving the inside of code while its observable behaviour stays identical. In every problem you receive a **messy but correct** function, a behaviour spec, and a starter with the messy function included. You write the clean version under the name shown in the stub. The messy function stays in your file as a reference so you can compare both on many inputs.

Behaviour includes what is **returned** and what is **changed** (for example, the caller's array). If a problem says to keep a quirk, keep it: a refactor is not the moment to fix it.

## Syntax and important rules

There is no new syntax. These rules apply to every problem:

1. **Record first.** Run the messy code on typical, boundary and odd inputs before editing.
2. **One move at a time**, then re-run your comparison.
3. **Keep the public name and parameters** shown in the stub. The messy function's name ends in a hint of its mess (`Messy`, `Old`, or a cryptic name) and is never your answer.
4. **Do not change behaviour.** No new validation, no new features, no fixing bugs not mentioned.
5. **Names say what; comments say why.** Do not write a comment that repeats the code.
6. **Return values, do not print**, unless printing is the point (then test with a capture helper).
7. When the shape of the code changes the complexity, say so: time, auxiliary space, and what `n` is.

## Worked examples

### Worked Example 1: Late fee, three moves

**Restate.** `lateFeeMessy(d, m)` charges 1 per late day (0.5 for members), at most 10 in total, and 0 when nothing is late.

**Plan.** Rename the parameters, give the numbers names, replace the nesting with a guard clause, and compare on boundary values (0 days, a negative number, the cap).

```js
function lateFeeMessy(d, m) {
  let f;
  if (d > 0) {
    if (m) { f = d * 0.5; } else { f = d * 1; }
    if (f > 10) { f = 10; }
  } else { f = 0; }
  return f;
}

const FEE_PER_DAY = 1;
const MEMBER_FEE_PER_DAY = 0.5;
const MAX_FEE = 10;

function lateFee(daysLate, isMember) {
  if (daysLate <= 0) {
    return 0;
  }
  const feePerDay = isMember ? MEMBER_FEE_PER_DAY : FEE_PER_DAY;
  return Math.min(daysLate * feePerDay, MAX_FEE);
}

for (const [days, member] of [[0, true], [-3, false], [4, true], [10, false], [30, false], [30, true]]) {
  console.log(days, member, lateFee(days, member), lateFee(days, member) === lateFeeMessy(days, member));
}
```

```output
0 true 0 true
-3 false 0 true
4 true 2 true
10 false 10 true
30 false 10 true
30 true 10 true
```

Every row prints `true`, so the two versions agree on the boundary, negative and capped cases.

### Worked Example 2: a rescan becomes a Set, explained aloud

**Restate.** Return the first character that appears a second time, or `''` if none does.

```js
function firstRepeatMessy(text) {
  for (let i = 0; i < text.length; i++) {
    for (let j = 0; j < i; j++) {
      if (text[j] === text[i]) {
        return text[i];
      }
    }
  }
  return '';
}

function firstRepeatedCharacter(text) {
  const seen = new Set();
  for (const character of text) {
    if (seen.has(character)) {
      return character;
    }
    seen.add(character);
  }
  return '';
}

for (const text of ['abcb', 'abc', '', 'aa', 'xyzzy']) {
  console.log(JSON.stringify(text), JSON.stringify(firstRepeatedCharacter(text)), firstRepeatedCharacter(text) === firstRepeatMessy(text));
}
```

```output
"abcb" "b" true
"abc" "" true
"" "" true
"aa" "a" true
"xyzzy" "z" true
```

**Say it aloud.** "Given a string, I return the first character seen twice, or an empty string. I walk once and keep a Set of characters already seen; the first character already in the Set is the answer. Time is O(n) on average and extra space is O(k) for k distinct characters, where n is the length. The old version rescanned the prefix for every character, O(n^2). I would test an empty string, no repeat, an immediate repeat, and a repeat late in the text, and I compared old and new on all of them."

## How to use this file

Work in order. Problems 1-10 each use one move, 11-20 combine moves and read the code for odd behaviour, 21-30 change data models, 31-40 tidy code from earlier topics, and 41-50 are larger refactors. Write your version first, then run it against the messy one in your own test file. Open the solution only after you can say your approach aloud. From Problem 31 on, every solution ends with a **Say it aloud** paragraph to compare with your own.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 01 | Say What the Variables Mean | Beginner | Rename variables and parameters |
| 02 | Name the Magic Seconds | Beginner | Replace magic numbers with named constants |
| 03 | Return the Condition | Beginner | Replace if/else returning true/false with the condition itself |
| 04 | Flatten with a Guard Clause | Beginner | Replace nested ifs with guard clauses |
| 05 | Lookup Table for Day Names | Beginner | Replace an if/else ladder with a Map lookup |
| 06 | Name the Long Condition | Beginner | Extract a long boolean into named parts |
| 07 | Remove the Needless Temporaries | Beginner | Delete variables that only carry a value one step |
| 08 | Replace the Flag with an Early Return | Beginner | Early return instead of a flag variable |
| 09 | Use length, Not a Hand-Made Counter | Beginner | Remove state that duplicates what already exists |
| 10 | Drop the Comparisons to true and false | Beginner | Simplify comparisons against boolean literals |
| 11 | Weekend Check Without Repeats | Beginner | Replace repeated comparisons with a Set |
| 12 | One Expression for Plural Words | Beginner | Replace assign-in-branches with a conditional expression |
| 13 | Shipping Rates as a Table of Rules | Beginner | Replace a range ladder with an ordered list of rules |
| 14 | Switch Statement to Object Lookup | Beginner | Replace a switch with an object lookup (and its trap) |
| 15 | Extract the Repeated Capitalizing | Beginner | Extract a helper from copy-pasted lines |
| 16 | Delete Dead Code and Unused Variables | Beginner | Remove code that has no effect |
| 17 | Untangle the Negations | Beginner | Simplify nested negations with De Morgan's laws |
| 18 | Default Values in the Signature | Beginner | Replace argument checks with default parameters |
| 19 | Replace the Flag Argument with Two Functions | Beginner | Split a boolean-flag parameter into two named functions |
| 20 | Replace Commentary With Names | Beginner | Let names replace explanatory comments, keep the "why" comments |
| 21 | Ticket Price Rules | Basic | Combine guards, constants and a helper in one refactor |
| 22 | Keep the Quirk When Naming a Test | Basic | Preserve odd behaviour while naming a condition |
| 23 | Parallel Arrays to Records | Basic | Replace two arrays kept in step with records |
| 24 | Stop Mutating the Argument | Basic | Return a new array instead of editing the caller's array |
| 25 | Split Printing From Calculating | Basic | One job per function: separate the calculation from the printing |
| 26 | Pass the Rule In | Basic | Merge near-identical loops into one helper that takes the rule |
| 27 | Four Directions, Written Once | Basic | Replace four pasted neighbour checks with a direction list |
| 28 | Flatten a Loop With continue | Basic | Flatten nested ifs in a loop with a helper and continue |
| 29 | Tidy the Frequency Counter | Basic | Simplify counting boilerplate in a frequency object |
| 30 | Let join Do the Gluing | Basic | Use a built-in for a hand-written loop with a special last item |
| 31 | Brackets With a Pairs Table | Intermediate | Tidy stack code with a closer-to-opener table |
| 32 | Name the Queue Rotation | Intermediate | Name the steps of a queue simulation |
| 33 | Make Binary Search Readable | Intermediate | Rename binary search variables and replace the done flag |
| 34 | Pointers With Names and No Flag | Intermediate | Clean a two-pointer loop: named helper, early return |
| 35 | Stop Re-Adding the Window | Intermediate | Replace a rescanning inner loop with a rolling sum |
| 36 | Trim the Tree Height Function | Intermediate | Merge repeated null checks into a recursion base case |
| 37 | Readable Breadth-First Hops | Intermediate | Tidy BFS: one queue of pairs, a Set, no stray variable |
| 38 | Replace the Magic Infinity | Intermediate | Name the sentinel in a DP table |
| 39 | Interval Merge With Clear Names | Intermediate | Clarify interval merging and stop reordering the caller's array |
| 40 | Prefix Sums Instead of Rescans | Intermediate | Replace repeated range scans with a prefix-sum table |
| 41 | Pair Search Without Rescanning | Medium | Replace a nested-loop pair search with a Set of seen values |
| 42 | Group by a Key, Not by Rescanning | Medium | Replace a used-flags rescan with a Map keyed by a canonical form |
| 43 | Cut the Long Order Processor | Medium | Split one long function into validate, price and total steps |
| 44 | Transitions as Data | Medium | Replace a nested state ladder with a transition table |
| 45 | Command Handlers in a Table | Medium | Replace a command ladder with a table of handler functions |
| 46 | Return the Count, Drop the Global | Medium | Remove shared mutable state from a recursive count |
| 47 | Name the Matrix Rotation Indexes | Medium | Replace index arithmetic with a named helper |
| 48 | Wrap Text Without Flags | Medium | Remove a first-item flag by treating the last line as the working line |
| 49 | Tidy a Small Class | Medium | Rename fields and remove duplicated validation in a class |
| 50 | Refactor Then Explain Aloud | Medium | Refactor a brute-force scan into a window and explain it in four steps |

## Problems

### Problem 01: Say What the Variables Mean

- **Difficulty:** Beginner
- **Concepts:** rename, intention-revealing names
- **Problem description:** `cost1` adds tax to an order, but nothing in it says so. Rewrite it as `invoiceTotal` with names that explain each value. Do not change the arithmetic.
- **Input:** `quantity` (items bought), `unitPrice` (price of one item), `taxPercent` (for example 10 means 10%).
- **Output:** The subtotal plus the tax, as a number.
- **Constraints:** All inputs are non-negative whole numbers.
- **Example:**

  ```text
  Input:  invoiceTotal(3, 20, 10)
  Output: 66
  Input:  invoiceTotal(0, 20, 10)
  Output: 0
  Input:  invoiceTotal(5, 4, 0)
  Output: 20
  ```

- **Explanation:** 3 items at 20 is a subtotal of 60. Tax is 60 * 10 / 100 = 6. The total is 66.
- **Hints:**
  - **Hint 1:** Which of `a`, `b`, `c` is a count, which is a price, which is a percentage?
  - **Hint 2:** `x` and `y` also deserve names: one is a subtotal, one is the tax.
  - **Hint 3:** subtotal = quantity * unitPrice; tax = subtotal * taxPercent / 100; return subtotal + tax.
- **Starter code:**

  ```js
  function cost1(a, b, c) {
    let x = a * b;
    let y = x * c / 100;
    let z = x + y;
    return z;
  }

  function invoiceTotal(quantity, unitPrice, taxPercent) {
    // TODO: same arithmetic as cost1, with names that explain each value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Name the Magic Seconds

- **Difficulty:** Beginner
- **Concepts:** named constants, integer division with `Math.floor`
- **Problem description:** `fmt` turns a number of seconds into text such as `1d 2h 3m`. The numbers 86400, 3600 and 60 are unexplained. Rewrite it as `formatDuration` using named constants, keeping the output identical.
- **Input:** `totalSeconds`: a non-negative whole number.
- **Output:** A string `Xd Yh Zm`; leftover seconds are dropped.
- **Constraints:** `0 <= totalSeconds <= 10000000`.
- **Example:**

  ```text
  Input:  formatDuration(93784)
  Output: '1d 2h 3m'
  Input:  formatDuration(59)
  Output: '0d 0h 0m'
  Input:  formatDuration(3600)
  Output: '0d 1h 0m'
  ```

- **Explanation:** 93784 = 86400 + 7200 + 180 + 4: one day, two hours, three minutes and 4 leftover seconds that are dropped.
- **Hints:**
  - **Hint 1:** Where does 86400 come from? Write it as a product of named parts.
  - **Hint 2:** Define `SECONDS_PER_MINUTE`, `SECONDS_PER_HOUR` and `SECONDS_PER_DAY` once, near the top.
  - **Hint 3:** days = floor(total / perDay); hours = floor((total % perDay) / perHour); minutes = floor((total % perHour) / perMinute).
- **Starter code:**

  ```js
  function fmt(s) {
    const d = Math.floor(s / 86400);
    const h = Math.floor((s % 86400) / 3600);
    const m = Math.floor((s % 3600) / 60);
    return d + 'd ' + h + 'h ' + m + 'm';
  }

  function formatDuration(totalSeconds) {
    // TODO: same output as fmt, with named constants instead of 86400, 3600, 60
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Return the Condition

- **Difficulty:** Beginner
- **Concepts:** return the condition, boolean expressions
- **Problem description:** `leapOld` uses a ladder of `if` and `else` to return `true` or `false`. Rewrite it as `isLeapYear` as a single `return` of a boolean expression.
- **Input:** `year`: a whole number.
- **Output:** `true` when the year is a leap year (divisible by 4, except century years that are not divisible by 400).
- **Constraints:** `1 <= year <= 9999`.
- **Example:**

  ```text
  Input:  isLeapYear(2000)
  Output: true
  Input:  isLeapYear(1900)
  Output: false
  Input:  isLeapYear(2024)
  Output: true
  ```

- **Explanation:** 2000 is divisible by 400, so it is a leap year. 1900 is a century not divisible by 400. 2024 is divisible by 4 only.
- **Hints:**
  - **Hint 1:** A comparison already produces `true` or `false`. Why return those words by hand?
  - **Hint 2:** The ladder says: yes if divisible by 400; otherwise no if divisible by 100; otherwise yes if divisible by 4.
  - **Hint 3:** return (divisible by 4 and not by 100) or (divisible by 400).
- **Starter code:**

  ```js
  function leapOld(year) {
    if (year % 400 === 0) {
      return true;
    } else if (year % 100 === 0) {
      return false;
    } else if (year % 4 === 0) {
      return true;
    } else {
      return false;
    }
  }

  function isLeapYear(year) {
    // TODO: one return statement with the same results as leapOld
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Flatten with a Guard Clause

- **Difficulty:** Beginner
- **Concepts:** guard clauses, early return, flat structure
- **Problem description:** `withdrawOld` nests three `if` statements and fills a `status` variable. Flatten it into `withdrawalStatus`: handle each bad case first and `return` at once. The order in which the cases are checked must not change.
- **Input:** `balance` (number), `amount` (number), `isFrozen` (boolean).
- **Output:** `'frozen'`, `'invalid amount'` (amount is 0 or less), `'insufficient funds'` (amount above balance) or `'ok'`, checked in that order.
- **Constraints:** Numbers are whole; no other input types.
- **Example:**

  ```text
  Input:  withdrawalStatus(100, 30, false)
  Output: 'ok'
  Input:  withdrawalStatus(100, 30, true)
  Output: 'frozen'
  Input:  withdrawalStatus(100, 0, false)
  Output: 'invalid amount'
  ```

- **Explanation:** 30 is positive and within 100 on an active account, so `'ok'`. A frozen account answers `'frozen'` before the amount is looked at.
- **Hints:**
  - **Hint 1:** Read the nesting from the outside in: which check happens first?
  - **Hint 2:** Each `else` holds one failure message. Turn every failure into `if (...) { return ...; }`.
  - **Hint 3:** if frozen return 'frozen'; if amount <= 0 return 'invalid amount'; if amount > balance return 'insufficient funds'; return 'ok'.
- **Starter code:**

  ```js
  function withdrawOld(balance, amount, isFrozen) {
    let status;
    if (!isFrozen) {
      if (amount > 0) {
        if (amount <= balance) {
          status = 'ok';
        } else {
          status = 'insufficient funds';
        }
      } else {
        status = 'invalid amount';
      }
    } else {
      status = 'frozen';
    }
    return status;
  }

  function withdrawalStatus(balance, amount, isFrozen) {
    // TODO: guard clauses, same answers and same order of checks as withdrawOld
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Lookup Table for Day Names

- **Difficulty:** Beginner
- **Concepts:** `Map`, lookup table, strict key matching
- **Problem description:** `dayNameOld` is a ladder of seven `if` statements. Replace it with a lookup table in `dayName`. Keep one quirk: only the real number 1 to 7 is accepted, so the text `'3'` is still `'unknown'`.
- **Input:** `dayNumber`: any value.
- **Output:** `'Monday'` for 1 up to `'Sunday'` for 7; `'unknown'` for anything else.
- **Constraints:** Input may be a number, a string or `undefined`.
- **Example:**

  ```text
  Input:  dayName(1)
  Output: 'Monday'
  Input:  dayName(7)
  Output: 'Sunday'
  Input:  dayName(8)
  Output: 'unknown'
  ```

- **Explanation:** 1 is the first key. 8 has no key. The string `'3'` is a different key from the number 3, exactly as `===` treats it.
- **Hints:**
  - **Hint 1:** A ladder of equal comparisons maps a key to a value. Which structure stores key and value pairs?
  - **Hint 2:** A plain object turns numeric keys into text, so `obj['3']` would match. Which structure keeps the type?
  - **Hint 3:** Build a Map from number to name; if the Map has the key, return its value; otherwise return 'unknown'.
- **Starter code:**

  ```js
  function dayNameOld(n) {
    if (n === 1) { return 'Monday'; }
    if (n === 2) { return 'Tuesday'; }
    if (n === 3) { return 'Wednesday'; }
    if (n === 4) { return 'Thursday'; }
    if (n === 5) { return 'Friday'; }
    if (n === 6) { return 'Saturday'; }
    if (n === 7) { return 'Sunday'; }
    return 'unknown';
  }

  function dayName(dayNumber) {
    // TODO: look the number up in a Map instead of a ladder of ifs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Name the Long Condition

- **Difficulty:** Beginner
- **Concepts:** named booleans, constants, readable conditions
- **Problem description:** `shipFreeOld` packs three cases into one `if`, repeating the box limit three times. Rewrite it as `qualifiesForFreeShipping` using named parts so the rule reads like a sentence. The rule: the order must fit one box (20 items or fewer) and meet a spending minimum of 50, or 25 for members, or 30 on holidays.
- **Input:** `total` (number), `isMember` (boolean), `itemCount` (number), `isHoliday` (boolean).
- **Output:** `true` or `false`.
- **Constraints:** Non-negative numbers.
- **Example:**

  ```text
  Input:  qualifiesForFreeShipping(60, false, 10, false)
  Output: true
  Input:  qualifiesForFreeShipping(30, true, 10, false)
  Output: true
  Input:  qualifiesForFreeShipping(30, false, 10, false)
  Output: false
  ```

- **Explanation:** 60 reaches the normal minimum of 50. A member needs only 25. 30 does not reach 50 for a non-member on a normal day. 21 items do not fit one box, whatever the total.
- **Hints:**
  - **Hint 1:** Which sub-condition is repeated in all three branches?
  - **Hint 2:** Pull it out as `fitsInOneBox`. Name the spending test too.
  - **Hint 3:** meetsMinimum = total >= 50 or (member and total >= 25) or (holiday and total >= 30); return fitsInOneBox and meetsMinimum.
- **Starter code:**

  ```js
  function shipFreeOld(total, isMember, itemCount, isHoliday) {
    if ((total >= 50 && itemCount <= 20) ||
        (isMember && total >= 25 && itemCount <= 20) ||
        (isHoliday && total >= 30 && itemCount <= 20)) {
      return true;
    }
    return false;
  }

  function qualifiesForFreeShipping(total, isMember, itemCount, isHoliday) {
    // TODO: named constants and named booleans, same answers as shipFreeOld
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Remove the Needless Temporaries

- **Difficulty:** Beginner
- **Concepts:** redundant variables, direct return
- **Problem description:** `avg3Old` starts a total at 0, adds one number per line, stores a result in yet another variable and returns it. Rewrite it as `averageOfThree` with no variable that only passes a value along.
- **Input:** `first`, `second`, `third`: numbers.
- **Output:** Their average.
- **Constraints:** Finite numbers.
- **Example:**

  ```text
  Input:  averageOfThree(1, 2, 3)
  Output: 2
  Input:  averageOfThree(10, 0, 5)
  Output: 5
  Input:  averageOfThree(0, 0, 0)
  Output: 0
  ```

- **Explanation:** (1 + 2 + 3) / 3 = 2. For the additional test, 5 / 3 is the same decimal in both versions because the additions happen in the same order.
- **Hints:**
  - **Hint 1:** Which variables are written once and then read once on the next line?
  - **Hint 2:** `total = 0; total = total + a;` can be one expression.
  - **Hint 3:** return (first + second + third) / 3, with no helper variables.
- **Starter code:**

  ```js
  function avg3Old(a, b, c) {
    let total;
    total = 0;
    total = total + a;
    total = total + b;
    total = total + c;
    let result;
    result = total / 3;
    return result;
  }

  function averageOfThree(first, second, third) {
    // TODO: the same average without needless variables
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Replace the Flag with an Early Return

- **Difficulty:** Beginner
- **Concepts:** flag variable, early return, `for...of`
- **Problem description:** `negativeOld` sets a flag when it sees a negative number, but it keeps scanning the whole array anyway. Rewrite it as `hasNegativeNumber` with a `for...of` loop and an early `return`.
- **Input:** `numbers`: an array of numbers.
- **Output:** `true` if any number is below 0, otherwise `false`.
- **Constraints:** The array may be empty.
- **Example:**

  ```text
  Input:  hasNegativeNumber([3, -1, 4])
  Output: true
  Input:  hasNegativeNumber([3, 0, 4])
  Output: false
  Input:  hasNegativeNumber([])
  Output: false
  ```

- **Explanation:** -1 is below 0, so the answer is `true`. In `[3, 0, 4]` 0 is not negative.
- **Hints:**
  - **Hint 1:** Once you have seen one negative number, does anything later change the answer?
  - **Hint 2:** If you can return the moment you find it, the flag has no job left.
  - **Hint 3:** for each number: if number < 0 return true. After the loop return false.
- **Starter code:**

  ```js
  function negativeOld(numbers) {
    let found = false;
    for (let i = 0; i < numbers.length; i++) {
      if (numbers[i] < 0) {
        found = true;
      }
    }
    return found;
  }

  function hasNegativeNumber(numbers) {
    // TODO: early return, no flag variable
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Use length, Not a Hand-Made Counter

- **Difficulty:** Beginner
- **Concepts:** redundant state, `length`, index of the last item
- **Problem description:** `lastItemOld` counts the items in a loop and then uses the count to find the last one. The array already knows its length. Rewrite it as `lastItem` without a counter and without a loop. An empty array must still give `undefined`.
- **Input:** `list`: an array of any values.
- **Output:** The last item, or `undefined` when the list is empty.
- **Constraints:** The list contains no holes.
- **Example:**

  ```text
  Input:  lastItem([4, 5, 6])
  Output: 6
  Input:  lastItem([])
  Output: undefined
  Input:  lastItem(['x'])
  Output: 'x'
  ```

- **Explanation:** The last index is length minus 1. For an empty list that index is -1, and reading it gives `undefined`.
- **Hints:**
  - **Hint 1:** What does `list.length` tell you without any loop?
  - **Hint 2:** The last item sits at index `length - 1`.
  - **Hint 3:** return list[list.length - 1]; check what an index of -1 gives on an empty array.
- **Starter code:**

  ```js
  function lastItemOld(list) {
    let count = 0;
    for (let i = 0; i < list.length; i++) {
      count = count + 1;
    }
    if (count === 0) {
      return undefined;
    }
    return list[count - 1];
  }

  function lastItem(list) {
    // TODO: no counter, no loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Drop the Comparisons to true and false

- **Difficulty:** Beginner
- **Concepts:** `=== true`, `=== false`, `!`, readable conditions
- **Problem description:** `doorOld` writes `=== true` and `=== false` on values that are already booleans. Rewrite it as `doorDecision` so the conditions read like English.
- **Input:** `isAdult`, `hasId`, `isBanned`: booleans.
- **Output:** `'enter'` if adult with an ID and not banned; otherwise `'banned'` if banned; otherwise `'wait'`.
- **Constraints:** All three inputs are always `true` or `false`.
- **Example:**

  ```text
  Input:  doorDecision(true, true, false)
  Output: 'enter'
  Input:  doorDecision(true, true, true)
  Output: 'banned'
  Input:  doorDecision(false, true, false)
  Output: 'wait'
  ```

- **Explanation:** Banned people are refused even when they meet the other rules. A missing ID or age means waiting.
- **Hints:**
  - **Hint 1:** What does `isBanned === false` mean in plain words?
  - **Hint 2:** A boolean is already `true` or `false`: use it directly or negate it with `!`.
  - **Hint 3:** if isAdult and hasId and not isBanned: 'enter'; else if isBanned: 'banned'; else 'wait'.
- **Starter code:**

  ```js
  function doorOld(isAdult, hasId, isBanned) {
    if (isAdult === true && hasId === true && isBanned === false) {
      return 'enter';
    }
    if (isBanned === true) {
      return 'banned';
    }
    return 'wait';
  }

  function doorDecision(isAdult, hasId, isBanned) {
    // TODO: same answers, no comparison against true or false
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Weekend Check Without Repeats

- **Difficulty:** Beginner
- **Concepts:** `Set`, membership test, one list of valid values
- **Problem description:** `weekendOld` repeats the same `return true` for four spellings of the weekend. Rewrite it as `isWeekendDay` with a `Set` of weekend spellings. Matching stays case-sensitive.
- **Input:** `day`: any value.
- **Output:** `true` for `'Saturday'`, `'Sunday'`, `'Sat'` or `'Sun'`; otherwise `false`.
- **Constraints:** Spelling must match exactly; `'sunday'` is not accepted.
- **Example:**

  ```text
  Input:  isWeekendDay('Sat')
  Output: true
  Input:  isWeekendDay('Monday')
  Output: false
  Input:  isWeekendDay('sunday')
  Output: false
  ```

- **Explanation:** `'Sat'` is in the list. `'Monday'` is not. Lowercase `'sunday'` does not match any spelling exactly.
- **Hints:**
  - **Hint 1:** What do the four `if` statements have in common except the text?
  - **Hint 2:** A collection of allowed values plus one membership test replaces them all.
  - **Hint 3:** Put the four spellings in a Set; return whether the Set has the day.
- **Starter code:**

  ```js
  function weekendOld(day) {
    if (day === 'Saturday') { return true; }
    if (day === 'Sunday') { return true; }
    if (day === 'Sat') { return true; }
    if (day === 'Sun') { return true; }
    return false;
  }

  function isWeekendDay(day) {
    // TODO: one Set of valid spellings and one membership test
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: One Expression for Plural Words

- **Difficulty:** Beginner
- **Concepts:** conditional (ternary) expression, template literal, `const`
- **Problem description:** `labelOld` declares a `let` variable and assigns it in two branches. Rewrite it as `countLabel` with a `const` and a conditional expression for the plural ending.
- **Input:** `count` (whole number, can be 0 or negative), `word` (singular noun).
- **Output:** `'1 cat'` for a count of exactly 1, otherwise the word with `s` added.
- **Constraints:** Plain nouns that take an `s`.
- **Example:**

  ```text
  Input:  countLabel(1, 'cat')
  Output: '1 cat'
  Input:  countLabel(3, 'cat')
  Output: '3 cats'
  Input:  countLabel(0, 'cat')
  Output: '0 cats'
  ```

- **Explanation:** Only exactly 1 is singular. 0 and negative counts are plural in this rule.
- **Hints:**
  - **Hint 1:** Both branches build almost the same text. What is the only difference?
  - **Hint 2:** Name the ending (`''` or `'s'`) and build the text once.
  - **Hint 3:** suffix = count === 1 ? '' : 's'; return count + ' ' + word + suffix.
- **Starter code:**

  ```js
  function labelOld(n, w) {
    let s;
    if (n === 1) {
      s = n + ' ' + w;
    } else {
      s = n + ' ' + w + 's';
    }
    return s;
  }

  function countLabel(count, word) {
    // TODO: build the text once; only the ending differs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Shipping Rates as a Table of Rules

- **Difficulty:** Beginner
- **Concepts:** array of rules, first match wins, fallback value
- **Problem description:** `shipOld` maps a weight to a price with an `if / else if` ladder. Rewrite it as `shippingCost` with a list of rules checked from the smallest limit to the largest, plus a fallback price.
- **Input:** `weightKg`: a number.
- **Output:** 4 up to and including 1 kg, 9 up to 5 kg, 15 up to 20 kg, otherwise 40.
- **Constraints:** Any number, including decimals.
- **Example:**

  ```text
  Input:  shippingCost(0.5)
  Output: 4
  Input:  shippingCost(1)
  Output: 4
  Input:  shippingCost(5.1)
  Output: 15
  ```

- **Explanation:** 0.5 and exactly 1 are within the first limit. 5.1 is above 5 but within 20.
- **Hints:**
  - **Hint 1:** Each branch has a limit and a price. Which is the data and which is the logic?
  - **Hint 2:** Store `{ upToKg, cost }` records in order, narrowest first, and return the first match.
  - **Hint 3:** for each rule: if weight <= rule.upToKg return rule.cost. After the loop return the fallback.
- **Starter code:**

  ```js
  function shipOld(w) {
    if (w <= 1) {
      return 4;
    } else if (w <= 5) {
      return 9;
    } else if (w <= 20) {
      return 15;
    } else {
      return 40;
    }
  }

  function shippingCost(weightKg) {
    // TODO: a list of { upToKg, cost } rules and one loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Switch Statement to Object Lookup

- **Difficulty:** Beginner
- **Concepts:** object lookup table, `hasOwnProperty`, inherited keys
- **Problem description:** `coinOld` uses a `switch` to turn a coin name into cents. Rewrite it as `coinValue` with an object lookup. Unknown names, including tricky ones like `'toString'`, must still give 0.
- **Input:** `name`: a string.
- **Output:** 1, 5, 10 or 25 for `'penny'`, `'nickel'`, `'dime'`, `'quarter'`; otherwise 0.
- **Constraints:** The name is always a string.
- **Example:**

  ```text
  Input:  coinValue('dime')
  Output: 10
  Input:  coinValue('quarter')
  Output: 25
  Input:  coinValue('button')
  Output: 0
  ```

- **Explanation:** `'button'` is not in the table. `'toString'` exists on every object as an inherited key, so a naive `COIN_VALUES[name] || 0` would return a function.
- **Hints:**
  - **Hint 1:** What are the key and the value in each `case`?
  - **Hint 2:** Objects inherit keys such as `toString`. Check that the key belongs to the object itself.
  - **Hint 3:** return table.hasOwnProperty(name) ? table[name] : 0.
- **Starter code:**

  ```js
  function coinOld(name) {
    switch (name) {
      case 'penny':
        return 1;
      case 'nickel':
        return 5;
      case 'dime':
        return 10;
      case 'quarter':
        return 25;
      default:
        return 0;
    }
  }

  function coinValue(name) {
    // TODO: an object lookup that is safe for names like 'toString'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Extract the Repeated Capitalizing

- **Difficulty:** Beginner
- **Concepts:** helper function, DRY (one home for each fact)
- **Problem description:** `badgeOld` capitalises three pieces of text with the same expression pasted three times. Extract a helper `capitalizeWord` and use it in `nameBadge`. The badge is the title, first name and last name, each capitalised, separated by single spaces.
- **Input:** `firstName`, `lastName`, `title`: strings (may be empty).
- **Output:** `'Title First Last'` with each part: first letter upper-case, the rest lower-case.
- **Constraints:** Plain letters; an empty part stays empty but its spaces remain.
- **Example:**

  ```text
  Input:  nameBadge('ada', 'LOVELACE', 'dr')
  Output: 'Dr Ada Lovelace'
  Input:  nameBadge('x', 'y', 'z')
  Output: 'Z X Y'
  Input:  nameBadge('', 'b', 'c')
  Output: 'C  B'
  ```

- **Explanation:** Each part is capitalised on its own. The empty first name leaves two spaces between `'C'` and `'B'`.
- **Hints:**
  - **Hint 1:** Which expression appears three times, identical except for the input?
  - **Hint 2:** Give that expression a verb name and call it three times.
  - **Hint 3:** capitalizeWord(text) = first character upper-case + the rest lower-case; badge = three calls joined by spaces.
- **Starter code:**

  ```js
  function badgeOld(first, last, title) {
    const t = title.charAt(0).toUpperCase() + title.slice(1).toLowerCase();
    const f = first.charAt(0).toUpperCase() + first.slice(1).toLowerCase();
    const l = last.charAt(0).toUpperCase() + last.slice(1).toLowerCase();
    return t + ' ' + f + ' ' + l;
  }

  function capitalizeWord(text) {
    // TODO: first letter upper-case, the rest lower-case
  }

  function nameBadge(firstName, lastName, title) {
    // TODO: use capitalizeWord three times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Delete Dead Code and Unused Variables

- **Difficulty:** Beginner
- **Concepts:** dead code, unused variables, initial values never read
- **Problem description:** `scoreLabelOld` contains an unused variable, an initial value that is always overwritten, a self-assignment and a copy that is never read. Rewrite it as `scoreLabel` without them, as a clear sequence of returns.
- **Input:** `score`: a number.
- **Output:** `'A'` for 90 or more, `'B'` for 80 or more, `'C'` for 70 or more, otherwise `'F'`.
- **Constraints:** Any number.
- **Example:**

  ```text
  Input:  scoreLabel(95)
  Output: 'A'
  Input:  scoreLabel(85)
  Output: 'B'
  Input:  scoreLabel(50)
  Output: 'F'
  ```

- **Explanation:** 95 is at least 90. 70 meets the C boundary exactly. 50 falls through to the last answer.
- **Hints:**
  - **Hint 1:** Which lines could you delete without changing any result?
  - **Hint 2:** After deleting them, each branch only picks a letter. Return it directly.
  - **Hint 3:** if score >= 90 return 'A'; if score >= 80 return 'B'; if score >= 70 return 'C'; return 'F'.
- **Starter code:**

  ```js
  function scoreLabelOld(score) {
    const unused = score * 2;
    let label = 'none';
    if (score >= 90) {
      label = 'A';
    } else if (score >= 80) {
      label = 'B';
    } else if (score >= 70) {
      label = 'C';
    } else {
      label = 'F';
    }
    if (score > 1000) {
      label = label;
    }
    const copy = label;
    return label;
  }

  function scoreLabel(score) {
    // TODO: same letters, none of the dead code
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Untangle the Negations

- **Difficulty:** Beginner
- **Concepts:** De Morgan's laws, `!`, `&&`, `||`
- **Problem description:** `retryOld` wraps its logic in layers of `!`. Rewrite it as `shouldRetry` with no outer negations, keeping the answers identical for every combination of inputs. De Morgan's laws: `!(a || b)` equals `!a && !b`, and `!(a && b)` equals `!a || !b`.
- **Input:** `attempts` (number), `isFatal`, `isTimeout`, `hasBudget` (booleans).
- **Output:** `true` when fewer than 3 attempts were made, the error is not fatal, and it was either a timeout or there is budget left.
- **Constraints:** The three flags are booleans.
- **Example:**

  ```text
  Input:  shouldRetry(1, false, true, false)
  Output: true
  Input:  shouldRetry(3, false, true, true)
  Output: false
  Input:  shouldRetry(1, true, true, true)
  Output: false
  ```

- **Explanation:** Fewer than 3 attempts, not fatal and a timeout gives `true`. The third attempt is already too many. A fatal error never retries.
- **Hints:**
  - **Hint 1:** Apply De Morgan to the first group: `!(!(attempts < 3) || isFatal)`.
  - **Hint 2:** Two negations cancel: `!(!x)` is `x`.
  - **Hint 3:** !(!A || F) = A && !F; !(!T && !B) = T || B; so the answer is A && !F && (T || B).
- **Starter code:**

  ```js
  function retryOld(attempts, isFatal, isTimeout, hasBudget) {
    return !(!(attempts < 3) || isFatal) && !(!isTimeout && !hasBudget);
  }

  function shouldRetry(attempts, isFatal, isTimeout, hasBudget) {
    // TODO: no outer negations, same answers as retryOld
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Default Values in the Signature

- **Difficulty:** Beginner
- **Concepts:** default parameters, `undefined` versus `null`
- **Problem description:** `greetOld` checks for `undefined` inside the function body and reassigns its parameters. Rewrite it as `greeting` with default parameter values. Note that `null` is not `undefined`, so `null` must not trigger a default.
- **Input:** `name` (default `'friend'`), `punctuation` (default `'!'`).
- **Output:** `'Hello, ' + name + punctuation`.
- **Constraints:** Arguments are text, `null` or missing.
- **Example:**

  ```text
  Input:  greeting()
  Output: 'Hello, friend!'
  Input:  greeting('Ada')
  Output: 'Hello, Ada!'
  Input:  greeting('Ada', '.')
  Output: 'Hello, Ada.'
  ```

- **Explanation:** With no arguments both defaults apply. A real value replaces the default. `null` is a real value, so it is printed.
- **Hints:**
  - **Hint 1:** What does JavaScript do when an argument is missing?
  - **Hint 2:** Write `name = 'friend'` in the parameter list.
  - **Hint 3:** function greeting(name = 'friend', punctuation = '!') { return 'Hello, ' + name + punctuation; }
- **Starter code:**

  ```js
  function greetOld(name, punctuation) {
    if (name === undefined) {
      name = 'friend';
    }
    if (punctuation === undefined) {
      punctuation = '!';
    }
    return 'Hello, ' + name + punctuation;
  }

  function greeting(name, punctuation) {
    // TODO: move the defaults into the parameter list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Replace the Flag Argument with Two Functions

- **Difficulty:** Beginner
- **Concepts:** flag argument, single-purpose functions
- **Problem description:** `convertTempOld(value, toFahrenheit)` does two different jobs depending on a flag, so calls like `convertTempOld(30, true)` are hard to read. Replace it with two functions, `celsiusToFahrenheit` and `fahrenheitToCelsius`.
- **Input:** A temperature number in the unit named by the function.
- **Output:** The converted number. Use `c * 9 / 5 + 32` and `(f - 32) * 5 / 9` exactly.
- **Constraints:** Finite numbers.
- **Example:**

  ```text
  Input:  celsiusToFahrenheit(100)
  Output: 212
  Input:  fahrenheitToCelsius(212)
  Output: 100
  Input:  celsiusToFahrenheit(0)
  Output: 32
  ```

- **Explanation:** Water boils at 100 C, which is 212 F. Freezing is 0 C or 32 F.
- **Hints:**
  - **Hint 1:** What does `true` mean at the call site `convertTempOld(30, true)`? Can a reader tell?
  - **Hint 2:** Each branch of the `if` becomes its own function with a self-explaining name.
  - **Hint 3:** celsiusToFahrenheit(c) = c * 9 / 5 + 32; fahrenheitToCelsius(f) = (f - 32) * 5 / 9.
- **Starter code:**

  ```js
  function convertTempOld(value, toFahrenheit) {
    if (toFahrenheit) {
      return value * 9 / 5 + 32;
    } else {
      return (value - 32) * 5 / 9;
    }
  }

  function celsiusToFahrenheit(celsius) {
    // TODO
  }

  function fahrenheitToCelsius(fahrenheit) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Replace Commentary With Names

- **Difficulty:** Beginner
- **Concepts:** naming, useful versus noisy comments, named constant
- **Problem description:** `chk` is correct but needs a comment on almost every line. Rewrite it as `isPrime` so that names carry the meaning. Keep a comment only for something a name cannot say: why testing up to the square root is enough.
- **Input:** `number`: a whole number (can be negative or zero).
- **Output:** `true` if it is a prime number, otherwise `false`.
- **Constraints:** `-1000 <= number <= 1000000`.
- **Example:**

  ```text
  Input:  isPrime(7)
  Output: true
  Input:  isPrime(1)
  Output: false
  Input:  isPrime(9)
  Output: false
  ```

- **Explanation:** 7 has no divisor besides 1 and itself. 1 is too small to be prime. 9 is divisible by 3.
- **Hints:**
  - **Hint 1:** Which comment would disappear if the function and variable names were better?
  - **Hint 2:** `n` and `i` can be `number` and `divisor`. The magic 2 is the smallest prime.
  - **Hint 3:** If number < 2 return false; for divisor = 2 while divisor * divisor <= number; if number % divisor === 0 return false; return true.
- **Starter code:**

  ```js
  function chk(n) {
    // check if n is prime
    if (n < 2) return false; // too small
    for (let i = 2; i * i <= n; i++) { // try each divisor
      if (n % i === 0) return false; // found one
    }
    return true; // no divisors
  }

  function isPrime(number) {
    // TODO: names instead of comments; keep one comment that explains why
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Ticket Price Rules

- **Difficulty:** Basic
- **Concepts:** guard clause, named constants, extracted helper
- **Problem description:** `ticketOld` computes a ticket price with nested branches, a mutable `p` and unexplained numbers. Rewrite it as `ticketPrice`: one guard for invalid ages, a helper `basePrice` for the age bands, named constants, and the weekend surcharge applied once.
- **Input:** `age` (number), `isStudent` (boolean), `isWeekend` (boolean).
- **Output:** `-1` for a negative age. Otherwise the base price (under 5: 0; under 13: 8; 65 or older: 9; else student 10, adult 15) plus a surcharge of 2 on weekends, but never charge a surcharge on a free ticket.
- **Constraints:** Booleans are real booleans.
- **Example:**

  ```text
  Input:  ticketPrice(30, false, false)
  Output: 15
  Input:  ticketPrice(30, true, true)
  Output: 12
  Input:  ticketPrice(3, false, true)
  Output: 0
  ```

- **Explanation:** An adult on a weekday pays 15. A student on a weekend pays 10 + 2. A 3-year-old is free, even at the weekend.
- **Hints:**
  - **Hint 1:** Which case returns before any price is computed?
  - **Hint 2:** The age bands decide the base price. The weekend surcharge is a separate step.
  - **Hint 3:** if age < 0 return -1; base = basePrice(age, isStudent); if base > 0 and weekend, base + surcharge; else base.
- **Starter code:**

  ```js
  function ticketOld(age, isStudent, isWeekend) {
    let p;
    if (age < 0) {
      p = -1;
    } else {
      if (age < 5) {
        p = 0;
      } else if (age < 13) {
        p = 8;
      } else if (age >= 65) {
        p = 9;
      } else {
        if (isStudent === true) { p = 10; } else { p = 15; }
      }
      if (p > 0 && isWeekend === true) {
        p = p + 2;
      }
    }
    return p;
  }

  function basePrice(age, isStudent) {
    // TODO: the age bands, as guard clauses
  }

  function ticketPrice(age, isStudent, isWeekend) {
    // TODO: invalid age first, then base price plus surcharge
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Keep the Quirk When Naming a Test

- **Difficulty:** Basic
- **Concepts:** behaviour preservation, `NaN`, named predicate
- **Problem description:** `scoreOrOld` replaces some "missing" scores with 50. Its list of missing values looks like it matches JavaScript's falsy values, but it does not: `false` is deliberately left alone. Extract the test into `isMissingScore` and use it in `scoreOrDefault`. Do **not** shorten it to `score || 50`.
- **Input:** `score`: any value.
- **Output:** 50 for `undefined`, `null`, `''`, `0` and `NaN`; every other value, including `false`, is returned unchanged.
- **Constraints:** Any value may be passed.
- **Example:**

  ```text
  Input:  scoreOrDefault(80)
  Output: 80
  Input:  scoreOrDefault(0)
  Output: 50
  Input:  scoreOrDefault(false)
  Output: false
  ```

- **Explanation:** 80 is a real score. 0 counts as missing in this quirky rule. `false` is not in the list, so it comes back unchanged.
- **Hints:**
  - **Hint 1:** Compare the listed values with `if (score)`. Which falsy value is absent from the list?
  - **Hint 2:** `NaN` is the only value not equal to itself; `Number.isNaN` detects it.
  - **Hint 3:** isMissingScore = score === undefined || null || '' || 0 || Number.isNaN(score); return missing ? 50 : score.
- **Starter code:**

  ```js
  function scoreOrOld(score) {
    let result = score;
    if (result === undefined || result === null || result === '' || result === 0 || result !== result) {
      result = 50;
    }
    return result;
  }

  function isMissingScore(score) {
    // TODO: true for the same five values as scoreOrOld
  }

  function scoreOrDefault(score) {
    // TODO: 50 for missing scores, the score itself otherwise
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Parallel Arrays to Records

- **Difficulty:** Basic
- **Concepts:** records (array of objects), parallel arrays, helper
- **Problem description:** `topStudentOld` keeps an index to walk two arrays at once. Rewrite it with a helper `pairUp` that builds `{ name, score }` records, and `topStudent` that finds the best record. Keep the tie rule: the earliest student wins.
- **Input:** `names` and `scores`: arrays of equal length.
- **Output:** The name of the highest scorer, or `undefined` for empty arrays.
- **Constraints:** Scores are numbers.
- **Example:**

  ```text
  Input:  topStudent(['Ann', 'Bo', 'Cy'], [70, 90, 80])
  Output: 'Bo'
  Input:  topStudent(['A', 'B'], [5, 5])
  Output: 'A'
  Input:  topStudent([], [])
  Output: undefined
  ```

- **Explanation:** Bo has 90, the highest. With equal scores, the first student stays the winner. Empty input has no winner.
- **Hints:**
  - **Hint 1:** What goes wrong if one array is reordered but the other is not?
  - **Hint 2:** Make one object per student, then scan the objects.
  - **Hint 3:** pairUp: for each index push { name: names[i], score: scores[i] }. Scan with best = undefined; replace only when score > best.score.
- **Starter code:**

  ```js
  function topStudentOld(names, scores) {
    let bi = 0;
    for (let i = 1; i < names.length; i++) {
      if (scores[i] > scores[bi]) {
        bi = i;
      }
    }
    return names[bi];
  }

  function pairUp(names, scores) {
    // TODO: one { name, score } record per student
  }

  function topStudent(names, scores) {
    // TODO: find the best record; the earliest wins a tie
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Stop Mutating the Argument

- **Difficulty:** Basic
- **Concepts:** mutation, `splice`, `Set`, new array
- **Problem description:** `dedupeOld` removes repeated items by deleting them from the caller's array with `splice`, and then returns that same array. Rewrite it as `removeRepeats`: return a **new** array of first occurrences in their original order, and leave the input untouched.
- **Input:** `list`: an array of numbers or strings (no `NaN`).
- **Output:** A new array with each value once, in order of first appearance.
- **Constraints:** The input must be the same after the call as before.
- **Example:**

  ```text
  Input:  removeRepeats([1, 2, 1, 3, 2])
  Output: [1, 2, 3]
  Input:  removeRepeats([])
  Output: []
  Input:  removeRepeats(['a', 'a'])
  Output: ['a']
  ```

- **Explanation:** Later copies of 1 and 2 are dropped. The order of first appearance stays 1, 2, 3.
- **Hints:**
  - **Hint 1:** Who else holds a reference to the array you receive?
  - **Hint 2:** Build the answer in a new array; remember what you have already added.
  - **Hint 3:** seen = new Set(); result = []; for each item: if not seen, add to seen and push to result.
- **Starter code:**

  ```js
  function dedupeOld(list) {
    for (let i = 0; i < list.length; i++) {
      for (let j = list.length - 1; j > i; j--) {
        if (list[j] === list[i]) {
          list.splice(j, 1);
        }
      }
    }
    return list;
  }

  function removeRepeats(list) {
    // TODO: return a new array; do not change list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Split Printing From Calculating

- **Difficulty:** Basic
- **Concepts:** single responsibility, returning versus printing, testable code
- **Problem description:** `printStatsOld` finds the minimum, maximum and mean of a list and prints them in one go, so only the printed text can be tested. Split it into `statsLine`, which **returns** the text, and `printStats`, which prints it. The printed text must stay the same.
- **Input:** `numbers`: a non-empty array of numbers.
- **Output:** `statsLine` returns `'min 2, max 9, mean 5'`; `printStats` prints that one line.
- **Constraints:** At least one number.
- **Example:**

  ```text
  Input:  statsLine([2, 4, 9])
  Output: 'min 2, max 9, mean 5'
  Input:  statsLine([7])
  Output: 'min 7, max 7, mean 7'
  Input:  statsLine([-3, 3])
  Output: 'min -3, max 3, mean 0'
  ```

- **Explanation:** 2, 4 and 9 have a smallest of 2, a largest of 9 and a total of 15 over 3 numbers, mean 5.
- **Hints:**
  - **Hint 1:** Which part of the function needs a screen? Which part only needs numbers?
  - **Hint 2:** Build the text in one function and return it; call `console.log` in a second function.
  - **Hint 3:** statsLine: loop for min, max, sum; return a string. printStats: console.log(statsLine(numbers)).
- **Starter code:**

  ```js
  function printStatsOld(numbers) {
    let min = numbers[0];
    let max = numbers[0];
    let sum = 0;
    for (let i = 0; i < numbers.length; i++) {
      if (numbers[i] < min) { min = numbers[i]; }
      if (numbers[i] > max) { max = numbers[i]; }
      sum += numbers[i];
    }
    console.log('min ' + min + ', max ' + max + ', mean ' + sum / numbers.length);
  }

  function statsLine(numbers) {
    // TODO: return the text, do not print
  }

  function printStats(numbers) {
    // TODO: print the line returned by statsLine
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Pass the Rule In

- **Difficulty:** Basic
- **Concepts:** callback parameter, predicate, filtering helper
- **Problem description:** `keepLongOld` and `keepShortOld` are two copies of the same loop that differ in one comparison. Write one helper `keepWhere(items, shouldKeep)` that takes the rule as a function, and rebuild both `keepLongWords` and `keepShortWords` on top of it. A word is long when it has more than 4 letters.
- **Input:** `words`: an array of strings; for `keepWhere`, `items` and a function `shouldKeep(item)` returning a boolean.
- **Output:** A new array of the matching items, in their original order.
- **Constraints:** The input array is not changed.
- **Example:**

  ```text
  Input:  keepLongWords(['tree', 'oak', 'banana'])
  Output: ['banana']
  Input:  keepShortWords(['tree', 'oak', 'banana'])
  Output: ['tree', 'oak']
  Input:  keepLongWords([])
  Output: []
  ```

- **Explanation:** `'tree'` has exactly 4 letters, so it is short. `'banana'` has 6 and is long.
- **Hints:**
  - **Hint 1:** What is the only difference between the two loops?
  - **Hint 2:** A rule that answers true or false for one item can be passed in as a function.
  - **Hint 3:** keepWhere: result = []; for each item, if shouldKeep(item) push it. Long = word => word.length > 4; short is its opposite.
- **Starter code:**

  ```js
  function keepLongOld(words) {
    const result = [];
    for (let i = 0; i < words.length; i++) {
      if (words[i].length > 4) {
        result.push(words[i]);
      }
    }
    return result;
  }

  function keepShortOld(words) {
    const result = [];
    for (let i = 0; i < words.length; i++) {
      if (words[i].length <= 4) {
        result.push(words[i]);
      }
    }
    return result;
  }

  function keepWhere(items, shouldKeep) {
    // TODO: one loop, the rule is a parameter
  }

  function keepLongWords(words) {
    // TODO
  }

  function keepShortWords(words) {
    // TODO
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Four Directions, Written Once

- **Difficulty:** Basic
- **Concepts:** direction list, bounds helper, grids
- **Problem description:** `openNeighborsOld` copies the same bounds-and-value check four times, once per direction. Rewrite it as `countOpenNeighbors` with a list of direction steps and a helper `isInsideGrid`. An open cell holds 0; the neighbours are up, down, left and right.
- **Input:** `grid` (non-empty rectangular array of arrays of 0 and 1), `row`, `col` (a valid cell).
- **Output:** How many of the four neighbours exist and hold 0.
- **Constraints:** The cell itself may hold any value; diagonals do not count.
- **Example:**

  ```text
  Input:  countOpenNeighbors([[0, 1, 0], [0, 0, 1], [1, 0, 0]], 1, 1)
  Output: 2
  Input:  countOpenNeighbors([[0, 1, 0], [0, 0, 1], [1, 0, 0]], 0, 0)
  Output: 1
  Input:  countOpenNeighbors([[1]], 0, 0)
  Output: 0
  ```

- **Explanation:** Around the centre, the cell below and the cell on the left hold 0; up and right hold 1. The corner (0, 0) has only down and right.
- **Hints:**
  - **Hint 1:** What changes between the four `if` statements: the row step or the column step?
  - **Hint 2:** Store each step as `[rowChange, colChange]` and loop.
  - **Hint 3:** DIRECTIONS = [[-1,0],[1,0],[0,-1],[0,1]]; for each, newRow/newCol; if inside the grid and equals 0, count.
- **Starter code:**

  ```js
  function openNeighborsOld(grid, row, col) {
    let count = 0;
    if (row > 0 && grid[row - 1][col] === 0) { count++; }
    if (row < grid.length - 1 && grid[row + 1][col] === 0) { count++; }
    if (col > 0 && grid[row][col - 1] === 0) { count++; }
    if (col < grid[0].length - 1 && grid[row][col + 1] === 0) { count++; }
    return count;
  }

  function isInsideGrid(grid, row, col) {
    // TODO
  }

  function countOpenNeighbors(grid, row, col) {
    // TODO: loop over a DIRECTIONS list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Flatten a Loop With continue

- **Difficulty:** Basic
- **Concepts:** `continue`, predicate helper, nested conditions
- **Problem description:** `sumValidOld` nests four `if` statements inside its loop to filter readings. Rewrite it as `sumValidReadings` with a helper `isValidReading` and a `continue` guard. A reading is valid when it is a number from 0 to 100 inclusive. `NaN` is not valid.
- **Input:** `readings`: an array of mixed values.
- **Output:** The sum of the valid readings (0 when none are valid).
- **Constraints:** Values may be numbers, text or `NaN`.
- **Example:**

  ```text
  Input:  sumValidReadings([10, 'x', 250, -5, 90, NaN])
  Output: 100
  Input:  sumValidReadings([])
  Output: 0
  Input:  sumValidReadings([100, 0])
  Output: 100
  ```

- **Explanation:** 10 and 90 are valid. `'x'` is text, 250 is too big, -5 is too small and `NaN` fails every comparison.
- **Hints:**
  - **Hint 1:** Read the nested conditions as one sentence joined by "and".
  - **Hint 2:** Name that sentence `isValidReading`, then skip invalid values with `continue`.
  - **Hint 3:** for each reading: if not isValidReading(reading) continue; total += reading.
- **Starter code:**

  ```js
  function sumValidOld(readings) {
    let total = 0;
    for (let i = 0; i < readings.length; i++) {
      if (typeof readings[i] === 'number') {
        if (readings[i] === readings[i]) {
          if (readings[i] >= 0) {
            if (readings[i] <= 100) {
              total += readings[i];
            }
          }
        }
      }
    }
    return total;
  }

  function isValidReading(value) {
    // TODO: a number from 0 to 100, never NaN
  }

  function sumValidReadings(readings) {
    // TODO: continue past invalid readings
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Tidy the Frequency Counter

- **Difficulty:** Basic
- **Concepts:** frequency object, `||` default, `for...of`
- **Problem description:** `countLettersOld` checks whether a key exists and writes two different update lines. Rewrite it as `countLetters` with one update line, while still returning an object that maps each character to how many times it occurs.
- **Input:** `text`: a string of ordinary (single-unit) characters.
- **Output:** An object such as `{ b: 1, a: 3, n: 2 }`.
- **Constraints:** Plain ASCII text; the empty string gives `{}`.
- **Example:**

  ```text
  Input:  countLetters('banana')
  Output: { b: 1, a: 3, n: 2 }
  Input:  countLetters('')
  Output: {}
  Input:  countLetters('aa')
  Output: { a: 2 }
  ```

- **Explanation:** `'banana'` has one b, three a and two n.
- **Hints:**
  - **Hint 1:** Both branches do "increase the count"; what differs is the starting value.
  - **Hint 2:** A missing key reads as `undefined`, which is falsy: `(counts[x] || 0)`.
  - **Hint 3:** for each letter: counts[letter] = (counts[letter] || 0) + 1.
- **Starter code:**

  ```js
  function countLettersOld(text) {
    const counts = {};
    for (let i = 0; i < text.length; i++) {
      const ch = text[i];
      if (counts[ch] === undefined) {
        counts[ch] = 1;
      } else {
        counts[ch] = counts[ch] + 1;
      }
    }
    return counts;
  }

  function countLetters(text) {
    // TODO: one update line per character
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Let join Do the Gluing

- **Difficulty:** Basic
- **Concepts:** `join`, separator logic, loop with a special case
- **Problem description:** `csvOld` builds a comma-separated line with a loop and an `if` that avoids a trailing comma. Rewrite it as `toCsvLine` using `join`. Valid input only: every item is a string or a number.
- **Input:** `values`: an array of strings and numbers.
- **Output:** The items joined by commas, with no spaces and no trailing comma.
- **Constraints:** No `null` or `undefined` items (`join` treats those differently from `+`).
- **Example:**

  ```text
  Input:  toCsvLine(['a', 'b', 'c'])
  Output: 'a,b,c'
  Input:  toCsvLine([])
  Output: ''
  Input:  toCsvLine([7])
  Output: '7'
  ```

- **Explanation:** Three items need two commas. An empty list needs none. One item needs none either.
- **Hints:**
  - **Hint 1:** The loop asks "am I on the last item?" every pass. What does a separator really mean?
  - **Hint 2:** A separator goes between items, not after each one. Arrays have a method for exactly that.
  - **Hint 3:** return values.join(',').
- **Starter code:**

  ```js
  function csvOld(values) {
    let line = '';
    for (let i = 0; i < values.length; i++) {
      line = line + values[i];
      if (i < values.length - 1) {
        line = line + ',';
      }
    }
    return line;
  }

  function toCsvLine(values) {
    // TODO: no loop and no last-item check
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Brackets With a Pairs Table

- **Difficulty:** Intermediate
- **Concepts:** stack, lookup table, early return
- **Problem description:** `balancedOld` checks brackets with a stack but repeats a branch for each closing bracket. Rewrite it as `isBalanced` with a `Map` from each closing bracket to its opening bracket, so that adding a bracket type is one table row.
- **Input:** `text`: a string; characters other than `()[]{}` are ignored.
- **Output:** `true` if every bracket closes in the right order, otherwise `false`.
- **Constraints:** The empty text is balanced.
- **Example:**

  ```text
  Input:  isBalanced('([]{})')
  Output: true
  Input:  isBalanced('(]')
  Output: false
  Input:  isBalanced('')
  Output: true
  ```

- **Explanation:** In `([]{})` every closer matches the latest unmatched opener. In `(]` the `]` meets `(` on top of the stack.
- **Hints:**
  - **Hint 1:** Which three branches differ only in a pair of characters?
  - **Hint 2:** Map closer to opener. Popping an empty array gives `undefined`, which never equals an opener.
  - **Hint 3:** for each char: if opener push; else if closer and pop() !== opener-for-closer return false. End: stack empty.
- **Starter code:**

  ```js
  function balancedOld(s) {
    const st = [];
    for (let i = 0; i < s.length; i++) {
      const c = s[i];
      if (c === '(' || c === '[' || c === '{') {
        st.push(c);
      } else if (c === ')') {
        if (st.length === 0 || st.pop() !== '(') { return false; }
      } else if (c === ']') {
        if (st.length === 0 || st.pop() !== '[') { return false; }
      } else if (c === '}') {
        if (st.length === 0 || st.pop() !== '{') { return false; }
      }
    }
    return st.length === 0;
  }

  function isBalanced(text) {
    // TODO: a Map of closer -> opener, one branch for closers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Name the Queue Rotation

- **Difficulty:** Intermediate
- **Concepts:** queue, `shift` and `push`, helper with a verb name
- **Problem description:** `lastLeftOld` plays an elimination game: people stand in a circle, every k-th person leaves, and it repeats until one is left. A counter `c` and a hidden `if` hide the real idea. Rewrite it as `lastPersonStanding` with a helper `moveFrontToBack` and a loop that says "skip k-1 people, remove the next".
- **Input:** `names` (array of strings), `step` (whole number >= 1).
- **Output:** The remaining name, or `undefined` if `names` is empty.
- **Constraints:** The input array must not be changed.
- **Example:**

  ```text
  Input:  lastPersonStanding(['A', 'B', 'C', 'D', 'E'], 2)
  Output: 'C'
  Input:  lastPersonStanding(['A', 'B', 'C'], 1)
  Output: 'C'
  Input:  lastPersonStanding(['X'], 5)
  Output: 'X'
  ```

- **Explanation:** With step 2, B leaves first, then D, then A, then E, leaving C. With step 1 the first person always leaves.
- **Hints:**
  - **Hint 1:** What does the counter `c % k === 0` mean in everyday words?
  - **Hint 2:** The k-th person is removed; the k-1 before them go to the back of the line.
  - **Hint 3:** while more than one remains: repeat step-1 times (move front to back); then remove the front.
- **Starter code:**

  ```js
  function lastLeftOld(names, k) {
    const q = names.slice();
    let c = 0;
    while (q.length > 1) {
      c++;
      const x = q.shift();
      if (c % k === 0) {
        // x leaves
      } else {
        q.push(x);
      }
    }
    return q[0];
  }

  function moveFrontToBack(queue) {
    // TODO
  }

  function lastPersonStanding(names, step) {
    // TODO: skip step - 1 people, then remove the next one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Make Binary Search Readable

- **Difficulty:** Intermediate
- **Concepts:** binary search invariant, `left`/`right`/`middle`, early return
- **Problem description:** `fnd` is a correct binary search, but its names are cryptic and a `done` flag controls the loop. Rewrite it as `findIndexInSorted`: clear names, a loop condition that says what is still unsearched, an early `return` on a hit, and a named constant for "not found".
- **Input:** `sortedValues` (ascending numbers), `target` (number).
- **Output:** An index where `target` sits, or -1 if it is absent. With duplicates, return exactly the index `fnd` returns.
- **Constraints:** The array is sorted ascending.
- **Example:**

  ```text
  Input:  findIndexInSorted([1, 3, 5, 7, 9], 7)
  Output: 3
  Input:  findIndexInSorted([1, 3, 5], 4)
  Output: -1
  Input:  findIndexInSorted([], 1)
  Output: -1
  ```

- **Explanation:** 7 is at index 3. 4 is missing between 3 and 5. An empty array has nothing to find.
- **Hints:**
  - **Hint 1:** What does the range `lo..hi` represent at the start of every pass?
  - **Hint 2:** Keep the same middle formula so duplicates give the same index as before.
  - **Hint 3:** left = 0, right = length-1; while left <= right: middle; equal return middle; smaller go right; larger go left. Return NOT_FOUND.
- **Starter code:**

  ```js
  function fnd(a, t) {
    let lo = 0, hi = a.length - 1, r = -1, done = false;
    while (!done) {
      if (lo > hi) {
        done = true;
      } else {
        const m = Math.floor((lo + hi) / 2);
        if (a[m] === t) {
          r = m;
          done = true;
        } else if (a[m] < t) {
          lo = m + 1;
        } else {
          hi = m - 1;
        }
      }
    }
    return r;
  }

  function findIndexInSorted(sortedValues, target) {
    // TODO: left/right/middle names, early return, no done flag
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Pointers With Names and No Flag

- **Difficulty:** Intermediate
- **Concepts:** two pointers, helper predicate, flag removal
- **Problem description:** `palOld` checks whether text reads the same forwards and backwards when only letters and digits count (ignoring case), but it repeats the character test twice inline and keeps a flag. Rewrite it as `isPalindromeIgnoringSymbols` with a helper `isLetterOrDigit` and an early `return false`.
- **Input:** `text`: a string of ASCII characters.
- **Output:** `true` if the letters and digits read the same in both directions.
- **Constraints:** Symbols and spaces are skipped; the empty text is a palindrome.
- **Example:**

  ```text
  Input:  isPalindromeIgnoringSymbols('A man, a plan, a canal: Panama')
  Output: true
  Input:  isPalindromeIgnoringSymbols('race a car')
  Output: false
  Input:  isPalindromeIgnoringSymbols('')
  Output: true
  ```

- **Explanation:** Without punctuation and case, the first text reads `amanaplanacanalpanama` both ways. The second does not. A text with only symbols has no characters to disagree.
- **Hints:**
  - **Hint 1:** Which long test appears twice with `a` and `b`?
  - **Hint 2:** Skip the left pointer or the right pointer when it is on a symbol; compare only when both are on letters or digits.
  - **Hint 3:** while left < right: if left not alnum, left++; else if right not alnum, right--; else if lowercase letters differ return false; else move both.
- **Starter code:**

  ```js
  function palOld(s) {
    let i = 0, j = s.length - 1, ok = true;
    while (i < j) {
      const a = s[i].toLowerCase();
      const b = s[j].toLowerCase();
      const aOk = (a >= 'a' && a <= 'z') || (a >= '0' && a <= '9');
      const bOk = (b >= 'a' && b <= 'z') || (b >= '0' && b <= '9');
      if (!aOk) {
        i++;
      } else if (!bOk) {
        j--;
      } else {
        if (a !== b) { ok = false; }
        i++;
        j--;
      }
    }
    return ok;
  }

  function isLetterOrDigit(character) {
    // TODO: expects a lower-case character
  }

  function isPalindromeIgnoringSymbols(text) {
    // TODO: left and right pointers, early return false
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Stop Re-Adding the Window

- **Difficulty:** Intermediate
- **Concepts:** sliding window, rolling sum, complexity change
- **Problem description:** `bestWindowOld` recomputes the sum of every window of `k` numbers from scratch, so it does about n times k additions. Rewrite it as `maxWindowSum` with a rolling total: add the number entering the window and subtract the number leaving. Behaviour must be identical, and you must say how the Big O changed.
- **Input:** `numbers` (array of integers), `windowSize` (whole number).
- **Output:** The largest sum of `windowSize` consecutive numbers, or 0 when `windowSize` is below 1 or above the array length.
- **Constraints:** Integers only, so sums are exact.
- **Example:**

  ```text
  Input:  maxWindowSum([2, 1, 5, 1, 3, 2], 3)
  Output: 9
  Input:  maxWindowSum([1, 2], 5)
  Output: 0
  Input:  maxWindowSum([-1, -2, -3], 2)
  Output: -3
  ```

- **Explanation:** The window 5, 1, 3 adds to 9, the largest. A window of 5 does not fit in 2 numbers. For all-negative numbers the best window is the least negative: -1 + -2.
- **Hints:**
  - **Hint 1:** When the window moves one step right, how many numbers actually change?
  - **Hint 2:** Build the first window sum once, then slide.
  - **Hint 3:** sum of first k; best = sum; for i from k to n-1: sum += numbers[i] - numbers[i-k]; best = max(best, sum).
- **Starter code:**

  ```js
  function bestWindowOld(nums, k) {
    if (k < 1 || k > nums.length) {
      return 0;
    }
    let best = -Infinity;
    for (let i = 0; i + k <= nums.length; i++) {
      let s = 0;
      for (let j = i; j < i + k; j++) {
        s += nums[j];
      }
      if (s > best) {
        best = s;
      }
    }
    return best;
  }

  function maxWindowSum(numbers, windowSize) {
    // TODO: a rolling sum instead of re-adding each window
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Trim the Tree Height Function

- **Difficulty:** Intermediate
- **Concepts:** recursion base case, tree nodes, `Math.max`
- **Problem description:** `hOld` finds the height of a binary tree (the number of nodes on the longest path from the root down) but checks for missing children before every recursive call. Rewrite it as `treeHeight`: let the base case deal with a missing node and combine the children with `Math.max`. Nodes are objects `{ value, left, right }`; a missing child may be `null` or `undefined`.
- **Input:** `node`: a tree node, `null` or `undefined`.
- **Output:** The height; 0 for no node, 1 for a single node.
- **Constraints:** The tree is finite.
- **Example:**

  ```text
  Input:  treeHeight(null)
  Output: 0
  Input:  treeHeight({ value: 1 })
  Output: 1
  Input:  treeHeight({ value: 1, left: { value: 2, left: { value: 3 } } })
  Output: 3
  ```

- **Explanation:** No node gives 0. A lone node is 1. The third tree has a chain of three nodes.
- **Hints:**
  - **Hint 1:** If the function accepts a missing node and returns 0, do callers still need to check the children?
  - **Hint 2:** height of a node = 1 + the taller of its two child heights.
  - **Hint 3:** if node is null or undefined return 0; return 1 + Math.max(treeHeight(node.left), treeHeight(node.right)).
- **Starter code:**

  ```js
  function hOld(n) {
    if (n !== null && n !== undefined) {
      let l = 0, r = 0;
      if (n.left !== null && n.left !== undefined) {
        l = hOld(n.left);
      }
      if (n.right !== null && n.right !== undefined) {
        r = hOld(n.right);
      }
      if (l > r) {
        return l + 1;
      } else {
        return r + 1;
      }
    } else {
      return 0;
    }
  }

  function treeHeight(node) {
    // TODO: base case first, then 1 + the taller child
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Readable Breadth-First Hops

- **Difficulty:** Intermediate
- **Concepts:** BFS, queue of `[node, hops]` pairs, `Set` of visited
- **Problem description:** `hopsOld` runs a breadth-first search with two parallel queues, an object used as a set and an unused variable. Rewrite it as `fewestHops`: one queue of `[node, hops]` pairs, a `Set` of visited nodes, and clear names. Behaviour stays identical.
- **Input:** `graph` (object mapping a node name to an array of neighbour names), `start` (a key of the graph), `goal` (a node name).
- **Output:** The fewest edges from `start` to `goal`, or -1 if unreachable.
- **Constraints:** `start` is a key of `graph`; the graph is directed as written.
- **Example:**

  ```text
  Input:  fewestHops({ A: ['B', 'C'], B: ['D'], C: ['D'], D: [] }, 'A', 'D')
  Output: 2
  Input:  fewestHops({ A: ['B', 'C'], B: ['D'], C: ['D'], D: [] }, 'A', 'A')
  Output: 0
  Input:  fewestHops({ A: ['B', 'C'], B: ['D'], C: ['D'], D: [] }, 'D', 'A')
  Output: -1
  ```

- **Explanation:** A to D takes two edges (A to B to D). A is its own goal at 0 hops. D has no outgoing edges, so A cannot be reached.
- **Hints:**
  - **Hint 1:** Two arrays that always shift and push together are really one array of pairs.
  - **Hint 2:** Mark a node visited when you put it in the queue, not when you take it out.
  - **Hint 3:** queue = [[start, 0]]; visited = Set{start}; loop: take [node, hops]; if goal return hops; for neighbours not visited: add and push [neighbour, hops + 1].
- **Starter code:**

  ```js
  function hopsOld(graph, a, b) {
    const q = [a];
    const d = [0];
    const seen = {};
    seen[a] = true;
    let h = 0;
    while (q.length > 0) {
      const cur = q.shift();
      const dist = d.shift();
      if (cur === b) {
        return dist;
      }
      for (let i = 0; i < graph[cur].length; i++) {
        const nx = graph[cur][i];
        if (seen[nx] !== true) {
          seen[nx] = true;
          q.push(nx);
          d.push(dist + 1);
        }
      }
    }
    return -1;
  }

  function fewestHops(graph, start, goal) {
    // TODO: one queue of [node, hops] pairs and a Set of visited nodes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Replace the Magic Infinity

- **Difficulty:** Intermediate
- **Concepts:** dynamic programming table, sentinel value, `Infinity`
- **Problem description:** `coinsOld` finds the fewest coins that make a target amount, and uses the bare number 1000000 as "not reachable" in two places. Rewrite it as `fewestCoins` with a named constant for the sentinel, readable loop names and no index-based access to the coins.
- **Input:** `coins` (array of positive whole numbers), `target` (non-negative whole number).
- **Output:** The fewest coins, 0 for a target of 0, or -1 if impossible.
- **Constraints:** Answers stay below 1,000,000; each coin can be used many times.
- **Example:**

  ```text
  Input:  fewestCoins([1, 2, 5], 11)
  Output: 3
  Input:  fewestCoins([2], 3)
  Output: -1
  Input:  fewestCoins([1], 0)
  Output: 0
  ```

- **Explanation:** 11 = 5 + 5 + 1 needs 3 coins. With only 2s you cannot make 3. A target of 0 needs no coins.
- **Hints:**
  - **Hint 1:** What does 1000000 mean in each of the two places it appears?
  - **Hint 2:** `Infinity` works as a sentinel because `Infinity + 1` is still not smaller than `Infinity`.
  - **Hint 3:** fewest[0] = 0, others = UNREACHABLE; for amount 1..target: for each coin <= amount, fewest[amount] = min(fewest[amount], fewest[amount - coin] + 1).
- **Starter code:**

  ```js
  function coinsOld(c, t) {
    const dp = [];
    for (let x = 0; x <= t; x++) {
      dp.push(1000000);
    }
    dp[0] = 0;
    for (let x = 1; x <= t; x++) {
      for (let i = 0; i < c.length; i++) {
        if (c[i] <= x && dp[x - c[i]] + 1 < dp[x]) {
          dp[x] = dp[x - c[i]] + 1;
        }
      }
    }
    if (dp[t] === 1000000) {
      return -1;
    }
    return dp[t];
  }

  function fewestCoins(coins, target) {
    // TODO: a named UNREACHABLE constant and readable names
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Interval Merge With Clear Names

- **Difficulty:** Intermediate
- **Concepts:** interval merging, destructuring, sort a copy
- **Problem description:** `mergeOld` merges overlapping `[start, end]` intervals but reaches into `r[r.length - 1][1]` three times, and its `sort` reorders the caller's array. Rewrite it as `mergeIntervals`: sort a copy, name the last merged interval, and use `Math.max`. The merged result is the same; the one allowed difference is that the input is no longer reordered. Intervals that touch (`[1, 4]` and `[4, 5]`) merge.
- **Input:** `intervals`: an array of `[start, end]` pairs with `start <= end`.
- **Output:** A new array of merged intervals, sorted by start.
- **Constraints:** Returned pairs are new arrays, not the input pairs.
- **Example:**

  ```text
  Input:  mergeIntervals([[1, 3], [2, 6], [8, 10]])
  Output: [[1, 6], [8, 10]]
  Input:  mergeIntervals([])
  Output: []
  Input:  mergeIntervals([[1, 4], [4, 5]])
  Output: [[1, 5]]
  ```

- **Explanation:** [1, 3] and [2, 6] overlap and become [1, 6]. [8, 10] stands alone. Touching intervals share the point 4.
- **Hints:**
  - **Hint 1:** How many times does the old code write `r[r.length - 1]`? What is it?
  - **Hint 2:** Sort `[...intervals]`, not `intervals` itself.
  - **Hint 3:** for each [start, end] of the sorted copy: if no last or start > last end, push a new pair; otherwise last end = max(last end, end).
- **Starter code:**

  ```js
  function mergeOld(a) {
    a.sort((x, y) => x[0] - y[0]);
    const r = [];
    for (let i = 0; i < a.length; i++) {
      if (r.length === 0) {
        r.push([a[i][0], a[i][1]]);
      } else if (a[i][0] <= r[r.length - 1][1]) {
        if (a[i][1] > r[r.length - 1][1]) {
          r[r.length - 1][1] = a[i][1];
        }
      } else {
        r.push([a[i][0], a[i][1]]);
      }
    }
    return r;
  }

  function mergeIntervals(intervals) {
    // TODO: sort a copy; name the last merged interval
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Prefix Sums Instead of Rescans

- **Difficulty:** Intermediate
- **Concepts:** prefix sums, preprocessing, complexity change
- **Problem description:** `rangeAnswersOld` adds up the numbers of each query range from scratch. For many queries on a long array that is slow. Rewrite it as `answerRangeSums`, building a table of running totals once with a helper `buildPrefixSums`, so each query takes a single subtraction.
- **Input:** `numbers` (array of integers), `queries` (array of `[left, right]` pairs, both valid indexes, inclusive, `left <= right`).
- **Output:** An array with the sum of `numbers[left..right]` for each query, in order.
- **Constraints:** Integers, so sums are exact; the arrays are not changed.
- **Example:**

  ```text
  Input:  answerRangeSums([2, 4, 6, 8], [[0, 1], [1, 3], [2, 2]])
  Output: [6, 18, 6]
  Input:  answerRangeSums([5], [[0, 0]])
  Output: [5]
  Input:  answerRangeSums([1, 2, 3], [])
  Output: []
  ```

- **Explanation:** 2 + 4 = 6; 4 + 6 + 8 = 18; the single item 6 is 6.
- **Hints:**
  - **Hint 1:** If you knew the sum of the first `right + 1` numbers and the first `left` numbers, what would their difference be?
  - **Hint 2:** prefix[i] is the sum of the first i numbers, so prefix has one more entry than numbers and prefix[0] is 0.
  - **Hint 3:** prefix[i + 1] = prefix[i] + numbers[i]; answer for [left, right] = prefix[right + 1] - prefix[left].
- **Starter code:**

  ```js
  function rangeAnswersOld(nums, queries) {
    const out = [];
    for (let q = 0; q < queries.length; q++) {
      let s = 0;
      for (let i = queries[q][0]; i <= queries[q][1]; i++) {
        s += nums[i];
      }
      out.push(s);
    }
    return out;
  }

  function buildPrefixSums(numbers) {
    // TODO: prefix[i] is the sum of the first i numbers
  }

  function answerRangeSums(numbers, queries) {
    // TODO: one subtraction per query
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Pair Search Without Rescanning

- **Difficulty:** Medium
- **Concepts:** nested loops to Set, complement, complexity change
- **Problem description:** `pairOld` checks every pair of positions for two numbers adding up to `target`, so it is O(n^2). Rewrite it as `hasPairWithSum` with a single pass and a `Set`. The two numbers must come from two different positions, so `[3]` with target 6 is `false` but `[3, 3]` is `true`.
- **Input:** `numbers` (array of numbers), `target` (number).
- **Output:** `true` if two different positions add up to `target`.
- **Constraints:** Finite numbers; the array is not changed.
- **Example:**

  ```text
  Input:  hasPairWithSum([2, 7, 11, 15], 9)
  Output: true
  Input:  hasPairWithSum([3], 6)
  Output: false
  Input:  hasPairWithSum([3, 3], 6)
  Output: true
  ```

- **Explanation:** 2 + 7 is 9. A single 3 cannot pair with itself, but two 3s can.
- **Hints:**
  - **Hint 1:** For one number, which other number would complete the pair?
  - **Hint 2:** Check the completing number against what you have already seen, and only then record the current number.
  - **Hint 3:** seen = Set; for each value: if seen has (target - value) return true; add value. After the loop return false.
- **Starter code:**

  ```js
  function pairOld(nums, target) {
    for (let i = 0; i < nums.length; i++) {
      for (let j = 0; j < nums.length; j++) {
        if (i !== j && nums[i] + nums[j] === target) {
          return true;
        }
      }
    }
    return false;
  }

  function hasPairWithSum(numbers, target) {
    // TODO: one pass and a Set of numbers already seen
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Group by a Key, Not by Rescanning

- **Difficulty:** Medium
- **Concepts:** `Map` of arrays, canonical key, grouping
- **Problem description:** `groupOld` groups anagrams by rescanning the rest of the list for each word, sorting letters over and over and keeping a `used` flag array. Rewrite it as `groupAnagrams` with a helper `sortedLetters` and a `Map` from the sorted-letters key to its group. Groups appear in order of first appearance, with words in input order.
- **Input:** `words`: an array of lower-case words.
- **Output:** An array of groups (arrays of words).
- **Constraints:** Repeated words stay in the group once per appearance.
- **Example:**

  ```text
  Input:  groupAnagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat'])
  Output: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
  Input:  groupAnagrams([])
  Output: []
  Input:  groupAnagrams(['a'])
  Output: [['a']]
  ```

- **Explanation:** `'eat'`, `'tea'` and `'ate'` all sort to `'aet'`. `'tan'` and `'nat'` sort to `'ant'`. `'bat'` is alone.
- **Hints:**
  - **Hint 1:** What do all words of one group have in common after their letters are sorted?
  - **Hint 2:** Use that shared form as a key; a Map keeps insertion order.
  - **Hint 3:** for each word: key = sortedLetters(word); if no group for key, create it; push word. Return the Map's values as an array.
- **Starter code:**

  ```js
  function groupOld(words) {
    const groups = [];
    const used = [];
    for (let i = 0; i < words.length; i++) {
      used.push(false);
    }
    for (let i = 0; i < words.length; i++) {
      if (used[i]) {
        continue;
      }
      const g = [words[i]];
      used[i] = true;
      for (let j = i + 1; j < words.length; j++) {
        if (!used[j] && words[j].split('').sort().join('') === words[i].split('').sort().join('')) {
          g.push(words[j]);
          used[j] = true;
        }
      }
      groups.push(g);
    }
    return groups;
  }

  function sortedLetters(word) {
    // TODO: the letters of the word in alphabetical order, as text
  }

  function groupAnagrams(words) {
    // TODO: a Map from sorted letters to the group of words
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Cut the Long Order Processor

- **Difficulty:** Medium
- **Concepts:** extract functions, single responsibility, named constants
- **Problem description:** `processOld` validates orders, prices them, applies a bulk discount and totals everything in one block. Split it into `isValidOrder`, `lineTotal` and `processOrders`, with named constants for the discount. An order is valid if it is an object with `qty` a number above 0 and `price` a number of 0 or more. Invalid orders are reported as `'order <index> is invalid'` and skipped.
- **Input:** `orders`: an array of values (objects or not).
- **Output:** `{ total, count, problems }`: the total of valid lines, how many were valid, and the list of messages.
- **Constraints:** Quantities of 10 or more get 10% off the line (multiply the line by 0.9).
- **Example:**

  ```text
  Input:  processOrders([{ qty: 2, price: 5 }, { qty: 10, price: 2 }, { qty: 0, price: 1 }])
  Output: { total: 28, count: 2, problems: ['order 2 is invalid'] }
  Input:  processOrders([])
  Output: { total: 0, count: 0, problems: [] }
  Input:  processOrders([null])
  Output: { total: 0, count: 0, problems: ['order 0 is invalid'] }
  ```

- **Explanation:** 2 * 5 is 10. 10 * 2 is 20, minus 10% gives 18; together 28. The third order has quantity 0, and `null` is not an object.
- **Hints:**
  - **Hint 1:** Which three jobs are mixed in the loop body?
  - **Hint 2:** Each job gets a function whose name says what it answers or returns.
  - **Hint 3:** isValidOrder(order): truthiness and number checks. lineTotal(order): qty * price, discounted for bulk. processOrders: loop, skip invalid with a message, add the rest.
- **Starter code:**

  ```js
  function processOld(orders) {
    let total = 0;
    let count = 0;
    const problems = [];
    for (let i = 0; i < orders.length; i++) {
      const o = orders[i];
      if (!o || typeof o.qty !== 'number' || o.qty <= 0 || typeof o.price !== 'number' || o.price < 0) {
        problems.push('order ' + i + ' is invalid');
        continue;
      }
      let line = o.qty * o.price;
      if (o.qty >= 10) {
        line = line * 0.9;
      }
      total = total + line;
      count = count + 1;
    }
    return { total: total, count: count, problems: problems };
  }

  function isValidOrder(order) {
    // TODO
  }

  function lineTotal(order) {
    // TODO
  }

  function processOrders(orders) {
    // TODO: loop, skip invalid orders with a message, add up the rest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Transitions as Data

- **Difficulty:** Medium
- **Concepts:** state machine, nested object, own-property lookup
- **Problem description:** `nextOld` returns the next state of an order for an event, using nested `if` ladders. Rewrite it as `nextState` with a table of transitions: `new` goes to `paid` on `pay` or `cancelled` on `cancel`; `paid` goes to `shipped` on `ship` or `refunded` on `refund`; `shipped` goes to `delivered` on `deliver`. Any other state or event leaves the state unchanged, even odd names like `'toString'`.
- **Input:** `state` (string), `event` (string).
- **Output:** The next state, or the same `state` when nothing applies.
- **Constraints:** Any text may be passed.
- **Example:**

  ```text
  Input:  nextState('new', 'pay')
  Output: 'paid'
  Input:  nextState('paid', 'cancel')
  Output: 'paid'
  Input:  nextState('shipped', 'deliver')
  Output: 'delivered'
  ```

- **Explanation:** `pay` moves a new order to paid. `cancel` is not allowed from `paid`, so nothing changes. A state called `'toString'` is unknown and stays as it is.
- **Hints:**
  - **Hint 1:** Each state has a few events and results. What shape stores that?
  - **Hint 2:** An object of objects: first look up the state, then the event.
  - **Hint 3:** row = own key state in TRANSITIONS? TRANSITIONS[state] : {}; return own key event in row? row[event] : state. Use hasOwnProperty, because plain objects inherit names like toString.
- **Starter code:**

  ```js
  function nextOld(state, event) {
    if (state === 'new') {
      if (event === 'pay') {
        return 'paid';
      } else if (event === 'cancel') {
        return 'cancelled';
      } else {
        return state;
      }
    } else if (state === 'paid') {
      if (event === 'ship') {
        return 'shipped';
      } else if (event === 'refund') {
        return 'refunded';
      } else {
        return state;
      }
    } else if (state === 'shipped') {
      if (event === 'deliver') {
        return 'delivered';
      } else {
        return state;
      }
    } else {
      return state;
    }
  }

  function nextState(state, event) {
    // TODO: a TRANSITIONS table and two own-property lookups
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Command Handlers in a Table

- **Difficulty:** Medium
- **Concepts:** handler table, functions as values, destructuring
- **Problem description:** `runOld` reads a command line such as `'add 2 3'` and chooses what to do with an `if` ladder. Rewrite it as `runCommand` with a table whose values are handler functions. Commands: `add` (sum of the first two numbers), `neg` (negation of the first number), `max` (largest of all the numbers). Anything else returns `'unknown command'`, including names such as `'toString'`.
- **Input:** `line`: text of words separated by single spaces.
- **Output:** A number, or `'unknown command'`.
- **Constraints:** Arguments are converted with `Number`; missing arguments follow normal JavaScript results (for example `'add 1'` gives `NaN`).
- **Example:**

  ```text
  Input:  runCommand('add 2 3')
  Output: 5
  Input:  runCommand('neg 4')
  Output: -4
  Input:  runCommand('max 3 9 4')
  Output: 9
  ```

- **Explanation:** 2 + 3 is 5. Negating 4 gives -4. The largest of 3, 9, 4 is 9. `dance` is not a command.
- **Hints:**
  - **Hint 1:** Which part of each branch is the name and which is the work?
  - **Hint 2:** Store the work as a function in an object, keyed by the name.
  - **Hint 3:** name = first word, rest = the other words; numbers = rest converted with Number; if HANDLERS has own name, call the handler stored under that name with numbers; else 'unknown command'.
- **Starter code:**

  ```js
  function runOld(line) {
    const words = line.split(' ');
    const cmd = words[0];
    if (cmd === 'add') {
      return Number(words[1]) + Number(words[2]);
    } else if (cmd === 'neg') {
      return -Number(words[1]);
    } else if (cmd === 'max') {
      const nums = [];
      for (let i = 1; i < words.length; i++) {
        nums.push(Number(words[i]));
      }
      return Math.max(...nums);
    } else {
      return 'unknown command';
    }
  }

  function runCommand(line) {
    // TODO: a HANDLERS table of functions; split the line once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Return the Count, Drop the Global

- **Difficulty:** Medium
- **Concepts:** recursion, global variable, return value instead of side effect
- **Problem description:** `countSubsetsOld` counts the subsets of numbers that add up to a target, but it communicates through a module-level variable `counter` that every call resets and every recursive call changes. Rewrite it as `countSubsetsWithSum` where the recursion **returns** the count, with no shared variable. Every selection of positions counts as a subset, including the empty one when the target is 0.
- **Input:** `numbers` (array of numbers), `target` (number).
- **Output:** How many selections of positions add up to `target`.
- **Constraints:** `numbers.length <= 15`.
- **Example:**

  ```text
  Input:  countSubsetsWithSum([1, 2, 3], 3)
  Output: 2
  Input:  countSubsetsWithSum([1, 1], 1)
  Output: 2
  Input:  countSubsetsWithSum([], 0)
  Output: 1
  ```

- **Explanation:** `{3}` and `{1, 2}` give 3. In `[1, 1]` each 1 is a separate position, so there are two subsets with sum 1. The empty selection of an empty list sums to 0.
- **Hints:**
  - **Hint 1:** What does each recursive call know that the caller could simply receive?
  - **Hint 2:** A call for one position splits into two cases: take the number, or skip it. Add the two counts.
  - **Hint 3:** countFrom(index, sum): if index is past the end return 1 when sum === target else 0; return countFrom(index+1, sum+number) + countFrom(index+1, sum).
- **Starter code:**

  ```js
  let counter = 0;

  function walkOld(nums, i, sum, target) {
    if (i === nums.length) {
      if (sum === target) {
        counter++;
      }
      return;
    }
    walkOld(nums, i + 1, sum + nums[i], target);
    walkOld(nums, i + 1, sum, target);
  }

  function countSubsetsOld(nums, target) {
    counter = 0;
    walkOld(nums, 0, 0, target);
    return counter;
  }

  function countSubsetsWithSum(numbers, target) {
    // TODO: a recursive helper that returns the count; no outer variable
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Name the Matrix Rotation Indexes

- **Difficulty:** Medium
- **Concepts:** 2D arrays, index arithmetic, helper function
- **Problem description:** `rotOld` rotates a square matrix 90 degrees clockwise with cryptic names and the expression `m[n - 1 - j][i]`. Rewrite it as `rotateClockwise` with a helper `columnBottomToTop` so that the idea is stated: each new row is an old column read from the bottom upward. The input must stay unchanged.
- **Input:** `matrix`: a square array of arrays (possibly empty).
- **Output:** A new matrix rotated 90 degrees clockwise.
- **Constraints:** The matrix has the same number of columns as rows.
- **Example:**

  ```text
  Input:  rotateClockwise([[1, 2], [3, 4]])
  Output: [[3, 1], [4, 2]]
  Input:  rotateClockwise([[5]])
  Output: [[5]]
  Input:  rotateClockwise([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
  Output: [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
  ```

- **Explanation:** In the first example the first column read upward is 3, 1: that becomes the first row. The second column upward is 4, 2.
- **Hints:**
  - **Hint 1:** Rotating clockwise turns the left column into the top row. In which direction is it read?
  - **Hint 2:** Write a helper that returns one column from the last row to the first row.
  - **Hint 3:** rotated = []; for column 0..n-1: push columnBottomToTop(matrix, column).
- **Starter code:**

  ```js
  function rotOld(m) {
    const n = m.length;
    const r = [];
    for (let a = 0; a < n; a++) {
      const row = [];
      for (let b = 0; b < n; b++) {
        row.push(m[n - 1 - b][a]);
      }
      r.push(row);
    }
    return r;
  }

  function columnBottomToTop(matrix, columnIndex) {
    // TODO: the values of one column, last row first
  }

  function rotateClockwise(matrix) {
    // TODO: each new row is an old column read bottom to top
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Wrap Text Without Flags

- **Difficulty:** Medium
- **Concepts:** flag variable, working line, string building
- **Problem description:** `wrapOld` wraps words into lines of at most `width` characters. It uses a `first` flag and a separate `cur` variable, and does a final push after the loop. Rewrite it as `wrapText` that has neither: the last element of `lines` is the working line. A word longer than `width` stays on a line of its own, and words are separated by single spaces.
- **Input:** `text` (string, words separated by single spaces), `width` (whole number).
- **Output:** An array of lines.
- **Constraints:** The empty text gives `['']`, as before.
- **Example:**

  ```text
  Input:  wrapText('the quick brown fox', 10)
  Output: ['the quick', 'brown fox']
  Input:  wrapText('hello', 3)
  Output: ['hello']
  Input:  wrapText('', 5)
  Output: ['']
  ```

- **Explanation:** `'the quick'` has 9 characters, and adding ` brown` would make 15. `'hello'` is longer than 3 but cannot be split.
- **Hints:**
  - **Hint 1:** What if the line you are building were always the last element of `lines`?
  - **Hint 2:** For each word: does it fit after the last line? If so extend that line; otherwise start a new line.
  - **Hint 3:** for each word: if lines is not empty and lastLine.length + 1 + word.length <= width, extend lastLine; else push the word as a new line.
- **Starter code:**

  ```js
  function wrapOld(text, width) {
    const words = text.split(' ');
    const lines = [];
    let cur = '';
    let first = true;
    for (let i = 0; i < words.length; i++) {
      if (first) {
        cur = words[i];
        first = false;
      } else if (cur.length + 1 + words[i].length <= width) {
        cur = cur + ' ' + words[i];
      } else {
        lines.push(cur);
        cur = words[i];
      }
    }
    if (first === false) {
      lines.push(cur);
    }
    return lines;
  }

  function wrapText(text, width) {
    // TODO: no flag, no separate working variable
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Tidy a Small Class

- **Difficulty:** Medium
- **Concepts:** class, methods, shared validation helper, named constants
- **Problem description:** `Acct` stores its owner, balance and history in fields `o`, `b` and `h`, and copies the same amount check into both methods. Rewrite it as `BankAccount` with fields `owner`, `balance` and `history`, methods `deposit` and `withdraw`, and one shared helper `assertValidAmount`. History entries keep their text: `'dep 50'` and `'wd 20'`. Error messages stay `'bad amount'` and `'insufficient funds'`, and a failed call must change nothing.
- **Input:** `new BankAccount(owner)`, then `deposit(amount)` and `withdraw(amount)`.
- **Output:** Methods return nothing; they update `balance` and `history`, or throw.
- **Constraints:** An amount must be a number above 0.
- **Example:**

  ```text
  Input:  new BankAccount('Ann').balance
  Output: 0
  Input:  (() => { const a = new BankAccount('Ann'); a.deposit(50); a.withdraw(20); return a.balance; })()
  Output: 30
  Input:  (() => { const a = new BankAccount('Ann'); a.deposit(50); return a.history; })()
  Output: ['dep 50']
  ```

- **Explanation:** A new account starts at 0. Depositing 50 and withdrawing 20 leaves 30. Each successful action adds one history entry.
- **Hints:**
  - **Hint 1:** Which three lines are the same in both methods?
  - **Hint 2:** Put that check in a function that throws, and call it first in each method.
  - **Hint 3:** assertValidAmount(amount): throw Error('bad amount') unless number and above 0. withdraw then checks the balance, then updates balance and history.
- **Starter code:**

  ```js
  class Acct {
    constructor(o) {
      this.o = o;
      this.b = 0;
      this.h = [];
    }

    dep(x) {
      if (typeof x !== 'number' || x <= 0) {
        throw new Error('bad amount');
      }
      this.b = this.b + x;
      this.h.push('dep ' + x);
    }

    wd(x) {
      if (typeof x !== 'number' || x <= 0) {
        throw new Error('bad amount');
      }
      if (x > this.b) {
        throw new Error('insufficient funds');
      }
      this.b = this.b - x;
      this.h.push('wd ' + x);
    }
  }

  function assertValidAmount(amount) {
    // TODO: throw Error('bad amount') unless amount is a number above 0
  }

  class BankAccount {
    // TODO: constructor(owner), deposit(amount), withdraw(amount)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Refactor Then Explain Aloud

- **Difficulty:** Medium
- **Concepts:** sliding window, `Map` of last positions, explaining aloud
- **Problem description:** `lurOld` finds the length of the longest stretch of text with no repeated character, by restarting from every position and building a string of seen characters. Rewrite it as `longestUniqueRun` with a sliding window and a `Map` from character to the last index where it was seen. Behaviour stays identical. Then read the **Say it aloud** paragraph in the solution and practise the four steps.
- **Input:** `text`: a string.
- **Output:** The length of the longest run of characters that are all different.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  longestUniqueRun('abcabcbb')
  Output: 3
  Input:  longestUniqueRun('bbbb')
  Output: 1
  Input:  longestUniqueRun('')
  Output: 0
  ```

- **Explanation:** `'abc'` has three different characters, and no longer run exists. In `'pwwkew'` both `'wke'` and `'kew'` have length 3.
- **Hints:**
  - **Hint 1:** When you meet a repeated character, where must the next run start at the earliest?
  - **Hint 2:** Keep a window start index. A repeat moves the start just past the previous copy, but never backwards.
  - **Hint 3:** start = 0, best = 0; for each index: if char seen at position >= start, start = that position + 1; record the position; best = max(best, index - start + 1).
- **Starter code:**

  ```js
  function lurOld(s) {
    let best = 0;
    for (let i = 0; i < s.length; i++) {
      let seen = '';
      let len = 0;
      for (let j = i; j < s.length; j++) {
        if (seen.indexOf(s[j]) !== -1) {
          break;
        }
        seen = seen + s[j];
        len++;
      }
      if (len > best) {
        best = len;
      }
    }
    return best;
  }

  function longestUniqueRun(text) {
    // TODO: a window start and a Map of last positions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I recorded what the messy code does (including its odd cases) before changing it.
- [ ] I changed one thing at a time and re-ran my comparison.
- [ ] I can name the move I used for each problem (rename, constant, guard clause, lookup table, helper, copy first, better structure).
- [ ] I can say the restate, approach, complexity and tests steps aloud without reading.
- [ ] I checked that my version leaves the caller's input unchanged.
- [ ] I only called code faster when the Big O really improved.

## Solutions and Explanations

### Solution 01: Say What the Variables Mean

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function cost1(a, b, c) {
  let x = a * b;
  let y = x * c / 100;
  let z = x + y;
  return z;
}

// After: the clean version.
function invoiceTotal(quantity, unitPrice, taxPercent) {
  const subtotal = quantity * unitPrice;
  const tax = subtotal * taxPercent / 100;
  return subtotal + tax;
}

assert.deepEqual(invoiceTotal(3, 20, 10), 66);
assert.deepEqual(invoiceTotal(0, 20, 10), 0);
assert.deepEqual(invoiceTotal(5, 4, 0), 20);
assert.deepEqual(invoiceTotal(2, 50, 50), 150);
for (const [q, p, t] of [[1, 1, 1], [7, 3, 20], [0, 0, 0]]) {
  assert.equal(invoiceTotal(q, p, t), cost1(q, p, t));
}
console.log('Solution 01: all tests passed');
```

**Approach:** Renaming is the cheapest refactor because it cannot change behaviour as long as each rename is applied everywhere. `a`, `b`, `c` become the quantity, the unit price and the tax percentage, and the three `let` variables become `subtotal`, `tax` and a direct return. The final variable `z` existed only to be returned, so it disappears. The loop at the bottom compares both versions on extra inputs, which is the safety net.

**Dry run:**

| Step | quantity | unitPrice | taxPercent | subtotal | tax |
|---|---|---|---|---|---|
| call `invoiceTotal(3, 20, 10)` | 3 | 20 | 10 | n/a | n/a |
| `subtotal` | 3 | 20 | 10 | 60 | n/a |
| `tax` | 3 | 20 | 10 | 60 | 6 |
| return `60 + 6` | 3 | 20 | 10 | 60 | 6 |

**Time complexity:** O(1). A fixed number of arithmetic operations.

**Space complexity:** O(1) auxiliary. Two local numbers.

**Edge cases:** A zero quantity gives 0; a zero tax gives the plain subtotal.

**Additional test:** `invoiceTotal(2, 50, 50)` returns `150` (also asserted in the code above).

### Solution 02: Name the Magic Seconds

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function fmt(s) {
  const d = Math.floor(s / 86400);
  const h = Math.floor((s % 86400) / 3600);
  const m = Math.floor((s % 3600) / 60);
  return d + 'd ' + h + 'h ' + m + 'm';
}

// After: the clean version.
const SECONDS_PER_MINUTE = 60;
const SECONDS_PER_HOUR = 60 * SECONDS_PER_MINUTE;
const SECONDS_PER_DAY = 24 * SECONDS_PER_HOUR;

function formatDuration(totalSeconds) {
  const days = Math.floor(totalSeconds / SECONDS_PER_DAY);
  const hours = Math.floor((totalSeconds % SECONDS_PER_DAY) / SECONDS_PER_HOUR);
  const minutes = Math.floor((totalSeconds % SECONDS_PER_HOUR) / SECONDS_PER_MINUTE);
  return `${days}d ${hours}h ${minutes}m`;
}

assert.deepEqual(formatDuration(93784), '1d 2h 3m');
assert.deepEqual(formatDuration(59), '0d 0h 0m');
assert.deepEqual(formatDuration(3600), '0d 1h 0m');
assert.deepEqual(formatDuration(172800), '2d 0h 0m');
for (const seconds of [0, 1, 60, 86399, 86400, 1234567]) {
  assert.equal(formatDuration(seconds), fmt(seconds));
}
console.log('Solution 02: all tests passed');
```

**Approach:** Each magic number gets a name, and the larger constants are built from the smaller ones, so `SECONDS_PER_DAY` visibly means 24 hours of 60 minutes of 60 seconds. If the unit ever changes, one line changes. The variables `d`, `h`, `m` are renamed to full words, and a template literal replaces the chain of `+`. The comparison loop covers every boundary: just below and exactly at one day.

**Dry run:**

| Step | totalSeconds | days | hours | minutes |
|---|---|---|---|---|
| start | 93784 | n/a | n/a | n/a |
| `days = floor(93784 / 86400)` | 93784 | 1 | n/a | n/a |
| `hours = floor(7384 / 3600)` | 93784 | 1 | 2 | n/a |
| `minutes = floor(184 / 60)` | 93784 | 1 | 2 | 3 |

**Time complexity:** O(1). Fixed arithmetic.

**Space complexity:** O(1) auxiliary, apart from the returned string.

**Edge cases:** 0 seconds gives `0d 0h 0m`; 86399 stays at `0d 23h 59m`.

**Additional test:** `formatDuration(172800)` returns `'2d 0h 0m'` (also asserted in the code above).

### Solution 03: Return the Condition

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function leapOld(year) {
  if (year % 400 === 0) {
    return true;
  } else if (year % 100 === 0) {
    return false;
  } else if (year % 4 === 0) {
    return true;
  } else {
    return false;
  }
}

// After: the clean version.
function isLeapYear(year) {
  const isCenturyLeap = year % 400 === 0;
  const isOrdinaryLeap = year % 4 === 0 && year % 100 !== 0;
  return isCenturyLeap || isOrdinaryLeap;
}

assert.deepEqual(isLeapYear(2000), true);
assert.deepEqual(isLeapYear(1900), false);
assert.deepEqual(isLeapYear(2024), true);
assert.deepEqual(isLeapYear(2023), false);
for (let year = 1; year <= 2500; year++) {
  assert.equal(isLeapYear(year), leapOld(year));
}
console.log('Solution 03: all tests passed');
```

**Approach:** The ladder has four exits, but only two kinds of year say `true`: multiples of 400, and multiples of 4 that are not multiples of 100. Naming those two cases and joining them with `||` expresses the rule in one line. Testing every year from 1 to 2500 is cheap and covers all the century boundaries.

**Dry run:**

| Step | year | isCenturyLeap | isOrdinaryLeap | result |
|---|---|---|---|---|
| `isLeapYear(1900)` | 1900 | false | n/a | n/a |
| ordinary: `1900 % 4 === 0` but `1900 % 100 === 0` | 1900 | false | false | false |
| `isLeapYear(2024)` | 2024 | false | true | true |

**Time complexity:** O(1). A few remainder checks.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Century years: 1900 is false, 2000 is true; the loop checks every year in the range.

**Additional test:** `isLeapYear(2023)` returns `false` (also asserted in the code above).

### Solution 04: Flatten with a Guard Clause

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function withdrawOld(balance, amount, isFrozen) {
  let status;
  if (!isFrozen) {
    if (amount > 0) {
      if (amount <= balance) {
        status = 'ok';
      } else {
        status = 'insufficient funds';
      }
    } else {
      status = 'invalid amount';
    }
  } else {
    status = 'frozen';
  }
  return status;
}

// After: the clean version.
function withdrawalStatus(balance, amount, isFrozen) {
  if (isFrozen) {
    return 'frozen';
  }
  if (amount <= 0) {
    return 'invalid amount';
  }
  if (amount > balance) {
    return 'insufficient funds';
  }
  return 'ok';
}

assert.deepEqual(withdrawalStatus(100, 30, false), 'ok');
assert.deepEqual(withdrawalStatus(100, 30, true), 'frozen');
assert.deepEqual(withdrawalStatus(100, 0, false), 'invalid amount');
assert.deepEqual(withdrawalStatus(20, 50, false), 'insufficient funds');
assert.equal(withdrawalStatus(100, -5, true), 'frozen');
for (const frozen of [true, false]) {
  for (const amount of [-1, 0, 1, 100, 101]) {
    assert.equal(withdrawalStatus(100, amount, frozen), withdrawOld(100, amount, frozen));
  }
}
console.log('Solution 04: all tests passed');
```

**Approach:** In the nested version the success path is buried three levels deep, and each failure sits far from the test that causes it. The outermost `if` of the old code is the first guard, so the guards appear in the same order as the nesting. Each guard negates one condition and returns immediately, which is why the conditions flip: `amount > 0` guards become `amount <= 0`. The last line is the main path.

**Dry run:**

| Step | isFrozen | amount | balance | result |
|---|---|---|---|---|
| `withdrawalStatus(100, 0, false)` | false | 0 | 100 | n/a |
| guard 1: frozen? no | false | 0 | 100 | continue |
| guard 2: `0 <= 0` yes | false | 0 | 100 | `'invalid amount'` |

**Time complexity:** O(1). At most three comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A frozen account with a negative amount is `'frozen'`, because that guard comes first; an amount equal to the balance is `'ok'`.

**Additional test:** `withdrawalStatus(20, 50, false)` returns `'insufficient funds'` (also asserted in the code above).

### Solution 05: Lookup Table for Day Names

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function dayNameOld(n) {
  if (n === 1) { return 'Monday'; }
  if (n === 2) { return 'Tuesday'; }
  if (n === 3) { return 'Wednesday'; }
  if (n === 4) { return 'Thursday'; }
  if (n === 5) { return 'Friday'; }
  if (n === 6) { return 'Saturday'; }
  if (n === 7) { return 'Sunday'; }
  return 'unknown';
}

// After: the clean version.
const DAY_NAMES = new Map([
  [1, 'Monday'],
  [2, 'Tuesday'],
  [3, 'Wednesday'],
  [4, 'Thursday'],
  [5, 'Friday'],
  [6, 'Saturday'],
  [7, 'Sunday'],
]);

function dayName(dayNumber) {
  return DAY_NAMES.has(dayNumber) ? DAY_NAMES.get(dayNumber) : 'unknown';
}

assert.deepEqual(dayName(1), 'Monday');
assert.deepEqual(dayName(7), 'Sunday');
assert.deepEqual(dayName(8), 'unknown');
assert.deepEqual(dayName('3'), 'unknown');
for (const value of [0, 1, 2, 3, 4, 5, 6, 7, 1.5, '1', undefined, null]) {
  assert.equal(dayName(value), dayNameOld(value));
}
console.log('Solution 05: all tests passed');
```

**Approach:** A ladder repeats the same shape seven times; a table states the data once and uses one line of logic. A `Map` was chosen over an object because object keys are always text, so `{3: ...}['3']` would wrongly succeed for the string `'3'`, a change in behaviour. A `Map` compares keys without converting types, like `===`. The comparison loop includes a string, a decimal and `undefined` to prove the quirk survived.

**Dry run:**

| Step | dayNumber | `DAY_NAMES.has` | result |
|---|---|---|---|
| `dayName(7)` | 7 | true | `'Sunday'` |
| `dayName(8)` | 8 | false | `'unknown'` |
| `dayName('3')` | `'3'` | false (text, not number) | `'unknown'` |

**Time complexity:** O(1). A Map lookup is constant on average.

**Space complexity:** O(1) auxiliary. The table has a fixed 7 entries.

**Edge cases:** `1.5`, `'1'`, `null` and `undefined` are all unknown.

**Additional test:** `dayName('3')` returns `'unknown'` (also asserted in the code above).

### Solution 06: Name the Long Condition

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function shipFreeOld(total, isMember, itemCount, isHoliday) {
  if ((total >= 50 && itemCount <= 20) ||
      (isMember && total >= 25 && itemCount <= 20) ||
      (isHoliday && total >= 30 && itemCount <= 20)) {
    return true;
  }
  return false;
}

// After: the clean version.
const MAX_ITEMS_PER_BOX = 20;
const MINIMUM_SPEND = 50;
const MEMBER_MINIMUM_SPEND = 25;
const HOLIDAY_MINIMUM_SPEND = 30;

function qualifiesForFreeShipping(total, isMember, itemCount, isHoliday) {
  const fitsInOneBox = itemCount <= MAX_ITEMS_PER_BOX;
  const meetsMinimum =
    total >= MINIMUM_SPEND ||
    (isMember && total >= MEMBER_MINIMUM_SPEND) ||
    (isHoliday && total >= HOLIDAY_MINIMUM_SPEND);
  return fitsInOneBox && meetsMinimum;
}

assert.deepEqual(qualifiesForFreeShipping(60, false, 10, false), true);
assert.deepEqual(qualifiesForFreeShipping(30, true, 10, false), true);
assert.deepEqual(qualifiesForFreeShipping(30, false, 10, false), false);
assert.deepEqual(qualifiesForFreeShipping(80, true, 21, true), false);
for (const total of [0, 24, 25, 29, 30, 49, 50]) {
  for (const member of [true, false]) {
    for (const holiday of [true, false]) {
      for (const count of [1, 20, 21]) {
        assert.equal(qualifiesForFreeShipping(total, member, count, holiday), shipFreeOld(total, member, count, holiday));
      }
    }
  }
}
console.log('Solution 06: all tests passed');
```

**Approach:** The old condition repeats `itemCount <= 20` three times: a fact written three times can drift apart. Factoring it out gives `fitsInOneBox`, and the remaining three alternatives become `meetsMinimum`, each with a named constant. The distribution law (`(A and X) or (B and X)` equals `(A or B) and X`) guarantees the result is unchanged. The nested comparison loops test every boundary on both sides.

**Dry run:**

| Step | total | isMember | itemCount | fitsInOneBox | meetsMinimum |
|---|---|---|---|---|---|
| `(30, true, 10, false)` | 30 | true | 10 | true | n/a |
| `30 >= 50` no; member `30 >= 25` yes | 30 | true | 10 | true | true |
| return `true && true` | 30 | true | 10 | true | true |

**Time complexity:** O(1). A handful of comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Exactly 20 items fits; exactly the minimum spend qualifies (`>=`).

**Additional test:** `qualifiesForFreeShipping(80, true, 21, true)` returns `false` (also asserted in the code above).

### Solution 07: Remove the Needless Temporaries

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function avg3Old(a, b, c) {
  let total;
  total = 0;
  total = total + a;
  total = total + b;
  total = total + c;
  let result;
  result = total / 3;
  return result;
}

// After: the clean version.
const NUMBER_COUNT = 3;

function averageOfThree(first, second, third) {
  return (first + second + third) / NUMBER_COUNT;
}

assert.deepEqual(averageOfThree(1, 2, 3), 2);
assert.deepEqual(averageOfThree(10, 0, 5), 5);
assert.deepEqual(averageOfThree(0, 0, 0), 0);
assert.deepEqual(averageOfThree(1, 2, 2), 5 / 3);
for (const [a, b, c] of [[0.1, 0.2, 0.3], [-3, 3, 0], [1e9, 1, 1]]) {
  assert.equal(averageOfThree(a, b, c), avg3Old(a, b, c));
}
console.log('Solution 07: all tests passed');
```

**Approach:** `total = 0` followed by three additions equals `0 + a + b + c`, which equals `a + b + c` because adding 0 changes nothing, even for decimals. `result` only held the quotient for one line, so we return it directly. The constant `NUMBER_COUNT` names the 3. The decimal test (`0.1 + 0.2 + 0.3`) confirms the order of addition still matches, because decimal addition is not perfectly associative.

**Dry run:**

| Step | first | second | third | expression |
|---|---|---|---|---|
| call `averageOfThree(10, 0, 5)` | 10 | 0 | 5 | n/a |
| `first + second + third` | 10 | 0 | 5 | 15 |
| `15 / 3` | 10 | 0 | 5 | 5 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Decimals: the addition order is kept, so even `0.1 + 0.2 + 0.3` matches.

**Additional test:** `averageOfThree(1, 2, 2)` returns `5 / 3` (also asserted in the code above).

### Solution 08: Replace the Flag with an Early Return

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function negativeOld(numbers) {
  let found = false;
  for (let i = 0; i < numbers.length; i++) {
    if (numbers[i] < 0) {
      found = true;
    }
  }
  return found;
}

// After: the clean version.
function hasNegativeNumber(numbers) {
  for (const value of numbers) {
    if (value < 0) {
      return true;
    }
  }
  return false;
}

assert.deepEqual(hasNegativeNumber([3, -1, 4]), true);
assert.deepEqual(hasNegativeNumber([3, 0, 4]), false);
assert.deepEqual(hasNegativeNumber([]), false);
assert.deepEqual(hasNegativeNumber([-5]), true);
for (const list of [[1, 2, 3], [-1, 2, 3], [1, 2, -3], [0, -0], [-1, -2]]) {
  assert.equal(hasNegativeNumber(list), negativeOld(list));
}
console.log('Solution 08: all tests passed');
```

**Approach:** The flag only says "has a negative been seen yet?", and the function can say so directly by returning `true` at the first hit. That removes one variable and also stops the scan early, so the best case becomes O(1). `for...of` replaces the index `i` because the index was only used to read values. `-0` is not below 0, so it must stay `false`, as the comparison loop confirms.

**Dry run:**

| Step | value | action |
|---|---|---|
| list `[3, -1, 4]`, first value | 3 | `3 < 0` no |
| second value | -1 | `-1 < 0` yes, return `true` |
| (the 4 is never read) | n/a | done |

**Time complexity:** O(n) worst case, where n is the array length; O(1) when the first value is negative.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array falls straight through to `false`; `-0` is not negative.

**Additional test:** `hasNegativeNumber([-5])` returns `true` (also asserted in the code above).

### Solution 09: Use length, Not a Hand-Made Counter

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function lastItemOld(list) {
  let count = 0;
  for (let i = 0; i < list.length; i++) {
    count = count + 1;
  }
  if (count === 0) {
    return undefined;
  }
  return list[count - 1];
}

// After: the clean version.
function lastItem(list) {
  return list[list.length - 1];
}

assert.deepEqual(lastItem([4, 5, 6]), 6);
assert.deepEqual(lastItem([]), undefined);
assert.deepEqual(lastItem(['x']), 'x');
assert.deepEqual(lastItem(['a', 'b']), 'b');
for (const list of [[], [1], [1, 2], [undefined], [null, 0]]) {
  assert.equal(lastItem(list), lastItemOld(list));
}
console.log('Solution 09: all tests passed');
```

**Approach:** `count` always ends equal to `list.length`, so the loop only recomputes a value the array stores. Any state that can be derived from existing data is a place for bugs to hide. The empty-list branch also disappears: `list[-1]` is `undefined`, the same as the old early return. The comparison includes `[undefined]` to show that a real `undefined` item gives the same answer too.

**Dry run:**

| Step | list | `list.length` | index read | result |
|---|---|---|---|---|
| `lastItem([4, 5, 6])` | `[4, 5, 6]` | 3 | n/a | n/a |
| index `3 - 1` | `[4, 5, 6]` | 3 | 2 | 6 |
| `lastItem([])` | `[]` | 0 | -1 | `undefined` |

**Time complexity:** O(1). The old version was O(n) for a counter nobody needed.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list gives `undefined` with no special case.

**Additional test:** `lastItem(['a', 'b'])` returns `'b'` (also asserted in the code above).

### Solution 10: Drop the Comparisons to true and false

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function doorOld(isAdult, hasId, isBanned) {
  if (isAdult === true && hasId === true && isBanned === false) {
    return 'enter';
  }
  if (isBanned === true) {
    return 'banned';
  }
  return 'wait';
}

// After: the clean version.
function doorDecision(isAdult, hasId, isBanned) {
  if (isAdult && hasId && !isBanned) {
    return 'enter';
  }
  if (isBanned) {
    return 'banned';
  }
  return 'wait';
}

assert.deepEqual(doorDecision(true, true, false), 'enter');
assert.deepEqual(doorDecision(true, true, true), 'banned');
assert.deepEqual(doorDecision(false, true, false), 'wait');
assert.deepEqual(doorDecision(true, false, false), 'wait');
for (const adult of [true, false]) {
  for (const id of [true, false]) {
    for (const banned of [true, false]) {
      assert.equal(doorDecision(adult, id, banned), doorOld(adult, id, banned));
    }
  }
}
console.log('Solution 10: all tests passed');
```

**Approach:** For a value that is certainly a boolean, `x === true` is just `x` and `x === false` is `!x`. Removing the noise lets the condition read "adult and has ID and not banned". This is safe only because the constraint promises booleans: for other types (such as the number 1) the strict comparison and the plain truth test differ, so check what callers pass. All eight combinations are compared in the nested loops.

**Dry run:**

| Step | isAdult | hasId | isBanned | result |
|---|---|---|---|---|
| `(true, true, true)`, first `if` | true | true | true | `!isBanned` false, skip |
| second `if` `isBanned` | true | true | true | `'banned'` |
| `(false, true, false)`: both `if`s fail | false | true | false | `'wait'` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** With non-boolean input the plain test and `=== true` differ, so the constraint matters.

**Additional test:** `doorDecision(true, false, false)` returns `'wait'` (also asserted in the code above).

### Solution 11: Weekend Check Without Repeats

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function weekendOld(day) {
  if (day === 'Saturday') { return true; }
  if (day === 'Sunday') { return true; }
  if (day === 'Sat') { return true; }
  if (day === 'Sun') { return true; }
  return false;
}

// After: the clean version.
const WEEKEND_SPELLINGS = new Set(['Saturday', 'Sunday', 'Sat', 'Sun']);

function isWeekendDay(day) {
  return WEEKEND_SPELLINGS.has(day);
}

assert.deepEqual(isWeekendDay('Sat'), true);
assert.deepEqual(isWeekendDay('Monday'), false);
assert.deepEqual(isWeekendDay('sunday'), false);
assert.deepEqual(isWeekendDay('Sunday'), true);
for (const value of ['Saturday', 'Sunday', 'Sat', 'Sun', 'sat', 'Monday', '', undefined, 6]) {
  assert.equal(isWeekendDay(value), weekendOld(value));
}
console.log('Solution 11: all tests passed');
```

**Approach:** The four branches differ only in the text they compare, so the text becomes data and the logic becomes one `has` call. Adding a new spelling is now one word in a list, not a new `if`. A `Set` compares by strict equality, so case-sensitivity and non-text inputs behave as in the ladder.

**Dry run:**

| Step | day | `WEEKEND_SPELLINGS.has(day)` | result |
|---|---|---|---|
| `isWeekendDay('Sat')` | `'Sat'` | true | `true` |
| `isWeekendDay('sunday')` | `'sunday'` | false | `false` |

**Time complexity:** O(1) on average per lookup.

**Space complexity:** O(1) auxiliary; the Set holds 4 fixed entries.

**Edge cases:** Lowercase, empty text, `undefined` and numbers are not weekend days.

**Additional test:** `isWeekendDay('Sunday')` returns `true` (also asserted in the code above).

### Solution 12: One Expression for Plural Words

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function labelOld(n, w) {
  let s;
  if (n === 1) {
    s = n + ' ' + w;
  } else {
    s = n + ' ' + w + 's';
  }
  return s;
}

// After: the clean version.
function countLabel(count, word) {
  const ending = count === 1 ? '' : 's';
  return `${count} ${word}${ending}`;
}

assert.deepEqual(countLabel(1, 'cat'), '1 cat');
assert.deepEqual(countLabel(3, 'cat'), '3 cats');
assert.deepEqual(countLabel(0, 'cat'), '0 cats');
assert.deepEqual(countLabel(-1, 'dog'), '-1 dogs');
for (const count of [-2, -1, 0, 1, 2, 100]) {
  assert.equal(countLabel(count, 'box'), labelOld(count, 'box'));
}
console.log('Solution 12: all tests passed');
```

**Approach:** The two branches duplicate the whole sentence even though only the ending differs. Extracting the ending into a named `const` states the real decision, "singular or plural?", and the sentence is built once. Because `ending` never changes after creation it is `const`, so the reader knows it will not be reassigned later. The loop checks both sides of the boundary at 1.

**Dry run:**

| Step | count | word | ending | result |
|---|---|---|---|---|
| `countLabel(1, 'cat')` | 1 | `'cat'` | `''` | `'1 cat'` |
| `countLabel(3, 'cat')` | 3 | `'cat'` | `'s'` | `'3 cats'` |

**Time complexity:** O(1) apart from building the short string.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 0 and negative counts are plural, exactly as before.

**Additional test:** `countLabel(-1, 'dog')` returns `'-1 dogs'` (also asserted in the code above).

### Solution 13: Shipping Rates as a Table of Rules

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function shipOld(w) {
  if (w <= 1) {
    return 4;
  } else if (w <= 5) {
    return 9;
  } else if (w <= 20) {
    return 15;
  } else {
    return 40;
  }
}

// After: the clean version.
const SHIPPING_RULES = [
  { upToKg: 1, cost: 4 },
  { upToKg: 5, cost: 9 },
  { upToKg: 20, cost: 15 },
];
const HEAVY_COST = 40;

function shippingCost(weightKg) {
  for (const rule of SHIPPING_RULES) {
    if (weightKg <= rule.upToKg) {
      return rule.cost;
    }
  }
  return HEAVY_COST;
}

assert.deepEqual(shippingCost(0.5), 4);
assert.deepEqual(shippingCost(1), 4);
assert.deepEqual(shippingCost(5.1), 15);
assert.deepEqual(shippingCost(50), 40);
for (const weight of [-1, 0, 1, 1.01, 5, 5.01, 20, 20.01, NaN]) {
  assert.equal(shippingCost(weight), shipOld(weight));
}
console.log('Solution 13: all tests passed');
```

**Approach:** The ladder mixes data (limits and prices) with logic (compare and return). The rule list holds the data and a single loop applies it, so a new weight band is one more record. Order matters: the first match wins, so rules go from the narrowest limit to the widest. `NaN` fails every comparison and so reaches the fallback, just as it falls through the ladder. Boundary values on both sides of every limit are compared.

**Dry run:**

| Step | weightKg | rule checked | match? |
|---|---|---|---|
| `shippingCost(5.1)` | 5.1 | `upToKg: 1` | no |
| next rule | 5.1 | `upToKg: 5` | no |
| next rule | 5.1 | `upToKg: 20` | yes, return 15 |

**Time complexity:** O(r), where r is the number of rules (3 here), so O(1) in practice.

**Space complexity:** O(1) auxiliary; the rule list is fixed.

**Edge cases:** Exactly on a limit uses that band; `NaN` gets the heavy price.

**Additional test:** `shippingCost(50)` returns `40` (also asserted in the code above).

### Solution 14: Switch Statement to Object Lookup

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function coinOld(name) {
  switch (name) {
    case 'penny':
      return 1;
    case 'nickel':
      return 5;
    case 'dime':
      return 10;
    case 'quarter':
      return 25;
    default:
      return 0;
  }
}

// After: the clean version.
const COIN_VALUES = {
  penny: 1,
  nickel: 5,
  dime: 10,
  quarter: 25,
};

function coinValue(name) {
  return COIN_VALUES.hasOwnProperty(name) ? COIN_VALUES[name] : 0;
}

assert.deepEqual(coinValue('dime'), 10);
assert.deepEqual(coinValue('quarter'), 25);
assert.deepEqual(coinValue('button'), 0);
assert.deepEqual(coinValue('toString'), 0);
for (const name of ['penny', 'nickel', 'dime', 'quarter', 'toString', 'constructor', 'hasOwnProperty', '', 'Dime']) {
  assert.equal(coinValue(name), coinOld(name));
}
console.log('Solution 14: all tests passed');
```

**Approach:** A `switch` where every case returns a constant is a table in disguise. The object states the pairs once and one line looks them up. The trap is inherited keys: `COIN_VALUES['toString']` is a built-in function, and `|| 0` would not catch it. Asking `hasOwnProperty` accepts only the object's own keys, so the answer stays 0. The extra names in the comparison loop (`constructor`, case differences) prove the behaviour matches.

**Dry run:**

| Step | name | own key? | result |
|---|---|---|---|
| `coinValue('dime')` | `'dime'` | yes | 10 |
| `coinValue('button')` | `'button'` | no | 0 |
| `coinValue('toString')` | `'toString'` | no (inherited only) | 0 |

**Time complexity:** O(1) on average per lookup.

**Space complexity:** O(1) auxiliary; the table has 4 fixed entries.

**Edge cases:** Inherited names, empty text and wrong capitalisation give 0.

**Additional test:** `coinValue('toString')` returns `0` (also asserted in the code above).

### Solution 15: Extract the Repeated Capitalizing

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function badgeOld(first, last, title) {
  const t = title.charAt(0).toUpperCase() + title.slice(1).toLowerCase();
  const f = first.charAt(0).toUpperCase() + first.slice(1).toLowerCase();
  const l = last.charAt(0).toUpperCase() + last.slice(1).toLowerCase();
  return t + ' ' + f + ' ' + l;
}

// After: the clean version.
function capitalizeWord(text) {
  return text.charAt(0).toUpperCase() + text.slice(1).toLowerCase();
}

function nameBadge(firstName, lastName, title) {
  return `${capitalizeWord(title)} ${capitalizeWord(firstName)} ${capitalizeWord(lastName)}`;
}

assert.deepEqual(nameBadge('ada', 'LOVELACE', 'dr'), 'Dr Ada Lovelace');
assert.deepEqual(nameBadge('x', 'y', 'z'), 'Z X Y');
assert.deepEqual(nameBadge('', 'b', 'c'), 'C  B');
assert.deepEqual(nameBadge('GRACE', 'hopper', 'rear admiral'), 'Rear admiral Grace Hopper');
assert.equal(capitalizeWord('mIXED'), 'Mixed');
for (const [first, last, title] of [['a', 'b', 'c'], ['', '', ''], ['JOHN', 'doe', 'MR']]) {
  assert.equal(nameBadge(first, last, title), badgeOld(first, last, title));
}
console.log('Solution 15: all tests passed');
```

**Approach:** The same twenty-odd characters appear three times; a typo in one copy would give one inconsistent part. Extracting `capitalizeWord` gives the idea a name and one home, so a later change (for example, handling hyphens) is made once. The order title, first, last is kept from the original, which is easy to flip by accident. Empty parts still work because `charAt(0)` of an empty text is `''`.

**Dry run:**

| Step | call | result |
|---|---|---|
| title | `capitalizeWord('dr')` | `'Dr'` |
| first | `capitalizeWord('ada')` | `'Ada'` |
| last | `capitalizeWord('LOVELACE')` | `'Lovelace'` |
| join | template with single spaces | `'Dr Ada Lovelace'` |

**Time complexity:** O(L), where L is the total length of the three texts.

**Space complexity:** O(L) for the new strings.

**Edge cases:** Empty parts stay empty, so the badge keeps extra spaces.

**Additional test:** `nameBadge('GRACE', 'hopper', 'rear admiral')` returns `'Rear admiral Grace Hopper'` (also asserted in the code above).

### Solution 16: Delete Dead Code and Unused Variables

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function scoreLabelOld(score) {
  const unused = score * 2;
  let label = 'none';
  if (score >= 90) {
    label = 'A';
  } else if (score >= 80) {
    label = 'B';
  } else if (score >= 70) {
    label = 'C';
  } else {
    label = 'F';
  }
  if (score > 1000) {
    label = label;
  }
  const copy = label;
  return label;
}

// After: the clean version.
function scoreLabel(score) {
  if (score >= 90) {
    return 'A';
  }
  if (score >= 80) {
    return 'B';
  }
  if (score >= 70) {
    return 'C';
  }
  return 'F';
}

assert.deepEqual(scoreLabel(95), 'A');
assert.deepEqual(scoreLabel(85), 'B');
assert.deepEqual(scoreLabel(50), 'F');
assert.deepEqual(scoreLabel(70), 'C');
for (const score of [-5, 0, 69.9, 70, 79, 80, 89, 90, 100, 2000, NaN]) {
  assert.equal(scoreLabel(score), scoreLabelOld(score));
}
console.log('Solution 16: all tests passed');
```

**Approach:** `unused` and `copy` are never read, `label = 'none'` is overwritten on every path, and `label = label` assigns a value to itself, so none of them can change a result. Deleting dead code is the safest refactor because you can prove it has no effect by reading. Then each branch only chooses a letter, so returning it directly removes `label` altogether. `NaN` fails all the comparisons and gets `'F'` in both versions.

**Dry run:**

| Step | score | check | result |
|---|---|---|---|
| `scoreLabel(85)` | 85 | `85 >= 90` no | continue |
| second guard | 85 | `85 >= 80` yes | return `'B'` |

**Time complexity:** O(1). At most three comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `NaN`, scores above 1000 and negative scores all end at `'F'` or the matching letter as before.

**Additional test:** `scoreLabel(70)` returns `'C'` (also asserted in the code above).

### Solution 17: Untangle the Negations

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function retryOld(attempts, isFatal, isTimeout, hasBudget) {
  return !(!(attempts < 3) || isFatal) && !(!isTimeout && !hasBudget);
}

// After: the clean version.
const MAX_ATTEMPTS = 3;

function shouldRetry(attempts, isFatal, isTimeout, hasBudget) {
  const hasAttemptsLeft = attempts < MAX_ATTEMPTS;
  const isWorthRetrying = isTimeout || hasBudget;
  return hasAttemptsLeft && !isFatal && isWorthRetrying;
}

assert.deepEqual(shouldRetry(1, false, true, false), true);
assert.deepEqual(shouldRetry(3, false, true, true), false);
assert.deepEqual(shouldRetry(1, true, true, true), false);
assert.deepEqual(shouldRetry(2, false, false, false), false);
for (const attempts of [0, 2, 3, 4]) {
  for (const fatal of [true, false]) {
    for (const timeout of [true, false]) {
      for (const budget of [true, false]) {
        assert.equal(shouldRetry(attempts, fatal, timeout, budget), retryOld(attempts, fatal, timeout, budget));
      }
    }
  }
}
console.log('Solution 17: all tests passed');
```

**Approach:** The first group, `!(!(attempts < 3) || isFatal)`, becomes `attempts < 3 && !isFatal` by De Morgan (the double negation cancels). The second, `!(!isTimeout && !hasBudget)`, becomes `isTimeout || hasBudget`. Naming the two pieces tells the reader what the rule means. Rewriting negations by hand is error-prone, so the nested loops compare all 32 combinations; this is exactly where such a safety net pays off.

**Dry run:**

| Step | attempts | isFatal | isTimeout | hasBudget | result |
|---|---|---|---|---|---|
| `(1, false, true, false)` | 1 | false | true | false | n/a |
| `hasAttemptsLeft` | 1 | false | true | false | `1 < 3` true |
| `isWorthRetrying` | 1 | false | true | false | `true \|\| false` true |
| return `true && !false && true` | 1 | false | true | false | `true` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** The boundary `attempts === 3` is `false`; a fatal error blocks everything else.

**Additional test:** `shouldRetry(2, false, false, false)` returns `false` (also asserted in the code above).

### Solution 18: Default Values in the Signature

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function greetOld(name, punctuation) {
  if (name === undefined) {
    name = 'friend';
  }
  if (punctuation === undefined) {
    punctuation = '!';
  }
  return 'Hello, ' + name + punctuation;
}

// After: the clean version.
function greeting(name = 'friend', punctuation = '!') {
  return `Hello, ${name}${punctuation}`;
}

assert.deepEqual(greeting(), 'Hello, friend!');
assert.deepEqual(greeting('Ada'), 'Hello, Ada!');
assert.deepEqual(greeting('Ada', '.'), 'Hello, Ada.');
assert.deepEqual(greeting(null), 'Hello, null!');
assert.equal(greeting(undefined, '?'), greetOld(undefined, '?'));
assert.equal(greeting('Bo', null), greetOld('Bo', null));
assert.equal(greeting('', ''), greetOld('', ''));
console.log('Solution 18: all tests passed');
```

**Approach:** A default parameter applies exactly when the argument is `undefined`, which is what the two `if` statements tested, so the behaviour is identical. This removes two lines of setup and stops the function from overwriting its own parameters. Be careful about the other falsy values: `null` and `''` are real arguments and are used as given. Writing `name || 'friend'` instead would wrongly replace `''`, a classic refactoring mistake.

**Dry run:**

| Step | call | name | punctuation | result |
|---|---|---|---|---|
| `greeting()` | no arguments | `'friend'` (default) | `'!'` (default) | `'Hello, friend!'` |
| `greeting('Ada', '.')` | two arguments | `'Ada'` | `'.'` | `'Hello, Ada.'` |
| `greeting(null)` | `null` | `null` | `'!'` | `'Hello, null!'` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `null` and `''` are not replaced by the defaults.

**Additional test:** `greeting(null)` returns `'Hello, null!'` (also asserted in the code above).

### Solution 19: Replace the Flag Argument with Two Functions

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function convertTempOld(value, toFahrenheit) {
  if (toFahrenheit) {
    return value * 9 / 5 + 32;
  } else {
    return (value - 32) * 5 / 9;
  }
}

// After: the clean version.
function celsiusToFahrenheit(celsius) {
  return celsius * 9 / 5 + 32;
}

function fahrenheitToCelsius(fahrenheit) {
  return (fahrenheit - 32) * 5 / 9;
}

assert.deepEqual(celsiusToFahrenheit(100), 212);
assert.deepEqual(fahrenheitToCelsius(212), 100);
assert.deepEqual(celsiusToFahrenheit(0), 32);
assert.deepEqual(fahrenheitToCelsius(32), 0);
for (const value of [-40, 0, 37, 100, 98.6]) {
  assert.equal(celsiusToFahrenheit(value), convertTempOld(value, true));
  assert.equal(fahrenheitToCelsius(value), convertTempOld(value, false));
}
console.log('Solution 19: all tests passed');
```

**Approach:** A boolean argument that selects between two behaviours is a hidden pair of functions. At the call site `convertTempOld(30, true)` nobody knows what `true` means; `celsiusToFahrenheit(30)` explains itself. Each function does one job and can be tested alone. The formulas are copied character for character, because rearranging decimal arithmetic can change the last digit. The comparison loop includes `98.6` to show that decimals match exactly.

**Dry run:**

| Step | call | calculation | result |
|---|---|---|---|
| `celsiusToFahrenheit(100)` | `100 * 9 / 5 + 32` | 900 / 5 = 180, 180 + 32 | 212 |
| `fahrenheitToCelsius(212)` | `(212 - 32) * 5 / 9` | 180 * 5 = 900, 900 / 9 | 100 |

**Time complexity:** O(1) for each function.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The unit never needs to be guessed from a flag.

**Additional test:** `fahrenheitToCelsius(32)` returns `0` (also asserted in the code above).

### Solution 20: Replace Commentary With Names

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function chk(n) {
  // check if n is prime
  if (n < 2) return false; // too small
  for (let i = 2; i * i <= n; i++) { // try each divisor
    if (n % i === 0) return false; // found one
  }
  return true; // no divisors
}

// After: the clean version.
const SMALLEST_PRIME = 2;

function isPrime(number) {
  if (number < SMALLEST_PRIME) {
    return false;
  }
  // A composite number always has a divisor no larger than its square root.
  for (let divisor = SMALLEST_PRIME; divisor * divisor <= number; divisor++) {
    if (number % divisor === 0) {
      return false;
    }
  }
  return true;
}

assert.deepEqual(isPrime(7), true);
assert.deepEqual(isPrime(1), false);
assert.deepEqual(isPrime(9), false);
assert.deepEqual(isPrime(97), true);
for (let number = -5; number <= 300; number++) {
  assert.equal(isPrime(number), chk(number));
}
console.log('Solution 20: all tests passed');
```

**Approach:** The function name `isPrime` replaces the first comment, `number` and `divisor` replace `n` and `i`, and a named constant replaces the 2. The code now reads as the comments did, and the guard clause is a plain `if` block. The one remaining comment explains *why* the loop may stop at the square root, which no name can express. The loop compares both versions on every integer from -5 to 300, including 0, 1 and negatives.

**Dry run:**

| Step | number | divisor | check | result |
|---|---|---|---|---|
| `isPrime(9)` | 9 | n/a | `9 < 2` no | continue |
| first pass | 9 | 2 | `4 <= 9`, `9 % 2` is 1 | go on |
| second pass | 9 | 3 | `9 <= 9`, `9 % 3` is 0 | return `false` |

**Time complexity:** O(sqrt(n)) where n is the input number.

**Space complexity:** O(1) auxiliary.

**Edge cases:** 0, 1 and negatives are not prime; 2 is the smallest prime and passes with no loop pass.

**Additional test:** `isPrime(97)` returns `true` (also asserted in the code above).

### Solution 21: Ticket Price Rules

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function ticketOld(age, isStudent, isWeekend) {
  let p;
  if (age < 0) {
    p = -1;
  } else {
    if (age < 5) {
      p = 0;
    } else if (age < 13) {
      p = 8;
    } else if (age >= 65) {
      p = 9;
    } else {
      if (isStudent === true) { p = 10; } else { p = 15; }
    }
    if (p > 0 && isWeekend === true) {
      p = p + 2;
    }
  }
  return p;
}

// After: the clean version.
const INVALID_AGE_PRICE = -1;
const WEEKEND_SURCHARGE = 2;

function basePrice(age, isStudent) {
  if (age < 5) {
    return 0;
  }
  if (age < 13) {
    return 8;
  }
  if (age >= 65) {
    return 9;
  }
  return isStudent ? 10 : 15;
}

function ticketPrice(age, isStudent, isWeekend) {
  if (age < 0) {
    return INVALID_AGE_PRICE;
  }
  const base = basePrice(age, isStudent);
  const isFree = base === 0;
  return isWeekend && !isFree ? base + WEEKEND_SURCHARGE : base;
}

assert.deepEqual(ticketPrice(30, false, false), 15);
assert.deepEqual(ticketPrice(30, true, true), 12);
assert.deepEqual(ticketPrice(3, false, true), 0);
assert.deepEqual(ticketPrice(-1, false, false), -1);
for (const age of [-1, 0, 4, 5, 12, 13, 64, 65, 90]) {
  for (const student of [true, false]) {
    for (const weekend of [true, false]) {
      assert.equal(ticketPrice(age, student, weekend), ticketOld(age, student, weekend));
    }
  }
}
console.log('Solution 21: all tests passed');
```

**Approach:** The invalid case becomes the only guard at the top. The age bands move into `basePrice`, where each band is its own small guard. The old surcharge test `p > 0` is renamed `isFree`, which says why it exists. Only the order of decisions was kept, never reworded into new rules. The triple loop tests every boundary (4/5, 12/13, 64/65) with every flag combination.

**Dry run:**

| Step | age | isStudent | isWeekend | base | result |
|---|---|---|---|---|---|
| `ticketPrice(30, true, true)` | 30 | true | true | n/a | n/a |
| guard `30 < 0` no; `basePrice` | 30 | true | true | 10 | n/a |
| not free, weekend: `10 + 2` | 30 | true | true | 10 | 12 |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Ages 4 and 5, 12 and 13, 64 and 65 are the band edges; a free ticket gets no surcharge.

**Additional test:** `ticketPrice(-1, false, false)` returns `-1` (also asserted in the code above).

### Solution 22: Keep the Quirk When Naming a Test

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function scoreOrOld(score) {
  let result = score;
  if (result === undefined || result === null || result === '' || result === 0 || result !== result) {
    result = 50;
  }
  return result;
}

// After: the clean version.
const DEFAULT_SCORE = 50;

function isMissingScore(score) {
  return score === undefined || score === null || score === '' || score === 0 || Number.isNaN(score);
}

function scoreOrDefault(score) {
  return isMissingScore(score) ? DEFAULT_SCORE : score;
}

assert.deepEqual(scoreOrDefault(80), 80);
assert.deepEqual(scoreOrDefault(0), 50);
assert.deepEqual(scoreOrDefault(false), false);
assert.deepEqual(scoreOrDefault(NaN), 50);
for (const value of [undefined, null, '', 0, -0, NaN, false, 'x', 7, [], {}]) {
  assert.equal(Object.is(scoreOrDefault(value), scoreOrOld(value)), true);
}
console.log('Solution 22: all tests passed');
```

**Approach:** `score || 50` would also replace `false`, which the original keeps, so it changes behaviour. The safe move is to keep the exact list of values and give it a name. `result !== result` is true only for `NaN`, and `Number.isNaN` says so openly. `-0 === 0` is true, so `-0` is replaced just as before. The loop uses `Object.is` so that even `-0` versus `0` and `NaN` versus `NaN` would be detected as differences.

**Dry run:**

| Step | score | `isMissingScore` | result |
|---|---|---|---|
| `scoreOrDefault(80)` | 80 | false | 80 |
| `scoreOrDefault(0)` | 0 | true (`=== 0`) | 50 |
| `scoreOrDefault(false)` | `false` | false (not listed) | `false` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `false`, `[]` and `{}` pass through; `-0` and `NaN` are replaced.

**Additional test:** `scoreOrDefault(NaN)` returns `50` (also asserted in the code above).

### Solution 23: Parallel Arrays to Records

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function topStudentOld(names, scores) {
  let bi = 0;
  for (let i = 1; i < names.length; i++) {
    if (scores[i] > scores[bi]) {
      bi = i;
    }
  }
  return names[bi];
}

// After: the clean version.
function pairUp(names, scores) {
  const records = [];
  for (let i = 0; i < names.length; i++) {
    records.push({ name: names[i], score: scores[i] });
  }
  return records;
}

function topStudent(names, scores) {
  let best;
  for (const record of pairUp(names, scores)) {
    if (best === undefined || record.score > best.score) {
      best = record;
    }
  }
  return best === undefined ? undefined : best.name;
}

assert.deepEqual(topStudent(['Ann', 'Bo', 'Cy'], [70, 90, 80]), 'Bo');
assert.deepEqual(topStudent(['A', 'B'], [5, 5]), 'A');
assert.deepEqual(topStudent([], []), undefined);
assert.deepEqual(topStudent(['Z'], [0]), 'Z');
assert.deepEqual(pairUp(['a'], [1]), [{ name: 'a', score: 1 }]);
for (const [names, scores] of [[['a', 'b', 'c'], [1, 3, 3]], [['a', 'b'], [9, 2]], [['a', 'b', 'c'], [-1, -5, -2]]]) {
  assert.equal(topStudent(names, scores), topStudentOld(names, scores));
}
console.log('Solution 23: all tests passed');
```

**Approach:** The old code kept a "best index" and trusted that `names` and `scores` always line up. Records make a student one value, so a name can never be paired with the wrong score. `best` starts as `undefined`, so the first record always becomes best, replacing the special start at index 1. Replacing only on a strictly greater score keeps the first student on ties, as before. The extra loop includes a tie and all-negative scores.

**Dry run:**

| Step | record | best before | best after |
|---|---|---|---|
| `topStudent(['Ann','Bo','Cy'], [70,90,80])`, Ann | `{Ann, 70}` | none | Ann |
| Bo: `90 > 70` | `{Bo, 90}` | Ann | Bo |
| Cy: `80 > 90` no | `{Cy, 80}` | Bo | Bo |

**Time complexity:** O(n), where n is the number of students.

**Space complexity:** O(n) auxiliary for the records.

**Edge cases:** Empty input returns `undefined`; equal top scores return the earliest name.

**Additional test:** `topStudent(['Z'], [0])` returns `'Z'` (also asserted in the code above).

### Solution 24: Stop Mutating the Argument

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function dedupeOld(list) {
  for (let i = 0; i < list.length; i++) {
    for (let j = list.length - 1; j > i; j--) {
      if (list[j] === list[i]) {
        list.splice(j, 1);
      }
    }
  }
  return list;
}

// After: the clean version.
function removeRepeats(list) {
  const seen = new Set();
  const result = [];
  for (const item of list) {
    if (!seen.has(item)) {
      seen.add(item);
      result.push(item);
    }
  }
  return result;
}

assert.deepEqual(removeRepeats([1, 2, 1, 3, 2]), [1, 2, 3]);
assert.deepEqual(removeRepeats([]), []);
assert.deepEqual(removeRepeats(['a', 'a']), ['a']);
assert.deepEqual(removeRepeats([5, 5, 5]), [5]);
const original = [1, 1, 2, 1];
const answer = removeRepeats(original);
assert.deepEqual(original, [1, 1, 2, 1]);
assert.notEqual(answer, original);
for (const list of [[3, 3, 3, 4], ['x', 'y', 'x'], [1, 2, 3]]) {
  assert.deepEqual(removeRepeats(list), dedupeOld([...list]));
}
console.log('Solution 24: all tests passed');
```

**Approach:** The old function deletes from the caller's array, so the caller's data silently changes, and it also scans the rest of the array for every item, which is O(n^2). The new function reads the input and builds a separate result. A `Set` answers "have I seen this?" in one step. The tests check two things the old code could not promise: the original is unchanged, and the answer is a different array. Comparisons use a copy for the old version, since it would mutate.

**Dry run:**

| Step | item | seen before | action | result |
|---|---|---|---|---|
| 1 | 1 | {} | add | [1] |
| 2 | 2 | {1} | add | [1, 2] |
| 3 | 1 | {1, 2} | skip | [1, 2] |
| 4 | 3 | {1, 2} | add | [1, 2, 3] |

**Time complexity:** O(n) on average, where n is the list length (the old version was O(n^2)).

**Space complexity:** O(k) auxiliary for k distinct values, plus the returned array.

**Edge cases:** An empty list gives a new empty array; the caller's array is never changed.

**Additional test:** `removeRepeats([5, 5, 5])` returns `[5]` (also asserted in the code above).

### Solution 25: Split Printing From Calculating

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function printStatsOld(numbers) {
  let min = numbers[0];
  let max = numbers[0];
  let sum = 0;
  for (let i = 0; i < numbers.length; i++) {
    if (numbers[i] < min) { min = numbers[i]; }
    if (numbers[i] > max) { max = numbers[i]; }
    sum += numbers[i];
  }
  console.log('min ' + min + ', max ' + max + ', mean ' + sum / numbers.length);
}

// After: the clean version.
function statsLine(numbers) {
  let min = numbers[0];
  let max = numbers[0];
  let sum = 0;
  for (const value of numbers) {
    if (value < min) {
      min = value;
    }
    if (value > max) {
      max = value;
    }
    sum += value;
  }
  return `min ${min}, max ${max}, mean ${sum / numbers.length}`;
}

function printStats(numbers) {
  console.log(statsLine(numbers));
}

assert.deepEqual(statsLine([2, 4, 9]), 'min 2, max 9, mean 5');
assert.deepEqual(statsLine([7]), 'min 7, max 7, mean 7');
assert.deepEqual(statsLine([-3, 3]), 'min -3, max 3, mean 0');
assert.deepEqual(statsLine([1, 2]), 'min 1, max 2, mean 1.5');
function captureLogs(fn) {
  const lines = [];
  const originalLog = console.log;
  console.log = (...args) => lines.push(args.join(' '));
  try {
    fn();
  } finally {
    console.log = originalLog;
  }
  return lines;
}
assert.deepEqual(captureLogs(() => printStats([2, 4, 9])), ['min 2, max 9, mean 5']);
assert.deepEqual(captureLogs(() => printStats([5, 1, 8, 2])), captureLogs(() => printStatsOld([5, 1, 8, 2])));
console.log('Solution 25: all tests passed');
```

**Approach:** The old function mixes three jobs, finding the numbers, formatting them and printing. Formatting is the part worth testing, and a function that only returns text can be asserted in one line, so the calculation moved into `statsLine`. `printStats` is now one line whose only job is output. Printing is tested with a `captureLogs` helper that records what `console.log` receives, comparing new output with old on a fresh input.

**Dry run:**

| Step | value | min | max | sum |
|---|---|---|---|---|
| start `[2, 4, 9]` | n/a | 2 | 2 | 0 |
| value 2 | 2 | 2 | 2 | 2 |
| value 4 | 4 | 2 | 4 | 6 |
| value 9 | 9 | 2 | 9 | 15 |

**Time complexity:** O(n), where n is the number of values.

**Space complexity:** O(1) auxiliary, plus the returned string.

**Edge cases:** A single number has the same min, max and mean.

**Additional test:** `statsLine([1, 2])` returns `'min 1, max 2, mean 1.5'` (also asserted in the code above).

### Solution 26: Pass the Rule In

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function keepLongOld(words) {
  const result = [];
  for (let i = 0; i < words.length; i++) {
    if (words[i].length > 4) {
      result.push(words[i]);
    }
  }
  return result;
}

function keepShortOld(words) {
  const result = [];
  for (let i = 0; i < words.length; i++) {
    if (words[i].length <= 4) {
      result.push(words[i]);
    }
  }
  return result;
}

// After: the clean version.
const LONG_WORD_LENGTH = 5;

function keepWhere(items, shouldKeep) {
  const kept = [];
  for (const item of items) {
    if (shouldKeep(item)) {
      kept.push(item);
    }
  }
  return kept;
}

function isLongWord(word) {
  return word.length >= LONG_WORD_LENGTH;
}

function keepLongWords(words) {
  return keepWhere(words, isLongWord);
}

function keepShortWords(words) {
  return keepWhere(words, (word) => !isLongWord(word));
}

assert.deepEqual(keepLongWords(['tree', 'oak', 'banana']), ['banana']);
assert.deepEqual(keepShortWords(['tree', 'oak', 'banana']), ['tree', 'oak']);
assert.deepEqual(keepLongWords([]), []);
assert.deepEqual(keepLongWords(['apple', 'kiwi']), ['apple']);
const sample = ['', 'a', 'four', 'fives', 'sixsix'];
assert.deepEqual(keepLongWords(sample), keepLongOld(sample));
assert.deepEqual(keepShortWords(sample), keepShortOld(sample));
assert.deepEqual(keepWhere([1, 2, 3, 4], (n) => n % 2 === 0), [2, 4]);
console.log('Solution 26: all tests passed');
```

**Approach:** The only difference between the old loops is the test, so the test becomes a parameter and the loop is written once. The long rule is written once, and the short rule is its negation, so the two can never disagree about a boundary word. Note `length >= 5` equals the old `length > 4` for whole-number lengths. `keepWhere` also works on numbers, showing that the helper does not care what it filters.

**Dry run:**

| Step | word | `isLongWord(word)` | kept |
|---|---|---|---|
| `keepLongWords(['tree','oak','banana'])`, `'tree'` | tree | false | [] |
| `'oak'` | oak | false | [] |
| `'banana'` | banana | true | ['banana'] |

**Time complexity:** O(n), where n is the number of words; the callback is O(1).

**Space complexity:** O(k) for the k kept items.

**Edge cases:** Empty arrays give empty arrays; a 4-letter word is short, a 5-letter word is long.

**Additional test:** `keepLongWords(['apple', 'kiwi'])` returns `['apple']` (also asserted in the code above).

### Solution 27: Four Directions, Written Once

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function openNeighborsOld(grid, row, col) {
  let count = 0;
  if (row > 0 && grid[row - 1][col] === 0) { count++; }
  if (row < grid.length - 1 && grid[row + 1][col] === 0) { count++; }
  if (col > 0 && grid[row][col - 1] === 0) { count++; }
  if (col < grid[0].length - 1 && grid[row][col + 1] === 0) { count++; }
  return count;
}

// After: the clean version.
const DIRECTIONS = [[-1, 0], [1, 0], [0, -1], [0, 1]];

function isInsideGrid(grid, row, col) {
  return row >= 0 && row < grid.length && col >= 0 && col < grid[0].length;
}

function countOpenNeighbors(grid, row, col) {
  let count = 0;
  for (const [rowStep, colStep] of DIRECTIONS) {
    const neighborRow = row + rowStep;
    const neighborCol = col + colStep;
    if (isInsideGrid(grid, neighborRow, neighborCol) && grid[neighborRow][neighborCol] === 0) {
      count += 1;
    }
  }
  return count;
}

assert.deepEqual(countOpenNeighbors([[0, 1, 0], [0, 0, 1], [1, 0, 0]], 1, 1), 2);
assert.deepEqual(countOpenNeighbors([[0, 1, 0], [0, 0, 1], [1, 0, 0]], 0, 0), 1);
assert.deepEqual(countOpenNeighbors([[1]], 0, 0), 0);
assert.deepEqual(countOpenNeighbors([[0, 1, 0], [0, 0, 1], [1, 0, 0]], 2, 2), 1);
const sampleGrid = [[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 1]];
for (let row = 0; row < sampleGrid.length; row++) {
  for (let col = 0; col < sampleGrid[0].length; col++) {
    assert.equal(countOpenNeighbors(sampleGrid, row, col), openNeighborsOld(sampleGrid, row, col));
  }
}
console.log('Solution 27: all tests passed');
```

**Approach:** The four pasted `if`s differ only in a pair of numbers, so those pairs become data and the checks become one loop body written once. The bounds test gets a name, `isInsideGrid`, which also fixes the risk of forgetting one side. Adding diagonals later is four more pairs, not four more blocks. The nested loops compare every cell of a 3 by 4 grid, covering corners and edges.

**Dry run:**

| Step | rowStep, colStep | neighbour | inside? | value | count |
|---|---|---|---|---|---|
| centre (1,1) of the example grid, up | -1, 0 | (0,1) | yes | 1 | 0 |
| down | 1, 0 | (2,1) | yes | 0 | 1 |
| left | 0, -1 | (1,0) | yes | 0 | 2 |
| right | 0, 1 | (1,2) | yes | 1 | 2 |

**Time complexity:** O(1) per call: always four directions.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A 1 by 1 grid has no neighbours; corners have only two.

**Additional test:** `countOpenNeighbors([[0, 1, 0], [0, 0, 1], [1, 0, 0]], 2, 2)` returns `1` (also asserted in the code above).

### Solution 28: Flatten a Loop With continue

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function sumValidOld(readings) {
  let total = 0;
  for (let i = 0; i < readings.length; i++) {
    if (typeof readings[i] === 'number') {
      if (readings[i] === readings[i]) {
        if (readings[i] >= 0) {
          if (readings[i] <= 100) {
            total += readings[i];
          }
        }
      }
    }
  }
  return total;
}

// After: the clean version.
const MIN_READING = 0;
const MAX_READING = 100;

function isValidReading(value) {
  // NaN fails both comparisons, so it is rejected without a special case.
  return typeof value === 'number' && value >= MIN_READING && value <= MAX_READING;
}

function sumValidReadings(readings) {
  let total = 0;
  for (const reading of readings) {
    if (!isValidReading(reading)) {
      continue;
    }
    total += reading;
  }
  return total;
}

assert.deepEqual(sumValidReadings([10, 'x', 250, -5, 90, NaN]), 100);
assert.deepEqual(sumValidReadings([]), 0);
assert.deepEqual(sumValidReadings([100, 0]), 100);
assert.deepEqual(sumValidReadings(['5']), 0);
for (const list of [[1, 2, 3], [0, 100, 101, -1], [NaN, '7', null, 50], [Infinity, -Infinity, 5]]) {
  assert.equal(sumValidReadings(list), sumValidOld(list));
}
console.log('Solution 28: all tests passed');
```

**Approach:** The four nested `if`s all have to be true, which is an "and" of four conditions. The `NaN` self-comparison is redundant, since `NaN >= 0` is already false; spotting that is possible only after the conditions are lined up. The helper gives the rule a name, and `continue` keeps the loop body flat, with the main work (`total += reading`) at the left edge. The comparison includes `Infinity` and text numbers.

**Dry run:**

| Step | reading | valid? | total |
|---|---|---|---|
| start | n/a | n/a | 0 |
| 10 | 10 | yes | 10 |
| `'x'` | `'x'` | no (text), continue | 10 |
| 250 | 250 | no (> 100), continue | 10 |
| 90 | 90 | yes | 100 |

**Time complexity:** O(n), where n is the number of readings.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Text numbers such as `'5'` are not numbers, so they are ignored.

**Additional test:** `sumValidReadings(['5'])` returns `0` (also asserted in the code above).

### Solution 29: Tidy the Frequency Counter

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function countLettersOld(text) {
  const counts = {};
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (counts[ch] === undefined) {
      counts[ch] = 1;
    } else {
      counts[ch] = counts[ch] + 1;
    }
  }
  return counts;
}

// After: the clean version.
function countLetters(text) {
  const counts = {};
  for (const letter of text) {
    counts[letter] = (counts[letter] || 0) + 1;
  }
  return counts;
}

assert.deepEqual(countLetters('banana'), { b: 1, a: 3, n: 2 });
assert.deepEqual(countLetters(''), {});
assert.deepEqual(countLetters('aa'), { a: 2 });
assert.deepEqual(countLetters('hello'), { h: 1, e: 1, l: 2, o: 1 });
for (const text of ['', 'a', 'mississippi', 'Aa', 'a b a']) {
  assert.deepEqual(countLetters(text), countLettersOld(text));
}
console.log('Solution 29: all tests passed');
```

**Approach:** Both branches say "the new count is the old count plus one", where a missing count counts as zero. `(counts[letter] || 0)` expresses that default directly and is safe here because a stored count is never 0, so `||` cannot mistake a real count for a missing one. `for...of` replaces the index, which only existed to read `text[i]`. The restriction to plain characters matters: `for...of` walks whole characters, while an index walks 16-bit units, so emoji could differ.

**Dry run:**

| Step | letter | `counts` before | `counts` after |
|---|---|---|---|
| `'banana'`, b | b | {} | {b: 1} |
| a | a | {b: 1} | {b: 1, a: 1} |
| n | n | {b: 1, a: 1} | {b: 1, a: 1, n: 1} |
| a | a | {b: 1, a: 1, n: 1} | {b: 1, a: 2, n: 1} |

**Time complexity:** O(n), where n is the text length.

**Space complexity:** O(k) for k distinct characters.

**Edge cases:** An empty string returns an empty object; spaces are counted like any character.

**Additional test:** `countLetters('hello')` returns `{ h: 1, e: 1, l: 2, o: 1 }` (also asserted in the code above).

### Solution 30: Let join Do the Gluing

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function csvOld(values) {
  let line = '';
  for (let i = 0; i < values.length; i++) {
    line = line + values[i];
    if (i < values.length - 1) {
      line = line + ',';
    }
  }
  return line;
}

// After: the clean version.
const SEPARATOR = ',';

function toCsvLine(values) {
  return values.join(SEPARATOR);
}

assert.deepEqual(toCsvLine(['a', 'b', 'c']), 'a,b,c');
assert.deepEqual(toCsvLine([]), '');
assert.deepEqual(toCsvLine([7]), '7');
assert.deepEqual(toCsvLine([1, 2.5, 'x']), '1,2.5,x');
for (const values of [[], ['only'], [1, 2], ['a', 3, 'c', 4.5], ['', '']]) {
  assert.equal(toCsvLine(values), csvOld(values));
}
console.log('Solution 30: all tests passed');
```

**Approach:** The `if (i < length - 1)` check exists only to keep a comma from the end. `join` puts the separator between items, so the special case disappears. The constraint matters: for `null` or `undefined` items `join` writes an empty string while the old `+` writes `'null'`, so a refactor like this is only safe when the input rules out those values. The comparison covers empty, single-item and empty-string items.

**Dry run:**

| Step | i | value | `line` after |
|---|---|---|---|
| start `['a','b','c']` | n/a | n/a | `''` |
| i = 0 | 0 | a | `'a,'` |
| i = 1 | 1 | b | `'a,b,'` |
| i = 2 (last: no comma) | 2 | c | `'a,b,c'` |

**Time complexity:** O(L), where L is the total length of the output.

**Space complexity:** O(L) for the output string.

**Edge cases:** Empty list gives an empty string; two empty strings give a single comma.

**Additional test:** `toCsvLine([1, 2.5, 'x'])` returns `'1,2.5,x'` (also asserted in the code above).

### Solution 31: Brackets With a Pairs Table

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function balancedOld(s) {
  const st = [];
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (c === '(' || c === '[' || c === '{') {
      st.push(c);
    } else if (c === ')') {
      if (st.length === 0 || st.pop() !== '(') { return false; }
    } else if (c === ']') {
      if (st.length === 0 || st.pop() !== '[') { return false; }
    } else if (c === '}') {
      if (st.length === 0 || st.pop() !== '{') { return false; }
    }
  }
  return st.length === 0;
}

// After: the clean version.
const OPENER_FOR_CLOSER = new Map([[')', '('], [']', '['], ['}', '{']]);
const OPENERS = '([{';

function isBalanced(text) {
  const openStack = [];
  for (const character of text) {
    if (OPENERS.includes(character)) {
      openStack.push(character);
    } else if (OPENER_FOR_CLOSER.has(character)) {
      // pop() on an empty stack gives undefined, which never matches an opener.
      if (openStack.pop() !== OPENER_FOR_CLOSER.get(character)) {
        return false;
      }
    }
  }
  return openStack.length === 0;
}

assert.deepEqual(isBalanced('([]{})'), true);
assert.deepEqual(isBalanced('(]'), false);
assert.deepEqual(isBalanced(''), true);
assert.deepEqual(isBalanced(')'), false);
for (const text of ['', '()', '(()', '())', '{[()]}', '{[(])}', 'a(b)c', '}{', '[', ']']) {
  assert.equal(isBalanced(text), balancedOld(text));
}
console.log('Solution 31: all tests passed');
```

**Approach:** The three closer branches are the same rule with different characters, so the characters become table rows and the rule is written once. Popping an empty stack returns `undefined`, so the explicit length check of the old code is covered by the same comparison; the comment says why. The final `openStack.length === 0` catches openers that never closed. The loop compares ten inputs, including a lone closer and a lone opener.

**Dry run:**

| Step | char | action | stack after |
|---|---|---|---|
| `'([])'` `(` | ( | push | `(` |
| `[` | [ | push | `( [` |
| `]` | ] | pop `[` equals expected `[` | `(` |
| `)` | ) | pop `(` equals expected `(` | empty |

**Time complexity:** O(n), where n is the text length.

**Space complexity:** O(n) auxiliary for the stack in the worst case.

**Edge cases:** undefined

**Additional test:** `isBalanced(')')` returns `false` (also asserted in the code above).

**Say it aloud:** "Given a string, I return whether its brackets open and close in a matching order. I push every opener on a stack and, at each closer, pop and compare it with the opener from a table. Time is O(n) and extra space is O(n) in the worst case, where n is the length. I would test empty text, a lone closer, a lone opener, and a mismatch like `(]`, and I compared old and new on all of them."

### Solution 32: Name the Queue Rotation

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function lastLeftOld(names, k) {
  const q = names.slice();
  let c = 0;
  while (q.length > 1) {
    c++;
    const x = q.shift();
    if (c % k === 0) {
      // x leaves
    } else {
      q.push(x);
    }
  }
  return q[0];
}

// After: the clean version.
function moveFrontToBack(queue) {
  queue.push(queue.shift());
}

function lastPersonStanding(names, step) {
  const circle = [...names];
  while (circle.length > 1) {
    for (let skipped = 1; skipped < step; skipped++) {
      moveFrontToBack(circle);
    }
    circle.shift();
  }
  return circle[0];
}

assert.deepEqual(lastPersonStanding(['A', 'B', 'C', 'D', 'E'], 2), 'C');
assert.deepEqual(lastPersonStanding(['A', 'B', 'C'], 1), 'C');
assert.deepEqual(lastPersonStanding(['X'], 5), 'X');
assert.deepEqual(lastPersonStanding(['A', 'B', 'C', 'D'], 3), 'A');
const people = ['A', 'B', 'C', 'D', 'E', 'F', 'G'];
for (let step = 1; step <= 9; step++) {
  assert.equal(lastPersonStanding(people, step), lastLeftOld(people, step));
}
assert.equal(lastPersonStanding([], 3), undefined);
assert.deepEqual(people, ['A', 'B', 'C', 'D', 'E', 'F', 'G']);
console.log('Solution 32: all tests passed');
```

**Approach:** The counter `c` only decides when a person leaves: every k-th turn. Written as loops, the story is plain: move k-1 people from the front to the back, then remove the front. The helper names the queue move, so the loop reads like the game. The `slice` copy of the old code becomes a spread copy, so the caller's array is never changed, which the last assertion checks.

**Dry run:**

| Step | circle before | action | circle after |
|---|---|---|---|
| `['A','B','C','D'], 3` | A B C D | move A, move B | C D A B |
| remove front | C D A B | C leaves | D A B |
| move D, move A | D A B | rotate twice | B D A |
| remove front | B D A | B leaves | D A |
| move D, move A, remove D | D A | rotate, rotate, remove | A |

**Time complexity:** O(n * step) queue operations, where n is the number of names (each `shift` on a JavaScript array may also cost O(n) for a long array).

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** undefined

**Additional test:** `lastPersonStanding(['A', 'B', 'C', 'D'], 3)` returns `'A'` (also asserted in the code above).

**Say it aloud:** "Given names in a circle and a step k, I return who is left when every k-th person leaves. I model the circle as a queue: rotate the front to the back k-1 times, then drop the front. That is O(n times k) queue operations and O(n) extra space for the copy. I would test one person, step 1, a step bigger than the group, and an empty list, and I compared old and new for steps 1 to 9."

### Solution 33: Make Binary Search Readable

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function fnd(a, t) {
  let lo = 0, hi = a.length - 1, r = -1, done = false;
  while (!done) {
    if (lo > hi) {
      done = true;
    } else {
      const m = Math.floor((lo + hi) / 2);
      if (a[m] === t) {
        r = m;
        done = true;
      } else if (a[m] < t) {
        lo = m + 1;
      } else {
        hi = m - 1;
      }
    }
  }
  return r;
}

// After: the clean version.
const NOT_FOUND = -1;

function findIndexInSorted(sortedValues, target) {
  let left = 0;
  let right = sortedValues.length - 1;
  // Invariant: if target is present, it lies between left and right inclusive.
  while (left <= right) {
    const middle = Math.floor((left + right) / 2);
    if (sortedValues[middle] === target) {
      return middle;
    }
    if (sortedValues[middle] < target) {
      left = middle + 1;
    } else {
      right = middle - 1;
    }
  }
  return NOT_FOUND;
}

assert.deepEqual(findIndexInSorted([1, 3, 5, 7, 9], 7), 3);
assert.deepEqual(findIndexInSorted([1, 3, 5], 4), -1);
assert.deepEqual(findIndexInSorted([], 1), -1);
assert.deepEqual(findIndexInSorted([2], 2), 0);
const sorted = [1, 2, 2, 2, 5, 8, 8, 13];
for (let target = 0; target <= 14; target++) {
  assert.equal(findIndexInSorted(sorted, target), fnd(sorted, target));
}
console.log('Solution 33: all tests passed');
```

**Approach:** The `done` flag is replaced by the loop condition `left <= right`, which says "while there is still a range to search", and by an early `return` on a hit. The names `left`, `right` and `middle` are the standard vocabulary for this algorithm. One comment states the invariant, which is the reason the algorithm is correct. The middle formula is unchanged, so duplicates give the same index as before, shown by comparing every target from 0 to 14.

**Dry run:**

| Step | left | right | middle | `sortedValues[middle]` | action |
|---|---|---|---|---|---|
| `[1,3,5,7,9]`, 7 | 0 | 4 | 2 | 5 | 5 < 7, `left = 3` |
| next | 3 | 4 | 3 | 7 | equal, return 3 |

**Time complexity:** O(log n), where n is the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** undefined

**Additional test:** `findIndexInSorted([2], 2)` returns `0` (also asserted in the code above).

**Say it aloud:** "Given a sorted array and a target, I return an index of the target or -1. I keep a range left to right that must contain the target if it exists, and halve it by comparing the middle. Time is O(log n) and extra space is O(1), where n is the array length. I would test empty, one item, first, last and missing values, and I compared old and new on every target including duplicates."

### Solution 34: Pointers With Names and No Flag

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function palOld(s) {
  let i = 0, j = s.length - 1, ok = true;
  while (i < j) {
    const a = s[i].toLowerCase();
    const b = s[j].toLowerCase();
    const aOk = (a >= 'a' && a <= 'z') || (a >= '0' && a <= '9');
    const bOk = (b >= 'a' && b <= 'z') || (b >= '0' && b <= '9');
    if (!aOk) {
      i++;
    } else if (!bOk) {
      j--;
    } else {
      if (a !== b) { ok = false; }
      i++;
      j--;
    }
  }
  return ok;
}

// After: the clean version.
function isLetterOrDigit(character) {
  const isLetter = character >= 'a' && character <= 'z';
  const isDigit = character >= '0' && character <= '9';
  return isLetter || isDigit;
}

function isPalindromeIgnoringSymbols(text) {
  let left = 0;
  let right = text.length - 1;
  while (left < right) {
    const leftCharacter = text[left].toLowerCase();
    const rightCharacter = text[right].toLowerCase();
    if (!isLetterOrDigit(leftCharacter)) {
      left += 1;
    } else if (!isLetterOrDigit(rightCharacter)) {
      right -= 1;
    } else if (leftCharacter !== rightCharacter) {
      return false;
    } else {
      left += 1;
      right -= 1;
    }
  }
  return true;
}

assert.deepEqual(isPalindromeIgnoringSymbols('A man, a plan, a canal: Panama'), true);
assert.deepEqual(isPalindromeIgnoringSymbols('race a car'), false);
assert.deepEqual(isPalindromeIgnoringSymbols(''), true);
assert.deepEqual(isPalindromeIgnoringSymbols('.,'), true);
for (const text of ['', 'a', 'ab', 'a.b,a', 'Aa', '0P', 'ab,ba', '  ', 'abc!cba?']) {
  assert.equal(isPalindromeIgnoringSymbols(text), palOld(text));
}
console.log('Solution 34: all tests passed');
```

**Approach:** The two inline tests are the same rule applied to different characters, so they become one helper, `isLetterOrDigit`. The flag `ok` only remembered a mismatch while the loop kept running, and a mismatch already decides the answer, so the clean version returns `false` immediately. The pointer moves are unchanged: skip a symbol on the left, else on the right, else compare and move both. Both versions agree on symbols-only and mixed-case inputs.

**Dry run:**

| Step | left | right | characters | action |
|---|---|---|---|---|
| `'a.b,a'` | 0 | 4 | a, a | equal, move both |
| next | 1 | 3 | `.`, `,` | left is symbol, `left = 2` |
| next | 2 | 3 | b, `,` | right is symbol, `right = 2` |
| next | 2 | 2 | n/a | `left < right` false, return `true` |

**Time complexity:** O(n), where n is the text length; each pointer moves at most n steps in total.

**Space complexity:** O(1) auxiliary.

**Edge cases:** undefined

**Additional test:** `isPalindromeIgnoringSymbols('.,')` returns `true` (also asserted in the code above).

**Say it aloud:** "Given text, I return whether its letters and digits read the same both ways, ignoring case and symbols. I use two pointers from the ends, skip symbols, and return false at the first mismatch. Time is O(n) and extra space is O(1) apart from tiny one-character strings, where n is the length. I would test empty text, symbols only, mixed case and a near miss, and I compared old and new on all."

### Solution 35: Stop Re-Adding the Window

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function bestWindowOld(nums, k) {
  if (k < 1 || k > nums.length) {
    return 0;
  }
  let best = -Infinity;
  for (let i = 0; i + k <= nums.length; i++) {
    let s = 0;
    for (let j = i; j < i + k; j++) {
      s += nums[j];
    }
    if (s > best) {
      best = s;
    }
  }
  return best;
}

// After: the clean version.
function maxWindowSum(numbers, windowSize) {
  if (windowSize < 1 || windowSize > numbers.length) {
    return 0;
  }
  let windowSum = 0;
  for (let index = 0; index < windowSize; index++) {
    windowSum += numbers[index];
  }
  let bestSum = windowSum;
  for (let index = windowSize; index < numbers.length; index++) {
    const entering = numbers[index];
    const leaving = numbers[index - windowSize];
    windowSum += entering - leaving;
    bestSum = Math.max(bestSum, windowSum);
  }
  return bestSum;
}

assert.deepEqual(maxWindowSum([2, 1, 5, 1, 3, 2], 3), 9);
assert.deepEqual(maxWindowSum([1, 2], 5), 0);
assert.deepEqual(maxWindowSum([-1, -2, -3], 2), -3);
assert.deepEqual(maxWindowSum([4], 1), 4);
const data = [3, -2, 7, -1, 4, 4, -9, 6];
for (let size = -1; size <= 10; size++) {
  assert.equal(maxWindowSum(data, size), bestWindowOld(data, size));
}
console.log('Solution 35: all tests passed');
```

**Approach:** Neighbouring windows share all but two numbers, so adding all k numbers again repeats work. The rolling total adds `entering` and subtracts `leaving`, so each step is O(1). This is a refactor that also improves the Big O, from O(n times k) to O(n), where n is the array length and k the window size. The guard keeps the old handling of impossible sizes. Every size from -1 to 10 is compared.

**Dry run:**

| Step | index | entering | leaving | windowSum | bestSum |
|---|---|---|---|---|---|
| first window `[2,1,5]` | n/a | n/a | n/a | 8 | 8 |
| index 3 | 3 | 1 | 2 | 7 | 8 |
| index 4 | 4 | 3 | 1 | 9 | 9 |
| index 5 | 5 | 2 | 5 | 6 | 9 |

**Time complexity:** O(n), where n is the array length (the old version was O(n * k)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** undefined

**Additional test:** `maxWindowSum([4], 1)` returns `4` (also asserted in the code above).

**Say it aloud:** "Given numbers and a window size, I return the largest sum of that many neighbours, or 0 if no window fits. I keep a running window sum, adding the entering number and removing the leaving one. That is O(n) time and O(1) extra space, down from O(n times k). I would test a window equal to the length, size 1, negative numbers and an impossible size, and I compared old and new for sizes from -1 to 10."

### Solution 36: Trim the Tree Height Function

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function hOld(n) {
  if (n !== null && n !== undefined) {
    let l = 0, r = 0;
    if (n.left !== null && n.left !== undefined) {
      l = hOld(n.left);
    }
    if (n.right !== null && n.right !== undefined) {
      r = hOld(n.right);
    }
    if (l > r) {
      return l + 1;
    } else {
      return r + 1;
    }
  } else {
    return 0;
  }
}

// After: the clean version.
function treeHeight(node) {
  if (node === null || node === undefined) {
    return 0;
  }
  return 1 + Math.max(treeHeight(node.left), treeHeight(node.right));
}

assert.deepEqual(treeHeight(null), 0);
assert.deepEqual(treeHeight({ value: 1 }), 1);
assert.deepEqual(treeHeight({ value: 1, left: { value: 2, left: { value: 3 } } }), 3);
assert.deepEqual(treeHeight({ value: 1, left: { value: 2 }, right: null }), 2);
const sampleTree = { value: 1, left: { value: 2, left: { value: 4 }, right: null }, right: { value: 3, right: { value: 5, right: { value: 6 } } } };
for (const tree of [null, undefined, { value: 1 }, sampleTree, sampleTree.left, sampleTree.right]) {
  assert.equal(treeHeight(tree), hOld(tree));
}
assert.equal(treeHeight(sampleTree), 4);
console.log('Solution 36: all tests passed');
```

**Approach:** The old code guards each child before recursing, which duplicates the missing-node rule that the function already handles at its top. Putting that rule in one base case makes the recursive call safe for any child, so the body is one line: this node counts 1, plus the taller subtree. Guard clauses first, recursion second. The comparison covers `null`, `undefined`, a lone node, a lopsided tree and its subtrees.

**Dry run:**

| Step | node | left height | right height | result |
|---|---|---|---|---|
| `{1, left: {2, left: {3}}}`, node 3 | 3 | 0 | 0 | 1 |
| node 2 | 2 | 1 | 0 | 2 |
| node 1 | 1 | 2 | 0 | 3 |

**Time complexity:** O(n), where n is the number of nodes; each is visited once.

**Space complexity:** O(h) auxiliary for the call stack, where h is the tree height.

**Edge cases:** undefined

**Additional test:** `treeHeight({ value: 1, left: { value: 2 }, right: null })` returns `2` (also asserted in the code above).

**Say it aloud:** "Given a binary tree, I return its height in nodes. A missing node has height 0, and any other node is one more than its taller child. That visits each node once, so O(n) time, and the call stack uses O(h) space for height h. I would test null, a single node, a left chain, a right chain and a balanced tree, and I compared old and new on a sample tree and its subtrees."

### Solution 37: Readable Breadth-First Hops

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function hopsOld(graph, a, b) {
  const q = [a];
  const d = [0];
  const seen = {};
  seen[a] = true;
  let h = 0;
  while (q.length > 0) {
    const cur = q.shift();
    const dist = d.shift();
    if (cur === b) {
      return dist;
    }
    for (let i = 0; i < graph[cur].length; i++) {
      const nx = graph[cur][i];
      if (seen[nx] !== true) {
        seen[nx] = true;
        q.push(nx);
        d.push(dist + 1);
      }
    }
  }
  return -1;
}

// After: the clean version.
function fewestHops(graph, start, goal) {
  const queue = [[start, 0]];
  const visited = new Set([start]);
  while (queue.length > 0) {
    const [node, hops] = queue.shift();
    if (node === goal) {
      return hops;
    }
    for (const neighbor of graph[node]) {
      if (!visited.has(neighbor)) {
        visited.add(neighbor);
        queue.push([neighbor, hops + 1]);
      }
    }
  }
  return -1;
}

assert.deepEqual(fewestHops({ A: ['B', 'C'], B: ['D'], C: ['D'], D: [] }, 'A', 'D'), 2);
assert.deepEqual(fewestHops({ A: ['B', 'C'], B: ['D'], C: ['D'], D: [] }, 'A', 'A'), 0);
assert.deepEqual(fewestHops({ A: ['B', 'C'], B: ['D'], C: ['D'], D: [] }, 'D', 'A'), -1);
assert.deepEqual(fewestHops({ A: ['B', 'C'], B: ['D'], C: ['D'], D: [] }, 'B', 'C'), -1);
const web = { A: ['B', 'C'], B: ['D'], C: ['D', 'A'], D: ['E'], E: [], F: ['A'] };
for (const from of Object.keys(web)) {
  for (const to of Object.keys(web)) {
    assert.equal(fewestHops(web, from, to), hopsOld(web, from, to));
  }
}
console.log('Solution 37: all tests passed');
```

**Approach:** The two parallel queues always change together, so they become one queue of pairs and cannot drift apart. An object with `=== true` checks becomes a `Set`, whose `has` and `add` say what they do, and the unused `h` is deleted. The order is unchanged: a node is marked visited when queued, which prevents duplicates in the queue. The double loop compares every start and goal in a graph with a cycle and an unreachable corner.

**Dry run:**

| Step | queue (node, hops) | taken | action |
|---|---|---|---|
| start A to D | (A,0) | (A,0) | not goal; queue B, C at 1 |
| next | (B,1) (C,1) | (B,1) | not goal; queue D at 2 |
| next | (C,1) (D,2) | (C,1) | D already visited |
| next | (D,2) | (D,2) | goal, return 2 |

**Time complexity:** O(V + E), where V is the number of nodes and E the number of edges (a long array's `shift` can add cost).

**Space complexity:** O(V) auxiliary for the queue and visited set.

**Edge cases:** undefined

**Additional test:** `fewestHops({ A: ['B', 'C'], B: ['D'], C: ['D'], D: [] }, 'B', 'C')` returns `-1` (also asserted in the code above).

**Say it aloud:** "Given a graph, a start and a goal, I return the fewest edges between them, or -1. I run breadth-first search with a queue of node and hop pairs, marking nodes visited as I queue them. Time is O(V plus E) and extra space is O(V). I would test start equals goal, an unreachable goal and a graph with a cycle, and I compared old and new for every pair of nodes."

### Solution 38: Replace the Magic Infinity

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function coinsOld(c, t) {
  const dp = [];
  for (let x = 0; x <= t; x++) {
    dp.push(1000000);
  }
  dp[0] = 0;
  for (let x = 1; x <= t; x++) {
    for (let i = 0; i < c.length; i++) {
      if (c[i] <= x && dp[x - c[i]] + 1 < dp[x]) {
        dp[x] = dp[x - c[i]] + 1;
      }
    }
  }
  if (dp[t] === 1000000) {
    return -1;
  }
  return dp[t];
}

// After: the clean version.
const UNREACHABLE = Infinity;

function fewestCoins(coins, target) {
  const fewestFor = new Array(target + 1).fill(UNREACHABLE);
  fewestFor[0] = 0;
  for (let amount = 1; amount <= target; amount++) {
    for (const coin of coins) {
      if (coin <= amount) {
        fewestFor[amount] = Math.min(fewestFor[amount], fewestFor[amount - coin] + 1);
      }
    }
  }
  return fewestFor[target] === UNREACHABLE ? -1 : fewestFor[target];
}

assert.deepEqual(fewestCoins([1, 2, 5], 11), 3);
assert.deepEqual(fewestCoins([2], 3), -1);
assert.deepEqual(fewestCoins([1], 0), 0);
assert.deepEqual(fewestCoins([5, 2], 6), 3);
for (const coins of [[1, 2, 5], [2], [3, 7], [4, 6, 9], []]) {
  for (let target = 0; target <= 30; target++) {
    assert.equal(fewestCoins(coins, target), coinsOld(coins, target));
  }
}
console.log('Solution 38: all tests passed');
```

**Approach:** The number 1000000 means "no way yet", so it gets a name, and `Infinity` is a better value because it cannot clash with a real answer. `Infinity + 1` is `Infinity`, which is never below another `Infinity`, so unreachable amounts stay unreachable exactly as with the big number. `for...of` reads the coins directly, and `Math.min` states the update rule. 155 combinations of coin sets and targets are compared, including no coins at all.

**Dry run:**

| Step | amount | coin | `fewestFor[amount - coin] + 1` | `fewestFor[amount]` |
|---|---|---|---|---|
| `[2,5]`, target 6 start | 0 | n/a | n/a | 0 |
| amount 2, coin 2 | 2 | 2 | 1 | 1 |
| amount 4, coin 2 | 4 | 2 | 2 | 2 |
| amount 6, coin 2 | 6 | 2 | 3 | 3 |

**Time complexity:** O(target * coins.length).

**Space complexity:** O(target) auxiliary for the table.

**Edge cases:** undefined

**Additional test:** `fewestCoins([5, 2], 6)` returns `3` (also asserted in the code above).

**Say it aloud:** "Given coin values and a target, I return the fewest coins that sum to it, or -1. A table stores the fewest coins for each amount from 0 up; each amount tries every coin that fits. Time is O(target times number of coins) and extra space is O(target). I would test target 0, an impossible target, and a case where greedy fails, and I compared old and new on many coin sets and targets."

### Solution 39: Interval Merge With Clear Names

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function mergeOld(a) {
  a.sort((x, y) => x[0] - y[0]);
  const r = [];
  for (let i = 0; i < a.length; i++) {
    if (r.length === 0) {
      r.push([a[i][0], a[i][1]]);
    } else if (a[i][0] <= r[r.length - 1][1]) {
      if (a[i][1] > r[r.length - 1][1]) {
        r[r.length - 1][1] = a[i][1];
      }
    } else {
      r.push([a[i][0], a[i][1]]);
    }
  }
  return r;
}

// After: the clean version.
function mergeIntervals(intervals) {
  const sorted = [...intervals].sort((first, second) => first[0] - second[0]);
  const merged = [];
  for (const [start, end] of sorted) {
    const last = merged[merged.length - 1];
    if (last === undefined || start > last[1]) {
      merged.push([start, end]);
    } else {
      last[1] = Math.max(last[1], end);
    }
  }
  return merged;
}

assert.deepEqual(mergeIntervals([[1, 3], [2, 6], [8, 10]]), [[1, 6], [8, 10]]);
assert.deepEqual(mergeIntervals([]), []);
assert.deepEqual(mergeIntervals([[1, 4], [4, 5]]), [[1, 5]]);
assert.deepEqual(mergeIntervals([[5, 6], [1, 2]]), [[1, 2], [5, 6]]);
const input = [[5, 6], [1, 2], [2, 3]];
assert.deepEqual(mergeIntervals(input), [[1, 3], [5, 6]]);
assert.deepEqual(input, [[5, 6], [1, 2], [2, 3]]);
for (const list of [[[1, 10], [2, 3]], [[3, 4], [1, 2], [2, 5], [7, 8]], [[1, 1]]]) {
  assert.deepEqual(mergeIntervals(list), mergeOld(list.map((pair) => [...pair])));
}
console.log('Solution 39: all tests passed');
```

**Approach:** Three uses of `r[r.length - 1]` become one named value, `last`, and the three branches shrink to two: start a new interval, or extend the last one with `Math.max`. Destructuring names `start` and `end` instead of `a[i][0]` and `a[i][1]`. The input is sorted as a copy, so the caller's array order survives, which the assertion on `input` proves. Comparisons give the old function copies because it would reorder them.

**Dry run:**

| Step | start, end | `last` | action | merged |
|---|---|---|---|---|
| `[[1,3],[2,6],[8,10]]`, `[1,3]` | 1, 3 | none | push | `[1,3]` |
| `[2,6]` | 2, 6 | `[1,3]` | `2 > 3` no, `max(3,6)` | `[1,6]` |
| `[8,10]` | 8, 10 | `[1,6]` | `8 > 6` yes, push | `[1,6] [8,10]` |

**Time complexity:** O(n log n) for sorting, where n is the number of intervals; the merge pass is O(n).

**Space complexity:** O(n) auxiliary for the copy and the result.

**Edge cases:** undefined

**Additional test:** `mergeIntervals([[5, 6], [1, 2]])` returns `[[1, 2], [5, 6]]` (also asserted in the code above).

**Say it aloud:** "Given intervals, I return them merged, sorted by start. I sort a copy, then walk once, either starting a new interval or stretching the last one to the larger end. Time is O(n log n) for the sort and extra space is O(n). I would test empty input, touching intervals, a fully contained interval and an unsorted input, and I checked that the caller's array is unchanged."

### Solution 40: Prefix Sums Instead of Rescans

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function rangeAnswersOld(nums, queries) {
  const out = [];
  for (let q = 0; q < queries.length; q++) {
    let s = 0;
    for (let i = queries[q][0]; i <= queries[q][1]; i++) {
      s += nums[i];
    }
    out.push(s);
  }
  return out;
}

// After: the clean version.
function buildPrefixSums(numbers) {
  const prefix = [0];
  for (const value of numbers) {
    prefix.push(prefix[prefix.length - 1] + value);
  }
  return prefix;
}

function answerRangeSums(numbers, queries) {
  const prefix = buildPrefixSums(numbers);
  const answers = [];
  for (const [left, right] of queries) {
    answers.push(prefix[right + 1] - prefix[left]);
  }
  return answers;
}

assert.deepEqual(answerRangeSums([2, 4, 6, 8], [[0, 1], [1, 3], [2, 2]]), [6, 18, 6]);
assert.deepEqual(answerRangeSums([5], [[0, 0]]), [5]);
assert.deepEqual(answerRangeSums([1, 2, 3], []), []);
assert.deepEqual(answerRangeSums([-1, 1, -1, 1], [[0, 3], [1, 2]]), [0, 0]);
assert.deepEqual(buildPrefixSums([3, 1, 4]), [0, 3, 4, 8]);
const data = [3, -1, 4, 1, -5, 9, 2];
const allQueries = [];
for (let left = 0; left < data.length; left++) {
  for (let right = left; right < data.length; right++) {
    allQueries.push([left, right]);
  }
}
assert.deepEqual(answerRangeSums(data, allQueries), rangeAnswersOld(data, allQueries));
console.log('Solution 40: all tests passed');
```

**Approach:** The old code redoes the same additions for overlapping queries: about n per query. The prefix table holds every running total once. A range sum is then the total up to `right` minus the total before `left`, so each query is O(1). Naming the table helper explains the idea, and its first entry, 0, makes ranges that start at index 0 work without a special case. All 28 possible ranges of a 7-number array are compared.

**Dry run:**

| Step | prefix (for `[2,4,6,8]`) | query | calculation | answer |
|---|---|---|---|---|
| build | `[0, 2, 6, 12, 20]` | n/a | n/a | n/a |
| `[0, 1]` | same | left 0, right 1 | `prefix[2] - prefix[0]` = 6 - 0 | 6 |
| `[1, 3]` | same | left 1, right 3 | `prefix[4] - prefix[1]` = 20 - 2 | 18 |
| `[2, 2]` | same | left 2, right 2 | `prefix[3] - prefix[2]` = 12 - 6 | 6 |

**Time complexity:** O(n + q), where n is the array length and q the number of queries (the old version was O(n * q)).

**Space complexity:** O(n) auxiliary for the prefix table, plus O(q) for the answers.

**Edge cases:** undefined

**Additional test:** `answerRangeSums([-1, 1, -1, 1], [[0, 3], [1, 2]])` returns `[0, 0]` (also asserted in the code above).

**Say it aloud:** "Given numbers and range queries, I return each range's sum. I build running totals once, then answer each query as a difference of two totals. Time is O(n plus q) instead of O(n times q), and extra space is O(n). I would test a one-element range, a range from index 0, negative numbers and no queries, and I compared old and new on all possible ranges of a sample."

### Solution 41: Pair Search Without Rescanning

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function pairOld(nums, target) {
  for (let i = 0; i < nums.length; i++) {
    for (let j = 0; j < nums.length; j++) {
      if (i !== j && nums[i] + nums[j] === target) {
        return true;
      }
    }
  }
  return false;
}

// After: the clean version.
function hasPairWithSum(numbers, target) {
  const seen = new Set();
  for (const value of numbers) {
    const partner = target - value;
    if (seen.has(partner)) {
      return true;
    }
    seen.add(value);
  }
  return false;
}

assert.deepEqual(hasPairWithSum([2, 7, 11, 15], 9), true);
assert.deepEqual(hasPairWithSum([3], 6), false);
assert.deepEqual(hasPairWithSum([3, 3], 6), true);
assert.deepEqual(hasPairWithSum([1, 2], 10), false);
for (const list of [[], [5], [5, 5], [1, 4, 6], [-2, 2], [0, 0], [10, 20, 30]]) {
  for (const target of [-4, 0, 4, 10, 50]) {
    assert.equal(hasPairWithSum(list, target), pairOld(list, target));
  }
}
console.log('Solution 41: all tests passed');
```

**Approach:** The pair `(value, partner)` adds to the target exactly when `partner = target - value`, so for each number we only need to know whether its partner appeared earlier. Recording the current value *after* the check prevents a number from pairing with itself, while two equal values still pair. This changes the structure and the Big O: from comparing all pairs to one pass. 35 list and target combinations are compared, including `[5]` and `[5, 5]`.

**Dry run:**

| Step | value | partner | `seen` before | result |
|---|---|---|---|---|
| `[2,7,11,15]`, 9: first | 2 | 7 | {} | not seen, add 2 |
| second | 7 | 2 | {2} | seen, return `true` |

**Time complexity:** O(n) on average, where n is the array length (the old version was O(n^2)).

**Space complexity:** O(n) auxiliary for the Set (the old version was O(1)).

**Edge cases:** undefined

**Additional test:** `hasPairWithSum([1, 2], 10)` returns `false` (also asserted in the code above).

**Say it aloud:** "Given numbers and a target, I return whether two different positions add up to it. For each number I check whether its complement was already seen, then record the number. That is O(n) time on average with O(n) extra space, trading memory for speed over the O(n squared) pair scan. I would test empty input, a single number, equal pair members and no pair, and I compared old and new on 35 cases."

### Solution 42: Group by a Key, Not by Rescanning

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function groupOld(words) {
  const groups = [];
  const used = [];
  for (let i = 0; i < words.length; i++) {
    used.push(false);
  }
  for (let i = 0; i < words.length; i++) {
    if (used[i]) {
      continue;
    }
    const g = [words[i]];
    used[i] = true;
    for (let j = i + 1; j < words.length; j++) {
      if (!used[j] && words[j].split('').sort().join('') === words[i].split('').sort().join('')) {
        g.push(words[j]);
        used[j] = true;
      }
    }
    groups.push(g);
  }
  return groups;
}

// After: the clean version.
function sortedLetters(word) {
  return word.split('').sort().join('');
}

function groupAnagrams(words) {
  const groupsByKey = new Map();
  for (const word of words) {
    const key = sortedLetters(word);
    if (!groupsByKey.has(key)) {
      groupsByKey.set(key, []);
    }
    groupsByKey.get(key).push(word);
  }
  return [...groupsByKey.values()];
}

assert.deepEqual(groupAnagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']), [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]);
assert.deepEqual(groupAnagrams([]), []);
assert.deepEqual(groupAnagrams(['a']), [['a']]);
assert.deepEqual(groupAnagrams(['ab', 'ba', 'ab']), [['ab', 'ba', 'ab']]);
assert.equal(sortedLetters('tea'), 'aet');
for (const list of [['', ''], ['abc', 'cab', 'x', 'bca', 'x'], ['listen', 'silent', 'enlist', 'google', 'gogole']]) {
  assert.deepEqual(groupAnagrams(list), groupOld(list));
}
console.log('Solution 42: all tests passed');
```

**Approach:** The old code sorts each word's letters many times and tracks `used` positions, doing roughly n squared sorts. Two words are anagrams exactly when their sorted letters are equal, so the sorted letters make a **key** that can be computed once per word. A `Map` collects words under their key and remembers the order keys first appeared, so the group order matches the old output. `used` is no longer needed.

**Dry run:**

| Step | word | key | `groupsByKey` after |
|---|---|---|---|
| 1 | eat | aet | aet: [eat] |
| 2 | tea | aet | aet: [eat, tea] |
| 3 | tan | ant | aet: [eat, tea]; ant: [tan] |
| 4 | ate | aet | aet: [eat, tea, ate]; ant: [tan] |

**Time complexity:** O(n * L log L), where n is the number of words and L the longest word (the old version also re-sorted words inside the pair loop, about n^2 sorts).

**Space complexity:** O(n * L) auxiliary for the keys and groups.

**Edge cases:** undefined

**Additional test:** `groupAnagrams(['ab', 'ba', 'ab'])` returns `[['ab', 'ba', 'ab']]` (also asserted in the code above).

**Say it aloud:** "Given words, I group the ones that are anagrams, in order of first appearance. Sorted letters are the same for all anagrams, so I use them as a Map key and collect the words under it. Time is O(n times L log L) for n words of length up to L, and extra space is O(n times L). I would test empty input, a single word, repeated words and empty strings, and I compared old and new on all of those."

### Solution 43: Cut the Long Order Processor

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function processOld(orders) {
  let total = 0;
  let count = 0;
  const problems = [];
  for (let i = 0; i < orders.length; i++) {
    const o = orders[i];
    if (!o || typeof o.qty !== 'number' || o.qty <= 0 || typeof o.price !== 'number' || o.price < 0) {
      problems.push('order ' + i + ' is invalid');
      continue;
    }
    let line = o.qty * o.price;
    if (o.qty >= 10) {
      line = line * 0.9;
    }
    total = total + line;
    count = count + 1;
  }
  return { total: total, count: count, problems: problems };
}

// After: the clean version.
const BULK_QUANTITY = 10;
const BULK_FACTOR = 0.9;

function isValidOrder(order) {
  return Boolean(order) && typeof order.qty === 'number' && order.qty > 0
    && typeof order.price === 'number' && order.price >= 0;
}

function lineTotal(order) {
  const line = order.qty * order.price;
  return order.qty >= BULK_QUANTITY ? line * BULK_FACTOR : line;
}

function processOrders(orders) {
  let total = 0;
  let count = 0;
  const problems = [];
  orders.forEach((order, index) => {
    if (!isValidOrder(order)) {
      problems.push(`order ${index} is invalid`);
      return;
    }
    total += lineTotal(order);
    count += 1;
  });
  return { total, count, problems };
}

assert.deepEqual(processOrders([{ qty: 2, price: 5 }, { qty: 10, price: 2 }, { qty: 0, price: 1 }]), { total: 28, count: 2, problems: ['order 2 is invalid'] });
assert.deepEqual(processOrders([]), { total: 0, count: 0, problems: [] });
assert.deepEqual(processOrders([null]), { total: 0, count: 0, problems: ['order 0 is invalid'] });
assert.deepEqual(processOrders([{ qty: 1, price: 0 }]), { total: 0, count: 1, problems: [] });
const mixed = [{ qty: 3, price: 1.5 }, { qty: 12, price: 4.25 }, undefined, { qty: 'x', price: 2 }, { qty: 1, price: -1 }, 7, { qty: 10, price: 0.1 }];
assert.deepEqual(processOrders(mixed), processOld(mixed));
assert.equal(lineTotal({ qty: 10, price: 1 }), 9);
console.log('Solution 43: all tests passed');
```

**Approach:** The loop body held three decisions: is the order valid, what does one line cost, and how are results combined. Each now has a function named for it, and the discount numbers have names. `processOrders` reads as a summary. The arithmetic order is unchanged (`qty * price`, then the discount, then added to the total), so even decimal totals match exactly. The mixed list includes `undefined`, text, a negative price and a number that is not an object.

**Dry run:**

| Step | index | order | valid | line | total | count |
|---|---|---|---|---|---|---|
| start | n/a | n/a | n/a | n/a | 0 | 0 |
| 0 | 0 | `{qty 2, price 5}` | yes | 10 | 10 | 1 |
| 1 | 1 | `{qty 10, price 2}` | yes | 20 * 0.9 = 18 | 28 | 2 |
| 2 | 2 | `{qty 0, price 1}` | no | n/a | 28 | 2 |

**Time complexity:** O(n), where n is the number of orders.

**Space complexity:** O(m) auxiliary, where m is the number of invalid orders (the message list).

**Edge cases:** undefined

**Additional test:** `processOrders([{ qty: 1, price: 0 }])` returns `{ total: 0, count: 1, problems: [] }` (also asserted in the code above).

**Say it aloud:** "Given a list of orders, I return the total of valid ones, how many were valid and a message for each invalid one. I split the work into a validity check, a line price and the loop that combines them. Time is O(n) and extra space is O(m) for m problem messages. I would test an empty list, null entries, quantity 10 exactly and a zero price, and I compared old and new on a mixed list."

### Solution 44: Transitions as Data

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function nextOld(state, event) {
  if (state === 'new') {
    if (event === 'pay') {
      return 'paid';
    } else if (event === 'cancel') {
      return 'cancelled';
    } else {
      return state;
    }
  } else if (state === 'paid') {
    if (event === 'ship') {
      return 'shipped';
    } else if (event === 'refund') {
      return 'refunded';
    } else {
      return state;
    }
  } else if (state === 'shipped') {
    if (event === 'deliver') {
      return 'delivered';
    } else {
      return state;
    }
  } else {
    return state;
  }
}

// After: the clean version.
const TRANSITIONS = {
  new: { pay: 'paid', cancel: 'cancelled' },
  paid: { ship: 'shipped', refund: 'refunded' },
  shipped: { deliver: 'delivered' },
};

function nextState(state, event) {
  const allowedEvents = TRANSITIONS.hasOwnProperty(state) ? TRANSITIONS[state] : {};
  return allowedEvents.hasOwnProperty(event) ? allowedEvents[event] : state;
}

assert.deepEqual(nextState('new', 'pay'), 'paid');
assert.deepEqual(nextState('paid', 'cancel'), 'paid');
assert.deepEqual(nextState('shipped', 'deliver'), 'delivered');
assert.deepEqual(nextState('toString', 'pay'), 'toString');
const states = ['new', 'paid', 'shipped', 'delivered', 'cancelled', 'refunded', 'toString', 'constructor', ''];
const events = ['pay', 'cancel', 'ship', 'refund', 'deliver', 'toString', 'hasOwnProperty', ''];
for (const state of states) {
  for (const event of events) {
    assert.equal(nextState(state, event), nextOld(state, event));
  }
}
console.log('Solution 44: all tests passed');
```

**Approach:** The ladder mixes the rules (which state and event lead where) with the logic (look it up). The table holds the rules, so adding a state or an event is one line. Plain objects inherit names like `toString`, so a plain lookup `TRANSITIONS[state]` would return a function for the state `'toString'` and break the later lookup. `hasOwnProperty` asks only about the table's own keys. The nested loops compare 72 state and event combinations, including the troublemakers.

**Dry run:**

| Step | call | row found | result |
|---|---|---|---|
| 1 | `nextState('shipped', 'deliver')` | `{ deliver: 'delivered' }` | `'delivered'` |
| 2 | `nextState('paid', 'cancel')` | `{ ship, refund }`, no `cancel` | `'paid'` |
| 3 | `nextState('toString', 'pay')` | none (not an own key), `{}` | `'toString'` |

**Time complexity:** O(1) per call.

**Space complexity:** O(1) auxiliary; the table is fixed.

**Edge cases:** undefined

**Additional test:** `nextState('toString', 'pay')` returns `'toString'` (also asserted in the code above).

**Say it aloud:** "Given a state and an event, I return the next state, or the same state when the event does not apply. I store the allowed transitions in a nested table and look up the state, then the event, using own-property checks. Each call is O(1) time and O(1) extra space. I would test an allowed move, a forbidden event, an unknown state and names like toString, and I compared old and new on 72 combinations."

### Solution 45: Command Handlers in a Table

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function runOld(line) {
  const words = line.split(' ');
  const cmd = words[0];
  if (cmd === 'add') {
    return Number(words[1]) + Number(words[2]);
  } else if (cmd === 'neg') {
    return -Number(words[1]);
  } else if (cmd === 'max') {
    const nums = [];
    for (let i = 1; i < words.length; i++) {
      nums.push(Number(words[i]));
    }
    return Math.max(...nums);
  } else {
    return 'unknown command';
  }
}

// After: the clean version.
const HANDLERS = {
  add: ([first, second]) => first + second,
  neg: ([first]) => -first,
  max: (numbers) => Math.max(...numbers),
};

function runCommand(line) {
  const [name, ...argumentWords] = line.split(' ');
  if (!HANDLERS.hasOwnProperty(name)) {
    return 'unknown command';
  }
  return HANDLERS[name](argumentWords.map(Number));
}

assert.deepEqual(runCommand('add 2 3'), 5);
assert.deepEqual(runCommand('neg 4'), -4);
assert.deepEqual(runCommand('max 3 9 4'), 9);
assert.deepEqual(runCommand('dance'), 'unknown command');
for (const line of ['add 1 2', 'add 1', 'neg', 'neg 5', 'max', 'max 1', 'max -1 -5', 'toString 1', '', 'ADD 1 2', 'add  1 2']) {
  assert.equal(runCommand(line), runOld(line));
}
console.log('Solution 45: all tests passed');
```

**Approach:** Each branch has a name and some work. Putting the work in a table of functions makes the lookup uniform: split once, convert the arguments once, then call the handler found by name. A new command is one new entry. `hasOwnProperty` stops names such as `'toString'` from matching inherited methods. Missing arguments give the same `NaN` or `-Infinity` results as before because the conversion and arithmetic are the same, which the comparison confirms.

**Dry run:**

| Step | detail | value |
|---|---|---|
| 1 | `'max 3 9 4'.split(' ')` | `['max', '3', '9', '4']` |
| 2 | `name`, `argumentWords` | `'max'`, `['3', '9', '4']` |
| 3 | `HANDLERS` has own `max` | yes |
| 4 | `Math.max(...[3, 9, 4])` | 9 |

**Time complexity:** O(w), where w is the number of words in the line.

**Space complexity:** O(w) auxiliary for the converted arguments.

**Edge cases:** undefined

**Additional test:** `runCommand('dance')` returns `'unknown command'` (also asserted in the code above).

**Say it aloud:** "Given a command line, I run the named command on its numbers, or report an unknown command. I split the line, convert the arguments to numbers, and look the name up in a table of handler functions. Time and extra space are O(w) for w words. I would test each command, a missing argument, an empty line and inherited names like toString, and I compared old and new on eleven lines."

### Solution 46: Return the Count, Drop the Global

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
let counter = 0;

function walkOld(nums, i, sum, target) {
  if (i === nums.length) {
    if (sum === target) {
      counter++;
    }
    return;
  }
  walkOld(nums, i + 1, sum + nums[i], target);
  walkOld(nums, i + 1, sum, target);
}

function countSubsetsOld(nums, target) {
  counter = 0;
  walkOld(nums, 0, 0, target);
  return counter;
}

// After: the clean version.
function countSubsetsWithSum(numbers, target) {
  function countFrom(index, sum) {
    if (index === numbers.length) {
      return sum === target ? 1 : 0;
    }
    const takingIt = countFrom(index + 1, sum + numbers[index]);
    const skippingIt = countFrom(index + 1, sum);
    return takingIt + skippingIt;
  }
  return countFrom(0, 0);
}

assert.deepEqual(countSubsetsWithSum([1, 2, 3], 3), 2);
assert.deepEqual(countSubsetsWithSum([1, 1], 1), 2);
assert.deepEqual(countSubsetsWithSum([], 0), 1);
assert.deepEqual(countSubsetsWithSum([2, 4, 6], 5), 0);
const sample = [3, 1, 4, 1, 5, 9];
for (let target = -1; target <= 24; target++) {
  assert.equal(countSubsetsWithSum(sample, target), countSubsetsOld(sample, target));
}
assert.deepEqual(sample, [3, 1, 4, 1, 5, 9]);
console.log('Solution 46: all tests passed');
```

**Approach:** The old version hides its answer in `counter`, a variable that lives outside the function. Any other code that touches it, or a second call that runs while another is unfinished, would corrupt the count. In the new version every call hands its count back to its caller: the total is the count for "take this number" plus the count for "skip it". The helper sits inside, so it can read `numbers` and `target` without extra parameters. Comparing every target from -1 to 24 checks all branches.

**Dry run:**

| Step | call | result |
|---|---|---|
| `[1, 1]`, target 1 | `countFrom(0, 0)` | needs (1,1) and (1,0) |
| left half | `countFrom(1, 1)` | `(2,2)` gives 0, `(2,1)` gives 1, so 1 |
| right half | `countFrom(1, 0)` | `(2,1)` gives 1, `(2,0)` gives 0, so 1 |
| combine | `1 + 1` | 2 |

**Time complexity:** O(2^n), where n is the number of numbers (every number is taken or skipped).

**Space complexity:** O(n) auxiliary for the recursion depth.

**Edge cases:** undefined

**Additional test:** `countSubsetsWithSum([2, 4, 6], 5)` returns `0` (also asserted in the code above).

**Say it aloud:** "Given numbers and a target, I count the selections that add up to the target. At each position I either take the number or skip it, and the count is the sum of both branches; the recursion returns the count instead of using a global. Time is O(2 to the n) and extra space is O(n) for the call stack. I would test an empty list, zero target, duplicates and no solution, and I compared old and new on every target from -1 to 24."

### Solution 47: Name the Matrix Rotation Indexes

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function rotOld(m) {
  const n = m.length;
  const r = [];
  for (let a = 0; a < n; a++) {
    const row = [];
    for (let b = 0; b < n; b++) {
      row.push(m[n - 1 - b][a]);
    }
    r.push(row);
  }
  return r;
}

// After: the clean version.
function columnBottomToTop(matrix, columnIndex) {
  const values = [];
  for (let rowIndex = matrix.length - 1; rowIndex >= 0; rowIndex--) {
    values.push(matrix[rowIndex][columnIndex]);
  }
  return values;
}

function rotateClockwise(matrix) {
  const rotated = [];
  for (let columnIndex = 0; columnIndex < matrix.length; columnIndex++) {
    rotated.push(columnBottomToTop(matrix, columnIndex));
  }
  return rotated;
}

assert.deepEqual(rotateClockwise([[1, 2], [3, 4]]), [[3, 1], [4, 2]]);
assert.deepEqual(rotateClockwise([[5]]), [[5]]);
assert.deepEqual(rotateClockwise([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), [[7, 4, 1], [8, 5, 2], [9, 6, 3]]);
assert.deepEqual(rotateClockwise([]), []);
const grid = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]];
assert.deepEqual(rotateClockwise(grid), rotOld(grid));
assert.deepEqual(grid[0], [1, 2, 3, 4]);
assert.deepEqual(columnBottomToTop([[1, 2], [3, 4]], 1), [4, 2]);
assert.deepEqual(rotateClockwise(rotateClockwise(rotateClockwise(rotateClockwise(grid)))), grid);
console.log('Solution 47: all tests passed');
```

**Approach:** `m[n - 1 - b][a]` says: row `a` of the answer takes, for each `b`, the element in column `a` of row `n - 1 - b`. Read as a story, that is "column `a`, walking up from the last row". A helper with that name replaces the arithmetic, and the outer loop becomes "for each column, make a row". The fourth assertion rotates four times and checks that the grid returns to itself, a sanity check that needs no reference function.

**Dry run:**

| Step | columnIndex | rows read (bottom to top) | new row |
|---|---|---|---|
| `[[1,2],[3,4]]` column 0 | 0 | row 1 then row 0 | `[3, 1]` |
| column 1 | 1 | row 1 then row 0 | `[4, 2]` |
| result | n/a | n/a | `[[3, 1], [4, 2]]` |

**Time complexity:** O(n^2), where n is the side length: every cell is copied once.

**Space complexity:** O(n^2) auxiliary for the new matrix.

**Edge cases:** undefined

**Additional test:** `rotateClockwise([])` returns `[]` (also asserted in the code above).

**Say it aloud:** "Given a square matrix, I return it rotated 90 degrees clockwise as a new matrix. Each new row is an old column read from bottom to top. That copies each cell once, so O(n squared) time and O(n squared) extra space for side length n. I would test an empty matrix, a single cell, two by two and four rotations returning the start, and I compared old and new on a four by four grid."

### Solution 48: Wrap Text Without Flags

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function wrapOld(text, width) {
  const words = text.split(' ');
  const lines = [];
  let cur = '';
  let first = true;
  for (let i = 0; i < words.length; i++) {
    if (first) {
      cur = words[i];
      first = false;
    } else if (cur.length + 1 + words[i].length <= width) {
      cur = cur + ' ' + words[i];
    } else {
      lines.push(cur);
      cur = words[i];
    }
  }
  if (first === false) {
    lines.push(cur);
  }
  return lines;
}

// After: the clean version.
function wrapText(text, width) {
  const lines = [];
  for (const word of text.split(' ')) {
    const lastIndex = lines.length - 1;
    const fitsOnLastLine = lines.length > 0 && lines[lastIndex].length + 1 + word.length <= width;
    if (fitsOnLastLine) {
      lines[lastIndex] += ' ' + word;
    } else {
      lines.push(word);
    }
  }
  return lines;
}

assert.deepEqual(wrapText('the quick brown fox', 10), ['the quick', 'brown fox']);
assert.deepEqual(wrapText('hello', 3), ['hello']);
assert.deepEqual(wrapText('', 5), ['']);
assert.deepEqual(wrapText('a b c d', 3), ['a b', 'c d']);
for (const text of ['one', 'a bb ccc dddd', 'aa bb cc dd ee', 'longword a', 'x  y']) {
  for (const width of [0, 1, 2, 3, 5, 8, 20]) {
    assert.deepEqual(wrapText(text, width), wrapOld(text, width));
  }
}
console.log('Solution 48: all tests passed');
```

**Approach:** The `first` flag and the separate `cur` exist only to remember "the line being built". That line is simply the last element of `lines`, so the new loop checks whether the word fits after it, then either extends it or starts a new one. The final push disappears, because the working line is already in the array. A guard for an empty `lines` array replaces the flag. The nested loops compare 35 text and width combinations, including a double space.

**Dry run:**

| Step | word | `lines` before | fits? | `lines` after |
|---|---|---|---|---|
| `'a b c d'`, width 3: a | a | [] | no lines yet | [a] |
| b | b | [a] | `1+1+1 <= 3` yes | [a b] |
| c | c | [a b] | `3+1+1 <= 3` no | [a b, c] |
| d | d | [a b, c] | `1+1+1 <= 3` yes | [a b, c d] |

**Time complexity:** O(L), where L is the length of the text.

**Space complexity:** O(L) auxiliary for the lines.

**Edge cases:** undefined

**Additional test:** `wrapText('a b c d', 3)` returns `['a b', 'c d']` (also asserted in the code above).

**Say it aloud:** "Given text and a width, I return lines of whole words no longer than the width, except words that are longer on their own. I keep the lines in an array and treat the last one as the line being built: extend it if the next word fits, otherwise start a new line. Time and extra space are O(L) for text length L. I would test empty text, one long word, an exact fit and a double space, and I compared old and new on 35 combinations."

### Solution 49: Tidy a Small Class

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
class Acct {
  constructor(o) {
    this.o = o;
    this.b = 0;
    this.h = [];
  }

  dep(x) {
    if (typeof x !== 'number' || x <= 0) {
      throw new Error('bad amount');
    }
    this.b = this.b + x;
    this.h.push('dep ' + x);
  }

  wd(x) {
    if (typeof x !== 'number' || x <= 0) {
      throw new Error('bad amount');
    }
    if (x > this.b) {
      throw new Error('insufficient funds');
    }
    this.b = this.b - x;
    this.h.push('wd ' + x);
  }
}

// After: the clean version.
function assertValidAmount(amount) {
  if (typeof amount !== 'number' || amount <= 0) {
    throw new Error('bad amount');
  }
}

class BankAccount {
  constructor(owner) {
    this.owner = owner;
    this.balance = 0;
    this.history = [];
  }

  deposit(amount) {
    assertValidAmount(amount);
    this.balance += amount;
    this.history.push(`dep ${amount}`);
  }

  withdraw(amount) {
    assertValidAmount(amount);
    if (amount > this.balance) {
      throw new Error('insufficient funds');
    }
    this.balance -= amount;
    this.history.push(`wd ${amount}`);
  }
}

assert.deepEqual(new BankAccount('Ann').balance, 0);
assert.deepEqual((() => { const a = new BankAccount('Ann'); a.deposit(50); a.withdraw(20); return a.balance; })(), 30);
assert.deepEqual((() => { const a = new BankAccount('Ann'); a.deposit(50); return a.history; })(), ['dep 50']);
assert.deepEqual((() => { const a = new BankAccount('Bo'); a.deposit(5); a.withdraw(2); a.withdraw(1); return a.history.join(); })(), 'dep 5,wd 2,wd 1');
const oldAccount = new Acct('Cy');
const newAccount = new BankAccount('Cy');
for (const [method, amount] of [['deposit', 40], ['withdraw', 15], ['deposit', 2.5], ['withdraw', 100], ['withdraw', 0], ['deposit', '7'], ['withdraw', 27.5]]) {
  const oldMethod = method === 'deposit' ? 'dep' : 'wd';
  let oldError = null;
  let newError = null;
  try { oldAccount[oldMethod](amount); } catch (error) { oldError = error.message; }
  try { newAccount[method](amount); } catch (error) { newError = error.message; }
  assert.equal(newError, oldError);
  assert.equal(newAccount.balance, oldAccount.b);
  assert.deepEqual(newAccount.history, oldAccount.h);
}
assert.equal(newAccount.owner, oldAccount.o);
console.log('Solution 49: all tests passed');
```

**Approach:** The single-letter fields become `owner`, `balance` and `history`, so every method reads like a sentence. The amount check was pasted twice, so it moves into `assertValidAmount`, and a change to the rule happens in one place. Order matters: the amount is checked before the balance, exactly as before, and nothing is changed before a check can throw, so a failed call leaves the account unchanged. The script applies the same seven actions, including bad ones, to both classes and compares errors, balance and history after each.

**Dry run:**

| Step | action | balance | history |
|---|---|---|---|
| new | `new BankAccount('Ann')` | 0 | `[]` |
| 1 | `deposit(50)` | 50 | `['dep 50']` |
| 2 | `withdraw(20)` | 30 | `['dep 50', 'wd 20']` |
| 3 | `withdraw(100)`: throws `'insufficient funds'` | 30 | unchanged |

**Time complexity:** O(1) per method call.

**Space complexity:** O(h) for h history entries; O(1) auxiliary per call.

**Edge cases:** undefined

**Additional test:** `(() => { const a = new BankAccount('Bo'); a.deposit(5); a.withdraw(2); a.withdraw(1); return a.history.join(); })()` returns `'dep 5,wd 2,wd 1'` (also asserted in the code above).

**Say it aloud:** "I am given a small account class and I keep its behaviour: deposits and withdrawals update a balance and a history, and bad input throws. I renamed the fields, moved the repeated amount check into one helper and kept the order of checks. Each call is O(1). I would test a deposit, a withdrawal, an invalid amount and an overdraft, and I ran the same actions on the old and new classes and compared everything."

### Solution 50: Refactor Then Explain Aloud

```js
const assert = require('node:assert/strict');

// Before: the messy version, kept only as the reference.
function lurOld(s) {
  let best = 0;
  for (let i = 0; i < s.length; i++) {
    let seen = '';
    let len = 0;
    for (let j = i; j < s.length; j++) {
      if (seen.indexOf(s[j]) !== -1) {
        break;
      }
      seen = seen + s[j];
      len++;
    }
    if (len > best) {
      best = len;
    }
  }
  return best;
}

// After: the clean version.
function longestUniqueRun(text) {
  const lastSeenAt = new Map();
  let windowStart = 0;
  let longest = 0;
  for (let index = 0; index < text.length; index++) {
    const character = text[index];
    if (lastSeenAt.has(character) && lastSeenAt.get(character) >= windowStart) {
      windowStart = lastSeenAt.get(character) + 1;
    }
    lastSeenAt.set(character, index);
    longest = Math.max(longest, index - windowStart + 1);
  }
  return longest;
}

assert.deepEqual(longestUniqueRun('abcabcbb'), 3);
assert.deepEqual(longestUniqueRun('bbbb'), 1);
assert.deepEqual(longestUniqueRun(''), 0);
assert.deepEqual(longestUniqueRun('pwwkew'), 3);
for (const text of ['abba', 'dvdf', 'a', 'aab', 'tmmzuxt', 'abcdefg', 'anviaj', ' ', 'au']) {
  assert.equal(longestUniqueRun(text), lurOld(text));
}
console.log('Solution 50: all tests passed');
```

**Approach:** The old code restarts from every position and rebuilds a string, so it can do about n squared character checks. The window `windowStart..index` always holds all-different characters. A repeated character can only be one that was last seen inside the window, so the start jumps just past that earlier copy. The `>= windowStart` test matters: an old position left of the window must be ignored, as in `'abba'`. Each index is handled once.

**Dry run:**

| Step | index | character | `windowStart` | window length | `longest` |
|---|---|---|---|---|---|
| `'abca'`, a | 0 | a | 0 | 1 | 1 |
| b | 1 | b | 0 | 2 | 2 |
| c | 2 | c | 0 | 3 | 3 |
| a repeats at 0, so start becomes 1 | 3 | a | 1 | 3 | 3 |

**Time complexity:** O(n) on average, where n is the text length (the old version was O(n^2)).

**Space complexity:** O(k) auxiliary for k distinct characters.

**Edge cases:** undefined

**Additional test:** `longestUniqueRun('pwwkew')` returns `3` (also asserted in the code above).

**Say it aloud:** "Given a string, I return the length of its longest run of different characters. I slide a window across the string; when a character repeats inside the window, I move the start just past its previous position, and I track the longest window. That is O(n) time and O(k) extra space for k distinct characters, instead of O(n squared). I would test empty text, all equal characters, a repeat that is outside the window like abba, and a long unique text. I kept the behaviour the same by comparing the old and new versions on these inputs."
