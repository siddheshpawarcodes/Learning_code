# Loops: for, while, do...while, break and continue: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 1**
> **Prerequisites:** [Conditional Statements](../06-conditionals/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Write `for`, `while` and `do...while` loops, and choose the right one for the job.
- Name the **init**, **condition** and **update** of any loop, and say how many times its body runs (including zero).
- Count **up, down and by steps**, and avoid the off-by-one errors that come with `<` versus `<=`.
- Build answers with **accumulators**: totals, products, counts, strings and "best so far" values.
- Visit a **string** one position at a time, forwards, backwards, in steps of two, and with two positions at once.
- Use **`break`**, **`continue`** and an early **`return`** to stop or skip work.
- Combine loops with **`if`** to count, filter and search.
- Fix **endless loops**, off-by-one bugs and misplaced accumulators.
- Write a **trace table** (one row per check of the condition) for any loop, and use it to find bugs.
- Use loops as the first tools of algorithm thinking: scanning, early exit, two positions, running state, and loops that shrink the problem fast.

## The concept in brief

A **loop** repeats a body while a condition is true. Every loop answers three questions: where does it **start** (init), when does it **keep going** (condition, checked *before* every trip), and what **changes** after each trip (update). A `for` loop writes the three parts in one header, a `while` loop has only the condition (you write the update in the body), and `do...while` checks *after* the body so it always runs at least once. An **accumulator** is a box created **before** the loop that collects results. `break` leaves a loop, `continue` skips to the next trip. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
for (let i = start; i < end; i++) { body }      counts start, start+1, ..., end-1
for (let i = start; i <= end; i++) { body }     counts start, ..., end
for (let i = start; i >= end; i--) { body }     counts down
for (let i = 0; i < text.length; i++) { text[i] }   every character of a string

while (condition) { body }          the body must change what the condition looks at
do { body } while (condition);      body first, check afterwards (note the semicolon)

break;      leave the loop now
continue;   skip to the next trip (a for loop still runs its update)
return x;   leave the loop and the function
```

Accumulator starting values: a total starts at `0`, a product at `1`, a count at `0`, a piece of text at `''`. Declare the accumulator **before** the loop. In a string of length `n` the valid positions are `0` to `n - 1`.

**The practice template.** Every problem gives you a function to fill in. If this looks new, re-read section C9 of [Values, Literals, Expressions and Variables](../01-values-and-variables/lesson.md): the part between the curly braces is yours, the names in the parentheses are boxes filled in by the caller, and `return` hands the answer back. Check your work with `const assert = require('node:assert/strict');` at the top of your file and one `assert.equal(call, expected);` line per example.

**Trace tables.** In the solutions, **each row is one check of the condition plus what the body then did**, and the last row is the check that fails. Draw the same table on paper before you code.

**If a run hangs**, your loop is probably endless. Press **Ctrl+C** in the terminal to stop it, then look for the line that should change what the condition looks at.

## Worked examples

### Worked Example 1: A Walking Challenge

**Restate the task.** In a walking challenge you walk 1000 steps on day 1, and every later day you walk 500 steps more than the day before. Write `challengeSteps(days)` so that it returns the total number of steps over all the days.

**Inputs and output.** Input: `days`, a whole number (0 or more). Output: the total steps.

**Solve it by hand first.** For 3 days: day 1 is 1000, day 2 is 1500, day 3 is 2000, so the total is `1000 + 1500 + 2000 = 4500`. For 0 days there is nothing to add, so the total is 0. Two numbers change as the days pass: today's steps (1000, 1500, 2000, ...) and the running total. Each needs its own box.

**Plan in pseudocode.**

```text
total = 0
stepsToday = 1000
repeat once for each day:
    total = total + stepsToday
    stepsToday = stepsToday + 500
return total
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function challengeSteps(days) {
  let total = 0;
  let stepsToday = 1000;
  for (let day = 1; day <= days; day++) {
    total = total + stepsToday;
    stepsToday = stepsToday + 500;
  }
  return total;
}

assert.equal(challengeSteps(3), 4500);
assert.equal(challengeSteps(1), 1000);
assert.equal(challengeSteps(0), 0);
console.log('challengeSteps(3) is', challengeSteps(3));
```

```output
challengeSteps(3) is 4500
```

**Trace of `challengeSteps(3)`.**

| Check | `day` | `day <= 3`? | `total` after the body | `stepsToday` after the body |
|---|---|---|---|---|
| 1 | 1 | true | 1000 | 1500 |
| 2 | 2 | true | 2500 | 2000 |
| 3 | 3 | true | 4500 | 2500 |
| 4 | 4 | false | 4500 | 2500 |

**Why this shape?** The counter `day` is only there to repeat the body the right number of times. The real work happens in the two boxes that change together. Update `total` **before** `stepsToday`: reversed, day 1 would add 1500.

### Worked Example 2: Halving by Two

**Restate the task.** Write `timesDivisibleByTwo(n)` so that it returns how many times a whole number can be divided by 2 and still give a whole number. For example, 40 gives 20, then 10, then 5, and 5 is odd, so the answer is 3.

**Inputs and output.** Input: `n`, a whole number with `n >= 1`. Output: the count.

**Solve it by hand first.** 40 → 20 → 10 → 5: three divisions. 7 is already odd: zero divisions. 64 → 32 → 16 → 8 → 4 → 2 → 1: six. We do not know the count in advance, but we know the stopping rule ("stop when the number is odd"), so this is a `while` loop. **Careful with 0:** `0 % 2 === 0` and `0 / 2` is `0`, so the loop would never end. That is why the constraint says `n >= 1`.

**Plan in pseudocode.**

```text
remaining = n
count = 0
while remaining is even:
    remaining = remaining / 2
    count = count + 1
return count
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function timesDivisibleByTwo(n) {
  let remaining = n;
  let count = 0;
  while (remaining % 2 === 0) {
    remaining = remaining / 2;
    count = count + 1;
  }
  return count;
}

assert.equal(timesDivisibleByTwo(40), 3);
assert.equal(timesDivisibleByTwo(7), 0);
assert.equal(timesDivisibleByTwo(64), 6);
assert.equal(timesDivisibleByTwo(1), 0);
console.log('timesDivisibleByTwo(40) is', timesDivisibleByTwo(40));
```

```output
timesDivisibleByTwo(40) is 3
```

**Trace of `timesDivisibleByTwo(40)`.**

| Check | `remaining` | `remaining % 2 === 0`? | `remaining` after | `count` after |
|---|---|---|---|---|
| 1 | 40 | true | 20 | 1 |
| 2 | 20 | true | 10 | 2 |
| 3 | 10 | true | 5 | 3 |
| 4 | 5 | false | 5 | 3 |

**Testing habit to copy.** The tests include a number that is already odd (zero trips) and `1` (also zero trips), the two smallest cases. A `while` loop that may run zero times is the usual place for mistakes.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C, D and G.
2. **Do the problems in order.** Problems 01 to 10 each teach one idea. Later problems reuse the earlier ideas.
3. **For every problem:**
   - Read the description and the example. Work the example out **by hand with a trace table** before you touch the keyboard.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `const assert = require('node:assert/strict');` line at the top, and write one `assert.equal(...)` line for each example.
   - Write your code, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. Hint 3 gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the matching solution, compare it with yours, and follow its trace table.
4. **Broken loops.** Problems 16, 17 and 28 show an earlier version of the function in a `text` block inside the description. Read it, but do not paste it into a file and run it: the one in Problem 16 never ends. The faulty function in Problem 15 is its starter code, which is safe to run (it only returns the wrong text). All starter code is safe to run.
5. **Problem 03 prints instead of returning.** Its solution checks the printed text with a small tool called `captureLogs`. Treat it as a ready-made black box; how it works is taught later.
6. **Tests.** Write them before the loop. Include the smallest input (often 0, 1 or an empty string), because loops that run zero times are where many bugs hide.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Add Up One to N | Beginner | `for` loop with a total accumulator |
| 2 | Numbers in a Row | Beginner | building a string with a loop |
| 3 | Print the Countdown | Beginner | counting down, `console.log` inside a loop |
| 4 | Count by Steps | Beginner | an update that adds more than 1 |
| 5 | Weeks to Reach the Goal | Beginner | `while` when the number of trips is unknown |
| 6 | Insert at Least One Coin | Beginner | `do...while` |
| 7 | Count a Letter | Beginner | visiting each character by position |
| 8 | Reverse the Text | Beginner | walking a string backwards |
| 9 | Find the First Space | Beginner | `break` once found |
| 10 | Skip the Threes | Beginner | `continue` |
| 11 | Factorial | Beginner | a product accumulator starting at 1 |
| 12 | Sum Between Two Numbers | Beginner | inclusive bounds and a loop that runs zero times |
| 13 | How Many Times Does It Run | Beginner | predicting trip counts (end excluded, steps) |
| 14 | Power by Repeating | Beginner | repeating a multiplication a given number of times |
| 15 | Fix the Extra Character | Beginner | off-by-one with string positions |
| 16 | Fix the Endless Loop | Beginner | the missing update in a `while` |
| 17 | Fix the Reset | Beginner | accumulator declared inside the loop |
| 18 | Count the Vowels | Beginner | loop plus `if` with `\|\|` |
| 19 | Add the Digits | Beginner | `while` with `% 10` and `Math.floor` |
| 20 | Every Other Character | Beginner | stepping through a string by 2 |
| 21 | Fizz Buzz Text | Basic | `if` chain in a loop, separators |
| 22 | Count the Leap Years | Basic | a loop around the leap-year rule |
| 23 | Threes and Fives | Basic | `\|\|` in a loop, exclusive upper bound |
| 24 | Does It Contain a Digit | Basic | searching with an early `return true` |
| 25 | Doubling Until Full | Basic | a quantity that changes by multiplying |
| 26 | Fewest Coins | Basic | several `while` loops one after another |
| 27 | Last Index of a Letter | Basic | scanning backwards and stopping at the first hit |
| 28 | Rewrite as a For Loop | Basic | init, condition and update moved into a header |
| 29 | Common Prefix Length | Basic | two strings, one position, stop at a mismatch |
| 30 | All the Same | Basic | "all" check with an early `return false` |
| 31 | Palindrome Check | Intermediate | two positions moving toward each other |
| 32 | Smallest Count to Exceed | Intermediate | a counter that is needed after the loop |
| 33 | Give Up After Max Tries | Intermediate | a guard that stops a long-running loop |
| 34 | Smallest Factor | Intermediate | search with early exit, stopping at the square root |
| 35 | Longest Run | Intermediate | comparing with the previous character, best so far |
| 36 | Threes and Fives, Fewer Steps | Intermediate | visiting only the numbers that matter |
| 37 | Count the Words | Intermediate | a boolean state flag |
| 38 | Capitalize Each Word | Intermediate | using the previous character to decide |
| 39 | Halve Until One | Intermediate | a loop that shrinks fast (counting trips) |
| 40 | Fibonacci Until Big Enough | Intermediate | updating two boxes in the right order |
| 41 | Is Subsequence | Medium | one position advances only on a match |
| 42 | Guess the Number | Medium | halving a range with `low` and `high` |
| 43 | Fast Power | Medium | repeated squaring: fewer trips |
| 44 | Best Time to Buy and Sell | Medium | remembering the lowest value so far |
| 45 | Counting Valleys | Medium | a running level that goes up and down |
| 46 | Balanced Parentheses | Medium | a counter with early failure |
| 47 | Find the Pivot | Medium | two passes, a running left total |
| 48 | Roman Numerals | Medium | scanning right to left with the previous value |
| 49 | Excel Column Number | Medium | building a number digit by digit in base 26 |
| 50 | Card Number Check | Medium | a flag that alternates every trip |

## Problems

### Problem 01: Add Up One to N

- **Difficulty:** Beginner
- **Concepts:** `for` loop, counter, accumulator
- **Problem description:** Write `sumOneToN` so that it returns the total of all whole numbers from 1 up to and including `n`. This is the classic first loop. A box called `total` starts at `0` **before** the loop, and every trip adds the current counter value to it. When `n` is 0 there is nothing to add, so the answer is 0.
- **Input:** `n`, a whole number.
- **Output:** `1 + 2 + ... + n` as a number (0 when `n` is 0).
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  sumOneToN(4)
  Output: 10
  Input:  sumOneToN(0)
  Output: 0
  ```

- **Explanation:** For `n = 4` the loop adds 1, 2, 3 and 4 one at a time, so `total` becomes 1, 3, 6, 10. For `n = 0` the first check `1 <= 0` is false, the body never runs, and `total` keeps its starting value 0.
- **Hints:**
  - **Hint 1:** What should `total` hold before any number has been added? Create it before the loop.
  - **Hint 2:** The counter must include `n` itself. Which comparison, `<` or `<=`, keeps `n`?
  - **Hint 3:** `total = 0`; for `number` from 1 up to `n`: `total = total + number`; then return `total`.
- **Starter code:**

  ```js
  function sumOneToN(n) {
    // TODO: add 1 + 2 + ... + n with a for loop and return the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Numbers in a Row

- **Difficulty:** Beginner
- **Concepts:** building a string, `for` loop, `+` with text
- **Problem description:** Write `numbersInARow` so that it returns the numbers from 1 to `n` written one after another with nothing between them. A loop can build text just as it builds a total: start with an empty string `''` and join something onto it on every trip. When a number is joined to a string with `+`, JavaScript writes the number as text.
- **Input:** `n`, a whole number.
- **Output:** a string such as `'12345'`; the empty string when `n` is 0.
- **Constraints:** `0 <= n <= 9`, so every number is a single digit.
- **Example:**

  ```text
  Input:  numbersInARow(5)
  Output: '12345'
  Input:  numbersInARow(0)
  Output: ''
  ```

- **Explanation:** The text grows `''`, `'1'`, `'12'`, `'123'`, `'1234'`, `'12345'`. For `n = 0` the loop never runs, so the starting empty string is returned.
- **Hints:**
  - **Hint 1:** A text accumulator starts as an empty string, not as `0`.
  - **Hint 2:** On each trip, put the counter on the end of the text: `text = text + number`.
  - **Hint 3:** `text = ''`; for `number` from 1 to `n`: `text = text + number`; return `text`.
- **Starter code:**

  ```js
  function numbersInARow(n) {
    // TODO: build the text '123...n' with a loop and return it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Print the Countdown

- **Difficulty:** Beginner
- **Concepts:** counting down, `i--`, `console.log` inside a loop
- **Problem description:** Write `printCountdown` so that it **prints** (it does not return) a rocket countdown: one number per line, from `start` down to 1, and then the line `Liftoff!`. Counting down needs a different header from counting up: the counter starts high, the condition keeps going while the counter is still at least 1, and the update subtracts 1.
- **Input:** `start`, the number to begin counting from.
- **Output:** nothing is returned. The function prints `start`, `start - 1`, ..., `1`, then `Liftoff!`, each on its own line.
- **Constraints:** `0 <= start <= 100`. For `start = 0` only `Liftoff!` is printed.
- **Example:**

  ```text
  Call:    printCountdown(3)
  Printed:
  3
  2
  1
  Liftoff!
  Call:    printCountdown(0)
  Printed:
  Liftoff!
  ```

- **Explanation:** The counter takes the values 3, 2, 1 and each trip prints it. When the counter reaches 0 the check `0 >= 1` fails, the loop ends, and the final `console.log('Liftoff!')` runs once because it sits **after** the loop.
- **Hints:**
  - **Hint 1:** Which value does the counter start at, and in which direction does it move?
  - **Hint 2:** The header is `for (let number = start; number >= 1; number--)`. Why `>= 1` and not `> 1`?
  - **Hint 3:** Loop: `console.log(number)`. After the loop: `console.log('Liftoff!')`.
- **Starter code:**

  ```js
  function printCountdown(start) {
    // TODO: print start, start - 1, ..., 1 (one per line), then Liftoff!
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Count by Steps

- **Difficulty:** Beginner
- **Concepts:** `for` loop, update `i += step`, accumulator
- **Problem description:** Write `sumOfMultiples` so that it adds up the numbers `step`, `2 * step`, `3 * step`, and so on, for as long as they do not go above `limit`. The loop does not need to look at every number. Start the counter at `step` and make the update add `step` instead of 1, so the counter lands only on the multiples.
- **Input:** `step`, the size of each jump; `limit`, the largest value allowed.
- **Output:** the total of the multiples of `step` that are at most `limit`.
- **Constraints:** `1 <= step <= 1000`, `0 <= limit <= 100000`.
- **Example:**

  ```text
  Input:  sumOfMultiples(5, 20)
  Output: 50
  Input:  sumOfMultiples(7, 5)
  Output: 0
  ```

- **Explanation:** For `(5, 20)` the counter takes 5, 10, 15, 20 and the total is 50. For `(7, 5)` the counter starts at 7, which is already above 5, so the body never runs.
- **Hints:**
  - **Hint 1:** Where should the counter start, and by how much should it grow each trip?
  - **Hint 2:** The update `multiple += step` replaces `multiple++`.
  - **Hint 3:** `total = 0`; for `multiple` from `step` while `multiple <= limit`, adding `step` each trip: `total = total + multiple`.
- **Starter code:**

  ```js
  function sumOfMultiples(step, limit) {
    // TODO: add step, 2 * step, 3 * step, ... up to limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Weeks to Reach the Goal

- **Difficulty:** Beginner
- **Concepts:** `while` loop, unknown number of trips
- **Problem description:** You are saving for a bicycle. The jar starts empty, and every week you add the same amount. Write `weeksToReachGoal` so that it returns how many weeks pass until the jar holds **at least** `goal`. You cannot know the number of weeks without trying, so use a `while` loop: keep adding weeks while the jar is below the goal.
- **Input:** `goal`, the price to reach; `savedPerWeek`, the amount added each week.
- **Output:** the number of weeks as a whole number.
- **Constraints:** `0 <= goal <= 100000`, `1 <= savedPerWeek <= 1000`. A goal of 0 needs 0 weeks.
- **Example:**

  ```text
  Input:  weeksToReachGoal(50, 15)
  Output: 4
  Input:  weeksToReachGoal(0, 10)
  Output: 0
  ```

- **Explanation:** After each week the jar holds 15, 30, 45, 60. The jar passes 50 in week 4. With a goal of 0 the jar already holds enough, so the first check fails and no week is needed.
- **Hints:**
  - **Hint 1:** You need two boxes that change: the jar and the number of weeks.
  - **Hint 2:** Keep going **while** the jar is less than the goal. Each trip adds one week's savings and counts one week.
  - **Hint 3:** `jar = 0`, `weeks = 0`; while `jar < goal`: `jar = jar + savedPerWeek`, `weeks = weeks + 1`; return `weeks`.
- **Starter code:**

  ```js
  function weeksToReachGoal(goal, savedPerWeek) {
    // TODO: use a while loop to count the weeks until the jar holds at least goal
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Insert at Least One Coin

- **Difficulty:** Beginner
- **Concepts:** `do...while`, body runs at least once
- **Problem description:** A ticket machine works like this: you must put in **at least one coin**, and then the machine looks at the total. If the total is still below the ticket price, it asks for another coin, and so on. Write `coinsNeeded` so that it returns how many coins are inserted. Because the first coin goes in before any check, this is a natural `do...while`: do the body first, ask the question afterwards. Even a free ticket (price 0) still needs one coin.
- **Input:** `price`, the ticket price; `coinValue`, the value of every coin you insert.
- **Output:** the number of coins inserted.
- **Constraints:** `0 <= price <= 10000`, `1 <= coinValue <= 100`.
- **Example:**

  ```text
  Input:  coinsNeeded(7, 2)
  Output: 4
  Input:  coinsNeeded(0, 5)
  Output: 1
  ```

- **Explanation:** For `(7, 2)` the inserted total becomes 2, 4, 6, 8. After three coins the total (6) is still below 7, so a fourth coin goes in. For a price of 0 the first coin is inserted before the check, so the answer is 1, not 0.
- **Hints:**
  - **Hint 1:** Which comes first in this story: inserting a coin or checking the total?
  - **Hint 2:** The shape is `do { ... } while (condition);`, with a semicolon at the end.
  - **Hint 3:** `inserted = 0`, `coins = 0`; do: add one coin's value and count the coin; while `inserted < price`. Return `coins`.
- **Starter code:**

  ```js
  function coinsNeeded(price, coinValue) {
    // TODO: use a do...while loop; insert a coin first, then check the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Count a Letter

- **Difficulty:** Beginner
- **Concepts:** visiting each character by position, counting with `if`
- **Problem description:** Write `countLetter` so that it returns how many times a single character appears in a piece of text. Visit every position of the text from `0` to `text.length - 1`, read the character with `text[position]`, and add 1 to a counter whenever it equals the letter you are looking for. Capital and small letters are different characters.
- **Input:** `text`, a string; `letter`, a string of exactly one character.
- **Output:** how many characters of `text` are equal to `letter`.
- **Constraints:** `0 <= text.length <= 1000`. Case matters.
- **Example:**

  ```text
  Input:  countLetter('banana', 'a')
  Output: 3
  Input:  countLetter('Banana', 'b')
  Output: 0
  ```

- **Explanation:** In `'banana'` the positions 1, 3 and 5 hold `a`, so the count is 3. In `'Banana'` the first character is a capital `B`, which is not equal to a small `b`, and there is no other `b`.
- **Hints:**
  - **Hint 1:** The counter and the loop counter are two different boxes. Which one starts at 0 and is added to only sometimes?
  - **Hint 2:** The loop runs while `position < text.length`. The `if` inside compares `text[position]` with `letter` using `===`.
  - **Hint 3:** `count = 0`; for each `position` from 0 to `length - 1`: if `text[position] === letter`, `count = count + 1`. Return `count`.
- **Starter code:**

  ```js
  function countLetter(text, letter) {
    // TODO: count how many characters of text are equal to letter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Reverse the Text

- **Difficulty:** Beginner
- **Concepts:** counting down over string positions, building a string
- **Problem description:** Write `reverseText` so that it returns the characters of a string in the opposite order. Walk the positions **backwards**: start at the last position, `text.length - 1`, and count down to 0, adding each character to the end of a new string. Do not use `split`, `reverse` or `join` (they need arrays, which come later).
- **Input:** `text`, a string.
- **Output:** a new string with the same characters in reverse order.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  reverseText('stressed')
  Output: 'desserts'
  Input:  reverseText('')
  Output: ''
  ```

- **Explanation:** Reading `'stressed'` from its last character to its first gives `d`, `e`, `s`, `s`, `e`, `r`, `t`, `s`, which is `'desserts'`. The empty string has no positions, so the loop never runs and the empty string comes back.
- **Hints:**
  - **Hint 1:** What is the position of the last character of a string of length `n`?
  - **Hint 2:** Use `for (let position = text.length - 1; position >= 0; position--)`.
  - **Hint 3:** `reversed = ''`; each trip: `reversed = reversed + text[position]`. Return `reversed`.
- **Starter code:**

  ```js
  function reverseText(text) {
    // TODO: build the reversed text by walking the positions backwards
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Find the First Space

- **Difficulty:** Beginner
- **Concepts:** `break`, "not found" marker, early exit
- **Problem description:** Write `firstSpaceIndex` so that it returns the position of the **first** space character in a string, or `-1` if there is none. Keep a box called `position`, starting at `-1` (meaning "not found yet"). When the loop meets a space, store the position and use `break` to leave the loop at once: there is no reason to look at the rest of the text. Do not use `indexOf`.
- **Input:** `text`, a string.
- **Output:** the position (counting from 0) of the first `' '`, or `-1`.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  firstSpaceIndex('hello world')
  Output: 5
  Input:  firstSpaceIndex('hello')
  Output: -1
  ```

- **Explanation:** In `'hello world'` the characters at positions 0 to 4 are letters, and position 5 is the space, so the loop stores 5 and breaks. `'hello'` has no space, so the loop ends normally and `position` still holds its starting `-1`.
- **Hints:**
  - **Hint 1:** Why is `-1` a good "not found" value? Could a real position ever be `-1`?
  - **Hint 2:** Inside the `if`, do two things: save the position, then leave the loop.
  - **Hint 3:** `position = -1`; for each `index`: if `text[index] === ' '`, `position = index` and `break`. Return `position`.
- **Starter code:**

  ```js
  function firstSpaceIndex(text) {
    // TODO: return the position of the first space, or -1; use break
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Skip the Threes

- **Difficulty:** Beginner
- **Concepts:** `continue`, `%`, accumulator
- **Problem description:** Write `sumSkippingThrees` so that it adds up the whole numbers from 1 to `n`, but **ignores every multiple of 3**. Use `continue`: when the current number is a multiple of 3 (the remainder after dividing by 3 is 0), abandon this trip and go straight to the next number, without adding anything.
- **Input:** `n`, a whole number.
- **Output:** the sum of the numbers from 1 to `n` that are not multiples of 3.
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  sumSkippingThrees(10)
  Output: 37
  Input:  sumSkippingThrees(2)
  Output: 3
  ```

- **Explanation:** The numbers 1 to 10 add up to 55. The multiples of 3 are 3, 6 and 9, which add up to 18. So the answer is `55 - 18 = 37`: the loop adds 1, 2, 4, 5, 7, 8 and 10.
- **Hints:**
  - **Hint 1:** How do you test "is a multiple of 3" with `%`?
  - **Hint 2:** Put the test at the top of the loop body, so the rest of the body is skipped when it is true.
  - **Hint 3:** for `number` from 1 to `n`: if `number % 3 === 0`, `continue`; otherwise `total = total + number`.
- **Starter code:**

  ```js
  function sumSkippingThrees(n) {
    // TODO: add 1..n but skip multiples of 3 (use continue)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Factorial

- **Difficulty:** Beginner
- **Concepts:** product accumulator, starting value 1
- **Problem description:** The **factorial** of a number `n` is `1 * 2 * 3 * ... * n`. For example, the factorial of 4 is `1 * 2 * 3 * 4 = 24`. It tells you how many different orders you can put `n` things in. Write `factorialOf` with a loop and a product accumulator. A product must start at `1`, not `0`, because anything times 0 is 0. The factorial of 0 is defined to be 1.
- **Input:** `n`, a whole number.
- **Output:** the factorial of `n`.
- **Constraints:** `0 <= n <= 15` (the answer then stays a whole number that a computer stores exactly).
- **Example:**

  ```text
  Input:  factorialOf(5)
  Output: 120
  Input:  factorialOf(0)
  Output: 1
  ```

- **Explanation:** For 5 the loop multiplies `1 * 1 = 1`, `1 * 2 = 2`, `2 * 3 = 6`, `6 * 4 = 24`, `24 * 5 = 120`. For 0 the loop never runs and the starting value 1 comes back, which matches the definition.
- **Hints:**
  - **Hint 1:** What starting value leaves a product unchanged when you multiply by it?
  - **Hint 2:** The loop is the same shape as a sum; the accumulator update uses `*` instead of `+`.
  - **Hint 3:** `product = 1`; for `factor` from 1 to `n`: `product = product * factor`; return `product`.
- **Starter code:**

  ```js
  function factorialOf(n) {
    // TODO: multiply 1 * 2 * ... * n with a loop and return the product
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Sum Between Two Numbers

- **Difficulty:** Beginner
- **Concepts:** inclusive bounds, loop that runs zero times, negative numbers
- **Problem description:** Write `sumBetween` so that it adds up every whole number from `first` up to and including `last`. If `first` is larger than `last` there are no numbers in the range, so the answer is 0. Negative numbers are allowed. Think about what your loop does when the very first check fails: that is the empty range.
- **Input:** `first` and `last`, whole numbers.
- **Output:** the sum of all whole numbers `n` with `first <= n <= last`, or 0 if there are none.
- **Constraints:** `-1000 <= first, last <= 1000`.
- **Example:**

  ```text
  Input:  sumBetween(3, 6)
  Output: 18
  Input:  sumBetween(6, 3)
  Output: 0
  Input:  sumBetween(-2, 2)
  Output: 0
  ```

- **Explanation:** `3 + 4 + 5 + 6 = 18`. For `(6, 3)` the first check `6 <= 3` is false, so the body never runs and the total stays 0. For `(-2, 2)` the numbers `-2, -1, 0, 1, 2` cancel out to 0.
- **Hints:**
  - **Hint 1:** Where does the counter start, and what is the largest value it may take?
  - **Hint 2:** You do not need an `if` for the empty range. Think about what the first check does.
  - **Hint 3:** `total = 0`; for `number` from `first` while `number <= last`: `total = total + number`.
- **Starter code:**

  ```js
  function sumBetween(first, last) {
    // TODO: add every whole number from first to last (inclusive)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: How Many Times Does It Run

- **Difficulty:** Beginner
- **Concepts:** predicting the number of trips, `<` versus `<=`, steps
- **Problem description:** Here is a loop header, with a body that we do not care about:

  ```text
  for (let i = start; i < end; i += step) {
    // body
  }
  ```

  Write `countBodyRuns` so that it returns **how many times the body runs** for the given `start`, `end` and `step`. First work out a few cases **by hand** (list the values of `i`), then write the function. Remember that `i < end` leaves `end` itself out.
- **Input:** `start`, `end` and `step`, whole numbers.
- **Output:** the number of trips.
- **Constraints:** `0 <= start <= 1000`, `0 <= end <= 1000`, `1 <= step <= 100`.
- **Example:**

  ```text
  Input:  countBodyRuns(2, 11, 3)
  Output: 3
  Input:  countBodyRuns(5, 5, 1)
  Output: 0
  Input:  countBodyRuns(0, 10, 3)
  Output: 4
  ```

- **Explanation:** For `(2, 11, 3)` the counter takes 2, 5, 8. The next value, 11, is not below 11, so there are 3 trips. For `(0, 10, 3)` it takes 0, 3, 6, 9: four trips, because 0 counts as a trip. For `(5, 5, 1)` the first check `5 < 5` fails.
- **Hints:**
  - **Hint 1:** Write out the values of `i` on paper for the first example, and count them.
  - **Hint 2:** You can run the same loop and count the trips with a counter box.
  - **Hint 3:** `trips = 0`; run `for (let i = start; i < end; i += step)`; inside the body add 1 to `trips`; return `trips`.
- **Starter code:**

  ```js
  function countBodyRuns(start, end, step) {
    // TODO: return how many times the body of the loop above would run
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Power by Repeating

- **Difficulty:** Beginner
- **Concepts:** repeating an action a number of times, product accumulator
- **Problem description:** Write `raiseToPower` so that it returns `base` multiplied by itself `exponent` times, without using `**` or `Math.pow`. For example `2` to the power `5` is `2 * 2 * 2 * 2 * 2 = 32`. This is a loop whose counter only decides **how many times** to repeat: the counter itself is not used inside the body. Any number to the power 0 is 1.
- **Input:** `base`, a whole number; `exponent`, how many times to multiply.
- **Output:** `base` to the power `exponent`.
- **Constraints:** `-10 <= base <= 10`, `0 <= exponent <= 15`.
- **Example:**

  ```text
  Input:  raiseToPower(2, 10)
  Output: 1024
  Input:  raiseToPower(5, 0)
  Output: 1
  ```

- **Explanation:** For `(2, 10)` ten multiplications by 2 give 1024. For an exponent of 0 the loop never runs, and the starting value 1 is the correct answer.
- **Hints:**
  - **Hint 1:** Which value should the product start at so that "no multiplications yet" is correct?
  - **Hint 2:** The loop must run exactly `exponent` times. Which header gives that, starting from 1?
  - **Hint 3:** `result = 1`; repeat `exponent` times: `result = result * base`; return `result`.
- **Starter code:**

  ```js
  function raiseToPower(base, exponent) {
    // TODO: multiply base by itself exponent times (no ** operator)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Fix the Extra Character

- **Difficulty:** Beginner
- **Concepts:** off-by-one error, string positions, `undefined`
- **Problem description:** A student wrote `copyText` to return an exact copy of a string by joining its characters one at a time. It looks right, but `copyText('abc')` returns `'abcundefined'`. The starter code below is the student's version. It is safe to run. Find the bug and fix it, so the function returns exactly the same text it was given.
- **Input:** `text`, a string.
- **Output:** a string equal to `text`.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  copyText('abc')
  Output: 'abc'
  Input:  copyText('')
  Output: ''
  Input:  copyText('x')
  Output: 'x'
  ```

- **Explanation:** The buggy loop also visits the position equal to the length, one step past the last character. `text[3]` for a 3-letter text is `undefined`, and joining `undefined` onto a string writes the word `undefined`. For the empty string the buggy loop visits position 0, which does not exist either, so it returns `'undefined'`.
- **Hints:**
  - **Hint 1:** What does `'abc'[3]` give? How many valid positions does `'abc'` have?
  - **Hint 2:** The valid positions are `0` up to `length - 1`.
  - **Hint 3:** Look closely at the comparison in the loop condition. One character is wrong.
- **Starter code:**

  ```js
  function copyText(text) {
    // TODO: fix the loop condition so that no extra character is added
    let copy = '';
    for (let index = 0; index <= text.length; index++) {
      copy = copy + text[index];
    }
    return copy;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Fix the Endless Loop

- **Difficulty:** Beginner
- **Concepts:** endless loop, the missing update in a `while`
- **Problem description:** `sumDownFrom(n)` should add `n + (n - 1) + ... + 1` using a `while` loop. A student wrote this version:

  ```text
  function sumDownFrom(n) {
    let total = 0;
    let current = n;
    while (current >= 1) {
      total = total + current;
    }
    return total;
  }
  ```

  **Do not run it.** It never finishes: nothing in the body changes `current`, so the condition `current >= 1` stays true for ever. (If you do run it by accident, press Ctrl+C.) Write a corrected version in the starter function. The starter code below is safe to run.
- **Input:** `n`, a whole number.
- **Output:** the sum `n + (n - 1) + ... + 1`, or 0 when `n` is 0.
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  sumDownFrom(4)
  Output: 10
  Input:  sumDownFrom(0)
  Output: 0
  ```

- **Explanation:** For 4 the loop adds 4, 3, 2 and 1, giving 10. For 0 the first check `0 >= 1` fails and the body never runs. The loop must move `current` toward the end on every trip: here, down by 1.
- **Hints:**
  - **Hint 1:** Which box does the loop condition look at? Which line changes that box?
  - **Hint 2:** The loop counts down, so each trip should make `current` smaller.
  - **Hint 3:** Add the line `current = current - 1;` after the line that adds `current` to `total`.
- **Starter code:**

  ```js
  function sumDownFrom(n) {
    // TODO: write the while loop again, this time with the line that makes it finish
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Fix the Reset

- **Difficulty:** Beginner
- **Concepts:** accumulator declared inside the loop, `ReferenceError`
- **Problem description:** `countDivisors(n)` should count how many whole numbers from 1 to `n` divide `n` evenly (leave remainder 0). A student wrote this version, and calling it stops with an error:

  ```text
  function countDivisors(n) {
    for (let candidate = 1; candidate <= n; candidate++) {
      let count = 0;
      if (n % candidate === 0) {
        count = count + 1;
      }
    }
    return count;
  }
  ```

  ```text
  ReferenceError: count is not defined
  ```

  The box `count` is created between the curly braces of the loop, so it is created fresh, with 0, on **every** trip, and it vanishes at the closing brace. The `return` line cannot see it. Write a working version.
- **Input:** `n`, a whole number.
- **Output:** the number of divisors of `n`.
- **Constraints:** `1 <= n <= 10000`.
- **Example:**

  ```text
  Input:  countDivisors(12)
  Output: 6
  Input:  countDivisors(7)
  Output: 2
  ```

- **Explanation:** The divisors of 12 are 1, 2, 3, 4, 6 and 12, which is 6 of them. The divisors of 7 are 1 and 7.
- **Hints:**
  - **Hint 1:** Where must a box live if it has to remember something across all the trips and still exist after the loop?
  - **Hint 2:** Move `let count = 0;` to a different line.
  - **Hint 3:** Declare `count = 0` on the line **before** the `for`. Inside the loop only add 1 when `n % candidate === 0`.
- **Starter code:**

  ```js
  function countDivisors(n) {
    // TODO: count the numbers from 1 to n that divide n; declare the counter before the loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Count the Vowels

- **Difficulty:** Beginner
- **Concepts:** loop plus `if`, `||`, `toLowerCase`
- **Problem description:** Write `countVowels` so that it returns how many characters of the text are vowels: `a`, `e`, `i`, `o` or `u`, in capital or small letters. Visit every position, change the character to lower case with `toLowerCase()` so that you only compare with five small letters, and add 1 to the counter when the character is any one of the five (join the five comparisons with `||`).
- **Input:** `text`, a string.
- **Output:** the number of vowels in `text`.
- **Constraints:** `0 <= text.length <= 1000`. Only `a, e, i, o, u` count as vowels (not `y`).
- **Example:**

  ```text
  Input:  countVowels('Education')
  Output: 5
  Input:  countVowels('rhythm')
  Output: 0
  ```

- **Explanation:** In `'Education'` the vowels are `E`, `u`, `a`, `i`, `o`: five of them. The capital `E` counts because it becomes `e` after `toLowerCase()`. `'rhythm'` has no `a`, `e`, `i`, `o` or `u`.
- **Hints:**
  - **Hint 1:** Reading a character is `text[position]`; making it lower case is `.toLowerCase()` on that character.
  - **Hint 2:** Store the lower-case character in a `const` inside the loop, then use it in the condition.
  - **Hint 3:** `if (letter === 'a' || letter === 'e' || ...)`, then `count = count + 1`.
- **Starter code:**

  ```js
  function countVowels(text) {
    // TODO: count the vowels a, e, i, o, u (any case) with a loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Add the Digits

- **Difficulty:** Beginner
- **Concepts:** `while` loop, `% 10`, `Math.floor`
- **Problem description:** Write `sumOfDigits` so that it adds up the digits of a whole number: for `493` that is `4 + 9 + 3 = 16`. Do it with arithmetic, not by turning the number into a string. The remainder `n % 10` is the **last** digit. `Math.floor(n / 10)` removes the last digit. So repeat: take the last digit, add it, remove it, and stop when nothing is left.
- **Input:** `n`, a non-negative whole number.
- **Output:** the sum of the digits of `n`.
- **Constraints:** `0 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  sumOfDigits(493)
  Output: 16
  Input:  sumOfDigits(0)
  Output: 0
  ```

- **Explanation:** `493 % 10` is 3 and removing it leaves 49. `49 % 10` is 9 and leaves 4. `4 % 10` is 4 and leaves 0. The digits 3, 9 and 4 add up to 16. For 0 the loop does not run and the answer is 0.
- **Hints:**
  - **Hint 1:** You do not know how many digits there are in advance. Which kind of loop fits?
  - **Hint 2:** The loop continues while some part of the number is left: `remaining > 0`.
  - **Hint 3:** each trip: `total = total + remaining % 10`; then `remaining = Math.floor(remaining / 10)`.
- **Starter code:**

  ```js
  function sumOfDigits(n) {
    // TODO: add the digits of n using % 10 and Math.floor(... / 10) in a while loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Every Other Character

- **Difficulty:** Beginner
- **Concepts:** stepping through a string by 2, `position += 2`
- **Problem description:** Write `everyOtherCharacter` so that it returns the characters at positions 0, 2, 4, and so on, joined into one string. A loop over the positions does not have to move by 1. If the update is `position += 2`, the counter visits only every second position, so the characters in between are never read.
- **Input:** `text`, a string.
- **Output:** a string made of the characters at the even positions (0, 2, 4, ...).
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  everyOtherCharacter('abcdef')
  Output: 'ace'
  Input:  everyOtherCharacter('abcde')
  Output: 'ace'
  ```

- **Explanation:** In `'abcdef'` the positions 0, 2 and 4 hold `a`, `c` and `e`. Position 6 is past the end, so the loop stops. In `'abcde'` the positions 0, 2 and 4 are the same letters, and position 6 is again past the end.
- **Hints:**
  - **Hint 1:** Where does the counter start, and by how much does it move each trip?
  - **Hint 2:** The condition is still `position < text.length`.
  - **Hint 3:** `result = ''`; `for (let position = 0; position < text.length; position += 2)`: `result = result + text[position]`.
- **Starter code:**

  ```js
  function everyOtherCharacter(text) {
    // TODO: join the characters at positions 0, 2, 4, ... into one string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Fizz Buzz Text

- **Difficulty:** Basic
- **Concepts:** `if / else if` chain inside a loop, building text with separators
- **Problem description:** Write `fizzBuzzText` so that it returns one string describing the numbers from 1 to `n`, separated by single spaces. Each number is replaced by a word: `Fizz` if it is a multiple of 3, `Buzz` if it is a multiple of 5, `FizzBuzz` if it is a multiple of both, and otherwise the number itself. There must be no space at the start or at the end. Two things need care: which check comes **first**, and how to add a space only **between** items.
- **Input:** `n`, a whole number.
- **Output:** the string of words and numbers; the empty string when `n` is 0.
- **Constraints:** `0 <= n <= 100`.
- **Example:**

  ```text
  Input:  fizzBuzzText(5)
  Output: '1 2 Fizz 4 Buzz'
  Input:  fizzBuzzText(0)
  Output: ''
  ```

- **Explanation:** The numbers 1 and 2 stay as they are, 3 becomes `Fizz`, 4 stays, and 5 becomes `Buzz`. The items are joined with single spaces. For 0 there are no items, so the text is empty.
- **Hints:**
  - **Hint 1:** The number 15 is a multiple of both 3 and 5. If you test "multiple of 3" first, what would you write for 15?
  - **Hint 2:** Decide the word for the current number first, in a box called `item`. Then add `item` to the text.
  - **Hint 3:** Before adding an item, if `text` is not the empty string yet, add a single space to it first.
- **Starter code:**

  ```js
  function fizzBuzzText(n) {
    // TODO: build the text for 1..n, with a space between items and none at the ends
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Count the Leap Years

- **Difficulty:** Basic
- **Concepts:** a loop around a condition from an earlier lesson, `&&`, `||`
- **Problem description:** Write `countLeapYears` so that it returns how many leap years there are from `firstYear` to `lastYear`, both included. A year is a leap year if it is divisible by 4, **except** that years divisible by 100 are not leap years, **unless** they are also divisible by 400. (This is the rule from the conditionals lesson; here it sits inside a loop.) If `firstYear` is larger than `lastYear`, the range is empty and the answer is 0.
- **Input:** `firstYear` and `lastYear`, whole numbers.
- **Output:** the number of leap years in the range.
- **Constraints:** `1 <= firstYear, lastYear <= 3000`.
- **Example:**

  ```text
  Input:  countLeapYears(2000, 2024)
  Output: 7
  Input:  countLeapYears(1896, 1904)
  Output: 2
  ```

- **Explanation:** From 2000 to 2024 the leap years are 2000, 2004, 2008, 2012, 2016, 2020 and 2024, which is 7 (2000 counts because it is divisible by 400). From 1896 to 1904 the leap years are 1896 and 1904; 1900 is divisible by 100 but not by 400, so it is not a leap year.
- **Hints:**
  - **Hint 1:** First write the leap-year test as one condition, then put it inside the loop.
  - **Hint 2:** `(year % 4 === 0 && year % 100 !== 0) || year % 400 === 0`.
  - **Hint 3:** `count = 0`; for `year` from `firstYear` to `lastYear`: if the condition is true, add 1. Return `count`.
- **Starter code:**

  ```js
  function countLeapYears(firstYear, lastYear) {
    // TODO: count the leap years from firstYear to lastYear (inclusive)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Threes and Fives

- **Difficulty:** Basic
- **Concepts:** `||` in a loop condition, exclusive upper bound
- **Problem description:** The numbers below 10 that are multiples of 3 or 5 are 3, 5, 6 and 9, and their sum is 23. Write `sumOfThreesAndFives` so that it returns the sum of all positive whole numbers **below** `limit` (not including `limit` itself) that are multiples of 3 or multiples of 5. A number such as 15, which is a multiple of both, must be added only **once**.
- **Input:** `limit`, a whole number.
- **Output:** the sum of those numbers.
- **Constraints:** `0 <= limit <= 100000`.
- **Example:**

  ```text
  Input:  sumOfThreesAndFives(10)
  Output: 23
  Input:  sumOfThreesAndFives(3)
  Output: 0
  ```

- **Explanation:** Below 10 the qualifying numbers are 3, 5, 6 and 9, and `3 + 5 + 6 + 9 = 23`. Below 3 there is no multiple of 3 or 5 (starting from 1), so the sum is 0.
- **Hints:**
  - **Hint 1:** Should the loop use `<` or `<=` against `limit`? Read "below" again.
  - **Hint 2:** One `if` with `||` between the two tests adds each number at most once, even when both tests are true.
  - **Hint 3:** for `number` from 1 while `number < limit`: if `number % 3 === 0 || number % 5 === 0`, add it to `total`.
- **Starter code:**

  ```js
  function sumOfThreesAndFives(limit) {
    // TODO: add the multiples of 3 or 5 that are below limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Does It Contain a Digit

- **Difficulty:** Basic
- **Concepts:** search with early `return true`, comparing single characters
- **Problem description:** Write `containsDigit` so that it returns `true` if at least one character of the text is a digit (`'0'` to `'9'`), and `false` otherwise. This is an **"any"** search: the moment you find one digit you know the answer is `true`, so `return true` straight from inside the loop. Only if the loop finishes without finding one do you return `false`. A single character is a digit when `character >= '0' && character <= '9'`, because characters compare in dictionary order.
- **Input:** `text`, a string.
- **Output:** a boolean.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  containsDigit('room 12')
  Output: true
  Input:  containsDigit('hello')
  Output: false
  ```

- **Explanation:** In `'room 12'` the first digit is found at position 5 and the function returns at once. `'hello'` has no digit, so the loop ends and `false` is returned after it.
- **Hints:**
  - **Hint 1:** Where should `return false` go: inside the loop or after it? Think about when you can be sure there is no digit.
  - **Hint 2:** Store `text[position]` in a `const character`, and test it against `'0'` and `'9'`.
  - **Hint 3:** for each position: if `character >= '0' && character <= '9'`, `return true`. After the loop: `return false`.
- **Starter code:**

  ```js
  function containsDigit(text) {
    // TODO: return true as soon as a digit is found, false if the loop ends
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Doubling Until Full

- **Difficulty:** Basic
- **Concepts:** `while` loop, a quantity that changes by multiplying
- **Problem description:** A pond starts with 1 lily pad, and the number of pads **doubles** every hour. Write `hoursUntilFull` so that it returns how many hours pass until there are **at least** `capacity` pads. Use a `while` loop: while the pond is not yet full, let one hour pass (double the pads, count the hour). The update here is multiplication, not addition.
- **Input:** `capacity`, the number of pads that fills the pond.
- **Output:** the number of hours.
- **Constraints:** `1 <= capacity <= 1000000000`. A capacity of 1 is already reached at the start, so the answer is 0.
- **Example:**

  ```text
  Input:  hoursUntilFull(8)
  Output: 3
  Input:  hoursUntilFull(1)
  Output: 0
  ```

- **Explanation:** The pads grow 1, 2, 4, 8 and reach 8 after 3 hours. For a capacity of 1 the pond holds 1 pad at the start, so no hour has to pass.
- **Hints:**
  - **Hint 1:** What two boxes change as the hours pass?
  - **Hint 2:** The loop continues while `pads < capacity`. The update is `pads = pads * 2`.
  - **Hint 3:** `pads = 1`, `hours = 0`; while `pads < capacity`: double `pads`, add 1 to `hours`; return `hours`.
- **Starter code:**

  ```js
  function hoursUntilFull(capacity) {
    // TODO: count the hours until the doubling pads reach capacity
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Fewest Coins

- **Difficulty:** Basic
- **Concepts:** several `while` loops one after another, taking the biggest coin first
- **Problem description:** A cashier has coins worth 25, 10, 5 and 1 cents and wants to pay out `amount` cents using as few coins as possible. For these four coin values the best method is to take the biggest coin that still fits, again and again, and only then move to the next size. Write `fewestCoins` using **four `while` loops, one after another** (not inside each other): the first takes 25-cent coins while the remaining amount is at least 25, the second takes 10-cent coins, and so on. Return how many coins were taken in total.
- **Input:** `amount`, a number of cents.
- **Output:** the smallest number of coins that add up to `amount`.
- **Constraints:** `0 <= amount <= 100000`.
- **Example:**

  ```text
  Input:  fewestCoins(68)
  Output: 7
  Input:  fewestCoins(0)
  Output: 0
  ```

- **Explanation:** For 68: two 25s (50, leaving 18), one 10 (leaving 8), one 5 (leaving 3), three 1s. That is `2 + 1 + 1 + 3 = 7` coins. For 0 nothing is paid out.
- **Hints:**
  - **Hint 1:** Keep a box `left` for the amount still to pay out, and a box `coins` for the coins taken.
  - **Hint 2:** Each `while` loop takes one coin size: `left = left - 25`, `coins = coins + 1`, while `left >= 25`.
  - **Hint 3:** Run the loops in the order 25, 10, 5, 1. After the loop for 1, `left` is 0.
- **Starter code:**

  ```js
  function fewestCoins(amount) {
    // TODO: take 25s, then 10s, then 5s, then 1s, counting the coins
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Last Index of a Letter

- **Difficulty:** Basic
- **Concepts:** counting down over string positions, early `return`
- **Problem description:** Write `lastIndexOfLetter` so that it returns the position of the **last** occurrence of a character in a string, or `-1` if the character does not occur. Walking the text from the **end** toward the start is the clever choice: the first match you meet is the last one in the text, so you can return it immediately and skip the rest. Do not use `lastIndexOf`.
- **Input:** `text`, a string; `letter`, a string of exactly one character.
- **Output:** the position (counting from 0) of the last `letter` in `text`, or `-1`.
- **Constraints:** `0 <= text.length <= 1000`. Case matters.
- **Example:**

  ```text
  Input:  lastIndexOfLetter('banana', 'a')
  Output: 5
  Input:  lastIndexOfLetter('banana', 'z')
  Output: -1
  ```

- **Explanation:** In `'banana'` the letter `a` is at positions 1, 3 and 5. Starting from position 5 the very first character looked at already matches, so 5 is returned. The letter `z` is never found, so the loop ends and `-1` is returned after it.
- **Hints:**
  - **Hint 1:** At which position should the loop start, and in which direction should it move?
  - **Hint 2:** Header: `for (let position = text.length - 1; position >= 0; position--)`.
  - **Hint 3:** If `text[position] === letter`, return `position` at once. After the loop, return `-1`.
- **Starter code:**

  ```js
  function lastIndexOfLetter(text, letter) {
    // TODO: scan from the end and return the first position that matches
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Rewrite as a For Loop

- **Difficulty:** Basic
- **Concepts:** init, condition and update in a `for` header, `while` versus `do...while`
- **Problem description:** Here is a working function written with a `while` loop. It adds up the odd numbers from 1 up to `limit`:

  ```text
  function sumOfOddsUpTo(limit) {
    let total = 0;
    let number = 1;
    while (number <= limit) {
      total = total + number;
      number = number + 2;
    }
    return total;
  }
  ```

  Write the same function with a **`for` loop**: the starting value, the condition and the update all move into the loop header, and the body keeps only the work. It must give exactly the same answers. In the solution you will also see why changing it to a `do...while` would **not** be a safe rewrite.
- **Input:** `limit`, a whole number.
- **Output:** the sum of the odd numbers from 1 to `limit` (0 when `limit` is 0).
- **Constraints:** `0 <= limit <= 10000`.
- **Example:**

  ```text
  Input:  sumOfOddsUpTo(9)
  Output: 25
  Input:  sumOfOddsUpTo(0)
  Output: 0
  ```

- **Explanation:** The odd numbers up to 9 are 1, 3, 5, 7 and 9, which add up to 25. For a limit of 0 the first check `1 <= 0` fails, so nothing is added.
- **Hints:**
  - **Hint 1:** Which line of the `while` version is the init, which is the condition, and which is the update?
  - **Hint 2:** The init becomes `let number = 1` and the update becomes `number += 2`, both inside the `for` parentheses.
  - **Hint 3:** `for (let number = 1; number <= limit; number += 2) { total = total + number; }`, with `total` declared before it.
- **Starter code:**

  ```js
  function sumOfOddsUpTo(limit) {
    // TODO: the same job as the while version, written as a for loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Common Prefix Length

- **Difficulty:** Basic
- **Concepts:** one position used on two strings, `break` on a mismatch, stopping at the shorter string
- **Problem description:** Two words can start with the same letters, like `flower` and `flow`. Write `commonPrefixLength` so that it returns how many characters at the **start** of both strings are the same. Compare the characters at the same position in both strings, from position 0 onward, and stop at the first position where they differ or where the shorter string ends. Be careful not to read past the end of either string.
- **Input:** `first` and `second`, two strings.
- **Output:** the length of the longest prefix (start) that both strings share.
- **Constraints:** `0 <= first.length, second.length <= 1000`.
- **Example:**

  ```text
  Input:  commonPrefixLength('flower', 'flow')
  Output: 4
  Input:  commonPrefixLength('abc', 'xyz')
  Output: 0
  ```

- **Explanation:** `flower` and `flow` agree at positions 0, 1, 2 and 3, and `flow` has no position 4, so the answer is 4. `abc` and `xyz` differ at position 0, so the loop stops at once and the answer is 0.
- **Hints:**
  - **Hint 1:** How many positions can you possibly compare? Which of the two lengths limits that?
  - **Hint 2:** Loop up to the shorter length. When the two characters differ, `break`.
  - **Hint 3:** `length = 0`; for each `position` below the shorter length: if the characters differ, `break`; otherwise `length = length + 1`.
- **Starter code:**

  ```js
  function commonPrefixLength(first, second) {
    // TODO: count the leading characters that both strings share
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: All the Same

- **Difficulty:** Basic
- **Concepts:** "all" check, early `return false`
- **Problem description:** Write `allCharactersSame` so that it returns `true` when every character of the text is equal to the first one (like `'aaaa'`), and `false` as soon as one character differs. This is the **"all"** version of a search: one counter-example is enough to answer `false`, so return it from inside the loop. Only if the loop finishes without finding a difference is the answer `true`. A string with zero or one character has nothing different, so it is `true`.
- **Input:** `text`, a string.
- **Output:** a boolean.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  allCharactersSame('aaaa')
  Output: true
  Input:  allCharactersSame('aaba')
  Output: false
  ```

- **Explanation:** In `'aaba'` the character at position 2 is `b`, which is not the first character `a`, so the function returns `false` right there. In `'aaaa'` no position differs from the first one, so the loop ends and `true` is returned.
- **Hints:**
  - **Hint 1:** Which position do you compare everything to?
  - **Hint 2:** The loop can start at position 1, since position 0 is the one being compared against.
  - **Hint 3:** for `position` from 1: if `text[position] !== text[0]`, `return false`. After the loop: `return true`.
- **Starter code:**

  ```js
  function allCharactersSame(text) {
    // TODO: return false at the first different character, true if none is found
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Palindrome Check

- **Difficulty:** Intermediate
- **Concepts:** two positions moving toward each other, `while`, early `return false`
- **Problem description:** A **palindrome** reads the same forwards and backwards, like `racecar`. Write `isPalindromeText` so that it returns `true` for a palindrome and `false` otherwise, comparing characters exactly (capital letters and spaces count as they are). Do **not** build a reversed copy. Use two positions: `left` starts at the first character and `right` at the last. If the two characters differ, the answer is `false` at once. If they match, move `left` one step right and `right` one step left, and repeat while `left < right`.
- **Input:** `text`, a string.
- **Output:** a boolean.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  isPalindromeText('racecar')
  Output: true
  Input:  isPalindromeText('abca')
  Output: false
  Input:  isPalindromeText('')
  Output: true
  ```

- **Explanation:** For `'racecar'` the pairs (first, last) are `r r`, `a a`, `c c`, and the middle `e` has nothing to be compared with, so all pairs match. In `'abca'` the pair `a a` matches but the next pair `b c` does not. An empty string has no pair that could differ, so it counts as a palindrome.
- **Hints:**
  - **Hint 1:** Which two characters must be equal first? Which two next?
  - **Hint 2:** Two boxes change on every trip: `left` goes up by 1 and `right` goes down by 1. When should the loop stop?
  - **Hint 3:** `left = 0`, `right = length - 1`; while `left < right`: if `text[left] !== text[right]`, return `false`; then move both. After the loop, return `true`.
- **Starter code:**

  ```js
  function isPalindromeText(text) {
    // TODO: compare text[left] and text[right], moving the two positions toward each other
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Smallest Count to Exceed

- **Difficulty:** Intermediate
- **Concepts:** a counter needed after the loop, `while`, two boxes changing together
- **Problem description:** Add the numbers 1, then 2, then 3, and so on. Write `smallestCountToExceed` so that it returns **how many numbers** have to be added before the running total becomes **strictly greater** than `limit`. The answer is the loop **counter**, not the total, so the counter must be declared **before** the loop: a box created in a `for` header disappears when the loop ends. A `while` loop with two boxes, `total` and `count`, is the natural fit.
- **Input:** `limit`, a whole number.
- **Output:** the smallest `n` such that `1 + 2 + ... + n > limit`.
- **Constraints:** `0 <= limit <= 1000000000`.
- **Example:**

  ```text
  Input:  smallestCountToExceed(10)
  Output: 5
  Input:  smallestCountToExceed(0)
  Output: 1
  ```

- **Explanation:** The totals are 1, 3, 6, 10, 15. The total 10 is **not** greater than 10, but 15 is, and it took 5 numbers. For a limit of 0, a single number (1) already makes the total 1, which is greater than 0.
- **Hints:**
  - **Hint 1:** Which two boxes does the loop need, and where must they be declared?
  - **Hint 2:** The loop continues **while the total is not yet above the limit**. Which comparison says that?
  - **Hint 3:** `total = 0`, `count = 0`; while `total <= limit`: `count = count + 1`, `total = total + count`; return `count`.
- **Starter code:**

  ```js
  function smallestCountToExceed(limit) {
    // TODO: add 1, 2, 3, ... until the total is greater than limit; return how many numbers were added
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Give Up After Max Tries

- **Difficulty:** Intermediate
- **Concepts:** a guard in the loop condition, `&&`, returning a "gave up" value
- **Problem description:** Take a positive whole number. If it is even, halve it; if it is odd, multiply it by 3 and add 1. Repeat. Nobody has ever found a start that does not eventually reach 1 (and nobody has proved that none exists), but some starts take many steps. Write `stepsToReachOne` so that it counts the steps needed to reach 1, **but gives up** and returns `-1` if more than `maxSteps` steps would be needed. The loop condition has two parts joined with `&&`: "not at 1 yet **and** still within the allowed steps". A guard like this is how real programs make sure a loop cannot run for ever.
- **Input:** `start`, the starting number; `maxSteps`, the largest number of steps allowed.
- **Output:** the number of steps to reach 1, or `-1` if 1 is not reached within `maxSteps` steps.
- **Constraints:** `1 <= start <= 1000000`, `0 <= maxSteps <= 1000`.
- **Example:**

  ```text
  Input:  stepsToReachOne(6, 100)
  Output: 8
  Input:  stepsToReachOne(27, 50)
  Output: -1
  ```

- **Explanation:** From 6 the numbers are 6, 3, 10, 5, 16, 8, 4, 2, 1: eight steps. The start 27 needs 111 steps, which is more than 50, so the function gives up with `-1`. Reaching 1 on **exactly** the last allowed step still counts as success: `stepsToReachOne(6, 8)` is 8.
- **Hints:**
  - **Hint 1:** What are the two reasons the loop should stop?
  - **Hint 2:** After the loop you must work out which reason ended it. Is the value 1?
  - **Hint 3:** `while (value !== 1 && steps < maxSteps)`: halve or `3 * value + 1`, add 1 to `steps`. Afterwards return `steps` if `value === 1`, otherwise `-1`.
- **Starter code:**

  ```js
  function stepsToReachOne(start, maxSteps) {
    // TODO: halve if even, 3n + 1 if odd; give up with -1 after maxSteps steps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Smallest Factor

- **Difficulty:** Intermediate
- **Concepts:** search with early exit, `%`, first optimization (stopping early)
- **Problem description:** Write `smallestFactor` so that it returns the smallest whole number greater than 1 that divides `n` evenly. For a number that has no such smaller divisor (a prime number, like 13) the answer is `n` itself. Try the candidates 2, 3, 4, ... in order and return the first one that divides `n`. The solution then shows how to stop long before reaching `n`.
- **Input:** `n`, a whole number.
- **Output:** the smallest divisor of `n` that is greater than 1.
- **Constraints:** `2 <= n <= 1000000`.
- **Example:**

  ```text
  Input:  smallestFactor(15)
  Output: 3
  Input:  smallestFactor(13)
  Output: 13
  ```

- **Explanation:** For 15, the candidate 2 leaves remainder 1, and the candidate 3 leaves remainder 0, so 3 is returned at once. For 13, no candidate from 2 to 12 divides it, so the answer is 13.
- **Hints:**
  - **Hint 1:** Which candidate should be tried first, and what makes a candidate a divisor?
  - **Hint 2:** The first candidate that divides `n` is automatically the smallest, so you can `return` it straight away.
  - **Hint 3:** for `candidate` from 2 while `candidate < n`: if `n % candidate === 0`, return `candidate`. After the loop, return `n`.
- **Starter code:**

  ```js
  function smallestFactor(n) {
    // TODO: return the first candidate from 2 upward that divides n, or n itself
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Longest Run

- **Difficulty:** Intermediate
- **Concepts:** comparing with the previous character, current and best values
- **Problem description:** A **run** is a block of identical characters next to each other. In `'aabbbcc'` the runs are `aa`, `bbb` and `cc`. Write `longestRun` so that it returns the length of the longest run. Walk through the text with two boxes: `current`, the length of the run that ends at the current position, and `best`, the longest run seen so far. If a character equals the one before it, the run grows; otherwise a new run of length 1 starts. Update `best` whenever `current` beats it.
- **Input:** `text`, a string.
- **Output:** the length of the longest run (0 for the empty string).
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  longestRun('aabbbcc')
  Output: 3
  Input:  longestRun('abc')
  Output: 1
  Input:  longestRun('')
  Output: 0
  ```

- **Explanation:** The runs in `'aabbbcc'` have lengths 2, 3 and 2, so the answer is 3. In `'abc'` every run has length 1. The empty string has no run at all.
- **Hints:**
  - **Hint 1:** What do you compare the current character with? What happens at position 0, where there is no previous character?
  - **Hint 2:** Two cases per trip: the same as the previous character (`current` grows) or different (`current` restarts at 1).
  - **Hint 3:** After updating `current`, `if (current > best) best = current`. Return `best`.
- **Starter code:**

  ```js
  function longestRun(text) {
    // TODO: track the current run length and the best run length seen so far
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Threes and Fives, Fewer Steps

- **Difficulty:** Intermediate
- **Concepts:** stepping with `+= 3` and `+= 5`, loops one after another, counting something twice
- **Problem description:** Problem 23 looked at **every** number below `limit` and asked "is it a multiple of 3 or 5?". Most numbers are neither. Write `sumOfThreesAndFivesStepped` so that it gives the same answer while **visiting only the multiples**. Use three loops one after another: the first steps through 3, 6, 9, ... and adds each; the second steps through 5, 10, 15, ... and adds each. But 15, 30, 45, ... are multiples of **both**, so they were added twice. A third loop steps through 15, 30, 45, ... and **subtracts** each once. All three loops stay **below** `limit`.
- **Input:** `limit`, a whole number.
- **Output:** the sum of the positive whole numbers below `limit` that are multiples of 3 or 5, each counted once.
- **Constraints:** `0 <= limit <= 1000000`.
- **Example:**

  ```text
  Input:  sumOfThreesAndFivesStepped(10)
  Output: 23
  Input:  sumOfThreesAndFivesStepped(16)
  Output: 60
  ```

- **Explanation:** Below 16 the multiples of 3 add up to `3 + 6 + 9 + 12 + 15 = 45`, and the multiples of 5 add up to `5 + 10 + 15 = 30`. The total `75` counts 15 twice, so subtracting 15 once gives `60`.
- **Hints:**
  - **Hint 1:** Which numbers are in both the "multiples of 3" list and the "multiples of 5" list?
  - **Hint 2:** The header of the first loop is `for (let multiple = 3; multiple < limit; multiple += 3)`.
  - **Hint 3:** `total = 0`; loop with step 3 adding; loop with step 5 adding; loop with step 15 subtracting. Return `total`.
- **Starter code:**

  ```js
  function sumOfThreesAndFivesStepped(limit) {
    // TODO: add the multiples of 3, add the multiples of 5, subtract the multiples of 15
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Count the Words

- **Difficulty:** Intermediate
- **Concepts:** a boolean state flag, `if / else if`, remembering where you are
- **Problem description:** Write `countWordsInText` so that it returns how many words a text contains. A **word** is a block of characters that are not spaces; words are separated by one or more spaces, and the text may start or end with spaces. Counting the spaces gives the wrong answer (think of `'a  b'` with two spaces). Instead keep a **flag**, a boolean box called `insideWord`. A space sets it to `false`. A non-space character that arrives while the flag is `false` is the **start of a new word**: count it and set the flag to `true`.
- **Input:** `text`, a string where words are separated by space characters.
- **Output:** the number of words.
- **Constraints:** `0 <= text.length <= 1000`. Only the space character `' '` separates words.
- **Example:**

  ```text
  Input:  countWordsInText('hello world')
  Output: 2
  Input:  countWordsInText('  many   spaces here ')
  Output: 3
  Input:  countWordsInText('   ')
  Output: 0
  ```

- **Explanation:** In `'  many   spaces here '` the letters of `many` start a word when the flag is `false`, the following letters of `many` find the flag already `true` and add nothing, and the spaces reset the flag. That gives three words. A text of only spaces never starts a word.
- **Hints:**
  - **Hint 1:** What does the loop need to remember between one character and the next?
  - **Hint 2:** Two cases per character: it is a space, or it is not.
  - **Hint 3:** Space: `insideWord = false`. Not a space and `insideWord` is `false`: `count = count + 1` and `insideWord = true`.
- **Starter code:**

  ```js
  function countWordsInText(text) {
    // TODO: count the words using an insideWord flag
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Capitalize Each Word

- **Difficulty:** Intermediate
- **Concepts:** looking at the previous character, building a new string, `toUpperCase`
- **Problem description:** Write `capitalizeWords` so that it returns the text with the first letter of every word in capital letters. A character should be capitalised when it is at position 0 **or** when the character just before it is a space. Every other character is copied unchanged (do not lower-case anything). Build the answer one character at a time in a new string. Use `toUpperCase()` on a single character.
- **Input:** `text`, a string where words are separated by single spaces (it may start with a space).
- **Output:** the changed string.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  capitalizeWords('hello big world')
  Output: 'Hello Big World'
  Input:  capitalizeWords(' a b')
  Output: ' A B'
  ```

- **Explanation:** In `'hello big world'` the characters at positions 0, 6 and 10 follow the start or a space, so `h`, `b` and `w` become capitals. In `' a b'` position 0 is a space (capitalising a space changes nothing), `a` follows it and `b` follows another space.
- **Hints:**
  - **Hint 1:** For position `p`, which earlier position holds "the previous character"? What if `p` is 0?
  - **Hint 2:** The test is `position === 0 || text[position - 1] === ' '`. Because of `||`, the second part is not evaluated when `position` is 0.
  - **Hint 3:** If the test is true, add `text[position].toUpperCase()` to the result, otherwise add `text[position]`.
- **Starter code:**

  ```js
  function capitalizeWords(text) {
    // TODO: capitalise the character at the start and after every space
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Halve Until One

- **Difficulty:** Intermediate
- **Concepts:** a loop that shrinks its value fast, counting trips
- **Problem description:** Start with a whole number and repeatedly halve it, rounding **down** (`Math.floor(value / 2)`). Write `halvingSteps` so that it returns how many halvings are needed to reach 1. For 10 the values are 10, 5, 2, 1: three halvings. Before you code it, **predict**: a loop that counts 1, 2, 3, ... up to a million takes a million trips. How many trips do you expect when the value is **halved** each time, starting from a million? After you write it, run `halvingSteps(1000000)` and compare with your prediction.
- **Input:** `n`, a whole number.
- **Output:** the number of halvings needed to turn `n` into 1.
- **Constraints:** `1 <= n <= 1000000000`.
- **Example:**

  ```text
  Input:  halvingSteps(10)
  Output: 3
  Input:  halvingSteps(1)
  Output: 0
  ```

- **Explanation:** For 10 the sequence is `10 -> 5 -> 2 -> 1`, which is three halvings. For 1 the value is already 1, so zero halvings are needed. For `1000000` the answer is 19, because after 19 halvings a million has shrunk to 1.
- **Hints:**
  - **Hint 1:** Which box shrinks? What should the loop condition say about it?
  - **Hint 2:** Keep going while the value is still **greater than** 1.
  - **Hint 3:** `value = n`, `steps = 0`; while `value > 1`: `value = Math.floor(value / 2)`, `steps = steps + 1`; return `steps`.
- **Starter code:**

  ```js
  function halvingSteps(n) {
    // TODO: count how many times n can be halved (rounding down) before it reaches 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Fibonacci Until Big Enough

- **Difficulty:** Intermediate
- **Concepts:** two boxes updated together, order of assignments, `while`
- **Problem description:** The Fibonacci sequence starts `1, 1` and every following term is the **sum of the two before it**: 1, 1, 2, 3, 5, 8, 13, 21, ... Write `firstFibonacciAtLeast` so that it returns the first term of the sequence that is **at least** `limit`. Keep two boxes, `previous` and `current`, holding the last two terms. To move one term forward you need a third, temporary value: work out the sum **before** overwriting either box.
- **Input:** `limit`, a whole number.
- **Output:** the first Fibonacci term (counting from the first 1) that is `>= limit`.
- **Constraints:** `1 <= limit <= 1000000000`.
- **Example:**

  ```text
  Input:  firstFibonacciAtLeast(10)
  Output: 13
  Input:  firstFibonacciAtLeast(1)
  Output: 1
  ```

- **Explanation:** The terms are 1, 1, 2, 3, 5, 8, 13. The first term that is 10 or more is 13. For a limit of 1 the very first term already qualifies, so the loop never runs.
- **Hints:**
  - **Hint 1:** Which two numbers does the next term come from? What must `previous` and `current` hold afterwards?
  - **Hint 2:** Store the sum in a `const next` first. Then `previous` gets the old `current`, and `current` gets `next`.
  - **Hint 3:** `previous = 1`, `current = 1`; while `current < limit`: `next = previous + current`, `previous = current`, `current = next`. Return `current`.
- **Starter code:**

  ```js
  function firstFibonacciAtLeast(limit) {
    // TODO: walk along the Fibonacci terms until one is at least limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Is Subsequence

- **Difficulty:** Medium
- **Concepts:** two positions in two strings, one of which moves only on a match
- **Problem description:** A string `small` is a **subsequence** of `big` if you can get `small` by deleting some characters from `big` without changing the order of the others. For example `ace` is a subsequence of `abcde` (delete `b` and `d`), but `aec` is not (the `e` comes after the `c` in `abcde`). Write `isSubsequence` with one loop over `big`. Keep a box `matched` that counts how many characters of `small` have been found so far, in order. Whenever the current character of `big` equals `small[matched]`, the next character of `small` has been found, so `matched` goes up by 1.
- **Input:** `small` and `big`, two strings.
- **Output:** `true` if `small` is a subsequence of `big`, otherwise `false`.
- **Constraints:** `0 <= small.length, big.length <= 1000`. The empty string is a subsequence of every string.
- **Example:**

  ```text
  Input:  isSubsequence('ace', 'abcde')
  Output: true
  Input:  isSubsequence('aec', 'abcde')
  Output: false
  Input:  isSubsequence('', 'abc')
  Output: true
  ```

- **Explanation:** For `('ace', 'abcde')` the loop finds `a` at position 0, `c` at position 2 and `e` at position 4, so all 3 characters of `small` are matched. For `('aec', 'abcde')` it finds `a`, then `e` at position 4, but then there is no `c` left to match.
- **Hints:**
  - **Hint 1:** The loop walks along `big`. What does `matched` point at in `small`?
  - **Hint 2:** The loop can stop early: once `matched` equals `small.length`, nothing is left to find.
  - **Hint 3:** for each position of `big`: if `big[position] === small[matched]`, `matched = matched + 1`. At the end return `matched === small.length`.
- **Starter code:**

  ```js
  function isSubsequence(small, big) {
    // TODO: walk along big and advance a position in small only when characters match
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Guess the Number

- **Difficulty:** Medium
- **Concepts:** `low` and `high` boundaries, halving a range, loop that shrinks fast
- **Problem description:** A friend secretly picks a whole number from 1 to `maxNumber`. You guess **the middle of the numbers still possible**, and after each guess you are told "too low", "too high" or "correct". If the guess is too low, every number up to the guess is ruled out, so `low` becomes `guess + 1`. If it is too high, `high` becomes `guess - 1`. Write `guessesNeeded` so that it returns how many guesses this strategy takes. Start with `low = 1` and `high = maxNumber`, and use `guess = Math.floor((low + high) / 2)`. The range shrinks by about half on every guess.
- **Input:** `secret`, the friend's number; `maxNumber`, the largest possible number.
- **Output:** the number of guesses until the guess equals `secret`.
- **Constraints:** `1 <= secret <= maxNumber <= 1000000000`.
- **Example:**

  ```text
  Input:  guessesNeeded(7, 10)
  Output: 4
  Input:  guessesNeeded(5, 10)
  Output: 1
  ```

- **Explanation:** For `(7, 10)`: the range is 1 to 10, so the first guess is 5, which is too low (`low` becomes 6). Then 8 is too high (`high` becomes 7), then 6 is too low (`low` becomes 7), and finally 7 is correct: 4 guesses. For `(5, 10)` the very first guess is 5.
- **Hints:**
  - **Hint 1:** Two boxes describe what is still possible. What are their starting values?
  - **Hint 2:** Each trip: compute the middle guess, count it, and compare it with `secret`. If it is correct, return the count.
  - **Hint 3:** `while (low <= high)`: guess; count; correct: return `guesses`; guess below secret: `low = guess + 1`; otherwise `high = guess - 1`. After the loop return `-1` (it is never reached for valid input, but it keeps the loop safe).
- **Starter code:**

  ```js
  function guessesNeeded(secret, maxNumber) {
    // TODO: guess the middle of [low, high] and shrink the range after each guess
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Fast Power

- **Difficulty:** Medium
- **Concepts:** repeated squaring, halving the exponent, fewer trips
- **Problem description:** Problem 14 multiplied `base` by itself `exponent` times, which takes `exponent` trips. Write `fastPower` so that it gives the same answer in about as many trips as the exponent has **binary digits**. The idea: to compute `base` to the power `e`, if `e` is even you can square the base and halve the exponent (`3^6 = 9^3`); if `e` is odd you set one factor of `base` aside into `result` and then continue with `e - 1`. Use a `while` loop with three boxes: `result` (starting at 1), the current base, and the remaining exponent; keep your own copies so that the parameters are left unchanged.
- **Input:** `base`, a whole number; `exponent`, a whole number.
- **Output:** `base` to the power `exponent`.
- **Constraints:** `0 <= base <= 10`, `0 <= exponent <= 15`.
- **Example:**

  ```text
  Input:  fastPower(2, 10)
  Output: 1024
  Input:  fastPower(5, 0)
  Output: 1
  Input:  fastPower(3, 13)
  Output: 1594323
  ```

- **Explanation:** For `(3, 13)` only 4 trips happen instead of 13. The exponent goes 13, 6, 3, 1, 0, and the odd values 13, 3 and 1 each multiply the current `base` (3, 81 and 43046721 respectively) into `result`. For an exponent of 0 the loop never runs and 1 is returned.
- **Hints:**
  - **Hint 1:** What does `exponent % 2 === 1` tell you? What does `Math.floor(exponent / 2)` do?
  - **Hint 2:** Three updates happen on every trip, in this order: maybe multiply into `result`, square `base`, halve `exponent`.
  - **Hint 3:** while `exponent > 0`: if `exponent % 2 === 1`, `result = result * base`; `base = base * base`; `exponent = Math.floor(exponent / 2)`. Return `result`.
- **Starter code:**

  ```js
  function fastPower(base, exponent) {
    // TODO: square the base and halve the exponent until the exponent reaches 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Best Time to Buy and Sell

- **Difficulty:** Medium
- **Concepts:** remembering the lowest value so far, best-so-far, one pass
- **Problem description:** The string `prices` has one digit per day, the price of a share on that day, in order (for example `'715364'` is 7, 1, 5, 3, 6, 4). You may buy on one day and sell on a **later** day. Write `bestProfit` so that it returns the biggest profit possible, or `0` if every possible trade would lose money. The loop must make **one** pass. At each day keep `lowest`, the smallest price seen so far (the best day to have bought), and ask "what would I earn if I sold today?" (`price - lowest`). Keep the biggest answer in `best`. Convert a digit character to a number with `Number(...)`.
- **Input:** `prices`, a string of digits `'0'` to `'9'`.
- **Output:** the largest value of `later price - earlier price`, or `0` if that is never positive.
- **Constraints:** `0 <= prices.length <= 1000`.
- **Example:**

  ```text
  Input:  bestProfit('715364')
  Output: 5
  Input:  bestProfit('654321')
  Output: 0
  ```

- **Explanation:** In `'715364'` the best trade is to buy at 1 (day 1) and sell at 6 (day 4): profit 5. In `'654321'` the price only falls, so the best choice is not to trade: 0.
- **Hints:**
  - **Hint 1:** What is the only thing you need to remember about the past to answer "what if I sold today?"
  - **Hint 2:** `Infinity` is a number bigger than every real number. It is a good starting value for `lowest`.
  - **Hint 3:** Each day: if `price < lowest`, `lowest = price`; then `profit = price - lowest`; if `profit > best`, `best = profit`.
- **Starter code:**

  ```js
  function bestProfit(prices) {
    // TODO: one pass; remember the lowest price so far and the best profit so far
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Counting Valleys

- **Difficulty:** Medium
- **Concepts:** a running level that goes up and down, detecting a transition
- **Problem description:** A hiker records every step of a trail as `'U'` (one step up) or `'D'` (one step down). The hike starts at sea level, level 0. A **valley** is a stretch below sea level that starts with a step down from sea level and ends with the step up that returns to sea level. Write `countValleys` so that it returns the number of valleys. Keep a box `level` that goes up for `'U'` and down for `'D'`. A valley ends exactly when a step brings `level` back to 0 **from below**, so remember the level before the step.
- **Input:** `path`, a string made only of the characters `'U'` and `'D'`.
- **Output:** the number of valleys.
- **Constraints:** `0 <= path.length <= 1000`.
- **Example:**

  ```text
  Input:  countValleys('UDDDUDUU')
  Output: 1
  Input:  countValleys('DUDU')
  Output: 2
  Input:  countValleys('UUDD')
  Output: 0
  ```

- **Explanation:** For `'UDDDUDUU'` the levels are 1, 0, -1, -2, -1, -2, -1, 0. The hiker is below sea level from the third step to the last, and the last step returns to 0: one valley. `'UUDD'` goes up to a mountain and back, never below sea level.
- **Hints:**
  - **Hint 1:** After each step, what is the hiker's level? Which two things can you do to it?
  - **Hint 2:** Save `const levelBefore = level;` before changing the level.
  - **Hint 3:** After the step: if `levelBefore < 0 && level === 0`, one more valley has ended.
- **Starter code:**

  ```js
  function countValleys(path) {
    // TODO: track the level; count the steps that return to sea level from below
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Balanced Parentheses

- **Difficulty:** Medium
- **Concepts:** a counter that must never go below zero, early `return false`
- **Problem description:** A text has **balanced parentheses** when every `)` closes a `(` that came earlier and is still open, and no `(` is left open at the end. All other characters are ignored. Write `areParenthesesBalanced` with a counter `open`, the number of parentheses that are currently open. A `(` adds 1. A `)` subtracts 1, but if nothing is open there is nothing for it to close, so the text can never be balanced and you can return `false` immediately. After the loop the text is balanced only if `open` is exactly 0. (This is the first step toward checking brackets with a stack.)
- **Input:** `text`, a string that may contain `(`, `)` and any other characters.
- **Output:** `true` if the parentheses are balanced, otherwise `false`.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  areParenthesesBalanced('(a(b)c)')
  Output: true
  Input:  areParenthesesBalanced(')(')
  Output: false
  Input:  areParenthesesBalanced('((')
  Output: false
  ```

- **Explanation:** For `'(a(b)c)'` the counter goes 1, 1, 2, 2, 1, 1, 0 and ends at 0. For `')('` the very first character is a `)` with nothing open, so the answer is `false` at once. For `'(('` the counter ends at 2: two parentheses were never closed.
- **Hints:**
  - **Hint 1:** What two things can go wrong? One happens in the middle of the text, one only at the end.
  - **Hint 2:** After subtracting for a `)`, check whether the counter has dropped below 0.
  - **Hint 3:** `(`: `open = open + 1`. `)`: `open = open - 1`, and if `open < 0` return `false`. After the loop return `open === 0`.
- **Starter code:**

  ```js
  function areParenthesesBalanced(text) {
    // TODO: count the open parentheses; fail early when a ) has nothing to close
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Find the Pivot

- **Difficulty:** Medium
- **Concepts:** two passes one after another, a running left total
- **Problem description:** The string `digits` is made of digit characters. A **pivot position** is a position where the sum of the digits to its **left** equals the sum of the digits to its **right** (the digit at the pivot itself is in neither sum; an empty side adds up to 0). Write `pivotIndex` so that it returns the **leftmost** pivot position, or `-1` if there is none. Use two loops **one after another**: the first adds up all the digits (`total`). The second walks along keeping `leftSum`, the sum of the digits already passed; the right sum at a position is `total - leftSum - digit`, so no inner loop is needed.
- **Input:** `digits`, a string of the characters `'0'` to `'9'`.
- **Output:** the leftmost pivot position (counting from 0), or `-1`.
- **Constraints:** `0 <= digits.length <= 1000`.
- **Example:**

  ```text
  Input:  pivotIndex('173656')
  Output: 3
  Input:  pivotIndex('123')
  Output: -1
  Input:  pivotIndex('1')
  Output: 0
  ```

- **Explanation:** In `'173656'` the digit at position 3 is `6`. The digits to its left are `1 + 7 + 3 = 11` and the digits to its right are `5 + 6 = 11`. For `'1'` both sides of position 0 are empty (0 and 0), so 0 is a pivot. In `'123'` the (left, right) sums are (0, 5), (1, 3) and (3, 0), never equal.
- **Hints:**
  - **Hint 1:** What do you need to know about the whole string before you start checking positions?
  - **Hint 2:** Convert each digit character with `Number(digits[position])`.
  - **Hint 3:** Pass 1: `total`. Pass 2, each position: `rightSum = total - leftSum - digit`; if `leftSum === rightSum` return the position; then `leftSum = leftSum + digit`.
- **Starter code:**

  ```js
  function pivotIndex(digits) {
    // TODO: first add all the digits, then look for the position where left sum equals right sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Roman Numerals

- **Difficulty:** Medium
- **Concepts:** scanning right to left, remembering the previous value, `if / else if` chain
- **Problem description:** Roman numerals use the symbols `I` (1), `V` (5), `X` (10), `L` (50), `C` (100), `D` (500) and `M` (1000). Normally you add the values, as in `XVI` = 10 + 5 + 1 = 16. But when a symbol is **smaller than the symbol to its right**, it is subtracted: `IV` is 5 - 1 = 4 and `XC` is 100 - 10 = 90. Write `romanToNumber` so that it converts a valid numeral to a whole number. Walk the text **from right to left** and remember `previousValue`, the value of the symbol you just processed, which is the symbol to the right of the current one. If the current value is smaller than `previousValue`, subtract it; otherwise add it.
- **Input:** `numeral`, a string of the capital letters `I V X L C D M` forming a valid Roman numeral (or the empty string).
- **Output:** the number as a whole number (0 for the empty string).
- **Constraints:** `0 <= numeral.length <= 15`, value at most 3999.
- **Example:**

  ```text
  Input:  romanToNumber('LVIII')
  Output: 58
  Input:  romanToNumber('MCMXCIV')
  Output: 1994
  Input:  romanToNumber('')
  Output: 0
  ```

- **Explanation:** `LVIII` is `50 + 5 + 1 + 1 + 1 = 58`. `MCMXCIV` is `1000 + (1000 - 100) + (100 - 10) + (5 - 1) = 1994`: the `C` before `M`, the `X` before `C` and the `I` before `V` are each subtracted because each is smaller than the symbol to its right.
- **Hints:**
  - **Hint 1:** Why is right to left easier than left to right here? What does the symbol on the right tell you?
  - **Hint 2:** Turn the symbol into a number with a chain of `if / else if` comparisons (`'I'` is 1, `'V'` is 5, ...).
  - **Hint 3:** Each trip: find `value`; if `value < previousValue`, subtract it, otherwise add it; then `previousValue = value`.
- **Starter code:**

  ```js
  function romanToNumber(numeral) {
    // TODO: scan from the right; subtract a symbol that is smaller than the one after it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Excel Column Number

- **Difficulty:** Medium
- **Concepts:** building a number one symbol at a time (base 26), `indexOf` on a lookup string
- **Problem description:** Spreadsheet columns are named `A`, `B`, ..., `Z`, then `AA`, `AB`, ..., `AZ`, `BA`, ... Write `columnNumber` so that it returns the position of a column: `A` is 1, `Z` is 26, `AA` is 27, `AB` is 28. Reading a column name is like reading a number, but each position counts in **26s** instead of tens. For the number `12`: start at 0, `0 * 10 + 1 = 1`, then `1 * 10 + 2 = 12`. Do the same with 26: for every letter, multiply the number so far by 26 and add the value of the letter (`A` is 1, ..., `Z` is 26). To find a letter's value, look it up in the string `'ABCDEFGHIJKLMNOPQRSTUVWXYZ'` with `indexOf` (which gives 0 for `A`) and add 1.
- **Input:** `label`, a string of capital letters `A` to `Z`.
- **Output:** the column number.
- **Constraints:** `1 <= label.length <= 5`.
- **Example:**

  ```text
  Input:  columnNumber('A')
  Output: 1
  Input:  columnNumber('AB')
  Output: 28
  Input:  columnNumber('ZY')
  Output: 701
  ```

- **Explanation:** For `'AB'`: start at 0. The letter `A` has value 1, so `0 * 26 + 1 = 1`. The letter `B` has value 2, so `1 * 26 + 2 = 28`. For `'ZY'`: `0 * 26 + 26 = 26`, then `26 * 26 + 25 = 701`.
- **Hints:**
  - **Hint 1:** How would you build 345 from the digits 3, 4, 5, one digit at a time, without knowing the length in advance?
  - **Hint 2:** The value of a letter is `alphabet.indexOf(letter) + 1`.
  - **Hint 3:** `number = 0`; for each letter: `number = number * 26 + value`. Return `number`.
- **Starter code:**

  ```js
  function columnNumber(label) {
    // TODO: read the letters left to right, multiplying the number so far by 26
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Card Number Check

- **Difficulty:** Medium
- **Concepts:** a boolean flag that flips every trip, `!`, scanning right to left
- **Problem description:** Card numbers carry a check that catches most typing mistakes (the Luhn check). Starting at the **rightmost** digit and moving **left**: leave the first digit as it is, **double** the second, leave the third, double the fourth, and so on. If a doubled digit is greater than 9, subtract 9 from it. Add up all the resulting numbers. The card number is valid if the total is divisible by 10. Write `passesCardCheck` with a boolean flag `doubleThisOne` that starts as `false` and flips (`doubleThisOne = !doubleThisOne`) on every trip.
- **Input:** `digits`, a non-empty string made only of the characters `'0'` to `'9'`.
- **Output:** `true` if the check passes, otherwise `false`.
- **Constraints:** `1 <= digits.length <= 30`.
- **Example:**

  ```text
  Input:  passesCardCheck('79927398713')
  Output: true
  Input:  passesCardCheck('79927398710')
  Output: false
  Input:  passesCardCheck('0')
  Output: true
  ```

- **Explanation:** For `'79927398713'`, from the right the values are 3, 2 (the 1 doubled), 7, 7 (the 8 doubled is 16, minus 9), 9, 6, 7, 4, 9, 9 (the 9 doubled is 18, minus 9), 7. They add up to 70, which is divisible by 10. Changing the last digit to 0 gives 67, which is not. For `'0'` the total is 0, which counts as divisible by 10.
- **Hints:**
  - **Hint 1:** Where should the loop start and in which direction should it move?
  - **Hint 2:** Convert each digit with `Number(...)`. Decide first whether to double it, then add it to the total.
  - **Hint 3:** Each trip: `digit = Number(digits[position])`; if `doubleThisOne`, `digit = digit * 2` and, if `digit > 9`, `digit = digit - 9`; `sum = sum + digit`; `doubleThisOne = !doubleThisOne`. Return `sum % 10 === 0`.
- **Starter code:**

  ```js
  function passesCardCheck(digits) {
    // TODO: scan from the right, doubling every second digit, and test the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line only when you can do it without looking at the lesson.

- [ ] I can write a `for` loop that counts up, counts down and counts by steps, and say how many times its body runs.
- [ ] I can pick a correct starting value for a total, a product, a count and a piece of text, and declare it before the loop.
- [ ] I can write a `while` loop for an unknown number of trips and point to the line that makes it stop.
- [ ] I can explain when `do...while` gives a different answer from `while`.
- [ ] I can use `break`, `continue` and an early `return`, and explain why `continue` can freeze a `while` loop.
- [ ] I can visit a string forwards, backwards, in steps and with two positions, without reading past either end.
- [ ] I can combine a loop with `if` to count, filter, search and check "all" or "any".
- [ ] I can fix an endless loop, an off-by-one error and an accumulator in the wrong place.
- [ ] I can draw a trace table with one row per check for any loop in this file.
- [ ] I can say why a loop that halves or squares its way to the answer needs far fewer trips than one that counts by 1.

## Solutions and Explanations

### Solution 01: Add Up One to N

```js
const assert = require('node:assert/strict');

function sumOneToN(n) {
  let total = 0;
  for (let number = 1; number <= n; number++) {
    total = total + number;
  }
  return total;
}

assert.equal(sumOneToN(4), 10);
assert.equal(sumOneToN(1), 1);
assert.equal(sumOneToN(0), 0); // edge case: the body never runs
assert.equal(sumOneToN(100), 5050); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** The accumulator `total` is created before the loop and starts at 0, because nothing has been added yet. The counter `number` runs from 1 up to and including `n`, so the condition is `<=`. Each trip reads the old total, adds the counter, and stores the result back.

**Dry run:** the call `sumOneToN(4)`.

| Check | `number` | `number <= 4`? | `total` after the body |
|---|---|---|---|
| 1 | 1 | true | 1 |
| 2 | 2 | true | 3 |
| 3 | 3 | true | 6 |
| 4 | 4 | true | 10 |
| 5 | 5 | false | 10 |

The function returns 10.

**Time complexity:** O(n), where n is the input number: one addition per trip, and n trips.

**Space complexity:** O(1) auxiliary. Two boxes, `total` and `number`, whatever the size of `n`.

**Edge cases:** `n = 0` makes the first check `1 <= 0` fail, so `total` keeps 0. Writing `<` instead of `<=` would silently leave out `n`.

**Additional test:** `sumOneToN(100)` returns `5050` (also asserted in the code above).

### Solution 02: Numbers in a Row

```js
const assert = require('node:assert/strict');

function numbersInARow(n) {
  let text = '';
  for (let number = 1; number <= n; number++) {
    text = text + number;
  }
  return text;
}

assert.equal(numbersInARow(5), '12345');
assert.equal(numbersInARow(0), ''); // edge case: nothing to join
assert.equal(numbersInARow(1), '1');
assert.equal(numbersInARow(9), '123456789'); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** A text accumulator starts as the empty string `''`. Because the left side of `+` is text, JavaScript joins the number onto the end as text instead of adding it. The loop is the same shape as a sum; only the starting value and the meaning of `+` changed.

**Dry run:** the call `numbersInARow(4)`.

| Check | `number` | `number <= 4`? | `text` after the body |
|---|---|---|---|
| 1 | 1 | true | `'1'` |
| 2 | 2 | true | `'12'` |
| 3 | 3 | true | `'123'` |
| 4 | 4 | true | `'1234'` |
| 5 | 5 | false | `'1234'` |

**Time complexity:** O(n), where n is the input number. One join per trip (engines make appending to a string efficient).

**Space complexity:** O(n) for the returned string, which has n characters. Auxiliary space beyond the result is O(1).

**Edge cases:** `n = 0` returns the empty string. Starting with `let text = 0;` is a bug: every `+` would then add numbers (giving 15 for `n = 5`) instead of joining text.

**Additional test:** `numbersInARow(9)` returns `'123456789'` (also asserted in the code above).

### Solution 03: Print the Countdown

```js
const assert = require('node:assert/strict');

function printCountdown(start) {
  for (let number = start; number >= 1; number--) {
    console.log(number);
  }
  console.log('Liftoff!');
}

// Testing helper (treat it as a black box for now): calls fn(argument) and returns everything it printed.
function captureLogs(fn, argument) {
  let captured = '';
  const originalLog = console.log;
  console.log = function (text) {
    captured = captured + text + '\n';
  };
  try {
    fn(argument);
  } finally {
    console.log = originalLog;
  }
  return captured;
}

assert.equal(captureLogs(printCountdown, 3), '3\n2\n1\nLiftoff!\n');
assert.equal(captureLogs(printCountdown, 0), 'Liftoff!\n'); // edge case: no numbers at all
assert.equal(captureLogs(printCountdown, 1), '1\nLiftoff!\n'); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** The counter starts at `start` and moves down by 1 each trip. The condition `number >= 1` keeps 1 in the countdown, and the update `number--` moves toward the end. `console.log('Liftoff!')` is **after** the closing brace, so it runs once when the loop is over. The function prints and returns nothing; `captureLogs` collects the printed lines so the test can compare them.

**Dry run:** the call `printCountdown(3)`.

| Check | `number` | `number >= 1`? | Printed by the body |
|---|---|---|---|
| 1 | 3 | true | `3` |
| 2 | 2 | true | `2` |
| 3 | 1 | true | `1` |
| 4 | 0 | false | (body skipped) |

After the loop, `Liftoff!` is printed.

**Time complexity:** O(n), where n is `start`: one print per trip.

**Space complexity:** O(1) auxiliary. One counter box. (The text that is printed is output, not memory the function keeps.)

**Edge cases:** `start = 0` skips the loop and prints only `Liftoff!`. Using `number > 1` would leave out the 1; using `number++` would never finish.

**Additional test:** `printCountdown(1)` prints `1` then `Liftoff!` (also asserted in the code above).

### Solution 04: Count by Steps

```js
const assert = require('node:assert/strict');

function sumOfMultiples(step, limit) {
  let total = 0;
  for (let multiple = step; multiple <= limit; multiple += step) {
    total = total + multiple;
  }
  return total;
}

assert.equal(sumOfMultiples(5, 20), 50);
assert.equal(sumOfMultiples(7, 5), 0); // edge case: the first multiple is already too big
assert.equal(sumOfMultiples(1, 4), 10); // additional test: step 1 is the plain sum 1 + 2 + 3 + 4
assert.equal(sumOfMultiples(3, 10), 18);
console.log('Solution 04: all tests passed');
```

**Approach:** The counter does not need to visit every number. It starts at the first multiple (`step`) and the update `multiple += step` jumps straight to the next one. The condition `multiple <= limit` stops the loop once a multiple would pass the limit, and the multiples that reach exactly `limit` are included.

**Dry run:** the call `sumOfMultiples(5, 20)`.

| Check | `multiple` | `multiple <= 20`? | `total` after the body |
|---|---|---|---|
| 1 | 5 | true | 5 |
| 2 | 10 | true | 15 |
| 3 | 15 | true | 30 |
| 4 | 20 | true | 50 |
| 5 | 25 | false | 50 |

**Time complexity:** O(limit / step): one trip per multiple. Counting by 5 visits a fifth as many numbers as counting by 1.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** A first multiple above the limit means no trips and an answer of 0. `step` must be at least 1: a step of 0 would never move the counter and the loop would never end.

**Additional test:** `sumOfMultiples(1, 4)` returns `10` (also asserted in the code above).

### Solution 05: Weeks to Reach the Goal

```js
const assert = require('node:assert/strict');

function weeksToReachGoal(goal, savedPerWeek) {
  let jar = 0;
  let weeks = 0;
  while (jar < goal) {
    jar = jar + savedPerWeek;
    weeks = weeks + 1;
  }
  return weeks;
}

assert.equal(weeksToReachGoal(50, 15), 4);
assert.equal(weeksToReachGoal(0, 10), 0); // edge case: nothing to save
assert.equal(weeksToReachGoal(45, 15), 3); // additional test: the jar lands exactly on the goal
assert.equal(weeksToReachGoal(1, 1000), 1);
console.log('Solution 05: all tests passed');
```

**Approach:** We cannot compute the number of weeks without trying, but we do know the stopping rule: stop as soon as the jar holds `goal` or more. So the loop continues **while** `jar < goal`. The body is the update: one week passes (`jar` grows) and one week is counted. The line that makes the loop finish is `jar = jar + savedPerWeek`, because `savedPerWeek >= 1` pushes the jar toward the goal every trip.

**Dry run:** the call `weeksToReachGoal(50, 15)`.

| Check | `jar` | `jar < 50`? | `jar` after | `weeks` after |
|---|---|---|---|---|
| 1 | 0 | true | 15 | 1 |
| 2 | 15 | true | 30 | 2 |
| 3 | 30 | true | 45 | 3 |
| 4 | 45 | true | 60 | 4 |
| 5 | 60 | false | 60 | 4 |

**Time complexity:** O(goal / savedPerWeek): the number of weeks is the number of trips.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** A goal of 0 fails the first check, so the answer is 0. A goal that the jar hits exactly (45 and 15) stops there because the condition is `<`, not `<=`. If `savedPerWeek` were 0 the loop would never end, which is why the constraint says at least 1.

**Additional test:** `weeksToReachGoal(45, 15)` returns `3` (also asserted in the code above).

### Solution 06: Insert at Least One Coin

```js
const assert = require('node:assert/strict');

function coinsNeeded(price, coinValue) {
  let inserted = 0;
  let coins = 0;
  do {
    inserted = inserted + coinValue;
    coins = coins + 1;
  } while (inserted < price);
  return coins;
}

assert.equal(coinsNeeded(7, 2), 4);
assert.equal(coinsNeeded(0, 5), 1); // edge case: a free ticket still needs one coin
assert.equal(coinsNeeded(10, 5), 2); // additional test: the total lands exactly on the price
assert.equal(coinsNeeded(1, 100), 1);
console.log('Solution 06: all tests passed');
```

**Approach:** The story says a coin goes in **before** the first look at the total, which is exactly what `do...while` does: run the body, then check. The body inserts one coin and counts it. The condition `inserted < price` asks "is it still too little?". A plain `while (inserted < price)` would check first, find `0 < 0` false for a free ticket, and answer 0, which breaks the rule of the machine.

**Dry run:** the call `coinsNeeded(7, 2)`. In a `do...while` the check comes **after** the body, so the condition column is last.

| Trip | `inserted` after the body | `coins` after the body | `inserted < 7`? (checked after) |
|---|---|---|---|
| 1 | 2 | 1 | true |
| 2 | 4 | 2 | true |
| 3 | 6 | 3 | true |
| 4 | 8 | 4 | false, so stop |

**Time complexity:** O(price / coinValue), the number of coins (at least 1).

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** Price 0 gives 1 coin. A coin worth exactly the price gives 1. `coinValue` must be at least 1, or the total would never grow.

**Additional test:** `coinsNeeded(10, 5)` returns `2` (also asserted in the code above).

### Solution 07: Count a Letter

```js
const assert = require('node:assert/strict');

function countLetter(text, letter) {
  let count = 0;
  for (let position = 0; position < text.length; position++) {
    if (text[position] === letter) {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(countLetter('banana', 'a'), 3);
assert.equal(countLetter('Banana', 'b'), 0); // capital B is a different character
assert.equal(countLetter('', 'x'), 0); // edge case: no positions at all
assert.equal(countLetter('mississippi', 's'), 4); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** The positions of a string of length `n` are `0` to `n - 1`, so the loop uses `position < text.length`. `text[position]` reads one character. Only when it equals `letter` does the counter grow, so the `if` decides *whether* the trip counts, while the loop decides *which* characters are visited.

**Dry run:** the call `countLetter('banana', 'a')`.

| Check | `position` | `text[position]` | equal to `'a'`? | `count` after |
|---|---|---|---|---|
| 1 | 0 | `b` | no | 0 |
| 2 | 1 | `a` | yes | 1 |
| 3 | 2 | `n` | no | 1 |
| 4 | 3 | `a` | yes | 2 |
| 5 | 4 | `n` | no | 2 |
| 6 | 5 | `a` | yes | 3 |
| 7 | 6 | (`6 < 6` is false, loop ends) | | 3 |

**Time complexity:** O(n), where n is the length of `text`: every character is looked at once.

**Space complexity:** O(1) auxiliary. A counter and a position.

**Edge cases:** The empty string returns 0. Case matters: `'B'` is not `'b'`. A letter that is not in the text returns 0.

**Additional test:** `countLetter('mississippi', 's')` returns `4` (also asserted in the code above).

### Solution 08: Reverse the Text

```js
const assert = require('node:assert/strict');

function reverseText(text) {
  let reversed = '';
  for (let position = text.length - 1; position >= 0; position--) {
    reversed = reversed + text[position];
  }
  return reversed;
}

assert.equal(reverseText('stressed'), 'desserts');
assert.equal(reverseText(''), ''); // edge case: -1 >= 0 is false at once
assert.equal(reverseText('a'), 'a');
assert.equal(reverseText('abc'), 'cba'); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** The counter starts at the last position, `text.length - 1`, and moves down by 1 until it passes 0. Each trip adds one character to the **end** of `reversed`, so the first character added is the last character of `text`. The condition `position >= 0` keeps position 0, the first character, in the answer.

**Dry run:** the call `reverseText('stop')`.

| Check | `position` | `text[position]` | `reversed` after |
|---|---|---|---|
| 1 | 3 | `p` | `'p'` |
| 2 | 2 | `o` | `'po'` |
| 3 | 1 | `t` | `'pot'` |
| 4 | 0 | `s` | `'pots'` |
| 5 | -1 | (`-1 >= 0` is false) | `'pots'` |

**Time complexity:** O(n), where n is the length of `text`.

**Space complexity:** O(n) for the new string. Auxiliary space besides the result is O(1).

**Edge cases:** An empty string starts at position `-1`, the check fails at once, and `''` is returned. A one-character string comes back unchanged.

#### Improved approach: Walk forwards and put each character in front

```js
const assert = require('node:assert/strict');

function reverseTextForwards(text) {
  let reversed = '';
  for (let position = 0; position < text.length; position++) {
    reversed = text[position] + reversed;
  }
  return reversed;
}

assert.equal(reverseTextForwards('stressed'), 'desserts');
assert.equal(reverseTextForwards(''), '');
assert.equal(reverseTextForwards('abc'), 'cba');
console.log('Solution 08 (forwards): all tests passed');
```

**Trade-offs:** This version uses the more familiar header (`0` up to `length - 1`) and puts each new character **in front of** the text built so far. Both versions do n trips and give the same result, so neither is better in a way that matters at these sizes. The useful lesson is that the loop direction and the side where each character is joined work together: walking backwards and appending, or walking forwards and putting in front, both reverse the text.

**Additional test:** `reverseText('abc')` returns `'cba'` (also asserted in the code above).

### Solution 09: Find the First Space

```js
const assert = require('node:assert/strict');

function firstSpaceIndex(text) {
  let position = -1;
  for (let index = 0; index < text.length; index++) {
    if (text[index] === ' ') {
      position = index;
      break;
    }
  }
  return position;
}

assert.equal(firstSpaceIndex('hello world'), 5);
assert.equal(firstSpaceIndex('hello'), -1); // edge case: no space anywhere
assert.equal(firstSpaceIndex(' x'), 0); // the space is at the very start
assert.equal(firstSpaceIndex('a b c'), 1); // additional test: the first space wins, not the last
console.log('Solution 09: all tests passed');
```

**Approach:** `position` starts at `-1`, a value no real position can have, so it means "not found". The loop walks through the text. At the first space it stores the position and runs `break`, which leaves the loop immediately, so the later spaces are never looked at. After the loop, `position` holds either the saved index or the untouched `-1`.

**Dry run:** the call `firstSpaceIndex('hi you')`.

| Check | `index` | `text[index]` | Body does | `position` after |
|---|---|---|---|---|
| 1 | 0 | `h` | nothing | -1 |
| 2 | 1 | `i` | nothing | -1 |
| 3 | 2 | `' '` | `position = 2`, then `break` | 2 |

The loop left through `break`, so the condition never failed. The function returns 2.

**Time complexity:** O(n) in the worst case, where n is the length of `text` (no space at all). If the first space is early, far fewer trips happen.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** An empty string or a text without spaces returns `-1`. A space at position 0 returns `0`, which is why `-1`, and not `0`, is the "not found" marker.

**Additional test:** `firstSpaceIndex('a b c')` returns `1` (also asserted in the code above).

### Solution 10: Skip the Threes

```js
const assert = require('node:assert/strict');

function sumSkippingThrees(n) {
  let total = 0;
  for (let number = 1; number <= n; number++) {
    if (number % 3 === 0) {
      continue;
    }
    total = total + number;
  }
  return total;
}

assert.equal(sumSkippingThrees(10), 37);
assert.equal(sumSkippingThrees(2), 3);
assert.equal(sumSkippingThrees(0), 0); // edge case: no trips
assert.equal(sumSkippingThrees(3), 3); // additional test: the 3 itself is skipped
console.log('Solution 10: all tests passed');
```

**Approach:** `number % 3 === 0` is true exactly for the multiples of 3. When it is true, `continue` abandons this trip, so the line `total = total + number` is not reached. Because this is a `for` loop, the update `number++` still runs after `continue`, so the loop moves on and cannot get stuck.

**Dry run:** the call `sumSkippingThrees(7)`.

| Check | `number` | multiple of 3? | Body does | `total` after |
|---|---|---|---|---|
| 1 | 1 | no | adds 1 | 1 |
| 2 | 2 | no | adds 2 | 3 |
| 3 | 3 | yes | `continue` | 3 |
| 4 | 4 | no | adds 4 | 7 |
| 5 | 5 | no | adds 5 | 12 |
| 6 | 6 | yes | `continue` | 12 |
| 7 | 7 | no | adds 7 | 19 |
| 8 | 8 | (`8 <= 7` is false) | | 19 |

**Time complexity:** O(n), where n is the input number: one check per number.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `n = 0` has no trips. `n = 3` gives `1 + 2 = 3` because 3 itself is skipped. A `while` version of this loop would freeze if `number++` came after the `continue`.

**Additional test:** `sumSkippingThrees(3)` returns `3` (also asserted in the code above).

### Solution 11: Factorial

```js
const assert = require('node:assert/strict');

function factorialOf(n) {
  let product = 1;
  for (let factor = 1; factor <= n; factor++) {
    product = product * factor;
  }
  return product;
}

assert.equal(factorialOf(5), 120);
assert.equal(factorialOf(0), 1); // edge case: the loop never runs
assert.equal(factorialOf(1), 1);
assert.equal(factorialOf(10), 3628800); // additional test
assert.equal(factorialOf(15), 1307674368000);
console.log('Solution 11: all tests passed');
```

**Approach:** A product accumulator starts at 1, because multiplying by 1 changes nothing, so "no factors multiplied yet" is represented correctly. Each trip multiplies in the next number. Starting at 0 would make every answer 0.

**Dry run:** the call `factorialOf(5)`.

| Check | `factor` | `factor <= 5`? | `product` after the body |
|---|---|---|---|
| 1 | 1 | true | 1 |
| 2 | 2 | true | 2 |
| 3 | 3 | true | 6 |
| 4 | 4 | true | 24 |
| 5 | 5 | true | 120 |
| 6 | 6 | false | 120 |

**Time complexity:** O(n), where n is the input number: one multiplication per trip.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `n = 0` and `n = 1` both return 1. Factorials grow very fast: 15! is 1307674368000, still exact, but beyond about 18! a JavaScript number can no longer hold the answer exactly, which is why the constraint stops at 15.

**Additional test:** `factorialOf(10)` returns `3628800` (also asserted in the code above).

### Solution 12: Sum Between Two Numbers

```js
const assert = require('node:assert/strict');

function sumBetween(first, last) {
  let total = 0;
  for (let number = first; number <= last; number++) {
    total = total + number;
  }
  return total;
}

assert.equal(sumBetween(3, 6), 18);
assert.equal(sumBetween(6, 3), 0); // edge case: empty range, the first check fails
assert.equal(sumBetween(-2, 2), 0);
assert.equal(sumBetween(-3, -1), -6); // additional test: all negative
assert.equal(sumBetween(5, 5), 5);
console.log('Solution 12: all tests passed');
```

**Approach:** The counter starts at `first` and the condition `number <= last` keeps `last` in the range. The empty range needs no special code: when `first > last` the very first check is false, the body runs zero times and the starting total 0 is returned. Negative numbers need nothing special either, because `++` simply moves the counter up by 1.

**Dry run:** the call `sumBetween(3, 6)`.

| Check | `number` | `number <= 6`? | `total` after the body |
|---|---|---|---|
| 1 | 3 | true | 3 |
| 2 | 4 | true | 7 |
| 3 | 5 | true | 12 |
| 4 | 6 | true | 18 |
| 5 | 7 | false | 18 |

**Time complexity:** O(last - first + 1) when `first <= last` (the number of numbers in the range), and O(1) when the range is empty.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `first = last` runs once. `first > last` runs zero times. A range that crosses zero, like `(-2, 2)`, works without any change.

**Additional test:** `sumBetween(-3, -1)` returns `-6` (also asserted in the code above).

### Solution 13: How Many Times Does It Run

```js
const assert = require('node:assert/strict');

function countBodyRuns(start, end, step) {
  let trips = 0;
  for (let i = start; i < end; i += step) {
    trips = trips + 1;
  }
  return trips;
}

assert.equal(countBodyRuns(2, 11, 3), 3);
assert.equal(countBodyRuns(5, 5, 1), 0); // edge case: the first check fails
assert.equal(countBodyRuns(0, 10, 3), 4);
assert.equal(countBodyRuns(0, 10, 1), 10); // additional test: step 1 gives end - start
console.log('Solution 13: all tests passed');
```

**Approach:** The most direct way to count the trips of a loop is to run the loop and count them. The loop header is copied exactly from the description, and the body adds 1 to a counter box. The counter `i` takes the values `start`, `start + step`, and so on, for as long as `i < end`.

**Dry run:** the call `countBodyRuns(2, 11, 3)`.

| Check | `i` | `i < 11`? | `trips` after the body |
|---|---|---|---|
| 1 | 2 | true | 1 |
| 2 | 5 | true | 2 |
| 3 | 8 | true | 3 |
| 4 | 11 | false | 3 |

**Time complexity:** O(trips), roughly `(end - start) / step`: it does the same number of trips that it counts.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `start >= end` gives 0. A step larger than the gap, such as `(0, 3, 100)`, still gives 1, because the first trip happens (0 is below 3) before the update jumps past the end.

**Additional test:** `countBodyRuns(0, 10, 1)` returns `10` (also asserted in the code above).

#### Improved approach: Work it out with arithmetic

```js
const assert = require('node:assert/strict');

function countBodyRunsByFormula(start, end, step) {
  if (end <= start) {
    return 0;
  }
  return Math.floor((end - start - 1) / step) + 1;
}

assert.equal(countBodyRunsByFormula(2, 11, 3), 3);
assert.equal(countBodyRunsByFormula(5, 5, 1), 0);
assert.equal(countBodyRunsByFormula(0, 10, 3), 4);
assert.equal(countBodyRunsByFormula(0, 10, 5), 2);
assert.equal(countBodyRunsByFormula(0, 3, 100), 1);
console.log('Solution 13 (formula): all tests passed');
```

**Trade-offs:** The last value the counter may take is `end - 1`. The number of steps of size `step` that fit between `start` and `end - 1` is `Math.floor((end - start - 1) / step)`, and the starting trip adds 1. This takes one calculation however large the numbers are, so it is O(1), while the counting loop is O(trips). The loop is easier to trust at first; the formula is what you reach for once you understand why it works.

### Solution 14: Power by Repeating

```js
const assert = require('node:assert/strict');

function raiseToPower(base, exponent) {
  let result = 1;
  for (let count = 1; count <= exponent; count++) {
    result = result * base;
  }
  return result;
}

assert.equal(raiseToPower(2, 10), 1024);
assert.equal(raiseToPower(5, 0), 1); // edge case: no multiplications
assert.equal(raiseToPower(3, 1), 3);
assert.equal(raiseToPower(-2, 3), -8); // additional test: a negative base
assert.equal(raiseToPower(0, 3), 0);
console.log('Solution 14: all tests passed');
```

**Approach:** The loop counter `count` only decides how many times to repeat; it is never used inside the body. The accumulator `result` starts at 1, and each trip multiplies it by `base` once. After exactly `exponent` trips it holds `base * base * ... * base`. With an exponent of 0 the loop is skipped and 1, the correct answer, is returned.

**Dry run:** the call `raiseToPower(3, 4)`.

| Check | `count` | `count <= 4`? | `result` after the body |
|---|---|---|---|
| 1 | 1 | true | 1 * 3 = 3 |
| 2 | 2 | true | 3 * 3 = 9 |
| 3 | 3 | true | 9 * 3 = 27 |
| 4 | 4 | true | 27 * 3 = 81 |
| 5 | 5 | false | 81 |

**Time complexity:** O(e), where e is the exponent: one multiplication per trip.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** Exponent 0 gives 1, even for a base of 0 (by convention). A negative base alternates the sign. Problem 43 shows how to reach the same answer in far fewer trips.

**Additional test:** `raiseToPower(-2, 3)` returns `-8` (also asserted in the code above).

### Solution 15: Fix the Extra Character

```js
const assert = require('node:assert/strict');

function copyText(text) {
  let copy = '';
  for (let index = 0; index < text.length; index++) {
    copy = copy + text[index];
  }
  return copy;
}

// The student's original version, kept here only to prove what was wrong.
function copyTextBuggy(text) {
  let copy = '';
  for (let index = 0; index <= text.length; index++) {
    copy = copy + text[index];
  }
  return copy;
}

assert.equal(copyText('abc'), 'abc');
assert.equal(copyText(''), ''); // edge case
assert.equal(copyText('x'), 'x');
assert.equal(copyTextBuggy('abc'), 'abcundefined'); // additional test: the original bug
assert.equal(copyTextBuggy(''), 'undefined');
console.log('Solution 15: all tests passed');
```

**Approach:** A string of length `n` has positions `0` to `n - 1`. The buggy condition `index <= text.length` also allows `index = n`, one position past the end. Reading a position that does not exist gives `undefined`, and joining it onto a string writes the word `undefined`. Changing `<=` to `<` stops the loop at `n - 1`.

**Dry run:** the **buggy** loop on `'ab'` (length 2), to see the extra trip.

| Check | `index` | `index <= 2`? | `text[index]` | `copy` after |
|---|---|---|---|---|
| 1 | 0 | true | `a` | `'a'` |
| 2 | 1 | true | `b` | `'ab'` |
| 3 | 2 | true (the bug) | `undefined` | `'abundefined'` |
| 4 | 3 | false | | `'abundefined'` |

With the fixed condition `index < 2`, check 3 asks `2 < 2`, which is false, so the loop ends after `'ab'`.

**Time complexity:** O(n), where n is the length of `text`.

**Space complexity:** O(n) for the copy that is returned; O(1) auxiliary beyond it.

**Edge cases:** The empty string: the fixed loop makes no trips and returns `''`, while the buggy one returned `'undefined'`.

**Additional test:** `copyTextBuggy('abc')` returns `'abcundefined'` (also asserted in the code above).

### Solution 16: Fix the Endless Loop

```js
const assert = require('node:assert/strict');

function sumDownFrom(n) {
  let total = 0;
  let current = n;
  while (current >= 1) {
    total = total + current;
    current = current - 1; // the missing update: moves the loop toward its end
  }
  return total;
}

// The student's broken loop with a safety guard added, so that we can look at it without freezing.
function brokenLoopTripsBeforeGuard(n) {
  let current = n;
  let trips = 0;
  while (current >= 1 && trips < 5) {
    trips = trips + 1; // the original body never changes `current`
  }
  return trips;
}

assert.equal(sumDownFrom(4), 10);
assert.equal(sumDownFrom(0), 0); // edge case: the first check fails
assert.equal(sumDownFrom(1), 1);
assert.equal(sumDownFrom(100), 5050); // additional test
assert.equal(brokenLoopTripsBeforeGuard(3), 5); // only the guard stops the broken loop
console.log('Solution 16: all tests passed');
```

**Approach:** A `while` loop has no update of its own, so the body must contain a line that changes something the condition looks at. The condition looks at `current`, so the body needs a line that changes `current` in the direction of the end. Counting down means subtracting 1. The helper `brokenLoopTripsBeforeGuard` shows the original problem safely: with the update missing, `current` stays 3 and only an added guard (`trips < 5`) stops it.

**Dry run:** the call `sumDownFrom(3)`.

| Check | `current` | `current >= 1`? | `total` after | `current` after |
|---|---|---|---|---|
| 1 | 3 | true | 3 | 2 |
| 2 | 2 | true | 5 | 1 |
| 3 | 1 | true | 6 | 0 |
| 4 | 0 | false | 6 | 0 |

**Time complexity:** O(n), where n is the input number: one trip per number.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `n = 0` makes no trips. A habit that prevents this bug: write the update line **first**, then the rest of the body.

**Additional test:** `sumDownFrom(100)` returns `5050` (also asserted in the code above).

### Solution 17: Fix the Reset

```js
const assert = require('node:assert/strict');

function countDivisors(n) {
  let count = 0;
  for (let candidate = 1; candidate <= n; candidate++) {
    if (n % candidate === 0) {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(countDivisors(12), 6);
assert.equal(countDivisors(7), 2);
assert.equal(countDivisors(1), 1); // edge case: 1 is its own only divisor
assert.equal(countDivisors(36), 9); // additional test
assert.equal(countDivisors(100), 9);
console.log('Solution 17: all tests passed');
```

**Approach:** The counter must **outlive** every trip and still exist when `return` runs, so it is declared on the line before the loop. Inside the loop it is only changed, never re-created. The loop checks every candidate from 1 to `n`, and the `if` adds 1 when the candidate leaves remainder 0.

**Dry run:** the call `countDivisors(6)`.

| Check | `candidate` | `6 % candidate` | divides? | `count` after |
|---|---|---|---|---|
| 1 | 1 | 0 | yes | 1 |
| 2 | 2 | 0 | yes | 2 |
| 3 | 3 | 0 | yes | 3 |
| 4 | 4 | 2 | no | 3 |
| 5 | 5 | 1 | no | 3 |
| 6 | 6 | 0 | yes | 4 |
| 7 | 7 | (`7 <= 6` is false) | | 4 |

**Time complexity:** O(n), where n is the input number: one remainder check per candidate.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `n = 1` has one divisor, itself. Every `n` has at least the divisors 1 and `n`. In the buggy version the `let count = 0;` inside the loop also reset the count on every trip, so even without the `ReferenceError` it could only ever report the last trip.

**Additional test:** `countDivisors(36)` returns `9` (also asserted in the code above).

### Solution 18: Count the Vowels

```js
const assert = require('node:assert/strict');

function countVowels(text) {
  let count = 0;
  for (let position = 0; position < text.length; position++) {
    const letter = text[position].toLowerCase();
    if (letter === 'a' || letter === 'e' || letter === 'i' || letter === 'o' || letter === 'u') {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(countVowels('Education'), 5);
assert.equal(countVowels('rhythm'), 0);
assert.equal(countVowels(''), 0); // edge case: nothing to look at
assert.equal(countVowels('AEIOU'), 5); // additional test: capital letters
assert.equal(countVowels('Yes, you!'), 3);
console.log('Solution 18: all tests passed');
```

**Approach:** Making each character lower case first means five comparisons are enough instead of ten. `||` means "or", so the condition is true when the letter equals any one of the five vowels. The `const letter` is created fresh on every trip, which is correct because it is filled once per trip.

**Dry run:** the call `countVowels('Apple')`.

| Check | `position` | `letter` (lower case) | vowel? | `count` after |
|---|---|---|---|---|
| 1 | 0 | `a` | yes | 1 |
| 2 | 1 | `p` | no | 1 |
| 3 | 2 | `p` | no | 1 |
| 4 | 3 | `l` | no | 1 |
| 5 | 4 | `e` | yes | 2 |
| 6 | 5 | (`5 < 5` is false) | | 2 |

**Time complexity:** O(n), where n is the length of `text`: at most five comparisons per character, which is a constant.

**Space complexity:** O(1) auxiliary. A counter, a position and one character.

**Edge cases:** The empty string gives 0. `y` is not counted. Punctuation and spaces are not vowels (`'Yes, you!'` has `e`, `o`, `u`).

**Additional test:** `countVowels('AEIOU')` returns `5` (also asserted in the code above).

### Solution 19: Add the Digits

```js
const assert = require('node:assert/strict');

function sumOfDigits(n) {
  let remaining = n;
  let total = 0;
  while (remaining > 0) {
    const lastDigit = remaining % 10;
    total = total + lastDigit;
    remaining = Math.floor(remaining / 10);
  }
  return total;
}

assert.equal(sumOfDigits(493), 16);
assert.equal(sumOfDigits(0), 0); // edge case: the loop never runs
assert.equal(sumOfDigits(7), 7);
assert.equal(sumOfDigits(1000), 1); // additional test: zeros add nothing
assert.equal(sumOfDigits(999999999), 81);
console.log('Solution 19: all tests passed');
```

**Approach:** We do not know how many digits there are, but we know when we are done: when no number is left. `remaining % 10` is the last digit. `Math.floor(remaining / 10)` throws that digit away, so the number gets shorter by one digit every trip. That shrinking is the update, and it makes sure the condition `remaining > 0` eventually fails.

**Dry run:** the call `sumOfDigits(493)`.

| Check | `remaining` | `remaining > 0`? | `lastDigit` | `total` after | `remaining` after |
|---|---|---|---|---|---|
| 1 | 493 | true | 3 | 3 | 49 |
| 2 | 49 | true | 9 | 12 | 4 |
| 3 | 4 | true | 4 | 16 | 0 |
| 4 | 0 | false | | 16 | 0 |

**Time complexity:** O(d), where d is the number of digits of `n` (about the logarithm of `n`): each trip removes one digit.

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** `0` has no trips and returns 0. Trailing zeros (`1000`) add 0 each time. The input box `n` is never changed because the loop works on a copy, `remaining`.

**Additional test:** `sumOfDigits(1000)` returns `1` (also asserted in the code above).

### Solution 20: Every Other Character

```js
const assert = require('node:assert/strict');

function everyOtherCharacter(text) {
  let result = '';
  for (let position = 0; position < text.length; position += 2) {
    result = result + text[position];
  }
  return result;
}

assert.equal(everyOtherCharacter('abcdef'), 'ace');
assert.equal(everyOtherCharacter('abcde'), 'ace');
assert.equal(everyOtherCharacter(''), ''); // edge case
assert.equal(everyOtherCharacter('x'), 'x'); // additional test: a single character
console.log('Solution 20: all tests passed');
```

**Approach:** The loop header is the usual walk along a string except for the update: `position += 2` jumps over every second character, so they are never read. The condition `position < text.length` still protects against reading past the end, even when the jump lands beyond the last position.

**Dry run:** the call `everyOtherCharacter('abcde')`.

| Check | `position` | `position < 5`? | `text[position]` | `result` after |
|---|---|---|---|---|
| 1 | 0 | true | `a` | `'a'` |
| 2 | 2 | true | `c` | `'ac'` |
| 3 | 4 | true | `e` | `'ace'` |
| 4 | 6 | false | | `'ace'` |

**Time complexity:** O(n), where n is the length of `text`: about n / 2 trips, which is still proportional to n.

**Space complexity:** O(n) for the result string (about n / 2 characters). Auxiliary space beyond it is O(1).

**Edge cases:** The empty string returns `''`. A single character returns itself. An odd and an even length behave the same way because the check is `<`.

**Additional test:** `everyOtherCharacter('x')` returns `'x'` (also asserted in the code above).

### Solution 21: Fizz Buzz Text

```js
const assert = require('node:assert/strict');

function fizzBuzzText(n) {
  let text = '';
  for (let number = 1; number <= n; number++) {
    let item = String(number);
    if (number % 3 === 0 && number % 5 === 0) {
      item = 'FizzBuzz';
    } else if (number % 3 === 0) {
      item = 'Fizz';
    } else if (number % 5 === 0) {
      item = 'Buzz';
    }
    if (text !== '') {
      text = text + ' '; // a separator goes BEFORE every item except the first
    }
    text = text + item;
  }
  return text;
}

assert.equal(fizzBuzzText(5), '1 2 Fizz 4 Buzz');
assert.equal(fizzBuzzText(0), ''); // edge case: no items, no spaces
assert.equal(fizzBuzzText(1), '1');
assert.equal(fizzBuzzText(15), '1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz'); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** Each trip first decides the word for the current number. The "both" test must come first: if `number % 3 === 0` were checked first, 15 would stop at `Fizz` and never reach `FizzBuzz`. For the spaces, the trick is to add a space **before** an item only when the text is not empty yet, so the first item gets no space and no trailing space is ever left at the end.

**Dry run:** the call `fizzBuzzText(5)`.

| Check | `number` | `item` | `text` after |
|---|---|---|---|
| 1 | 1 | `'1'` | `'1'` |
| 2 | 2 | `'2'` | `'1 2'` |
| 3 | 3 | `'Fizz'` | `'1 2 Fizz'` |
| 4 | 4 | `'4'` | `'1 2 Fizz 4'` |
| 5 | 5 | `'Buzz'` | `'1 2 Fizz 4 Buzz'` |
| 6 | 6 | (`6 <= 5` is false) | `'1 2 Fizz 4 Buzz'` |

**Time complexity:** O(n), where n is the input number: a constant number of checks per number.

**Space complexity:** O(n) for the returned string (its length grows in proportion to n). Auxiliary space beyond it is O(1).

**Edge cases:** `n = 0` returns `''`. `n = 1` returns `'1'` with no space. For `n = 15` the last word is `FizzBuzz`.

**Additional test:** `fizzBuzzText(15)` ends with `FizzBuzz` (also asserted in the code above).

### Solution 22: Count the Leap Years

```js
const assert = require('node:assert/strict');

function countLeapYears(firstYear, lastYear) {
  let count = 0;
  for (let year = firstYear; year <= lastYear; year++) {
    const isLeapYear = (year % 4 === 0 && year % 100 !== 0) || year % 400 === 0;
    if (isLeapYear) {
      count = count + 1;
    }
  }
  return count;
}

assert.equal(countLeapYears(2000, 2024), 7);
assert.equal(countLeapYears(1896, 1904), 2);
assert.equal(countLeapYears(2001, 2003), 0);
assert.equal(countLeapYears(2024, 2020), 0); // edge case: empty range
assert.equal(countLeapYears(1900, 1900), 0); // additional test: a century that is not divisible by 400
assert.equal(countLeapYears(1900, 2000), 25);
console.log('Solution 22: all tests passed');
```

**Approach:** The rule from the conditionals lesson becomes one true/false box, `isLeapYear`, worked out on every trip. "Divisible by 4 but not by 100" covers most leap years, and "or divisible by 400" brings back years such as 2000. The loop only has to visit every year in the range and add 1 whenever the box is `true`.

**Dry run:** the call `countLeapYears(1899, 1904)`.

| Check | `year` | Rule | leap? | `count` after |
|---|---|---|---|---|
| 1 | 1899 | not divisible by 4 | no | 0 |
| 2 | 1900 | divisible by 4 and 100, not by 400 | no | 0 |
| 3 | 1901 | not divisible by 4 | no | 0 |
| 4 | 1902 | not divisible by 4 | no | 0 |
| 5 | 1903 | not divisible by 4 | no | 0 |
| 6 | 1904 | divisible by 4, not by 100 | yes | 1 |
| 7 | 1905 | (`1905 <= 1904` is false) | | 1 |

**Time complexity:** O(y), where y is the number of years in the range: a constant number of remainder checks each.

**Space complexity:** O(1) auxiliary. A counter, a year and a boolean.

**Edge cases:** A first year above the last year gives an empty range and 0. A single century year is tested correctly: 1900 is not a leap year, 2000 is.

**Additional test:** `countLeapYears(1900, 2000)` returns `25` (also asserted in the code above).

### Solution 23: Threes and Fives

```js
const assert = require('node:assert/strict');

function sumOfThreesAndFives(limit) {
  let total = 0;
  for (let number = 1; number < limit; number++) {
    if (number % 3 === 0 || number % 5 === 0) {
      total = total + number;
    }
  }
  return total;
}

assert.equal(sumOfThreesAndFives(10), 23);
assert.equal(sumOfThreesAndFives(3), 0);
assert.equal(sumOfThreesAndFives(0), 0); // edge case: no numbers below 0
assert.equal(sumOfThreesAndFives(7), 14); // additional test
assert.equal(sumOfThreesAndFives(1000), 233168);
console.log('Solution 23: all tests passed');
```

**Approach:** The loop checks each number from 1 up to `limit - 1`. "Below" means the condition is `number < limit`, so `limit` itself is never added. A single `if` with `||` is true when **either** test is true, and it still adds the number only once when both are true, so a multiple of 15 is not counted twice.

**Dry run:** the call `sumOfThreesAndFives(7)`.

| Check | `number` | multiple of 3 or 5? | `total` after |
|---|---|---|---|
| 1 | 1 | no | 0 |
| 2 | 2 | no | 0 |
| 3 | 3 | yes | 3 |
| 4 | 4 | no | 3 |
| 5 | 5 | yes | 8 |
| 6 | 6 | yes | 14 |
| 7 | 7 | (`7 < 7` is false) | 14 |

**Time complexity:** O(limit): one check per number below the limit.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `limit = 3` has no qualifying number below it (3 itself is not below 3). `limit = 0` has no trips. Using `<=` would wrongly include `limit` itself when it is a multiple: for a limit of 9 it would give 23 instead of 14.

**Additional test:** `sumOfThreesAndFives(1000)` returns `233168` (also asserted in the code above).

### Solution 24: Does It Contain a Digit

```js
const assert = require('node:assert/strict');

function containsDigit(text) {
  for (let position = 0; position < text.length; position++) {
    const character = text[position];
    if (character >= '0' && character <= '9') {
      return true;
    }
  }
  return false;
}

assert.equal(containsDigit('room 12'), true);
assert.equal(containsDigit('hello'), false);
assert.equal(containsDigit(''), false); // edge case: nothing to look at
assert.equal(containsDigit('a1'), true); // additional test: the digit is the last character
assert.equal(containsDigit('x9y'), true);
console.log('Solution 24: all tests passed');
```

**Approach:** Finding **one** digit settles the question, so `return true` can leave the function from inside the loop. The answer `false` can only be given when **every** character has been looked at, so `return false` sits **after** the loop. Putting `return false` inside the loop would be a classic bug: it would answer after looking at just one character. The test `character >= '0' && character <= '9'` uses the dictionary order of characters, in which the digits come in the order `0`, `1`, ..., `9`.

**Dry run:** the call `containsDigit('ab7c')`.

| Check | `position` | `character` | digit? | What happens |
|---|---|---|---|---|
| 1 | 0 | `a` | no | go on |
| 2 | 1 | `b` | no | go on |
| 3 | 2 | `7` | yes | `return true` |

The loop never reaches position 3, and `return false` is never run.

**Time complexity:** O(n) in the worst case, where n is the length of `text`; much less when a digit appears early.

**Space complexity:** O(1) auxiliary. A position and a character.

**Edge cases:** The empty string has no digit and returns `false`. A string such as `'ab 12'` stops at position 3. The text `'1'` returns `true` at the first position.

**Additional test:** `containsDigit('a1')` returns `true` (also asserted in the code above).

### Solution 25: Doubling Until Full

```js
const assert = require('node:assert/strict');

function hoursUntilFull(capacity) {
  let pads = 1;
  let hours = 0;
  while (pads < capacity) {
    pads = pads * 2;
    hours = hours + 1;
  }
  return hours;
}

assert.equal(hoursUntilFull(8), 3);
assert.equal(hoursUntilFull(1), 0); // edge case: already full
assert.equal(hoursUntilFull(100), 7);
assert.equal(hoursUntilFull(9), 4); // additional test: just over a power of two
assert.equal(hoursUntilFull(1000000000), 30);
console.log('Solution 25: all tests passed');
```

**Approach:** We do not know the number of hours in advance, but we know the stopping rule: stop when `pads` reaches `capacity`. The body is the update: one hour passes, so the pads double and the hour is counted. The condition `pads < capacity` is tested before every hour, so a pond that already has enough pads gets no extra hour.

**Dry run:** the call `hoursUntilFull(10)`.

| Check | `pads` | `pads < 10`? | `pads` after | `hours` after |
|---|---|---|---|---|
| 1 | 1 | true | 2 | 1 |
| 2 | 2 | true | 4 | 2 |
| 3 | 4 | true | 8 | 3 |
| 4 | 8 | true | 16 | 4 |
| 5 | 16 | false | 16 | 4 |

**Time complexity:** O(log n), where n is `capacity`: the pads double each trip, so even a capacity of a billion needs only 30 trips.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** Capacity 1 needs 0 hours. A capacity just above a power of two (9) needs one more hour than the power itself (8 needs 3, 9 needs 4).

**Additional test:** `hoursUntilFull(1000000000)` returns `30` (also asserted in the code above).

### Solution 26: Fewest Coins

```js
const assert = require('node:assert/strict');

function fewestCoins(amount) {
  let left = amount;
  let coins = 0;
  while (left >= 25) {
    left = left - 25;
    coins = coins + 1;
  }
  while (left >= 10) {
    left = left - 10;
    coins = coins + 1;
  }
  while (left >= 5) {
    left = left - 5;
    coins = coins + 1;
  }
  while (left >= 1) {
    left = left - 1;
    coins = coins + 1;
  }
  return coins;
}

assert.equal(fewestCoins(68), 7);
assert.equal(fewestCoins(0), 0); // edge case: nothing to pay out
assert.equal(fewestCoins(25), 1);
assert.equal(fewestCoins(99), 9); // additional test: 3 quarters, 2 dimes, 4 pennies
assert.equal(fewestCoins(41), 4);
console.log('Solution 26: all tests passed');
```

**Approach:** The four loops run **one after another**, never inside each other. Each loop takes as many coins of one size as fit, starting with the biggest. When a loop ends, the remaining amount is smaller than that coin, so the next loop starts with a smaller coin. Taking the largest coin first gives the fewest coins for the values 25, 10, 5 and 1.

**Dry run:** the call `fewestCoins(68)`. Each row is one trip of one of the loops (the failing check at the end of each loop is not shown).

| Trip | Loop | `left` before | `left` after | `coins` after |
|---|---|---|---|---|
| 1 | 25s | 68 | 43 | 1 |
| 2 | 25s | 43 | 18 | 2 |
| 3 | 10s | 18 | 8 | 3 |
| 4 | 5s | 8 | 3 | 4 |
| 5 | 1s | 3 | 2 | 5 |
| 6 | 1s | 2 | 1 | 6 |
| 7 | 1s | 1 | 0 | 7 |

**Time complexity:** O(a), where a is `amount`: about a / 25 trips for the quarters plus at most 7 more for the smaller coins. For example, 1000000 cents would need 40000 trips.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** An amount of 0 skips all four loops. An amount below 5 is paid in pennies only. Greedy "biggest coin first" is only guaranteed to be best for coin sets like this one; some other coin sets need a smarter method.

#### Improved approach: Division instead of repeated subtraction

```js
const assert = require('node:assert/strict');

function fewestCoinsByDivision(amount) {
  const quarters = Math.floor(amount / 25);
  const afterQuarters = amount % 25;
  const dimes = Math.floor(afterQuarters / 10);
  const afterDimes = afterQuarters % 10;
  const nickels = Math.floor(afterDimes / 5);
  const pennies = afterDimes % 5;
  return quarters + dimes + nickels + pennies;
}

assert.equal(fewestCoinsByDivision(68), 7);
assert.equal(fewestCoinsByDivision(0), 0);
assert.equal(fewestCoinsByDivision(99), 9);
assert.equal(fewestCoinsByDivision(1000000), 40000);
console.log('Solution 26 (division): all tests passed');
```

**Trade-offs:** Subtracting the same number again and again until it no longer fits is just division. `Math.floor(amount / 25)` finds the number of quarters in one step and `amount % 25` is what is left, so there are no loops and the time is O(1). The loop version is easier to follow while you are learning loops; the division version is what you would ship.

**Additional test:** `fewestCoins(99)` returns `9` (also asserted in the code above).

### Solution 27: Last Index of a Letter

```js
const assert = require('node:assert/strict');

function lastIndexOfLetter(text, letter) {
  for (let position = text.length - 1; position >= 0; position--) {
    if (text[position] === letter) {
      return position;
    }
  }
  return -1;
}

assert.equal(lastIndexOfLetter('banana', 'a'), 5);
assert.equal(lastIndexOfLetter('banana', 'b'), 0);
assert.equal(lastIndexOfLetter('banana', 'z'), -1);
assert.equal(lastIndexOfLetter('', 'a'), -1); // edge case: -1 >= 0 is false at once
assert.equal(lastIndexOfLetter('abcab', 'c'), 2); // additional test: the only occurrence
console.log('Solution 27: all tests passed');
```

**Approach:** Searching from the end means the **first** match the loop meets is the **last** one in the text, so it can be returned immediately and the rest of the text is never looked at. `-1` is returned after the loop, which is only reached when no position matched.

**Dry run:** the call `lastIndexOfLetter('abcab', 'c')`.

| Check | `position` | `text[position]` | equals `'c'`? | What happens |
|---|---|---|---|---|
| 1 | 4 | `b` | no | go on |
| 2 | 3 | `a` | no | go on |
| 3 | 2 | `c` | yes | `return 2` |

**Time complexity:** O(n) in the worst case, where n is the length of `text` (letter missing, or only at position 0). If the letter is near the end, only a few positions are checked.

**Space complexity:** O(1) auxiliary. One position.

**Edge cases:** The empty string starts at position `-1`, the first check fails, and `-1` is returned. A letter that occurs once returns its only position. Scanning forwards and remembering the latest match would give the same answer but always look at every position.

**Additional test:** `lastIndexOfLetter('abcab', 'c')` returns `2` (also asserted in the code above).

### Solution 28: Rewrite as a For Loop

```js
const assert = require('node:assert/strict');

function sumOfOddsUpTo(limit) {
  let total = 0;
  for (let number = 1; number <= limit; number += 2) {
    total = total + number;
  }
  return total;
}

// The original while version, kept so that we can compare the two.
function sumOfOddsUpToWhile(limit) {
  let total = 0;
  let number = 1;
  while (number <= limit) {
    total = total + number;
    number = number + 2;
  }
  return total;
}

assert.equal(sumOfOddsUpTo(9), 25);
assert.equal(sumOfOddsUpTo(0), 0); // edge case: the first check fails
assert.equal(sumOfOddsUpTo(1), 1);
assert.equal(sumOfOddsUpTo(10), 25); // additional test: an even limit
for (let limit = 0; limit <= 20; limit++) {
  assert.equal(sumOfOddsUpTo(limit), sumOfOddsUpToWhile(limit)); // same answers for every limit
}
console.log('Solution 28: all tests passed');
```

**Approach:** A `for` header holds the three loop parts that the `while` version spread over three places: the init `let number = 1;` (which was above the loop), the condition `number <= limit` (it stays), and the update `number += 2` (which was the last line of the body). What is left in the body is only the work, `total = total + number`. The accumulator `total` still has to be declared **before** the loop.

**Dry run:** the call `sumOfOddsUpTo(7)`.

| Check | `number` | `number <= 7`? | `total` after the body |
|---|---|---|---|
| 1 | 1 | true | 1 |
| 2 | 3 | true | 4 |
| 3 | 5 | true | 9 |
| 4 | 7 | true | 16 |
| 5 | 9 | false | 16 |

**Time complexity:** O(limit): about limit / 2 trips, which is proportional to `limit`.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** For a limit of 0 or less the first check fails and 0 is returned, in both versions.

#### Contrast: Why `do...while` is not a safe rewrite

```js
const assert = require('node:assert/strict');

function sumOfOddsUpToDoWhile(limit) {
  let total = 0;
  let number = 1;
  do {
    total = total + number;
    number = number + 2;
  } while (number <= limit);
  return total;
}

assert.equal(sumOfOddsUpToDoWhile(9), 25); // same as the other versions here
assert.equal(sumOfOddsUpToDoWhile(0), 1); // but different: the body ran once before the first check
console.log('Solution 28 (do...while): all tests passed');
```

**Trade-offs:** A `do...while` runs the body once before it checks anything. For a limit of 0 it adds 1 and returns `1`, while the `for` and `while` versions return `0`. Only turn a `while` into a `do...while` when running the body at least once is the behaviour you want.

**Additional test:** `sumOfOddsUpTo(10)` returns `25` (also asserted in the code above).

### Solution 29: Common Prefix Length

```js
const assert = require('node:assert/strict');

function commonPrefixLength(first, second) {
  let shorterLength = first.length;
  if (second.length < shorterLength) {
    shorterLength = second.length;
  }
  let length = 0;
  for (let position = 0; position < shorterLength; position++) {
    if (first[position] !== second[position]) {
      break;
    }
    length = length + 1;
  }
  return length;
}

assert.equal(commonPrefixLength('flower', 'flow'), 4);
assert.equal(commonPrefixLength('abc', 'xyz'), 0);
assert.equal(commonPrefixLength('same', 'same'), 4);
assert.equal(commonPrefixLength('', 'abc'), 0); // edge case: nothing to compare
assert.equal(commonPrefixLength('flame', 'flow'), 2); // additional test: stops at a mismatch
console.log('Solution 29: all tests passed');
```

**Approach:** Only positions that exist in **both** strings can be compared, so the loop is limited by the shorter length. The same `position` indexes both strings. At the first mismatch `break` leaves the loop, because a prefix cannot continue past a difference. Every matching position adds 1 to `length`.

**Dry run:** the call `commonPrefixLength('flame', 'flow')`. The shorter length is 4.

| Check | `position` | `first[position]` | `second[position]` | What happens | `length` after |
|---|---|---|---|---|---|
| 1 | 0 | `f` | `f` | same | 1 |
| 2 | 1 | `l` | `l` | same | 2 |
| 3 | 2 | `a` | `o` | different: `break` | 2 |

**Time complexity:** O(p), where p is the length of the shared prefix plus one (and at most the shorter length). In the worst case, equal strings, that is O(n) for n the shorter length.

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** An empty string gives a shorter length of 0 and no trips. Identical strings return their full length. When one string is the start of the other, the loop ends because of the length limit, not because of a mismatch.

**Additional test:** `commonPrefixLength('flame', 'flow')` returns `2` (also asserted in the code above).

### Solution 30: All the Same

```js
const assert = require('node:assert/strict');

function allCharactersSame(text) {
  for (let position = 1; position < text.length; position++) {
    if (text[position] !== text[0]) {
      return false;
    }
  }
  return true;
}

assert.equal(allCharactersSame('aaaa'), true);
assert.equal(allCharactersSame('aaba'), false);
assert.equal(allCharactersSame(''), true); // edge case: nothing can differ
assert.equal(allCharactersSame('z'), true); // additional test: one character
assert.equal(allCharactersSame('ab'), false);
console.log('Solution 30: all tests passed');
```

**Approach:** For an "all" question one counter-example is enough, so `return false` happens inside the loop the moment a character differs from the first. The answer `true` can only be given after **every** position has been checked, so it sits after the loop. The loop starts at position 1 because position 0 is the character everything else is compared with. For an empty or one-character string the loop does not run at all, which gives the correct answer `true`.

**Dry run:** the call `allCharactersSame('aaba')`.

| Check | `position` | `text[position]` | same as `text[0]` (`a`)? | What happens |
|---|---|---|---|---|
| 1 | 1 | `a` | yes | go on |
| 2 | 2 | `b` | no | `return false` |

**Time complexity:** O(n) in the worst case, where n is the length of `text` (all characters equal); less when a difference comes early.

**Space complexity:** O(1) auxiliary. One position.

**Edge cases:** Empty and one-character strings return `true`. A difference only at the very end (`'aaab'`) is found at the last trip.

**Additional test:** `allCharactersSame('z')` returns `true` (also asserted in the code above).

### Solution 31: Palindrome Check

```js
const assert = require('node:assert/strict');

function isPalindromeText(text) {
  let left = 0;
  let right = text.length - 1;
  while (left < right) {
    if (text[left] !== text[right]) {
      return false;
    }
    left = left + 1;
    right = right - 1;
  }
  return true;
}

assert.equal(isPalindromeText('racecar'), true);
assert.equal(isPalindromeText('abca'), false);
assert.equal(isPalindromeText(''), true); // edge case: right starts at -1, so left < right is false at once
assert.equal(isPalindromeText('ab'), false); // additional test: even length, one pair
assert.equal(isPalindromeText('noon'), true);
assert.equal(isPalindromeText('Aa'), false); // capital and small letters are different characters
console.log('Solution 31: all tests passed');
```

**Approach:** A text is a palindrome when its first and last characters match, its second and second-to-last match, and so on. Two positions walk toward each other from the two ends. The first mismatch settles the answer, so `return false` happens inside the loop. The loop stops when `left` reaches or passes `right`: every pair has been checked, and in an odd-length text the middle character is its own mirror image and needs no check. Only then can `true` be returned.

**Dry run:** the call `isPalindromeText('racecar')`.

| Check | `left` | `right` | `left < right`? | Pair compared | What happens |
|---|---|---|---|---|---|
| 1 | 0 | 6 | true | `r` and `r` | equal, move both |
| 2 | 1 | 5 | true | `a` and `a` | equal, move both |
| 3 | 2 | 4 | true | `c` and `c` | equal, move both |
| 4 | 3 | 3 | false | | loop ends, `return true` |

**Time complexity:** O(n), where n is the length of `text`: at most n / 2 comparisons.

**Space complexity:** O(1) auxiliary. Two position boxes, no copy of the text.

**Edge cases:** The empty string and one-character strings never enter the loop and are palindromes. Capital letters, spaces and punctuation are compared as they are.

#### Another approach: Reverse and compare

```js
const assert = require('node:assert/strict');

function isPalindromeByReversing(text) {
  let reversed = '';
  for (let position = text.length - 1; position >= 0; position--) {
    reversed = reversed + text[position];
  }
  return reversed === text;
}

assert.equal(isPalindromeByReversing('racecar'), true);
assert.equal(isPalindromeByReversing('abca'), false);
assert.equal(isPalindromeByReversing(''), true);
console.log('Solution 31 (reverse): all tests passed');
```

**Trade-offs:** Reversing is easy to understand (it is Problem 08 plus one comparison), but it builds a whole new string, so it uses O(n) extra space, and it always does all n trips even for `'abcdefg...'` where the first pair already differs. The two-position version uses O(1) extra space and can stop at the first mismatch.

**Additional test:** `isPalindromeText('ab')` returns `false` (also asserted in the code above).

### Solution 32: Smallest Count to Exceed

```js
const assert = require('node:assert/strict');

function smallestCountToExceed(limit) {
  let total = 0;
  let count = 0;
  while (total <= limit) {
    count = count + 1;
    total = total + count;
  }
  return count;
}

assert.equal(smallestCountToExceed(10), 5);
assert.equal(smallestCountToExceed(0), 1); // edge case: one number already exceeds 0
assert.equal(smallestCountToExceed(1), 2);
assert.equal(smallestCountToExceed(15), 6); // additional test: the total lands exactly on the limit
assert.equal(smallestCountToExceed(1000000), 1414);
console.log('Solution 32: all tests passed');
```

**Approach:** Both `total` and `count` are declared **before** the loop, because the answer, `count`, is used after the loop. The condition `total <= limit` says "the total is not above the limit yet". Each trip raises `count` by 1 first, and then adds that new count to the total, so the numbers added are 1, 2, 3, and so on. When the check finally fails, `count` is the number of numbers added.

**Dry run:** the call `smallestCountToExceed(10)`.

| Check | `total` | `total <= 10`? | `count` after | `total` after |
|---|---|---|---|---|
| 1 | 0 | true | 1 | 1 |
| 2 | 1 | true | 2 | 3 |
| 3 | 3 | true | 3 | 6 |
| 4 | 6 | true | 4 | 10 |
| 5 | 10 | true | 5 | 15 |
| 6 | 15 | false | 5 | 15 |

**Time complexity:** O(sqrt(n)), where n is `limit`: the total after `c` trips is about `c * c / 2`, so about `sqrt(2n)` trips are needed. For a limit of one million that is 1414 trips.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** A limit of 0 needs 1 number. A limit that the total hits exactly (15) needs one more number, because the condition is *strictly greater*, which is why the loop continues while `total <= limit`.

**Additional test:** `smallestCountToExceed(15)` returns `6` (also asserted in the code above).

### Solution 33: Give Up After Max Tries

```js
const assert = require('node:assert/strict');

function stepsToReachOne(start, maxSteps) {
  let value = start;
  let steps = 0;
  while (value !== 1 && steps < maxSteps) {
    if (value % 2 === 0) {
      value = value / 2;
    } else {
      value = 3 * value + 1;
    }
    steps = steps + 1;
  }
  if (value === 1) {
    return steps;
  }
  return -1;
}

assert.equal(stepsToReachOne(6, 100), 8);
assert.equal(stepsToReachOne(1, 100), 0); // edge case: already at 1
assert.equal(stepsToReachOne(27, 50), -1);
assert.equal(stepsToReachOne(27, 200), 111); // additional test: a long chain that fits
assert.equal(stepsToReachOne(6, 8), 8); // reaching 1 on the very last allowed step is a success
assert.equal(stepsToReachOne(6, 7), -1);
console.log('Solution 33: all tests passed');
```

**Approach:** The condition has two parts. `value !== 1` is the real goal. `steps < maxSteps` is the **guard**: whatever the numbers do, the loop cannot run more than `maxSteps` trips. After the loop we ask which part ended it. If `value` is 1, the goal was reached and `steps` is the answer. Otherwise the guard stopped the loop, and we report `-1`. Checking `value === 1` (and not `steps < maxSteps`) matters for the exact case: reaching 1 on the last allowed step leaves `steps` equal to `maxSteps` but is still a success.

**Dry run:** the call `stepsToReachOne(6, 7)`, which gives up.

| Check | `value` | `steps` | both parts true? | `value` after | `steps` after |
|---|---|---|---|---|---|
| 1 | 6 | 0 | yes | 3 | 1 |
| 2 | 3 | 1 | yes | 10 | 2 |
| 3 | 10 | 2 | yes | 5 | 3 |
| 4 | 5 | 3 | yes | 16 | 4 |
| 5 | 16 | 4 | yes | 8 | 5 |
| 6 | 8 | 5 | yes | 4 | 6 |
| 7 | 4 | 6 | yes | 2 | 7 |
| 8 | 2 | 7 | no (`7 < 7` is false) | 2 | 7 |

The loop ended with `value` equal to 2, not 1, so the function returns `-1`.

**Time complexity:** O(m), where m is `maxSteps`: the guard bounds the loop, so it can never run more than m trips (fewer when 1 is reached sooner).

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** A start of 1 returns 0. `maxSteps = 0` gives 0 for a start of 1 and `-1` for anything else. The two parts of the condition use `&&` because **both** must be true to keep going.

**Additional test:** `stepsToReachOne(27, 200)` returns `111` (also asserted in the code above).

### Solution 34: Smallest Factor

```js
const assert = require('node:assert/strict');

function smallestFactor(n) {
  for (let candidate = 2; candidate < n; candidate++) {
    if (n % candidate === 0) {
      return candidate;
    }
  }
  return n;
}

assert.equal(smallestFactor(15), 3);
assert.equal(smallestFactor(49), 7);
assert.equal(smallestFactor(13), 13); // a number with no smaller divisor
assert.equal(smallestFactor(2), 2); // edge case: the loop never runs
assert.equal(smallestFactor(91), 7); // additional test
console.log('Solution 34: all tests passed');
```

**Approach:** The candidates are tried in increasing order, so the first one that divides `n` is the smallest, and `return` leaves immediately. If the loop ends without a hit, no number between 2 and `n - 1` divides `n`, and the smallest divisor greater than 1 is `n` itself.

**Dry run:** the call `smallestFactor(35)`.

| Check | `candidate` | `35 % candidate` | divides? | What happens |
|---|---|---|---|---|
| 1 | 2 | 1 | no | go on |
| 2 | 3 | 2 | no | go on |
| 3 | 4 | 3 | no | go on |
| 4 | 5 | 0 | yes | `return 5` |

**Time complexity:** O(n) in the worst case, where n is the input number (a prime needs n - 2 trips). It is much faster when a small divisor exists.

**Space complexity:** O(1) auxiliary. One candidate box.

**Edge cases:** `n = 2` and `n = 3` never enter the loop body and return themselves. A prime such as 13 runs the whole loop.

#### Improved approach: Stop at the square root

```js
const assert = require('node:assert/strict');

function smallestFactorFast(n) {
  for (let candidate = 2; candidate * candidate <= n; candidate++) {
    if (n % candidate === 0) {
      return candidate;
    }
  }
  return n;
}

assert.equal(smallestFactorFast(15), 3);
assert.equal(smallestFactorFast(49), 7);
assert.equal(smallestFactorFast(13), 13);
assert.equal(smallestFactorFast(2), 2);
assert.equal(smallestFactorFast(4), 2);
assert.equal(smallestFactorFast(1000003), 1000003); // a large prime: about 1000 trips instead of a million
assert.equal(smallestFactorFast(1000001), 101);
console.log('Solution 34 (square root): all tests passed');
```

**Dry run:** the call `smallestFactorFast(13)`.

| Check | `candidate` | `candidate * candidate` | `<= 13`? | What happens |
|---|---|---|---|---|
| 1 | 2 | 4 | yes | `13 % 2` is 1, go on |
| 2 | 3 | 9 | yes | `13 % 3` is 1, go on |
| 3 | 4 | 16 | no | loop ends, `return 13` |

**Trade-offs:** If `n` has a divisor `d` larger than its square root, then `n / d` is another divisor that is **smaller** than the square root. So the smallest divisor, if there is one other than `n`, is never larger than the square root, and checking beyond it is wasted work. This turns O(n) into O(sqrt(n)): for a prime near a million, about 1000 trips instead of a million. The condition `candidate * candidate <= n` avoids computing a square root.

**Additional test:** `smallestFactor(91)` returns `7` (also asserted in the code above).

### Solution 35: Longest Run

```js
const assert = require('node:assert/strict');

function longestRun(text) {
  let best = 0;
  let current = 0;
  for (let position = 0; position < text.length; position++) {
    if (position > 0 && text[position] === text[position - 1]) {
      current = current + 1;
    } else {
      current = 1;
    }
    if (current > best) {
      best = current;
    }
  }
  return best;
}

assert.equal(longestRun('aabbbcc'), 3);
assert.equal(longestRun('abc'), 1);
assert.equal(longestRun(''), 0); // edge case: no characters
assert.equal(longestRun('zzzz'), 4); // additional test: one run is the whole text
assert.equal(longestRun('abbbba'), 4);
console.log('Solution 35: all tests passed');
```

**Approach:** Each position decides whether a run continues. If the character equals the one before it, `current` grows by 1. Otherwise a new run starts, so `current` goes back to 1. The condition `position > 0` guards the very first character, which has no previous one, and starts the first run. After each update, `best` keeps the largest `current` ever seen. `best` and `current` are two different pieces of memory: `current` is forgotten at every new run, `best` is not.

**Dry run:** the call `longestRun('aabbb')`.

| Check | `position` | `text[position]` | same as previous? | `current` after | `best` after |
|---|---|---|---|---|---|
| 1 | 0 | `a` | no previous | 1 | 1 |
| 2 | 1 | `a` | yes | 2 | 2 |
| 3 | 2 | `b` | no | 1 | 2 |
| 4 | 3 | `b` | yes | 2 | 2 |
| 5 | 4 | `b` | yes | 3 | 3 |
| 6 | 5 | (`5 < 5` is false) | | 3 | 3 |

**Time complexity:** O(n), where n is the length of `text`: one pass.

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** The empty string never enters the loop, so `best` stays 0. A text with no repeats returns 1. A longest run at the very end is still counted because `best` is updated on every trip.

**Additional test:** `longestRun('zzzz')` returns `4` (also asserted in the code above).

### Solution 36: Threes and Fives, Fewer Steps

```js
const assert = require('node:assert/strict');

function sumOfThreesAndFivesStepped(limit) {
  let total = 0;
  for (let multiple = 3; multiple < limit; multiple += 3) {
    total = total + multiple;
  }
  for (let multiple = 5; multiple < limit; multiple += 5) {
    total = total + multiple;
  }
  for (let multiple = 15; multiple < limit; multiple += 15) {
    total = total - multiple; // these were added by both loops above
  }
  return total;
}

// The one-number-at-a-time version from Problem 23, used here to check the stepped version.
function sumOfThreesAndFivesPlain(limit) {
  let total = 0;
  for (let number = 1; number < limit; number++) {
    if (number % 3 === 0 || number % 5 === 0) {
      total = total + number;
    }
  }
  return total;
}

assert.equal(sumOfThreesAndFivesStepped(10), 23);
assert.equal(sumOfThreesAndFivesStepped(16), 60);
assert.equal(sumOfThreesAndFivesStepped(0), 0); // edge case: all three loops run zero times
assert.equal(sumOfThreesAndFivesStepped(1000), 233168); // additional test
for (let limit = 0; limit <= 60; limit++) {
  assert.equal(sumOfThreesAndFivesStepped(limit), sumOfThreesAndFivesPlain(limit));
}
console.log('Solution 36: all tests passed');
```

**Approach:** Each loop jumps straight from one multiple to the next. The first two loops together add every multiple of 3 and every multiple of 5. A number that is a multiple of **both** (a multiple of 15) appears in both lists, so it has been added twice. The third loop subtracts it once, leaving it counted exactly once. All three loops use `< limit` so that `limit` itself is never included.

**Dry run:** the call `sumOfThreesAndFivesStepped(16)`. Each row is one whole loop.

| Loop | Counter values (all below 16) | What it does to `total` | `total` after the loop |
|---|---|---|---|
| step 3 | 3, 6, 9, 12, 15 | adds each: 3 + 6 + 9 + 12 + 15 | 45 |
| step 5 | 5, 10, 15 | adds each: 5 + 10 + 15 | 75 |
| step 15 | 15 | subtracts 15 | 60 |

**Time complexity:** O(limit): about `limit / 3 + limit / 5 + limit / 15`, which is 60 % of the `limit` trips that Problem 23 needs. The gain is modest because the work is still proportional to `limit`.

**Space complexity:** O(1) auxiliary. Two boxes at a time.

**Edge cases:** For `limit <= 3` all loops are skipped (the first condition `3 < limit` fails) and the answer is 0. Forgetting the third loop gives a total that is too big by the sum of the multiples of 15 (for 16: 75 instead of 60).

**Additional test:** `sumOfThreesAndFivesStepped(1000)` returns `233168` (also asserted in the code above). The loop at the end checks the stepped version against the plain version for every limit from 0 to 60.

### Solution 37: Count the Words

```js
const assert = require('node:assert/strict');

function countWordsInText(text) {
  let count = 0;
  let insideWord = false;
  for (let position = 0; position < text.length; position++) {
    if (text[position] === ' ') {
      insideWord = false;
    } else if (insideWord === false) {
      count = count + 1;
      insideWord = true;
    }
  }
  return count;
}

assert.equal(countWordsInText('hello world'), 2);
assert.equal(countWordsInText('  many   spaces here '), 3);
assert.equal(countWordsInText(''), 0);
assert.equal(countWordsInText('   '), 0); // edge case: spaces only
assert.equal(countWordsInText('one'), 1); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** The boolean `insideWord` is the loop's **memory** of what happened on the previous trips. A space ends any word (`insideWord = false`). A non-space character matters only at the moment a word **starts**, when `insideWord` is still `false`; that is when the count goes up and the flag becomes `true`. The remaining letters of the same word find the flag already `true` and do nothing. Words are counted at their first letter, so extra spaces in the middle, at the start or at the end change nothing.

**Dry run:** the call `countWordsInText('a  bc')` (`a`, two spaces, `bc`).

| Check | `position` | Character | Case | `insideWord` after | `count` after |
|---|---|---|---|---|---|
| 1 | 0 | `a` | non-space, flag was false: new word | true | 1 |
| 2 | 1 | `' '` | space | false | 1 |
| 3 | 2 | `' '` | space | false | 1 |
| 4 | 3 | `b` | non-space, flag was false: new word | true | 2 |
| 5 | 4 | `c` | non-space, flag already true | true | 2 |
| 6 | 5 | (`5 < 5` is false) | | true | 2 |

**Time complexity:** O(n), where n is the length of `text`: one pass.

**Space complexity:** O(1) auxiliary. A counter, a flag and a position.

**Edge cases:** The empty string and a text of spaces return 0. A text with no spaces is one word. Counting spaces plus one would fail on all the spacing cases.

**Additional test:** `countWordsInText('one')` returns `1` (also asserted in the code above).

### Solution 38: Capitalize Each Word

```js
const assert = require('node:assert/strict');

function capitalizeWords(text) {
  let result = '';
  for (let position = 0; position < text.length; position++) {
    const startsWord = position === 0 || text[position - 1] === ' ';
    if (startsWord) {
      result = result + text[position].toUpperCase();
    } else {
      result = result + text[position];
    }
  }
  return result;
}

assert.equal(capitalizeWords('hello big world'), 'Hello Big World');
assert.equal(capitalizeWords(' a b'), ' A B');
assert.equal(capitalizeWords(''), ''); // edge case
assert.equal(capitalizeWords('x'), 'X');
assert.equal(capitalizeWords('already Fine'), 'Already Fine'); // additional test: other characters stay as they are
console.log('Solution 38: all tests passed');
```

**Approach:** Whether a character starts a word depends on the character **before** it, so each trip looks one position back: `text[position - 1]`. At position 0 there is no previous character (`text[-1]` would be `undefined`), so the test `position === 0` comes first, and because `||` stops as soon as its left side is true, the look-back is never made at position 0. The new text is built one character at a time: capitalised for a word start, copied otherwise.

**Dry run:** the call `capitalizeWords('hi you')`.

| Check | `position` | `text[position]` | starts a word? | `result` after |
|---|---|---|---|---|
| 1 | 0 | `h` | yes (position 0) | `'H'` |
| 2 | 1 | `i` | no | `'Hi'` |
| 3 | 2 | `' '` | no (previous is `i`) | `'Hi '` |
| 4 | 3 | `y` | yes (previous is a space) | `'Hi Y'` |
| 5 | 4 | `o` | no | `'Hi Yo'` |
| 6 | 5 | `u` | no | `'Hi You'` |
| 7 | 6 | (`6 < 6` is false) | | `'Hi You'` |

**Time complexity:** O(n), where n is the length of `text`: one pass.

**Space complexity:** O(n) for the new string. Auxiliary space beyond it is O(1).

**Edge cases:** The empty string returns `''`. A leading space is copied (capitalising a space changes nothing) and the next letter is capitalised. Letters already capital stay capital, and letters after the first are not lower-cased.

**Additional test:** `capitalizeWords('already Fine')` returns `'Already Fine'` (also asserted in the code above).

### Solution 39: Halve Until One

```js
const assert = require('node:assert/strict');

function halvingSteps(n) {
  let value = n;
  let steps = 0;
  while (value > 1) {
    value = Math.floor(value / 2);
    steps = steps + 1;
  }
  return steps;
}

assert.equal(halvingSteps(10), 3);
assert.equal(halvingSteps(1), 0); // edge case: already 1
assert.equal(halvingSteps(2), 1);
assert.equal(halvingSteps(1000000), 19); // additional test: a million needs only 19 trips
assert.equal(halvingSteps(1000000000), 29);
console.log('Solution 39: all tests passed');
```

**Approach:** The value shrinks by about half on every trip, so the loop condition `value > 1` is guaranteed to fail soon. `Math.floor` rounds down after each halving, so odd numbers stay whole numbers. The counter `steps` is the answer. The surprising part is the **size** of the answer: a loop that counts up to a million makes a million trips, but this one needs only 19.

**Dry run:** the call `halvingSteps(10)`.

| Check | `value` | `value > 1`? | `value` after | `steps` after |
|---|---|---|---|---|
| 1 | 10 | true | 5 | 1 |
| 2 | 5 | true | 2 | 2 |
| 3 | 2 | true | 1 | 3 |
| 4 | 1 | false | 1 | 3 |

**Time complexity:** O(log n), where n is the input number: each trip halves `value`, so about log base 2 of n trips are needed. A billion needs only 29.

**Space complexity:** O(1) auxiliary. Two boxes.

**Edge cases:** `n = 1` needs 0 steps. `n = 2` needs 1. Using `value > 0` as the condition is a bug: the loop would halve once more, from 1 to 0, and every answer would be one too high, because the target is 1, not 0.

**Additional test:** `halvingSteps(1000000)` returns `19` (also asserted in the code above).

### Solution 40: Fibonacci Until Big Enough

```js
const assert = require('node:assert/strict');

function firstFibonacciAtLeast(limit) {
  let previous = 1;
  let current = 1;
  while (current < limit) {
    const next = previous + current;
    previous = current;
    current = next;
  }
  return current;
}

assert.equal(firstFibonacciAtLeast(10), 13);
assert.equal(firstFibonacciAtLeast(1), 1); // edge case: the first term already qualifies
assert.equal(firstFibonacciAtLeast(2), 2);
assert.equal(firstFibonacciAtLeast(100), 144); // additional test
assert.equal(firstFibonacciAtLeast(1000000000), 1134903170);
console.log('Solution 40: all tests passed');
```

**Approach:** To step from the pair (`previous`, `current`) to the next pair, the sum has to be worked out **before** either box is overwritten: `next = previous + current`. Then `previous` takes the old `current`, and `current` takes `next`. The order of those two assignments matters: if `current` were overwritten first, the old value would be gone and `previous` would receive the wrong number.

**Dry run:** the call `firstFibonacciAtLeast(10)`.

| Check | `previous` | `current` | `current < 10`? | `next` | `previous` after | `current` after |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | true | 2 | 1 | 2 |
| 2 | 1 | 2 | true | 3 | 2 | 3 |
| 3 | 2 | 3 | true | 5 | 3 | 5 |
| 4 | 3 | 5 | true | 8 | 5 | 8 |
| 5 | 5 | 8 | true | 13 | 8 | 13 |
| 6 | 8 | 13 | false | | 8 | 13 |

**Time complexity:** O(log n), where n is `limit`: Fibonacci terms grow by a factor of about 1.6 each step, so reaching a billion takes only 44 trips.

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** A limit of 1 returns the first term, 1. A limit of 2 returns 2 (the third term). The three-box update is the same idea as swapping two boxes with a spare.

**Additional test:** `firstFibonacciAtLeast(100)` returns `144` (also asserted in the code above).

### Solution 41: Is Subsequence

```js
const assert = require('node:assert/strict');

function isSubsequence(small, big) {
  let matched = 0;
  for (let position = 0; position < big.length && matched < small.length; position++) {
    if (big[position] === small[matched]) {
      matched = matched + 1;
    }
  }
  return matched === small.length;
}

assert.equal(isSubsequence('ace', 'abcde'), true);
assert.equal(isSubsequence('aec', 'abcde'), false);
assert.equal(isSubsequence('', 'abc'), true); // edge case: nothing to find
assert.equal(isSubsequence('abc', ''), false); // edge case: nothing to look in
assert.equal(isSubsequence('b', 'b'), true);
assert.equal(isSubsequence('axc', 'ahbgdc'), false); // additional test
assert.equal(isSubsequence('abc', 'ahbgdc'), true);
console.log('Solution 41: all tests passed');
```

**Approach:** `matched` is a position in `small` that says "the next character I am waiting for". The loop walks along `big` exactly once. Every time the current character of `big` is the awaited one, `matched` moves on to wait for the next character. If all of `small` was found, in order, `matched` ends up equal to `small.length`. The loop condition has two parts: it also stops as soon as everything has been matched, because looking further would be wasted work.

**Dry run:** the call `isSubsequence('ace', 'abcde')`.

| Check | `position` | `big[position]` | awaited `small[matched]` | match? | `matched` after |
|---|---|---|---|---|---|
| 1 | 0 | `a` | `a` | yes | 1 |
| 2 | 1 | `b` | `c` | no | 1 |
| 3 | 2 | `c` | `c` | yes | 2 |
| 4 | 3 | `d` | `e` | no | 2 |
| 5 | 4 | `e` | `e` | yes | 3 |
| 6 | 5 | (`5 < 5` is false) | | | 3 |

`matched` is 3, which equals `small.length`, so the answer is `true`.

**Time complexity:** O(n), where n is the length of `big`: a single pass.

**Space complexity:** O(1) auxiliary. Two position boxes.

**Edge cases:** An empty `small` makes `matched < small.length` false at once and returns `true`. An empty `big` with a non-empty `small` returns `false`. Characters of `small` must be found in order, which is why `'aec'` fails even though all three letters are in `'abcde'`.

**Additional test:** `isSubsequence('axc', 'ahbgdc')` returns `false` (also asserted in the code above).

### Solution 42: Guess the Number

```js
const assert = require('node:assert/strict');

function guessesNeeded(secret, maxNumber) {
  let low = 1;
  let high = maxNumber;
  let guesses = 0;
  while (low <= high) {
    const guess = Math.floor((low + high) / 2);
    guesses = guesses + 1;
    if (guess === secret) {
      return guesses;
    }
    if (guess < secret) {
      low = guess + 1;
    } else {
      high = guess - 1;
    }
  }
  return -1; // only reached when secret is outside 1..maxNumber
}

assert.equal(guessesNeeded(7, 10), 4);
assert.equal(guessesNeeded(5, 10), 1);
assert.equal(guessesNeeded(1, 1), 1); // edge case: only one possible number
assert.equal(guessesNeeded(1, 1000000), 19); // additional test: a million numbers, 19 guesses
assert.equal(guessesNeeded(11, 10), -1); // outside the range: the loop still ends
for (let secret = 1; secret <= 1000; secret++) {
  assert.ok(guessesNeeded(secret, 1000) <= 10); // never more than 10 guesses for 1000 numbers
}
console.log('Solution 42: all tests passed');
```

**Approach:** `low` and `high` are the smallest and largest numbers that are **still possible**. Guessing the middle rules out about half of them whatever the answer is: a guess that is too low throws away everything up to the guess, so `low = guess + 1`; a guess that is too high throws away everything from the guess upward, so `high = guess - 1`. The condition `low <= high` means "at least one number is still possible". If the secret is inside the range, a guess hits it before the range empties; the final `return -1` only protects against bad input, and keeps the loop from running for ever.

**Dry run:** the call `guessesNeeded(7, 10)`.

| Check | `low` | `high` | `guess` | `guesses` | What happens |
|---|---|---|---|---|---|
| 1 | 1 | 10 | 5 | 1 | too low: `low = 6` |
| 2 | 6 | 10 | 8 | 2 | too high: `high = 7` |
| 3 | 6 | 7 | 6 | 3 | too low: `low = 7` |
| 4 | 7 | 7 | 7 | 4 | correct: `return 4` |

**Time complexity:** O(log n), where n is `maxNumber`: the range halves on every trip. A million possible numbers need at most 20 guesses, while guessing 1, 2, 3, ... could need a million.

**Space complexity:** O(1) auxiliary. Four boxes.

**Edge cases:** `maxNumber = 1` needs exactly one guess. The first guess can be right immediately (`(5, 10)`). A secret outside the range ends the loop once the range is empty and returns `-1`. This halving idea is the heart of **binary search**, which you will meet again in the searching phase.

**Additional test:** `guessesNeeded(1, 1000000)` returns `19` (also asserted in the code above).

### Solution 43: Fast Power

```js
const assert = require('node:assert/strict');

function fastPower(base, exponent) {
  let result = 1;
  let currentBase = base;
  let remainingExponent = exponent;
  while (remainingExponent > 0) {
    if (remainingExponent % 2 === 1) {
      result = result * currentBase;
    }
    currentBase = currentBase * currentBase;
    remainingExponent = Math.floor(remainingExponent / 2);
  }
  return result;
}

assert.equal(fastPower(2, 10), 1024);
assert.equal(fastPower(5, 0), 1); // edge case: the loop never runs
assert.equal(fastPower(3, 13), 1594323);
assert.equal(fastPower(7, 1), 7);
assert.equal(fastPower(10, 15), 10 ** 15); // additional test, checked against the ** operator
for (let exponent = 0; exponent <= 15; exponent++) {
  assert.equal(fastPower(3, exponent), 3 ** exponent);
}
console.log('Solution 43: all tests passed');
```

**Approach:** Write the exponent in binary: for example 13 is `1101`, so `base^13 = base^8 * base^4 * base^1`. The loop looks at the exponent one binary digit at a time. `currentBase` takes the values `base^1`, `base^2`, `base^4`, `base^8`, ... (it is squared every trip). Whenever the lowest binary digit is 1 (the exponent is odd), that power of the base belongs in the answer, so it is multiplied into `result`. Halving the exponent moves on to the next binary digit. The inputs are copied into `currentBase` and `remainingExponent` so the loop does not change the parameters.

**Dry run:** the call `fastPower(3, 13)`.

| Check | `remainingExponent` | odd? | `result` after | `currentBase` after | `remainingExponent` after |
|---|---|---|---|---|---|
| 1 | 13 | yes | 1 * 3 = 3 | 9 | 6 |
| 2 | 6 | no | 3 | 81 | 3 |
| 3 | 3 | yes | 3 * 81 = 243 | 6561 | 1 |
| 4 | 1 | yes | 243 * 6561 = 1594323 | 43046721 | 0 |
| 5 | 0 | (loop ends) | 1594323 | | |

**Time complexity:** O(log e), where e is the exponent: it halves every trip, so there are about log base 2 of e trips (4 trips instead of 13 here; 20 instead of a million for an exponent of a million).

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** Exponent 0 returns 1. Exponent 1 takes one trip. The last squaring of `currentBase` is never used, which is harmless: with the constraint `base <= 10` and `exponent <= 15` the used values stay exact. For larger numbers, values beyond about 9 * 10^15 are no longer stored exactly by a JavaScript number.

**Additional test:** `fastPower(10, 15)` equals `10 ** 15` (also asserted in the code above).

### Solution 44: Best Time to Buy and Sell

```js
const assert = require('node:assert/strict');

function bestProfit(prices) {
  let best = 0;
  let lowest = Infinity;
  for (let day = 0; day < prices.length; day++) {
    const price = Number(prices[day]);
    if (price < lowest) {
      lowest = price;
    }
    const profitIfSoldToday = price - lowest;
    if (profitIfSoldToday > best) {
      best = profitIfSoldToday;
    }
  }
  return best;
}

assert.equal(bestProfit('715364'), 5);
assert.equal(bestProfit('654321'), 0);
assert.equal(bestProfit(''), 0); // edge case: no days
assert.equal(bestProfit('19'), 8); // additional test: a single rising pair
assert.equal(bestProfit('91'), 0); // selling must come after buying
assert.equal(bestProfit('2418'), 7);
console.log('Solution 44: all tests passed');
```

**Approach:** To know the best profit from selling **today**, you only need the cheapest price from the days up to and including today. So the loop remembers one number from the past, `lowest`, and never needs to look back at earlier days. `Infinity` as the starting value makes the first price count as the first `lowest`. `price - lowest` is zero or positive because `lowest` is never above today's price, and `best` keeps the largest such value. A trade that sells before it buys is impossible by construction: `lowest` only contains days up to today.

**Dry run:** the call `bestProfit('715364')`.

| Day | `price` | `lowest` after | `profitIfSoldToday` | `best` after |
|---|---|---|---|---|
| 0 | 7 | 7 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 |
| 2 | 5 | 1 | 4 | 4 |
| 3 | 3 | 1 | 2 | 4 |
| 4 | 6 | 1 | 5 | 5 |
| 5 | 4 | 1 | 3 | 5 |
| 6 | (`6 < 6` is false) | | | 5 |

**Time complexity:** O(n), where n is the number of days (the length of `prices`): one pass. Trying every pair of days would need about n squared trips.

**Space complexity:** O(1) auxiliary. Four boxes.

**Edge cases:** An empty string returns 0. Falling prices (`'654321'`) return 0. `'91'` returns 0 because the high price comes first and you cannot sell before you buy.

**Additional test:** `bestProfit('2418')` returns `7` (also asserted in the code above).

### Solution 45: Counting Valleys

```js
const assert = require('node:assert/strict');

function countValleys(path) {
  let level = 0;
  let valleys = 0;
  for (let position = 0; position < path.length; position++) {
    const levelBefore = level;
    if (path[position] === 'U') {
      level = level + 1;
    } else {
      level = level - 1;
    }
    if (levelBefore < 0 && level === 0) {
      valleys = valleys + 1;
    }
  }
  return valleys;
}

assert.equal(countValleys('UDDDUDUU'), 1);
assert.equal(countValleys('DUDU'), 2);
assert.equal(countValleys('UUDD'), 0); // a mountain is not a valley
assert.equal(countValleys(''), 0); // edge case
assert.equal(countValleys('DDUUDU'), 2); // additional test: two valleys, one deeper than the other
console.log('Solution 45: all tests passed');
```

**Approach:** The hiker's `level` is the loop's running memory: it goes up for `'U'` and down for `'D'`. A valley ends at the step that brings the level to 0 **from below**. Saving `levelBefore` before the step lets us ask both questions at once: "was I below sea level before this step" and "am I at sea level now". Counting at the **end** of a valley (and not at its start) is simpler, because the hike may finish in the middle of a valley, and an unfinished valley should not be counted.

**Dry run:** the call `countValleys('DDUUDU')`.

| Check | `position` | Step | `levelBefore` | `level` after | `valleys` after |
|---|---|---|---|---|---|
| 1 | 0 | `D` | 0 | -1 | 0 |
| 2 | 1 | `D` | -1 | -2 | 0 |
| 3 | 2 | `U` | -2 | -1 | 0 |
| 4 | 3 | `U` | -1 | 0 | 1 |
| 5 | 4 | `D` | 0 | -1 | 1 |
| 6 | 5 | `U` | -1 | 0 | 2 |
| 7 | 6 | (`6 < 6` is false) | | | 2 |

**Time complexity:** O(n), where n is the length of `path`: one pass.

**Space complexity:** O(1) auxiliary. Three boxes.

**Edge cases:** A path that stays at or above sea level has no valley. A path that ends below sea level (`'DD'`) has no *completed* valley and returns 0. The empty path returns 0.

**Additional test:** `countValleys('DDUUDU')` returns `2` (also asserted in the code above).

### Solution 46: Balanced Parentheses

```js
const assert = require('node:assert/strict');

function areParenthesesBalanced(text) {
  let open = 0;
  for (let position = 0; position < text.length; position++) {
    if (text[position] === '(') {
      open = open + 1;
    } else if (text[position] === ')') {
      open = open - 1;
      if (open < 0) {
        return false; // a ")" with nothing to close
      }
    }
  }
  return open === 0;
}

assert.equal(areParenthesesBalanced('(a(b)c)'), true);
assert.equal(areParenthesesBalanced(')('), false);
assert.equal(areParenthesesBalanced('(('), false);
assert.equal(areParenthesesBalanced(''), true); // edge case: nothing to match
assert.equal(areParenthesesBalanced('())('), false); // additional test: the counts are equal but the order is wrong
assert.equal(areParenthesesBalanced('abc'), true);
console.log('Solution 46: all tests passed');
```

**Approach:** `open` always says how many parentheses are open right now. A `(` opens one and a `)` closes one. Two different failures are possible. A `)` that arrives when `open` is already 0 would push the counter below 0: that is an unmatched closer, and it is detected **in the middle** of the text, so the function returns `false` at once. And `(` characters that are never closed leave `open` above 0 at the **end**, which only the final comparison catches. Counting only the totals would be wrong: `'())('` has two of each, yet it is not balanced.

**Dry run:** the call `areParenthesesBalanced('(a(b)c)')`.

| Check | `position` | Character | `open` after |
|---|---|---|---|
| 1 | 0 | `(` | 1 |
| 2 | 1 | `a` | 1 |
| 3 | 2 | `(` | 2 |
| 4 | 3 | `b` | 2 |
| 5 | 4 | `)` | 1 |
| 6 | 5 | `c` | 1 |
| 7 | 6 | `)` | 0 |
| 8 | 7 | (`7 < 7` is false) | 0 |

After the loop, `open === 0` is `true`.

**Time complexity:** O(n), where n is the length of `text`: one pass.

**Space complexity:** O(1) auxiliary. A counter and a position.

**Edge cases:** The empty text and text without parentheses are balanced. `')('` fails on its first character. `'(('` passes every check inside the loop and fails only at the final comparison.

**Additional test:** `areParenthesesBalanced('())(')` returns `false` (also asserted in the code above).

### Solution 47: Find the Pivot

```js
const assert = require('node:assert/strict');

function pivotIndex(digits) {
  let total = 0;
  for (let position = 0; position < digits.length; position++) {
    total = total + Number(digits[position]);
  }

  let leftSum = 0;
  for (let position = 0; position < digits.length; position++) {
    const digit = Number(digits[position]);
    const rightSum = total - leftSum - digit;
    if (leftSum === rightSum) {
      return position;
    }
    leftSum = leftSum + digit;
  }
  return -1;
}

assert.equal(pivotIndex('173656'), 3);
assert.equal(pivotIndex('123'), -1);
assert.equal(pivotIndex('1'), 0); // both sides of a single digit are empty
assert.equal(pivotIndex(''), -1); // edge case: no positions
assert.equal(pivotIndex('20'), 0); // additional test: the right side adds up to 0
assert.equal(pivotIndex('000'), 0); // the leftmost pivot is returned
console.log('Solution 47: all tests passed');
```

**Approach:** Comparing the sum on the left with the sum on the right at every position would mean adding up many digits again and again. Instead, the first loop works out the sum of **all** the digits once. In the second loop, `leftSum` is the sum of the digits already passed, so the right sum is whatever is left: `total - leftSum - digit` (the pivot digit itself is in neither side). The two loops run one after another, not inside each other, so every digit is visited twice in total. After a position has been tested, its digit is added to `leftSum` for the next position.

**Dry run:** the second loop of `pivotIndex('173656')`, where the first loop found `total = 28`.

| Check | `position` | `digit` | `leftSum` before | `rightSum` | Equal? | `leftSum` after |
|---|---|---|---|---|---|---|
| 1 | 0 | 1 | 0 | 28 - 0 - 1 = 27 | no | 1 |
| 2 | 1 | 7 | 1 | 28 - 1 - 7 = 20 | no | 8 |
| 3 | 2 | 3 | 8 | 28 - 8 - 3 = 17 | no | 11 |
| 4 | 3 | 6 | 11 | 28 - 11 - 6 = 11 | yes | `return 3` |

**Time complexity:** O(n), where n is the length of `digits`: two passes. Recomputing both sums at each position would take about n squared trips.

**Space complexity:** O(1) auxiliary. Four boxes.

**Edge cases:** The empty string has no position and returns `-1`. A single digit is always a pivot. Because the loop returns at the first match, the leftmost pivot is returned (`'000'` gives 0).

**Additional test:** `pivotIndex('20')` returns `0` (also asserted in the code above).

### Solution 48: Roman Numerals

```js
const assert = require('node:assert/strict');

function romanToNumber(numeral) {
  let total = 0;
  let previousValue = 0;
  for (let position = numeral.length - 1; position >= 0; position--) {
    const symbol = numeral[position];
    let value = 0;
    if (symbol === 'I') {
      value = 1;
    } else if (symbol === 'V') {
      value = 5;
    } else if (symbol === 'X') {
      value = 10;
    } else if (symbol === 'L') {
      value = 50;
    } else if (symbol === 'C') {
      value = 100;
    } else if (symbol === 'D') {
      value = 500;
    } else if (symbol === 'M') {
      value = 1000;
    }
    if (value < previousValue) {
      total = total - value;
    } else {
      total = total + value;
    }
    previousValue = value;
  }
  return total;
}

assert.equal(romanToNumber('LVIII'), 58);
assert.equal(romanToNumber('MCMXCIV'), 1994);
assert.equal(romanToNumber(''), 0); // edge case
assert.equal(romanToNumber('III'), 3);
assert.equal(romanToNumber('IX'), 9); // additional test: one subtraction
assert.equal(romanToNumber('MMMCMXCIX'), 3999);
console.log('Solution 48: all tests passed');
```

**Approach:** Going from the right, the symbol you processed just before is the one to the **right** of the current symbol, so `previousValue` answers the only question that matters: "is this symbol smaller than the one after it?" If it is, it is part of a subtractive pair such as `IV` and is subtracted; otherwise it is added. Going left to right would need to look one position ahead and handle the last symbol specially. The `if / else if` chain turns a symbol into its value; `value` starts at 0 and is replaced by the right number.

**Dry run:** the call `romanToNumber('MCMXCIV')`, processed from the right.

| Check | `position` | `symbol` | `value` | vs `previousValue` | `total` after |
|---|---|---|---|---|---|
| 1 | 6 | `V` | 5 | 5 >= 0: add | 5 |
| 2 | 5 | `I` | 1 | 1 < 5: subtract | 4 |
| 3 | 4 | `C` | 100 | 100 >= 1: add | 104 |
| 4 | 3 | `X` | 10 | 10 < 100: subtract | 94 |
| 5 | 2 | `M` | 1000 | 1000 >= 10: add | 1094 |
| 6 | 1 | `C` | 100 | 100 < 1000: subtract | 994 |
| 7 | 0 | `M` | 1000 | 1000 >= 100: add | 1994 |
| 8 | -1 | (`-1 >= 0` is false) | | | 1994 |

**Time complexity:** O(n), where n is the length of `numeral`: one pass, and at most seven comparisons per symbol, which is a constant.

**Space complexity:** O(1) auxiliary. A few boxes.

**Edge cases:** The empty string returns 0. A repeated symbol (`III`) never triggers a subtraction because equal values are not smaller (`1 < 1` is false). The input is assumed to be a valid numeral.

**Additional test:** `romanToNumber('MMMCMXCIX')` returns `3999` (also asserted in the code above).

### Solution 49: Excel Column Number

```js
const assert = require('node:assert/strict');

function columnNumber(label) {
  const alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  let number = 0;
  for (let position = 0; position < label.length; position++) {
    const letterValue = alphabet.indexOf(label[position]) + 1;
    number = number * 26 + letterValue;
  }
  return number;
}

assert.equal(columnNumber('A'), 1);
assert.equal(columnNumber('AB'), 28);
assert.equal(columnNumber('ZY'), 701);
assert.equal(columnNumber('Z'), 26); // edge case: the last single letter
assert.equal(columnNumber('AA'), 27); // additional test: the first two-letter column
assert.equal(columnNumber('ZZ'), 702);
assert.equal(columnNumber('XFD'), 16384);
console.log('Solution 49: all tests passed');
```

**Approach:** Reading `345` left to right is `((0 * 10 + 3) * 10 + 4) * 10 + 5`: each new digit pushes the number so far one place to the left and adds itself. Column names work the same way with 26 symbols instead of 10. `alphabet.indexOf(letter)` gives 0 for `A`, so adding 1 gives the value 1 to 26. Note that this system has no zero symbol, which is why `Z` is 26 and `AA` is 27 (`1 * 26 + 1`).

**Dry run:** the call `columnNumber('ABC')`.

| Check | `position` | Letter | `letterValue` | `number` after |
|---|---|---|---|---|
| 1 | 0 | `A` | 1 | 0 * 26 + 1 = 1 |
| 2 | 1 | `B` | 2 | 1 * 26 + 2 = 28 |
| 3 | 2 | `C` | 3 | 28 * 26 + 3 = 731 |
| 4 | 3 | (`3 < 3` is false) | | 731 |

**Time complexity:** O(n), where n is the length of `label`: one pass (the lookup in a 26-character string takes at most 26 steps, a constant).

**Space complexity:** O(1) auxiliary. A constant string and two boxes.

**Edge cases:** A single letter returns its own value. `ZZ` is 702 and `AAA` is 703, the first three-letter column. The empty string would return 0, though the constraints promise at least one letter.

**Additional test:** `columnNumber('XFD')` returns `16384`, the number of the last column in a modern spreadsheet (also asserted in the code above).

### Solution 50: Card Number Check

```js
const assert = require('node:assert/strict');

function passesCardCheck(digits) {
  let sum = 0;
  let doubleThisOne = false;
  for (let position = digits.length - 1; position >= 0; position--) {
    let digit = Number(digits[position]);
    if (doubleThisOne) {
      digit = digit * 2;
      if (digit > 9) {
        digit = digit - 9;
      }
    }
    sum = sum + digit;
    doubleThisOne = !doubleThisOne;
  }
  return sum % 10 === 0;
}

assert.equal(passesCardCheck('79927398713'), true);
assert.equal(passesCardCheck('79927398710'), false);
assert.equal(passesCardCheck('0'), true); // edge case: a total of 0 is divisible by 10
assert.equal(passesCardCheck('1230'), true); // additional test
assert.equal(passesCardCheck('59'), true); // a doubled 5 is 10, which becomes 1
assert.equal(passesCardCheck('4539578763621486'), true);
assert.equal(passesCardCheck('4539578763621487'), false);
console.log('Solution 50: all tests passed');
```

**Approach:** Walking from the right, the digits alternate: not doubled, doubled, not doubled, and so on. A boolean flag that starts as `false` and flips with `!` at the end of every trip gives exactly that pattern. A doubled digit above 9 has two digits (like 16), and subtracting 9 is the same as adding those two digits together (16 gives 1 + 6 = 7). The check passes when the total is a multiple of 10. The box `digit` is a `let` because it may be replaced by the doubled value.

**Dry run:** the call `passesCardCheck('1230')`.

| Check | `position` | `doubleThisOne` | Digit | Counted as | `sum` after |
|---|---|---|---|---|---|
| 1 | 3 | false | 0 | 0 | 0 |
| 2 | 2 | true | 3 | 6 | 6 |
| 3 | 1 | false | 2 | 2 | 8 |
| 4 | 0 | true | 1 | 2 | 10 |
| 5 | -1 | (`-1 >= 0` is false) | | | 10 |

After the loop, `10 % 10 === 0` is `true`.

**Time complexity:** O(n), where n is the number of digits: one pass.

**Space complexity:** O(1) auxiliary. A sum, a flag, a position and a digit.

**Edge cases:** A single `'0'` has a sum of 0 and passes. A doubled 5 is 10, which becomes 1 after subtracting 9 (`'59'` gives `9 + 1 = 10`). Changing one digit of a valid number, as in `'79927398710'`, makes the check fail, which is the whole purpose of the check.

**Additional test:** `passesCardCheck('1230')` returns `true` (also asserted in the code above).
