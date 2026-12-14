# Conditional Statements: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 1**
> **Prerequisites:** [Strings and Template Literals](../05-strings-and-template-literals/lesson.md) and the four lessons before it (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Write `if`, `if / else` and `else if` chains, and say which single block runs for a given input.
- Turn English ("at least", "more than", "between ... inclusive") into the right comparison, and test **just below, on and just above** every boundary.
- Combine conditions with `&&`, `||`, `!` and parentheses, and check them with a truth table.
- Order the questions of a chain so earlier "no" answers carry forward, and know when separate `if` statements are the right tool.
- Use **guard clauses** and early `return` to keep code flat, and flatten a nested pyramid.
- Write a `switch` with `break`, stacked cases and `default`, knowing that it compares with `===`.
- Choose between `if / else`, the ternary operator and `switch`.
- Predict which values are truthy or falsy as conditions, and avoid the "zero is a real value" trap.
- Spot the classic bugs: `=` for `===`, chained comparisons, off-by-one boundaries, a missing `break`.
- Use decisions the way algorithms do: largest-so-far, compare-and-swap, three-way comparison, halving a range, validating dates.

## The concept in brief

A **condition** is a yes-or-no question (an expression that works out to `true` or `false`). `if` runs a block only when the answer is yes, `else` supplies the other path, and an **else-if chain** asks questions from the top and runs only the first block that says yes, so the order of the questions is part of the logic. `&&` (and), `||` (or) and `!` (not) combine questions. A **guard clause** turns an unwanted case away early with `return`. `switch` compares one value with exact options. The ternary operator chooses between two values. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
if (condition) { ... }                      run the block only when the condition is true
if (c1) { ... } else if (c2) { ... } else { ... }
                                            the first block whose condition is true runs; the rest are skipped
a && b      a || b      !a                  and, or, not (! first, then &&, then ||; use parentheses)
condition ? valueIfTrue : valueIfFalse      choose one of two values
switch (value) {                            exact matches with ===
  case x: ...; break;                       break (or return) stops the fall-through
  default: ...                              when nothing matched
}
return value;                               hand back the answer and leave the function at once
```

Rules that cause most bugs:

- Ask with `===`, never `=`. Write a range as two comparisons: `x >= 1 && x <= 10`, never `1 <= x <= 10`.
- "At least" is `>=`, "more than" is `>`, "at most" is `<=`, "fewer than" is `<`. Test the boundary value itself.
- A chain with no final `else` can run no block at all. In a function, make sure every path ends in a `return`, or the function hands back `undefined`.
- Always write the braces `{ }`, and never put a `;` right after the `)` of an `if`.

**The practice template** is explained in [the first lesson, section C9](../01-values-and-variables/lesson.md#c9-the-practice-template-a-fill-in-the-blank-box): each problem gives a function with a `TODO` body, and you write your code between its curly braces and `return` the answer. **Checking your work:** save the function in a new file, put `const assert = require('node:assert/strict');` at the top, and write one `assert.equal(...)` line per example. Silence means every check passed. An `undefined !== ...` message usually means a path with no `return`.

## Worked examples

### Worked Example 1: Wind Warning

**Restate the task.** A weather station turns a wind speed into a warning word: below 20 km/h is `calm`, 20 to 49 is `breezy`, 50 to 89 is `gale`, and 90 or more is `storm`. Write `windWarning(speedKmh)`.

**Inputs and output.** Input: `speedKmh`, a whole number of 0 or more. Output: one of four words.

**Solve it by hand first, with a decision table.** One row per answer, with the boundary written down:

```text
speed (km/h)   word      question that picks it (from the top)
90 or more     storm     speed >= 90
50 to 89       gale      speed >= 50    (reached only when the answer above was no)
20 to 49       breezy    speed >= 20
0 to 19        calm      otherwise
```

The boundaries are 19/20, 49/50 and 89/90. Always ask the strictest question first: if `speed >= 20` came first, a speed of 95 would stop there and answer `breezy`.

**Plan in pseudocode.**

```text
if speed >= 90 -> 'storm'
else if speed >= 50 -> 'gale'
else if speed >= 20 -> 'breezy'
else -> 'calm'
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function windWarning(speedKmh) {
  if (speedKmh >= 90) {
    return 'storm';
  } else if (speedKmh >= 50) {
    return 'gale';
  } else if (speedKmh >= 20) {
    return 'breezy';
  } else {
    return 'calm';
  }
}

assert.equal(windWarning(0), 'calm');
assert.equal(windWarning(19), 'calm');
assert.equal(windWarning(20), 'breezy');
assert.equal(windWarning(49), 'breezy');
assert.equal(windWarning(50), 'gale');
assert.equal(windWarning(89), 'gale');
assert.equal(windWarning(90), 'storm');
console.log('windWarning works');
```

```output
windWarning works
```

**Trace of `windWarning(50)`.**

| Step | Question asked | Answer | What happens |
|---|---|---|---|
| 1 | call `windWarning(50)` | | `speedKmh` holds 50 |
| 2 | `speedKmh >= 90` | `false` | skip this block |
| 3 | `speedKmh >= 50` | `true` | `return 'gale';` ends the function |
| 4 | `speedKmh >= 20` | never asked | the function has already ended |

**Testing habit to copy.** The seven checks sit on both sides of every boundary (19/20, 49/50, 89/90) and were chosen from the table before the code existed.

### Worked Example 2: Parcel Price

**Restate the task.** A post office prices a parcel by weight and speed. Up to and including 1 kg costs 4, over 1 kg and up to 5 kg costs 9, and over 5 kg costs 15. Express delivery adds 6 to any of them. Write `parcelPrice(weightKg, isExpress)`.

**Inputs and output.** `weightKg`: a number above 0 (halves such as `1.5` are fine). `isExpress`: a boolean. Output: the price, a number.

**Solve it by hand first.** Two **independent** facts decide the price: the weight tier, and whether express is chosen. Make the decision in two steps instead of writing six branches:

```text
weight          standard    express (standard + 6)
up to 1           4          10
over 1 to 5       9          15
over 5           15          21
```

**Plan in pseudocode.**

```text
price = base price from the weight chain
if isExpress, price = price + 6
return price
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function parcelPrice(weightKg, isExpress) {
  let price = 0;
  if (weightKg <= 1) {
    price = 4;
  } else if (weightKg <= 5) {
    price = 9;
  } else {
    price = 15;
  }
  if (isExpress) {
    price = price + 6;
  }
  return price;
}

assert.equal(parcelPrice(1, false), 4);
assert.equal(parcelPrice(1.5, false), 9);
assert.equal(parcelPrice(5, false), 9);
assert.equal(parcelPrice(5.5, false), 15);
assert.equal(parcelPrice(5.5, true), 21);
assert.equal(parcelPrice(1, true), 10);
console.log('parcelPrice works');
```

```output
parcelPrice works
```

**Trace of `parcelPrice(5.5, true)`.**

| Step | Line | `weightKg` | `isExpress` | `price` |
|---|---|---|---|---|
| 1 | call `parcelPrice(5.5, true)` | 5.5 | `true` | (none) |
| 2 | `let price = 0;` | 5.5 | `true` | 0 |
| 3 | `weightKg <= 1` is `false`, `weightKg <= 5` is `false`, so `price = 15;` | 5.5 | `true` | 15 |
| 4 | `if (isExpress)` is `true`, so `price = price + 6;` | 5.5 | `true` | 21 |
| 5 | `return price;` hands back 21 | 5.5 | `true` | 21 |

**Why this shape?** The `if / else if` chain is one decision (exactly one tier applies). The `if (isExpress)` below it is a separate decision that always gets asked, so it is **not** part of the chain. Choosing between "one of several" and "also, independently" is the main design skill of this topic.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C4, D3 and G.
2. **Do the problems in order.** Problems 01 to 10 use one idea each. Later problems reuse them.
3. **For every problem:**
   - Read the description and the example. Work the example out **by hand**, and write a small decision table before touching the keyboard.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one `assert.equal(...)` line per example. Then add checks **just below, on, and just above** every boundary of your own.
   - Write your code between the curly braces, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. Hint 3 gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the matching solution and compare. Read its trace table.
4. **Tick the Practice status boxes** as you go.
5. **"Fix" problems** (11, 14, 18, 23, 28, 29, 30) start with working-looking code that has a bug. Run the examples first to see the wrong answer, then find the line responsible.
6. **Return values.** Every function returns its answer, and none prints, so the checks are plain `assert.equal` lines.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Open or Closed Sign | Beginner | `if` on a boolean, early `return` |
| 2 | Pass or Fail | Beginner | `if / else` with `>=` on the boundary |
| 3 | Bonus Points | Beginner | `if` without `else` that updates a `let` |
| 4 | Password Gate | Beginner | `===` on text is exact, case included |
| 5 | Temperature Feel | Beginner | three outcomes with `else if` |
| 6 | Traffic Light Action | Beginner | text matches in a chain, final `else` |
| 7 | Ride Height Check | Beginner | `&&` |
| 8 | Day Off | Beginner | `\|\|` |
| 9 | Umbrella Advice | Beginner | `!` combined with `&&` |
| 10 | Show the Sign | Beginner | ternary inside a template literal |
| 11 | Fix the Boundary | Beginner | `>` versus `>=` |
| 12 | Day Number to Name | Beginner | `switch` with `return` and `default` |
| 13 | Thirty Days Hath September | Beginner | stacked `case` labels |
| 14 | Fix the Order | Beginner | question order in a chain |
| 15 | Nested Ticket Check | Beginner | an `if` inside an `if` |
| 16 | Guard the Split | Beginner | guard clause against a bad input |
| 17 | Name or Stranger | Beginner | text as a condition (truthiness) |
| 18 | Fix the Equals in a Condition | Beginner | `=` stores, `===` asks |
| 19 | Ternary Chain | Beginner | chaining `? :` for three outcomes |
| 20 | Stamps Add Up | Beginner | separate `if` statements versus a chain |
| 21 | Days in a Year | Basic | leap-year rule with `&&`, `\|\|`, `!` |
| 22 | Star Rating | Basic | guard for invalid input, then a chain |
| 23 | Fix the Chained Comparison | Basic | `13 <= age <= 19` is not a range check |
| 24 | Largest of Three | Basic | keeping the best value so far |
| 25 | Clamp to a Range | Basic | three-way decision, returning the input itself |
| 26 | FizzBuzz for One Number | Basic | the most specific case goes first |
| 27 | Four-Function Calculator | Basic | `switch` on text, with a guard inside a case |
| 28 | Forgotten Break | Basic | fall-through bug |
| 29 | Strict Switch | Basic | `switch` compares with `===` |
| 30 | Zero Is a Real Score | Basic | falsy `0` versus "no value" |
| 31 | Triangle Kind | Intermediate | validity guard, then classification |
| 32 | Rock, Paper, Scissors | Intermediate | nested decisions over two inputs |
| 33 | Tiered Electricity Bill | Intermediate | boundaries with arithmetic in each branch |
| 34 | Twelve-Hour Clock | Intermediate | special cases at 0 and 12 |
| 35 | Username Rules | Intermediate | ordered guard clauses with string checks |
| 36 | Flatten the Pyramid | Intermediate | refactor nesting into guards |
| 37 | Point and Rectangle | Intermediate | strict versus inclusive boundaries |
| 38 | Flip the Condition | Intermediate | negating a condition two ways |
| 39 | Count the Questions | Intermediate | counting comparisons in a chain |
| 40 | Coupon Checker | Intermediate | decision table with a `switch` and nested `if` |
| 41 | Grade with Plus and Minus | Medium | decisions inside decisions, edge cases |
| 42 | Sort Three Numbers | Medium | compare-and-swap |
| 43 | Interval Relation | Medium | ordered classification of two ranges |
| 44 | Valid Calendar Date | Medium | month lengths plus leap years |
| 45 | Earlier Date | Medium | three-level comparison |
| 46 | Age on a Date | Medium | `&&` and `\|\|` with correct parentheses |
| 47 | Compass Turn | Medium | a `switch` inside a `switch` |
| 48 | Binary Search Decision | Medium | one step of halving a range |
| 49 | Ordinal Suffix | Medium | exceptions checked before the general rule |
| 50 | Day of the Week | Medium | arithmetic, a shift rule and a `switch` together |

## Problems

### Problem 01: Open or Closed Sign

- **Difficulty:** Beginner
- **Concepts:** `if`, a boolean as the condition, early `return`
- **Problem description:** A shop door shows a sign. Return `'We are open'` when `isOpen` is `true`, and `'Sorry, we are closed'` otherwise. An `if` runs its block only when its condition is `true`; here the condition is just the boolean box `isOpen`. Because `return` ends the function, the line after the `if` is reached only when the block was skipped.
- **Input:** `isOpen`, a boolean.
- **Output:** One of the two sentences, as text.
- **Constraints:** `isOpen` is always `true` or `false`.
- **Example:**

  ```text
  Input:  doorSign(true)
  Output: We are open
  Input:  doorSign(false)
  Output: Sorry, we are closed
  Input:  doorSign(3 > 2)
  Output: We are open
  ```

- **Explanation:** For `true` the block runs and returns the first sentence. For `false` the block is skipped and the second `return` runs.
- **Hints:**
  - **Hint 1:** You need one question: is the shop open?
  - **Hint 2:** The condition can be the boolean box `isOpen` by itself.
  - **Hint 3:** If the shop is open, return the open sentence. On the next line, outside the block, return the closed sentence.
- **Starter code:**

  ```js
  function doorSign(isOpen) {
    // TODO: return 'We are open' when isOpen is true, otherwise 'Sorry, we are closed'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Pass or Fail

- **Difficulty:** Beginner
- **Concepts:** `if / else`, `>=`, a boundary value
- **Problem description:** An exam is passed with **50 points or more**. Return `'pass'` or `'fail'` with an `if / else`: exactly one block runs. "50 or more" includes 50 itself, so the choice between `>` and `>=` matters, and a score of exactly 50 reveals a wrong choice.
- **Input:** `score`, a whole number from 0 to 100.
- **Output:** the text `'pass'` or `'fail'`.
- **Constraints:** `0 <= score <= 100`.
- **Example:**

  ```text
  Input:  examResult(72)
  Output: pass
  Input:  examResult(50)
  Output: pass
  Input:  examResult(49)
  Output: fail
  ```

- **Explanation:** 72 and 50 satisfy `score >= 50` (`50 >= 50` is `true`), so they pass. 49 is below the boundary, so the `else` block runs.
- **Hints:**
  - **Hint 1:** Which comparison means "at least"?
  - **Hint 2:** `else` has no question of its own: it means every other case.
  - **Hint 3:** Ask `score >= 50`. The `if` block returns one word and the `else` block the other.
- **Starter code:**

  ```js
  function examResult(score) {
    // TODO: return 'pass' when score is 50 or more, otherwise 'fail'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Bonus Points

- **Difficulty:** Beginner
- **Concepts:** `if` without `else`, updating a `let` inside a block
- **Problem description:** A game gives a bonus of 10 points to every player with 100 points or more. Return the final points. Keep the result in a `let` box named `total` that starts as `points`. An `if` with **no `else`** adds the bonus; when the condition is false, the block is skipped and the box keeps its value.
- **Input:** `points`, a whole number.
- **Output:** the points after the bonus, if any.
- **Constraints:** `0 <= points <= 10000`.
- **Example:**

  ```text
  Input:  pointsWithBonus(100)
  Output: 110
  Input:  pointsWithBonus(99)
  Output: 99
  Input:  pointsWithBonus(250)
  Output: 260
  ```

- **Explanation:** For 100, `100 >= 100` is `true`, so `total` becomes 110. For 99 the block is skipped and 99 is returned.
- **Hints:**
  - **Hint 1:** The answer is the input or the input plus 10. Which box can hold either?
  - **Hint 2:** Declare `let total = points;` first. A `let` box can be refilled.
  - **Hint 3:** Inside an `if` for 100 or more, add 10 to `total`. Below it, return `total`.
- **Starter code:**

  ```js
  function pointsWithBonus(points) {
    // TODO: add 10 to the points when they are 100 or more, then return the result
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Password Gate

- **Difficulty:** Beginner
- **Concepts:** `===` on text, exact matching
- **Problem description:** A door opens only for the phrase `open sesame`. Return `'Access granted'` for exactly that phrase and `'Access denied'` for anything else. Comparing text with `===` is exact: capitals, spaces and punctuation all count, so `'Open Sesame'` and `'open sesame '` (trailing space) are denied.
- **Input:** `attempt`, any text, possibly empty.
- **Output:** `'Access granted'` or `'Access denied'`.
- **Constraints:** `attempt` is always a string.
- **Example:**

  ```text
  Input:  gateMessage('open sesame')
  Output: Access granted
  Input:  gateMessage('Open Sesame')
  Output: Access denied
  Input:  gateMessage('')
  Output: Access denied
  ```

- **Explanation:** Only the first call matches character for character. The second differs in two capitals, and the empty text has no characters, so `===` answers `false` for both.
- **Hints:**
  - **Hint 1:** The question is: is the attempt equal to the phrase?
  - **Hint 2:** Use three equals signs, and put the phrase in quotes.
  - **Hint 3:** If the attempt equals the phrase, return the granted text; in the `else`, return the denied text.
- **Starter code:**

  ```js
  function gateMessage(attempt) {
    // TODO: return 'Access granted' only for the exact phrase 'open sesame'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Temperature Feel

- **Difficulty:** Beginner
- **Concepts:** `else if`, three outcomes, boundary values
- **Problem description:** Describe a temperature in degrees Celsius: below 10 is `'cold'`, from 10 up to (not including) 25 is `'mild'`, and 25 or more is `'hot'`. Use an `if / else if / else` chain. It asks from the top and stops at the first yes, so the second question can rely on the first having said no.
- **Input:** `celsius`, a whole number (it may be negative).
- **Output:** `'cold'`, `'mild'` or `'hot'`.
- **Constraints:** `-50 <= celsius <= 60`.
- **Example:**

  ```text
  Input:  temperatureFeel(9)
  Output: cold
  Input:  temperatureFeel(10)
  Output: mild
  Input:  temperatureFeel(25)
  Output: hot
  ```

- **Explanation:** 9 is below 10, so `'cold'`. 10 fails the first question but is below 25, so `'mild'`. 25 fails both questions, so the final `else` gives `'hot'`.
- **Hints:**
  - **Hint 1:** Write the table first: which range gives which word, and where are the two boundaries?
  - **Hint 2:** Ask `celsius < 10`, then `celsius < 25`. The second question needs no "10 or more".
  - **Hint 3:** Three blocks (`if`, `else if`, `else`), each with its own `return`.
- **Starter code:**

  ```js
  function temperatureFeel(celsius) {
    // TODO: return 'cold' below 10, 'mild' from 10 to 24, 'hot' from 25 upwards
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Traffic Light Action

- **Difficulty:** Beginner
- **Concepts:** a chain of text comparisons, a final `else` for unexpected values
- **Problem description:** A robot reads a traffic light colour as text: `'red'` means `'stop'`, `'yellow'` means `'slow down'`, `'green'` means `'go'`. Any other text, including `'Red'` with a capital, gets `'unknown light'`. Compare with `===` in an `if / else if / else` chain, and let the final `else` catch every other value.
- **Input:** `color`, a string.
- **Output:** `'stop'`, `'slow down'`, `'go'` or `'unknown light'`.
- **Constraints:** `color` is always a string; only the exact lower-case words count.
- **Example:**

  ```text
  Input:  lightAction('yellow')
  Output: slow down
  Input:  lightAction('purple')
  Output: unknown light
  Input:  lightAction('Red')
  Output: unknown light
  ```

- **Explanation:** `'yellow'` fails the red question and passes the yellow one. `'purple'` fails all three, so the `else` runs. `'Red'` has a capital letter, so it is not equal to `'red'`.
- **Hints:**
  - **Hint 1:** Three known colours plus an "anything else" case: four outcomes, three questions.
  - **Hint 2:** Each question has the shape `color === 'red'`.
  - **Hint 3:** Chain the three colour questions, then a final `else` for `'unknown light'`.
- **Starter code:**

  ```js
  function lightAction(color) {
    // TODO: return 'stop' for 'red', 'slow down' for 'yellow', 'go' for 'green', otherwise 'unknown light'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Ride Height Check

- **Difficulty:** Beginner
- **Concepts:** `&&` (and), combining two conditions
- **Problem description:** A ride admits people who are **at least 120 cm tall and at least 8 years old**. Return `'Enjoy the ride'` when both rules are met, otherwise `'Sorry, not yet'`. `&&` is `true` only when the question on its left **and** the question on its right are both `true`. Each side must be a full comparison.
- **Input:** `heightCm` and `age`, both whole numbers.
- **Output:** `'Enjoy the ride'` or `'Sorry, not yet'`.
- **Constraints:** `0 <= heightCm <= 250` and `0 <= age <= 120`.
- **Example:**

  ```text
  Input:  rideDecision(120, 8)
  Output: Enjoy the ride
  Input:  rideDecision(119, 8)
  Output: Sorry, not yet
  Input:  rideDecision(120, 7)
  Output: Sorry, not yet
  ```

- **Explanation:** The first call meets both boundaries exactly (`>=` includes them). The second misses the height rule by 1 cm and the third misses the age rule by 1 year. One failed rule is enough to refuse.
- **Hints:**
  - **Hint 1:** Write the two rules separately in words, then put "and" between them.
  - **Hint 2:** "At least" is `>=`: `heightCm >= 120` and `age >= 8`.
  - **Hint 3:** One `if` whose condition joins the two questions with `&&`; its `else` refuses.
- **Starter code:**

  ```js
  function rideDecision(heightCm, age) {
    // TODO: return 'Enjoy the ride' only when heightCm is at least 120 AND age is at least 8
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Day Off

- **Difficulty:** Beginner
- **Concepts:** `||` (or), one full question on each side
- **Problem description:** A company is closed at weekends. Return `'day off'` when `day` is `'Saturday'` **or** `'Sunday'`, and `'work day'` otherwise. `||` is `true` when at least one side is `true`. The common slip `day === 'Saturday' || 'Sunday'` is always yes, because the text `'Sunday'` on its own is truthy. Both sides of `||` must be complete questions.
- **Input:** `day`, a string such as `'Monday'`.
- **Output:** `'day off'` or `'work day'`.
- **Constraints:** Day names start with a capital letter. Any other text is a work day.
- **Example:**

  ```text
  Input:  dayOffStatus('Saturday')
  Output: day off
  Input:  dayOffStatus('Sunday')
  Output: day off
  Input:  dayOffStatus('Monday')
  Output: work day
  ```

- **Explanation:** For `'Sunday'` the left question is `false` and the right one `true`, so `||` gives `true`. For `'Monday'` both are `false`, so the `else` runs.
- **Hints:**
  - **Hint 1:** Two questions: is it Saturday? is it Sunday? Either yes is enough.
  - **Hint 2:** Write `day === 'Saturday'` and `day === 'Sunday'` in full.
  - **Hint 3:** Join the two questions with `||` in one `if`; the `else` gives `'work day'`.
- **Starter code:**

  ```js
  function dayOffStatus(day) {
    // TODO: return 'day off' for 'Saturday' or 'Sunday', otherwise 'work day'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Umbrella Advice

- **Difficulty:** Beginner
- **Concepts:** `!` (not), `&&`, an `else if` chain
- **Problem description:** Raining with no umbrella: `'Buy an umbrella'`. Raining with one: `'Take your umbrella'`. Not raining: `'No umbrella needed'`. `!` flips a boolean, so `!hasUmbrella` is `true` exactly when `hasUmbrella` is `false`. Write the three outcomes as a chain, with the most specific question first.
- **Input:** `isRaining` and `hasUmbrella`, both booleans.
- **Output:** One of the three sentences.
- **Constraints:** both inputs are always booleans.
- **Example:**

  ```text
  Input:  umbrellaAdvice(true, false)
  Output: Buy an umbrella
  Input:  umbrellaAdvice(true, true)
  Output: Take your umbrella
  Input:  umbrellaAdvice(false, false)
  Output: No umbrella needed
  ```

- **Explanation:** For `(true, false)` the first question is `true && !false`, which is `true`. For `(true, true)` it is `true && false`, so the second question (`isRaining`) answers. When `isRaining` is `false`, neither says yes.
- **Hints:**
  - **Hint 1:** Make a table of the four input combinations and write the answer next to each.
  - **Hint 2:** "Raining and no umbrella" is `isRaining && !hasUmbrella`.
  - **Hint 3:** First that question, then just `isRaining`, then `else`.
- **Starter code:**

  ```js
  function umbrellaAdvice(isRaining, hasUmbrella) {
    // TODO: return 'Buy an umbrella', 'Take your umbrella' or 'No umbrella needed'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Show the Sign

- **Difficulty:** Beginner
- **Concepts:** the conditional (ternary) operator, template literal
- **Problem description:** A bank statement shows `+5` for a gain and `-3` for a loss. Return the number as text with a `+` in front when it is 0 or more (negative numbers already carry their `-`). A ternary `condition ? a : b` works out to `a` when the condition is true and to `b` otherwise, so it can sit inside a template literal: `` `${condition ? 'x' : 'y'}` ``.
- **Input:** `number`, any number (decimals allowed).
- **Output:** the text of the number, with a leading `+` when it is `0` or more.
- **Constraints:** One ternary and no `if`.
- **Example:**

  ```text
  Input:  signedText(5)
  Output: +5
  Input:  signedText(0)
  Output: +0
  Input:  signedText(-3)
  Output: -3
  ```

- **Explanation:** For `5`, `5 >= 0` is `true`, so the prefix is `'+'` and the result is `+5`. For `-3` the prefix is the empty text, so the result is just `-3`.
- **Hints:**
  - **Hint 1:** Split the answer into a prefix and the number itself.
  - **Hint 2:** The prefix is `'+'` when `number >= 0`, otherwise empty text.
  - **Hint 3:** One template literal with two `${ }` parts: the ternary that picks the prefix, then the number.
- **Starter code:**

  ```js
  function signedText(number) {
    // TODO: return the number as text, with '+' in front when it is 0 or more
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Boundary

- **Difficulty:** Beginner
- **Concepts:** `>` versus `>=`, a boundary bug
- **Problem description:** A school gives `'A'` for 90 points or more and `'B'` for 80 to 89 (this function only sees 80 to 100). A student with exactly 90 got a `'B'`. The starter code has a one-character bug. Run the examples, see which input is wrong, and compare the English rule "90 or more" with the symbol in the code.
- **Input:** `score`, a whole number from 80 to 100.
- **Output:** `'A'` or `'B'`.
- **Constraints:** `80 <= score <= 100`.
- **Example:**

  ```text
  Input:  topTwoGrades(90)
  Output: A
  Input:  topTwoGrades(89)
  Output: B
  Input:  topTwoGrades(100)
  Output: A
  ```

- **Explanation:** 90 is "90 or more", so it earns `'A'`. The buggy code asks whether 90 is *more than* 90, which is `false`. 89 and 100 are already right, so the bug hides until 90 is tested.
- **Hints:**
  - **Hint 1:** Only one input gives a wrong answer. Which one?
  - **Hint 2:** Does 90 satisfy `score > 90`?
  - **Hint 3:** You need the symbol that means "greater than or equal to".
- **Starter code:**

  ```js
  function topTwoGrades(score) {
    // TODO: this code wrongly gives 'B' to a score of exactly 90. Fix it.
    if (score > 90) {
      return 'A';
    }
    return 'B';
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Day Number to Name

- **Difficulty:** Beginner
- **Concepts:** `switch`, `case`, `return`, `default`
- **Problem description:** Day 1 is Monday, 2 is Tuesday, and so on up to 7 for Sunday. Write `dayName` with a **`switch`**, which compares one value with exact options (its `case` labels). Every case ends with `return`, so no `break` is needed. Add a `default` case for every number that is not a day.
- **Input:** `dayNumber`, any number.
- **Output:** the English name of the day, or `'Invalid day'`.
- **Constraints:** Any number may be passed, including 0, 8, negative numbers and decimals.
- **Example:**

  ```text
  Input:  dayName(1)
  Output: Monday
  Input:  dayName(7)
  Output: Sunday
  Input:  dayName(8)
  Output: Invalid day
  ```

- **Explanation:** The `switch` compares `dayNumber` with each `case` using `===`. 1 matches `case 1:`. 8 matches no case, so the `default` lines run.
- **Hints:**
  - **Hint 1:** A `switch` suits this because you compare one number with exact values, not ranges.
  - **Hint 2:** The shape is `switch (dayNumber) { case 1: return ...; ... default: return ...; }`.
  - **Hint 3:** Seven `case` blocks, each with a `return`, then `default:` at the bottom.
- **Starter code:**

  ```js
  function dayName(dayNumber) {
    // TODO: use a switch to return the day name for 1 to 7, and 'Invalid day' otherwise
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Thirty Days Hath September

- **Difficulty:** Beginner
- **Concepts:** stacked `case` labels, fall-through used on purpose
- **Problem description:** Return the days in a month number from 1 to 12, ignoring leap years (February has 28). April, June, September and November have 30 days, the other seven months have 31, and anything outside 1 to 12 gives 0. Do not write twelve separate cases: `case` labels placed directly on top of each other **share** the lines below them (fall-through used on purpose).
- **Input:** `month`, a whole number.
- **Output:** the number of days: 28, 30, 31, or 0 for an invalid month.
- **Constraints:** Any whole number may be passed.
- **Example:**

  ```text
  Input:  daysInMonth(4)
  Output: 30
  Input:  daysInMonth(12)
  Output: 31
  Input:  daysInMonth(13)
  Output: 0
  ```

- **Explanation:** For 4 the switch jumps to `case 4:`, which has no lines of its own, so it slides down through `case 6:`, `case 9:` and `case 11:` to `return 30;`. 13 matches nothing, so `default` gives 0.
- **Hints:**
  - **Hint 1:** Group the months by answer: 30, 31 or 28?
  - **Hint 2:** Stack the labels one under another, with one `return` below the last.
  - **Hint 3:** One group of four labels, one case for 2, one group of seven labels, then `default`.
- **Starter code:**

  ```js
  function daysInMonth(month) {
    // TODO: use a switch with stacked case labels; return 28, 30 or 31, or 0 for an invalid month
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Fix the Order

- **Difficulty:** Beginner
- **Concepts:** the order of questions in an `else if` chain
- **Problem description:** `ageGroup` should return `'baby'` (under 2), `'child'` (2 to 12), `'teen'` (13 to 19), `'adult'` (20 to 64) or `'senior'` (65 or more). The starter asks the right questions in the wrong order. **Predict first**: what does it return for 1, 12 and 70? Then run it. A chain stops at the first yes, so a broad question placed early swallows everything after it.
- **Input:** `age`, a whole number from 0 to 120.
- **Output:** one of the five group names.
- **Constraints:** `0 <= age <= 120`.
- **Example:**

  ```text
  Input:  ageGroup(1)
  Output: baby
  Input:  ageGroup(13)
  Output: teen
  Input:  ageGroup(64)
  Output: adult
  Input:  ageGroup(65)
  Output: senior
  ```

- **Explanation:** In the starter, `age < 65` comes first, so 1, 12 and every age below 65 get `'adult'`. Asking the narrowest range first lets each later question rely on the earlier "no" answers.
- **Hints:**
  - **Hint 1:** Which question does the most damage when it is asked first?
  - **Hint 2:** Start with the smallest range and let each later question cover the next bigger one.
  - **Hint 3:** Order: under 2, under 13, under 20, under 65, then `else` for seniors.
- **Starter code:**

  ```js
  function ageGroup(age) {
    // TODO: the questions are in the wrong order. Reorder them so every group is reachable.
    if (age < 65) {
      return 'adult';
    } else if (age < 20) {
      return 'teen';
    } else if (age < 13) {
      return 'child';
    } else if (age < 2) {
      return 'baby';
    } else {
      return 'senior';
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Nested Ticket Check

- **Difficulty:** Beginner
- **Concepts:** a nested `if`, a second question that only matters after the first answer
- **Problem description:** A theatre door checks the ticket first. Without one: `'Buy a ticket first'`, whatever the age. With one, visitors aged 18 or over get `'Enter'` and younger visitors get `'Bring an adult'`. Write an `if` **inside** an `if`: the age question is asked only inside the "has a ticket" block, because it means nothing otherwise.
- **Input:** `hasTicket` (a boolean) and `age` (a whole number).
- **Output:** `'Buy a ticket first'`, `'Enter'` or `'Bring an adult'`.
- **Constraints:** `0 <= age <= 120`.
- **Example:**

  ```text
  Input:  entryDecision(true, 20)
  Output: Enter
  Input:  entryDecision(true, 17)
  Output: Bring an adult
  Input:  entryDecision(false, 30)
  Output: Buy a ticket first
  ```

- **Explanation:** For `(true, 17)` the outer question says yes, so the inner one is asked: `17 >= 18` is `false`, giving `'Bring an adult'`. For `(false, 30)` the age is never looked at.
- **Hints:**
  - **Hint 1:** Draw a fork: which question is on the first fork, which on the second?
  - **Hint 2:** The outer `if` checks the ticket. Its block holds another `if / else` for the age.
  - **Hint 3:** Every innermost block has its own `return`.
- **Starter code:**

  ```js
  function entryDecision(hasTicket, age) {
    // TODO: first check the ticket; only when there is one, check the age
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Guard the Split

- **Difficulty:** Beginner
- **Concepts:** a guard clause, early `return`
- **Problem description:** Friends split a bill equally. Return what each person pays. A group of 0 people (or a negative number, from a typing slip) has nobody to share with, so return 0. A **guard clause** handles this unwanted case first and returns at once, so the division is reached only with sensible input. In JavaScript, dividing by 0 does not stop the program: it quietly gives `Infinity`.
- **Input:** `total` (0 or more) and `people` (a whole number).
- **Output:** The share per person, or 0 when `people` is below 1.
- **Constraints:** The example totals divide evenly.
- **Example:**

  ```text
  Input:  shareOfBill(100, 4)
  Output: 25
  Input:  shareOfBill(50, 0)
  Output: 0
  Input:  shareOfBill(50, -2)
  Output: 0
  ```

- **Explanation:** For `(100, 4)` the guard question `4 < 1` is `false`, so the function goes on to `100 / 4`. For `(50, 0)` the guard says yes and returns 0 before any division.
- **Hints:**
  - **Hint 1:** Which inputs are unwanted? Write the question that is true for exactly those.
  - **Hint 2:** Put that question first, inside an `if` that returns 0.
  - **Hint 3:** Line 1: the guard. Line 2: return `total` divided by `people`. No `else` is needed.
- **Starter code:**

  ```js
  function shareOfBill(total, people) {
    // TODO: return 0 when people is less than 1, otherwise total divided by people
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Name or Stranger

- **Difficulty:** Beginner
- **Concepts:** text as a condition (truthiness), `if / else`
- **Problem description:** Greet visitors by name: `'Hello, Maya!'` for `'Maya'`, and `'Hello, stranger!'` when the name is empty text. Use the name itself as the condition: `if (name)`. Empty text `''` counts as "no" (falsy), and any text with at least one character counts as "yes" (truthy). The catch: a single space is a real character, so `' '` counts as a name.
- **Input:** `name`, a string that may be empty.
- **Output:** the greeting text.
- **Constraints:** `name` is always a string. Do not trim it.
- **Example:**

  ```text
  Input:  greetingFor('Maya')
  Output: Hello, Maya!
  Input:  greetingFor('')
  Output: Hello, stranger!
  Input:  greetingFor(' ')
  Output: Hello,  !   (two spaces: the one after the comma, and the name itself)
  ```

- **Explanation:** `'Maya'` is non-empty, so the greeting uses it. `''` has no characters, so the `else` runs. `' '` has one character, so it is truthy.
- **Hints:**
  - **Hint 1:** The condition can be just the name, with no comparison.
  - **Hint 2:** Empty text means no. Every other text means yes.
  - **Hint 3:** `if (name)` returns the greeting with the name; the `else` returns the stranger greeting.
- **Starter code:**

  ```js
  function greetingFor(name) {
    // TODO: greet the name, or say 'Hello, stranger!' when the name is empty text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Fix the Equals in a Condition

- **Difficulty:** Beginner
- **Concepts:** `=` stores, `===` asks, a silent bug
- **Problem description:** A shop gives **10 off on Wednesdays only**, but the starter code gives it every day. **Predict first**: what does `priceToPay('Monday', 40)` return? Then run it. There is no error message. Look at the condition: a single `=` stores a value instead of asking, and the stored text is truthy, so the condition is always yes.
- **Input:** `day` (a string such as `'Monday'`) and `total` (a number).
- **Output:** the total minus 10 on `'Wednesday'`, otherwise the total unchanged.
- **Constraints:** `total >= 10`. Day names start with a capital letter.
- **Example:**

  ```text
  Input:  priceToPay('Wednesday', 40)
  Output: 30
  Input:  priceToPay('Monday', 40)
  Output: 40
  Input:  priceToPay('wednesday', 40)
  Output: 40
  ```

- **Explanation:** Only the exact text `'Wednesday'` earns the discount. The buggy code first stores `'Wednesday'` into `day` and then treats it as a yes, so `'Monday'` wrongly returns 30.
- **Hints:**
  - **Hint 1:** Run the examples. Which ones are wrong?
  - **Hint 2:** Count the equals signs inside the parentheses of the `if`.
  - **Hint 3:** To ask whether two values are equal, use the three-sign operator.
- **Starter code:**

  ```js
  function priceToPay(day, total) {
    // TODO: Wednesday orders get 10 off, but this code gives the discount on every day. Fix it.
    if (day = 'Wednesday') {
      return total - 10;
    }
    return total;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Ternary Chain

- **Difficulty:** Beginner
- **Concepts:** chained conditional (ternary) operators, reading `? :` left to right
- **Problem description:** Label a number `'small'` (below 10), `'medium'` (10 to 99) or `'large'` (100 or more) with **one `return` and chained ternaries**. `a ? x : y` chooses `x` when `a` is true, else `y`, and `y` can itself be another ternary, so `a ? x : b ? y : z` reads "if `a` then `x`, otherwise if `b` then `y`, otherwise `z`".
- **Input:** `n`, a whole number (it may be negative).
- **Output:** `'small'`, `'medium'` or `'large'`.
- **Constraints:** Use one `return` with ternaries and no `if` statement.
- **Example:**

  ```text
  Input:  sizeLabel(9)
  Output: small
  Input:  sizeLabel(10)
  Output: medium
  Input:  sizeLabel(100)
  Output: large
  ```

- **Explanation:** For 9 the first question is `true`, giving `'small'`. For 10 it is `false`, so the second ternary decides: `10 < 100` gives `'medium'`. For 100 both questions are `false`.
- **Hints:**
  - **Hint 1:** First write the same decision as an `if / else if / else` chain on paper.
  - **Hint 2:** Each `else` becomes `:` and each `if (question) { return value; }` becomes `question ? value`.
  - **Hint 3:** `return`, question one, `?`, first value, `:`, question two, `?`, second value, `:`, third value.
- **Starter code:**

  ```js
  function sizeLabel(n) {
    // TODO: return 'small', 'medium' or 'large' with chained ternaries
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Stamps Add Up

- **Difficulty:** Beginner
- **Concepts:** separate `if` statements versus an `else if` chain
- **Problem description:** A coffee shop gives stamps: any purchase above 0 earns 1; 20 or more earns 1 extra; 50 or more earns another extra, so a big purchase collects three. **Predict first**: how many stamps for exactly 50? One purchase can satisfy several rules, so use **separate `if` statements**: an `else if` chain would stop at the first yes. Count in a `let` box.
- **Input:** `purchase`, a whole number of 0 or more.
- **Output:** The number of stamps earned (0, 1, 2 or 3).
- **Constraints:** `0 <= purchase <= 1000`.
- **Example:**

  ```text
  Input:  stampsEarned(10)
  Output: 1
  Input:  stampsEarned(50)
  Output: 3
  Input:  stampsEarned(0)
  Output: 0
  ```

- **Explanation:** For 50 all three questions say yes (`50 > 0`, `50 >= 20`, `50 >= 50`), so the count goes 0, 1, 2, 3. For 10 only the first does. For 0 none does.
- **Hints:**
  - **Hint 1:** Can one purchase satisfy several rules? What does that say about a chain versus separate `if`s?
  - **Hint 2:** Start with `let stamps = 0;` and add 1 inside each `if` block.
  - **Hint 3:** Three `if` statements one after another, with no `else`. Then return `stamps`.
- **Starter code:**

  ```js
  function stampsEarned(purchase) {
    // TODO: count 1 stamp for any purchase above 0, plus 1 for 20 or more, plus 1 for 50 or more
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Days in a Year

- **Difficulty:** Basic
- **Concepts:** `&&`, `||`, `!` with parentheses, the leap-year rule
- **Problem description:** A leap year has 366 days, any other year 365. A year is a leap year when it divides by 4, **except** that years dividing by 100 are not, **unless** they also divide by 400. So 2024 and 2000 are leap years; 1900 and 2023 are not. Write each fact as a true-or-false box (`year % 4 === 0` asks "does 4 divide the year evenly?"), then combine them.
- **Input:** `year`, a whole number of 1 or more.
- **Output:** `366` for a leap year, otherwise `365`.
- **Constraints:** `1 <= year <= 100000`.
- **Example:**

  ```text
  Input:  daysInYear(2024)
  Output: 366
  Input:  daysInYear(1900)
  Output: 365
  Input:  daysInYear(2000)
  Output: 366
  ```

- **Explanation:** 2024 divides by 4 but not by 100: leap. 1900 divides by 4 and by 100 but not by 400: the century exception. 2000 divides by 400, which rescues it.
- **Hints:**
  - **Hint 1:** Make a table: one row per example year, one column per divisibility fact.
  - **Hint 2:** "By 4 but not by 100" is one combined question. "By 400" is a second way in.
  - **Hint 3:** Name each fact in a `const`, combine them in one `if`, return 366 or 365.
- **Starter code:**

  ```js
  function daysInYear(year) {
    // TODO: return 366 for a leap year and 365 otherwise
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Star Rating

- **Difficulty:** Basic
- **Concepts:** a guard clause for invalid input, then an `else if` chain
- **Problem description:** Turn a score into stars: 90 or more is `'5 stars'`, 75 to 89 `'4 stars'`, 60 to 74 `'3 stars'`, 40 to 59 `'2 stars'`, below 40 `'1 star'` (singular). A score below 0 or above 100 is a data error: `'Invalid score'`. Handle it first with a guard clause, then order the chain from the strictest question down.
- **Input:** `score`, a whole number (it may be outside 0 to 100).
- **Output:** One of the six messages above.
- **Constraints:** any whole number may be passed.
- **Example:**

  ```text
  Input:  starRating(95)
  Output: 5 stars
  Input:  starRating(74)
  Output: 3 stars
  Input:  starRating(0)
  Output: 1 star
  Input:  starRating(101)
  Output: Invalid score
  ```

- **Explanation:** 101 is above 100, so the guard returns at once. 74 fails `>= 90` and `>= 75` but passes `>= 60`. 0 is valid and fails every chain question, so the final `else` gives one star.
- **Hints:**
  - **Hint 1:** List the boundaries first: 40, 60, 75, 90, and the invalid values on either side of 0 to 100.
  - **Hint 2:** The guard needs `||`: below 0 or above 100.
  - **Hint 3:** After the guard: `>= 90`, then `>= 75`, `>= 60`, `>= 40`, and let `else` give `'1 star'`.
- **Starter code:**

  ```js
  function starRating(score) {
    // TODO: return 'Invalid score' outside 0..100, otherwise '5 stars' down to '1 star'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Fix the Chained Comparison

- **Difficulty:** Basic
- **Concepts:** a range check with `&&`, why `a <= x <= b` is wrong in JavaScript
- **Problem description:** `isTeenager` should return `true` for ages 13 to 19 inclusive, else `false`. School maths writes `13 <= age <= 19`; JavaScript accepts it, but it does not mean the same. **Predict first**: what does the starter return for 12 and 40? `13 <= age` is worked out first and gives a boolean, which counts as 1 or 0 when compared with 19, so that step always says yes. Use two questions joined by `&&`.
- **Input:** `age`, a whole number from 0 to 120.
- **Output:** `true` for 13 to 19, otherwise `false`.
- **Constraints:** `0 <= age <= 120`.
- **Example:**

  ```text
  Input:  isTeenager(12)
  Output: false
  Input:  isTeenager(13)
  Output: true
  Input:  isTeenager(19)
  Output: true
  Input:  isTeenager(40)
  Output: false
  ```

- **Explanation:** For 12, `13 <= 12` is `false` (0), and `0 <= 19` is `true`. For 40 it is `true` (1), and `1 <= 19` is `true`. The fixed code needs both separate answers to be yes.
- **Hints:**
  - **Hint 1:** Run the examples. For which ages is the starter wrong?
  - **Hint 2:** A range has two ends. Each end needs its own complete comparison with `age` in it.
  - **Hint 3:** Join two comparisons with `&&`, one for each end. Both ends are included.
- **Starter code:**

  ```js
  function isTeenager(age) {
    // TODO: this says yes for almost every age. Fix the range check.
    if (13 <= age <= 19) {
      return true;
    }
    return false;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Largest of Three

- **Difficulty:** Basic
- **Concepts:** keeping the best value so far, separate `if` statements
- **Problem description:** Return the largest of three numbers **without** `Math.max`. Use "largest so far": assume the first number is the largest, look at each remaining number, and replace the best whenever one is bigger. Every "find the maximum" algorithm works this way. Keep the best in a `let` box.
- **Input:** `a`, `b` and `c`, three numbers (they may be negative or equal).
- **Output:** the largest of the three.
- **Constraints:** `-1000 <= a, b, c <= 1000`.
- **Example:**

  ```text
  Input:  largestOfThree(3, 9, 5)
  Output: 9
  Input:  largestOfThree(9, 3, 5)
  Output: 9
  Input:  largestOfThree(-5, -2, -9)
  Output: -2
  Input:  largestOfThree(2, 2, 2)
  Output: 2
  ```

- **Explanation:** For `(3, 9, 5)` the best starts as 3; `9 > 3` makes it 9; `5 > 9` is `false`, so it stays 9. Every number gets compared, wherever the biggest one sits.
- **Hints:**
  - **Hint 1:** Do it by hand with three cards: hold the first, compare each next card with it.
  - **Hint 2:** Start with `let largest = a;`. Use separate `if`s: both `b` and `c` must always be checked.
  - **Hint 3:** If `b` is bigger than `largest`, store it. Do the same for `c`. Return `largest`.
- **Starter code:**

  ```js
  function largestOfThree(a, b, c) {
    // TODO: keep the largest value so far in a let box and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Clamp to a Range

- **Difficulty:** Basic
- **Concepts:** a three-way decision, returning the input itself
- **Problem description:** To **clamp** a value to a range: if it is below the low end, use the low end; if it is above the high end, use the high end; otherwise leave it alone. (This keeps a volume knob between 0 and 100.) Two questions are enough: the third outcome is "everything else".
- **Input:** `value`, `low` and `high`, numbers with `low <= high`.
- **Output:** `low` if `value < low`, `high` if `value > high`, otherwise `value`.
- **Constraints:** `low <= high` always holds.
- **Example:**

  ```text
  Input:  clampToRange(5, 0, 10)
  Output: 5
  Input:  clampToRange(-3, 0, 10)
  Output: 0
  Input:  clampToRange(15, 0, 10)
  Output: 10
  Input:  clampToRange(10, 0, 10)
  Output: 10
  ```

- **Explanation:** 5 is inside, so it comes back unchanged. -3 is below 0, so 0 comes back. 15 is above 10, so 10. 10 is exactly on the high end, not above it, so it is returned unchanged.
- **Hints:**
  - **Hint 1:** Draw a number line with `low` and `high`. Where can `value` sit?
  - **Hint 2:** Check "too low" first and "too high" second. The rest needs no question.
  - **Hint 3:** Two guards and a fallback: return `low`, or `high`, or the value itself.
- **Starter code:**

  ```js
  function clampToRange(value, low, high) {
    // TODO: return low, high or the value itself, whichever keeps it within the range
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: FizzBuzz for One Number

- **Difficulty:** Basic
- **Concepts:** `%` in conditions, the most specific case goes first
- **Problem description:** For one number return `'FizzBuzz'` if it is divisible by both 3 and 5, `'Fizz'` if by 3 only, `'Buzz'` if by 5 only, and otherwise the number as text, such as `'7'`. `n % 3 === 0` asks "does 3 divide n evenly?". Order matters: 15 satisfies the 3-question and the 5-question too, so the "both" question must come first. `String(n)` turns a number into text.
- **Input:** `n`, a whole number of 0 or more.
- **Output:** `'FizzBuzz'`, `'Fizz'`, `'Buzz'`, or the number as text.
- **Constraints:** `0 <= n <= 1000000`. Note that 0 is divisible by every whole number.
- **Example:**

  ```text
  Input:  fizzBuzzFor(15)
  Output: FizzBuzz
  Input:  fizzBuzzFor(9)
  Output: Fizz
  Input:  fizzBuzzFor(10)
  Output: Buzz
  Input:  fizzBuzzFor(7)
  Output: 7
  ```

- **Explanation:** 15 is divisible by 3 and 5: the first question says yes. 9 only by 3, 10 only by 5, and 7 by neither. If `'Fizz'` were asked first, 15 would wrongly give `'Fizz'`.
- **Hints:**
  - **Hint 1:** Which outcome is the most specific? Ask that question first.
  - **Hint 2:** "Divisible by both" needs `&&` between two remainder checks.
  - **Hint 3:** Chain: both, then by 3, then by 5, then `else` with `String(n)`.
- **Starter code:**

  ```js
  function fizzBuzzFor(n) {
    // TODO: return 'FizzBuzz', 'Fizz', 'Buzz' or the number as text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Four-Function Calculator

- **Difficulty:** Basic
- **Concepts:** `switch` on text, a guard inside a case, `default`
- **Problem description:** A tiny calculator: the operator is one of the texts `'+'`, `'-'`, `'*'`, `'/'`, and `calculate` returns the result for `left` and `right`. Use a `switch` on the operator. `calculate(6, '/', 0)` returns `'Cannot divide by zero'`, and any other operator returns `'Unknown operator'`. Inside the `'/'` case, a small `if` guards the division.
- **Input:** `left` and `right` (numbers) and `operator` (a string).
- **Output:** a number, or one of the two messages.
- **Constraints:** the examples use whole numbers that divide evenly.
- **Example:**

  ```text
  Input:  calculate(6, '+', 3)
  Output: 9
  Input:  calculate(6, '/', 3)
  Output: 2
  Input:  calculate(6, '/', 0)
  Output: Cannot divide by zero
  Input:  calculate(6, '%', 3)
  Output: Unknown operator
  ```

- **Explanation:** `'/'` matches the division case, where `right === 0` decides between the message and the quotient. `'%'` matches no label, so `default` runs.
- **Hints:**
  - **Hint 1:** The operator is compared with exact texts, so `switch` fits. Which labels do you need?
  - **Hint 2:** A case may hold several statements: an `if` guard followed by a `return`.
  - **Hint 3:** Four cases and a `default`. The `'/'` case starts with the zero guard.
- **Starter code:**

  ```js
  function calculate(left, operator, right) {
    // TODO: apply the operator, 'Cannot divide by zero' for x / 0, 'Unknown operator' otherwise
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Forgotten Break

- **Difficulty:** Basic
- **Concepts:** `switch` fall-through as a bug, `break`
- **Problem description:** `seasonOfMonth` should return `'winter'` for months 12, 1 and 2, `'spring'` for 3 to 5, `'summer'` for 6 to 8, `'autumn'` for 9 to 11, else `'unknown'`. The starter answers `'autumn'` for almost every month. **Predict first**: what does it return for 1, 4 and 7? After a case matches, the computer keeps running the lines of every case below it until it meets `break` or `return`. Find what is missing.
- **Input:** `month`, a whole number.
- **Output:** the season name, or `'unknown'`.
- **Constraints:** any whole number may be passed.
- **Example:**

  ```text
  Input:  seasonOfMonth(1)
  Output: winter
  Input:  seasonOfMonth(4)
  Output: spring
  Input:  seasonOfMonth(10)
  Output: autumn
  Input:  seasonOfMonth(13)
  Output: unknown
  ```

- **Explanation:** In the starter, month 1 runs `season = 'winter'` and then slides on: `'spring'`, `'summer'` and `'autumn'` overwrite it one after another, and the last assignment wins.
- **Hints:**
  - **Hint 1:** Which season do all the wrong answers share?
  - **Hint 2:** After a case's lines have run, what tells the `switch` to stop?
  - **Hint 3:** Each assignment needs a statement after it that ends the `switch`. Keep the stacked labels.
- **Starter code:**

  ```js
  function seasonOfMonth(month) {
    let season = 'unknown';
    // TODO: almost every month ends up as 'autumn'. Find out why and fix it.
    switch (month) {
      case 12:
      case 1:
      case 2:
        season = 'winter';
      case 3:
      case 4:
      case 5:
        season = 'spring';
      case 6:
      case 7:
      case 8:
        season = 'summer';
      case 9:
      case 10:
      case 11:
        season = 'autumn';
    }
    return season;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Strict Switch

- **Difficulty:** Basic
- **Concepts:** `switch` compares with `===`, converting before comparing
- **Problem description:** A signup form sends the plan code as **text**, such as `'2'`. `planPrice` returns 5 for plan 1, 12 for plan 2, 20 for plan 3, and 0 for any other code. The starter compares with `case 2:`, and a `switch` uses strict equality (`===`), so the number `2` matches but the text `'2'` does not. Convert the code to a number once, before the comparison starts.
- **Input:** `planCode`, a number or number-like text (`2` or `'2'`).
- **Output:** `5`, `12`, `20` or `0`.
- **Constraints:** `Number('abc')` is `NaN`, which matches no case.
- **Example:**

  ```text
  Input:  planPrice(2)
  Output: 12
  Input:  planPrice('2')
  Output: 12
  Input:  planPrice('3')
  Output: 20
  Input:  planPrice('abc')
  Output: 0
  ```

- **Explanation:** For `'2'`, the starter compares `'2' === 2`, which is `false` for every case, so `default` gives 0. After `Number('2')`, the `switch` examines the number 2 and matches `case 2:`.
- **Hints:**
  - **Hint 1:** Run `planPrice(2)` and `planPrice('2')`. What differs about the two inputs?
  - **Hint 2:** `Number(...)` turns number-like text into a number (see the type conversion lesson).
  - **Hint 3:** Change what the `switch` examines: put the converted value inside its parentheses.
- **Starter code:**

  ```js
  function planPrice(planCode) {
    // TODO: the text '2' from a form never matches case 2. Fix it.
    switch (planCode) {
      case 1:
        return 5;
      case 2:
        return 12;
      case 3:
        return 20;
      default:
        return 0;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Zero Is a Real Score

- **Difficulty:** Basic
- **Concepts:** falsy `0` versus a missing value (`undefined`)
- **Problem description:** `scoreMessage` returns `'Score: 85'` when a student has a score, and `'No score yet'` when the score is `undefined` (the test was not taken). A student who scored **0** complains about "No score yet". The starter uses `if (!score)`, but 0 is falsy just like `undefined`, so truthiness cannot tell "nothing here" from "the value is zero". Fix the check.
- **Input:** `score`, a number or `undefined`.
- **Output:** `'Score: '` plus the score, or `'No score yet'`.
- **Constraints:** `score` is `undefined` or a whole number from 0 to 100.
- **Example:**

  ```text
  Input:  scoreMessage(85)
  Output: Score: 85
  Input:  scoreMessage(0)
  Output: Score: 0
  Input:  scoreMessage(undefined)
  Output: No score yet
  ```

- **Explanation:** For 85, `!85` is `false`, so the score is shown. For `undefined`, and also for 0, `!score` is `true`, which is the bug. The fix asks directly whether the score is `undefined`.
- **Hints:**
  - **Hint 1:** What is the difference between "no value was given" and "the value is 0"?
  - **Hint 2:** `===` can ask whether a box holds `undefined`, like any other value.
  - **Hint 3:** Ask directly whether the box holds `undefined`, instead of asking whether it is falsy.
- **Starter code:**

  ```js
  function scoreMessage(score) {
    // TODO: a score of 0 is a real score, but this code says 'No score yet'. Fix it.
    if (!score) {
      return 'No score yet';
    }
    return `Score: ${score}`;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Triangle Kind

- **Difficulty:** Intermediate
- **Concepts:** a validity guard with `||`, then classification with `&&` and `||`
- **Problem description:** Three sides make a triangle only when every side is above 0 **and** every side is shorter than the other two added together. Otherwise return `'not a triangle'`. A valid triangle with three equal sides is `'equilateral'`, with exactly two equal `'isosceles'`, with none equal `'scalene'`. Check validity first, with a guard. Sides 2, 2, 4 are flat: 2 + 2 is not more than 4.
- **Input:** `a`, `b` and `c`, whole numbers (they may be 0 or negative).
- **Output:** `'not a triangle'`, `'equilateral'`, `'isosceles'` or `'scalene'`.
- **Constraints:** `-100 <= a, b, c <= 100`.
- **Example:**

  ```text
  Input:  triangleKind(3, 3, 3)
  Output: equilateral
  Input:  triangleKind(3, 3, 5)
  Output: isosceles
  Input:  triangleKind(3, 4, 5)
  Output: scalene
  Input:  triangleKind(1, 2, 3)
  Output: not a triangle
  ```

- **Explanation:** For `(1, 2, 3)`, 1 + 2 is 3, not more than 3, so the shape is flat and the guard answers. `(3, 3, 5)` is valid (3 + 3 > 5) and has exactly two equal sides.
- **Hints:**
  - **Hint 1:** Write the invalid conditions first: a side of 0 or less, or a side not shorter than the other two together.
  - **Hint 2:** Check each side against the other two: `a + b <= c`, and so on.
  - **Hint 3:** After the guard: all equal, then "any two equal", then the rest.
- **Starter code:**

  ```js
  function triangleKind(a, b, c) {
    // TODO: return 'not a triangle', 'equilateral', 'isosceles' or 'scalene'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Rock, Paper, Scissors

- **Difficulty:** Intermediate
- **Concepts:** nested decisions over two inputs, a `let` boolean, the ternary
- **Problem description:** Two players choose `'rock'`, `'paper'` or `'scissors'`. Rock beats scissors, scissors beats paper, paper beats rock. Return `'draw'`, `'first wins'` or `'second wins'`. You do not need nine branches: handle the draw first, then decide by the first player's choice and ask the one question about the second choice that matters.
- **Input:** `first` and `second`, each exactly one of the three lower-case words.
- **Output:** `'draw'`, `'first wins'` or `'second wins'`.
- **Constraints:** the inputs are always valid.
- **Example:**

  ```text
  Input:  rpsOutcome('rock', 'scissors')
  Output: first wins
  Input:  rpsOutcome('rock', 'paper')
  Output: second wins
  Input:  rpsOutcome('paper', 'paper')
  Output: draw
  ```

- **Explanation:** For `('rock', 'scissors')`, rock beats scissors: the first player wins. For `('rock', 'paper')`, rock wins only against scissors, so the second player wins.
- **Hints:**
  - **Hint 1:** Draw a 3 by 3 table of the nine combinations and mark the winner in each cell.
  - **Hint 2:** After the draw check, each first choice beats exactly one second choice.
  - **Hint 3:** Keep a `let firstWins` box, set it from the first choice, then return one text or the other.
- **Starter code:**

  ```js
  function rpsOutcome(first, second) {
    // TODO: return 'draw', 'first wins' or 'second wins'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Tiered Electricity Bill

- **Difficulty:** Intermediate
- **Concepts:** boundaries with arithmetic in each branch
- **Problem description:** Electricity is charged in **tiers**: the first 100 units cost 2 each, units 101 to 200 cost 3 each, and every unit above 200 costs 5. Each rate applies only to the units **inside its own tier**: 150 units cost 2 for each of the first 100 and 3 for the other 50. Charging every unit at the highest rate reached (`150 * 3`) overcharges.
- **Input:** `units`, a whole number of 0 or more.
- **Output:** the total cost, a whole number.
- **Constraints:** `0 <= units <= 100000`.
- **Example:**

  ```text
  Input:  electricityBill(50)
  Output: 100
  Input:  electricityBill(150)
  Output: 350
  Input:  electricityBill(250)
  Output: 750
  ```

- **Explanation:** For 150 units: `100 * 2 = 200` plus `50 * 3 = 150` gives 350. For 250: 200, plus 300 for the second tier, plus `50 * 5 = 250` gives 750.
- **Hints:**
  - **Hint 1:** Work out the cost of a full first tier and a full second tier. They are fixed numbers.
  - **Hint 2:** In each branch, add the full lower tiers to the units inside this tier times its rate.
  - **Hint 3:** Three branches: up to 100 units, up to 200, and above 200.
- **Starter code:**

  ```js
  function electricityBill(units) {
    // TODO: return the total cost, charging each tier at its own rate
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Twelve-Hour Clock

- **Difficulty:** Intermediate
- **Concepts:** special cases at 0 and 12, a guard clause, template literals
- **Problem description:** Convert an hour from the 24-hour clock (0 to 23) to the 12-hour clock: 0 is `'12 AM'`, 1 to 11 are AM, 12 is `'12 PM'`, and 13 to 23 are PM with 12 subtracted. Outside 0 to 23, return `'Invalid hour'`. A clock face has no "0 AM" or "0 PM", so 0 and 12 need their own branches. Handle invalid input first.
- **Input:** `hour24`, a whole number (possibly outside 0 to 23).
- **Output:** text such as `'9 AM'` or `'12 PM'`, or `'Invalid hour'`.
- **Constraints:** any whole number may be passed.
- **Example:**

  ```text
  Input:  to12HourClock(0)
  Output: 12 AM
  Input:  to12HourClock(12)
  Output: 12 PM
  Input:  to12HourClock(13)
  Output: 1 PM
  Input:  to12HourClock(24)
  Output: Invalid hour
  ```

- **Explanation:** 0 is the first hour of the day, shown as 12 AM. 13 is `13 - 12 = 1` in the afternoon, so `1 PM`. 24 is not an hour of a 24-hour clock.
- **Hints:**
  - **Hint 1:** The boundaries -1/0, 11/12, 12/13 and 23/24 each change the answer.
  - **Hint 2:** Order: invalid first, then 0, then below 12, then exactly 12, then the rest.
  - **Hint 3:** Use template literals, such as `` `${hour24} AM` ``.
- **Starter code:**

  ```js
  function to12HourClock(hour24) {
    // TODO: return text like '9 AM' or '1 PM', or 'Invalid hour' outside 0..23
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Username Rules

- **Difficulty:** Intermediate
- **Concepts:** ordered guard clauses, `.length`, `.includes`, `.startsWith`
- **Problem description:** A signup form checks a username against these rules **in this order** and reports the **first** that fails: shorter than 3 characters `'too short'`; longer than 12 `'too long'`; contains a space `'no spaces allowed'`; starts with an underscore `'cannot start with an underscore'`. A name that passes every rule gives `'ok'`. Use one guard clause per rule. `'  '` (two spaces) breaks two rules but is `'too short'`, because that rule comes first.
- **Input:** `username`, a string.
- **Output:** the first failing message, or `'ok'`.
- **Constraints:** `username` is always a string, possibly empty.
- **Example:**

  ```text
  Input:  usernameProblem('maya_92')
  Output: ok
  Input:  usernameProblem('ab')
  Output: too short
  Input:  usernameProblem('ann lee')
  Output: no spaces allowed
  Input:  usernameProblem('_ann')
  Output: cannot start with an underscore
  ```

- **Explanation:** `'ab'` has 2 characters, so the first guard returns. `'ann lee'` passes the length rules but contains a space. `'maya_92'` passes every guard, so the last line returns `'ok'`.
- **Hints:**
  - **Hint 1:** Each rule gets its own `if` that returns its message, in the stated order.
  - **Hint 2:** Length is `username.length`. Use `username.includes(' ')` and `username.startsWith('_')` for the other two.
  - **Hint 3:** Four guards with early returns, then `return 'ok';` below them.
- **Starter code:**

  ```js
  function usernameProblem(username) {
    // TODO: return the first rule that fails, or 'ok'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Flatten the Pyramid

- **Difficulty:** Intermediate
- **Concepts:** refactoring nested `if` statements into guard clauses
- **Problem description:** A checkout page decides what to do with an order. The starter is correct, but its nested `if` statements form a pyramid: the success case is buried three levels deep. **Rewrite it with guard clauses**: turn each unwanted case away early with a `return`, so the success case ends up flat at the bottom. The behaviour must stay identical, including the order of the checks (login, cart, balance).
- **Input:** `isLoggedIn` (boolean), `itemCount` (whole number), `balance` and `total` (numbers).
- **Output:** One of the four messages above.
- **Constraints:** `itemCount >= 0`. A balance equal to the total is enough.
- **Example:**

  ```text
  Input:  checkoutStatus(true, 2, 50, 40)
  Output: Order placed
  Input:  checkoutStatus(true, 2, 40, 40)
  Output: Order placed
  Input:  checkoutStatus(true, 2, 30, 40)
  Output: Not enough balance
  Input:  checkoutStatus(false, 0, 0, 0)
  Output: Please log in
  ```

- **Explanation:** For `(false, 0, 0, 0)` the order is both logged out and empty, but login is checked first. A balance exactly equal to the total is enough, so `(true, 2, 40, 40)` places the order.
- **Hints:**
  - **Hint 1:** Read the nested version aloud: which message belongs to which question?
  - **Hint 2:** A guard is `if (bad case) { return message; }`: not logged in, no items, not enough balance.
  - **Hint 3:** Keep the order. `return 'Order placed';` is the last line, with no `else`.
- **Starter code:**

  ```js
  function checkoutStatus(isLoggedIn, itemCount, balance, total) {
    // TODO: rewrite this pyramid with guard clauses. The behaviour must not change.
    if (isLoggedIn) {
      if (itemCount > 0) {
        if (balance >= total) {
          return 'Order placed';
        } else {
          return 'Not enough balance';
        }
      } else {
        return 'Your cart is empty';
      }
    } else {
      return 'Please log in';
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Point and Rectangle

- **Difficulty:** Intermediate
- **Concepts:** strict versus inclusive boundaries, ordered questions
- **Problem description:** A rectangle has edges `left` and `right` (x axis) and `bottom` and `top` (y axis). Say where the point `(x, y)` lies: `'inside'` when strictly within, `'on the border'` when exactly on an edge or corner, `'outside'` otherwise. Decide "outside" first. Of the remaining points, one touching any edge is on the border and every other is inside. Mixing up `<` and `<=` moves points between answers.
- **Input:** `x`, `y`, `left`, `bottom`, `right`, `top`, all whole numbers, with `left <= right` and `bottom <= top`.
- **Output:** `'inside'`, `'on the border'` or `'outside'`.
- **Constraints:** `-1000 <= every value <= 1000`.
- **Example:** The rectangle runs from `(0, 0)` to `(10, 5)`:

  ```text
  Input:  pointPosition(5, 2, 0, 0, 10, 5)
  Output: inside
  Input:  pointPosition(0, 3, 0, 0, 10, 5)
  Output: on the border
  Input:  pointPosition(10, 5, 0, 0, 10, 5)
  Output: on the border
  Input:  pointPosition(11, 3, 0, 0, 10, 5)
  Output: outside
  ```

- **Explanation:** `(5, 2)` is strictly between all four edges. `(0, 3)` has `x` equal to `left`. `(10, 5)` is the top-right corner. `(11, 3)` has `x` greater than `right`.
- **Hints:**
  - **Hint 1:** Mark a point for each example on a drawing of the rectangle.
  - **Hint 2:** "Outside" means beyond at least one edge: `x < left || x > right || ...`.
  - **Hint 3:** If the point is not outside, it is on the border when it touches any edge. Otherwise it is inside.
- **Starter code:**

  ```js
  function pointPosition(x, y, left, bottom, right, top) {
    // TODO: return 'inside', 'on the border' or 'outside'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Flip the Condition

- **Difficulty:** Intermediate
- **Concepts:** negating a condition, `!` with parentheses, De Morgan's laws
- **Problem description:** "`value` is inside the window from `low` to `high`, ends included" is `value >= low && value <= high`. Write `isOutsideWindow`, which is `true` when the value is **not** inside. Negate the whole inside condition with `!` and parentheses. The solution then shows a second way without `!`: flip each comparison and swap `&&` for `||`. Both ways must always agree.
- **Input:** `value`, `low` and `high`, numbers with `low <= high`.
- **Output:** `true` when `value` is below `low` or above `high`, otherwise `false`.
- **Constraints:** `low <= high` always holds.
- **Example:**

  ```text
  Input:  isOutsideWindow(5, 1, 10)
  Output: false
  Input:  isOutsideWindow(1, 1, 10)
  Output: false
  Input:  isOutsideWindow(0, 1, 10)
  Output: true
  Input:  isOutsideWindow(11, 1, 10)
  Output: true
  ```

- **Explanation:** 5, and the end value 1, are inside, so "outside" is `false`. 0 is below and 11 is above, so it is `true`. The ends are inside, which is why the flipped comparisons use `<` and `>`.
- **Hints:**
  - **Hint 1:** Write the inside condition as code first. Then think about "not that".
  - **Hint 2:** `!` applies to what follows it. To flip a whole `a && b`, wrap it in parentheses.
  - **Hint 3:** Put `!` in front of the parenthesised inside condition. Check the four examples by hand.
- **Starter code:**

  ```js
  function isOutsideWindow(value, low, high) {
    // TODO: return true when value is NOT inside the window from low to high (ends included)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Count the Questions

- **Difficulty:** Intermediate
- **Concepts:** counting operations, how question order changes the work
- **Problem description:** The grade chain from the lesson asks `score >= 90`, then `>= 80`, `>= 70`, `>= 60`, and stops at the first yes (its final `else` needs no question). Return **how many comparisons** it makes: 95 needs one, 10 needs all four. Count with a `let` box that goes up by 1 before each further question.
- **Input:** `score`, a whole number from 0 to 100.
- **Output:** the number of comparisons made, from 1 to 4.
- **Constraints:** `0 <= score <= 100`.
- **Example:**

  ```text
  Input:  questionsAsked(95)
  Output: 1
  Input:  questionsAsked(85)
  Output: 2
  Input:  questionsAsked(65)
  Output: 4
  Input:  questionsAsked(10)
  Output: 4
  ```

- **Explanation:** 95 passes the first question: one asked. 85 fails the first and passes the second: two. 65 passes the fourth question and 10 fails all four, so both need four.
- **Hints:**
  - **Hint 1:** Number the questions of the chain. For each example, circle where it stops.
  - **Hint 2:** Start with `let questions = 1;` and add 1 before each further question.
  - **Hint 3:** If a question says yes, return the count. After the third failure, the fourth question is also the last.
- **Starter code:**

  ```js
  function questionsAsked(score) {
    // TODO: return how many comparisons the grade chain makes before it settles the grade
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Coupon Checker

- **Difficulty:** Intermediate
- **Concepts:** a decision table turned into code, `switch` with a nested `if`
- **Problem description:** `'SAVE10'` gives `'Discount: 10'` for an order total of 50 or more, otherwise `'Order too small'`. `'MEMBER20'` is for members: a non-member gets `'Members only'`, and a member gets `'Discount: 20'` for 100 or more, otherwise `'Order too small'`. Any other code, including `'save10'`, gives `'Unknown code'`. Turn the table into code, one branch per row.
- **Input:** `code` (a string), `orderTotal` (a number) and `isMember` (a boolean).
- **Output:** one of the four messages above.
- **Constraints:** `orderTotal >= 0`.
- **Example:**

  ```text
  code        member?   total          result
  SAVE10      any       50 or more     Discount: 10
  SAVE10      any       below 50       Order too small
  MEMBER20    no        any            Members only
  MEMBER20    yes       100 or more    Discount: 20
  MEMBER20    yes       below 100      Order too small
  anything else   any   any            Unknown code
  ```

  ```text
  Input:  couponDecision('SAVE10', 50, false)
  Output: Discount: 10
  Input:  couponDecision('MEMBER20', 500, false)
  Output: Members only
  Input:  couponDecision('save10', 80, false)
  Output: Unknown code
  ```

- **Explanation:** For `('MEMBER20', 500, false)` the membership guard answers before the total is looked at. For `('save10', 80, false)` the lower-case code matches no `case`, so `default` runs.
- **Hints:**
  - **Hint 1:** The first deciding fact is the code, compared with exact texts. Which statement fits that?
  - **Hint 2:** Each `case` can hold its own `if` statements. For `'MEMBER20'`, check membership first.
  - **Hint 3:** A `switch` on the code, where every path inside ends in a `return`.
- **Starter code:**

  ```js
  function couponDecision(code, orderTotal, isMember) {
    // TODO: return 'Discount: 10', 'Discount: 20', 'Order too small', 'Members only' or 'Unknown code'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Grade with Plus and Minus

- **Difficulty:** Medium
- **Concepts:** decisions inside decisions, an edge case that breaks a pattern
- **Problem description:** Below 0 or above 100 is `'Invalid score'`; below 60 is `'F'`; 60 to 69 is `'D'` (no signs). From 70 up the letter is C (70s), B (80s) or A (90 to 100), plus a sign from the **last digit** (`score % 10`): 0 to 2 adds `-`, 3 to 6 nothing, 7 to 9 adds `+`. So 82 is `'B-'`, 83 is `'B'`, 87 is `'B+'`. One value breaks the pattern: 100 is `'A+'`, not `'A-'`.
- **Input:** `score`, a whole number (it may be outside 0 to 100).
- **Output:** A grade like `'A-'` or `'D'`, or `'Invalid score'`.
- **Constraints:** Any whole number may be passed.
- **Example:**

  ```text
  Input:  gradeWithSign(83)
  Output: B
  Input:  gradeWithSign(90)
  Output: A-
  Input:  gradeWithSign(99)
  Output: A+
  Input:  gradeWithSign(100)
  Output: A+
  Input:  gradeWithSign(65)
  Output: D
  ```

- **Explanation:** 90 has last digit 0, so `A-`. 99 has last digit 9, so `A+`. 100 is handled before the last digit is looked at. 65 is a plain `'D'`.
- **Hints:**
  - **Hint 1:** Split the work: the letter first, then the sign. Which scores never reach the sign step?
  - **Hint 2:** Guard invalid scores, `'F'`, `'D'` and 100 early.
  - **Hint 3:** Keep the letter in a `let` box starting as `'C'`, then add a sign from the last digit.
- **Starter code:**

  ```js
  function gradeWithSign(score) {
    // TODO: return 'Invalid score', 'F', 'D', or a letter A, B or C with the right sign
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Sort Three Numbers

- **Difficulty:** Medium
- **Concepts:** compare-and-swap, swapping with a spare box, template literal
- **Problem description:** Return three numbers in ascending order as text like `'1, 2, 3'`, using **compare-and-swap**: if two neighbours are in the wrong order, swap them (with a spare box). Put the numbers in three `let` boxes and make three steps: boxes 1 and 2, then boxes 2 and 3, then boxes 1 and 2 again. No `Math.max` and no `.sort()`.
- **Input:** `a`, `b` and `c`, three numbers (negatives and repeats allowed).
- **Output:** The numbers from smallest to largest, like `'1, 2, 3'`.
- **Constraints:** `-1000 <= a, b, c <= 1000`.
- **Example:**

  ```text
  Input:  sortThree(3, 1, 2)
  Output: 1, 2, 3
  Input:  sortThree(3, 2, 1)
  Output: 1, 2, 3
  Input:  sortThree(2, 2, 1)
  Output: 1, 2, 2
  Input:  sortThree(-1, 5, 0)
  Output: -1, 0, 5
  ```

- **Explanation:** For `(3, 1, 2)`: swap the first pair (`1, 3, 2`), swap the second pair (`1, 2, 3`), and the first pair is already in order. After step 2 the largest number is always in the last box.
- **Hints:**
  - **Hint 1:** Sort three playing cards by hand: compare neighbours, and swap them if they are in the wrong order.
  - **Hint 2:** Use three `let` boxes. A swap saves one value in a spare box first.
  - **Hint 3:** Three separate `if`s: first > second, then second > third, then first > second again.
- **Starter code:**

  ```js
  function sortThree(a, b, c) {
    // TODO: compare-and-swap the three numbers, then return them as text like '1, 2, 3'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Interval Relation

- **Difficulty:** Medium
- **Concepts:** ordered classification of two ranges, boundaries that touch
- **Problem description:** Two events each last from a start to an end, both included (`start <= end`). Classify the pair: `'apart'` (no shared point), `'same'` (identical ends), `'a contains b'` or `'b contains a'` (one lies within the other, and they are not the same), otherwise `'overlap'`. Ranges that merely touch (1 to 5 and 5 to 9) share the point 5, so they overlap.
- **Input:** `aStart`, `aEnd`, `bStart` and `bEnd`, whole numbers with `aStart <= aEnd` and `bStart <= bEnd`.
- **Output:** One of the five phrases above.
- **Constraints:** `0 <= every value <= 1000`.
- **Example:**

  ```text
  Input:  intervalRelation(1, 5, 6, 9)
  Output: apart
  Input:  intervalRelation(1, 5, 5, 9)
  Output: overlap
  Input:  intervalRelation(1, 10, 3, 4)
  Output: a contains b
  Input:  intervalRelation(2, 6, 2, 6)
  Output: same
  ```

- **Explanation:** For `(1, 5, 6, 9)` the first range ends at 5, before the second starts at 6: apart. For `(1, 5, 5, 9)` they share the point 5 and neither contains the other.
- **Hints:**
  - **Hint 1:** Draw each example on a number line.
  - **Hint 2:** Apart means one range ends before the other starts.
  - **Hint 3:** Ask in order: apart, same, a contains b, b contains a. What is left is `'overlap'`.
- **Starter code:**

  ```js
  function intervalRelation(aStart, aEnd, bStart, bEnd) {
    // TODO: return 'apart', 'same', 'a contains b', 'b contains a' or 'overlap'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Valid Calendar Date

- **Difficulty:** Medium
- **Concepts:** a `switch` for month lengths, the leap-year rule, guard clauses
- **Problem description:** Return `true` when the date exists: year at least 1, month 1 to 12, day from 1 up to the days in that month. April, June, September and November have 30 days, February has 29 in a leap year and 28 otherwise, and the rest have 31. A leap year divides by 4, except that years dividing by 100 must also divide by 400. Reject impossible values first, then work out the month length.
- **Input:** `year`, `month` and `day`, whole numbers (possibly out of range).
- **Output:** `true` or `false`.
- **Constraints:** any whole numbers may be passed.
- **Example:**

  ```text
  Input:  isValidDate(2024, 2, 29)
  Output: true
  Input:  isValidDate(2023, 2, 29)
  Output: false
  Input:  isValidDate(1900, 2, 29)
  Output: false
  Input:  isValidDate(2023, 4, 31)
  Output: false
  Input:  isValidDate(2023, 13, 1)
  Output: false
  ```

- **Explanation:** 2024 is a leap year, so February has 29 days; 2023 is not. 1900 divides by 100 but not by 400, so it is not a leap year. April has 30 days, and there is no month 13.
- **Hints:**
  - **Hint 1:** Which values are wrong whatever the month? Turn those away first.
  - **Hint 2:** Keep the days in a `let` box: assume 31, then let a `switch` change it.
  - **Hint 3:** The answer is `day <= daysInThisMonth`. Remember `break` after each group.
- **Starter code:**

  ```js
  function isValidDate(year, month, day) {
    // TODO: return true only when the date exists (leap years included)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Earlier Date

- **Difficulty:** Medium
- **Concepts:** a three-level comparison, ordered decisions, the ternary operator
- **Problem description:** Return `-1` when the first date is earlier, `1` when it is later, and `0` when they are the same day. Compare like words: the **year** decides first; only if the years are equal does the **month** matter; only if the months are equal too does the **day** decide. Checking month and day alone gets 31 December 2024 versus 1 January 2025 wrong.
- **Input:** `year1`, `month1`, `day1`, `year2`, `month2` and `day2`, whole numbers describing two valid dates.
- **Output:** `-1`, `0` or `1`.
- **Constraints:** both dates are valid calendar dates.
- **Example:**

  ```text
  Input:  compareDates(2023, 5, 10, 2024, 1, 1)
  Output: -1
  Input:  compareDates(2024, 3, 1, 2024, 2, 28)
  Output: 1
  Input:  compareDates(2024, 2, 28, 2024, 2, 28)
  Output: 0
  Input:  compareDates(2025, 1, 1, 2024, 12, 31)
  Output: 1
  ```

- **Explanation:** In the first call the years differ, so 2023 against 2024 settles it. In the second the months decide. In the last the years differ, so the smaller month and day of 2025-01-01 do not matter.
- **Hints:**
  - **Hint 1:** Think of year, month and day as three letters of a word. Which is compared first?
  - **Hint 2:** If the years differ, return the answer before looking at the months.
  - **Hint 3:** Do the same test for months, then days. Finally return 0.
- **Starter code:**

  ```js
  function compareDates(year1, month1, day1, year2, month2, day2) {
    // TODO: return -1 if the first date is earlier, 1 if it is later, 0 if they are the same
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Age on a Date

- **Difficulty:** Medium
- **Concepts:** `&&` and `||` with correct parentheses, a named boolean
- **Problem description:** Work out a person's age in whole years on a date. Start with the year difference, then subtract 1 if the birthday has **not yet happened**: the month is before the birth month, or it is the birth month and the day is before the birth day. The shortcut `month < birthMonth || day < birthDay` is wrong: on 1 July the day (1) is below a 15 June birthday's day, yet that birthday has passed.
- **Input:** `birthYear`, `birthMonth`, `birthDay`, `year`, `month`, `day`: whole numbers.
- **Output:** The age in whole years.
- **Constraints:** both dates are valid and the date of the question is on or after the birth date.
- **Example:**

  ```text
  Input:  ageOnDate(2000, 6, 15, 2024, 6, 14)
  Output: 23
  Input:  ageOnDate(2000, 6, 15, 2024, 6, 15)
  Output: 24
  Input:  ageOnDate(2000, 6, 15, 2024, 7, 1)
  Output: 24
  Input:  ageOnDate(2000, 6, 15, 2000, 6, 15)
  Output: 0
  ```

- **Explanation:** The year difference is 24 in the first three calls. On 14 June the birthday is tomorrow: 23. On the day itself and on 1 July: 24. On the day of birth: 0.
- **Hints:**
  - **Hint 1:** Start with `let age = year - birthYear;`. When is that one too big?
  - **Hint 2:** Not reached: the month is earlier, or the months are equal and the day is earlier. Put the second pair in parentheses.
  - **Hint 3:** Name the whole condition with a `const`, then subtract 1 in an `if`.
- **Starter code:**

  ```js
  function ageOnDate(birthYear, birthMonth, birthDay, year, month, day) {
    // TODO: return the age in whole years on the given date
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Compass Turn

- **Difficulty:** Medium
- **Concepts:** a `switch` inside a `switch`, a two-way decision table
- **Problem description:** A robot faces `'N'`, `'E'`, `'S'` or `'W'`. Return its heading after a turn of `'left'`, `'right'` or `'around'` (a half turn). Any other heading or turn gives `'unknown'`. The answer depends on **two** inputs, so use an outer `switch` on the heading and an inner `switch` on the turn. Every path returns, so no `break` is needed. Each table row is an outer `case`; each cell is an inner `return`.
- **Input:** `heading` and `turn`, both strings.
- **Output:** `'N'`, `'E'`, `'S'`, `'W'`, or `'unknown'`.
- **Constraints:** any text may be passed for either input.
- **Example:**

  ```text
  heading    left   right   around
  N           W      E       S
  E           N      S       W
  S           E      W       N
  W           S      N       E
  ```

  ```text
  Input:  turnCompass('N', 'right')
  Output: E
  Input:  turnCompass('W', 'right')
  Output: N
  Input:  turnCompass('S', 'around')
  Output: N
  Input:  turnCompass('X', 'left')
  Output: unknown
  ```

- **Explanation:** Facing west and turning right (clockwise) gives north. `'X'` is not a heading, so the outer `switch` falls to its `default`.
- **Hints:**
  - **Hint 1:** Say each row aloud: "facing north, left gives west, right gives east, around gives south".
  - **Hint 2:** An outer `switch (heading)`, with a complete inner `switch (turn)` in each case.
  - **Hint 3:** Every inner `switch` needs its own `default` that returns `'unknown'`.
- **Starter code:**

  ```js
  function turnCompass(heading, turn) {
    // TODO: use a switch inside a switch to return the new heading, or 'unknown'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Binary Search Decision

- **Difficulty:** Medium
- **Concepts:** a three-way decision, halving a range, `Math.floor`
- **Problem description:** The secret number lies between `low` and `high`, both included. A clever player always guesses the **middle**, `Math.floor((low + high) / 2)`. You know the secret (`target`). Return `'found at M'` if the guess `M` is right; otherwise return the range that is left as `'search A-B'`, never including the guess. Repeating this is **binary search**: each step discards about half the numbers.
- **Input:** `low`, `high` and `target`, whole numbers with `low <= target <= high`.
- **Output:** `'found at M'`, or `'search A-B'` with the new range.
- **Constraints:** `1 <= low <= high <= 1000`.
- **Example:**

  ```text
  Input:  searchStep(1, 100, 50)
  Output: found at 50
  Input:  searchStep(1, 100, 30)
  Output: search 1-49
  Input:  searchStep(1, 100, 75)
  Output: search 51-100
  Input:  searchStep(3, 4, 4)
  Output: search 4-4
  ```

- **Explanation:** For `(1, 100, 30)` the middle is `Math.floor(101 / 2)`, which is 50. 30 is smaller, so the secret is in 1 to 49. For `(3, 4, 4)` the middle is 3, so only 4 is left.
- **Hints:**
  - **Hint 1:** Work out the middle first and keep it in a `const`.
  - **Hint 2:** Three outcomes: equal to, below, or above the middle.
  - **Hint 3:** Below: from `low` to one under the middle. Above: from one over the middle to `high`.
- **Starter code:**

  ```js
  function searchStep(low, high, target) {
    // TODO: return 'found at M', or the smaller range to search as 'search A-B'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Ordinal Suffix

- **Difficulty:** Medium
- **Concepts:** exceptions checked before the general rule, `%` with 10 and 100, `switch`
- **Problem description:** Turn a positive number into its ordinal: `'1st'`, `'2nd'`, `'3rd'`, `'4th'`, `'21st'`. The last digit decides: 1 gives `st`, 2 gives `nd`, 3 gives `rd`, anything else `th`. One exception must be checked **first**: numbers ending in 11, 12 or 13 use `th` (`'11th'`, `'112th'`), or 11 would become `'11st'`. `n % 10` is the last digit and `n % 100` the last two.
- **Input:** `n`, a whole number of 1 or more.
- **Output:** the number followed by its suffix, as text.
- **Constraints:** `1 <= n <= 100000`.
- **Example:**

  ```text
  Input:  ordinalOf(1)
  Output: 1st
  Input:  ordinalOf(12)
  Output: 12th
  Input:  ordinalOf(22)
  Output: 22nd
  Input:  ordinalOf(111)
  Output: 111th
  Input:  ordinalOf(101)
  Output: 101st
  ```

- **Explanation:** 22 ends in 2, and 22 is not 11 to 13: `nd`. 12 is an exception: `th`. 111 ends in 11: `th`. 101 ends in 01, so its last digit 1 applies: `st`.
- **Hints:**
  - **Hint 1:** Which numbers break the "last digit" rule? What do they share?
  - **Hint 2:** Ask the exception question first: is `n % 100` from 11 to 13?
  - **Hint 3:** Then a `switch` on `n % 10` with cases 1, 2 and 3 and a `default`.
- **Starter code:**

  ```js
  function ordinalOf(n) {
    // TODO: return the number with st, nd, rd or th, for example '22nd'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Day of the Week

- **Difficulty:** Medium
- **Concepts:** a shift rule, arithmetic with `Math.floor` and `%`, a `switch`
- **Problem description:** Name the weekday of a date with **Zeller's congruence**, a formula that turns a date into a number `h` from 0 to 6. Follow the steps in order. January and February count as months 13 and 14 of the **previous** year. Use `let` boxes for the adjusted month and year so the inputs stay unchanged, and a `switch` on `h` to pick the name.

  ```text
  if month is 1 or 2:  month = month + 12  and  year = year - 1
  K = year % 100                     (the year within its century)
  J = Math.floor(year / 100)         (the century)
  h = (day + Math.floor(13 * (month + 1) / 5) + K + Math.floor(K / 4) + Math.floor(J / 4) + 5 * J) % 7
  h:  0 Saturday, 1 Sunday, 2 Monday, 3 Tuesday, 4 Wednesday, 5 Thursday, 6 Friday
  ```
- **Input:** `year`, `month` and `day` of a valid date.
- **Output:** the English weekday name, such as `'Saturday'`.
- **Constraints:** `1900 <= year <= 2100`, and the date is valid.
- **Example:**

  ```text
  Input:  dayOfWeek(2000, 1, 1)
  Output: Saturday
  Input:  dayOfWeek(2024, 2, 29)
  Output: Thursday
  Input:  dayOfWeek(1969, 7, 20)
  Output: Sunday
  Input:  dayOfWeek(2023, 10, 31)
  Output: Tuesday
  ```

- **Explanation:** For 1 January 2000 the shift makes it month 13 of 1999, so `K` is 99 and `J` is 19. The sum is 259, and 259 % 7 is 0: Saturday.
- **Hints:**
  - **Hint 1:** Do the first example by hand to reach `h = 0` before coding.
  - **Hint 2:** Change the adjusted month and year in an `if` for months below 3.
  - **Hint 3:** Compute `K`, `J` and `h` in `const` boxes, then `switch (h)` with seven cases.
- **Starter code:**

  ```js
  function dayOfWeek(year, month, day) {
    // TODO: apply Zeller's congruence and return the weekday name
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can write `if / else if / else` and say which single block runs for any input.
- [ ] I can translate "at least", "more than", "at most", "fewer than" and "between ... inclusive" into comparisons, and test both sides of each boundary.
- [ ] I can combine conditions with `&&`, `||`, `!` and parentheses, and check them with a truth table.
- [ ] I can order a chain so that earlier "no" answers carry forward, and use separate `if` statements when facts are independent.
- [ ] I can replace nested `if` pyramids with guard clauses and early `return`.
- [ ] I can write a `switch` with `break`, stacked cases and `default`, and explain fall-through and `===` matching.
- [ ] I can choose between `if / else`, the ternary operator and `switch`.
- [ ] I can say which values are truthy or falsy, and avoid the trap of treating `0` as "missing".
- [ ] I can fix `=` for `===`, a chained comparison, an off-by-one boundary and a missing `break` on sight.
- [ ] I can write largest-so-far, compare-and-swap and a halving step using only decisions.

## Solutions and Explanations

### Solution 01: Open or Closed Sign

```js
const assert = require('node:assert/strict');

function doorSign(isOpen) {
  if (isOpen) {
    return 'We are open';
  }
  return 'Sorry, we are closed';
}

assert.equal(doorSign(true), 'We are open');
assert.equal(doorSign(false), 'Sorry, we are closed');
assert.equal(doorSign(3 > 2), 'We are open'); // additional test: a comparison also works out to a boolean
console.log('Solution 01: all tests passed');
```

**Approach:** `if (isOpen)` is a complete question, because `isOpen` already holds `true` or `false`. Writing `isOpen === true` would ask the same thing in more words. When the answer is yes, the block returns the first sentence and the function ends, so the second `return` is reached only when the block was skipped. No `else` is needed.

**Dry run (input false):**

| Step | Question or line | Answer | What happens |
|---|---|---|---|
| 1 | call `doorSign(false)` | | `isOpen` holds `false` |
| 2 | `if (isOpen)` | `false` | the block is skipped |
| 3 | `return 'Sorry, we are closed';` | | the function ends with this text |

**Time complexity:** O(1). One question and one `return`.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** The input has only two possible values, and both are tested. `doorSign(3 > 2)` shows that any expression that works out to a boolean can be passed in.

**Additional test:** `doorSign(3 > 2)` returns `'We are open'` (also asserted in the code above).

### Solution 02: Pass or Fail

```js
const assert = require('node:assert/strict');

function examResult(score) {
  if (score >= 50) {
    return 'pass';
  } else {
    return 'fail';
  }
}

assert.equal(examResult(72), 'pass');
assert.equal(examResult(50), 'pass'); // boundary: exactly 50 passes
assert.equal(examResult(49), 'fail'); // boundary: one below
assert.equal(examResult(0), 'fail'); // edge case: the lowest score
assert.equal(examResult(100), 'pass'); // additional test: the highest score
console.log('Solution 02: all tests passed');
```

**Approach:** "50 or more" is `score >= 50`. The `>=` includes 50 itself, whereas `>` would turn 50 into a fail. The `else` block needs no question: it is reached exactly when the question above said no, which means the score is below 50.

**Dry run (input 49):**

| Step | Question or line | Answer | What happens |
|---|---|---|---|
| 1 | call `examResult(49)` | | `score` holds 49 |
| 2 | `score >= 50` | `false` (49 is below 50) | the `if` block is skipped |
| 3 | `else` block: `return 'fail';` | | the function ends with `'fail'` |

**Time complexity:** O(1). One comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** The values on each side of the boundary (49 and 50) and the ends of the range (0 and 100) are all tested.

**Additional test:** `examResult(100)` returns `'pass'` (also asserted in the code above).

### Solution 03: Bonus Points

```js
const assert = require('node:assert/strict');

function pointsWithBonus(points) {
  let total = points;
  if (points >= 100) {
    total = total + 10;
  }
  return total;
}

assert.equal(pointsWithBonus(100), 110);
assert.equal(pointsWithBonus(99), 99); // boundary: one below keeps its points
assert.equal(pointsWithBonus(250), 260);
assert.equal(pointsWithBonus(0), 0); // edge case: zero points, block skipped
console.log('Solution 03: all tests passed');
```

**Approach:** The answer is either the input or the input plus 10, so keep it in a `let` box that starts as a copy of `points`. The `if` has no `else`, because the "otherwise" path does nothing: the box simply stays as it is. Every path then ends at the single `return total;`.

**Dry run (input 100):**

| Step | Question or line | `points` | `total` |
|---|---|---|---|
| 1 | call `pointsWithBonus(100)` | 100 | (none) |
| 2 | `let total = points;` | 100 | 100 |
| 3 | `points >= 100` is `true`, so the block runs: `total = total + 10;` | 100 | 110 |
| 4 | `return total;` hands back 110 | 100 | 110 |

**Time complexity:** O(1). One comparison and at most one addition.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** 99 (just below the boundary) keeps its points, 100 (on it) gets the bonus, and 0 shows that nothing breaks when the block is skipped.

**Additional test:** `pointsWithBonus(250)` returns `260` (also asserted in the code above).

### Solution 04: Password Gate

```js
const assert = require('node:assert/strict');

function gateMessage(attempt) {
  if (attempt === 'open sesame') {
    return 'Access granted';
  } else {
    return 'Access denied';
  }
}

assert.equal(gateMessage('open sesame'), 'Access granted');
assert.equal(gateMessage('Open Sesame'), 'Access denied'); // additional test: capital letters matter
assert.equal(gateMessage(''), 'Access denied'); // edge case: empty text
assert.equal(gateMessage('open sesame '), 'Access denied'); // a trailing space is a different text
console.log('Solution 04: all tests passed');
```

**Approach:** `===` compares two pieces of text character by character, and any difference at all makes the answer `false`. That is why the three near-misses (wrong capitals, nothing at all, an extra space) are all denied. The secret phrase is written in the code exactly once, inside the condition.

**Dry run (input 'Open Sesame'):**

| Step | Question or line | Answer | What happens |
|---|---|---|---|
| 1 | call `gateMessage('Open Sesame')` | | `attempt` holds `'Open Sesame'` |
| 2 | `attempt === 'open sesame'` | `false` (`'O'` differs from `'o'` at the first character) | the `if` block is skipped |
| 3 | `else` block: `return 'Access denied';` | | the function ends |

**Time complexity:** O(1) for this fixed 11-character phrase (in general a text comparison is proportional to the text length).

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Empty text, different capitals and a trailing space are all denied. If capitals should not matter, lower-case the attempt first with `.toLowerCase()`.

**Additional test:** `gateMessage('Open Sesame')` returns `'Access denied'` (also asserted in the code above).

### Solution 05: Temperature Feel

```js
const assert = require('node:assert/strict');

function temperatureFeel(celsius) {
  if (celsius < 10) {
    return 'cold';
  } else if (celsius < 25) {
    return 'mild';
  } else {
    return 'hot';
  }
}

assert.equal(temperatureFeel(9), 'cold');
assert.equal(temperatureFeel(10), 'mild'); // boundary: 10 is the first mild value
assert.equal(temperatureFeel(24), 'mild');
assert.equal(temperatureFeel(25), 'hot'); // boundary: 25 is the first hot value
assert.equal(temperatureFeel(-5), 'cold'); // additional test: a negative temperature
console.log('Solution 05: all tests passed');
```

**Approach:** The decision table has three rows, and the chain needs only two questions because the last row is "everything else". By the time the computer reaches `celsius < 25`, the first question has already said no, so the temperature is at least 10. That is why the second question does not need to say "10 or more".

**Dry run (input 24):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | call `temperatureFeel(24)` | | `celsius` holds 24 |
| 2 | `celsius < 10` | `false` | skip the first block |
| 3 | `celsius < 25` | `true` | `return 'mild';` ends the function |
| 4 | the final `else` | never reached | the function has already ended |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Both boundaries are tested from both sides (9/10 and 24/25), plus a negative value.

**Additional test:** `temperatureFeel(-5)` returns `'cold'` (also asserted in the code above).

### Solution 06: Traffic Light Action

```js
const assert = require('node:assert/strict');

function lightAction(color) {
  if (color === 'red') {
    return 'stop';
  } else if (color === 'yellow') {
    return 'slow down';
  } else if (color === 'green') {
    return 'go';
  } else {
    return 'unknown light';
  }
}

assert.equal(lightAction('yellow'), 'slow down');
assert.equal(lightAction('red'), 'stop');
assert.equal(lightAction('green'), 'go');
assert.equal(lightAction('purple'), 'unknown light');
assert.equal(lightAction('Red'), 'unknown light'); // additional test: capital letters do not match
assert.equal(lightAction(''), 'unknown light'); // edge case: empty text
console.log('Solution 06: all tests passed');
```

**Approach:** Each question compares the input with one known word. The chain stops at the first match, and the final `else` catches everything else, so the function always returns something. The three colour questions are independent of one another (a colour cannot be two words at once), so their order does not change the answers.

**Dry run (input 'yellow'):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | call `lightAction('yellow')` | | `color` holds `'yellow'` |
| 2 | `color === 'red'` | `false` | skip |
| 3 | `color === 'yellow'` | `true` | `return 'slow down';` ends the function |
| 4 | the `'green'` question and the `else` | never reached | the function has ended |

**Time complexity:** O(1). At most three comparisons of short texts.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Empty text, a wrong capital letter and an unknown colour all reach the `else`. Making the function case-insensitive would need `color.toLowerCase()` first.

**Additional test:** `lightAction('Red')` returns `'unknown light'` (also asserted in the code above).

### Solution 07: Ride Height Check

```js
const assert = require('node:assert/strict');

function rideDecision(heightCm, age) {
  if (heightCm >= 120 && age >= 8) {
    return 'Enjoy the ride';
  } else {
    return 'Sorry, not yet';
  }
}

assert.equal(rideDecision(120, 8), 'Enjoy the ride'); // both boundaries met exactly
assert.equal(rideDecision(119, 8), 'Sorry, not yet'); // height one below
assert.equal(rideDecision(120, 7), 'Sorry, not yet'); // age one below
assert.equal(rideDecision(150, 30), 'Enjoy the ride'); // additional test: comfortably inside
assert.equal(rideDecision(100, 5), 'Sorry, not yet'); // edge case: both rules failed
console.log('Solution 07: all tests passed');
```

**Approach:** `&&` is `true` only when both sides are `true`, so a single failed rule is enough to refuse. Each side is a complete comparison. The tests use values exactly on each boundary and one below it, once per rule, so a `>` written instead of `>=` would be caught.

**Dry run (input 120 and 7):**

| Step | Expression | Value |
|---|---|---|
| 1 | call `rideDecision(120, 7)` | `heightCm` is 120, `age` is 7 |
| 2 | `heightCm >= 120` | `true` |
| 3 | `age >= 8` | `false` |
| 4 | `true && false` | `false`, so the `else` block runs |
| 5 | `return 'Sorry, not yet';` | the function ends |

**Time complexity:** O(1). Two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Each boundary is tested from both sides, and one case fails both rules. `&&` skips the right side when the left side is `false`, which changes nothing here.

**Additional test:** `rideDecision(150, 30)` returns `'Enjoy the ride'` (also asserted in the code above).

### Solution 08: Day Off

```js
const assert = require('node:assert/strict');

function dayOffStatus(day) {
  if (day === 'Saturday' || day === 'Sunday') {
    return 'day off';
  } else {
    return 'work day';
  }
}

assert.equal(dayOffStatus('Saturday'), 'day off');
assert.equal(dayOffStatus('Sunday'), 'day off');
assert.equal(dayOffStatus('Monday'), 'work day');
assert.equal(dayOffStatus('saturday'), 'work day'); // additional test: lower-case does not match
assert.equal(dayOffStatus(''), 'work day'); // edge case: empty text
console.log('Solution 08: all tests passed');
```

**Approach:** `||` is `true` when at least one side is `true`. Each side is a full question: `day === 'Saturday'` and `day === 'Sunday'`. The wrong version, `day === 'Saturday' || 'Sunday'`, uses the text `'Sunday'` on its own as the right side. Non-empty text is truthy, so that condition would say yes for every possible input.

**Dry run (input 'Sunday'):**

| Step | Expression | Value |
|---|---|---|
| 1 | call `dayOffStatus('Sunday')` | `day` is `'Sunday'` |
| 2 | `day === 'Saturday'` | `false` |
| 3 | `day === 'Sunday'` | `true` |
| 4 | `false \|\| true` | `true`, so the `if` block runs |
| 5 | `return 'day off';` | the function ends |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** A lower-case `'saturday'` and empty text are work days, because text comparison is exact.

**Additional test:** `dayOffStatus('saturday')` returns `'work day'` (also asserted in the code above).

### Solution 09: Umbrella Advice

```js
const assert = require('node:assert/strict');

function umbrellaAdvice(isRaining, hasUmbrella) {
  if (isRaining && !hasUmbrella) {
    return 'Buy an umbrella';
  } else if (isRaining) {
    return 'Take your umbrella';
  } else {
    return 'No umbrella needed';
  }
}

assert.equal(umbrellaAdvice(true, false), 'Buy an umbrella');
assert.equal(umbrellaAdvice(true, true), 'Take your umbrella');
assert.equal(umbrellaAdvice(false, false), 'No umbrella needed');
assert.equal(umbrellaAdvice(false, true), 'No umbrella needed'); // additional test: the fourth combination
console.log('Solution 09: all tests passed');
```

**Approach:** The truth table has four rows. Only (raining, no umbrella) needs buying. Among the remaining rows, raining means "take it", and everything else needs nothing. The chain asks the most specific question first. When the second question `isRaining` is reached, the first has said no, so the person is raining **and** has an umbrella, and no `&&` is needed there.

```text
isRaining  hasUmbrella  answer
true       false        Buy an umbrella
true       true         Take your umbrella
false      false        No umbrella needed
false      true         No umbrella needed
```

**Dry run (input true and true):**

| Step | Expression | Value |
|---|---|---|
| 1 | call `umbrellaAdvice(true, true)` | `isRaining` is `true`, `hasUmbrella` is `true` |
| 2 | `!hasUmbrella` | `false` |
| 3 | `isRaining && !hasUmbrella` | `true && false`, which is `false` |
| 4 | `else if (isRaining)` | `true`, so `return 'Take your umbrella';` |

**Time complexity:** O(1). At most two questions.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** All four input combinations are tested. A person who is not in the rain never needs to buy an umbrella, even when they have none.

**Additional test:** `umbrellaAdvice(false, true)` returns `'No umbrella needed'` (also asserted in the code above).

### Solution 10: Show the Sign

```js
const assert = require('node:assert/strict');

function signedText(number) {
  return `${number >= 0 ? '+' : ''}${number}`;
}

assert.equal(signedText(5), '+5');
assert.equal(signedText(0), '+0'); // boundary: zero counts as 0 or more
assert.equal(signedText(-3), '-3');
assert.equal(signedText(2.5), '+2.5'); // additional test: a decimal
assert.equal(signedText(-0.5), '-0.5'); // edge case: a negative decimal
console.log('Solution 10: all tests passed');
```

**Approach:** The question is `number >= 0`. The ternary `number >= 0 ? '+' : ''` is an **expression** that works out to `'+'` when the answer is yes and to empty text otherwise. A template literal then glues that prefix to the number. No `if` is needed, because only a value is being chosen, not an action.

**Dry run (input -3):**

| Step | Expression | Value |
|---|---|---|
| 1 | call `signedText(-3)` | `number` holds -3 |
| 2 | `number >= 0` | `false` |
| 3 | `number >= 0 ? '+' : ''` | `''` (the part after the colon) |
| 4 | the template `${''}${number}` | `'' + '-3'`, which is `'-3'` |
| 5 | `return` hands back `'-3'` | |

**Time complexity:** O(1). One comparison and one short piece of text.

**Space complexity:** O(1) auxiliary. The result text has a fixed small length.

**Edge cases:** Zero gets a `+`, because `0 >= 0` is `true`. Negative numbers already contain their `-`, so the prefix must be empty, never a second sign.

**Additional test:** `signedText(2.5)` returns `'+2.5'` (also asserted in the code above).

### Solution 11: Fix the Boundary

```js
const assert = require('node:assert/strict');

function topTwoGrades(score) {
  if (score >= 90) {
    return 'A';
  }
  return 'B';
}

assert.equal(topTwoGrades(90), 'A'); // the boundary value that exposed the bug
assert.equal(topTwoGrades(89), 'B');
assert.equal(topTwoGrades(100), 'A');
assert.equal(topTwoGrades(91), 'A'); // additional test: just above the boundary
assert.equal(topTwoGrades(80), 'B'); // edge case: the lowest score this function sees
console.log('Solution 11: all tests passed');
```

**Approach:** "90 or more" means 90 is included, so the symbol is `>=`. With `>` the boundary value is treated as if it were below the line. The other four inputs gave the right answer even with the bug, which is why boundary values are the ones to test. Whenever English says "at least", "or more" or "or fewer", ask whether the boundary belongs to that side.

**Dry run (input 90):**

| Step | Question | Buggy `score > 90` | Fixed `score >= 90` |
|---|---|---|---|
| 1 | call `topTwoGrades(90)` | `score` holds 90 | `score` holds 90 |
| 2 | the condition | `false` (90 is not more than 90) | `true` (90 is equal to 90) |
| 3 | result | falls to `return 'B';` | `return 'A';` |

**Time complexity:** O(1). One comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** 90 (on the boundary) is the case that matters. 89 and 91 sit on either side of it, and 80 and 100 are the ends of the allowed range.

**Additional test:** `topTwoGrades(91)` returns `'A'` (also asserted in the code above).

### Solution 12: Day Number to Name

```js
const assert = require('node:assert/strict');

function dayName(dayNumber) {
  switch (dayNumber) {
    case 1:
      return 'Monday';
    case 2:
      return 'Tuesday';
    case 3:
      return 'Wednesday';
    case 4:
      return 'Thursday';
    case 5:
      return 'Friday';
    case 6:
      return 'Saturday';
    case 7:
      return 'Sunday';
    default:
      return 'Invalid day';
  }
}

assert.equal(dayName(1), 'Monday');
assert.equal(dayName(7), 'Sunday');
assert.equal(dayName(8), 'Invalid day');
assert.equal(dayName(0), 'Invalid day'); // edge case: just below the valid range
assert.equal(dayName(3.5), 'Invalid day'); // additional test: a decimal matches no case
console.log('Solution 12: all tests passed');
```

**Approach:** The input is compared with exact values, never with ranges, which is what `switch` is for. Each `case` returns, so the function ends at the first match and no `break` is needed. `default` plays the role of a final `else`: it runs when no case matched, which covers 0, 8, negative numbers and decimals.

**Dry run (input 3):**

| Step | What the computer does |
|---|---|
| 1 | The call starts and `dayNumber` holds 3. |
| 2 | `case 1:` and `case 2:` are compared with `===` and do not match, so their lines are skipped. |
| 3 | `case 3:` matches (`3 === 3`), so its line runs: `return 'Wednesday';`. |
| 4 | The function ends. The cases for 4 to 7 and `default` are never looked at. |

**Time complexity:** O(1). At most seven comparisons, a fixed number.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** 0 and 8 are the values next to the valid range. A decimal such as 3.5 is not `===` to any case, so it reaches `default`.

**Additional test:** `dayName(3.5)` returns `'Invalid day'` (also asserted in the code above).

### Solution 13: Thirty Days Hath September

```js
const assert = require('node:assert/strict');

function daysInMonth(month) {
  switch (month) {
    case 4:
    case 6:
    case 9:
    case 11:
      return 30;
    case 2:
      return 28;
    case 1:
    case 3:
    case 5:
    case 7:
    case 8:
    case 10:
    case 12:
      return 31;
    default:
      return 0;
  }
}

assert.equal(daysInMonth(4), 30);
assert.equal(daysInMonth(12), 31);
assert.equal(daysInMonth(13), 0);
assert.equal(daysInMonth(2), 28);
assert.equal(daysInMonth(0), 0); // edge case: just below the first month
assert.equal(daysInMonth(11), 30); // additional test: the last month of the 30-day group
console.log('Solution 13: all tests passed');
```

**Approach:** Group the months by their answer and give each group one `return`. A `case` label with no lines under it falls through into the next label, so `case 4:` through `case 11:` all end at `return 30;`. This is fall-through used on purpose, and it is safe here because each group ends in a `return`.

**Dry run (input 6):**

| Step | What the computer does |
|---|---|
| 1 | The call starts and `month` holds 6. |
| 2 | `case 4:` does not match (`6 === 4` is `false`), so the computer moves on to the next label. |
| 3 | `case 6:` matches, so it jumps to that label. |
| 4 | `case 6:` has no lines of its own, so execution slides down past `case 9:` and `case 11:` (labels do no work) to `return 30;`. |
| 5 | The function ends with 30. |

**Time complexity:** O(1). A fixed number of comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** 0 and 13 are the neighbours of the valid range and give 0. February is 28 because leap years are ignored (Problem 44 handles them).

**Additional test:** `daysInMonth(11)` returns `30` (also asserted in the code above).

### Solution 14: Fix the Order

```js
const assert = require('node:assert/strict');

function ageGroup(age) {
  if (age < 2) {
    return 'baby';
  } else if (age < 13) {
    return 'child';
  } else if (age < 20) {
    return 'teen';
  } else if (age < 65) {
    return 'adult';
  } else {
    return 'senior';
  }
}

assert.equal(ageGroup(1), 'baby');
assert.equal(ageGroup(13), 'teen');
assert.equal(ageGroup(64), 'adult');
assert.equal(ageGroup(65), 'senior');
assert.equal(ageGroup(12), 'child'); // additional test: the top of the child range
assert.equal(ageGroup(0), 'baby'); // edge case: the lowest age
assert.equal(ageGroup(2), 'child'); // boundary: first child
console.log('Solution 14: all tests passed');
```

**Approach:** The starter returned `'adult'` for 1 and 12, and also for any other age below 65, because `age < 65` was asked first. A chain stops at the first yes, so questions must go from the narrowest range to the widest. Each question can then assume the earlier ones said no: reaching `age < 13` means the age is at least 2.

**Dry run (input 12):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | call `ageGroup(12)` | | `age` holds 12 |
| 2 | `age < 2` | `false` | skip |
| 3 | `age < 13` | `true` | `return 'child';` ends the function |
| 4 | the questions for 20 and 65 | never asked | the function has ended |

**Time complexity:** O(1). At most four comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Each boundary (2, 13, 20, 65) belongs to the group on its upper side, because every question uses `<`. Testing 1/2, 12/13, 19/20 and 64/65 would cover them all.

**Additional test:** `ageGroup(12)` returns `'child'` (also asserted in the code above).

### Solution 15: Nested Ticket Check

```js
const assert = require('node:assert/strict');

function entryDecision(hasTicket, age) {
  if (hasTicket) {
    if (age >= 18) {
      return 'Enter';
    } else {
      return 'Bring an adult';
    }
  } else {
    return 'Buy a ticket first';
  }
}

assert.equal(entryDecision(true, 20), 'Enter');
assert.equal(entryDecision(true, 17), 'Bring an adult');
assert.equal(entryDecision(false, 30), 'Buy a ticket first');
assert.equal(entryDecision(true, 18), 'Enter'); // boundary: exactly 18 may enter
assert.equal(entryDecision(false, 5), 'Buy a ticket first'); // additional test: no ticket, young
console.log('Solution 15: all tests passed');
```

**Approach:** The age only matters after the first question says yes, so the age question lives **inside** the ticket block. There are three outcomes, and every path ends in a `return`. Nesting reads naturally here because it matches the way a person thinks: first the ticket, then the age. When nesting gets deeper than two levels, guard clauses (Problem 36) flatten it.

**Dry run (input true and 17):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | call `entryDecision(true, 17)` | | `hasTicket` is `true`, `age` is 17 |
| 2 | `if (hasTicket)` | `true` | enter the outer block |
| 3 | `if (age >= 18)` (inner) | `false` | skip the inner `if` block |
| 4 | inner `else`: `return 'Bring an adult';` | | the function ends |

**Time complexity:** O(1). At most two questions.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Exactly 18 enters (`>=`). Without a ticket, the age never matters, whether 5 or 30.

**Additional test:** `entryDecision(false, 5)` returns `'Buy a ticket first'` (also asserted in the code above).

### Solution 16: Guard the Split

```js
const assert = require('node:assert/strict');

function shareOfBill(total, people) {
  if (people < 1) {
    return 0;
  }
  return total / people;
}

assert.equal(shareOfBill(100, 4), 25);
assert.equal(shareOfBill(90, 3), 30);
assert.equal(shareOfBill(50, 0), 0); // edge case: nobody to share with
assert.equal(shareOfBill(50, -2), 0); // additional test: a negative group size
assert.equal(shareOfBill(7, 2), 3.5);
assert.equal(shareOfBill(10, 1), 10); // boundary: one person is the smallest valid group
console.log('Solution 16: all tests passed');
```

**Approach:** The guard `people < 1` catches every group size that cannot be divided by, and its `return` ends the function before the division. The main line is then flat and can assume `people` is at least 1. Without the guard, `50 / 0` would not crash: JavaScript would return `Infinity`, which then travels through the program as a silent wrong answer.

**Dry run (input 50 and 0):**

| Step | Question or line | Answer | What happens |
|---|---|---|---|
| 1 | call `shareOfBill(50, 0)` | | `total` is 50, `people` is 0 |
| 2 | `people < 1` | `true` | the guard block runs |
| 3 | `return 0;` | | the function ends; `total / people` is never evaluated |

**Time complexity:** O(1). One comparison and at most one division.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** 0 and negative group sizes return 0, and exactly 1 person is the smallest valid group (the boundary is between 0 and 1).

**Additional test:** `shareOfBill(50, -2)` returns `0` (also asserted in the code above).

### Solution 17: Name or Stranger

```js
const assert = require('node:assert/strict');

function greetingFor(name) {
  if (name) {
    return `Hello, ${name}!`;
  } else {
    return 'Hello, stranger!';
  }
}

assert.equal(greetingFor('Maya'), 'Hello, Maya!');
assert.equal(greetingFor(''), 'Hello, stranger!'); // edge case: empty text is falsy
assert.equal(greetingFor(' '), 'Hello,  !'); // additional test: a single space is truthy
console.log('Solution 17: all tests passed');
```

**Approach:** When the condition is a string, JavaScript converts it to a boolean: empty text becomes `false`, and any text with at least one character becomes `true`. So `if (name)` asks "did the visitor type anything?". A text of only spaces still counts as typed. To treat it as empty you would trim it first: `if (name.trim())`.

**Dry run (input ''):**

| Step | Question or line | Answer | What happens |
|---|---|---|---|
| 1 | call `greetingFor('')` | | `name` holds empty text |
| 2 | `if (name)` | falsy, so no | the `if` block is skipped |
| 3 | `else` block: `return 'Hello, stranger!';` | | the function ends |

**Time complexity:** O(1) for the decision. Building the greeting copies the name, which is proportional to the name's length.

**Space complexity:** O(1) auxiliary. The returned text is output, not extra working space.

**Edge cases:** Empty text, a single space and an ordinary name are all tested. The space case shows that truthiness only looks at "empty or not", not at "meaningful or not".

**Additional test:** `greetingFor(' ')` returns `'Hello,  !'` (also asserted in the code above).

### Solution 18: Fix the Equals in a Condition

```js
const assert = require('node:assert/strict');

function priceToPay(day, total) {
  if (day === 'Wednesday') {
    return total - 10;
  }
  return total;
}

assert.equal(priceToPay('Wednesday', 40), 30);
assert.equal(priceToPay('Monday', 40), 40); // this one failed with the bug
assert.equal(priceToPay('wednesday', 40), 40); // additional test: capital letters matter
assert.equal(priceToPay('Wednesday', 10), 0); // edge case: the discount takes the total to 0
console.log('Solution 18: all tests passed');
```

**Approach:** A single `=` is an assignment. The buggy `day = 'Wednesday'` stored the text into `day` and then used the stored text as the condition, which is non-empty, so always yes. The assignment even overwrote the input. Three equals signs ask the question without changing anything.

**Dry run (input 'Monday' and 40):**

| Step | Buggy condition `day = 'Wednesday'` | Fixed condition `day === 'Wednesday'` |
|---|---|---|
| 1 | `day` holds `'Monday'` | `day` holds `'Monday'` |
| 2 | stores `'Wednesday'` into `day`, so `day` now holds `'Wednesday'` | compares `'Monday'` with `'Wednesday'`: `false` |
| 3 | the expression is worth `'Wednesday'`, which is truthy, so the block runs | the block is skipped |
| 4 | returns `40 - 10`, which is 30 (wrong) | returns 40 (right) |

**Time complexity:** O(1). One comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** A lower-case `'wednesday'` does not match, and a discount may bring the total down to exactly 0.

**Additional test:** `priceToPay('wednesday', 40)` returns `40` (also asserted in the code above).

### Solution 19: Ternary Chain

```js
const assert = require('node:assert/strict');

function sizeLabel(n) {
  return n < 10 ? 'small' : n < 100 ? 'medium' : 'large';
}

assert.equal(sizeLabel(9), 'small');
assert.equal(sizeLabel(10), 'medium'); // boundary
assert.equal(sizeLabel(99), 'medium');
assert.equal(sizeLabel(100), 'large'); // boundary
assert.equal(sizeLabel(-5), 'small'); // additional test: negative numbers are below 10
console.log('Solution 19: all tests passed');
```

**Approach:** Read the chain from left to right: "is `n < 10`? then `'small'`; otherwise, is `n < 100`? then `'medium'`; otherwise `'large'`". It is exactly the `else if` chain with `else` turned into `:`. Only one value is chosen and returned, so the ternary fits. The drawback is readability: a fourth outcome would already be hard to scan.

**Dry run (input 50):**

| Step | Expression | Value |
|---|---|---|
| 1 | call `sizeLabel(50)` | `n` holds 50 |
| 2 | `n < 10` | `false`, so take the part after the first `:` |
| 3 | that part is another ternary, `n < 100 ? 'medium' : 'large'`; `n < 100` | `true` |
| 4 | the chain works out to `'medium'`, and `return` hands it back | |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** 9/10 and 99/100 are the boundaries. Negative numbers fall into `'small'`, because the first question has no lower limit.

**Additional test:** `sizeLabel(-5)` returns `'small'` (also asserted in the code above).

#### Improved approach: the else-if chain

```js
const assert = require('node:assert/strict');

function sizeLabel(n) {
  if (n < 10) {
    return 'small';
  } else if (n < 100) {
    return 'medium';
  } else {
    return 'large';
  }
}

assert.equal(sizeLabel(9), 'small');
assert.equal(sizeLabel(50), 'medium');
assert.equal(sizeLabel(100), 'large');
console.log('Solution 19 (else-if chain): all tests passed');
```

**Trade-offs:** The two versions behave identically. The ternary chain is shorter and is itself an expression, so it can sit inside a larger expression. The `else if` chain gives each outcome its own lines, which is easier to read, to comment and to extend. Prefer it for three or more outcomes.

### Solution 20: Stamps Add Up

```js
const assert = require('node:assert/strict');

function stampsEarned(purchase) {
  let stamps = 0;
  if (purchase > 0) {
    stamps = stamps + 1;
  }
  if (purchase >= 20) {
    stamps = stamps + 1;
  }
  if (purchase >= 50) {
    stamps = stamps + 1;
  }
  return stamps;
}

assert.equal(stampsEarned(10), 1);
assert.equal(stampsEarned(50), 3);
assert.equal(stampsEarned(0), 0); // edge case: nothing bought, nothing earned
assert.equal(stampsEarned(20), 2); // boundary: exactly 20
assert.equal(stampsEarned(49), 2); // additional test: just below the top rule
console.log('Solution 20: all tests passed');
```

**Approach:** The three rules are independent facts, and one purchase can satisfy several of them, so each gets its own `if` and each is always asked. An `else if` chain would stop at the first yes and give at most one stamp. The `let` box collects the stamps, one for each rule that applies.

**Dry run (input 50):**

| Step | Line | Question | `stamps` afterwards |
|---|---|---|---|
| 1 | `let stamps = 0;` | | 0 |
| 2 | `if (purchase > 0)` | `50 > 0` is `true` | 1 |
| 3 | `if (purchase >= 20)` | `50 >= 20` is `true` | 2 |
| 4 | `if (purchase >= 50)` | `50 >= 50` is `true` | 3 |
| 5 | `return stamps;` | | hands back 3 |

**Time complexity:** O(1). Exactly three comparisons.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** 0 earns nothing, and the boundaries 20 and 50 each add exactly one stamp (tested with 20, 49 and 50).

**Additional test:** `stampsEarned(49)` returns `2` (also asserted in the code above).

### Solution 21: Days in a Year

```js
const assert = require('node:assert/strict');

function daysInYear(year) {
  const dividesBy4 = year % 4 === 0;
  const dividesBy100 = year % 100 === 0;
  const dividesBy400 = year % 400 === 0;

  if ((dividesBy4 && !dividesBy100) || dividesBy400) {
    return 366;
  } else {
    return 365;
  }
}

assert.equal(daysInYear(2024), 366);
assert.equal(daysInYear(1900), 365); // century year, not divisible by 400
assert.equal(daysInYear(2000), 366); // century year, divisible by 400
assert.equal(daysInYear(2023), 365);
assert.equal(daysInYear(2100), 365); // additional test: another century exception
assert.equal(daysInYear(1), 365); // edge case: the smallest allowed year
console.log('Solution 21: all tests passed');
```

**Approach:** Name the three divisibility facts, then combine them: a leap year is "divisible by 4 and not by 100", or "divisible by 400". The parentheses show that `&&` is worked out before `||`, and `!` flips the 100-question. The table below lists the results.

**Dry run (input 1900):**

| Step | Line | Value |
|---|---|---|
| 1 | `dividesBy4` | `true` (1900 % 4 is 0) |
| 2 | `dividesBy100` | `true` (1900 % 100 is 0) |
| 3 | `dividesBy400` | `false` (1900 % 400 is 300) |
| 4 | `dividesBy4 && !dividesBy100` | `true && false`, which is `false` |
| 5 | `false \|\| dividesBy400` | `false \|\| false`, which is `false` |
| 6 | `else` block: `return 365;` | the function ends |

**Time complexity:** O(1). Three remainders and a few comparisons.

**Space complexity:** O(1) auxiliary. Three small boolean boxes.

**Edge cases:** Century years (1900, 2100 are not leap; 2000 is), an ordinary leap year (2024) and an ordinary year (2023).

**Additional test:** `daysInYear(2100)` returns `365` (also asserted in the code above).

#### Improved approach: the most specific rule first

```js
const assert = require('node:assert/strict');

function daysInYear(year) {
  if (year % 400 === 0) {
    return 366;
  }
  if (year % 100 === 0) {
    return 365;
  }
  if (year % 4 === 0) {
    return 366;
  }
  return 365;
}

assert.equal(daysInYear(2000), 366);
assert.equal(daysInYear(1900), 365);
assert.equal(daysInYear(2024), 366);
assert.equal(daysInYear(2023), 365);
console.log('Solution 21 (ordered rules): all tests passed');
```

**Trade-offs:** Asking the rarest, most specific question first (400, then 100, then 4) removes the need for `&&`, `||` and `!`, because each question relies on the earlier "no" answers. It reads like the rule in the problem statement. The combined condition packs the whole rule into one line. Both are correct; use the style you can explain more clearly.

### Solution 22: Star Rating

```js
const assert = require('node:assert/strict');

function starRating(score) {
  if (score < 0 || score > 100) {
    return 'Invalid score';
  }
  if (score >= 90) {
    return '5 stars';
  } else if (score >= 75) {
    return '4 stars';
  } else if (score >= 60) {
    return '3 stars';
  } else if (score >= 40) {
    return '2 stars';
  } else {
    return '1 star';
  }
}

assert.equal(starRating(95), '5 stars');
assert.equal(starRating(74), '3 stars'); // boundary: one below 75
assert.equal(starRating(75), '4 stars'); // boundary: exactly 75
assert.equal(starRating(0), '1 star'); // edge case: lowest valid score
assert.equal(starRating(100), '5 stars'); // edge case: highest valid score
assert.equal(starRating(101), 'Invalid score'); // additional test: just above the range
assert.equal(starRating(-1), 'Invalid score');
console.log('Solution 22: all tests passed');
```

**Approach:** The guard uses `||` because a score is invalid when it is below 0 **or** above 100. After it, the chain can trust that the score is between 0 and 100. The chain asks the strictest question first, so each later question can rely on the earlier "no" answers, and the last `else` needs no question at all.

**Dry run (input 74):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | `score < 0 \|\| score > 100` | `false \|\| false`, so `false` | the guard is skipped |
| 2 | `score >= 90` | `false` | skip |
| 3 | `score >= 75` | `false` | skip |
| 4 | `score >= 60` | `true` | `return '3 stars';` ends the function |

**Time complexity:** O(1). At most six comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Both ends of the valid range (0 and 100) and both values just outside it (-1 and 101) are tested, as well as the boundary pair 74/75. The singular `'1 star'` differs from the plural of the others.

**Additional test:** `starRating(101)` returns `'Invalid score'` (also asserted in the code above).

### Solution 23: Fix the Chained Comparison

```js
const assert = require('node:assert/strict');

function isTeenager(age) {
  if (age >= 13 && age <= 19) {
    return true;
  }
  return false;
}

assert.equal(isTeenager(12), false); // wrongly true with the chained comparison
assert.equal(isTeenager(13), true); // boundary: first teenage year
assert.equal(isTeenager(19), true); // boundary: last teenage year
assert.equal(isTeenager(20), false); // boundary: just above
assert.equal(isTeenager(40), false); // additional test: far above the range
assert.equal(isTeenager(0), false); // edge case: the youngest age
console.log('Solution 23: all tests passed');
```

**Approach:** A range needs two separate questions, one for each end, joined by `&&`. The chained form `13 <= age <= 19` is read as `(13 <= age) <= 19`. The inner part turns into `true` or `false`, which becomes 1 or 0, and both 1 and 0 are at most 19, so the outer comparison is always `true`. The result was "teenager" for every number.

**Dry run (input 12):**

| Step | Buggy `13 <= age <= 19` | Fixed `age >= 13 && age <= 19` |
|---|---|---|
| 1 | `age` holds 12 | `age` holds 12 |
| 2 | `13 <= 12` is `false` | `12 >= 13` is `false` |
| 3 | `false <= 19` compares 0 with 19: `true` | `false && ...`: the right side is not needed, the result is `false` |
| 4 | the block runs, returns `true` (wrong) | the block is skipped, returns `false` (right) |

**Time complexity:** O(1). Two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** 12/13 and 19/20 are the boundaries, and 0 and 40 sit far outside the range. The buggy version would have failed for every one of the `false` cases.

**Additional test:** `isTeenager(40)` returns `false` (also asserted in the code above).

### Solution 24: Largest of Three

```js
const assert = require('node:assert/strict');

function largestOfThree(a, b, c) {
  let largest = a;
  if (b > largest) {
    largest = b;
  }
  if (c > largest) {
    largest = c;
  }
  return largest;
}

assert.equal(largestOfThree(3, 9, 5), 9);
assert.equal(largestOfThree(9, 3, 5), 9);
assert.equal(largestOfThree(1, 2, 3), 3); // the largest comes last
assert.equal(largestOfThree(-5, -2, -9), -2); // additional test: all negative
assert.equal(largestOfThree(2, 2, 2), 2); // edge case: all equal
console.log('Solution 24: all tests passed');
```

**Approach:** "Largest so far": the box `largest` starts as the first number and is replaced whenever a later number is strictly bigger. The two `if` statements are separate because both `b` and `c` must always be compared. An `else if` between them would skip `c` whenever `b` won, which is a bug. Comparing with `>` (not `>=`) leaves the box unchanged when numbers tie, which is fine because the value is the same.

**Dry run (input 3, 9, 5):**

| Step | Line | `a` | `b` | `c` | `largest` |
|---|---|---|---|---|---|
| 1 | `let largest = a;` | 3 | 9 | 5 | 3 |
| 2 | `b > largest` is `9 > 3`: true, so `largest = b;` | 3 | 9 | 5 | 9 |
| 3 | `c > largest` is `5 > 9`: false, skip | 3 | 9 | 5 | 9 |
| 4 | `return largest;` | 3 | 9 | 5 | 9 |

**Time complexity:** O(1). Two comparisons, a fixed number. (For n numbers the same idea needs n - 1 comparisons, O(n).)

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** The largest in each position, all equal, and all negative. Starting the box at `0` instead of `a` would break the all-negative case.

**Additional test:** `largestOfThree(-5, -2, -9)` returns `-2` (also asserted in the code above).

### Solution 25: Clamp to a Range

```js
const assert = require('node:assert/strict');

function clampToRange(value, low, high) {
  if (value < low) {
    return low;
  }
  if (value > high) {
    return high;
  }
  return value;
}

assert.equal(clampToRange(5, 0, 10), 5);
assert.equal(clampToRange(-3, 0, 10), 0);
assert.equal(clampToRange(15, 0, 10), 10);
assert.equal(clampToRange(0, 0, 10), 0); // boundary: exactly on the low end
assert.equal(clampToRange(10, 0, 10), 10); // boundary: exactly on the high end
assert.equal(clampToRange(7, 7, 7), 7); // edge case: a range of a single value
console.log('Solution 25: all tests passed');
```

**Approach:** Three outcomes, two questions. The first guard turns away values that are too low, the second turns away values that are too high, and what remains is already inside the range, so it comes back unchanged. The comparisons are strict (`<` and `>`) because a value sitting exactly on an end is already inside the range.

**Dry run (input 15, 0, 10):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | call `clampToRange(15, 0, 10)` | | `value` 15, `low` 0, `high` 10 |
| 2 | `value < low` is `15 < 0` | `false` | skip |
| 3 | `value > high` is `15 > 10` | `true` | `return high;` hands back 10 |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Values on either end are returned unchanged, and a range with `low === high` always gives that value.

**Additional test:** `clampToRange(0, 0, 10)` returns `0` (also asserted in the code above).

### Solution 26: FizzBuzz for One Number

```js
const assert = require('node:assert/strict');

function fizzBuzzFor(n) {
  if (n % 3 === 0 && n % 5 === 0) {
    return 'FizzBuzz';
  } else if (n % 3 === 0) {
    return 'Fizz';
  } else if (n % 5 === 0) {
    return 'Buzz';
  } else {
    return String(n);
  }
}

assert.equal(fizzBuzzFor(15), 'FizzBuzz');
assert.equal(fizzBuzzFor(9), 'Fizz');
assert.equal(fizzBuzzFor(10), 'Buzz');
assert.equal(fizzBuzzFor(7), '7');
assert.equal(fizzBuzzFor(0), 'FizzBuzz'); // edge case: 0 is divisible by everything
assert.equal(fizzBuzzFor(30), 'FizzBuzz'); // additional test: another multiple of 15
console.log('Solution 26: all tests passed');
```

**Approach:** The "both" case is the most specific, so it is asked first. When the chain reaches `n % 3 === 0`, the first question has already said no, so a yes here means "divisible by 3 but not by 5", and the same reasoning applies to the 5-question. If the single-factor questions came first, every multiple of 15 would answer `'Fizz'` and never reach the "both" question. `String(n)` converts the leftover number into text, so every path returns text.

**Dry run (input 9):**

| Step | Question | Value | What happens |
|---|---|---|---|
| 1 | `n % 3 === 0` | `0 === 0`, so `true` | first half of the "both" question is yes |
| 2 | `n % 5 === 0` | `4 === 0`, so `false` | the "both" question is `true && false`, so `false`: skip |
| 3 | `else if (n % 3 === 0)` | `true` | `return 'Fizz';` ends the function |

**Time complexity:** O(1). At most four remainder checks.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** 0 is divisible by 3 and 5, so it gives `'FizzBuzz'`. Multiples of 15 are the ones the ordering protects.

**Additional test:** `fizzBuzzFor(30)` returns `'FizzBuzz'` (also asserted in the code above).

### Solution 27: Four-Function Calculator

```js
const assert = require('node:assert/strict');

function calculate(left, operator, right) {
  switch (operator) {
    case '+':
      return left + right;
    case '-':
      return left - right;
    case '*':
      return left * right;
    case '/':
      if (right === 0) {
        return 'Cannot divide by zero';
      }
      return left / right;
    default:
      return 'Unknown operator';
  }
}

assert.equal(calculate(6, '+', 3), 9);
assert.equal(calculate(6, '-', 3), 3);
assert.equal(calculate(6, '*', 3), 18);
assert.equal(calculate(6, '/', 3), 2);
assert.equal(calculate(6, '/', 0), 'Cannot divide by zero'); // edge case
assert.equal(calculate(6, '%', 3), 'Unknown operator'); // additional test
assert.equal(calculate(0, '/', 5), 0); // dividing zero is fine
console.log('Solution 27: all tests passed');
```

**Approach:** The operator is compared with exact texts, so `switch` fits. Each case returns, so no `break` is needed. The division case holds two statements: a guard that turns away a zero divisor, and the division itself. `default` catches every other operator, so the function always returns something.

**Dry run (input 6, '/', 0):**

| Step | What the computer does |
|---|---|
| 1 | The call starts: `left` is 6, `operator` is `'/'`, `right` is 0. |
| 2 | `case '+':`, `case '-':` and `case '*':` do not match `'/'`. |
| 3 | `case '/':` matches, so its lines run. |
| 4 | `right === 0` is `true`, so the guard returns `'Cannot divide by zero'` and the function ends. |
| 5 | The line `return left / right;` and `default` are never reached. |

**Time complexity:** O(1). At most four comparisons and one arithmetic operation.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Division by zero and an unknown operator both return text. Dividing 0 by a non-zero number is valid and gives 0.

**Additional test:** `calculate(6, '%', 3)` returns `'Unknown operator'` (also asserted in the code above).

### Solution 28: Forgotten Break

```js
const assert = require('node:assert/strict');

function seasonOfMonth(month) {
  let season = 'unknown';
  switch (month) {
    case 12:
    case 1:
    case 2:
      season = 'winter';
      break;
    case 3:
    case 4:
    case 5:
      season = 'spring';
      break;
    case 6:
    case 7:
    case 8:
      season = 'summer';
      break;
    case 9:
    case 10:
    case 11:
      season = 'autumn';
      break;
  }
  return season;
}

assert.equal(seasonOfMonth(1), 'winter'); // gave 'autumn' with the bug
assert.equal(seasonOfMonth(4), 'spring');
assert.equal(seasonOfMonth(7), 'summer');
assert.equal(seasonOfMonth(10), 'autumn');
assert.equal(seasonOfMonth(12), 'winter'); // additional test: a stacked label at the top of a group
assert.equal(seasonOfMonth(13), 'unknown'); // edge case: no case matches
assert.equal(seasonOfMonth(0), 'unknown');
console.log('Solution 28: all tests passed');
```

**Approach:** After a case matches, execution continues down through every following case until it meets `break` or `return`. In the starter, month 1 ran all four assignments and the last one (`'autumn'`) won. A `break;` after each assignment stops the slide at the end of its own group. The stacked labels are intentional and need no `break`. When no case matches, the box keeps its starting value, `'unknown'`.

**Dry run (input 1, fixed code):**

| Step | What the computer does | `season` |
|---|---|---|
| 1 | `let season = 'unknown';` | `'unknown'` |
| 2 | `case 12:` does not match; `case 1:` matches, so it jumps there | `'unknown'` |
| 3 | `case 1:` has no lines, so execution slides to `case 2:` and then to `season = 'winter';` | `'winter'` |
| 4 | `break;` leaves the `switch` | `'winter'` |
| 5 | `return season;` hands back `'winter'` | `'winter'` |

Without the `break` in step 4, execution would continue and run `season = 'spring'`, `'summer'` and `'autumn'` in turn.

**Time complexity:** O(1). A fixed number of comparisons.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** 0 and 13 match no case and come back as `'unknown'`. Months at the top of each group (12, 3, 6, 9) and at the bottom (2, 5, 8, 11) share the same assignments.

**Additional test:** `seasonOfMonth(12)` returns `'winter'` (also asserted in the code above).

### Solution 29: Strict Switch

```js
const assert = require('node:assert/strict');

function planPrice(planCode) {
  switch (Number(planCode)) {
    case 1:
      return 5;
    case 2:
      return 12;
    case 3:
      return 20;
    default:
      return 0;
  }
}

assert.equal(planPrice(2), 12);
assert.equal(planPrice('2'), 12); // failed before: the text '2' is not the number 2
assert.equal(planPrice('3'), 20);
assert.equal(planPrice('1'), 5);
assert.equal(planPrice('9'), 0);
assert.equal(planPrice('abc'), 0); // edge case: Number('abc') is NaN, which matches no case
assert.equal(planPrice(''), 0); // edge case: Number('') is 0, which also matches no case
console.log('Solution 29: all tests passed');
```

**Approach:** A `switch` decides with `===`, which never treats the text `'2'` as equal to the number 2. Converting once, in the parentheses after `switch`, means that every `case` compares numbers with numbers. Both `2` and `'2'` now reach `case 2:`. Text that is not a number becomes `NaN`, which is not strictly equal to anything, so it falls to `default`.

**Dry run (input '2'):**

| Step | What the computer does |
|---|---|
| 1 | The call starts with `planCode` holding the text `'2'`. |
| 2 | `Number('2')` works out to the number 2, and the `switch` examines that. |
| 3 | `case 1:` is compared with `2 === 1`: `false`. |
| 4 | `case 2:` is compared with `2 === 2`: `true`, so `return 12;` runs. |

**Time complexity:** O(1). One conversion and at most three comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Unknown plan numbers, non-numeric text and empty text all return 0. (`Number('')` is 0, and there is no `case 0`.)

**Additional test:** `planPrice('1')` returns `5` (also asserted in the code above).

### Solution 30: Zero Is a Real Score

```js
const assert = require('node:assert/strict');

function scoreMessage(score) {
  if (score === undefined) {
    return 'No score yet';
  }
  return `Score: ${score}`;
}

assert.equal(scoreMessage(85), 'Score: 85');
assert.equal(scoreMessage(0), 'Score: 0'); // failed with the truthiness check
assert.equal(scoreMessage(undefined), 'No score yet');
assert.equal(scoreMessage(), 'No score yet'); // additional test: an argument that was left out is undefined
assert.equal(scoreMessage(100), 'Score: 100');
console.log('Solution 30: all tests passed');
```

**Approach:** `!score` asks "is this falsy?", and 0 is falsy, so it cannot tell "no value" from "the value zero". The right question is whether the box holds `undefined`, which is what `score === undefined` asks. When a legitimate value can be 0, an empty text or `false`, test for the missing value directly, not through truthiness.

**Dry run (input 0):**

| Step | Buggy `!score` | Fixed `score === undefined` |
|---|---|---|
| 1 | `score` holds 0 | `score` holds 0 |
| 2 | `!0` is `true` | `0 === undefined` is `false` |
| 3 | returns `'No score yet'` (wrong) | skips the block, returns `'Score: 0'` (right) |

**Time complexity:** O(1). One comparison.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** 0 is the point of the problem. A call with no argument at all also gives `undefined`, so it is treated as "no score".

**Additional test:** `scoreMessage()` returns `'No score yet'` (also asserted in the code above).

### Solution 31: Triangle Kind

```js
const assert = require('node:assert/strict');

function triangleKind(a, b, c) {
  if (a <= 0 || b <= 0 || c <= 0 || a + b <= c || a + c <= b || b + c <= a) {
    return 'not a triangle';
  }
  if (a === b && b === c) {
    return 'equilateral';
  } else if (a === b || b === c || a === c) {
    return 'isosceles';
  } else {
    return 'scalene';
  }
}

assert.equal(triangleKind(3, 3, 3), 'equilateral');
assert.equal(triangleKind(3, 3, 5), 'isosceles');
assert.equal(triangleKind(3, 4, 5), 'scalene');
assert.equal(triangleKind(1, 2, 3), 'not a triangle'); // boundary: 1 + 2 equals 3, so it is flat
assert.equal(triangleKind(0, 4, 4), 'not a triangle'); // edge case: a side of length 0
assert.equal(triangleKind(2, 2, 4), 'not a triangle'); // another flat shape
assert.equal(triangleKind(5, 5, 8), 'isosceles'); // additional test: the equal sides are not last
assert.equal(triangleKind(5, 8, 5), 'isosceles'); // the equal pair is a and c
console.log('Solution 31: all tests passed');
```

**Approach:** The guard joins every way to be invalid with `||`: one yes is enough to reject. The comparisons use `<=` because sides that add up to **exactly** the third side lie flat and do not enclose any area. After the guard, the classification chain asks the most specific question first (all equal) so that the "some two equal" question does not also catch the equilateral case. `a === b && b === c` is used instead of a three-way chain, which JavaScript does not support.

**Dry run (input 3, 3, 5):**

| Step | Question | Value |
|---|---|---|
| 1 | `a <= 0 \|\| b <= 0 \|\| c <= 0` | `false` (all sides are positive) |
| 2 | `a + b <= c` is `6 <= 5` | `false` |
| 3 | `a + c <= b` is `8 <= 3` and `b + c <= a` is `8 <= 3` | `false`, so the guard is skipped |
| 4 | `a === b && b === c` is `true && false` | `false` |
| 5 | `a === b \|\| ...` is `true` | `return 'isosceles';` |

**Time complexity:** O(1). A fixed number of comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** A zero side, flat shapes (1, 2, 3 and 2, 2, 4), and isosceles triangles with the equal pair in different positions.

**Additional test:** `triangleKind(5, 5, 8)` returns `'isosceles'` (also asserted in the code above).

### Solution 32: Rock, Paper, Scissors

```js
const assert = require('node:assert/strict');

function rpsOutcome(first, second) {
  if (first === second) {
    return 'draw';
  }
  let firstWins = false;
  if (first === 'rock') {
    firstWins = second === 'scissors';
  } else if (first === 'paper') {
    firstWins = second === 'rock';
  } else {
    firstWins = second === 'paper';
  }
  return firstWins ? 'first wins' : 'second wins';
}

assert.equal(rpsOutcome('rock', 'scissors'), 'first wins');
assert.equal(rpsOutcome('rock', 'paper'), 'second wins');
assert.equal(rpsOutcome('paper', 'paper'), 'draw');
assert.equal(rpsOutcome('paper', 'rock'), 'first wins');
assert.equal(rpsOutcome('scissors', 'paper'), 'first wins');
assert.equal(rpsOutcome('scissors', 'rock'), 'second wins'); // additional test
assert.equal(rpsOutcome('scissors', 'scissors'), 'draw');
console.log('Solution 32: all tests passed');
```

**Approach:** After the draw guard, the nine combinations shrink to six. Each first choice beats exactly one second choice, so the decision is "which first choice is it?" followed by one question about the second. The box `firstWins` stores the answer of that comparison, `second === 'scissors'` being a boolean expression. The last line turns the boolean into text with a ternary. The final `else` covers `'scissors'`, which is safe because the inputs are always one of the three words.

**Dry run (input 'rock' and 'paper'):**

| Step | Line | Value |
|---|---|---|
| 1 | `first === second` is `'rock' === 'paper'` | `false`, so the draw guard is skipped |
| 2 | `let firstWins = false;` | `firstWins` is `false` |
| 3 | `first === 'rock'` | `true`, so the first block runs |
| 4 | `firstWins = second === 'scissors';` | `'paper' === 'scissors'` is `false`, so `firstWins` is `false` |
| 5 | `firstWins ? 'first wins' : 'second wins'` | `'second wins'` |

**Time complexity:** O(1). At most four comparisons.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** All three draws, and each first choice against both of its non-draw partners (six decisive pairs). The tests cover every row of the table.

**Additional test:** `rpsOutcome('scissors', 'rock')` returns `'second wins'` (also asserted in the code above).

### Solution 33: Tiered Electricity Bill

```js
const assert = require('node:assert/strict');

function electricityBill(units) {
  if (units <= 100) {
    return units * 2;
  } else if (units <= 200) {
    return 200 + (units - 100) * 3;
  } else {
    return 500 + (units - 200) * 5;
  }
}

assert.equal(electricityBill(50), 100);
assert.equal(electricityBill(100), 200); // boundary: end of the first tier
assert.equal(electricityBill(150), 350);
assert.equal(electricityBill(200), 500); // boundary: end of the second tier
assert.equal(electricityBill(250), 750);
assert.equal(electricityBill(0), 0); // edge case: no usage
assert.equal(electricityBill(101), 203); // additional test: one unit into the second tier
console.log('Solution 33: all tests passed');
```

**Approach:** A full first tier costs `100 * 2 = 200`, and a full second tier costs `100 * 3 = 300`, so both together cost 500. In each branch, the cost is the price of all the **full** lower tiers plus the units that lie inside the current tier times its rate. The chain asks from the lowest tier up, so when it reaches `units <= 200`, the units are known to be above 100. The two ends meet: at exactly 100 units both formulas would give 200, and at exactly 200 units both would give 500, so the bill never jumps.

**Dry run (input 250):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | `units <= 100` | `false` | skip |
| 2 | `units <= 200` | `false` | skip |
| 3 | `else` block: `500 + (units - 200) * 5` | | `250 - 200` is 50, `50 * 5` is 250, `500 + 250` is 750 |
| 4 | `return` hands back 750 | | |

**Time complexity:** O(1). At most two comparisons and a few arithmetic operations.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** 100 and 200 are the tier ends (the lower tier takes them), 101 is the first unit at the higher rate, and 0 units cost 0.

**Additional test:** `electricityBill(101)` returns `203` (also asserted in the code above).

### Solution 34: Twelve-Hour Clock

```js
const assert = require('node:assert/strict');

function to12HourClock(hour24) {
  if (hour24 < 0 || hour24 > 23) {
    return 'Invalid hour';
  }
  if (hour24 === 0) {
    return '12 AM';
  }
  if (hour24 < 12) {
    return `${hour24} AM`;
  }
  if (hour24 === 12) {
    return '12 PM';
  }
  return `${hour24 - 12} PM`;
}

assert.equal(to12HourClock(0), '12 AM');
assert.equal(to12HourClock(9), '9 AM');
assert.equal(to12HourClock(11), '11 AM'); // boundary: last morning hour
assert.equal(to12HourClock(12), '12 PM');
assert.equal(to12HourClock(13), '1 PM');
assert.equal(to12HourClock(23), '11 PM'); // boundary: last valid hour
assert.equal(to12HourClock(24), 'Invalid hour');
assert.equal(to12HourClock(-1), 'Invalid hour'); // additional test: below the range
console.log('Solution 34: all tests passed');
```

**Approach:** The two clocks only agree for the hours 1 to 11 (morning) and 13 to 23 (afternoon, minus 12). Midnight and noon break the pattern, so they get their own branches. The guard comes first, so each later question can trust that the hour is between 0 and 23. Each question then peels off one case: 0, the rest of the morning, 12, and finally the afternoon, which needs no question.

**Dry run (input 13):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | `hour24 < 0 \|\| hour24 > 23` | `false` | the guard is skipped |
| 2 | `hour24 === 0` | `false` | skip |
| 3 | `hour24 < 12` | `false` | skip |
| 4 | `hour24 === 12` | `false` | skip |
| 5 | ``return `${hour24 - 12} PM`;`` | | `13 - 12` is 1, so `'1 PM'` |

**Time complexity:** O(1). At most five comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Every boundary is tested: -1/0, 0/1 (via 9), 11/12, 12/13 and 23/24.

**Additional test:** `to12HourClock(-1)` returns `'Invalid hour'` (also asserted in the code above).

### Solution 35: Username Rules

```js
const assert = require('node:assert/strict');

function usernameProblem(username) {
  if (username.length < 3) {
    return 'too short';
  }
  if (username.length > 12) {
    return 'too long';
  }
  if (username.includes(' ')) {
    return 'no spaces allowed';
  }
  if (username.startsWith('_')) {
    return 'cannot start with an underscore';
  }
  return 'ok';
}

assert.equal(usernameProblem('maya_92'), 'ok');
assert.equal(usernameProblem('ab'), 'too short');
assert.equal(usernameProblem('ann lee'), 'no spaces allowed');
assert.equal(usernameProblem('_ann'), 'cannot start with an underscore');
assert.equal(usernameProblem('abcdefghijklm'), 'too long'); // 13 characters
assert.equal(usernameProblem('abc'), 'ok'); // boundary: exactly 3 characters
assert.equal(usernameProblem('abcdefghijkl'), 'ok'); // boundary: exactly 12 characters
assert.equal(usernameProblem('  '), 'too short'); // additional test: two rules fail, the first is reported
console.log('Solution 35: all tests passed');
```

**Approach:** One guard per rule, in the order the rules are stated. Each guard returns at once, so only the **first** failing rule is reported, and the rules below it can rely on the ones above having passed. The final `return 'ok';` is reached only when every guard said no. With this flat shape, adding a fifth rule means adding one more `if`.

**Dry run (input 'ann lee'):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | `username.length < 3` | `false` (length is 7) | skip |
| 2 | `username.length > 12` | `false` | skip |
| 3 | `username.includes(' ')` | `true` | `return 'no spaces allowed';` ends the function |
| 4 | `startsWith('_')` and the final `return 'ok';` | never reached | the function has ended |

**Time complexity:** O(n), where n is the length of the username, because `includes` may look at every character. The comparisons themselves are O(1).

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** The length boundaries 2/3 and 12/13, empty text (too short), and a name that breaks several rules at once.

**Additional test:** `usernameProblem('  ')` returns `'too short'` (also asserted in the code above).

### Solution 36: Flatten the Pyramid

```js
const assert = require('node:assert/strict');

function checkoutStatus(isLoggedIn, itemCount, balance, total) {
  if (!isLoggedIn) {
    return 'Please log in';
  }
  if (itemCount <= 0) {
    return 'Your cart is empty';
  }
  if (balance < total) {
    return 'Not enough balance';
  }
  return 'Order placed';
}

// The original pyramid, kept here only to prove the behaviour did not change.
function checkoutStatusNested(isLoggedIn, itemCount, balance, total) {
  if (isLoggedIn) {
    if (itemCount > 0) {
      if (balance >= total) {
        return 'Order placed';
      } else {
        return 'Not enough balance';
      }
    } else {
      return 'Your cart is empty';
    }
  } else {
    return 'Please log in';
  }
}

assert.equal(checkoutStatus(true, 2, 50, 40), 'Order placed');
assert.equal(checkoutStatus(true, 2, 40, 40), 'Order placed'); // boundary: balance equals total
assert.equal(checkoutStatus(true, 2, 30, 40), 'Not enough balance');
assert.equal(checkoutStatus(false, 0, 0, 0), 'Please log in'); // login is checked first
assert.equal(checkoutStatus(true, 0, 50, 0), 'Your cart is empty'); // additional test
assert.equal(checkoutStatus(true, 2, 50, 40), checkoutStatusNested(true, 2, 50, 40));
assert.equal(checkoutStatus(true, 0, 50, 0), checkoutStatusNested(true, 0, 50, 0));
assert.equal(checkoutStatus(false, 3, 9, 9), checkoutStatusNested(false, 3, 9, 9));
console.log('Solution 36: all tests passed');
```

**Approach:** Each question in the pyramid has one answer that ends the story (not logged in, empty cart, too little balance). Turning each into a guard (`if (bad case) { return message; }`) lets the function leave at that point, so the next question can assume the previous ones passed. The guards are the **negations** of the pyramid's conditions: `isLoggedIn` became `!isLoggedIn`, `itemCount > 0` became `itemCount <= 0`, and `balance >= total` became `balance < total`. The boundary value stays on the correct side. The order is unchanged, and the success case sits at the bottom with no indentation.

**Dry run (input true, 0, 50, 0):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | `!isLoggedIn` | `false` | the first guard is skipped |
| 2 | `itemCount <= 0` | `true` (0 <= 0) | `return 'Your cart is empty';` ends the function |
| 3 | the balance guard and `return 'Order placed';` | never reached | the function has ended |

**Time complexity:** O(1). At most three comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Balance exactly equal to the total (the flipped guard uses `<`, so it still passes), an order that is both logged out and empty, and the empty cart.

**Additional test:** `checkoutStatus(true, 0, 50, 0)` returns `'Your cart is empty'` (also asserted in the code above).

### Solution 37: Point and Rectangle

```js
const assert = require('node:assert/strict');

function pointPosition(x, y, left, bottom, right, top) {
  if (x < left || x > right || y < bottom || y > top) {
    return 'outside';
  }
  if (x === left || x === right || y === bottom || y === top) {
    return 'on the border';
  }
  return 'inside';
}

assert.equal(pointPosition(5, 2, 0, 0, 10, 5), 'inside');
assert.equal(pointPosition(0, 3, 0, 0, 10, 5), 'on the border');
assert.equal(pointPosition(10, 5, 0, 0, 10, 5), 'on the border'); // the top-right corner
assert.equal(pointPosition(11, 3, 0, 0, 10, 5), 'outside');
assert.equal(pointPosition(5, -1, 0, 0, 10, 5), 'outside'); // below the bottom edge
assert.equal(pointPosition(5, 5, 0, 0, 10, 5), 'on the border'); // additional test: on the top edge
assert.equal(pointPosition(1, 1, 0, 0, 10, 5), 'inside'); // just inside the corner
console.log('Solution 37: all tests passed');
```

**Approach:** "Outside" means beyond at least one edge, so the four strict comparisons are joined with `||`. Strict comparisons (`<` and `>`) matter, because a point exactly on an edge is **not** beyond it. Once the point is known to be within the edges, it is on the border when it touches any one of them (`===`, joined with `||`), and inside otherwise. Asking "outside" first is what makes the second question simple.

**Dry run (input 10, 5 with the rectangle 0, 0, 10, 5):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | `x < left` is `10 < 0` | `false` | |
| 2 | `x > right` is `10 > 10` | `false` | |
| 3 | `y < bottom` is `5 < 0`, `y > top` is `5 > 5` | `false`, `false` | the "outside" guard is skipped |
| 4 | `x === left` is `10 === 0` | `false` | |
| 5 | `x === right` is `10 === 10` | `true` | `return 'on the border';` |

**Time complexity:** O(1). At most eight comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Corners and each of the four edges are on the border. A point one step inside a corner is inside, and points just beyond an edge are outside.

**Additional test:** `pointPosition(5, 5, 0, 0, 10, 5)` returns `'on the border'` (also asserted in the code above).

### Solution 38: Flip the Condition

```js
const assert = require('node:assert/strict');

function isOutsideWindow(value, low, high) {
  return !(value >= low && value <= high);
}

assert.equal(isOutsideWindow(5, 1, 10), false);
assert.equal(isOutsideWindow(1, 1, 10), false); // boundary: the low end is inside
assert.equal(isOutsideWindow(10, 1, 10), false); // boundary: the high end is inside
assert.equal(isOutsideWindow(0, 1, 10), true);
assert.equal(isOutsideWindow(11, 1, 10), true);
assert.equal(isOutsideWindow(3, 3, 3), false); // edge case: a window of one value
console.log('Solution 38: all tests passed');
```

**Approach:** The condition for "inside" is `value >= low && value <= high`. Putting `!` in front of the whole condition (with parentheses) flips its answer. The parentheses are essential: `!value >= low` would flip `value` first, a very different thing.

**Dry run (input 11, 1, 10):**

| Step | Expression | Value |
|---|---|---|
| 1 | `value >= low` is `11 >= 1` | `true` |
| 2 | `value <= high` is `11 <= 10` | `false` |
| 3 | `true && false` | `false` (the value is not inside) |
| 4 | `!false` | `true`, which is returned |

**Time complexity:** O(1). At most two comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Values on the two ends are inside, so they give `false`. A window of a single value (`low === high`) contains exactly that value.

**Additional test:** `isOutsideWindow(3, 3, 3)` returns `false` (also asserted in the code above).

#### Improved approach: flip each part (De Morgan's laws)

```js
const assert = require('node:assert/strict');

function isOutsideWindow(value, low, high) {
  return value < low || value > high;
}

assert.equal(isOutsideWindow(5, 1, 10), false);
assert.equal(isOutsideWindow(1, 1, 10), false);
assert.equal(isOutsideWindow(10, 1, 10), false);
assert.equal(isOutsideWindow(0, 1, 10), true);
assert.equal(isOutsideWindow(11, 1, 10), true);
assert.equal(isOutsideWindow(3, 3, 3), false);
console.log('Solution 38 (flipped parts): all tests passed');
```

**Trade-offs:** The rule is `!(a && b)` equals `!a || !b`: flip each comparison (`>=` becomes `<`, `<=` becomes `>`) and swap `&&` for `||`. Both versions give the same answers, so the choice is about readability. The `!(...)` form says "not inside" and is easy to check against the inside rule. The flipped form says "below or above" and has no `!` to misread. The boundary values 1 and 10 prove that the flipped comparisons use `<` and `>`, not `<=` and `>=`.

### Solution 39: Count the Questions

```js
const assert = require('node:assert/strict');

function questionsAsked(score) {
  let questions = 1; // the first question is always asked: score >= 90
  if (score >= 90) {
    return questions;
  }
  questions = questions + 1; // the second question: score >= 80
  if (score >= 80) {
    return questions;
  }
  questions = questions + 1; // the third question: score >= 70
  if (score >= 70) {
    return questions;
  }
  questions = questions + 1; // the fourth question: score >= 60
  return questions; // whether it says yes (D) or no (F), nothing else is asked
}

assert.equal(questionsAsked(95), 1);
assert.equal(questionsAsked(85), 2);
assert.equal(questionsAsked(65), 4);
assert.equal(questionsAsked(10), 4);
assert.equal(questionsAsked(90), 1); // boundary: exactly 90 settles at the first question
assert.equal(questionsAsked(89), 2); // boundary: one below needs a second question
assert.equal(questionsAsked(70), 3); // additional test
console.log('Solution 39: all tests passed');
```

**Approach:** The function mirrors the grade chain and keeps a `let` counter that goes up by 1 just before each question. As soon as a question says yes, it returns the count. If the first three fail, the fourth question is also the last, because the grade is settled either way (D or F). The counts are 1, 2, 3, 4, 4: the chain is cheapest for A and dearest for D and F.

**Dry run (input 85):**

| Step | Line | `score` | `questions` |
|---|---|---|---|
| 1 | `let questions = 1;` | 85 | 1 |
| 2 | `score >= 90` is `false`, skip the `return` | 85 | 1 |
| 3 | `questions = questions + 1;` | 85 | 2 |
| 4 | `score >= 80` is `true`, so `return questions;` hands back 2 | 85 | 2 |

**Time complexity:** O(1). At most four comparisons, because the chain has a fixed length. (With n grade bands the chain would need up to n questions, which is O(n).)

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** 90 and 89 sit on either side of the first boundary. D and F need the same number of questions, because the last question settles both. If most scores are in the 60s, asking `score >= 60` first (with the other questions reordered) would make the common case cheaper.

**Additional test:** `questionsAsked(70)` returns `3` (also asserted in the code above).

### Solution 40: Coupon Checker

```js
const assert = require('node:assert/strict');

function couponDecision(code, orderTotal, isMember) {
  switch (code) {
    case 'SAVE10':
      if (orderTotal >= 50) {
        return 'Discount: 10';
      }
      return 'Order too small';
    case 'MEMBER20':
      if (!isMember) {
        return 'Members only';
      }
      if (orderTotal >= 100) {
        return 'Discount: 20';
      }
      return 'Order too small';
    default:
      return 'Unknown code';
  }
}

assert.equal(couponDecision('SAVE10', 50, false), 'Discount: 10'); // boundary: exactly 50
assert.equal(couponDecision('SAVE10', 49, true), 'Order too small');
assert.equal(couponDecision('MEMBER20', 100, true), 'Discount: 20'); // boundary: exactly 100
assert.equal(couponDecision('MEMBER20', 99, true), 'Order too small');
assert.equal(couponDecision('MEMBER20', 500, false), 'Members only');
assert.equal(couponDecision('save10', 80, false), 'Unknown code'); // additional test: the text must match exactly
assert.equal(couponDecision('', 0, false), 'Unknown code'); // edge case: empty code
console.log('Solution 40: all tests passed');
```

**Approach:** The first deciding fact is the code, which is compared with exact texts, so a `switch` fits. Inside each `case`, ordinary `if` guards handle the remaining facts, and every path ends in a `return`, so no `break` is needed. For `'MEMBER20'` the membership guard comes before the total check, as in the table, which is why a non-member with a huge order still gets `'Members only'`. The six table rows map to the six `return` lines.

**Dry run (input 'MEMBER20', 99, true):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | `case 'SAVE10':` | `false` | skip to the next label |
| 2 | `case 'MEMBER20':` | `true` | run this case |
| 3 | `!isMember` | `false` (`isMember` is `true`) | skip the guard |
| 4 | `orderTotal >= 100` | `false` (99) | skip the discount line |
| 5 | `return 'Order too small';` | | the function ends |

**Time complexity:** O(1). A few comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Both totals are tested on each side of their boundary (49/50 and 99/100), a non-member with a big order, a lower-case code, and an empty code.

**Additional test:** `couponDecision('save10', 80, false)` returns `'Unknown code'` (also asserted in the code above).

### Solution 41: Grade with Plus and Minus

```js
const assert = require('node:assert/strict');

function gradeWithSign(score) {
  if (score < 0 || score > 100) {
    return 'Invalid score';
  }
  if (score < 60) {
    return 'F';
  }
  if (score < 70) {
    return 'D';
  }
  if (score === 100) {
    return 'A+'; // 100 has last digit 0, which would wrongly give 'A-'
  }
  let letter = 'C';
  if (score >= 90) {
    letter = 'A';
  } else if (score >= 80) {
    letter = 'B';
  }
  const lastDigit = score % 10;
  if (lastDigit <= 2) {
    return letter + '-';
  }
  if (lastDigit >= 7) {
    return letter + '+';
  }
  return letter;
}

assert.equal(gradeWithSign(83), 'B');
assert.equal(gradeWithSign(90), 'A-');
assert.equal(gradeWithSign(99), 'A+');
assert.equal(gradeWithSign(100), 'A+'); // edge case: breaks the last-digit pattern
assert.equal(gradeWithSign(65), 'D');
assert.equal(gradeWithSign(82), 'B-'); // additional test: last digit 2 is still a minus
assert.equal(gradeWithSign(87), 'B+');
assert.equal(gradeWithSign(70), 'C-'); // boundary: the lowest score with a letter above D
assert.equal(gradeWithSign(59), 'F');
assert.equal(gradeWithSign(101), 'Invalid score');
console.log('Solution 41: all tests passed');
```

**Approach:** Guards first: invalid scores, then `'F'` and `'D'` (which have no sign), then 100, which breaks the last-digit rule. For 70 to 99 two separate decisions remain: the letter (a `let` box that starts as `'C'`) and the sign (from `score % 10`). Splitting them avoids thirty separate branches.

**Dry run (input 87):**

| Step | Question or line | Answer | What happens |
|---|---|---|---|
| 1 | `score < 0 \|\| score > 100` | `false` | skip |
| 2 | `score < 60`, `score < 70`, `score === 100` | all `false` | skip |
| 3 | `let letter = 'C';` | | `letter` is `'C'` |
| 4 | `score >= 90` is `false`; `score >= 80` is `true` | | `letter = 'B';` |
| 5 | `const lastDigit = score % 10;` | | `lastDigit` is 7 |
| 6 | `lastDigit <= 2` is `false`; `lastDigit >= 7` is `true` | | `return letter + '+';` hands back `'B+'` |

**Time complexity:** O(1). A fixed number of comparisons.

**Space complexity:** O(1) auxiliary. Two small extra boxes.

**Edge cases:** 100 (the exception), 59/60 and 69/70 (the edges of the unsigned grades), the scores with last digits 2/3 and 6/7, and invalid scores at both ends.

**Additional test:** `gradeWithSign(82)` returns `'B-'` (also asserted in the code above).

### Solution 42: Sort Three Numbers

```js
const assert = require('node:assert/strict');

function sortThree(a, b, c) {
  let first = a;
  let second = b;
  let third = c;

  if (first > second) {
    const spare = first;
    first = second;
    second = spare;
  }
  if (second > third) {
    const spare = second;
    second = third;
    third = spare;
  }
  if (first > second) {
    const spare = first;
    first = second;
    second = spare;
  }
  return `${first}, ${second}, ${third}`;
}

assert.equal(sortThree(3, 1, 2), '1, 2, 3');
assert.equal(sortThree(3, 2, 1), '1, 2, 3');
assert.equal(sortThree(1, 2, 3), '1, 2, 3'); // already sorted: no swaps happen
assert.equal(sortThree(2, 2, 1), '1, 2, 2'); // additional test: repeated values
assert.equal(sortThree(-1, 5, 0), '-1, 0, 5'); // edge case: a negative number
assert.equal(sortThree(2, 3, 1), '1, 2, 3');
console.log('Solution 42: all tests passed');
```

**Approach:** Compare-and-swap puts two neighbours in order. After the first two steps the largest number has moved into the last box, and the third step orders the first two. The three steps are separate `if` statements, because each must always be asked. Each swap needs a spare box, or one value is overwritten. Using `>` avoids pointless swaps of equal values.

**Dry run (input 3, 1, 2):**

| Step | Line | `first` | `second` | `third` |
|---|---|---|---|---|
| 1 | the three `let` lines | 3 | 1 | 2 |
| 2 | `first > second` is `3 > 1`: true, swap | 1 | 3 | 2 |
| 3 | `second > third` is `3 > 2`: true, swap | 1 | 2 | 3 |
| 4 | `first > second` is `1 > 2`: false, skip | 1 | 2 | 3 |
| 5 | `return` builds `'1, 2, 3'` | 1 | 2 | 3 |

**Time complexity:** O(1). Exactly three comparisons and at most three swaps.

**Space complexity:** O(1) auxiliary. Three working boxes and one spare.

**Edge cases:** An already sorted input, a reversed input, equal values and negative numbers. All six orderings of three distinct numbers are handled by the same three steps.

**Additional test:** `sortThree(2, 2, 1)` returns `'1, 2, 2'` (also asserted in the code above).

### Solution 43: Interval Relation

```js
const assert = require('node:assert/strict');

function intervalRelation(aStart, aEnd, bStart, bEnd) {
  if (aEnd < bStart || bEnd < aStart) {
    return 'apart';
  }
  if (aStart === bStart && aEnd === bEnd) {
    return 'same';
  }
  if (aStart <= bStart && bEnd <= aEnd) {
    return 'a contains b';
  }
  if (bStart <= aStart && aEnd <= bEnd) {
    return 'b contains a';
  }
  return 'overlap';
}

assert.equal(intervalRelation(1, 5, 6, 9), 'apart');
assert.equal(intervalRelation(6, 9, 1, 5), 'apart'); // the second range comes first
assert.equal(intervalRelation(1, 5, 5, 9), 'overlap'); // boundary: they touch at the point 5
assert.equal(intervalRelation(1, 10, 3, 4), 'a contains b');
assert.equal(intervalRelation(3, 4, 1, 10), 'b contains a');
assert.equal(intervalRelation(2, 6, 2, 6), 'same');
assert.equal(intervalRelation(1, 5, 3, 9), 'overlap');
assert.equal(intervalRelation(1, 5, 1, 3), 'a contains b'); // additional test: a shared start is still containment
assert.equal(intervalRelation(3, 3, 3, 3), 'same'); // edge case: two single points
console.log('Solution 43: all tests passed');
```

**Approach:** The questions go from the most separating to the least. After "apart" is ruled out, the ranges share a point. "Same" comes before the containment questions, because identical ranges satisfy both. Whatever is left shares some points without either containing the other: `'overlap'`. `<` in the apart check means touching ranges are not apart, and `<=` in the containment checks lets a shared start or end count as contained.

**Dry run (input 1, 5, 5, 9):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | `aEnd < bStart` is `5 < 5`, `bEnd < aStart` is `9 < 1` | `false`, `false` | not apart |
| 2 | `aStart === bStart && aEnd === bEnd` is `1 === 5 && ...` | `false` | not the same |
| 3 | `aStart <= bStart && bEnd <= aEnd` is `true && 9 <= 5` | `false` | a does not contain b |
| 4 | `bStart <= aStart && aEnd <= bEnd` is `5 <= 1 && ...` | `false` | b does not contain a |
| 5 | `return 'overlap';` | | the function ends |

**Time complexity:** O(1). At most ten comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Touching ranges, ranges sharing only a start, identical ranges, and single-point ranges. Swapping the two ranges swaps `'a contains b'` with `'b contains a'` but leaves the other answers unchanged.

**Additional test:** `intervalRelation(1, 5, 1, 3)` returns `'a contains b'` (also asserted in the code above).

### Solution 44: Valid Calendar Date

```js
const assert = require('node:assert/strict');

function isValidDate(year, month, day) {
  if (year < 1 || month < 1 || month > 12 || day < 1) {
    return false;
  }
  let daysInThisMonth = 31;
  switch (month) {
    case 4:
    case 6:
    case 9:
    case 11:
      daysInThisMonth = 30;
      break;
    case 2:
      if ((year % 4 === 0 && year % 100 !== 0) || year % 400 === 0) {
        daysInThisMonth = 29;
      } else {
        daysInThisMonth = 28;
      }
      break;
  }
  return day <= daysInThisMonth;
}

assert.equal(isValidDate(2024, 2, 29), true);
assert.equal(isValidDate(2023, 2, 29), false);
assert.equal(isValidDate(1900, 2, 29), false);
assert.equal(isValidDate(2000, 2, 29), true);
assert.equal(isValidDate(2023, 4, 31), false);
assert.equal(isValidDate(2023, 4, 30), true); // additional test: the last valid day of a 30-day month
assert.equal(isValidDate(2023, 12, 31), true);
assert.equal(isValidDate(2023, 13, 1), false);
assert.equal(isValidDate(2023, 5, 0), false); // edge case: day zero
assert.equal(isValidDate(0, 1, 1), false); // edge case: year zero
console.log('Solution 44: all tests passed');
```

**Approach:** The guard removes everything that is wrong whatever the month. The `switch` then names the 30-day months and handles February with the leap-year rule from Problem 21. The `let` box starts at 31, the most common length, and changes only when needed. The `break` statements stop each group sliding into the next. The answer is one comparison: does the day fit in the month?

**Dry run (input 2023, 2, 29):**

| Step | Question or line | Value |
|---|---|---|
| 1 | the guard: year below 1, month outside 1 to 12, day below 1 | all `false`, so continue |
| 2 | `let daysInThisMonth = 31;` | 31 |
| 3 | `switch (month)` finds `case 2:` | |
| 4 | `year % 4 === 0` is `2023 % 4 === 0` | `false`, so the first part of the leap rule is `false` |
| 5 | `year % 400 === 0` | `false`, so the `else` runs: `daysInThisMonth = 28;` |
| 6 | `break;` then `return day <= daysInThisMonth;` | `29 <= 28` is `false` |

**Time complexity:** O(1). A fixed number of comparisons.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** 29 February in leap years (2000, 2024) and not in 1900 or 2023, the last day of 30-day and 31-day months, month 13, day 0 and year 0.

**Additional test:** `isValidDate(2023, 4, 30)` returns `true` (also asserted in the code above).

### Solution 45: Earlier Date

```js
const assert = require('node:assert/strict');

function compareDates(year1, month1, day1, year2, month2, day2) {
  if (year1 !== year2) {
    return year1 < year2 ? -1 : 1;
  }
  if (month1 !== month2) {
    return month1 < month2 ? -1 : 1;
  }
  if (day1 !== day2) {
    return day1 < day2 ? -1 : 1;
  }
  return 0;
}

assert.equal(compareDates(2023, 5, 10, 2024, 1, 1), -1);
assert.equal(compareDates(2024, 3, 1, 2024, 2, 28), 1);
assert.equal(compareDates(2024, 2, 28, 2024, 2, 28), 0);
assert.equal(compareDates(2024, 2, 10, 2024, 2, 11), -1); // only the day differs
assert.equal(compareDates(2025, 1, 1, 2024, 12, 31), 1); // additional test: the year outranks month and day
assert.equal(compareDates(2024, 12, 31, 2025, 1, 1), -1); // the same pair, reversed
console.log('Solution 45: all tests passed');
```

**Approach:** Like comparing words letter by letter, the first position that differs decides, and later positions are not even looked at. Each guard asks "do these differ at this level?" and, if so, answers with a ternary: `-1` when the first is smaller, otherwise `1`. If all three levels match, the dates are the same, so the last line returns 0. Checking only months and days would put 31 December 2024 after 1 January 2025.

**Dry run (input 2025, 1, 1 and 2024, 12, 31):**

| Step | Question | Answer | What happens |
|---|---|---|---|
| 1 | `year1 !== year2` is `2025 !== 2024` | `true` | the year level decides |
| 2 | `year1 < year2` is `2025 < 2024` | `false` | the ternary gives 1 |
| 3 | `return 1;` | | the function ends; months and days are never compared |

**Time complexity:** O(1). At most six comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** Identical dates (0), dates that differ only in the day, and a later year with an earlier month and day.

**Additional test:** `compareDates(2025, 1, 1, 2024, 12, 31)` returns `1` (also asserted in the code above).

### Solution 46: Age on a Date

```js
const assert = require('node:assert/strict');

function ageOnDate(birthYear, birthMonth, birthDay, year, month, day) {
  let age = year - birthYear;
  const birthdayNotYetReached = month < birthMonth || (month === birthMonth && day < birthDay);
  if (birthdayNotYetReached) {
    age = age - 1;
  }
  return age;
}

assert.equal(ageOnDate(2000, 6, 15, 2024, 6, 14), 23);
assert.equal(ageOnDate(2000, 6, 15, 2024, 6, 15), 24); // boundary: on the birthday itself
assert.equal(ageOnDate(2000, 6, 15, 2024, 7, 1), 24); // the shortcut `month < birthMonth || day < birthDay` gives 23
assert.equal(ageOnDate(2000, 6, 15, 2000, 6, 15), 0); // edge case: the day of birth
assert.equal(ageOnDate(2000, 6, 15, 2024, 5, 30), 23);
assert.equal(ageOnDate(2000, 2, 29, 2023, 2, 28), 22); // additional test: a leap-day birthday, the day before
assert.equal(ageOnDate(2000, 2, 29, 2023, 3, 1), 23);
console.log('Solution 46: all tests passed');
```

**Approach:** The year difference is the age if the birthday has already happened this year, and one too high otherwise. "Not yet reached" has two parts: an earlier month, or the **same** month with an earlier day. The second part needs both conditions together, so it is in parentheses. A named `const` makes the `if` read like a sentence. The shortcut version wrongly fires in later months too (1 July against a 15 June birthday).

**Dry run (input 2000, 6, 15 and 2024, 7, 1):**

| Step | Line | Value |
|---|---|---|
| 1 | `let age = year - birthYear;` | `age` is 24 |
| 2 | `month < birthMonth` is `7 < 6` | `false` |
| 3 | `month === birthMonth && day < birthDay` is `false && ...` | `false` |
| 4 | `birthdayNotYetReached` is `false \|\| false` | `false` |
| 5 | the `if` block is skipped; `return age;` | 24 |

**Time complexity:** O(1). A few comparisons.

**Space complexity:** O(1) auxiliary. Two extra boxes.

**Edge cases:** The day before, the day of and the day after the birthday, the day of birth (age 0), and a leap-day birthday compared on 28 February and 1 March.

**Additional test:** `ageOnDate(2000, 2, 29, 2023, 2, 28)` returns `22` (also asserted in the code above).

### Solution 47: Compass Turn

```js
const assert = require('node:assert/strict');

function turnCompass(heading, turn) {
  switch (heading) {
    case 'N':
      switch (turn) {
        case 'left':
          return 'W';
        case 'right':
          return 'E';
        case 'around':
          return 'S';
        default:
          return 'unknown';
      }
    case 'E':
      switch (turn) {
        case 'left':
          return 'N';
        case 'right':
          return 'S';
        case 'around':
          return 'W';
        default:
          return 'unknown';
      }
    case 'S':
      switch (turn) {
        case 'left':
          return 'E';
        case 'right':
          return 'W';
        case 'around':
          return 'N';
        default:
          return 'unknown';
      }
    case 'W':
      switch (turn) {
        case 'left':
          return 'S';
        case 'right':
          return 'N';
        case 'around':
          return 'E';
        default:
          return 'unknown';
      }
    default:
      return 'unknown';
  }
}

assert.equal(turnCompass('N', 'right'), 'E');
assert.equal(turnCompass('W', 'right'), 'N'); // wraps from the last heading to the first
assert.equal(turnCompass('S', 'around'), 'N');
assert.equal(turnCompass('E', 'left'), 'N');
assert.equal(turnCompass('X', 'left'), 'unknown');
assert.equal(turnCompass('N', 'spin'), 'unknown'); // additional test: a valid heading with an invalid turn
assert.equal(turnCompass('N', 'left'), 'W'); // wraps from the first heading to the last
console.log('Solution 47: all tests passed');
```

**Approach:** The table has two inputs, so the code has two levels. The outer `switch` picks the row by heading, and the inner `switch` picks the cell by turn. Every inner `switch` returns on all of its paths (its `default` included), so execution can never slide from one outer case into the next, and no `break` is needed. Two defaults are needed: the inner one covers an unknown turn, and the outer one covers an unknown heading.

**Dry run (input 'W' and 'right'):**

| Step | What the computer does |
|---|---|
| 1 | The call starts: `heading` is `'W'`, `turn` is `'right'`. |
| 2 | The outer `switch` compares `'W'` with `'N'`, `'E'` and `'S'`: no match. |
| 3 | `case 'W':` matches, so its inner `switch (turn)` runs. |
| 4 | `case 'left':` does not match `'right'`; `case 'right':` matches. |
| 5 | `return 'N';` ends the function. |

**Time complexity:** O(1). At most eight comparisons.

**Space complexity:** O(1) auxiliary. No extra boxes.

**Edge cases:** The wrap-around from west to north and from north to west, an unknown heading, and a known heading with an unknown turn.

**Additional test:** `turnCompass('N', 'spin')` returns `'unknown'` (also asserted in the code above).

### Solution 48: Binary Search Decision

```js
const assert = require('node:assert/strict');

function searchStep(low, high, target) {
  const middle = Math.floor((low + high) / 2);
  if (target === middle) {
    return `found at ${middle}`;
  } else if (target < middle) {
    return `search ${low}-${middle - 1}`;
  } else {
    return `search ${middle + 1}-${high}`;
  }
}

assert.equal(searchStep(1, 100, 50), 'found at 50');
assert.equal(searchStep(1, 100, 30), 'search 1-49');
assert.equal(searchStep(1, 100, 75), 'search 51-100');
assert.equal(searchStep(51, 100, 75), 'found at 75'); // the next step of the previous call
assert.equal(searchStep(3, 4, 4), 'search 4-4'); // additional test: the middle rounds down
assert.equal(searchStep(3, 3, 3), 'found at 3'); // edge case: a range of one number
console.log('Solution 48: all tests passed');
```

**Approach:** The middle is the average of the two ends, rounded down with `Math.floor`. A three-way decision follows: the target is the middle, below it or above it. When it is not the middle, the middle is ruled out too, so the new range stops one short of it. Each step roughly halves the range, so 1000 numbers shrink to one in about 10 steps. That halving is what makes binary search fast.

**Dry run (input 1, 100, 30):**

| Step | Line | Value |
|---|---|---|
| 1 | call `searchStep(1, 100, 30)` | `low` 1, `high` 100, `target` 30 |
| 2 | `const middle = Math.floor((low + high) / 2);` | `101 / 2` is 50.5, rounded down: 50 |
| 3 | `target === middle` is `30 === 50` | `false` |
| 4 | `target < middle` is `30 < 50` | `true` |
| 5 | `return \`search ${low}-${middle - 1}\`;` | `'search 1-49'` |

**Time complexity:** O(1). One addition, one division and at most two comparisons. (Repeating the step until the target is found takes O(log n) steps for a range of n numbers.)

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** A target exactly in the middle, ranges of one number or two numbers (where the middle is the lower one), and targets at both ends of a range.

**Additional test:** `searchStep(3, 4, 4)` returns `'search 4-4'` (also asserted in the code above).

### Solution 49: Ordinal Suffix

```js
const assert = require('node:assert/strict');

function ordinalOf(n) {
  const lastTwoDigits = n % 100;
  if (lastTwoDigits >= 11 && lastTwoDigits <= 13) {
    return `${n}th`;
  }
  switch (n % 10) {
    case 1:
      return `${n}st`;
    case 2:
      return `${n}nd`;
    case 3:
      return `${n}rd`;
    default:
      return `${n}th`;
  }
}

assert.equal(ordinalOf(1), '1st');
assert.equal(ordinalOf(2), '2nd');
assert.equal(ordinalOf(3), '3rd');
assert.equal(ordinalOf(4), '4th');
assert.equal(ordinalOf(12), '12th'); // exception: 11, 12 and 13 use th
assert.equal(ordinalOf(22), '22nd');
assert.equal(ordinalOf(111), '111th'); // additional test: the exception also applies in the hundreds
assert.equal(ordinalOf(101), '101st'); // last two digits 01 are not an exception
assert.equal(ordinalOf(10), '10th'); // edge case: last digit 0
console.log('Solution 49: all tests passed');
```

**Approach:** The exception has to be asked first, because the general rule gives the wrong answer for it (11 ends in 1, but is not `'11st'`). `n % 100` keeps the last two digits, so `lastTwoDigits >= 11 && lastTwoDigits <= 13` catches 11, 12, 13, 111, 112, 113 and so on. Anything else follows the last digit, `n % 10`, which suits a `switch` with exact cases, and `default` covers 0 and 4 to 9. The `lastTwoDigits` box gives the exception a readable name.

**Dry run (input 12):**

| Step | Line | Value |
|---|---|---|
| 1 | `const lastTwoDigits = n % 100;` | 12 |
| 2 | `lastTwoDigits >= 11 && lastTwoDigits <= 13` | `true && true`, so `true` |
| 3 | `return \`${n}th\`;` | `'12th'`; the `switch` is never reached |

For 22 the exception is `false` (22 is not from 11 to 13), and `22 % 10` is 2, so `case 2:` returns `'22nd'`.

**Time complexity:** O(1). Two remainders and a few comparisons.

**Space complexity:** O(1) auxiliary. One extra box.

**Edge cases:** The teens 11 to 13 (and 111 to 113), numbers ending in 1, 2 and 3 outside the teens (21, 22, 23, 101), and numbers ending in 0.

**Additional test:** `ordinalOf(111)` returns `'111th'` (also asserted in the code above).

### Solution 50: Day of the Week

```js
const assert = require('node:assert/strict');

function dayOfWeek(year, month, day) {
  let adjustedMonth = month;
  let adjustedYear = year;
  if (month < 3) {
    adjustedMonth = month + 12;
    adjustedYear = year - 1;
  }
  const yearInCentury = adjustedYear % 100;
  const century = Math.floor(adjustedYear / 100);
  const h =
    (day +
      Math.floor((13 * (adjustedMonth + 1)) / 5) +
      yearInCentury +
      Math.floor(yearInCentury / 4) +
      Math.floor(century / 4) +
      5 * century) %
    7;

  switch (h) {
    case 0:
      return 'Saturday';
    case 1:
      return 'Sunday';
    case 2:
      return 'Monday';
    case 3:
      return 'Tuesday';
    case 4:
      return 'Wednesday';
    case 5:
      return 'Thursday';
    case 6:
      return 'Friday';
    default:
      return 'unknown'; // h is always 0 to 6, so this is only a safety net
  }
}

assert.equal(dayOfWeek(2000, 1, 1), 'Saturday');
assert.equal(dayOfWeek(2024, 2, 29), 'Thursday');
assert.equal(dayOfWeek(1969, 7, 20), 'Sunday');
assert.equal(dayOfWeek(2023, 10, 31), 'Tuesday');
assert.equal(dayOfWeek(1900, 1, 1), 'Monday'); // additional test: the start of the range
assert.equal(dayOfWeek(2024, 3, 1), 'Friday'); // the day after a leap day, no month shift
assert.equal(dayOfWeek(2024, 12, 25), 'Wednesday');
console.log('Solution 50: all tests passed');
```

**Approach:** The formula needs January and February to be months 13 and 14 of the previous year, so a small `if` shifts them into two `let` boxes and leaves the inputs alone. `yearInCentury` and `century` name the two parts of the year. `h` is a weighted sum modulo 7, a number from 0 (Saturday) to 6. The `switch` maps each number to a name. The formula is a known result; the decisions here are the month shift and the `switch`.

**Dry run (input 2000, 1, 1):**

| Step | Line | Value |
|---|---|---|
| 1 | `month < 3` is `1 < 3` | `true`: `adjustedMonth` becomes 13, `adjustedYear` becomes 1999 |
| 2 | `yearInCentury` and `century` | 99 and 19 |
| 3 | `Math.floor(13 * 14 / 5)` | `182 / 5` is 36.4, rounded down: 36 |
| 4 | `Math.floor(99 / 4)` and `Math.floor(19 / 4)` | 24 and 4 |
| 5 | `5 * century` | 95 |
| 6 | the sum `1 + 36 + 99 + 24 + 4 + 95` | 259 |
| 7 | `259 % 7` | 0, so `case 0:` returns `'Saturday'` |

**Time complexity:** O(1). A fixed number of arithmetic operations and comparisons.

**Space complexity:** O(1) auxiliary. A handful of small boxes.

**Edge cases:** January and February (the shift), the last days of December, a leap day, the first day of the allowed range, and a date right after a leap day.

**Additional test:** `dayOfWeek(1900, 1, 1)` returns `'Monday'` (also asserted in the code above).

