# Searching and Filtering Arrays: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 3** · **Level 2**
> **Prerequisites:** [Array Traversal and Mutation](../01-array-traversal-and-mutation/lesson.md) (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Write by hand the scans behind `includes`, `indexOf`, `find`, `findIndex`, `some`, `every` and `filter`, and say what each returns when nothing matches.
- Write a **predicate** (a yes or no function about one element) and pass it to your own functions and to the built-in methods.
- Find the first, the last, the nth and every match, and stop a scan as soon as the answer is known.
- Keep a best-so-far value (largest, smallest, runner-up, top three) and apply a clear rule for ties.
- Search arrays of objects by one or several fields, and change a found object through the result.
- Keep or remove elements by a rule without changing the original array unless the task asks for it.
- Count the checks a search makes, and say when `find` beats `filter`.

## The concept in brief

A **linear search** looks at the slots one after another. Questions about the **first** match, **any** match or **all** elements can stop early, so the final answer goes **after** the loop and a `return` inside the loop means "the answer is known now". Questions about **all** matches, a **count** or the **best** value must see every element. A **predicate** is a function that answers `true` or `false` about one element; handing it to a loop lets the same loop answer many questions. "Not found" is `-1` for a position, `undefined` for an element, `false` for a yes or no, `[]` for a list, and it must be tested explicitly. The [lesson](./lesson.md) builds each idea from the beginning.

## Syntax and important rules

```text
for (let index = 0; index < items.length; index++)        forward scan
for (let index = items.length - 1; index >= 0; index--)   backward scan: the first hit is the last match
rule(items[index])                                        call a predicate with parentheses
findWithRule(items, isBig)                                pass a predicate WITHOUT parentheses
```

| Question | Built-in | Returns (nothing matched) | Hand-written shape |
|---|---|---|---|
| exact value present? | `includes(v)` | `false` | `return true` inside, `return false` after |
| position of an exact value | `indexOf(v)` | `-1` | `return index` inside, `return -1` after |
| first element fitting a rule | `find(rule)` | `undefined` | `return items[index]` inside |
| position of that element | `findIndex(rule)` | `-1` | `return index` inside |
| any fits / all fit | `some(rule)` / `every(rule)` | `false` / `true` | stop at first fit / first non-fit |
| all that fit | `filter(rule)` | `[]` | push into a new array |
| largest, smallest, count | no built-in | | a variable updated in the loop |

Rules that apply to every problem:

- **Never put the "nothing found" `return` inside the loop's `else`.** One mismatch says nothing about the other elements.
- **Start a best-so-far from the first element**, after checking for an empty array, never from `0`.
- **Test results explicitly:** `=== -1`, `!== -1`, `=== undefined`. Position `0` is a real answer.
- `>` keeps the earliest of equal values; `>=` moves to the latest.
- Searching only reads the array. Unless a problem says "in place", leave the input unchanged and check that in your tests.
- Where a problem says "by hand", use a loop and not the built-in method it imitates.
- Tests: `assert.equal` for numbers, strings, booleans and `undefined`. `assert.deepEqual` for arrays and objects. `assert.equal(result, items[2])` checks that a function returned the very same object.

```js
const assert = require('node:assert/strict');
```

## Worked examples

### Worked Example 1: First Overdue Book

**Restate the task.** A library keeps each loan as an object with a `title` and the number of `daysOut`. Write `firstOverdueBook(books)`, which returns the **first** loan that has been out for more than 14 days, or `undefined` if there is none. Write the loop by hand.

**Inputs and output.** `books`: an array of objects (possibly empty). Result: one of those same objects, or `undefined`.

**Solve it by hand first.** Take `Atlas` (3 days), `Poems` (20), `Maths` (30). Check Atlas: 3 is not over 14, move on. Check Poems: 20 is over 14, so Poems is the answer, and Maths is never looked at. A loan of exactly 14 days is not overdue ("more than 14"). With no loans there is nothing to find.

**Plan in pseudocode.**

```text
for each index from the front:
    if books[index].daysOut > 14: return books[index]        (the answer is known)
return undefined                                             (every loan was checked)
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function firstOverdueBook(books) {
  for (let index = 0; index < books.length; index++) {
    if (books[index].daysOut > 14) {
      return books[index];
    }
  }
  return undefined;
}

const books = [
  { title: 'Atlas', daysOut: 3 },
  { title: 'Poems', daysOut: 20 },
  { title: 'Maths', daysOut: 30 },
];
assert.equal(firstOverdueBook(books), books[1]); // the very same object
assert.equal(firstOverdueBook([{ title: 'Atlas', daysOut: 14 }]), undefined);
assert.equal(firstOverdueBook([]), undefined);
console.log('firstOverdueBook works');
```

```output
firstOverdueBook works
```

**Trace of `firstOverdueBook(books)`.**

| Step | `index` | `books[index].daysOut` | Over 14? | Action |
|---|---|---|---|---|
| 1 | 0 | 3 | no | continue |
| 2 | 1 | 20 | yes | `return books[1]` |

**Why this shape?** The `return` inside the loop is the early exit, and `return undefined` after the loop is reached only when no loan passed. The first test uses `assert.equal` on objects, which passes only for the very same object, so it checks that we returned the loan itself and not a copy.

### Worked Example 2: Longest Word, First One Wins

**Restate the task.** Write `longestWord(words)`, which returns the longest word. When several words share the longest length, return the **first** of them. For an empty array return `undefined`.

**Solve it by hand first.** In `['pear', 'melon', 'grape', 'fig']` the lengths are 4, 5, 5, 3. `melon` and `grape` tie at 5, and `melon` comes first, so it wins. No stopping early is possible: a longer word may still appear at the very end, so every word must be seen.

**Plan in pseudocode.**

```text
if words is empty: return undefined
best = words[0]
for each later word: if its length is GREATER than best's length: best = that word
return best
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function longestWord(words) {
  if (words.length === 0) {
    return undefined;
  }
  let best = words[0];
  for (let index = 1; index < words.length; index++) {
    if (words[index].length > best.length) {
      best = words[index];
    }
  }
  return best;
}

assert.equal(longestWord(['pear', 'melon', 'grape', 'fig']), 'melon');
assert.equal(longestWord(['fig']), 'fig');
assert.equal(longestWord([]), undefined);
console.log('longestWord works');
```

```output
longestWord works
```

**Trace of the first call.**

| Step | `index` | `words[index]` | Longer than `best`? | `best` afterwards |
|---|---|---|---|---|
| start | | | | `'pear'` |
| 1 | 1 | `'melon'` | `5 > 4`: yes | `'melon'` |
| 2 | 2 | `'grape'` | `5 > 5`: no | `'melon'` |
| 3 | 3 | `'fig'` | `3 > 5`: no | `'melon'` |

**Why this shape?** Starting from `words[0]` keeps `best` a real element. The strict `>` is what makes the first of equal words win; with `>=` the answer would be `grape`.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C2, D2, D3 and G.
2. **Do the problems in order.** Problems 01 to 10 each use one idea; later ones combine them.
3. **For every problem:**
   - Read the description and examples. Work an example **by hand**: which elements does the scan look at, and where does it stop?
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one check per example, including the "nothing found" case and the empty array.
   - Write your code, run `node problem-01.js`, and read any error from the top.
   - Stuck? Open **Hint 1** only, then **Hint 2**. The third hint gives the idea but never the finished code.
   - After a passing version (or an honest attempt), open the solution and compare. Read its trace table and its complexity lines.
4. **Tick the Practice status boxes** as you go.
5. **Allowed tools.** Loops, `push`, `length`, `slice`, `splice` where a problem needs it, and arrow-function rules. The built-in search methods appear only in problems that name them; every problem that says "by hand" or gives no built-in permission expects a loop. `sort` is not needed anywhere.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Guest List Check | Beginner | `includes` by hand: early `return true`, `return false` after the loop |
| 2 | Find the Seat Number | Beginner | `indexOf` by hand and the `-1` answer |
| 3 | First Cheap Price | Beginner | first match with a fixed rule, `undefined` when none |
| 4 | Last Even Number | Beginner | backward scan, the first hit is the last match |
| 5 | Collect the Short Words | Beginner | `filter` by hand into a new array |
| 6 | Any Blank Entry | Beginner | `some` by hand with a small normalising step |
| 7 | All Readings Valid | Beginner | `every` by hand, stopping at the first failure, empty is `true` |
| 8 | Comparisons Until Found | Beginner | counting the checks of a linear search |
| 9 | Find With Any Rule | Beginner | a predicate passed as a parameter |
| 10 | Let find Do the Work | Beginner | built-in `find` with an arrow-function rule |
| 11 | First Negative Position | Beginner | built-in `findIndex` |
| 12 | Affordable Basket Verdict | Beginner | built-in `some` and `every` together, empty basket decided first |
| 13 | Last Position by Remembering | Beginner | forward scan that remembers the latest match |
| 14 | Names of the Adults | Beginner | `filter` then `map` on objects |
| 15 | Cheapest Product | Beginner | best-so-far on objects, returning the object |
| 16 | Fix the Cold Snap Search | Beginner | a minimum that starts at `0` |
| 17 | What Comes Back When Nothing Matches | Beginner | not-found answers of every built-in, empty arrays |
| 18 | Every Position of a Value | Beginner | collecting the positions of all matches |
| 19 | Silver Medal Score | Beginner | second highest where ties count separately |
| 20 | Latest Login of a User | Beginner | built-in `findLast` and an `undefined` result turned into `null` |
| 21 | Find From a Starting Point | Basic | scanning from a given start position |
| 22 | Pick the Nth Match | Basic | counting matches and stopping at the nth |
| 23 | Restock by Product Code | Basic | find an object, then change it through the result |
| 24 | Open Tickets for a Team | Basic | two conditions on objects, collecting one field |
| 25 | Look Up by Email | Basic | normalising both sides of a comparison, `null` when none |
| 26 | Last Best Day | Basic | position of the maximum with the last tie winning |
| 27 | Where the Order Breaks | Basic | comparing each element with the one before it |
| 28 | Not Yet Invited | Basic | a rule that is itself a search |
| 29 | Start at the First Big Order | Basic | `findIndex` combined with `slice` |
| 30 | Nearest Match to a Position | Basic | scanning outwards both ways, bounds checks, the left side wins ties |
| 31 | Autocomplete Suggestions | Intermediate | a filter that stops at a limit |
| 32 | Orders Containing an Item | Intermediate | searching inside an array stored in a field |
| 33 | Best Value Product | Intermediate | best by a computed measure, skipping invalid items |
| 34 | find Versus filter Work | Intermediate | wrapping a rule to count how often it runs |
| 35 | Enough Matches Yet | Intermediate | counting matches with an early exit |
| 36 | Next Free Ticket Number | Intermediate | a search inside a search, counting up |
| 37 | First Peak Position | Intermediate | comparing with both neighbours, boundary rules |
| 38 | Cancel the Latest Booking | Intermediate | backward search then removal in place |
| 39 | Smallest Room That Fits | Intermediate | filter and minimum in a single pass |
| 40 | Spot the Sequence | Intermediate | finding a pattern of consecutive elements |
| 41 | Days Until Warmer | Medium | a forward search from every position |
| 42 | Next Free Seat | Medium | a scan that wraps around the end |
| 43 | Podium Without Sorting | Medium | the top three in one pass |
| 44 | Query by Example | Medium | `filter` with `every` over the keys of a query |
| 45 | Duplicate and Missing ID | Medium | counting occurrences by scanning, per candidate |
| 46 | Remove Only the First Few | Medium | keeping by a rule plus a counter |
| 47 | Stop Early in a Sorted List | Medium | using order to end a linear search sooner |
| 48 | Packing List With Quantities | Medium | search and consume, one element per request |
| 49 | First Burst of Errors | Medium | scanning windows of a fixed size |
| 50 | Catalog Report | Medium | filter, best, find and every on one list of objects |

## Problems

### Problem 01: Guest List Check

- **Difficulty:** Beginner
- **Concepts:** `includes` by hand, early `return true`, `return false` after the loop
- **Problem description:** A party host keeps the guest list as an array of names. Fill in `isOnGuestList` so that it says whether a name is on the list. Write the loop yourself instead of calling `includes`, and stop looking as soon as you have seen the name.
- **Input:** `guests`, an array of strings (possibly empty); `name`, a string.
- **Output:** `true` if some guest equals `name`, otherwise `false`.
- **Constraints:** names are compared exactly, so capital letters matter.
- **Example:**

  ```text
  Input:  isOnGuestList(['Ana', 'Ben', 'Cy'], 'Ben')
  Output: true
  Input:  isOnGuestList(['Ana', 'Ben', 'Cy'], 'Zed')
  Output: false
  Input:  isOnGuestList([], 'Ana')
  Output: false
  ```

- **Explanation:** `'Ben'` is in slot 1, so the answer is `true` without looking at `'Cy'`. `'Zed'` is nowhere, so every slot is checked and the answer is `false`. An empty list has no guests.
- **Hints:**
  - **Hint 1:** One matching name is enough to answer "yes". What does that tell you about the rest of the list?
  - **Hint 2:** Walk the slots with an index loop and compare one slot with `name` on each trip. Think about where `return false` must go.
  - **Hint 3:** Inside the loop: if `guests[index] === name`, return `true`. Only after the loop has ended without a match, return `false`.
- **Starter code:**

  ```js
  function isOnGuestList(guests, name) {
    // TODO: return true as soon as a guest equals name; return false only after checking them all
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Find the Seat Number

- **Difficulty:** Beginner
- **Concepts:** `indexOf` by hand, position versus element, the `-1` answer
- **Problem description:** Guests sit in the order they arrive, and seats are numbered from 0. Fill in `seatNumberOf` so that it returns the seat number of `name`, or `-1` when the name is not on the list. If a name appears twice, return the first seat. Use a loop, not `indexOf`.
- **Input:** `guests`, an array of strings (possibly empty); `name`, a string.
- **Output:** a whole number: the position of the first match, or `-1`.
- **Constraints:** names are compared exactly.
- **Example:**

  ```text
  Input:  seatNumberOf(['Ana', 'Ben', 'Cy'], 'Cy')
  Output: 2
  Input:  seatNumberOf(['Ana', 'Ben', 'Cy'], 'Zed')
  Output: -1
  Input:  seatNumberOf(['Ana', 'Ben', 'Ana'], 'Ana')
  Output: 0
  ```

- **Explanation:** `'Cy'` is in slot 2. `'Zed'` is missing, which is reported as `-1` because no real position is negative. `'Ana'` is in slots 0 and 2, and the search stops at the first.
- **Hints:**
  - **Hint 1:** This time the answer is where the name is, not whether it is there.
  - **Hint 2:** In an index loop, the loop variable already is the position.
  - **Hint 3:** If `guests[index] === name`, return `index`. After the loop, return `-1`.
- **Starter code:**

  ```js
  function seatNumberOf(guests, name) {
    // TODO: return the position of the first guest equal to name, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: First Cheap Price

- **Difficulty:** Beginner
- **Concepts:** first match with a fixed rule, returning the element, `undefined`
- **Problem description:** A shopper scrolls through prices in the order they appear on the page and wants the **first** one that is strictly below their `limit`. Fill in `firstCheapPrice` so that it returns that price itself (not its position), or `undefined` if no price qualifies.
- **Input:** `prices`, an array of numbers (possibly empty); `limit`, a number.
- **Output:** a number taken from `prices`, or `undefined`.
- **Constraints:** a price of `0` is a real price and can be the answer.
- **Example:**

  ```text
  Input:  firstCheapPrice([12, 9, 4, 7], 8)
  Output: 4
  Input:  firstCheapPrice([12, 9], 5)
  Output: undefined
  Input:  firstCheapPrice([15, 0, 3], 5)
  Output: 0
  ```

- **Explanation:** In the first call, 12 and 9 are not below 8 and 4 is, so 4 is returned and 7 is never examined. In the second call nothing qualifies. In the third call the first price below 5 is 0, a valid answer.
- **Hints:**
  - **Hint 1:** The search can stop as soon as one price passes the rule.
  - **Hint 2:** Return `prices[index]`, the element. Decide what to return when the loop finishes with no match.
  - **Hint 3:** For each index: if `prices[index] < limit`, return `prices[index]`. After the loop, return `undefined`.
- **Starter code:**

  ```js
  function firstCheapPrice(prices, limit) {
    // TODO: return the first price below limit, or undefined
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Last Even Number

- **Difficulty:** Beginner
- **Concepts:** backward scan, early exit, last match
- **Problem description:** A scoreboard lists the points scored in the order they happened. Fill in `lastEvenNumber` so that it returns the **last** even number in the array. Scan from the back and stop at the first even number you meet. Return `undefined` when there is none.
- **Input:** `numbers`, an array of whole numbers (possibly empty, possibly negative).
- **Output:** the last even number, or `undefined`.
- **Constraints:** `0` counts as even. A number is even when `number % 2 === 0`.
- **Example:**

  ```text
  Input:  lastEvenNumber([3, 8, 5, 6, 7])
  Output: 6
  Input:  lastEvenNumber([1, 3, 5])
  Output: undefined
  Input:  lastEvenNumber([0, 5])
  Output: 0
  ```

- **Explanation:** From the back, 7 is odd and 6 is even, so 6 is the answer. The 8 earlier in the array is never looked at. In the last call, 5 is odd and 0 is even.
- **Hints:**
  - **Hint 1:** If you start from the end, which even number do you meet first?
  - **Hint 2:** Start the index at `numbers.length - 1`, count down, and keep going while `index >= 0` so slot 0 is checked too.
  - **Hint 3:** For each index from the back: if `numbers[index] % 2 === 0`, return `numbers[index]`. After the loop, return `undefined`.
- **Starter code:**

  ```js
  function lastEvenNumber(numbers) {
    // TODO: scan from the back and return the first even number you meet, or undefined
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Collect the Short Words

- **Difficulty:** Beginner
- **Concepts:** `filter` by hand, building a new array, a fixed rule
- **Problem description:** A chat app has room for short words only. Fill in `shortWords` so that it returns a **new** array holding the words whose length is at most `maxLength`, in their original order. Build it with a loop and `push` instead of calling `filter`. The input must not change.
- **Input:** `words`, an array of strings (possibly empty); `maxLength`, a whole number `>= 0`.
- **Output:** a new array of the qualifying words.
- **Constraints:** a word of exactly `maxLength` letters qualifies.
- **Example:**

  ```text
  Input:  shortWords(['tree', 'sun', 'mountain', 'sky'], 3)
  Output: ['sun', 'sky']
  Input:  shortWords(['tree', 'house'], 2)
  Output: []
  ```

- **Explanation:** Only `'sun'` and `'sky'` have 3 letters or fewer. In the second call no word qualifies, so the result is an empty array, not `undefined`.
- **Hints:**
  - **Hint 1:** You need somewhere to put the words you decide to keep.
  - **Hint 2:** This search cannot stop early, because any later word might qualify too.
  - **Hint 3:** Start `kept` as `[]`. For each index, if `words[index].length <= maxLength`, push `words[index]`. Return `kept` after the loop.
- **Starter code:**

  ```js
  function shortWords(words, maxLength) {
    // TODO: return a new array of the words with at most maxLength letters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Any Blank Entry

- **Difficulty:** Beginner
- **Concepts:** `some` by hand, early `return true`, `trim`
- **Problem description:** A sign-up form collects one text entry per field. Fill in `hasBlankEntry` so that it says whether **at least one** entry is blank. An entry is blank when it is empty or contains only spaces. Write the loop yourself and stop as soon as a blank entry is found.
- **Input:** `entries`, an array of strings (possibly empty).
- **Output:** `true` if any entry is blank, otherwise `false`.
- **Constraints:** `entry.trim()` returns the entry without spaces at both ends.
- **Example:**

  ```text
  Input:  hasBlankEntry(['Ana', '  ', 'Cy'])
  Output: true
  Input:  hasBlankEntry(['Ana', 'Ben'])
  Output: false
  Input:  hasBlankEntry([])
  Output: false
  ```

- **Explanation:** `'  '` is two spaces, which trim to `''`, so the answer is `true` at slot 1. No entry of the second list is blank. An empty list has no entries, so none can be blank.
- **Hints:**
  - **Hint 1:** "Is there at least one" can be answered as soon as the first blank entry shows up.
  - **Hint 2:** An entry is blank when its trimmed text equals `''`.
  - **Hint 3:** For each index: if `entries[index].trim() === ''`, return `true`. After the loop, return `false`.
- **Starter code:**

  ```js
  function hasBlankEntry(entries) {
    // TODO: return true as soon as an entry is blank (empty or only spaces)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: All Readings Valid

- **Difficulty:** Beginner
- **Concepts:** `every` by hand, stopping at the first failure, an empty array
- **Problem description:** A sensor must report values between `low` and `high`, both included. Fill in `allReadingsValid` so that it returns `true` only if **every** reading is inside that range. Write the loop yourself and stop at the first reading that is outside the range.
- **Input:** `readings`, an array of numbers (possibly empty); `low` and `high`, numbers with `low <= high`.
- **Output:** `true` or `false`.
- **Constraints:** an empty list of readings has no invalid reading, so it counts as valid.
- **Example:**

  ```text
  Input:  allReadingsValid([40, 55, 70], 0, 100)
  Output: true
  Input:  allReadingsValid([40, 120, 70], 0, 100)
  Output: false
  Input:  allReadingsValid([], 0, 100)
  Output: true
  ```

- **Explanation:** In the second call, 120 is above 100, so the function answers `false` there and never looks at 70. In the third call there is no counterexample, so the answer is `true`.
- **Hints:**
  - **Hint 1:** "All" is the opposite of "any": one bad reading is enough to answer.
  - **Hint 2:** Look for a failure inside the loop. Where should `return true` go?
  - **Hint 3:** For each index: if the reading is below `low` or above `high`, return `false`. After the loop, return `true`.
- **Starter code:**

  ```js
  function allReadingsValid(readings, low, high) {
    // TODO: return false at the first reading outside low..high; otherwise true
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Comparisons Until Found

- **Difficulty:** Beginner
- **Concepts:** counting the checks of a linear search, early exit
- **Problem description:** To see what a search costs, count its comparisons. Fill in `comparisonsUntilFound` so that it scans from the front, comparing each slot with `target`, and returns how many slots it examined. The scan stops at the first match, and that matching slot counts. If there is no match, every slot was examined.
- **Input:** `items`, an array (possibly empty); `target`, a value to look for with `===`.
- **Output:** a whole number from `0` to `items.length`.
- **Constraints:** do not use `indexOf`; keep a counter in the loop.
- **Example:**

  ```text
  Input:  comparisonsUntilFound(['a', 'b', 'c', 'd'], 'c')
  Output: 3
  Input:  comparisonsUntilFound(['a', 'b', 'c', 'd'], 'z')
  Output: 4
  Input:  comparisonsUntilFound([], 'a')
  Output: 0
  ```

- **Explanation:** `'c'` sits at position 2, so slots 0, 1 and 2 are examined: 3 comparisons. `'z'` is missing, so all 4 slots are examined. An empty array has nothing to examine.
- **Hints:**
  - **Hint 1:** The count grows by one every time you look at a slot, whether or not it matches.
  - **Hint 2:** Add 1 to the counter first, then compare, so the matching slot is included.
  - **Hint 3:** `comparisons` starts at 0. For each index: add 1, and if `items[index] === target` return `comparisons`. After the loop, return `comparisons`.
- **Starter code:**

  ```js
  function comparisonsUntilFound(items, target) {
    // TODO: return how many slots a front-to-back search examines
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Find With Any Rule

- **Difficulty:** Beginner
- **Concepts:** a predicate as a parameter, calling a function with parentheses, first match
- **Problem description:** Instead of one fixed rule, let the caller supply the rule. Fill in `findWithRule` so that it returns the first element for which `rule(element)` is `true`, or `undefined` if no element passes. `rule` is a function that takes one element and returns `true` or `false`. Write the loop by hand, without `find`.
- **Input:** `items`, an array (possibly empty); `rule`, a function from one element to a boolean.
- **Output:** the first passing element, or `undefined`.
- **Constraints:** call `rule` once per element, from the front, and stop at the first `true`.
- **Example:**

  ```text
  Input:  findWithRule([5, 12, 8, 20], (n) => n > 10)
  Output: 12
  Input:  findWithRule(['kiwi', 'plum'], (word) => word.length > 4)
  Output: undefined
  Input:  findWithRule(['kiwi', 'banana'], (word) => word.startsWith('b'))
  Output: 'banana'
  ```

- **Explanation:** The first call returns 12, the first number above 10. In the second call neither word has more than 4 letters. The same function answers all three questions because the rule changes, not the loop.
- **Hints:**
  - **Hint 1:** `rule` is a parameter that holds a function. Where did the fixed condition used to sit in your earlier loops?
  - **Hint 2:** Call the function with parentheses and pass it the current element: `rule(items[index])`.
  - **Hint 3:** For each index: if `rule(items[index])` is true, return `items[index]`. After the loop, return `undefined`.
- **Starter code:**

  ```js
  function findWithRule(items, rule) {
    // TODO: return the first element for which rule(element) is true, or undefined
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Let find Do the Work

- **Difficulty:** Beginner
- **Concepts:** built-in `find`, an arrow-function rule that uses an outside variable
- **Problem description:** After writing the loop yourself, use the built-in. Fill in `firstLongWord` so that it returns the first word that has at least `minLength` letters, using the array method `find`. If no word qualifies, return `undefined` (which is what `find` returns).
- **Input:** `words`, an array of strings (possibly empty); `minLength`, a whole number.
- **Output:** a word from the array, or `undefined`.
- **Constraints:** one expression with `find`; no loop.
- **Example:**

  ```text
  Input:  firstLongWord(['pen', 'table', 'chair'], 5)
  Output: 'table'
  Input:  firstLongWord(['pen', 'ink'], 5)
  Output: undefined
  Input:  firstLongWord([], 3)
  Output: undefined
  ```

- **Explanation:** `'table'` has 5 letters, so it is the first word that passes, and `'chair'` is never checked. In the other calls nothing passes.
- **Hints:**
  - **Hint 1:** `find` needs a rule: a function that takes one word and answers yes or no.
  - **Hint 2:** An arrow function can read `minLength` from the surrounding function, because it is written inside it.
  - **Hint 3:** Write the rule as a function of `word` that compares `word.length` with `minLength`, pass it to `words.find(...)`, and return what `find` gives back.
- **Starter code:**

  ```js
  function firstLongWord(words, minLength) {
    // TODO: return the first word with at least minLength letters, using find
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: First Negative Position

- **Difficulty:** Beginner
- **Concepts:** built-in `findIndex`, position versus element, `-1`
- **Problem description:** A bank statement lists amounts in order. Fill in `firstNegativePosition` so that it returns the **position** of the first negative amount, using the array method `findIndex`. When no amount is negative, return `-1`.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** a whole number: the position of the first negative number, or `-1`.
- **Constraints:** one expression with `findIndex`; no loop. `0` is not negative.
- **Example:**

  ```text
  Input:  firstNegativePosition([4, 9, -2, 7, -8])
  Output: 2
  Input:  firstNegativePosition([1, 2, 3])
  Output: -1
  Input:  firstNegativePosition([-1])
  Output: 0
  ```

- **Explanation:** The first negative number is `-2`, at position 2; the later `-8` does not matter. The second list has none. In the third list the answer is position `0`, which is a real position and different from `-1`.
- **Hints:**
  - **Hint 1:** `find` gives back an element. Which method gives back a position?
  - **Hint 2:** `findIndex` takes a rule function that answers yes or no for one element.
  - **Hint 3:** Pass `findIndex` a rule that checks whether its argument is below 0, and return the result as it is: `findIndex` already returns `-1` when nothing matches.
- **Starter code:**

  ```js
  function firstNegativePosition(numbers) {
    // TODO: return the position of the first negative number, or -1, using findIndex
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Affordable Basket Verdict

- **Difficulty:** Beginner
- **Concepts:** built-in `some` and `every` together, an empty array checked first
- **Problem description:** A shopping app labels a basket against the shopper's budget. Fill in `basketVerdict` so that it returns `'empty'` if the basket has no prices; `'all'` if **every** price is at most `budget`; `'none'` if **no** price is; and `'mixed'` otherwise. Use the array methods `some` and `every`.
- **Input:** `prices`, an array of numbers (possibly empty); `budget`, a number.
- **Output:** the string `'empty'`, `'all'`, `'none'` or `'mixed'`.
- **Constraints:** a price equal to `budget` is affordable.
- **Example:**

  ```text
  Input:  basketVerdict([3, 5, 9], 10)
  Output: 'all'
  Input:  basketVerdict([30, 50], 10)
  Output: 'none'
  Input:  basketVerdict([3, 50], 10)
  Output: 'mixed'
  Input:  basketVerdict([], 10)
  Output: 'empty'
  ```

- **Explanation:** Every price in the first basket fits; nothing in the second fits; in the third the 3 fits and the 50 does not. For an empty basket `every` says `true` and `some` says `false`, which would be mistaken for real answers, so the empty case is decided first.
- **Hints:**
  - **Hint 1:** There are four answers. Which one has to be settled first, and why?
  - **Hint 2:** `every(rule)` is `true` when no element fails the rule, and `some(rule)` is `true` when one passes. Write the rule once and reuse it.
  - **Hint 3:** If `prices.length` is 0, return `'empty'`. Otherwise: if every price fits, `'all'`; else if some price fits, `'mixed'`; else `'none'`.
- **Starter code:**

  ```js
  function basketVerdict(prices, budget) {
    // TODO: return 'empty', 'all', 'none' or 'mixed' using some and every
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Last Position by Remembering

- **Difficulty:** Beginner
- **Concepts:** a variable that remembers the latest match, a scan with no early exit
- **Problem description:** Problem 04 found the last match by scanning from the back. Here is the other way: scan from the **front** and remember the most recent match. Fill in `latestPositionOf` so that it returns the position of the **last** slot equal to `target`, or `-1` if there is none. Do not use `lastIndexOf`.
- **Input:** `items`, an array (possibly empty); `target`, a value compared with `===`.
- **Output:** a whole number: the last matching position, or `-1`.
- **Constraints:** this version must look at every slot; no early exit is possible.
- **Example:**

  ```text
  Input:  latestPositionOf([2, 7, 2, 9, 2], 2)
  Output: 4
  Input:  latestPositionOf([1, 2], 5)
  Output: -1
  Input:  latestPositionOf([3], 3)
  Output: 0
  ```

- **Explanation:** The value 2 appears at positions 0, 2 and 4, and the last is 4. In the second call it never appears. In the third call the only match is position 0.
- **Hints:**
  - **Hint 1:** Keep one variable for "the position of the latest match so far". What should it hold before the loop starts?
  - **Hint 2:** Each match **overwrites** that variable, so after the loop it holds the last one.
  - **Hint 3:** `lastSeen` starts at `-1`. For each index: if `items[index] === target`, set `lastSeen` to `index`. Return `lastSeen` after the loop.
- **Starter code:**

  ```js
  function latestPositionOf(items, target) {
    // TODO: scan from the front, remember the latest matching position, return it (or -1)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Names of the Adults

- **Difficulty:** Beginner
- **Concepts:** built-in `filter` then `map`, arrays of objects, a new array
- **Problem description:** A club keeps its members as objects with a `name` and an `age`. Fill in `adultNames` so that it returns the **names** (not the whole objects) of the members aged 18 or more, in the original order. Use `filter` and `map`. The input must not change.
- **Input:** `people`, an array of objects such as `{ name: 'Ana', age: 17 }` (possibly empty).
- **Output:** a new array of strings.
- **Constraints:** age 18 counts as an adult.
- **Example:**

  ```text
  Input:  adultNames([{ name: 'Ana', age: 17 }, { name: 'Ben', age: 30 }, { name: 'Cy', age: 18 }])
  Output: ['Ben', 'Cy']
  Input:  adultNames([{ name: 'Di', age: 5 }])
  Output: []
  ```

- **Explanation:** Ana (17) fails the age rule. Ben (30) and Cy (18) pass, and `map` turns each remaining person into a name. In the second call nobody passes, so the result is an empty array.
- **Hints:**
  - **Hint 1:** Two steps: first decide who stays, then decide what to report about them.
  - **Hint 2:** `filter` keeps whole objects that pass a rule. `map` replaces each element with something computed from it.
  - **Hint 3:** Chain two steps: keep the people aged 18 or more, then replace each kept person by their name.
- **Starter code:**

  ```js
  function adultNames(people) {
    // TODO: return the names of people aged 18 or more, using filter and map
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Cheapest Product

- **Difficulty:** Beginner
- **Concepts:** best so far on objects, comparing a field, returning the object
- **Problem description:** Fill in `cheapestProduct` so that it returns the product with the lowest `price`. Return the product **object itself**, not just its price. If two products share the lowest price, return the earlier one. For an empty array return `null`.
- **Input:** `products`, an array of objects such as `{ name: 'Pen', price: 3 }` (possibly empty).
- **Output:** one of the objects from the array, or `null`.
- **Constraints:** do not change the input. Prices are numbers.
- **Example:**

  ```text
  Input:  cheapestProduct([{ name: 'Pen', price: 3 }, { name: 'Ruler', price: 2 }, { name: 'Tape', price: 2 }])
  Output: { name: 'Ruler', price: 2 }   (the very same object that is in the array)
  Input:  cheapestProduct([])
  Output: null
  ```

- **Explanation:** Ruler and Tape both cost 2, and Ruler comes first, so Ruler is returned. An empty list has no cheapest product.
- **Hints:**
  - **Hint 1:** This is the "smallest number" scan again, except the best-so-far is a whole product and you compare their prices.
  - **Hint 2:** Handle the empty array first, then start the best-so-far from the first product, not from a made-up price.
  - **Hint 3:** `best = products[0]`. For each later index: if `products[index].price < best.price`, set `best = products[index]`. The strict `<` keeps the earlier product on a tie. Return `best`.
- **Starter code:**

  ```js
  function cheapestProduct(products) {
    // TODO: return the product object with the lowest price (earliest on ties), or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Fix the Cold Snap Search

- **Difficulty:** Beginner
- **Concepts:** best-so-far must start from an element, the empty array
- **Problem description:** `coldestReading` should return the lowest temperature in a list, but it returns `0` for `[4, 7, 2]` and for an empty list, because `0` is not one of the readings. Fix it so that it returns the lowest reading in the list, and `null` for an empty list.
- **Input:** `readings`, an array of numbers (possibly empty).
- **Output:** the lowest number in the array, or `null` if the array is empty.
- **Constraints:** the answer must be an element of the array; readings may be negative.
- **Example:**

  ```text
  Input:  coldestReading([4, 7, 2])
  Output: 2
  Input:  coldestReading([-3, -8, -1])
  Output: -8
  Input:  coldestReading([])
  Output: null
  ```

- **Explanation:** In `[4, 7, 2]` no reading is below `0`, so the made-up starting value wins and `0` is returned, though the correct answer is 2. With all-negative readings the buggy version happens to work, which is why such bugs survive testing.
- **Hints:**
  - **Hint 1:** Which values can the buggy version never return, however you change the readings?
  - **Hint 2:** The starting value must be a real reading. And what should happen when there are no readings?
  - **Hint 3:** If the array is empty, return `null`. Otherwise start `coldest` as `readings[0]` and scan from index 1, replacing `coldest` whenever a reading is lower.
- **Starter code:**

  ```js
  function coldestReading(readings) {
    // TODO: fix the bug. The starting value 0 is not one of the readings.
    let coldest = 0;
    for (let index = 0; index < readings.length; index++) {
      if (readings[index] < coldest) {
        coldest = readings[index];
      }
    }
    return coldest;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: What Comes Back When Nothing Matches

- **Difficulty:** Beginner
- **Concepts:** not-found answers of the built-in search methods, empty arrays, `every` on nothing
- **Problem description:** **Predict first**, on paper: when nothing equals `target`, what do `includes`, `indexOf`, `find`, `findIndex`, `some`, `every` and `filter` return? And for an empty list? Then fill in `answersFor`, which returns an object holding all seven answers. For the last five methods the rule is "the element equals `target`".
- **Input:** `items`, an array (possibly empty); `target`, a value.
- **Output:** an object with the keys `includes`, `indexOf`, `find`, `findIndex`, `some`, `every` and `filter`, holding what each method returns.
- **Constraints:** call each built-in method once; compare with `===`.
- **Example:**

  ```text
  Input:  answersFor([1, 2, 3], 9)
  Output: { includes: false, indexOf: -1, find: undefined, findIndex: -1, some: false, every: false, filter: [] }
  Input:  answersFor([], 9)
  Output: { includes: false, indexOf: -1, find: undefined, findIndex: -1, some: false, every: true, filter: [] }
  Input:  answersFor([5, 9, 9], 9)
  Output: { includes: true, indexOf: 1, find: 9, findIndex: 1, some: true, every: false, filter: [9, 9] }
  ```

- **Explanation:** For a missing target the yes or no tools say `false`, the position tools say `-1`, `find` says `undefined` and `filter` gives `[]`. `every` is `false` on a non-empty list because the first element fails, but `true` on an empty one: nothing breaks the rule.
- **Hints:**
  - **Hint 1:** Write your predictions as a table first, then compare them with the output.
  - **Hint 2:** The five rule-based methods need a function that compares an element with `target`. Write it once and reuse it.
  - **Hint 3:** Return an object literal with the seven keys. Each value is one call: the first two pass `target` itself, the other five pass your rule.
- **Starter code:**

  ```js
  function answersFor(items, target) {
    // TODO: return an object with the seven answers described above
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Every Position of a Value

- **Difficulty:** Beginner
- **Concepts:** collecting positions of all matches, a scan with no early exit
- **Problem description:** `indexOf` gives only the first position of a value. Fill in `positionsOf` so that it returns the positions of **all** slots equal to `target`, in increasing order. If the value does not appear, return an empty array.
- **Input:** `items`, an array (possibly empty); `target`, a value compared with `===`.
- **Output:** a new array of positions.
- **Constraints:** do not change `items`.
- **Example:**

  ```text
  Input:  positionsOf(['a', 'b', 'a', 'c', 'a'], 'a')
  Output: [0, 2, 4]
  Input:  positionsOf([1, 2], 5)
  Output: []
  Input:  positionsOf([7, 7], 7)
  Output: [0, 1]
  ```

- **Explanation:** `'a'` sits at positions 0, 2 and 4. The second call finds nothing. In the third call both slots match.
- **Hints:**
  - **Hint 1:** You are collecting several answers, so you need a place to store them as you go.
  - **Hint 2:** Any later slot may match too, so the scan cannot stop early. Store the **index**, not the element.
  - **Hint 3:** `positions = []`. For each index: if `items[index] === target`, push `index`. Return `positions`.
- **Starter code:**

  ```js
  function positionsOf(items, target) {
    // TODO: return a new array of every position where items[position] === target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Silver Medal Score

- **Difficulty:** Beginner
- **Concepts:** second-best in one pass, two best-so-far variables, ties count separately
- **Problem description:** In a contest, two players with the same top score both stand on the podium: one takes gold and the other silver. Fill in `silverMedalScore` so that it returns the score of the **second place**, counting equal scores separately. In `[90, 95, 95, 80]` the answer is 95, not 90. Return `null` if there are fewer than two scores. Make one pass; do not sort.
- **Input:** `scores`, an array of numbers (possibly empty, possibly negative).
- **Output:** a number, or `null`.
- **Constraints:** the input must not change.
- **Example:**

  ```text
  Input:  silverMedalScore([90, 95, 80])
  Output: 90
  Input:  silverMedalScore([90, 95, 95, 80])
  Output: 95
  Input:  silverMedalScore([70])
  Output: null
  ```

- **Explanation:** In the first list, 95 takes gold and 90 silver. In the second, both 95s are on the podium, so silver is 95. A single score has no second place.
- **Hints:**
  - **Hint 1:** Keep two boxes, `first` and `second`. When a new best arrives, what happens to the old best?
  - **Hint 2:** A score that does not beat `first` can still beat `second`, or fill an empty `second`. A score equal to `first` goes down this second route.
  - **Hint 3:** Start both boxes as `null`. For each score: if `first` is `null` or the score is above `first`, move `first` into `second` and store the score in `first`. Otherwise, if `second` is `null` or the score is above `second`, store it in `second`. Return `second`.
- **Starter code:**

  ```js
  function silverMedalScore(scores) {
    // TODO: return the second-place score (equal scores count separately), or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Latest Login of a User

- **Difficulty:** Beginner
- **Concepts:** built-in `findLast`, turning `undefined` into `null`, a falsy answer that is real
- **Problem description:** A security log lists logins in time order, each as an object `{ user, time }`. Fill in `latestLoginTime` so that it returns the `time` of the **latest** login of the given user, using the array method `findLast`, which works like `find` but starts from the back of the array. If the user never logged in, return `null`.
- **Input:** `logins`, an array of objects such as `{ user: 'ana', time: 900 }` in increasing time order (possibly empty); `user`, a string.
- **Output:** a number (the time), or `null`.
- **Constraints:** a time of `0` is a real time and must be returned as `0`, not `null`.
- **Example:**

  ```text
  Input:  latestLoginTime([{ user: 'ana', time: 900 }, { user: 'ben', time: 915 }, { user: 'ana', time: 1000 }], 'ana')
  Output: 1000
  Input:  latestLoginTime([{ user: 'ana', time: 900 }], 'zed')
  Output: null
  Input:  latestLoginTime([{ user: 'ana', time: 0 }], 'ana')
  Output: 0
  ```

- **Explanation:** Ana logged in twice and the later login, at 1000, is wanted. Zed never appears. In the third call the only login has time 0, which is a valid answer.
- **Hints:**
  - **Hint 1:** The latest login in a time-ordered list is nearest the end, so which method should you pick, `find` or `findLast`?
  - **Hint 2:** `findLast` returns the whole login object, or `undefined` when no login matches. The time is a field of that object.
  - **Hint 3:** Call `logins.findLast(...)` with a rule that compares `login.user` with `user`. If the result is `undefined`, return `null`; otherwise return its `time`. Compare with `undefined` explicitly, because a time of `0` is falsy.
- **Starter code:**

  ```js
  function latestLoginTime(logins, user) {
    // TODO: return the time of the user's latest login, using findLast, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Find From a Starting Point

- **Difficulty:** Basic
- **Concepts:** a scan that starts at a chosen position, "find next"
- **Problem description:** A text editor's "find next" button looks for the next occurrence **after** the one you are on. Fill in `findFrom` so that it returns the first position `p` with `p >= startIndex` and `items[p] === target`, or `-1` if there is none. Slots before `startIndex` are ignored. Do not use `indexOf`.
- **Input:** `items`, an array (possibly empty); `target`, a value compared with `===`; `startIndex`, a whole number `>= 0` that may be larger than the array.
- **Output:** a whole number: the matching position, or `-1`.
- **Constraints:** `startIndex` equal to a position means that slot is checked too.
- **Example:**

  ```text
  Input:  findFrom([4, 7, 4, 9], 4, 1)
  Output: 2
  Input:  findFrom([4, 7, 4, 9], 4, 3)
  Output: -1
  Input:  findFrom([4], 4, 5)
  Output: -1
  ```

- **Explanation:** Starting at position 1 skips the first 4, so the next 4 is at position 2. Starting at position 3 sees only the 9. A start beyond the end of the array has no slots to look at.
- **Hints:**
  - **Hint 1:** This is the plain position search with one change: where the loop begins.
  - **Hint 2:** The loop variable can start at `startIndex` instead of `0`. What happens to the test `index < items.length` when `startIndex` is already too big?
  - **Hint 3:** `for (let index = startIndex; index < items.length; index++)`: return `index` on a match. After the loop, return `-1`.
- **Starter code:**

  ```js
  function findFrom(items, target, startIndex) {
    // TODO: return the first matching position at or after startIndex, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Pick the Nth Match

- **Difficulty:** Basic
- **Concepts:** a predicate parameter, counting matches, stopping at the nth
- **Problem description:** Sometimes the first match is not enough: you want the second or third. Fill in `nthMatch` so that it returns the **nth** element (counting from 1) for which `rule(element)` is `true`, or `undefined` if fewer than `n` elements pass. Stop scanning as soon as the nth match is found.
- **Input:** `items`, an array (possibly empty); `rule`, a function from one element to a boolean; `n`, a whole number `>= 1`.
- **Output:** an element of `items`, or `undefined`.
- **Constraints:** call `rule` once per element at most, from the front.
- **Example:**

  ```text
  Input:  nthMatch([4, 9, 12, 15, 20, 7], (x) => x > 10, 2)
  Output: 15
  Input:  nthMatch([4, 9, 12, 15, 20, 7], (x) => x > 10, 4)
  Output: undefined
  Input:  nthMatch([], (x) => x > 10, 1)
  Output: undefined
  ```

- **Explanation:** The elements above 10 are 12, 15 and 20, in that order. The second is 15. There is no fourth. An empty array has no matches at all.
- **Hints:**
  - **Hint 1:** Keep a counter of how many matches you have seen so far.
  - **Hint 2:** Add to the counter only when the rule says `true`. Then compare the counter with `n`.
  - **Hint 3:** `matches = 0`. For each index: if `rule(items[index])`, add 1 to `matches`; if `matches === n`, return `items[index]`. After the loop, return `undefined`.
- **Starter code:**

  ```js
  function nthMatch(items, rule, n) {
    // TODO: return the nth element (counting from 1) that passes the rule, or undefined
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Restock by Product Code

- **Difficulty:** Basic
- **Concepts:** finding an object by a field, changing it through the result, reporting success
- **Problem description:** A shop stores products as objects with a `code` and a `stock` count. Fill in `restock` so that it finds the product with the given `code`, **adds `amount` to its `stock`**, and returns `true`. If no product has that code, return `false` and change nothing. The change happens to the product object that is in the array.
- **Input:** `products`, an array of objects such as `{ code: 'A1', stock: 3 }` (possibly empty); `code`, a string; `amount`, a whole number.
- **Output:** `true` if a product was updated, otherwise `false`.
- **Constraints:** product codes are unique.
- **Example:**

  ```text
  Input:  const products = [{ code: 'A1', stock: 3 }, { code: 'B2', stock: 0 }];  restock(products, 'B2', 5)
  Output: true, and products[1].stock is now 5
  Input:  restock(products, 'Z9', 1)
  Output: false, and no stock changed
  ```

- **Explanation:** The product `B2` is found at slot 1 and its stock goes from 0 to 5. `Z9` matches nothing, so the function reports `false`.
- **Hints:**
  - **Hint 1:** First find the product, then change it. The two jobs are separate.
  - **Hint 2:** Whether you find it with a loop or with `find`, you get the **same object** that is stored in the array, so changing a field of it changes the array's content.
  - **Hint 3:** Look for the product whose `code` equals `code`. If you find one, add `amount` to its `stock` and return `true`. If you reach the end without one, return `false`.
- **Starter code:**

  ```js
  function restock(products, code, amount) {
    // TODO: add amount to the stock of the product with this code and return true; false if none
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Open Tickets for a Team

- **Difficulty:** Basic
- **Concepts:** two conditions on objects, collecting one field of the matches
- **Problem description:** A help desk has tickets such as `{ id: 1, team: 'web', status: 'open' }`. Fill in `openTicketIds` so that it returns the `id` of every ticket that belongs to `team` **and** has the status `'open'`, in the original order. Do it in a single loop with `push`, without `filter`.
- **Input:** `tickets`, an array of ticket objects (possibly empty); `team`, a string.
- **Output:** a new array of ids (numbers).
- **Constraints:** do not change the tickets or the array.
- **Example:**

  ```text
  Input:  openTicketIds([
            { id: 1, team: 'web', status: 'open' },
            { id: 2, team: 'web', status: 'closed' },
            { id: 3, team: 'api', status: 'open' },
            { id: 4, team: 'web', status: 'open' },
          ], 'web')
  Output: [1, 4]
  Input:  same tickets, 'ops'
  Output: []
  ```

- **Explanation:** Ticket 2 is the right team but closed. Ticket 3 is open but belongs to another team. Only 1 and 4 satisfy both conditions. No ticket belongs to `'ops'`.
- **Hints:**
  - **Hint 1:** A ticket is wanted only when both facts are true at the same time.
  - **Hint 2:** Join the two comparisons with `&&`. What you store is the ticket's `id`, not the whole ticket.
  - **Hint 3:** `ids = []`. For each index: if `tickets[index].team === team` and `tickets[index].status === 'open'`, push `tickets[index].id`. Return `ids`.
- **Starter code:**

  ```js
  function openTicketIds(tickets, team) {
    // TODO: return the ids of the open tickets that belong to team
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Look Up by Email

- **Difficulty:** Basic
- **Concepts:** normalising both sides of a comparison, first match on a field, `null` when missing
- **Problem description:** Users type their email with stray spaces and random capitals, while the stored emails may also contain capitals. Fill in `findUserByEmail` so that it returns the first user object whose `email` equals the typed email once capitals and the spaces around the typed text are ignored. Return `null` when no user matches.
- **Input:** `users`, an array of objects such as `{ id: 1, email: 'ana@mail.com' }` (possibly empty); `typedEmail`, a string.
- **Output:** one of the user objects, or `null`.
- **Constraints:** `trim()` removes spaces at both ends; `toLowerCase()` lowercases a string.
- **Example:**

  ```text
  Input:  users = [{ id: 1, email: 'ana@mail.com' }, { id: 2, email: 'Ben@Mail.com' }]
          findUserByEmail(users, '  BEN@mail.COM ')
  Output: { id: 2, email: 'Ben@Mail.com' }   (the same object that is in the array)
  Input:  findUserByEmail(users, 'zed@mail.com')
  Output: null
  ```

- **Explanation:** After trimming and lowercasing, the typed text is `'ben@mail.com'`, which equals the lowercased email of user 2. Nobody has the email `zed@mail.com`.
- **Hints:**
  - **Hint 1:** Two strings can only be compared fairly when both are written the same way.
  - **Hint 2:** Prepare the typed email once, before the loop. Lowercase each stored email as you compare it.
  - **Hint 3:** `wanted = typedEmail.trim().toLowerCase()`. For each user: if `user.email.toLowerCase() === wanted`, return that user. After the loop, return `null`.
- **Starter code:**

  ```js
  function findUserByEmail(users, typedEmail) {
    // TODO: return the first user whose email matches ignoring capitals and outer spaces, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Last Best Day

- **Difficulty:** Basic
- **Concepts:** position of the maximum, tie rule with `>=`, empty array
- **Problem description:** A shop records its sales for each day. Fill in `lastBestDay` so that it returns the **position** of the day with the highest sales. If several days share the highest value, return the **latest** of them. For an empty array return `-1`.
- **Input:** `sales`, an array of numbers (possibly empty).
- **Output:** a whole number: a position in `sales`, or `-1`.
- **Constraints:** do not change the input.
- **Example:**

  ```text
  Input:  lastBestDay([5, 9, 3, 9, 2])
  Output: 3
  Input:  lastBestDay([4])
  Output: 0
  Input:  lastBestDay([])
  Output: -1
  ```

- **Explanation:** The highest value is 9, which appears at positions 1 and 3. The later one, position 3, is wanted. A single day is the best day, and an empty list has none.
- **Hints:**
  - **Hint 1:** Keep the **position** of the best day so far, not the value.
  - **Hint 2:** Comparing with `>` leaves the earlier of two equal days as the best. Which comparison lets an equal later day take over?
  - **Hint 3:** If the array is empty return `-1`. Otherwise `bestDay = 0`; for each index from 1: if `sales[index] >= sales[bestDay]`, set `bestDay = index`. Return `bestDay`.
- **Starter code:**

  ```js
  function lastBestDay(sales) {
    // TODO: return the position of the highest value (the last one on ties), or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Where the Order Breaks

- **Difficulty:** Basic
- **Concepts:** comparing each element with the one before it, first match by position
- **Problem description:** A list is supposed to be in non-decreasing order (each number at least as big as the one before it). Fill in `firstBreakPosition` so that it returns the position of the **first number that is smaller than the number just before it**, or `-1` if the list never goes down. Equal neighbours are fine.
- **Input:** `numbers`, an array of numbers (possibly empty or with one element).
- **Output:** a whole number: the position of the first drop, or `-1`.
- **Constraints:** stop scanning as soon as the first drop is found.
- **Example:**

  ```text
  Input:  firstBreakPosition([1, 3, 5, 4, 9])
  Output: 3
  Input:  firstBreakPosition([1, 2, 2, 3])
  Output: -1
  Input:  firstBreakPosition([9, 4])
  Output: 1
  ```

- **Explanation:** In the first list, 4 comes after 5, so the order breaks at position 3. In the second list the two 2s are equal, which is allowed. In the third list, 4 at position 1 is smaller than 9.
- **Hints:**
  - **Hint 1:** Each element is judged by looking one step back. Which element has nothing behind it?
  - **Hint 2:** Start the loop at index 1 and compare `numbers[index]` with `numbers[index - 1]`.
  - **Hint 3:** For each index from 1: if `numbers[index] < numbers[index - 1]`, return `index`. After the loop, return `-1`.
- **Starter code:**

  ```js
  function firstBreakPosition(numbers) {
    // TODO: return the position of the first number smaller than its predecessor, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Not Yet Invited

- **Difficulty:** Basic
- **Concepts:** `filter` with a rule that is itself a search, nested scans, cost
- **Problem description:** Everyone in a class should get an invitation. Fill in `notYetInvited` so that it returns, in their original order, the names from `everyone` who do **not** appear in the `invited` list. Use `filter` for the outer pass and `includes` inside the rule. Then think about how many checks this makes in the worst case.
- **Input:** `everyone`, an array of strings (possibly empty); `invited`, an array of strings (possibly empty).
- **Output:** a new array of strings.
- **Constraints:** do not change either input.
- **Example:**

  ```text
  Input:  notYetInvited(['Ana', 'Ben', 'Cy', 'Di'], ['Cy', 'Ana'])
  Output: ['Ben', 'Di']
  Input:  notYetInvited(['Ana'], [])
  Output: ['Ana']
  Input:  notYetInvited([], ['Ana'])
  Output: []
  ```

- **Explanation:** `'Ana'` and `'Cy'` are already invited, so only `'Ben'` and `'Di'` remain. With nobody invited, everybody remains. With nobody in the class, the result is empty.
- **Hints:**
  - **Hint 1:** For each name in `everyone`, the question is "is this name **missing** from `invited`?".
  - **Hint 2:** `invited.includes(name)` answers "is it there". Which operator turns that into "is it missing"?
  - **Hint 3:** Use `filter` on `everyone`: keep a name when `invited.includes(name)` is `false`.
- **Starter code:**

  ```js
  function notYetInvited(everyone, invited) {
    // TODO: return the names in everyone that are not in invited, in the original order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Start at the First Big Order

- **Difficulty:** Basic
- **Concepts:** `findIndex` combined with `slice`, the `-1` trap
- **Problem description:** A shop wants to review the orders **from the first big one onwards**. Fill in `ordersFromFirstBig` so that it returns a new array holding the first order whose amount is above `limit`, and every order after it. If no order is above `limit`, return an empty array. Use `findIndex` and `slice`.
- **Input:** `orders`, an array of numbers (possibly empty); `limit`, a number.
- **Output:** a new array.
- **Constraints:** do not change `orders`. Beware: `slice(-1)` is not "nothing", it means "the last element".
- **Example:**

  ```text
  Input:  ordersFromFirstBig([40, 90, 130, 20, 150], 100)
  Output: [130, 20, 150]
  Input:  ordersFromFirstBig([1, 2], 100)
  Output: []
  Input:  ordersFromFirstBig([200, 5], 100)
  Output: [200, 5]
  ```

- **Explanation:** In the first list, 130 is the first amount above 100, and it and the two orders after it are kept. In the second list no amount is big. In the third list the first order is big, so everything is kept.
- **Hints:**
  - **Hint 1:** Two steps: find where to start, then copy from there.
  - **Hint 2:** `findIndex` gives the start position, or `-1`. Decide what to do for `-1` **before** you call `slice`.
  - **Hint 3:** Find the start position with `findIndex`. If it is `-1`, return an empty array; otherwise copy from that position to the end of the array.
- **Starter code:**

  ```js
  function ordersFromFirstBig(orders, limit) {
    // TODO: return the first order above limit and all orders after it, or []
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Nearest Match to a Position

- **Difficulty:** Basic
- **Concepts:** scanning outwards in both directions, bounds checks, a tie rule
- **Problem description:** The cursor sits on slot `from`. Fill in `nearestPositionOf` so that it returns the position of the slot equal to `target` that is **closest** to `from`, looking both left and right (the slot at `from` is at distance 0). If a left and a right slot are equally close, return the left one. Return `-1` if nothing matches.
- **Input:** `items`, an array (possibly empty); `target`, a value compared with `===`; `from`, a valid position of `items` (ignored when `items` is empty).
- **Output:** a whole number: a position, or `-1`.
- **Constraints:** do not read outside the array; do not change it.
- **Example:**

  ```text
  Input:  nearestPositionOf(['a', 'b', 'a', 'c', 'a'], 'a', 3)
  Output: 2
  Input:  nearestPositionOf(['x', 'y', 'z', 'x'], 'x', 2)
  Output: 3
  Input:  nearestPositionOf(['x'], 'q', 0)
  Output: -1
  ```

- **Explanation:** In the first call, slot 3 holds `'c'`, and the slots at distance 1 (2 and 4) are both `'a'`; the tie goes left, so the answer is 2. In the second call, distance 1 gives `'y'` on the left and `'x'` on the right, so the answer is 3. The third list has no `'q'`.
- **Hints:**
  - **Hint 1:** Check distance 0, then 1, then 2, and so on. Which two positions are at distance `d` from `from`?
  - **Hint 2:** Test `from - d` first, so that ties go left, then `from + d`. Either may lie outside the array, so check the bounds before reading.
  - **Hint 3:** For each `distance` from 0 to `items.length - 1`: if `from - distance` is in range and holds `target`, return it; then if `from + distance` is in range and holds `target`, return it. After the loop, return `-1`.
- **Starter code:**

  ```js
  function nearestPositionOf(items, target, from) {
    // TODO: return the position of the matching slot closest to from (left wins ties), or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Autocomplete Suggestions

- **Difficulty:** Intermediate
- **Concepts:** a filter that stops at a limit, case-insensitive prefix test, early exit while collecting
- **Problem description:** A search box shows suggestions as you type. Fill in `suggest` so that it returns up to `limit` words that **start with** the typed text, ignoring capital letters, in their original order and with their original capitals. As soon as `limit` suggestions are collected, stop: the remaining words must not even be looked at.
- **Input:** `words`, an array of strings; `typed`, a string; `limit`, a whole number `>= 0`.
- **Output:** a new array of at most `limit` words from `words`.
- **Constraints:** `startsWith(part)` tells whether a string begins with `part`. With `limit` 0 the result is `[]` and no word is examined.
- **Example:**

  ```text
  Input:  suggest(['Apple', 'apricot', 'banana', 'Avocado', 'apron'], 'ap', 2)
  Output: ['Apple', 'apricot']
  Input:  suggest(['Apple', 'apricot', 'banana', 'Avocado', 'apron'], 'AP', 10)
  Output: ['Apple', 'apricot', 'apron']
  Input:  suggest(['Apple', 'banana'], 'zz', 5)
  Output: []
  ```

- **Explanation:** In the first call, `'Apple'` and `'apricot'` fill the limit of 2, so the scan ends before `'apron'`. In the second call the limit is never reached, so all words are examined and three match. Nothing starts with `zz`.
- **Hints:**
  - **Hint 1:** This is `filter` with a second reason to stop: enough results have been collected.
  - **Hint 2:** Lowercase the typed text once, and each word only for the comparison; store the original word. Keep looping only while words remain **and** fewer than `limit` suggestions exist.
  - **Hint 3:** `wanted = typed.toLowerCase()`; `suggestions = []`. Loop while `index < words.length` and `suggestions.length < limit`. If the lowercased word starts with `wanted`, push the original word. Return `suggestions`.
- **Starter code:**

  ```js
  function suggest(words, typed, limit) {
    // TODO: return up to limit words that start with typed (ignoring capitals), then stop looking
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Orders Containing an Item

- **Difficulty:** Intermediate
- **Concepts:** searching inside an array stored in a field, a search inside a loop
- **Problem description:** A shop stores each order as an object with an `id` and an `items` array of product names. Fill in `ordersWithItem` so that it returns the `id` of every order whose `items` include `itemName`, in the original order of the orders. Each order's `items` array is itself a list to search.
- **Input:** `orders`, an array of objects such as `{ id: 101, items: ['pen', 'ink'] }` (possibly empty); `itemName`, a string.
- **Output:** a new array of order ids.
- **Constraints:** names are compared exactly. Do not change the orders.
- **Example:**

  ```text
  Input:  orders = [
            { id: 101, items: ['pen', 'ink'] },
            { id: 102, items: ['book'] },
            { id: 103, items: ['ink', 'paper', 'pen'] },
          ]
          ordersWithItem(orders, 'pen')
  Output: [101, 103]
  Input:  ordersWithItem(orders, 'bag')
  Output: []
  ```

- **Explanation:** Orders 101 and 103 each contain `'pen'`. Order 102 holds only a book. No order contains a bag.
- **Hints:**
  - **Hint 1:** The outer question is "which orders", and each order needs a yes or no answer about its own list.
  - **Hint 2:** For one order, "is this name in its `items`?" is a membership question you already know how to answer.
  - **Hint 3:** `ids = []`. For each order: if its `items` array contains `itemName`, push its `id`. Return `ids`.
- **Starter code:**

  ```js
  function ordersWithItem(orders, itemName) {
    // TODO: return the ids of the orders whose items include itemName
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Best Value Product

- **Difficulty:** Intermediate
- **Concepts:** best by a computed measure, skipping invalid items, `null` as "none yet"
- **Problem description:** A review site ranks products by **value**: `rating / price`. Fill in `bestValueProduct` so that it returns the product object with the highest value. Products with a `price` of 0 or less are invalid and must be skipped. If two products have the same value, return the earlier one. Return `null` when no valid product exists.
- **Input:** `products`, an array of objects such as `{ name: 'A', price: 10, rating: 4 }` (possibly empty).
- **Output:** one of the objects from the array, or `null`.
- **Constraints:** ratings are numbers `>= 0`; do not change the input.
- **Example:**

  ```text
  Input:  bestValueProduct([{ name: 'A', price: 10, rating: 4 }, { name: 'B', price: 4, rating: 3 }, { name: 'C', price: 0, rating: 5 }])
  Output: { name: 'B', price: 4, rating: 3 }   (value 0.75; A has 0.4; C is skipped)
  Input:  bestValueProduct([{ name: 'Free', price: 0, rating: 5 }])
  Output: null
  ```

- **Explanation:** A has value 4 / 10 = 0.4 and B has 3 / 4 = 0.75, so B wins. Product C has price 0, which would divide by zero, so it is skipped. If every product is skipped, there is nothing to return.
- **Hints:**
  - **Hint 1:** The thing to compare is a number you compute for each valid product, not a field.
  - **Hint 2:** Keep two variables: the best product so far (`null` at the start) and its value. Skip invalid products before computing anything.
  - **Hint 3:** For each product: if its price is 0 or less, skip it (`continue`). Compute `value = rating / price`. If `best` is `null` or `value` is greater than `bestValue`, store both the product and the value. Return `best`.
- **Starter code:**

  ```js
  function bestValueProduct(products) {
    // TODO: return the valid product with the highest rating / price (earliest on ties), or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: find Versus filter Work

- **Difficulty:** Intermediate
- **Concepts:** wrapping a rule to count how often it runs, early exit against a full pass
- **Problem description:** `items.find(rule)` and `items.filter(rule)[0]` give the same answer but do different amounts of work. Fill in `countRuleCalls` so that it counts how many times the rule is called by each. Wrap `rule` in a function that adds 1 to a counter and returns what `rule` returns, and pass the wrapper to `find` in one run and to `filter` in another, each with its own counter. Also report whether both gave the same element.
- **Input:** `items`, an array (possibly empty); `rule`, a function from one element to a boolean.
- **Output:** an object `{ findCalls, filterCalls, sameAnswer }` with two numbers and a boolean.
- **Constraints:** call the built-in `find` and `filter`; `rule` itself has no side effects.
- **Example:**

  ```text
  Input:  countRuleCalls([3, 12, 5, 40, 7, 8], (n) => n > 10)
  Output: { findCalls: 2, filterCalls: 6, sameAnswer: true }
  Input:  countRuleCalls([1, 2, 3], (n) => n > 10)
  Output: { findCalls: 3, filterCalls: 3, sameAnswer: true }
  Input:  countRuleCalls([], (n) => n > 10)
  Output: { findCalls: 0, filterCalls: 0, sameAnswer: true }
  ```

- **Explanation:** `find` stops at the 12, its second element: 2 calls, while `filter` tests all 6. When nothing matches, `find` must also test everything (3 and 3). Neither calls the rule on an empty array. Both approaches always give the same element, or both give `undefined`.
- **Hints:**
  - **Hint 1:** A counter variable that lives outside the wrapper can be increased from inside it.
  - **Hint 2:** Use two counters and two wrappers, so that one run cannot disturb the other.
  - **Hint 3:** The wrapper takes `item`, adds 1 to its own counter, and returns `rule(item)`. Keep each run's result, compare the two with `===`, and return the three values in one object.
- **Starter code:**

  ```js
  function countRuleCalls(items, rule) {
    // TODO: return { findCalls, filterCalls, sameAnswer } as described above
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Enough Matches Yet

- **Difficulty:** Intermediate
- **Concepts:** counting matches with an early exit, a predicate parameter, "at least k"
- **Problem description:** Sometimes one match is not enough but all of them is too many: "are there at least 3 overdue invoices?". Fill in `hasAtLeast` so that it returns `true` as soon as `wanted` elements have passed `rule`, and `false` if the scan ends with fewer. Do not keep scanning after the answer is known, and do not call `rule` when `wanted` is 0.
- **Input:** `items`, an array (possibly empty); `rule`, a function from one element to a boolean; `wanted`, a whole number `>= 0`.
- **Output:** `true` or `false`.
- **Constraints:** call `rule` at most once per element, from the front.
- **Example:**

  ```text
  Input:  hasAtLeast([4, 9, 12, 7, 20, 3], (n) => n > 5, 3)
  Output: true   (the rule is called only 4 times)
  Input:  hasAtLeast([4, 9, 12, 7, 20, 3], (n) => n > 5, 5)
  Output: false
  Input:  hasAtLeast([], (n) => n > 5, 0)
  Output: true
  ```

- **Explanation:** In the first call the matches are 9, 12 and 7 at positions 1, 2 and 3, so the third match arrives after 4 calls and the scan stops. The list has only four matches, so five can never be reached. Asking for zero matches is always satisfied.
- **Hints:**
  - **Hint 1:** Combine two earlier ideas: counting matches and leaving the loop early.
  - **Hint 2:** Handle `wanted === 0` before the loop. Inside the loop, add to the counter on each match and compare it with `wanted`.
  - **Hint 3:** If `wanted` is 0, return `true`. `matches = 0`. For each index: if `rule(items[index])`, add 1; if `matches === wanted`, return `true`. After the loop, return `false`.
- **Starter code:**

  ```js
  function hasAtLeast(items, rule, wanted) {
    // TODO: return true as soon as wanted elements pass the rule, false if the scan ends first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Next Free Ticket Number

- **Difficulty:** Intermediate
- **Concepts:** a membership search inside a counting loop, how many candidates can be needed
- **Problem description:** A box office hands out ticket numbers 1, 2, 3, and so on, but numbers come back in any order and some are already taken. Fill in `nextFreeTicket` so that it returns the **smallest positive whole number that is not in** `usedNumbers`. The list is unsorted, may contain repeats, and may contain zero or negative numbers that are not valid tickets.
- **Input:** `usedNumbers`, an array of whole numbers (possibly empty).
- **Output:** a positive whole number.
- **Constraints:** do not sort and do not change the input.
- **Example:**

  ```text
  Input:  nextFreeTicket([3, 1, 2, 7])
  Output: 4
  Input:  nextFreeTicket([2, 3])
  Output: 1
  Input:  nextFreeTicket([-1, 0, 5])
  Output: 1
  ```

- **Explanation:** In the first list, 1, 2 and 3 are taken and 4 is not (7 does not matter). In the second list, 1 is free. Zero and negative numbers are never candidates, so `[-1, 0, 5]` leaves 1 free.
- **Hints:**
  - **Hint 1:** Try the candidates 1, then 2, then 3, and stop at the first one that is not on the list.
  - **Hint 2:** "Is this candidate on the list?" is a membership question. How many candidates could you ever need to try for a list of `n` numbers?
  - **Hint 3:** `candidate = 1`. While `usedNumbers` contains `candidate`, add 1 to it. Return `candidate`.
- **Starter code:**

  ```js
  function nextFreeTicket(usedNumbers) {
    // TODO: return the smallest positive whole number that is not in usedNumbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: First Peak Position

- **Difficulty:** Intermediate
- **Concepts:** comparing with both neighbours, boundary rules, early exit
- **Problem description:** A **peak** is a number strictly greater than each neighbour it has. The first and last numbers have only one neighbour, and a single number counts as a peak. Fill in `firstPeakPosition` so that it returns the position of the **first** peak, or `-1` if there is none.
- **Input:** `numbers`, an array of numbers (possibly empty).
- **Output:** a whole number: the position of the first peak, or `-1`.
- **Constraints:** equal neighbours do not make a peak. Stop at the first peak found.
- **Example:**

  ```text
  Input:  firstPeakPosition([1, 3, 2, 5, 1])
  Output: 1
  Input:  firstPeakPosition([5, 3, 4])
  Output: 0
  Input:  firstPeakPosition([2, 2, 2])
  Output: -1
  ```

- **Explanation:** In the first list, 3 beats both neighbours 1 and 2, so position 1 is the first peak (the later 5 does not matter). In the second, the first number 5 beats its only neighbour 3. In the third, nothing is strictly greater than its neighbours.
- **Hints:**
  - **Hint 1:** For each position ask two questions: "is it above the one on its left?" and "is it above the one on its right?".
  - **Hint 2:** A missing neighbour cannot block a peak: for position 0 the left question is automatically satisfied, and for the last position the right one is.
  - **Hint 3:** For each index: `leftOk` is true if `index` is 0 or `numbers[index] > numbers[index - 1]`; `rightOk` is true if `index` is the last position or `numbers[index] > numbers[index + 1]`. If both are true, return `index`. After the loop, return `-1`.
- **Starter code:**

  ```js
  function firstPeakPosition(numbers) {
    // TODO: return the position of the first number greater than all its neighbours, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Cancel the Latest Booking

- **Difficulty:** Intermediate
- **Concepts:** backward search, removing one element in place, returning the removed object
- **Problem description:** A diary stores bookings in time order as objects `{ name, slot }`. Fill in `cancelLatest` so that it finds the **latest** booking made under `name` (the last one in the array), removes it **from the array itself** and returns the removed booking. If the name has no booking, return `undefined` and leave the array alone.
- **Input:** `bookings`, an array of objects (possibly empty); `name`, a string.
- **Output:** the removed booking object, or `undefined`. The caller's array has one booking fewer when a booking was removed.
- **Constraints:** change the given array in place; do not build a second array of bookings.
- **Example:**

  ```text
  Input:  const bookings = [{ name: 'Ana', slot: 9 }, { name: 'Ben', slot: 10 }, { name: 'Ana', slot: 14 }];
          cancelLatest(bookings, 'Ana')
  Output: { name: 'Ana', slot: 14 }, and bookings is now [{ name: 'Ana', slot: 9 }, { name: 'Ben', slot: 10 }]
  Input:  cancelLatest(bookings, 'Zed')
  Output: undefined, and bookings is unchanged
  ```

- **Explanation:** Ana has two bookings; the latest, at slot 14, is the last one in the array, and it is the one removed. Zed has none.
- **Hints:**
  - **Hint 1:** The latest booking is the first one you meet when you walk from the back.
  - **Hint 2:** `bookings.splice(index, 1)` removes the booking at `index` and returns an array holding what it removed. You return the function right after removing, so no walking continues over a shortened array.
  - **Hint 3:** For each index from the last down to 0: if `bookings[index].name === name`, remove that slot with `splice` and return the single removed element. After the loop, return `undefined`.
- **Starter code:**

  ```js
  function cancelLatest(bookings, name) {
    // TODO: remove the last booking for this name from bookings and return it, or return undefined
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Smallest Room That Fits

- **Difficulty:** Intermediate
- **Concepts:** filter and minimum in a single pass, `null` for "none yet"
- **Problem description:** An event planner wants the **smallest** room that can still hold all the guests, so that no space is wasted. Fill in `smallestRoomThatFits` so that it returns the room object with the lowest `capacity` among the rooms whose capacity is at least `guests`. If two fitting rooms have the same capacity, return the earlier one. If no room fits, return `null`. Do it in one pass, without first building a filtered array.
- **Input:** `rooms`, an array of objects such as `{ name: 'Oak', capacity: 10 }` (possibly empty); `guests`, a whole number.
- **Output:** one of the room objects, or `null`.
- **Constraints:** do not change the input.
- **Example:**

  ```text
  Input:  smallestRoomThatFits([{ name: 'Oak', capacity: 10 }, { name: 'Elm', capacity: 4 }, { name: 'Fir', capacity: 6 }], 5)
  Output: { name: 'Fir', capacity: 6 }
  Input:  smallestRoomThatFits([{ name: 'Oak', capacity: 10 }], 11)
  Output: null
  ```

- **Explanation:** Elm (4) is too small. Oak (10) and Fir (6) both fit, and Fir is smaller. For 11 guests no room is large enough.
- **Hints:**
  - **Hint 1:** Two conditions, "fits" and "smallest so far", can be checked together as you walk.
  - **Hint 2:** Keep a `best` room, `null` at the start. A room can become the best only if it fits, and then only if there is no best yet or it is smaller than the current best.
  - **Hint 3:** For each room: if `room.capacity >= guests` and (`best` is `null` or `room.capacity < best.capacity`), set `best = room`. Return `best`.
- **Starter code:**

  ```js
  function smallestRoomThatFits(rooms, guests) {
    // TODO: return the smallest room with capacity >= guests (earliest on ties), or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Spot the Sequence

- **Difficulty:** Intermediate
- **Concepts:** searching for a pattern of consecutive elements, a scan inside a scan, near misses
- **Problem description:** A monitoring tool looks for a known signature in a stream of readings. Fill in `findSequence` so that it returns the position where `pattern` first appears **as a run of consecutive elements** inside `readings`, or `-1` if it never does. Compare with `===`; do not convert the arrays to text.
- **Input:** `readings`, an array (possibly empty); `pattern`, a non-empty array.
- **Output:** a whole number: the starting position of the first match, or `-1`.
- **Constraints:** the pattern may be longer than the readings, which gives `-1`.
- **Example:**

  ```text
  Input:  findSequence([1, 2, 3, 2, 3, 4], [2, 3, 4])
  Output: 3
  Input:  findSequence([1, 2, 3], [3, 4])
  Output: -1
  Input:  findSequence([5, 5, 5], [5, 5])
  Output: 0
  ```

- **Explanation:** In the first call, the pattern 2, 3, 4 almost matches at position 1 (2, 3, then 3 instead of 4) and really matches at position 3. In the second call, the 3 at the end has no room for a second element. In the third call the first two 5s match.
- **Hints:**
  - **Hint 1:** Try every possible starting position. For each one, check the pattern element by element.
  - **Hint 2:** The last start that leaves room for the whole pattern is `readings.length - pattern.length`. If one pattern element differs, give up on that start and try the next.
  - **Hint 3:** For each possible start, assume it matches, then compare `readings[start + offset]` with `pattern[offset]` for every offset. On the first difference, abandon this start and try the next. If all offsets agree, return `start`. After all starts, return `-1`.
- **Starter code:**

  ```js
  function findSequence(readings, pattern) {
    // TODO: return the first position where pattern appears as consecutive elements, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Days Until Warmer

- **Difficulty:** Medium
- **Concepts:** a forward search started from every position, early exit, distance as the answer
- **Problem description:** For each day in a list of daily temperatures, work out **how many days you must wait** for a strictly warmer day. Fill in `daysUntilWarmer` so that it returns an array of the same length where each entry is that wait, or `0` if no later day is warmer. For every day, search forward and stop at the first warmer day.
- **Input:** `temperatures`, an array of numbers (possibly empty).
- **Output:** a new array of whole numbers, the same length as `temperatures`.
- **Constraints:** do not change the input. A day with the same temperature is not warmer.
- **Example:**

  ```text
  Input:  daysUntilWarmer([30, 40, 35, 50, 20])
  Output: [1, 2, 1, 0, 0]
  Input:  daysUntilWarmer([50, 40, 30])
  Output: [0, 0, 0]
  Input:  daysUntilWarmer([20, 21, 22])
  Output: [1, 1, 0]
  ```

- **Explanation:** Day 0 (30) is followed by 40 the next day: wait 1. Day 1 (40) waits for the 50 on day 3: 2 days. Day 2 (35) meets the 50 one day later. Days 3 and 4 have no warmer day after them.
- **Hints:**
  - **Hint 1:** Treat each day as its own small search: "starting after this day, where is the first warmer day?".
  - **Hint 2:** The answer for a day is the **distance** between the two positions, not the position of the warmer day. The inner search can stop at the first hit.
  - **Hint 3:** For each `day`: `wait = 0`; for each `later` from `day + 1`, if `temperatures[later] > temperatures[day]`, set `wait = later - day` and stop searching. Push `wait`. Return the array.
- **Starter code:**

  ```js
  function daysUntilWarmer(temperatures) {
    // TODO: for each day, how many days until a strictly warmer day (0 if none)?
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Next Free Seat

- **Difficulty:** Medium
- **Concepts:** a scan that wraps around the end, at most one lap, modulo arithmetic
- **Problem description:** A row of seats is an array of booleans: `true` means taken, `false` means free. A visitor wants the nearest free seat **at or after** seat `start`; if there is none before the end of the row, the search wraps around to seat 0 and continues up to the seat just before `start`. Fill in `nextFreeSeat` so that it returns that seat's position, or `-1` if every seat is taken. Check each seat at most once.
- **Input:** `taken`, an array of booleans (possibly empty); `start`, a valid position of `taken` (when `taken` is empty, `start` is ignored).
- **Output:** a whole number: a free seat's position, or `-1`.
- **Constraints:** the seat at `start` is checked first.
- **Example:**

  ```text
  Input:  nextFreeSeat([true, true, false, true], 3)
  Output: 2
  Input:  nextFreeSeat([false, true], 0)
  Output: 0
  Input:  nextFreeSeat([true, true], 0)
  Output: -1
  ```

- **Explanation:** In the first call, seat 3 is taken, so the search wraps to seat 0 (taken), seat 1 (taken) and seat 2 (free). In the second the starting seat is free. In the third, one full lap finds nothing.
- **Hints:**
  - **Hint 1:** One full lap means looking at exactly `taken.length` seats, starting from `start`.
  - **Hint 2:** Count `step` from 0 to `taken.length - 1`. The seat to check is `start + step`, wrapped back to the front with `%` by `taken.length`.
  - **Hint 3:** For each `step`: `seat = (start + step) % taken.length`; if `taken[seat]` is `false`, return `seat`. After the loop, return `-1`.
- **Starter code:**

  ```js
  function nextFreeSeat(taken, start) {
    // TODO: return the first free seat from start onwards, wrapping around once, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Podium Without Sorting

- **Difficulty:** Medium
- **Concepts:** the top three in one pass, three best-so-far variables, ties count separately
- **Problem description:** Fill in `podium` so that it returns the three highest scores, largest first, in **one pass** and **without sorting**. Equal scores count separately, as in Problem 19: for `[90, 90, 70]` the podium is `[90, 90, 70]`. With fewer than three scores, return as many as exist. `-Infinity` is a number smaller than every other number, so it can stand for "nobody yet".
- **Input:** `scores`, an array of finite numbers (possibly empty).
- **Output:** a new array of at most three numbers, in descending order.
- **Constraints:** do not change the input; do not call `sort`.
- **Example:**

  ```text
  Input:  podium([50, 90, 70, 90, 60])
  Output: [90, 90, 70]
  Input:  podium([5, 8])
  Output: [8, 5]
  Input:  podium([])
  Output: []
  ```

- **Explanation:** In the first list the two 90s take gold and silver and 70 takes bronze. With two scores only two places are filled. An empty list has no podium.
- **Hints:**
  - **Hint 1:** Keep three variables, `gold`, `silver` and `bronze`, all starting at `-Infinity`.
  - **Hint 2:** A new score either beats gold (everyone slides down a place), or beats only silver, or beats only bronze. Always move the lower places **before** overwriting the higher ones.
  - **Hint 3:** For each score: if it is above `gold`, set `bronze = silver`, `silver = gold`, `gold = score`; otherwise if it is above `silver`, set `bronze = silver`, `silver = score`; otherwise if it is above `bronze`, set `bronze = score`. At the end, keep only the first `min(3, scores.length)` of `[gold, silver, bronze]`.
- **Starter code:**

  ```js
  function podium(scores) {
    // TODO: return the top three scores (largest first) in one pass, without sorting
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Query by Example

- **Difficulty:** Medium
- **Concepts:** `filter` with `every` over the keys of a query object, matching several fields
- **Problem description:** A catalogue search lets users describe what they want as an object, for example `{ type: 'book', year: 2021 }`. Fill in `searchRecords` so that it returns the records whose fields **all** equal the values in the query. A record may have other fields as well. An empty query `{}` matches every record. Use `Object.keys(query)` to get the query's field names.
- **Input:** `records`, an array of objects (possibly empty); `query`, an object whose values are compared with `===`.
- **Output:** a new array holding the matching record objects, in the original order.
- **Constraints:** do not change the records or the query.
- **Example:**

  ```text
  Input:  records = [
            { type: 'book', year: 2020, title: 'A' },
            { type: 'film', year: 2020, title: 'B' },
            { type: 'book', year: 2021, title: 'C' },
          ]
          searchRecords(records, { type: 'book' })
  Output: [the records titled 'A' and 'C']
  Input:  searchRecords(records, { type: 'book', year: 2021 })
  Output: [the record titled 'C']
  Input:  searchRecords(records, {})
  Output: all three records
  ```

- **Explanation:** For the query `{ type: 'book' }`, A and C are books. For the two-field query, A has the wrong year and B the wrong type, so only C passes both. For `{}` there is no field that can fail, so every record matches.
- **Hints:**
  - **Hint 1:** One record is judged by "do **all** the query's fields match?". Which tool answers "all"?
  - **Hint 2:** `Object.keys(query)` is an array of the query's field names. Use `every` on it, and read `record[key]` and `query[key]` for each.
  - **Hint 3:** Keep a record when every key of the query has the same value in the record: `every` over the keys answers that for one record, and `filter` applies it to all the records.
- **Starter code:**

  ```js
  function searchRecords(records, query) {
    // TODO: return the records whose fields all equal the values in query
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Duplicate and Missing ID

- **Difficulty:** Medium
- **Concepts:** counting occurrences by scanning, one count per candidate, finding two facts in one pass over candidates
- **Problem description:** A list of `n` ids should hold each number from 1 to `n` exactly once, but one number was typed twice, so another is missing. Fill in `duplicateAndMissing` so that it returns `{ duplicate, missing }`. For each candidate from 1 to `n`, count how often it appears by scanning the list: a count of 2 marks the duplicate and a count of 0 marks the missing number.
- **Input:** `ids`, an array of `n` whole numbers between 1 and `n` (with `n >= 2`), where exactly one number appears twice and exactly one is missing.
- **Output:** an object with two numeric fields, `duplicate` and `missing`.
- **Constraints:** do not sort and do not change the input.
- **Example:**

  ```text
  Input:  duplicateAndMissing([1, 2, 2, 4])
  Output: { duplicate: 2, missing: 3 }
  Input:  duplicateAndMissing([3, 1, 3])
  Output: { duplicate: 3, missing: 2 }
  Input:  duplicateAndMissing([1, 1])
  Output: { duplicate: 1, missing: 2 }
  ```

- **Explanation:** In `[1, 2, 2, 4]` the 2 appears twice and the 3 never. In `[3, 1, 3]` the 3 appears twice and the 2 never. In `[1, 1]` the 1 appears twice and the 2 is absent.
- **Hints:**
  - **Hint 1:** For one candidate number, "how many times does it appear?" is a counting scan over the whole list. Run it for every candidate from 1 to `n`. Which counts are interesting?
  - **Hint 2:** Counts of 1 are normal. Only 0 and 2 matter.
  - **Hint 3:** `duplicate` and `missing` start as `null`. For each candidate: `count = 0`; scan `ids`, adding 1 for each element equal to the candidate. Count 2: store as `duplicate`. Count 0: store as `missing`. Return both.
- **Starter code:**

  ```js
  function duplicateAndMissing(ids) {
    // TODO: return { duplicate, missing } for a list that should be 1..n but is not
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Remove Only the First Few

- **Difficulty:** Medium
- **Concepts:** keeping by a rule plus a counter, a predicate parameter, building a new array
- **Problem description:** A cleanup job should delete only the **first** `howMany` elements that match a rule and leave later matches alone. Fill in `removeFirstMatches` so that it returns a **new** array: the same elements in the same order, minus the first `howMany` elements for which `rule(element)` is `true`. The input must not change, and once the quota is used up the rule need not be called.
- **Input:** `items`, an array (possibly empty); `rule`, a function from one element to a boolean; `howMany`, a whole number `>= 0`.
- **Output:** a new array.
- **Constraints:** if fewer than `howMany` elements match, remove them all.
- **Example:**

  ```text
  Input:  removeFirstMatches([1, 2, 3, 4, 5, 6], (n) => n % 2 === 0, 2)
  Output: [1, 3, 5, 6]
  Input:  removeFirstMatches([1, 2, 3, 4], (n) => n % 2 === 0, 0)
  Output: [1, 2, 3, 4]
  Input:  removeFirstMatches([1, 2, 3, 4], (n) => n % 2 === 0, 5)
  Output: [1, 3]
  ```

- **Explanation:** The first two even numbers, 2 and 4, are removed and the later 6 stays. A quota of 0 removes nothing (the result is a copy). With a quota of 5 and only two even numbers, both go.
- **Hints:**
  - **Hint 1:** You need to remember how many removals you have already made.
  - **Hint 2:** An element is dropped only when two things are true: the quota is not used up yet, and the rule says it matches. Otherwise it is kept.
  - **Hint 3:** `result = []`, `removed = 0`. For each element: if `removed < howMany` and `rule(element)`, add 1 to `removed`; otherwise push the element. Return `result`.
- **Starter code:**

  ```js
  function removeFirstMatches(items, rule, howMany) {
    // TODO: return a new array without the first howMany elements that pass the rule
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Stop Early in a Sorted List

- **Difficulty:** Medium
- **Concepts:** using sorted order to end a linear search sooner, counting checks, three possible endings
- **Problem description:** In a list sorted from smallest to largest, a linear search can give up early: once the number being examined is **bigger** than the target, every later number is at least as big, so the target cannot appear. Fill in `findInSortedList` so that it scans from the front and returns `{ position, checks }`: the position of the target (or `-1`) and how many elements were examined. The element that ends the search counts as examined.
- **Input:** `sortedNumbers`, an array of numbers in non-decreasing order (possibly empty); `target`, a number.
- **Output:** an object `{ position, checks }`.
- **Constraints:** if the target appears several times, report the first position. Do not use binary search.
- **Example:**

  ```text
  Input:  findInSortedList([2, 4, 6, 8, 10], 6)
  Output: { position: 2, checks: 3 }
  Input:  findInSortedList([2, 4, 6, 8, 10], 5)
  Output: { position: -1, checks: 3 }
  Input:  findInSortedList([], 3)
  Output: { position: -1, checks: 0 }
  ```

- **Explanation:** The target 6 is found at position 2 after 3 checks. The target 5 is absent: after examining 2, 4 and 6 the scan sees that 6 is already larger than 5 and stops after 3 checks instead of 5. An empty list needs no checks.
- **Hints:**
  - **Hint 1:** In a sorted list, what does a number bigger than the target say about everything behind it?
  - **Hint 2:** Each element examined adds one check. After counting it there are two reasons to stop: it equals the target, or it is larger than the target.
  - **Hint 3:** `checks = 0`. For each index: add 1; if the element equals `target`, return its position and `checks`; if it is larger, return `-1` and `checks`. After the loop, return `-1` and `checks`.
- **Starter code:**

  ```js
  function findInSortedList(sortedNumbers, target) {
    // TODO: return { position, checks }, stopping as soon as an element is larger than target
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Packing List With Quantities

- **Difficulty:** Medium
- **Concepts:** search and consume, one element per request, working on a copy
- **Problem description:** A hiker's bag holds `packed` items, and the trip needs the `required` items. A required item must be matched by its **own** packed item: two required socks need two packed socks. Fill in `hasEverythingNeeded` so that it returns `true` if every required item can be matched to a separate packed item, and `false` as soon as one cannot. Work on a copy so neither input changes.
- **Input:** `packed`, an array of strings (possibly empty); `required`, an array of strings (possibly empty).
- **Output:** `true` or `false`.
- **Constraints:** order does not matter; do not change either input.
- **Example:**

  ```text
  Input:  hasEverythingNeeded(['tent', 'map', 'rope'], ['rope', 'tent'])
  Output: true
  Input:  hasEverythingNeeded(['sock', 'tent', 'sock'], ['sock', 'sock'])
  Output: true
  Input:  hasEverythingNeeded(['sock'], ['sock', 'sock'])
  Output: false
  ```

- **Explanation:** In the first call both required items are packed. In the second, two socks are packed for two required socks. In the third, the single packed sock is used up by the first requirement, so the second has nothing left to match.
- **Hints:**
  - **Hint 1:** When a packed item satisfies a requirement, it must not be used again for another one.
  - **Hint 2:** Copy `packed`. For each required item, look for it in the copy: if it is missing, the answer is `false`; if it is there, remove that one item from the copy.
  - **Hint 3:** `remaining = packed.slice()`. For each required item: `position = remaining.indexOf(item)`; if `position === -1`, return `false`; otherwise remove one element at `position` with `splice`. After the loop, return `true`.
- **Starter code:**

  ```js
  function hasEverythingNeeded(packed, required) {
    // TODO: return true if every required item can be matched to its own packed item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: First Burst of Errors

- **Difficulty:** Medium
- **Concepts:** scanning windows of a fixed size, counting inside each window, early exit
- **Problem description:** A server log is an array of strings, and `'ERROR'` marks a failure. A **burst** is a stretch of `windowSize` consecutive entries containing at least `minErrors` failures. Fill in `firstBurstStart` so that it returns the position where the **first** burst begins, or `-1` if there is none. The whole window must lie inside the array.
- **Input:** `entries`, an array of strings (possibly empty); `windowSize`, a whole number `>= 1`; `minErrors`, a whole number `>= 1`.
- **Output:** a whole number: the start of the first burst, or `-1`.
- **Constraints:** do not change the input.
- **Example:**

  ```text
  Input:  firstBurstStart(['ok', 'ERROR', 'ok', 'ERROR', 'ERROR', 'ok'], 3, 2)
  Output: 1
  Input:  firstBurstStart(['ok', 'ERROR', 'ok', 'ok', 'ERROR'], 2, 2)
  Output: -1
  Input:  firstBurstStart(['ERROR'], 2, 1)
  Output: -1
  ```

- **Explanation:** In the first call, the window at 0 (`ok, ERROR, ok`) has one failure and the window at 1 (`ERROR, ok, ERROR`) has two, so the burst starts at 1. In the second call no two consecutive entries are both failures. In the third, the window of 2 is bigger than the log.
- **Hints:**
  - **Hint 1:** Every possible window start is a candidate. For each one, count the failures inside its window.
  - **Hint 2:** The last start that keeps the window inside the array is `entries.length - windowSize`. Return as soon as a window reaches `minErrors`.
  - **Hint 3:** For each `start` from 0 to that last start: count the `'ERROR'` entries among `entries[start]` to `entries[start + windowSize - 1]`. If the count reaches `minErrors`, return `start`. After all starts, return `-1`.
- **Starter code:**

  ```js
  function firstBurstStart(entries, windowSize, minErrors) {
    // TODO: return the first start position of windowSize entries with at least minErrors errors, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Catalog Report

- **Difficulty:** Medium
- **Concepts:** `filter`, a best-so-far, `find` and `every` used together on one list of objects
- **Problem description:** Fill in `catalogReport` so that it first keeps the **matching** products: those whose `name` contains `term` (ignoring capitals) **and** whose `price` is at most `maxPrice`. It then returns `{ names, cheapestName, firstSoldOut, allInStock }`: the matches' names in order; the name of the cheapest match (the earlier one on ties) or `null`; the name of the first match with `stock` 0 or `null`; and `true` if every match has stock above 0 (also `true` when there are no matches).
- **Input:** `products`, an array of objects such as `{ name: 'Red Pen', price: 3, stock: 10 }` (possibly empty); `term`, a string; `maxPrice`, a number.
- **Output:** an object `{ names, cheapestName, firstSoldOut, allInStock }`.
- **Constraints:** do not change the products.
- **Example:**

  ```text
  Input:  products = [
            { name: 'Red Pen', price: 3, stock: 10 },
            { name: 'Blue Pen', price: 2, stock: 0 },
            { name: 'Notebook', price: 8, stock: 5 },
            { name: 'Gel Pen', price: 5, stock: 4 },
          ]
          catalogReport(products, 'pen', 10)
  Output: { names: ['Red Pen', 'Blue Pen', 'Gel Pen'], cheapestName: 'Blue Pen', firstSoldOut: 'Blue Pen', allInStock: false }
  Input:  catalogReport(products, 'bag', 10)
  Output: { names: [], cheapestName: null, firstSoldOut: null, allInStock: true }
  ```

- **Explanation:** Three names contain `pen` and cost at most 10 (the notebook's name has no `pen`). Blue Pen is cheapest at 2 and is the first sold-out match, so not everything is in stock. For `bag` nothing matches: empty names, no cheapest or sold-out product, and `allInStock` is `true` because no match is out of stock.
- **Hints:**
  - **Hint 1:** Build the list of matches once, then answer each question about that list.
  - **Hint 2:** `filter` builds the matches and `map` gives the names. The cheapest needs a best-so-far loop, the first sold-out is a `find`, "all in stock" is an `every`. Watch the `null` cases.
  - **Hint 3:** `matches = products.filter(...)` with both conditions. Keep the cheapest with a strict `<`. Use the name of what `find` returns, or `null` if it returned `undefined`. Return the four values in one object.
- **Starter code:**

  ```js
  function catalogReport(products, term, maxPrice) {
    // TODO: return { names, cheapestName, firstSoldOut, allInStock } for the matching products
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line when you can do it without looking anything up.

- [ ] I can write the hand-made versions of `includes`, `indexOf`, `find`, `findIndex`, `some`, `every` and `filter`.
- [ ] I can say for any search whether it can stop early, and where its final `return` goes.
- [ ] I can write a predicate and pass it to a function of my own and to the built-ins.
- [ ] I can state what each tool returns when nothing matches, including on an empty array.
- [ ] I can keep a best-so-far (largest, smallest, runner-up) and state the tie rule.
- [ ] I can search and filter arrays of objects by one or several fields.
- [ ] I can count how many checks a search makes and say when `find` is better than `filter`.

## Solutions and Explanations

### Solution 01: Guest List Check

```js
const assert = require('node:assert/strict');

function isOnGuestList(guests, name) {
  for (let index = 0; index < guests.length; index++) {
    if (guests[index] === name) {
      return true;
    }
  }
  return false;
}

assert.equal(isOnGuestList(['Ana', 'Ben', 'Cy'], 'Ben'), true);
assert.equal(isOnGuestList(['Ana', 'Ben', 'Cy'], 'Zed'), false);
assert.equal(isOnGuestList([], 'Ana'), false);
assert.equal(isOnGuestList(['Ana', 'Ben'], 'ana'), false); // additional test: capitals matter
console.log('Solution 01: all tests passed');
```

**Approach:** Check the slots in order. A match settles the question at once, so `return true` sits **inside** the loop. A mismatch settles nothing, because the name may still be further along, so `return false` sits **after** the loop and runs only when every slot was checked.

**Dry run:** the call `isOnGuestList(['Ana', 'Ben', 'Cy'], 'Ben')`, step by step.

| Step | `index` | `guests[index]` | Equal to `'Ben'`? | Action |
|---|---|---|---|---|
| 1 | 0 | `'Ana'` | no | continue |
| 2 | 1 | `'Ben'` | yes | `return true` |

**Time complexity:** O(n) in the worst case, where n is the number of guests (the name is last or missing). In the best case the first slot matches: 1 check.

**Space complexity:** O(1) auxiliary: only the loop variable.

**Edge cases:** An empty list never enters the loop and returns `false`. Comparison is exact, so `'ana'` does not match `'Ana'`.

**Additional test:** `isOnGuestList(['Ana', 'Ben'], 'ana')` returns `false` (also asserted in the code above).

### Solution 02: Find the Seat Number

```js
const assert = require('node:assert/strict');

function seatNumberOf(guests, name) {
  for (let index = 0; index < guests.length; index++) {
    if (guests[index] === name) {
      return index;
    }
  }
  return -1;
}

assert.equal(seatNumberOf(['Ana', 'Ben', 'Cy'], 'Cy'), 2);
assert.equal(seatNumberOf(['Ana', 'Ben', 'Cy'], 'Zed'), -1);
assert.equal(seatNumberOf(['Ana', 'Ben', 'Ana'], 'Ana'), 0); // first match wins; 0 is a real answer
assert.equal(seatNumberOf([], 'Ana'), -1); // additional test: empty list
console.log('Solution 02: all tests passed');
```

**Approach:** The same scan as Problem 01, except the loop variable is the answer. Returning `index` ends the function at the first match, so a repeated name reports its first seat. `-1` after the loop means "not found": it can never be mistaken for a real seat.

**Dry run:** the call `seatNumberOf(['Ana', 'Ben', 'Cy'], 'Zed')`, step by step.

| Step | `index` | `guests[index]` | Equal to `'Zed'`? | Action |
|---|---|---|---|---|
| 1 | 0 | `'Ana'` | no | continue |
| 2 | 1 | `'Ben'` | no | continue |
| 3 | 2 | `'Cy'` | no | continue |
| end | 3 | loop stops | | `return -1` |

**Time complexity:** O(n), where n is the number of guests. A miss checks all n; a hit at position p checks p + 1.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A name in the first seat gives `0`, which is a found answer, so callers must compare with `-1`, not test truthiness. An empty list gives `-1`.

**Additional test:** `seatNumberOf([], 'Ana')` returns `-1` (also asserted in the code above).

### Solution 03: First Cheap Price

```js
const assert = require('node:assert/strict');

function firstCheapPrice(prices, limit) {
  for (let index = 0; index < prices.length; index++) {
    if (prices[index] < limit) {
      return prices[index];
    }
  }
  return undefined;
}

assert.equal(firstCheapPrice([12, 9, 4, 7], 8), 4);
assert.equal(firstCheapPrice([12, 9], 5), undefined);
assert.equal(firstCheapPrice([15, 0, 3], 5), 0); // a price of 0 is a valid answer
assert.equal(firstCheapPrice([], 5), undefined); // additional test: empty list
console.log('Solution 03: all tests passed');
```

**Approach:** This is `find` with the rule `price < limit` written into the loop. The element, not its position, is returned. `undefined` after the loop means "no element qualified". Because `0` can be a real answer, callers must test the result with `=== undefined`, not with `if (result)`.

**Dry run:** the call `firstCheapPrice([12, 9, 4, 7], 8)`, step by step.

| Step | `index` | `prices[index]` | Below 8? | Action |
|---|---|---|---|---|
| 1 | 0 | 12 | no | continue |
| 2 | 1 | 9 | no | continue |
| 3 | 2 | 4 | yes | `return 4` |

**Time complexity:** O(n), where n is the number of prices; the 7 is never examined here, but a missing or last match needs n checks.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list returns `undefined`. A first price of 0 below the limit is returned as `0`.

**Additional test:** `firstCheapPrice([], 5)` returns `undefined` (also asserted in the code above).

### Solution 04: Last Even Number

```js
const assert = require('node:assert/strict');

function lastEvenNumber(numbers) {
  for (let index = numbers.length - 1; index >= 0; index--) {
    if (numbers[index] % 2 === 0) {
      return numbers[index];
    }
  }
  return undefined;
}

assert.equal(lastEvenNumber([3, 8, 5, 6, 7]), 6);
assert.equal(lastEvenNumber([1, 3, 5]), undefined);
assert.equal(lastEvenNumber([0, 5]), 0);
assert.equal(lastEvenNumber([-4, 3]), -4); // additional test: a negative even number
console.log('Solution 04: all tests passed');
```

**Approach:** Walking from the back turns "last match" into "first match you meet", so the scan can end early. The loop must run for `index` equal to 0, so its test is `index >= 0`. Testing `% 2 === 0` works for negative numbers as well, because `-4 % 2` is `-0`, which equals `0`.

**Dry run:** the call `lastEvenNumber([3, 8, 5, 6, 7])`, step by step.

| Step | `index` | `numbers[index]` | Even? | Action |
|---|---|---|---|---|
| 1 | 4 | 7 | no | continue |
| 2 | 3 | 6 | yes | `return 6` |

**Time complexity:** O(n), where n is the length: 2 checks here, but n if there is no even number.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array makes `index` start at -1, so the loop never runs and the result is `undefined`. A lone `0` is returned as `0`.

**Additional test:** `lastEvenNumber([-4, 3])` returns `-4` (also asserted in the code above).

### Solution 05: Collect the Short Words

```js
const assert = require('node:assert/strict');

function shortWords(words, maxLength) {
  const kept = [];
  for (let index = 0; index < words.length; index++) {
    if (words[index].length <= maxLength) {
      kept.push(words[index]);
    }
  }
  return kept;
}

const words = ['tree', 'sun', 'mountain', 'sky'];
assert.deepEqual(shortWords(words, 3), ['sun', 'sky']);
assert.deepEqual(words, ['tree', 'sun', 'mountain', 'sky']); // the input is untouched
assert.deepEqual(shortWords(['tree', 'house'], 2), []);
assert.deepEqual(shortWords([], 5), []);
assert.deepEqual(shortWords(['a', 'bb', 'cc'], 2), ['a', 'bb', 'cc']); // additional test: a word of exactly maxLength is kept
console.log('Solution 05: all tests passed');
```

**Approach:** This is `filter` written by hand: a second array `kept` collects every element that passes the rule, and the function returns it. No element can be skipped, because a later word may still qualify, so there is no early exit. The input is only read, so it stays as it was.

**Dry run:** the call `shortWords(['tree', 'sun', 'mountain', 'sky'], 3)`, step by step.

| Step | `index` | `words[index]` | Length | At most 3? | `kept` afterwards |
|---|---|---|---|---|---|
| start | | | | | `[]` |
| 1 | 0 | `'tree'` | 4 | no | `[]` |
| 2 | 1 | `'sun'` | 3 | yes | `['sun']` |
| 3 | 2 | `'mountain'` | 8 | no | `['sun']` |
| 4 | 3 | `'sky'` | 3 | yes | `['sun', 'sky']` |

**Time complexity:** O(n), where n is the number of words: one check each.

**Space complexity:** O(1) auxiliary beyond the result, which holds up to n words (O(n) total with the output).

**Edge cases:** No qualifying word gives `[]` (never `undefined`). An empty input gives `[]`. A word whose length equals `maxLength` is kept.

**Additional test:** `shortWords(['a', 'bb', 'cc'], 2)` keeps all three words (also asserted in the code above).

### Solution 06: Any Blank Entry

```js
const assert = require('node:assert/strict');

function hasBlankEntry(entries) {
  for (let index = 0; index < entries.length; index++) {
    if (entries[index].trim() === '') {
      return true;
    }
  }
  return false;
}

assert.equal(hasBlankEntry(['Ana', '  ', 'Cy']), true);
assert.equal(hasBlankEntry(['Ana', 'Ben']), false);
assert.equal(hasBlankEntry([]), false);
assert.equal(hasBlankEntry(['']), true); // additional test: an empty string is blank too
console.log('Solution 06: all tests passed');
```

**Approach:** This is `some` by hand. The question "is there at least one blank entry" is settled by the first blank one, so `return true` sits inside the loop. Trimming first means entries made only of spaces count as blank. `return false` after the loop says "every entry was checked, none was blank".

**Dry run:** the call `hasBlankEntry(['Ana', '  ', 'Cy'])`, step by step.

| Step | `index` | `entries[index]` | After `trim()` | Blank? | Action |
|---|---|---|---|---|---|
| 1 | 0 | `'Ana'` | `'Ana'` | no | continue |
| 2 | 1 | `'  '` | `''` | yes | `return true` |

**Time complexity:** O(n), where n is the number of entries (1 to n checks, depending on where the first blank sits).

**Space complexity:** O(1) auxiliary. (`trim` makes a temporary string for each entry, which is not stored.)

**Edge cases:** An empty list returns `false`. An empty string is blank.

**Additional test:** `hasBlankEntry([''])` returns `true` (also asserted in the code above).

### Solution 07: All Readings Valid

```js
const assert = require('node:assert/strict');

function allReadingsValid(readings, low, high) {
  for (let index = 0; index < readings.length; index++) {
    if (readings[index] < low || readings[index] > high) {
      return false;
    }
  }
  return true;
}

assert.equal(allReadingsValid([40, 55, 70], 0, 100), true);
assert.equal(allReadingsValid([40, 120, 70], 0, 100), false);
assert.equal(allReadingsValid([], 0, 100), true);
assert.equal(allReadingsValid([0, 100], 0, 100), true); // additional test: both bounds are included
console.log('Solution 07: all tests passed');
```

**Approach:** This is `every` by hand, with the mirror image of the "any" shape: the loop looks for a **counterexample**, a reading outside the range, and returns `false` the moment it finds one. If the loop ends without finding one, `return true` after the loop is correct. For an empty array that is also correct: there is no counterexample.

**Dry run:** the call `allReadingsValid([40, 120, 70], 0, 100)`, step by step.

| Step | `index` | `readings[index]` | Below 0 or above 100? | Action |
|---|---|---|---|---|
| 1 | 0 | 40 | no | continue |
| 2 | 1 | 120 | yes (`120 > 100`) | `return false` |

**Time complexity:** O(n), where n is the number of readings; 70 is never checked here, but an all-valid list needs n checks.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `true`. Readings equal to `low` or `high` are valid.

**Additional test:** `allReadingsValid([0, 100], 0, 100)` returns `true` (also asserted in the code above).

### Solution 08: Comparisons Until Found

```js
const assert = require('node:assert/strict');

function comparisonsUntilFound(items, target) {
  let comparisons = 0;
  for (let index = 0; index < items.length; index++) {
    comparisons = comparisons + 1;
    if (items[index] === target) {
      return comparisons;
    }
  }
  return comparisons;
}

assert.equal(comparisonsUntilFound(['a', 'b', 'c', 'd'], 'c'), 3);
assert.equal(comparisonsUntilFound(['a', 'b', 'c', 'd'], 'z'), 4);
assert.equal(comparisonsUntilFound([], 'a'), 0);
assert.equal(comparisonsUntilFound(['a', 'b'], 'a'), 1); // additional test: found at once
console.log('Solution 08: all tests passed');
```

**Approach:** The counter goes up **before** the comparison, so the slot that matches is counted too. A hit at position `p` stops after `p + 1` comparisons. A miss runs the loop to the end, so the counter equals `items.length`, which is why the last line can return `comparisons`.

**Dry run:** the call `comparisonsUntilFound(['a', 'b', 'c', 'd'], 'c')`, step by step.

| Step | `index` | `comparisons` after adding | `items[index] === 'c'`? | Action |
|---|---|---|---|---|
| start | | 0 | | |
| 1 | 0 | 1 | no | continue |
| 2 | 1 | 2 | no | continue |
| 3 | 2 | 3 | yes | `return 3` |

**Time complexity:** O(n), where n is the number of items: the best case is 1 comparison and the worst case is n. This is the cost of every linear search.

**Space complexity:** O(1) auxiliary: one counter.

**Edge cases:** An empty array returns `0`. A match in slot 0 returns `1`, not `0`.

**Additional test:** `comparisonsUntilFound(['a', 'b'], 'a')` returns `1` (also asserted in the code above).

### Solution 09: Find With Any Rule

```js
const assert = require('node:assert/strict');

function findWithRule(items, rule) {
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index])) {
      return items[index];
    }
  }
  return undefined;
}

assert.equal(findWithRule([5, 12, 8, 20], (n) => n > 10), 12);
assert.equal(findWithRule(['kiwi', 'plum'], (word) => word.length > 4), undefined);
assert.equal(findWithRule(['kiwi', 'banana'], (word) => word.startsWith('b')), 'banana');

let calls = 0; // additional test: the rule runs only until the first match
const result = findWithRule([1, 2, 3, 4], (n) => {
  calls = calls + 1;
  return n === 2;
});
assert.equal(result, 2);
assert.equal(calls, 2);
console.log('Solution 09: all tests passed');
```

**Approach:** The loop is the loop of Problem 03, with the fixed condition replaced by a call to the parameter, `rule(items[index])`. `rule` is called with parentheses and the current element; it answers `true` or `false`. The caller passes the function **without** parentheses, because passing `rule()` would call it too early.

**Dry run:** the call `findWithRule([5, 12, 8, 20], (n) => n > 10)`, step by step.

| Step | `index` | `items[index]` | `rule(...)` | Action |
|---|---|---|---|---|
| 1 | 0 | 5 | `false` | continue |
| 2 | 1 | 12 | `true` | `return 12` |

**Time complexity:** O(n) rule calls in the worst case, where n is the number of items; 2 calls here.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns `undefined` without calling the rule. The result can itself be falsy (for example `0`), so callers compare with `undefined`.

**Additional test:** the rule is called only twice for `[1, 2, 3, 4]` with `n === 2` (also asserted in the code above).

### Solution 10: Let find Do the Work

```js
const assert = require('node:assert/strict');

function firstLongWord(words, minLength) {
  return words.find((word) => word.length >= minLength);
}

assert.equal(firstLongWord(['pen', 'table', 'chair'], 5), 'table');
assert.equal(firstLongWord(['pen', 'ink'], 5), undefined);
assert.equal(firstLongWord([], 3), undefined);
assert.equal(firstLongWord(['ox', 'cat'], 0), 'ox'); // additional test: every word qualifies, so the first wins
console.log('Solution 10: all tests passed');
```

**Approach:** `find` is the loop of Problem 09 already written: it calls the rule on each element from the front, returns the first element that gets `true`, and returns `undefined` if none does. The arrow function `(word) => word.length >= minLength` is the rule, and it can read `minLength` because it is written inside `firstLongWord`.

**Dry run:** the call `firstLongWord(['pen', 'table', 'chair'], 5)`, step by step inside `find`.

| Step | `word` | `word.length >= 5` | What `find` does |
|---|---|---|---|
| 1 | `'pen'` | `false` (3) | tries the next word |
| 2 | `'table'` | `true` (5) | stops and returns `'table'` |

`'chair'` is never examined.

**Time complexity:** O(n), where n is the number of words (checks until the first match, at most n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array gives `undefined`. When `minLength` is 0 the first word qualifies.

**Additional test:** `firstLongWord(['ox', 'cat'], 0)` returns `'ox'` (also asserted in the code above).

### Solution 11: First Negative Position

```js
const assert = require('node:assert/strict');

function firstNegativePosition(numbers) {
  return numbers.findIndex((number) => number < 0);
}

assert.equal(firstNegativePosition([4, 9, -2, 7, -8]), 2);
assert.equal(firstNegativePosition([1, 2, 3]), -1);
assert.equal(firstNegativePosition([-1]), 0);
assert.equal(firstNegativePosition([0, 5]), -1); // additional test: zero is not negative
assert.equal(firstNegativePosition([]), -1);
console.log('Solution 11: all tests passed');
```

**Approach:** `findIndex` runs the rule on each element from the front and returns the **position** of the first element that gets `true`, or `-1` if none does. That is exactly the answer wanted, so the result is returned unchanged. The rule `(number) => number < 0` is a predicate: one element in, `true` or `false` out.

**Dry run:** the call `firstNegativePosition([4, 9, -2, 7, -8])`, step by step inside `findIndex`.

| Step | Position | `number` | `number < 0` | What `findIndex` does |
|---|---|---|---|---|
| 1 | 0 | 4 | `false` | continue |
| 2 | 1 | 9 | `false` | continue |
| 3 | 2 | -2 | `true` | stops and returns 2 |

**Time complexity:** O(n), where n is the length (up to n rule calls; 3 here).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array gives `-1`. A negative number in slot 0 gives `0`, so callers must compare with `-1`, not test truthiness.

**Additional test:** `firstNegativePosition([0, 5])` returns `-1` (also asserted in the code above).

### Solution 12: Affordable Basket Verdict

```js
const assert = require('node:assert/strict');

function basketVerdict(prices, budget) {
  if (prices.length === 0) {
    return 'empty';
  }
  const fits = (price) => price <= budget;
  if (prices.every(fits)) {
    return 'all';
  }
  if (prices.some(fits)) {
    return 'mixed';
  }
  return 'none';
}

assert.equal(basketVerdict([3, 5, 9], 10), 'all');
assert.equal(basketVerdict([30, 50], 10), 'none');
assert.equal(basketVerdict([3, 50], 10), 'mixed');
assert.equal(basketVerdict([], 10), 'empty');
assert.equal(basketVerdict([10], 10), 'all'); // additional test: a price equal to the budget fits
console.log('Solution 12: all tests passed');
```

**Approach:** The empty basket is decided first, because on `[]` the method `every` answers `true` ("no price breaks the rule") and `some` answers `false`, so without the early `return 'empty'` an empty basket would be reported as `'all'`. For a non-empty basket the order of the next two questions matters too: if every price fits the answer is `'all'`; if not, then one fitting price makes it `'mixed'`; and if none fits it is `'none'`. The rule `fits` is written once and handed to both methods.

**Dry run:** the call `basketVerdict([3, 50], 10)`, step by step.

| Step | Question | How the method proceeds | Answer |
|---|---|---|---|
| 1 | empty? | `prices.length` is 2 | no, continue |
| 2 | `every(fits)` | 3 fits; 50 does not, so it stops | `false` |
| 3 | `some(fits)` | 3 fits, so it stops at once | `true`: `return 'mixed'` |

**Time complexity:** O(n), where n is the number of prices: each method makes at most n checks, and both stop early when they can.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty basket returns `'empty'`. A single price equal to the budget returns `'all'`. A single price above the budget returns `'none'`.

**Additional test:** `basketVerdict([10], 10)` returns `'all'` (also asserted in the code above).

### Solution 13: Last Position by Remembering

```js
const assert = require('node:assert/strict');

function latestPositionOf(items, target) {
  let lastSeen = -1;
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      lastSeen = index;
    }
  }
  return lastSeen;
}

assert.equal(latestPositionOf([2, 7, 2, 9, 2], 2), 4);
assert.equal(latestPositionOf([1, 2], 5), -1);
assert.equal(latestPositionOf([3], 3), 0);
assert.equal(latestPositionOf([2, 2], 2), 1); // additional test: back-to-back matches
console.log('Solution 13: all tests passed');
```

**Approach:** `lastSeen` is "the position of the latest match so far", and `-1` means "none yet". Every match overwrites it, so when the loop ends it holds the last match. Nothing inside the loop can tell that a match is the final one, so no early exit is possible and all n slots are checked.

**Dry run:** the call `latestPositionOf([2, 7, 2, 9, 2], 2)`, step by step.

| Step | `index` | `items[index]` | Equal to 2? | `lastSeen` afterwards |
|---|---|---|---|---|
| start | | | | -1 |
| 1 | 0 | 2 | yes | 0 |
| 2 | 1 | 7 | no | 0 |
| 3 | 2 | 2 | yes | 2 |
| 4 | 3 | 9 | no | 2 |
| 5 | 4 | 2 | yes | 4 |

**Time complexity:** O(n), where n is the length: always n checks.

**Space complexity:** O(1) auxiliary: one variable.

**Edge cases:** No match returns `-1`. An empty array returns `-1`.

#### Improved approach: scan from the back

```js
const assert = require('node:assert/strict');

function latestPositionOf(items, target) {
  for (let index = items.length - 1; index >= 0; index--) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

assert.equal(latestPositionOf([2, 7, 2, 9, 2], 2), 4);
assert.equal(latestPositionOf([1, 2], 5), -1);
assert.equal(latestPositionOf([3], 3), 0);
console.log('Solution 13 (backwards): all tests passed');
```

**Trade-offs:** Starting from the back makes the first hit the last match, so the scan can stop early: 1 check for `[2, 7, 2, 9, 2]`. Both versions are O(n) in the worst case, but the backward one often does far less work. The forward version is useful when the loop must visit every slot anyway.

**Additional test:** `latestPositionOf([2, 2], 2)` returns `1` (also asserted in the first code block).

### Solution 14: Names of the Adults

```js
const assert = require('node:assert/strict');

function adultNames(people) {
  return people
    .filter((person) => person.age >= 18)
    .map((person) => person.name);
}

const people = [
  { name: 'Ana', age: 17 },
  { name: 'Ben', age: 30 },
  { name: 'Cy', age: 18 },
];
assert.deepEqual(adultNames(people), ['Ben', 'Cy']);
assert.equal(people.length, 3); // the input is untouched
assert.deepEqual(adultNames([{ name: 'Di', age: 5 }]), []);
assert.deepEqual(adultNames([]), []);
assert.deepEqual(adultNames([{ name: 'Eli', age: 18 }]), ['Eli']); // additional test: exactly 18
console.log('Solution 14: all tests passed');
```

**Approach:** Two stages, each building a new array. `filter` keeps the people whose `age` passes the rule (the **same objects**, in order). `map` then replaces each remaining person with their `name`. Splitting "who stays" from "what to report" keeps each rule small.

**Dry run:** the call `adultNames(people)`.

| Stage | Input | Result |
|---|---|---|
| start | `Ana (17)`, `Ben (30)`, `Cy (18)` | |
| `filter` rule `age >= 18` | 17: no, 30: yes, 18: yes | `[Ben, Cy]` (objects) |
| `map` to `name` | `Ben`, `Cy` | `['Ben', 'Cy']` |

**Time complexity:** O(n), where n is the number of people: one pass for `filter`, then one over the k survivors for `map`.

**Space complexity:** O(k) auxiliary for the filtered array, plus O(k) for the result, where k is the number of adults.

**Edge cases:** No adults gives `[]`. An empty input gives `[]`. Age exactly 18 passes.

**Additional test:** `adultNames([{ name: 'Eli', age: 18 }])` returns `['Eli']` (also asserted in the code above).

### Solution 15: Cheapest Product

```js
const assert = require('node:assert/strict');

function cheapestProduct(products) {
  if (products.length === 0) {
    return null;
  }
  let best = products[0];
  for (let index = 1; index < products.length; index++) {
    if (products[index].price < best.price) {
      best = products[index];
    }
  }
  return best;
}

const products = [
  { name: 'Pen', price: 3 },
  { name: 'Ruler', price: 2 },
  { name: 'Tape', price: 2 },
];
assert.equal(cheapestProduct(products), products[1]); // the very same object, and the earlier tie
assert.equal(cheapestProduct([]), null);
const single = [{ name: 'Glue', price: 9 }];
assert.equal(cheapestProduct(single), single[0]); // additional test: one product
console.log('Solution 15: all tests passed');
```

**Approach:** The best-so-far is a **product**, and each later product challenges it by price. Starting from `products[0]` keeps `best` a real element, and the empty check protects that read. The strict `<` means a later product with an equal price never replaces the earlier one. Returning `best` hands back the object that is in the array, not a copy.

**Dry run:** the call `cheapestProduct(products)` with Pen 3, Ruler 2, Tape 2.

| Step | `index` | `products[index].price` | Less than `best.price`? | `best` afterwards |
|---|---|---|---|---|
| start | | | | Pen (3) |
| 1 | 1 | 2 | `2 < 3`: yes | Ruler (2) |
| 2 | 2 | 2 | `2 < 2`: no | Ruler (2) |

**Time complexity:** O(n), where n is the number of products: every product must be seen.

**Space complexity:** O(1) auxiliary: one variable holding a reference.

**Edge cases:** An empty array returns `null` before any read. One product is returned as it is. Ties keep the first.

**Additional test:** a one-product array returns that same object (also asserted in the code above).

### Solution 16: Fix the Cold Snap Search

```js
const assert = require('node:assert/strict');

function coldestReading(readings) {
  if (readings.length === 0) {
    return null;
  }
  let coldest = readings[0];
  for (let index = 1; index < readings.length; index++) {
    if (readings[index] < coldest) {
      coldest = readings[index];
    }
  }
  return coldest;
}

assert.equal(coldestReading([4, 7, 2]), 2);
assert.equal(coldestReading([-3, -8, -1]), -8);
assert.equal(coldestReading([]), null);
assert.equal(coldestReading([5]), 5); // additional test: a single reading
console.log('Solution 16: all tests passed');
```

**Approach:** The bug is the invented starting value `0`: it wins whenever every reading is above `0`. The fix is to start from a real element, `readings[0]`, which means an empty array must be handled first (there is no `readings[0]`) and the loop can begin at index 1. After the fix the answer is always an element of the array.

**Dry run:** the call `coldestReading([4, 7, 2])`, buggy start against fixed start.

| Step | `index` | `readings[index]` | Buggy `coldest` (starts 0) | Fixed `coldest` (starts 4) |
|---|---|---|---|---|
| start | | | 0 | 4 |
| 1 | 1 | 7 | 0 (`7 < 0` is false) | 4 (`7 < 4` is false) |
| 2 | 2 | 2 | 0 (`2 < 0` is false) | 2 (`2 < 4` is true) |

The buggy version returns `0`, which is not in the array; the fixed one returns 2.

**Time complexity:** O(n), where n is the number of readings: every reading must be seen.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns `null`. A single reading returns itself, because the loop starts at index 1 and does not run. All-negative readings still work.

**Additional test:** `coldestReading([5])` returns `5` (also asserted in the code above).

### Solution 17: What Comes Back When Nothing Matches

```js
const assert = require('node:assert/strict');

function answersFor(items, target) {
  const matches = (item) => item === target;
  return {
    includes: items.includes(target),
    indexOf: items.indexOf(target),
    find: items.find(matches),
    findIndex: items.findIndex(matches),
    some: items.some(matches),
    every: items.every(matches),
    filter: items.filter(matches),
  };
}

assert.deepEqual(answersFor([1, 2, 3], 9), {
  includes: false, indexOf: -1, find: undefined, findIndex: -1, some: false, every: false, filter: [],
});
assert.deepEqual(answersFor([], 9), {
  includes: false, indexOf: -1, find: undefined, findIndex: -1, some: false, every: true, filter: [],
});
assert.deepEqual(answersFor([5, 9, 9], 9), {
  includes: true, indexOf: 1, find: 9, findIndex: 1, some: true, every: false, filter: [9, 9],
}); // additional test: a target that is present
console.log('Solution 17: all tests passed');
```

**Approach:** The rule `matches` is written once and passed to the five rule-based methods. `includes` and `indexOf` take the value directly. Reading the outputs side by side shows the pattern: **yes or no** methods answer `false` when nothing matches, **position** methods answer `-1`, `find` answers `undefined`, `filter` answers `[]`. Only `every` is `true` on an empty array, because it fails only when it meets a counterexample.

**Dry run (call `answersFor([5, 9, 9], 9)`):**

| Call | How the method proceeds | Result |
|---|---|---|
| `includes(9)` | slot 0 is 5, slot 1 is 9: stop | `true` |
| `indexOf(9)` | same scan | `1` |
| `find(matches)` | first element that equals 9 | `9` |
| `findIndex(matches)` | position of that element | `1` |
| `some(matches)` | stops at slot 1 | `true` |
| `every(matches)` | slot 0 fails (`5 === 9` is false): stops | `false` |
| `filter(matches)` | tests all three slots | `[9, 9]` |

**Time complexity:** O(n), where n is the length: each of the seven calls scans at most n elements, so the total is at most 7n checks, still O(n).

**Space complexity:** O(k) auxiliary for the `filter` result, where k is the number of matches (and a constant for the rest).

**Edge cases:** On `[]` every method returns its "nothing" answer, except `every`, which returns `true`.

**Additional test:** `answersFor([5, 9, 9], 9)` with a target that is present (also asserted in the code above).

### Solution 18: Every Position of a Value

```js
const assert = require('node:assert/strict');

function positionsOf(items, target) {
  const positions = [];
  for (let index = 0; index < items.length; index++) {
    if (items[index] === target) {
      positions.push(index);
    }
  }
  return positions;
}

assert.deepEqual(positionsOf(['a', 'b', 'a', 'c', 'a'], 'a'), [0, 2, 4]);
assert.deepEqual(positionsOf([1, 2], 5), []);
assert.deepEqual(positionsOf([7, 7], 7), [0, 1]);
assert.deepEqual(positionsOf([], 1), []); // additional test: empty array
console.log('Solution 18: all tests passed');
```

**Approach:** This is the "collect" shape from the lesson, but it stores the **index** of each match instead of the element. Any later slot could match too, so the scan makes all n checks. Because positions are pushed as the loop advances, they come out in increasing order.

**Dry run:** the call `positionsOf(['a', 'b', 'a', 'c', 'a'], 'a')`, step by step.

| Step | `index` | `items[index]` | Match? | `positions` afterwards |
|---|---|---|---|---|
| start | | | | `[]` |
| 1 | 0 | `'a'` | yes | `[0]` |
| 2 | 1 | `'b'` | no | `[0]` |
| 3 | 2 | `'a'` | yes | `[0, 2]` |
| 4 | 3 | `'c'` | no | `[0, 2]` |
| 5 | 4 | `'a'` | yes | `[0, 2, 4]` |

**Time complexity:** O(n), where n is the length: always n checks.

**Space complexity:** O(k) for the returned array, where k is the number of matches; O(1) otherwise.

**Edge cases:** No match returns `[]`. An empty array returns `[]`.

**Additional test:** `positionsOf([], 1)` returns `[]` (also asserted in the code above).

### Solution 19: Silver Medal Score

```js
const assert = require('node:assert/strict');

function silverMedalScore(scores) {
  let first = null;
  let second = null;
  for (let index = 0; index < scores.length; index++) {
    const score = scores[index];
    if (first === null || score > first) {
      second = first;
      first = score;
    } else if (second === null || score > second) {
      second = score;
    }
  }
  return second;
}

assert.equal(silverMedalScore([90, 95, 80]), 90);
assert.equal(silverMedalScore([90, 95, 95, 80]), 95);
assert.equal(silverMedalScore([70]), null);
assert.equal(silverMedalScore([]), null);
assert.equal(silverMedalScore([-5, -8, -2]), -5); // additional test: all negative
console.log('Solution 19: all tests passed');
```

**Approach:** `first` and `second` start as `null`, meaning "nobody yet", so no made-up starting number can win. A score above `first` pushes the old first place down into `second` **before** `first` is overwritten (save before you overwrite). Any other score may still take second place: it does so if second place is empty or if the score is above `second`. A score equal to `first` is not above it, so it falls into the second branch, which is how a repeated top score earns silver.

**Dry run:** the call `silverMedalScore([90, 95, 95, 80])`, step by step.

| Step | `score` | Branch taken | `first` | `second` |
|---|---|---|---|---|
| start | | | `null` | `null` |
| 1 | 90 | `first === null`: take gold | 90 | `null` |
| 2 | 95 | `95 > 90`: old gold slides down | 95 | 90 |
| 3 | 95 | not above 95; `95 > 90`: silver | 95 | 95 |
| 4 | 80 | not above 95; `80 > 95` is false | 95 | 95 |

**Time complexity:** O(n), where n is the number of scores: one pass.

**Space complexity:** O(1) auxiliary: two variables.

**Edge cases:** One score leaves `second` as `null`. An empty array also returns `null`. Negative scores work because nothing is compared with `0`.

**Additional test:** `silverMedalScore([-5, -8, -2])` returns `-5` (also asserted in the code above).

### Solution 20: Latest Login of a User

```js
const assert = require('node:assert/strict');

function latestLoginTime(logins, user) {
  const latest = logins.findLast((login) => login.user === user);
  return latest === undefined ? null : latest.time;
}

const logins = [
  { user: 'ana', time: 900 },
  { user: 'ben', time: 915 },
  { user: 'ana', time: 1000 },
];
assert.equal(latestLoginTime(logins, 'ana'), 1000);
assert.equal(latestLoginTime(logins, 'ben'), 915);
assert.equal(latestLoginTime(logins, 'zed'), null);
assert.equal(latestLoginTime([], 'ana'), null);
assert.equal(latestLoginTime([{ user: 'ana', time: 0 }], 'ana'), 0); // additional test: time 0 is a real answer
console.log('Solution 20: all tests passed');
```

**Approach:** `findLast` runs the rule on the elements from the **back** and returns the first element that passes, which in a time-ordered list is the latest login of that user. It returns `undefined` when nothing matches. The function compares with `undefined` explicitly, so a login at time `0` is still returned as `0`; a shortcut such as `latest && latest.time` would turn that login into a wrong answer. Returning `null` for "never logged in" is the contract this problem sets.

**Dry run:** the call `latestLoginTime(logins, 'ana')`, step by step inside `findLast`.

| Step | Position (from the back) | `login.user` | Equals `'ana'`? | What `findLast` does |
|---|---|---|---|---|
| 1 | 2 | `'ana'` | yes | stops and returns that login |

The function then returns that login's `time`, 1000. For `'ben'` it would check position 2 (no) and position 1 (yes).

**Time complexity:** O(n), where n is the number of logins: at most n rule calls; the scan stops at the first hit from the back.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An unknown user, or an empty log, returns `null`. A single login of time 0 returns `0`.

**Additional test:** `latestLoginTime([{ user: 'ana', time: 0 }], 'ana')` returns `0` (also asserted in the code above).

### Solution 21: Find From a Starting Point

```js
const assert = require('node:assert/strict');

function findFrom(items, target, startIndex) {
  for (let index = startIndex; index < items.length; index++) {
    if (items[index] === target) {
      return index;
    }
  }
  return -1;
}

assert.equal(findFrom([4, 7, 4, 9], 4, 1), 2);
assert.equal(findFrom([4, 7, 4, 9], 4, 3), -1);
assert.equal(findFrom([4], 4, 5), -1);
assert.equal(findFrom([4, 7, 4], 4, 0), 0); // additional test: start 0 is the plain search
assert.equal(findFrom([4, 7, 4], 4, 2), 2); // the start slot itself is checked
console.log('Solution 21: all tests passed');
```

**Approach:** Only the loop header changes: `index` starts at `startIndex`. When `startIndex` is at or beyond `items.length`, the test `index < items.length` is false straight away, so the loop never runs and `-1` is returned. No special case is needed. Chaining calls gives all matches: search from `0`, then from `found + 1`, and so on.

**Dry run:** the call `findFrom([4, 7, 4, 9], 4, 1)`, step by step.

| Step | `index` | `items[index]` | Equal to 4? | Action |
|---|---|---|---|---|
| start | 1 | | | slot 0 is never looked at |
| 1 | 1 | 7 | no | continue |
| 2 | 2 | 4 | yes | `return 2` |

**Time complexity:** O(n), where n is the length: at most n - startIndex checks.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A start beyond the end returns `-1`. An empty array returns `-1`. The slot at `startIndex` counts.

**Additional test:** `findFrom([4, 7, 4], 4, 0)` returns `0`, and starting at 2 returns `2` (both asserted in the code above).

### Solution 22: Pick the Nth Match

```js
const assert = require('node:assert/strict');

function nthMatch(items, rule, n) {
  let matches = 0;
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index])) {
      matches = matches + 1;
      if (matches === n) {
        return items[index];
      }
    }
  }
  return undefined;
}

const aboveTen = (x) => x > 10;
assert.equal(nthMatch([4, 9, 12, 15, 20, 7], aboveTen, 2), 15);
assert.equal(nthMatch([4, 9, 12, 15, 20, 7], aboveTen, 4), undefined);
assert.equal(nthMatch([], aboveTen, 1), undefined);
assert.equal(nthMatch([4, 9, 12, 15, 20, 7], aboveTen, 1), 12); // additional test: n = 1 is the plain find
console.log('Solution 22: all tests passed');
```

**Approach:** `matches` counts how many elements have passed so far. It goes up only when the rule says `true`, and the moment it equals `n` the current element is the nth match, so the function returns at once. If the loop ends, fewer than `n` elements passed, so `undefined` is returned. With `n` equal to 1 this is exactly `find`.

**Dry run:** the call `nthMatch([4, 9, 12, 15, 20, 7], aboveTen, 2)`, step by step.

| Step | `index` | `items[index]` | `rule(...)` | `matches` afterwards | Action |
|---|---|---|---|---|---|
| start | | | | 0 | |
| 1 | 0 | 4 | `false` | 0 | continue |
| 2 | 1 | 9 | `false` | 0 | continue |
| 3 | 2 | 12 | `true` | 1 | `1 === 2`? no |
| 4 | 3 | 15 | `true` | 2 | `2 === 2`: `return 15` |

**Time complexity:** O(n), where n is the length: the rule is called until the nth match, at most n times.

**Space complexity:** O(1) auxiliary: one counter.

**Edge cases:** Fewer than `n` matches returns `undefined`. An empty array returns `undefined`.

**Additional test:** `nthMatch(..., aboveTen, 1)` returns `12` (also asserted in the code above).

### Solution 23: Restock by Product Code

```js
const assert = require('node:assert/strict');

function restock(products, code, amount) {
  for (let index = 0; index < products.length; index++) {
    if (products[index].code === code) {
      products[index].stock = products[index].stock + amount;
      return true;
    }
  }
  return false;
}

const products = [
  { code: 'A1', stock: 3 },
  { code: 'B2', stock: 0 },
];
assert.equal(restock(products, 'B2', 5), true);
assert.equal(products[1].stock, 5);
assert.equal(restock(products, 'Z9', 1), false);
assert.deepEqual(products, [{ code: 'A1', stock: 3 }, { code: 'B2', stock: 5 }]); // nothing else changed
assert.equal(restock([], 'A1', 1), false); // additional test: empty list
console.log('Solution 23: all tests passed');
```

**Approach:** Find the product whose `code` matches, then change its `stock`. The element read from the array is the **same object** that the array holds, so writing to its field changes the array's content; no copy is involved. The `return true` inside the loop reports success and ends the search, since codes are unique. `return false` after the loop means no product had that code and nothing was changed.

**Dry run:** the call `restock(products, 'B2', 5)`, step by step.

| Step | `index` | `products[index].code` | Equal to `'B2'`? | Action |
|---|---|---|---|---|
| 1 | 0 | `'A1'` | no | continue |
| 2 | 1 | `'B2'` | yes | stock `0 + 5` becomes 5, `return true` |

**Time complexity:** O(n), where n is the number of products: a search for the code, then one O(1) change.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An unknown code returns `false` and leaves every product as it was. An empty list returns `false`.

**Additional test:** `restock([], 'A1', 1)` returns `false` (also asserted in the code above).

### Solution 24: Open Tickets for a Team

```js
const assert = require('node:assert/strict');

function openTicketIds(tickets, team) {
  const ids = [];
  for (let index = 0; index < tickets.length; index++) {
    if (tickets[index].team === team && tickets[index].status === 'open') {
      ids.push(tickets[index].id);
    }
  }
  return ids;
}

const tickets = [
  { id: 1, team: 'web', status: 'open' },
  { id: 2, team: 'web', status: 'closed' },
  { id: 3, team: 'api', status: 'open' },
  { id: 4, team: 'web', status: 'open' },
];
assert.deepEqual(openTicketIds(tickets, 'web'), [1, 4]);
assert.deepEqual(openTicketIds(tickets, 'ops'), []);
assert.deepEqual(openTicketIds(tickets, 'api'), [3]);
assert.equal(tickets.length, 4); // the input is untouched
assert.deepEqual(openTicketIds([], 'web'), []); // additional test: empty list
console.log('Solution 24: all tests passed');
```

**Approach:** The rule has two parts joined by `&&`, so a ticket qualifies only when both hold. The loop collects the `id` field of qualifying tickets, which does the work of `filter` and `map` in one pass. It cannot stop early, because any later ticket may qualify.

**Dry run:** the call `openTicketIds(tickets, 'web')`, step by step.

| Step | `index` | `team` | `status` | Both conditions? | `ids` afterwards |
|---|---|---|---|---|---|
| start | | | | | `[]` |
| 1 | 0 | `'web'` | `'open'` | yes | `[1]` |
| 2 | 1 | `'web'` | `'closed'` | no (status) | `[1]` |
| 3 | 2 | `'api'` | `'open'` | no (team) | `[1]` |
| 4 | 3 | `'web'` | `'open'` | yes | `[1, 4]` |

**Time complexity:** O(n), where n is the number of tickets: one pass.

**Space complexity:** O(k) for the result, where k is the number of matching tickets; O(1) otherwise.

**Edge cases:** No matching ticket gives `[]`. An empty list gives `[]`.

**Additional test:** `openTicketIds([], 'web')` returns `[]` (also asserted in the code above).

### Solution 25: Look Up by Email

```js
const assert = require('node:assert/strict');

function findUserByEmail(users, typedEmail) {
  const wanted = typedEmail.trim().toLowerCase();
  for (let index = 0; index < users.length; index++) {
    if (users[index].email.toLowerCase() === wanted) {
      return users[index];
    }
  }
  return null;
}

const users = [
  { id: 1, email: 'ana@mail.com' },
  { id: 2, email: 'Ben@Mail.com' },
];
assert.equal(findUserByEmail(users, '  BEN@mail.COM '), users[1]); // the very same object
assert.equal(findUserByEmail(users, 'zed@mail.com'), null);
assert.equal(findUserByEmail(users, 'ana@mail.com'), users[0]);
assert.equal(findUserByEmail([], 'ana@mail.com'), null); // additional test: empty list
console.log('Solution 25: all tests passed');
```

**Approach:** Comparison works only when both sides are written the same way, so both are normalised: the typed text is trimmed and lowercased **once**, before the loop, and each stored email is lowercased as it is compared. A match returns the user object itself. `null` after the loop is the explicit "nobody has this email" answer, chosen instead of `undefined` so that callers can see it was deliberate.

**Dry run:** the call `findUserByEmail(users, '  BEN@mail.COM ')`, step by step.

| Step | `wanted` | `index` | Stored email lowercased | Equal? | Action |
|---|---|---|---|---|---|
| start | `'ben@mail.com'` | | | | |
| 1 | | 0 | `'ana@mail.com'` | no | continue |
| 2 | | 1 | `'ben@mail.com'` | yes | `return users[1]` |

**Time complexity:** O(n · L), where n is the number of users and L is the length of an email, since each comparison lowercases a string. For ordinary emails L is small, so we write O(n).

**Space complexity:** O(1) auxiliary besides short temporary strings.

**Edge cases:** An empty list returns `null`. Spaces inside the typed text are not removed, only the ones at the ends.

**Additional test:** `findUserByEmail([], 'ana@mail.com')` returns `null` (also asserted in the code above).

### Solution 26: Last Best Day

```js
const assert = require('node:assert/strict');

function lastBestDay(sales) {
  if (sales.length === 0) {
    return -1;
  }
  let bestDay = 0;
  for (let index = 1; index < sales.length; index++) {
    if (sales[index] >= sales[bestDay]) {
      bestDay = index;
    }
  }
  return bestDay;
}

assert.equal(lastBestDay([5, 9, 3, 9, 2]), 3);
assert.equal(lastBestDay([4]), 0);
assert.equal(lastBestDay([]), -1);
assert.equal(lastBestDay([2, 8, 8]), 2); // additional test: the tie is at the end
console.log('Solution 26: all tests passed');
```

**Approach:** `bestDay` holds a **position**, so the best value is always `sales[bestDay]`. Starting from position 0 (after the empty check) keeps it a real position. The comparison is `>=`, not `>`: a later day that ties the best takes over, which is what "the latest of them" requires. With `>` the answer would be the earliest.

**Dry run:** the call `lastBestDay([5, 9, 3, 9, 2])`, step by step.

| Step | `index` | `sales[index]` | Compared with `sales[bestDay]` | `bestDay` afterwards |
|---|---|---|---|---|
| start | | | | 0 (value 5) |
| 1 | 1 | 9 | `9 >= 5`: yes | 1 |
| 2 | 2 | 3 | `3 >= 9`: no | 1 |
| 3 | 3 | 9 | `9 >= 9`: yes (tie) | 3 |
| 4 | 4 | 2 | `2 >= 9`: no | 3 |

**Time complexity:** O(n), where n is the number of days: every day must be seen.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array returns `-1` before any read. One day returns `0`. Equal values in a row return the last position.

**Additional test:** `lastBestDay([2, 8, 8])` returns `2` (also asserted in the code above).

### Solution 27: Where the Order Breaks

```js
const assert = require('node:assert/strict');

function firstBreakPosition(numbers) {
  for (let index = 1; index < numbers.length; index++) {
    if (numbers[index] < numbers[index - 1]) {
      return index;
    }
  }
  return -1;
}

assert.equal(firstBreakPosition([1, 3, 5, 4, 9]), 3);
assert.equal(firstBreakPosition([1, 2, 2, 3]), -1);
assert.equal(firstBreakPosition([9, 4]), 1);
assert.equal(firstBreakPosition([]), -1);
assert.equal(firstBreakPosition([7]), -1); // additional test: one element has nothing to compare
console.log('Solution 27: all tests passed');
```

**Approach:** An element can only be judged against its predecessor, so the loop starts at index 1 (slot 0 has nothing behind it). The first time `numbers[index]` is smaller than `numbers[index - 1]`, the order has broken, so the function returns that position at once. Equal neighbours do not trigger `<`, which matches the "equal is fine" rule. `-1` after the loop means the list never went down.

**Dry run:** the call `firstBreakPosition([1, 3, 5, 4, 9])`, step by step.

| Step | `index` | `numbers[index]` | `numbers[index - 1]` | Smaller? | Action |
|---|---|---|---|---|---|
| 1 | 1 | 3 | 1 | no | continue |
| 2 | 2 | 5 | 3 | no | continue |
| 3 | 3 | 4 | 5 | yes | `return 3` |

**Time complexity:** O(n), where n is the length: at most n - 1 comparisons, fewer when the break comes early.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array or one element has no pairs, so the loop never runs and the result is `-1`.

**Additional test:** `firstBreakPosition([7])` returns `-1` (also asserted in the code above).

### Solution 28: Not Yet Invited

```js
const assert = require('node:assert/strict');

function notYetInvited(everyone, invited) {
  return everyone.filter((name) => !invited.includes(name));
}

assert.deepEqual(notYetInvited(['Ana', 'Ben', 'Cy', 'Di'], ['Cy', 'Ana']), ['Ben', 'Di']);
assert.deepEqual(notYetInvited(['Ana'], []), ['Ana']);
assert.deepEqual(notYetInvited([], ['Ana']), []);
const everyone = ['Ana', 'Ben'];
assert.deepEqual(notYetInvited(everyone, ['Ana', 'Ben']), []); // additional test: everyone is invited
assert.deepEqual(everyone, ['Ana', 'Ben']); // the input is untouched
console.log('Solution 28: all tests passed');
```

**Approach:** The outer scan (`filter`) visits each name in `everyone`. The rule for each name is itself a search: `invited.includes(name)` scans the `invited` list. The `!` turns "is on the list" into "is not on the list", so only missing names are kept, in their original order. A search inside a search multiplies the work.

**Dry run:** the call `notYetInvited(['Ana', 'Ben', 'Cy', 'Di'], ['Cy', 'Ana'])`, step by step.

| Step | `name` | `invited.includes(name)` (checks) | Kept? | Result so far |
|---|---|---|---|---|
| 1 | `'Ana'` | `true` (found at slot 1: 2 checks) | no | `[]` |
| 2 | `'Ben'` | `false` (2 checks) | yes | `['Ben']` |
| 3 | `'Cy'` | `true` (found at slot 0: 1 check) | no | `['Ben']` |
| 4 | `'Di'` | `false` (2 checks) | yes | `['Ben', 'Di']` |

**Time complexity:** O(n · m) in the worst case, where n is `everyone.length` and m is `invited.length`: each of the n names may scan all m invited names. With 1,000 people and 1,000 invitations that is about a million checks; later topics show a way to make each check O(1).

**Space complexity:** O(k) for the result, where k is the number of names kept.

**Edge cases:** An empty `invited` keeps everyone. An empty `everyone` gives `[]`.

**Additional test:** `notYetInvited(['Ana', 'Ben'], ['Ana', 'Ben'])` returns `[]` (also asserted in the code above).

### Solution 29: Start at the First Big Order

```js
const assert = require('node:assert/strict');

function ordersFromFirstBig(orders, limit) {
  const start = orders.findIndex((amount) => amount > limit);
  if (start === -1) {
    return [];
  }
  return orders.slice(start);
}

assert.deepEqual(ordersFromFirstBig([40, 90, 130, 20, 150], 100), [130, 20, 150]);
assert.deepEqual(ordersFromFirstBig([1, 2], 100), []);
assert.deepEqual(ordersFromFirstBig([200, 5], 100), [200, 5]);
assert.deepEqual(ordersFromFirstBig([], 100), []);
const orders = [40, 130];
assert.notEqual(ordersFromFirstBig(orders, 100), orders); // additional test: a new array, not the input itself
assert.deepEqual(orders, [40, 130]);
console.log('Solution 29: all tests passed');
```

**Approach:** `findIndex` returns the start position, or `-1` when no order is big. The `-1` must be handled **before** `slice`: `orders.slice(-1)` means "the last element", so a missing match would wrongly return one order instead of none. With a real position, `slice(start)` copies from that slot to the end into a **new** array.

**Dry run:** the call `ordersFromFirstBig([40, 90, 130, 20, 150], 100)`, step by step.

| Step | Action | Value |
|---|---|---|
| 1 | `findIndex(amount > 100)`: 40 no, 90 no, 130 yes | `start = 2` |
| 2 | `start === -1`? | no |
| 3 | `orders.slice(2)` | `[130, 20, 150]` |

**Time complexity:** O(n), where n is the length: the search is at most n checks and the copy at most n elements.

**Space complexity:** O(k) for the result, where k is the number of orders from the first big one onwards.

**Edge cases:** No big order returns `[]`. An empty array returns `[]`. A big first order returns a copy of the whole array.

**Additional test:** the result is a different array from the input, and the input is unchanged (asserted in the code above).

### Solution 30: Nearest Match to a Position

```js
const assert = require('node:assert/strict');

function nearestPositionOf(items, target, from) {
  for (let distance = 0; distance < items.length; distance++) {
    const left = from - distance;
    if (left >= 0 && items[left] === target) {
      return left;
    }
    const right = from + distance;
    if (right < items.length && items[right] === target) {
      return right;
    }
  }
  return -1;
}

assert.equal(nearestPositionOf(['a', 'b', 'a', 'c', 'a'], 'a', 3), 2);
assert.equal(nearestPositionOf(['x', 'y', 'z', 'x'], 'x', 2), 3);
assert.equal(nearestPositionOf(['x'], 'q', 0), -1);
assert.equal(nearestPositionOf([], 'x', 0), -1);
assert.equal(nearestPositionOf(['x', 'y', 'x'], 'x', 1), 0); // additional test: equal distance, the left one wins
assert.equal(nearestPositionOf(['a', 'b', 'c'], 'b', 1), 1); // the slot at from is distance 0
console.log('Solution 30: all tests passed');
```

**Approach:** Distance 0 is the slot at `from`; distance `d` has two candidates, `from - d` on the left and `from + d` on the right. Each is tested only after a bounds check (`left >= 0`, `right < items.length`) so the code never reads outside the array. Because the left candidate is tested first, a tie at the same distance returns the smaller position. The largest distance ever needed is `max(from, items.length - 1 - from)`, which is below `items.length`, so the loop covers every slot. At distance 0 both candidates are the same slot, which is harmless.

**Dry run:** the call `nearestPositionOf(['x', 'y', 'z', 'x'], 'x', 2)`, step by step.

| `distance` | `left` | Left matches? | `right` | Right matches? | Action |
|---|---|---|---|---|---|
| 0 | 2 | `'z'` no | 2 | `'z'` no | continue |
| 1 | 1 | `'y'` no | 3 | `'x'` yes | `return 3` |

**Time complexity:** O(n), where n is the length: at most n distances with two checks each.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty array never enters the loop and returns `-1`. A match at `from` returns `from`. A match only on one side is found once the distance reaches it.

**Additional test:** `nearestPositionOf(['x', 'y', 'x'], 'x', 1)` returns `0` (also asserted in the code above).

### Solution 31: Autocomplete Suggestions

```js
const assert = require('node:assert/strict');

function suggest(words, typed, limit) {
  const wanted = typed.toLowerCase();
  const suggestions = [];
  for (let index = 0; index < words.length && suggestions.length < limit; index++) {
    if (words[index].toLowerCase().startsWith(wanted)) {
      suggestions.push(words[index]);
    }
  }
  return suggestions;
}

const words = ['Apple', 'apricot', 'banana', 'Avocado', 'apron'];
assert.deepEqual(suggest(words, 'ap', 2), ['Apple', 'apricot']);
assert.deepEqual(suggest(words, 'AP', 10), ['Apple', 'apricot', 'apron']);
assert.deepEqual(suggest(['Apple', 'banana'], 'zz', 5), []);
assert.deepEqual(suggest(['Apple', 'apricot', null], 'ap', 2), ['Apple', 'apricot']); // additional test: null is never touched
assert.deepEqual(suggest(['Apple', null], 'ap', 0), []); // limit 0 examines nothing
console.log('Solution 31: all tests passed');
```

**Approach:** The loop has two conditions joined by `&&`: there are still words to look at, and fewer than `limit` suggestions are collected. When the limit is reached the second condition fails and the loop ends, so later words are never examined (the test with a `null` after the limit would crash on `null.toLowerCase()` if they were). Lowercasing `typed` once outside the loop saves repeated work, and pushing `words[index]`, not the lowercased copy, keeps the original capitals. With `limit` 0 the loop does not even start.

**Dry run:** the call `suggest(['Apple', 'apricot', 'banana', 'Avocado', 'apron'], 'ap', 2)`, step by step.

| Step | `index` | `suggestions.length < 2`? | Word, lowercased | Starts with `'ap'`? | `suggestions` afterwards |
|---|---|---|---|---|---|
| start | 0 | yes (0) | | | `[]` |
| 1 | 0 | yes | `'apple'` | yes | `['Apple']` |
| 2 | 1 | yes (1) | `'apricot'` | yes | `['Apple', 'apricot']` |
| end | 2 | no (2): loop stops | | | `['Apple', 'apricot']` |

**Time complexity:** O(n), where n is the number of words, in the worst case (fewer than `limit` matches). With enough matches, the scan stops after the position of the `limit`-th match.

**Space complexity:** O(k) for the result, where k is at most `limit`.

**Edge cases:** `limit` 0 returns `[]`. An empty `typed` matches every word (every string starts with `''`), so the first `limit` words are returned. No match returns `[]`.

**Additional test:** `suggest(['Apple', 'apricot', null], 'ap', 2)` returns the two words without reading the `null` (also asserted in the code above).

### Solution 32: Orders Containing an Item

```js
const assert = require('node:assert/strict');

function ordersWithItem(orders, itemName) {
  const ids = [];
  for (let index = 0; index < orders.length; index++) {
    if (orders[index].items.includes(itemName)) {
      ids.push(orders[index].id);
    }
  }
  return ids;
}

const orders = [
  { id: 101, items: ['pen', 'ink'] },
  { id: 102, items: ['book'] },
  { id: 103, items: ['ink', 'paper', 'pen'] },
];
assert.deepEqual(ordersWithItem(orders, 'pen'), [101, 103]);
assert.deepEqual(ordersWithItem(orders, 'bag'), []);
assert.deepEqual(ordersWithItem(orders, 'book'), [102]);
assert.deepEqual(ordersWithItem([{ id: 1, items: [] }], 'pen'), []); // additional test: an order with no items
assert.deepEqual(ordersWithItem([], 'pen'), []);
console.log('Solution 32: all tests passed');
```

**Approach:** Two levels of search. The outer loop visits each order. For each one, `items.includes(itemName)` answers "is the name in this order's own list?", and only then is the order's `id` collected. We store the **id**, not the order. Every order must be examined, because any of them may contain the item.

**Dry run:** the call `ordersWithItem(orders, 'pen')`, step by step.

| Step | `index` | `orders[index].items` | Contains `'pen'`? | `ids` afterwards |
|---|---|---|---|---|
| start | | | | `[]` |
| 1 | 0 | `['pen', 'ink']` | yes | `[101]` |
| 2 | 1 | `['book']` | no | `[101]` |
| 3 | 2 | `['ink', 'paper', 'pen']` | yes | `[101, 103]` |

**Time complexity:** O(T), where T is the total number of items across all orders: each inner search looks through at most its own list, and every list is searched once. (With n orders of at most m items each, that is at most n · m.)

**Space complexity:** O(k) for the result, where k is the number of matching orders.

**Edge cases:** An order with an empty `items` array never matches. An empty `orders` array returns `[]`.

**Additional test:** `ordersWithItem([{ id: 1, items: [] }], 'pen')` returns `[]` (also asserted in the code above).

### Solution 33: Best Value Product

```js
const assert = require('node:assert/strict');

function bestValueProduct(products) {
  let best = null;
  let bestValue = 0;
  for (let index = 0; index < products.length; index++) {
    const product = products[index];
    if (product.price <= 0) {
      continue;
    }
    const value = product.rating / product.price;
    if (best === null || value > bestValue) {
      best = product;
      bestValue = value;
    }
  }
  return best;
}

const products = [
  { name: 'A', price: 10, rating: 4 },
  { name: 'B', price: 4, rating: 3 },
  { name: 'C', price: 0, rating: 5 },
];
assert.equal(bestValueProduct(products), products[1]);
assert.equal(bestValueProduct([{ name: 'Free', price: 0, rating: 5 }]), null);
assert.equal(bestValueProduct([]), null);
const tied = [
  { name: 'X', price: 2, rating: 1 },
  { name: 'Y', price: 4, rating: 2 },
];
assert.equal(bestValueProduct(tied), tied[0]); // additional test: equal values, the earlier product wins
console.log('Solution 33: all tests passed');
```

**Approach:** The measure `rating / price` is computed for each valid product, and the best one is kept together with its value. Invalid products (price 0 or below) are skipped with `continue` **before** the division. The test `best === null ||` makes the first valid product win automatically, so the starting `bestValue` of `0` is never used for a comparison. The strict `>` keeps the earlier product when two values are equal.

**Dry run:** the call `bestValueProduct(products)` with A (10, 4), B (4, 3), C (0, 5).

| Step | `index` | Product | Valid? | `value` | Action | `best` |
|---|---|---|---|---|---|---|
| start | | | | | | `null` |
| 1 | 0 | A | yes | 0.4 | `best === null`: take it | A |
| 2 | 1 | B | yes | 0.75 | `0.75 > 0.4`: take it | B |
| 3 | 2 | C | no (`price <= 0`) | | `continue` | B |

**Time complexity:** O(n), where n is the number of products: one pass.

**Space complexity:** O(1) auxiliary.

**Edge cases:** All products invalid, or an empty list, returns `null`. Equal values keep the earlier product. A product with rating 0 has value 0 and can still be the best if nothing else is valid.

**Additional test:** two products with equal value 0.5 return the first (also asserted in the code above).

### Solution 34: find Versus filter Work

```js
const assert = require('node:assert/strict');

function countRuleCalls(items, rule) {
  let findCalls = 0;
  const countedForFind = (item) => {
    findCalls = findCalls + 1;
    return rule(item);
  };
  const viaFind = items.find(countedForFind);

  let filterCalls = 0;
  const countedForFilter = (item) => {
    filterCalls = filterCalls + 1;
    return rule(item);
  };
  const viaFilter = items.filter(countedForFilter)[0];

  return { findCalls: findCalls, filterCalls: filterCalls, sameAnswer: viaFind === viaFilter };
}

const isOverTen = (n) => n > 10;
assert.deepEqual(countRuleCalls([3, 12, 5, 40, 7, 8], isOverTen), { findCalls: 2, filterCalls: 6, sameAnswer: true });
assert.deepEqual(countRuleCalls([1, 2, 3], isOverTen), { findCalls: 3, filterCalls: 3, sameAnswer: true });
assert.deepEqual(countRuleCalls([], isOverTen), { findCalls: 0, filterCalls: 0, sameAnswer: true });
assert.deepEqual(countRuleCalls([50, 1, 2], isOverTen), { findCalls: 1, filterCalls: 3, sameAnswer: true }); // additional test: a match at the front
console.log('Solution 34: all tests passed');
```

**Approach:** A wrapper function adds 1 to its own counter and then asks the real rule. Passing the wrapper to the built-ins makes the hidden calls visible. `find` stops at the first element for which the wrapper returns `true`, so it makes only as many calls as that element's position plus one. `filter` cannot stop, so it always makes `items.length` calls. `[0]` then takes the first kept element, which is the same element `find` returned (and `undefined` when nothing was kept), so `sameAnswer` is `true`.

**Dry run:** the call `countRuleCalls([3, 12, 5, 40, 7, 8], isOverTen)`, step by step.

| Run | Element tested | Calls so far | Rule says | What the method does |
|---|---|---|---|---|
| `find` | 3 | 1 | `false` | continue |
| `find` | 12 | 2 | `true` | stop, `viaFind = 12` |
| `filter` | 3, 12, 5, 40, 7, 8 | 1 to 6 | `false`, `true`, `false`, `true`, `false`, `false` | keeps `[12, 40]`; `[0]` is 12 |

**Time complexity:** O(n), where n is the number of items: `find` makes at most n calls and `filter` exactly n.

**Space complexity:** O(k) auxiliary for the array `filter` builds, where k is the number of matches.

**Edge cases:** An empty array gives 0 and 0. When nothing matches, both counts equal `items.length`. A match at the front shows the largest gap: 1 call against n.

**Additional test:** `countRuleCalls([50, 1, 2], isOverTen)` gives `{ findCalls: 1, filterCalls: 3, sameAnswer: true }` (also asserted in the code above).

### Solution 35: Enough Matches Yet

```js
const assert = require('node:assert/strict');

function hasAtLeast(items, rule, wanted) {
  if (wanted === 0) {
    return true;
  }
  let matches = 0;
  for (let index = 0; index < items.length; index++) {
    if (rule(items[index])) {
      matches = matches + 1;
      if (matches === wanted) {
        return true;
      }
    }
  }
  return false;
}

const isOverFive = (n) => n > 5;
assert.equal(hasAtLeast([4, 9, 12, 7, 20, 3], isOverFive, 3), true);
assert.equal(hasAtLeast([4, 9, 12, 7, 20, 3], isOverFive, 5), false);
assert.equal(hasAtLeast([], isOverFive, 0), true);
assert.equal(hasAtLeast([], isOverFive, 1), false);

let calls = 0; // additional test: the rule stops being called once the answer is known
hasAtLeast([4, 9, 12, 7, 20, 3], (n) => {
  calls = calls + 1;
  return n > 5;
}, 3);
assert.equal(calls, 4);
console.log('Solution 35: all tests passed');
```

**Approach:** `matches` counts the elements that passed. The moment it equals `wanted`, the answer is `true` and the function returns, so later elements are never tested. Reaching the end of the loop means fewer than `wanted` elements passed, so `false` after the loop is right. `wanted === 0` is answered before the loop because zero matches are always available. With `wanted` equal to 1 this is exactly `some`.

**Dry run:** the call `hasAtLeast([4, 9, 12, 7, 20, 3], isOverFive, 3)`, step by step.

| Step | `index` | `items[index]` | Rule | `matches` afterwards | Action |
|---|---|---|---|---|---|
| start | | | | 0 | |
| 1 | 0 | 4 | `false` | 0 | continue |
| 2 | 1 | 9 | `true` | 1 | continue |
| 3 | 2 | 12 | `true` | 2 | continue |
| 4 | 3 | 7 | `true` | 3 | `3 === 3`: `return true` |

**Time complexity:** O(n), where n is the length: at most n rule calls; 4 here.

**Space complexity:** O(1) auxiliary: one counter.

**Edge cases:** `wanted` of 0 returns `true` without calling the rule. Asking for more matches than there are elements returns `false` after a full pass. An empty array returns `false` unless `wanted` is 0.

**Additional test:** the rule is called exactly 4 times for the first example (also asserted in the code above).

### Solution 36: Next Free Ticket Number

```js
const assert = require('node:assert/strict');

function nextFreeTicket(usedNumbers) {
  let candidate = 1;
  while (usedNumbers.includes(candidate)) {
    candidate = candidate + 1;
  }
  return candidate;
}

assert.equal(nextFreeTicket([3, 1, 2, 7]), 4);
assert.equal(nextFreeTicket([2, 3]), 1);
assert.equal(nextFreeTicket([-1, 0, 5]), 1);
assert.equal(nextFreeTicket([]), 1);
assert.equal(nextFreeTicket([1, 1, 2, 2, 3]), 4); // additional test: repeated numbers
console.log('Solution 36: all tests passed');
```

**Approach:** Count upwards from 1 and ask, for each candidate, "is it already used?". The first candidate that is **not** on the list is the answer. At most `n + 1` candidates are ever needed for a list of `n` numbers, because `n` numbers can block at most `n` candidates, so the loop always ends. Zero and negative numbers are never tried, so they cannot matter, and repeats only waste a little work.

**Dry run:** the call `nextFreeTicket([3, 1, 2, 7])`, step by step.

| Step | `candidate` | `usedNumbers.includes(candidate)` | Action |
|---|---|---|---|
| 1 | 1 | `true` | candidate becomes 2 |
| 2 | 2 | `true` | candidate becomes 3 |
| 3 | 3 | `true` | candidate becomes 4 |
| 4 | 4 | `false` | loop ends, `return 4` |

**Time complexity:** O(n²) in the worst case, where n is the length of `usedNumbers`: up to n + 1 candidates, each searched through up to n numbers. For 1,000 used tickets that is about a million checks; later topics show a faster approach.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `1`. A list with no 1 returns `1` at once. Large gaps (`[1, 1000]`) return `2`.

**Additional test:** `nextFreeTicket([1, 1, 2, 2, 3])` returns `4` (also asserted in the code above).

### Solution 37: First Peak Position

```js
const assert = require('node:assert/strict');

function firstPeakPosition(numbers) {
  for (let index = 0; index < numbers.length; index++) {
    const leftOk = index === 0 || numbers[index] > numbers[index - 1];
    const rightOk = index === numbers.length - 1 || numbers[index] > numbers[index + 1];
    if (leftOk && rightOk) {
      return index;
    }
  }
  return -1;
}

assert.equal(firstPeakPosition([1, 3, 2, 5, 1]), 1);
assert.equal(firstPeakPosition([5, 3, 4]), 0);
assert.equal(firstPeakPosition([2, 2, 2]), -1);
assert.equal(firstPeakPosition([1, 2, 3]), 2);
assert.equal(firstPeakPosition([]), -1);
assert.equal(firstPeakPosition([7]), 0); // additional test: a lone number is a peak
console.log('Solution 37: all tests passed');
```

**Approach:** For each position, two yes or no questions. `leftOk` is `true` when there is no left neighbour (position 0) or the number beats it; `rightOk` is `true` when there is no right neighbour (the last position) or the number beats it. Writing the boundary test **first** with `||` also protects the array read: for position 0 the right-hand side `numbers[index - 1]` is never evaluated. A position is a peak when both are true, and the first such position is returned.

**Dry run:** the call `firstPeakPosition([1, 3, 2, 5, 1])`, step by step.

| Step | `index` | `numbers[index]` | `leftOk` | `rightOk` | Action |
|---|---|---|---|---|---|
| 1 | 0 | 1 | `true` (no left neighbour) | `1 > 3`: `false` | continue |
| 2 | 1 | 3 | `3 > 1`: `true` | `3 > 2`: `true` | `return 1` |

**Time complexity:** O(n), where n is the length: at most n positions, each with two comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list returns `-1`. A single number is a peak at position 0. A list of equal numbers has no peak. A strictly rising list peaks at its last position.

**Additional test:** `firstPeakPosition([7])` returns `0` (also asserted in the code above).

### Solution 38: Cancel the Latest Booking

```js
const assert = require('node:assert/strict');

function cancelLatest(bookings, name) {
  for (let index = bookings.length - 1; index >= 0; index--) {
    if (bookings[index].name === name) {
      const removed = bookings.splice(index, 1);
      return removed[0];
    }
  }
  return undefined;
}

const bookings = [
  { name: 'Ana', slot: 9 },
  { name: 'Ben', slot: 10 },
  { name: 'Ana', slot: 14 },
];
const latestAna = bookings[2];
assert.equal(cancelLatest(bookings, 'Ana'), latestAna); // the removed booking itself
assert.deepEqual(bookings, [{ name: 'Ana', slot: 9 }, { name: 'Ben', slot: 10 }]);
assert.equal(cancelLatest(bookings, 'Zed'), undefined);
assert.equal(bookings.length, 2); // nothing removed for a missing name
assert.equal(cancelLatest([], 'Ana'), undefined); // additional test: empty diary
console.log('Solution 38: all tests passed');
```

**Approach:** Walking from the back turns "latest" into "first one met". When the name matches, `splice(index, 1)` removes that one slot, and the function **returns immediately**, so the loop never continues over an array whose length changed. `splice` returns an array of the removed elements, so `removed[0]` is the booking itself. If the loop ends, the name has no booking, so `undefined` is returned and nothing was changed.

**Dry run:** the call `cancelLatest(bookings, 'Ana')`, step by step.

| Step | `index` | `bookings[index].name` | Equal to `'Ana'`? | Action |
|---|---|---|---|---|
| 1 | 2 | `'Ana'` | yes | `splice(2, 1)` removes slot 2, `return` that booking |

The array is now `[Ana at 9, Ben at 10]`.

**Time complexity:** O(n), where n is the number of bookings: the backward search is at most n checks, and `splice` slides the elements after `index` (none when it is the last slot; at most n - 1 otherwise).

**Space complexity:** O(1) auxiliary (the one-element array that `splice` returns).

**Edge cases:** A missing name leaves the array unchanged and returns `undefined`. An empty diary returns `undefined`. A name with one booking removes that one.

**Additional test:** `cancelLatest([], 'Ana')` returns `undefined` (also asserted in the code above).

### Solution 39: Smallest Room That Fits

```js
const assert = require('node:assert/strict');

function smallestRoomThatFits(rooms, guests) {
  let best = null;
  for (let index = 0; index < rooms.length; index++) {
    const room = rooms[index];
    if (room.capacity >= guests && (best === null || room.capacity < best.capacity)) {
      best = room;
    }
  }
  return best;
}

const rooms = [
  { name: 'Oak', capacity: 10 },
  { name: 'Elm', capacity: 4 },
  { name: 'Fir', capacity: 6 },
];
assert.equal(smallestRoomThatFits(rooms, 5), rooms[2]);
assert.equal(smallestRoomThatFits([{ name: 'Oak', capacity: 10 }], 11), null);
assert.equal(smallestRoomThatFits(rooms, 4), rooms[1]); // exact fit
const twins = [{ name: 'A', capacity: 6 }, { name: 'B', capacity: 6 }];
assert.equal(smallestRoomThatFits(twins, 5), twins[0]); // additional test: a tie keeps the earlier room
assert.equal(smallestRoomThatFits([], 1), null);
console.log('Solution 39: all tests passed');
```

**Approach:** Two decisions are made in one pass: "does it fit?" (a filter) and "is it the smallest fitting room so far?" (a minimum). A room replaces `best` only if it fits **and** either there is no best yet or it is strictly smaller. This avoids building an intermediate filtered array, saving memory. The strict `<` leaves the earlier room in place when capacities tie.

**Dry run:** the call `smallestRoomThatFits(rooms, 5)` with Oak 10, Elm 4, Fir 6.

| Step | `index` | Room | Fits (`>= 5`)? | Smaller than `best`? | `best` afterwards |
|---|---|---|---|---|---|
| start | | | | | `null` |
| 1 | 0 | Oak (10) | yes | `best` is `null`: take it | Oak |
| 2 | 1 | Elm (4) | no | not checked | Oak |
| 3 | 2 | Fir (6) | yes | `6 < 10`: yes | Fir |

**Time complexity:** O(n), where n is the number of rooms: one pass.

**Space complexity:** O(1) auxiliary: one reference.

**Edge cases:** No room fits, or an empty list, returns `null`. A room with exactly `guests` capacity fits.

**Additional test:** two rooms of capacity 6 for 5 guests return the first (also asserted in the code above).

### Solution 40: Spot the Sequence

```js
const assert = require('node:assert/strict');

function findSequence(readings, pattern) {
  const lastStart = readings.length - pattern.length;
  for (let start = 0; start <= lastStart; start++) {
    let matchesHere = true;
    for (let offset = 0; offset < pattern.length; offset++) {
      if (readings[start + offset] !== pattern[offset]) {
        matchesHere = false;
        break;
      }
    }
    if (matchesHere) {
      return start;
    }
  }
  return -1;
}

assert.equal(findSequence([1, 2, 3, 2, 3, 4], [2, 3, 4]), 3);
assert.equal(findSequence([1, 2, 3], [3, 4]), -1);
assert.equal(findSequence([5, 5, 5], [5, 5]), 0);
assert.equal(findSequence([1, 2], [1, 2, 3]), -1); // additional test: pattern longer than the readings
assert.equal(findSequence([], [1]), -1);
console.log('Solution 40: all tests passed');
```

**Approach:** Every start position that leaves room for the whole pattern is a candidate, so `start` runs from 0 to `readings.length - pattern.length`. For one candidate, the inner loop compares the pattern element by element, and the first difference ends that attempt with `break` (a **near miss**), after which the next start is tried. When the inner loop completes with no difference, the pattern fits at `start`. If the pattern is longer than the readings, `lastStart` is negative and the outer loop never runs.

**Dry run:** the call `findSequence([1, 2, 3, 2, 3, 4], [2, 3, 4])`, step by step.

| `start` | Comparisons (reading vs pattern) | Result for this start |
|---|---|---|
| 0 | `1` vs `2`: differs | mismatch, next start |
| 1 | `2`=`2`, `3`=`3`, `3` vs `4`: differs | near miss, next start |
| 2 | `3` vs `2`: differs | mismatch, next start |
| 3 | `2`=`2`, `3`=`3`, `4`=`4` | match: `return 3` |

**Time complexity:** O(n · m) in the worst case, where n is the length of `readings` and m is the length of `pattern`: up to n - m + 1 starts, each comparing up to m elements.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A pattern longer than the readings gives `-1`. Empty readings give `-1`. Overlapping candidates (`[5, 5, 5]` with `[5, 5]`) return the earliest start.

**Additional test:** `findSequence([1, 2], [1, 2, 3])` returns `-1` (also asserted in the code above).

### Solution 41: Days Until Warmer

```js
const assert = require('node:assert/strict');

function daysUntilWarmer(temperatures) {
  const waits = [];
  for (let day = 0; day < temperatures.length; day++) {
    let wait = 0;
    for (let later = day + 1; later < temperatures.length; later++) {
      if (temperatures[later] > temperatures[day]) {
        wait = later - day;
        break;
      }
    }
    waits.push(wait);
  }
  return waits;
}

assert.deepEqual(daysUntilWarmer([30, 40, 35, 50, 20]), [1, 2, 1, 0, 0]);
assert.deepEqual(daysUntilWarmer([50, 40, 30]), [0, 0, 0]);
assert.deepEqual(daysUntilWarmer([20, 21, 22]), [1, 1, 0]);
assert.deepEqual(daysUntilWarmer([]), []);
assert.deepEqual(daysUntilWarmer([20, 20, 21]), [2, 1, 0]); // additional test: equal is not warmer
console.log('Solution 41: all tests passed');
```

**Approach:** Each day starts a fresh forward search. The inner loop looks at the days after it and stops (`break`) at the first strictly warmer one. The result for that day is the **distance** `later - day`, not a position. When the inner loop finds nothing, `wait` keeps its starting value `0`, which is the required answer, so no extra "not found" branch is needed.

**Dry run:** the call `daysUntilWarmer([30, 40, 35, 50, 20])`, step by step.

| `day` | Temperature | Inner search (`later`: temperature) | `wait` | `waits` afterwards |
|---|---|---|---|---|
| 0 | 30 | 1: 40, warmer, stop | 1 | `[1]` |
| 1 | 40 | 2: 35 no; 3: 50, warmer, stop | 2 | `[1, 2]` |
| 2 | 35 | 3: 50, warmer, stop | 1 | `[1, 2, 1]` |
| 3 | 50 | 4: 20 no; end | 0 | `[1, 2, 1, 0]` |
| 4 | 20 | nothing after it | 0 | `[1, 2, 1, 0, 0]` |

**Time complexity:** O(n²) in the worst case, where n is the number of days: a falling list (`[50, 40, 30, ...]`) makes each day scan everything after it, about n² / 2 comparisons. A later topic shows a one-pass method.

**Space complexity:** O(n) for the result array; O(1) auxiliary besides it.

**Edge cases:** An empty list returns `[]`. The last day always gets `0`. Equal temperatures are not warmer.

**Additional test:** `daysUntilWarmer([20, 20, 21])` returns `[2, 1, 0]` (also asserted in the code above).

### Solution 42: Next Free Seat

```js
const assert = require('node:assert/strict');

function nextFreeSeat(taken, start) {
  for (let step = 0; step < taken.length; step++) {
    const seat = (start + step) % taken.length;
    if (!taken[seat]) {
      return seat;
    }
  }
  return -1;
}

assert.equal(nextFreeSeat([true, true, false, true], 3), 2);
assert.equal(nextFreeSeat([false, true], 0), 0);
assert.equal(nextFreeSeat([true, true], 0), -1);
assert.equal(nextFreeSeat([], 0), -1);
assert.equal(nextFreeSeat([false, true, true], 2), 0); // additional test: wraps straight to the front
console.log('Solution 42: all tests passed');
```

**Approach:** One full lap is exactly `taken.length` seats, so `step` counts from 0 to `taken.length - 1`. The seat checked is `(start + step) % taken.length`: the remainder brings an index past the end back to the front (for example `(3 + 1) % 4` is 0). The first free seat ends the search. If the loop finishes, every seat was checked once and all were taken. For an empty array the loop never runs, so the remainder by 0 is never evaluated.

**Dry run:** the call `nextFreeSeat([true, true, false, true], 3)`, step by step.

| `step` | `start + step` | `seat` (`% 4`) | `taken[seat]` | Action |
|---|---|---|---|---|
| 0 | 3 | 3 | `true` | continue |
| 1 | 4 | 0 | `true` | continue |
| 2 | 5 | 1 | `true` | continue |
| 3 | 6 | 2 | `false` | `return 2` |

**Time complexity:** O(n), where n is the number of seats: at most one lap.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A free starting seat is returned at once. A full row returns `-1`. An empty row returns `-1`.

**Additional test:** `nextFreeSeat([false, true, true], 2)` returns `0` (also asserted in the code above).

### Solution 43: Podium Without Sorting

```js
const assert = require('node:assert/strict');

function podium(scores) {
  let gold = -Infinity;
  let silver = -Infinity;
  let bronze = -Infinity;
  for (let index = 0; index < scores.length; index++) {
    const score = scores[index];
    if (score > gold) {
      bronze = silver;
      silver = gold;
      gold = score;
    } else if (score > silver) {
      bronze = silver;
      silver = score;
    } else if (score > bronze) {
      bronze = score;
    }
  }
  const places = [gold, silver, bronze];
  return places.slice(0, Math.min(3, scores.length));
}

assert.deepEqual(podium([50, 90, 70, 90, 60]), [90, 90, 70]);
assert.deepEqual(podium([5, 8]), [8, 5]);
assert.deepEqual(podium([]), []);
assert.deepEqual(podium([-1, -5, -3, -2]), [-1, -2, -3]);
assert.deepEqual(podium([4, 4, 4, 4]), [4, 4, 4]); // additional test: all equal
console.log('Solution 43: all tests passed');
```

**Approach:** Three variables hold the best scores so far. `-Infinity` is below every real score, so it means "nobody yet" and any score beats it. A new score is placed with the lowest places moved **first**: if it beats gold, bronze takes silver's value, then silver takes gold's, then gold takes the score; if it only beats silver or bronze, the lower places shift in the same careful order. Equal scores are not "above" gold, so a repeated top score falls through to the `silver` test, which is how ties fill extra places. The final `slice` returns only the places that were really filled.

**Dry run:** the call `podium([50, 90, 70, 90, 60])`, step by step.

| Step | `score` | Branch | `gold` | `silver` | `bronze` |
|---|---|---|---|---|---|
| start | | | -Infinity | -Infinity | -Infinity |
| 1 | 50 | above gold | 50 | -Infinity | -Infinity |
| 2 | 90 | above gold | 90 | 50 | -Infinity |
| 3 | 70 | above silver | 90 | 70 | 50 |
| 4 | 90 | not above gold; above silver | 90 | 90 | 70 |
| 5 | 60 | not above bronze (70) | 90 | 90 | 70 |

With 5 scores the result is `[90, 90, 70]`.

**Time complexity:** O(n), where n is the number of scores: one pass with at most three comparisons each.

**Space complexity:** O(1) auxiliary: three variables and a three-element array.

**Edge cases:** Fewer than three scores gives a shorter result. An empty list gives `[]`. Negative scores work because the starting values are `-Infinity`, not `0`.

**Additional test:** `podium([4, 4, 4, 4])` returns `[4, 4, 4]` (also asserted in the code above).

### Solution 44: Query by Example

```js
const assert = require('node:assert/strict');

function searchRecords(records, query) {
  const keys = Object.keys(query);
  return records.filter((record) => keys.every((key) => record[key] === query[key]));
}

const records = [
  { type: 'book', year: 2020, title: 'A' },
  { type: 'film', year: 2020, title: 'B' },
  { type: 'book', year: 2021, title: 'C' },
];
assert.deepEqual(searchRecords(records, { type: 'book' }), [records[0], records[2]]);
assert.deepEqual(searchRecords(records, { type: 'book', year: 2021 }), [records[2]]);
assert.deepEqual(searchRecords(records, {}), records);
assert.notEqual(searchRecords(records, {}), records); // a new array, even when everything matches
assert.deepEqual(searchRecords(records, { type: 'game' }), []);
assert.deepEqual(searchRecords(records, { rating: 5 }), []); // additional test: a field no record has
console.log('Solution 44: all tests passed');
```

**Approach:** Two nested questions. For one record, "do **all** the query's fields match?" is `every` over the query's keys, comparing `record[key]` with `query[key]`. For the list, `filter` keeps the records for which that answer is `true`. `every` on an empty key list is `true`, so an empty query matches every record. Bracket access `record[key]` is needed because the field name is held in a variable. A field that a record lacks reads as `undefined`, which differs from the query's value, so such records do not match.

**Dry run:** the call `searchRecords(records, { type: 'book', year: 2021 })`, step by step.

| Record | `type` matches? | `year` matches? | `every` result | Kept? |
|---|---|---|---|---|
| A (book, 2020) | yes | no (`2020 !== 2021`), `every` stops | `false` | no |
| B (film, 2020) | no, `every` stops | not checked | `false` | no |
| C (book, 2021) | yes | yes | `true` | yes |

**Time complexity:** O(n · q), where n is the number of records and q is the number of query fields: each record tests at most q fields, and often stops sooner.

**Space complexity:** O(k) for the result, where k is the number of matches, plus O(q) for the key list.

**Edge cases:** An empty query returns every record (in a new array). A value that nobody has returns `[]`. An empty `records` returns `[]`.

**Additional test:** `searchRecords(records, { rating: 5 })` returns `[]` (also asserted in the code above).

### Solution 45: Duplicate and Missing ID

```js
const assert = require('node:assert/strict');

function duplicateAndMissing(ids) {
  let duplicate = null;
  let missing = null;
  for (let candidate = 1; candidate <= ids.length; candidate++) {
    let count = 0;
    for (let index = 0; index < ids.length; index++) {
      if (ids[index] === candidate) {
        count = count + 1;
      }
    }
    if (count === 2) {
      duplicate = candidate;
    } else if (count === 0) {
      missing = candidate;
    }
  }
  return { duplicate: duplicate, missing: missing };
}

assert.deepEqual(duplicateAndMissing([1, 2, 2, 4]), { duplicate: 2, missing: 3 });
assert.deepEqual(duplicateAndMissing([3, 1, 3]), { duplicate: 3, missing: 2 });
assert.deepEqual(duplicateAndMissing([1, 1]), { duplicate: 1, missing: 2 });
assert.deepEqual(duplicateAndMissing([2, 2]), { duplicate: 2, missing: 1 }); // additional test: the missing number is 1
console.log('Solution 45: all tests passed');
```

**Approach:** The candidates are the numbers 1 to `n`. For each candidate the inner loop counts how many slots equal it. In a list that should be 1 to `n` with one repeat, every candidate appears once except two: the repeated number appears twice and the absent number appears zero times, so those counts identify both. The outer loop must run to the end, because the duplicate may come after the missing number or before it.

**Dry run:** the call `duplicateAndMissing([1, 2, 2, 4])`, step by step.

| `candidate` | Slots equal to it | `count` | Action | `duplicate` | `missing` |
|---|---|---|---|---|---|
| 1 | slot 0 | 1 | nothing | `null` | `null` |
| 2 | slots 1 and 2 | 2 | store as duplicate | 2 | `null` |
| 3 | none | 0 | store as missing | 2 | 3 |
| 4 | slot 3 | 1 | nothing | 2 | 3 |

**Time complexity:** O(n²), where n is the length: n candidates, each counted with a pass over n slots. A frequency table (a later topic) finds both numbers in O(n).

**Space complexity:** O(1) auxiliary: a few variables and the returned object.

**Edge cases:** The missing number can be 1 (`[2, 2]`) or `n`. The two numbers can come in either order inside the list.

**Additional test:** `duplicateAndMissing([2, 2])` returns `{ duplicate: 2, missing: 1 }` (also asserted in the code above).

### Solution 46: Remove Only the First Few

```js
const assert = require('node:assert/strict');

function removeFirstMatches(items, rule, howMany) {
  const result = [];
  let removed = 0;
  for (let index = 0; index < items.length; index++) {
    if (removed < howMany && rule(items[index])) {
      removed = removed + 1;
    } else {
      result.push(items[index]);
    }
  }
  return result;
}

const isEven = (n) => n % 2 === 0;
const numbers = [1, 2, 3, 4, 5, 6];
assert.deepEqual(removeFirstMatches(numbers, isEven, 2), [1, 3, 5, 6]);
assert.deepEqual(numbers, [1, 2, 3, 4, 5, 6]); // the input is untouched
assert.deepEqual(removeFirstMatches([1, 2, 3, 4], isEven, 0), [1, 2, 3, 4]);
assert.deepEqual(removeFirstMatches([1, 2, 3, 4], isEven, 5), [1, 3]);
assert.deepEqual(removeFirstMatches([], isEven, 3), []);

let calls = 0; // additional test: once the quota is used up the rule is no longer called
removeFirstMatches(numbers, (n) => {
  calls = calls + 1;
  return n % 2 === 0;
}, 2);
assert.equal(calls, 4);
console.log('Solution 46: all tests passed');
```

**Approach:** `removed` counts the removals made so far. An element is left out only when both conditions hold: `removed < howMany` (the quota is not used up) and the rule matches. Every other element, including matches that arrive after the quota is used, is pushed into `result`. Writing the quota test **first** in the `&&` means the rule is not even called once the quota is used up, which the last test confirms. The function builds a new array and only reads the input.

**Dry run:** the call `removeFirstMatches([1, 2, 3, 4, 5, 6], isEven, 2)`, step by step.

| Step | `items[index]` | `removed < 2`? | Even? | Action | `removed` | `result` |
|---|---|---|---|---|---|---|
| 1 | 1 | yes | no | push | 0 | `[1]` |
| 2 | 2 | yes | yes | drop | 1 | `[1]` |
| 3 | 3 | yes | no | push | 1 | `[1, 3]` |
| 4 | 4 | yes | yes | drop | 2 | `[1, 3]` |
| 5 | 5 | no (quota used) | not asked | push | 2 | `[1, 3, 5]` |
| 6 | 6 | no | not asked | push | 2 | `[1, 3, 5, 6]` |

**Time complexity:** O(n), where n is the length: one pass.

**Space complexity:** O(n) for the result (at most n elements); O(1) auxiliary otherwise.

**Edge cases:** `howMany` of 0 returns a copy. A quota above the number of matches removes all of them. An empty array returns `[]`.

**Additional test:** the rule is called only 4 times for the first example (also asserted in the code above).

### Solution 47: Stop Early in a Sorted List

```js
const assert = require('node:assert/strict');

function findInSortedList(sortedNumbers, target) {
  let checks = 0;
  for (let index = 0; index < sortedNumbers.length; index++) {
    checks = checks + 1;
    if (sortedNumbers[index] === target) {
      return { position: index, checks: checks };
    }
    if (sortedNumbers[index] > target) {
      return { position: -1, checks: checks };
    }
  }
  return { position: -1, checks: checks };
}

assert.deepEqual(findInSortedList([2, 4, 6, 8, 10], 6), { position: 2, checks: 3 });
assert.deepEqual(findInSortedList([2, 4, 6, 8, 10], 5), { position: -1, checks: 3 });
assert.deepEqual(findInSortedList([], 3), { position: -1, checks: 0 });
assert.deepEqual(findInSortedList([2, 4, 6], 9), { position: -1, checks: 3 }); // the whole list is smaller than the target
assert.deepEqual(findInSortedList([1, 3, 3, 5], 3), { position: 1, checks: 2 }); // additional test: first of several equals
console.log('Solution 47: all tests passed');
```

**Approach:** The counter goes up for every element examined. There are three ways to end: the element **equals** the target (found), the element is **larger** than the target (in a sorted list nothing after it can equal the target, so give up), or the list runs out. The second ending is the saving: searching for a small target in a long list stops near the front instead of reading to the end. Checking equality first matters, so a found target is never reported as missing.

**Dry run:** the call `findInSortedList([2, 4, 6, 8, 10], 5)`, step by step.

| Step | `index` | Element | `checks` | Equal to 5? | Larger than 5? | Action |
|---|---|---|---|---|---|---|
| 1 | 0 | 2 | 1 | no | no | continue |
| 2 | 1 | 4 | 2 | no | no | continue |
| 3 | 2 | 6 | 3 | no | yes | `return { position: -1, checks: 3 }` |

**Time complexity:** O(n) in the worst case, where n is the length (a target larger than everything, or the last element). The saving is for targets that are small or missing in the middle. Binary search (Phase 6) needs only about log n checks.

**Space complexity:** O(1) auxiliary (the returned object aside).

**Edge cases:** An empty list gives `{ position: -1, checks: 0 }`. A target smaller than the first element stops after 1 check. Repeated targets return the first position.

**Additional test:** `findInSortedList([1, 3, 3, 5], 3)` returns `{ position: 1, checks: 2 }` (also asserted in the code above).

### Solution 48: Packing List With Quantities

```js
const assert = require('node:assert/strict');

function hasEverythingNeeded(packed, required) {
  const remaining = packed.slice();
  for (let index = 0; index < required.length; index++) {
    const position = remaining.indexOf(required[index]);
    if (position === -1) {
      return false;
    }
    remaining.splice(position, 1);
  }
  return true;
}

assert.equal(hasEverythingNeeded(['tent', 'map', 'rope'], ['rope', 'tent']), true);
assert.equal(hasEverythingNeeded(['sock', 'tent', 'sock'], ['sock', 'sock']), true);
assert.equal(hasEverythingNeeded(['sock'], ['sock', 'sock']), false);
assert.equal(hasEverythingNeeded(['tent'], ['tent', 'map']), false);
assert.equal(hasEverythingNeeded([], []), true); // additional test: nothing required

const packed = ['sock', 'sock'];
hasEverythingNeeded(packed, ['sock']);
assert.deepEqual(packed, ['sock', 'sock']); // the inputs are untouched
console.log('Solution 48: all tests passed');
```

**Approach:** Each required item must find **its own** packed item, so a matched item is used up: it is removed from a working copy, so the next requirement cannot match it again. If any required item is not found in what remains, the answer is `false` at once (early exit); if every requirement finds a partner, `true`. The copy `packed.slice()` keeps the caller's array safe from `splice`. A plain `required.every((item) => packed.includes(item))` would be wrong here, because it would let one sock satisfy two requirements.

**Dry run:** the call `hasEverythingNeeded(['sock', 'tent', 'sock'], ['sock', 'sock'])`, step by step.

| Step | Required item | `remaining` before | `indexOf` | Action | `remaining` after |
|---|---|---|---|---|---|
| start | | | | copy of `packed` | `['sock', 'tent', 'sock']` |
| 1 | `'sock'` | `['sock', 'tent', 'sock']` | 0 | remove slot 0 | `['tent', 'sock']` |
| 2 | `'sock'` | `['tent', 'sock']` | 1 | remove slot 1 | `['tent']` |
| end | | | | all matched: `return true` | |

**Time complexity:** O(r · p), where r is the number of required items and p the number of packed items: each requirement searches (`indexOf`) and removes (`splice`) in a list of at most p items.

**Space complexity:** O(p) auxiliary for the working copy.

**Edge cases:** Nothing required returns `true`. A required item that is not packed returns `false`. A requirement that appears more often than it is packed returns `false`.

**Additional test:** `hasEverythingNeeded([], [])` returns `true`, and the inputs are unchanged after a call (both asserted in the code above).

### Solution 49: First Burst of Errors

```js
const assert = require('node:assert/strict');

function firstBurstStart(entries, windowSize, minErrors) {
  const lastStart = entries.length - windowSize;
  for (let start = 0; start <= lastStart; start++) {
    let errors = 0;
    for (let offset = 0; offset < windowSize; offset++) {
      if (entries[start + offset] === 'ERROR') {
        errors = errors + 1;
      }
    }
    if (errors >= minErrors) {
      return start;
    }
  }
  return -1;
}

assert.equal(firstBurstStart(['ok', 'ERROR', 'ok', 'ERROR', 'ERROR', 'ok'], 3, 2), 1);
assert.equal(firstBurstStart(['ok', 'ERROR', 'ok', 'ok', 'ERROR'], 2, 2), -1);
assert.equal(firstBurstStart(['ERROR'], 2, 1), -1);
assert.equal(firstBurstStart(['ERROR', 'ERROR'], 2, 2), 0); // additional test: the burst fills the whole log
assert.equal(firstBurstStart([], 1, 1), -1);
console.log('Solution 49: all tests passed');
```

**Approach:** The possible window starts are 0 up to `entries.length - windowSize`, the last start that keeps the whole window inside the array. For each start, the inner loop counts the `'ERROR'` entries in the window. The first window that reaches `minErrors` ends the search. If the window is bigger than the log, `lastStart` is negative and no window is tried.

**Dry run:** the call `firstBurstStart(['ok', 'ERROR', 'ok', 'ERROR', 'ERROR', 'ok'], 3, 2)`, step by step.

| `start` | Window | `errors` | `errors >= 2`? | Action |
|---|---|---|---|---|
| 0 | `ok, ERROR, ok` | 1 | no | next start |
| 1 | `ERROR, ok, ERROR` | 2 | yes | `return 1` |

**Time complexity:** O(n · w) in the worst case, where n is the number of entries and w is `windowSize`: up to n - w + 1 windows, each counted with w comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A window larger than the log returns `-1`. An empty log returns `-1`. A burst at the very end is found, because the last start is included.

#### Improved approach: slide the count

```js
const assert = require('node:assert/strict');

function firstBurstStart(entries, windowSize, minErrors) {
  if (windowSize > entries.length) {
    return -1;
  }
  let errors = 0;
  for (let index = 0; index < windowSize; index++) {
    if (entries[index] === 'ERROR') {
      errors = errors + 1;
    }
  }
  if (errors >= minErrors) {
    return 0;
  }
  for (let start = 1; start + windowSize <= entries.length; start++) {
    if (entries[start - 1] === 'ERROR') {
      errors = errors - 1; // the entry that just left the window
    }
    if (entries[start + windowSize - 1] === 'ERROR') {
      errors = errors + 1; // the entry that just entered the window
    }
    if (errors >= minErrors) {
      return start;
    }
  }
  return -1;
}

assert.equal(firstBurstStart(['ok', 'ERROR', 'ok', 'ERROR', 'ERROR', 'ok'], 3, 2), 1);
assert.equal(firstBurstStart(['ok', 'ERROR', 'ok', 'ok', 'ERROR'], 2, 2), -1);
assert.equal(firstBurstStart(['ERROR'], 2, 1), -1);
assert.equal(firstBurstStart(['ERROR', 'ERROR'], 2, 2), 0);
console.log('Solution 49 (sliding): all tests passed');
```

**Trade-offs:** Instead of recounting each window from scratch, this version counts the first window once and then updates the count as the window moves one step: one entry leaves and one enters. That makes the work O(n) instead of O(n · w), at the price of slightly trickier index arithmetic. Prefer the simple version while learning, and keep the sliding idea for later: it is a named technique in Phase 7.

**Additional test:** `firstBurstStart(['ERROR', 'ERROR'], 2, 2)` returns `0` (asserted in both code blocks).

### Solution 50: Catalog Report

```js
const assert = require('node:assert/strict');

function catalogReport(products, term, maxPrice) {
  const wanted = term.toLowerCase();
  const matches = products.filter(
    (product) => product.name.toLowerCase().includes(wanted) && product.price <= maxPrice
  );

  let cheapest = null;
  for (let index = 0; index < matches.length; index++) {
    if (cheapest === null || matches[index].price < cheapest.price) {
      cheapest = matches[index];
    }
  }
  const soldOut = matches.find((product) => product.stock === 0);

  return {
    names: matches.map((product) => product.name),
    cheapestName: cheapest === null ? null : cheapest.name,
    firstSoldOut: soldOut === undefined ? null : soldOut.name,
    allInStock: matches.every((product) => product.stock > 0),
  };
}

const products = [
  { name: 'Red Pen', price: 3, stock: 10 },
  { name: 'Blue Pen', price: 2, stock: 0 },
  { name: 'Notebook', price: 8, stock: 5 },
  { name: 'Gel Pen', price: 5, stock: 4 },
];
assert.deepEqual(catalogReport(products, 'pen', 10), {
  names: ['Red Pen', 'Blue Pen', 'Gel Pen'],
  cheapestName: 'Blue Pen',
  firstSoldOut: 'Blue Pen',
  allInStock: false,
});
assert.deepEqual(catalogReport(products, 'bag', 10), {
  names: [], cheapestName: null, firstSoldOut: null, allInStock: true,
});
assert.deepEqual(catalogReport(products, 'PEN', 3), {
  names: ['Red Pen', 'Blue Pen'], cheapestName: 'Blue Pen', firstSoldOut: 'Blue Pen', allInStock: false,
}); // additional test: capitals in the term, and a lower price limit
assert.deepEqual(catalogReport(products, 'red', 10), {
  names: ['Red Pen'], cheapestName: 'Red Pen', firstSoldOut: null, allInStock: true,
});
console.log('Solution 50: all tests passed');
```

**Approach:** One filter builds the matches; then each of the four facts is a different kind of search over that same list. The names come from `map`. The cheapest match is a best-so-far loop with a strict `<` (the earlier product wins ties). The first sold-out product is a `find`, and its `undefined` result is turned into `null`. `every` answers "all in stock", which is `true` for an empty list. Handling the empty matches case happens naturally: the loop does not run, `find` gives `undefined`, and `every` gives `true`.

**Dry run:** the call `catalogReport(products, 'pen', 10)`, step by step.

| Step | Work | Result |
|---|---|---|
| 1 | `filter`: Red Pen (3), Blue Pen (2), Notebook (no `pen` in the name), Gel Pen (5) | `matches` = Red Pen, Blue Pen, Gel Pen |
| 2 | `map` to names | `['Red Pen', 'Blue Pen', 'Gel Pen']` |
| 3 | cheapest: Red 3 first; Blue `2 < 3` takes over; Gel `5 < 2` no | `'Blue Pen'` |
| 4 | `find` stock 0: Red 10 no, Blue 0 yes | `'Blue Pen'` |
| 5 | `every` stock above 0: Red yes, Blue no, stops | `false` |

**Time complexity:** O(n), where n is the number of products: one `filter`, then a few passes over the k matches (k is at most n), each O(k).

**Space complexity:** O(k) auxiliary for the matches array and the names array, where k is the number of matching products.

**Edge cases:** No matches gives empty `names`, `null` for both name fields and `allInStock: true`. Ties in price keep the earlier product. The term is matched anywhere in the name, ignoring capitals.

**Additional test:** `catalogReport(products, 'PEN', 3)` returns the two cheapest pens (also asserted in the code above).
