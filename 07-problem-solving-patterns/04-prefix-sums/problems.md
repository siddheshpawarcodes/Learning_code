# Prefix Sums: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Sliding Window](../03-sliding-window/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Build a prefix table with the leading zero, and answer a range total in O(1) without an off-by-one error.
- Use the same idea for counts, products, XOR and other values that can be "undone", and say why maximum and minimum are different.
- Find pivot (equilibrium) positions with a total and a running left sum.
- Count, find and measure subarrays by sum or remainder using a running sum and a `Map`, including with negative numbers.
- Turn "balanced" questions into `+1` / `-1` values and equal prefix values.
- Apply many range updates with a difference array, in one and two dimensions.
- Total rectangles in a grid with a 2D prefix table.
- Recognise when prefix sums does not apply (changing data, range maximum, windows over non-negative numbers), and write the brute force first with honest complexity.

## The concept in brief

A **prefix table** stores the running total after every count of items: `prefix[0] = 0` and `prefix[i + 1] = prefix[i] + numbers[i]`. The total of `numbers[left]` to `numbers[right]` (both included) is `prefix[right + 1] - prefix[left]`, one subtraction, because the part before `left` appears in both entries and cancels.

| Form | Idea | Typical tasks |
|---|---|---|
| Table and subtraction | build once, answer each range in O(1) | many range totals, counts, XOR, products |
| Total and running left sum | `right = total - left - item` | pivot index, equal splits |
| Running sum and a `Map` | look up `runningSum - k` among earlier prefix values | subarrays with sum or remainder `k`, balanced stretches |
| Difference array | `+v` at `left`, `-v` at `right + 1`, then a running sum | many range updates |
| 2D table | `A - B - C + D` | rectangle totals |

The skill that matters most is **recognition**. "Many queries on data that does not change", "subarrays with sum k", "left side equals right side", "add to every item in a range" and "sum of a rectangle" point to prefix sums. "Maximum of a range", "data that keeps changing", or "longest stretch of non-negative numbers with sum at most k" (a sliding window) point elsewhere.

## Syntax and important rules

There is no new syntax: arrays, loops, `Map`, and a few `class` definitions from Problem 19 on.

```text
Table            Map version                          Difference array
prefix = [0]     seen = new Map(); seen.set(0, 1)     diff = new Array(n + 1).fill(0)
prefix[i+1] =    sum += item                          diff[left] += v
  prefix[i]+item count += seen.get(sum - k) || 0      diff[right + 1] -= v
answer =         seen.set(sum, (seen.get(sum)||0)+1)  value[i] = running sum of diff
  prefix[r+1] - prefix[l]
```

1. **Write the meaning of each slot as a comment**: "prefix[i] = total of the first i numbers".
2. **Inclusive `[left, right]` uses `prefix[right + 1] - prefix[left]`.** A half-open `[start, end)` uses `prefix[end] - prefix[start]`.
3. **Seed a prefix map with the empty prefix (`0` appears once), and look up before you store.**
4. **`%` can be negative in JavaScript.** Use `((value % k) + k) % k`.
5. **Do not change the caller's array** unless the problem says so.
6. **Prefix tables suit data that does not change.** One change makes every later entry wrong.
7. Complexity: say time, auxiliary space (extra memory), and what `n` and `q` (the number of queries) mean.
8. From Problem 21 on, write the brute force first when it is the natural first idea, then improve it.

## Worked examples

### Worked Example 1: Rainy Days in a Range

**Restate the task.** `rainfall` holds the millimetres of rain on each day. A day is **rainy** when it has at least 10 mm. For many questions `[left, right]` (both days included), return how many rainy days fall in the range.

**Inputs and outputs.** Input: `rainfall` (array of non-negative numbers), `questions` (array of `[left, right]` pairs). Output: an array of counts, one per question.

**Example by hand.** `rainfall = [12, 3, 10, 0, 25]`. Rainy days are positions 0, 2 and 4. Question `[1, 4]` covers positions 1 to 4, which hold two rainy days (positions 2 and 4).

**Thinking.** A count is a sum of 1s and 0s: give each day a 1 if it is rainy and a 0 if not, and build a prefix table of those. Counts can be subtracted like totals.

**Pseudocode.**

```text
rainyBefore = [0]
for each day: rainyBefore gets (last entry + 1 if the day is rainy, else + 0)
for each question [left, right]: answer = rainyBefore[right + 1] - rainyBefore[left]
```

**Code, with a test and its verified output.**

```js
function countRainyDaysInRanges(rainfall, questions) {
  const rainyBefore = [0]; // rainyBefore[i] = rainy days among the first i days
  for (let day = 0; day < rainfall.length; day += 1) {
    const isRainy = rainfall[day] >= 10 ? 1 : 0;
    rainyBefore.push(rainyBefore[day] + isRainy);
  }

  const answers = [];
  for (const question of questions) {
    answers.push(rainyBefore[question[1] + 1] - rainyBefore[question[0]]);
  }
  return answers;
}

console.log(countRainyDaysInRanges([12, 3, 10, 0, 25], [[1, 4], [0, 0], [3, 3]]).join(' '));
console.log(countRainyDaysInRanges([], []).length);
```

```output
2 1 0
0
```

**Why it works, by trace.** The table is `0, 1, 1, 2, 2, 3`. Question `[1, 4]` is `rainyBefore[5] - rainyBefore[1] = 3 - 1 = 2`. Question `[0, 0]` is `1 - 0 = 1`. Question `[3, 3]` is `2 - 2 = 0`. Time O(n + q), auxiliary space O(n) for the table (plus the answers).

### Worked Example 2: Totals at Even Positions in a Range

**Restate the task.** For many questions `[left, right]`, return the total of the numbers that sit at **even positions** (0, 2, 4, ...) inside the range. Positions are counted from the start of the whole array, not from `left`.

**Inputs and outputs.** Input: `numbers` (array of numbers), `questions` (array of `[left, right]`). Output: an array of totals.

**Example by hand.** `numbers = [5, 1, 4, 2, 6]`. Even positions hold 5, 4 and 6. For `[1, 4]` the positions 1 to 4 include even positions 2 and 4, so the answer is `4 + 6 = 10`.

**Thinking.** Keep the table for the *selected* items only: an odd position adds 0. Ranges that start at an odd position or end at an odd position then need no special treatment, because those slots just add nothing.

**Pseudocode.**

```text
evenBefore = [0]
for position from 0 to last: add numbers[position] if position is even, else add 0
answer for [left, right] = evenBefore[right + 1] - evenBefore[left]
```

**Code, with a test and its verified output.**

```js
function evenPositionTotals(numbers, questions) {
  const evenBefore = [0]; // evenBefore[i] = total of even-position items among the first i
  for (let position = 0; position < numbers.length; position += 1) {
    const added = position % 2 === 0 ? numbers[position] : 0;
    evenBefore.push(evenBefore[position] + added);
  }

  const answers = [];
  for (const question of questions) {
    answers.push(evenBefore[question[1] + 1] - evenBefore[question[0]]);
  }
  return answers;
}

console.log(evenPositionTotals([5, 1, 4, 2, 6], [[1, 4], [0, 4], [1, 1]]).join(' '));
```

```output
10 15 0
```

**Why it works, by trace.** The table is `0, 5, 5, 9, 9, 15`. For `[1, 4]`: `15 - 5 = 10`. For `[0, 4]`: `15 - 0 = 15`. For `[1, 1]` (a single odd position): `5 - 5 = 0`. Time O(n + q), auxiliary space O(n).

## How to use this file

1. **Pick the next problem in order.** Each one adds a small idea to the ones before it.
2. **Read the statement twice.** Say in your own words what goes in and what comes out, and check the `Example` block.
3. **Try before you peek.** Open the hints one at a time. Hint 3 gives the idea, never the finished code.
4. **Dry run on paper.** Write the prefix table for a small input. Most off-by-one mistakes show up there.
5. **Write the code in a separate file** (for example `problem-07.js`), call your function on the examples, and tick the practice status boxes.
6. **Only then read the solution.** Compare approaches and run the solution file to see the assertions pass.
7. **From Problem 21 on,** write the brute force first. Many solutions show it, then an "Improved approach" with both versions tested and a short "Trade-offs" paragraph.

Difficulty bands: 1 to 20 are **Beginner** (1 to 10 are direct uses of one idea, 11 to 20 are variations and small reasoning steps), 21 to 30 are **Basic** (combining ideas and edge cases), 31 to 40 are **Intermediate** (maps, 2D tables and a first optimisation) and 41 to 50 are **Medium** (interview-style challenges).

Conventions: a range `[left, right]` always includes both ends and starts counting at position 0. `-1` means "nothing found" where a problem says so. Arrays are written like `[1, 2, 3]`.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Build the Prefix Array | Beginner | Building the table with the leading zero |
| 2 | Total of a Range | Beginner | One subtraction with `right + 1` |
| 3 | Answer Many Range Questions | Beginner | Build once, answer every question |
| 4 | Recover the Original Numbers | Beginner | Undoing a prefix table by neighbour differences |
| 5 | Prefix Table Without the Leading Zero | Beginner | Handling `left = 0` when the table has no zero |
| 6 | Prefix Table That Ate the Input | Beginner | Not changing the caller's array |
| 7 | Count the Ones in Ranges | Beginner | Prefix counts of a yes/no value |
| 8 | Count a Chosen Letter in Ranges | Beginner | Prefix counts over a string |
| 9 | Words That Start and End With a Vowel | Beginner | Turning each word into 1 or 0 |
| 10 | Average of a Range, Rounded Down | Beginner | A range total divided by the range length |
| 11 | Equilibrium Index | Beginner | Total and a running left sum |
| 12 | Totals on Both Sides | Beginner | Left and right sums for every position |
| 13 | Count the Balance Points | Beginner | Counting every position with equal sides |
| 14 | Fair Cut Between Items | Beginner | Cut positions instead of item positions |
| 15 | Splits Where the Left Side Wins | Beginner | Counting valid cuts with a running sum |
| 16 | Prefix Products | Beginner | Starting value 1 for products |
| 17 | Product of a Range by Division | Beginner | Undoing a product with division |
| 18 | Count the Additions | Beginner | Counting operations of brute force and table |
| 19 | Design a Range Summer | Beginner | Wrapping the table in a class |
| 20 | Patch the Prefix After a Change | Beginner | Why changing data makes a table stale |
| 21 | Zero-Sum Subarray Exists | Basic | A repeated prefix value means a zero-sum stretch |
| 22 | Product of Array Except Self | Basic | Prefix and suffix products without division |
| 23 | Apply Range Additions | Basic | Difference array against looping |
| 24 | Busiest Moment at the Festival | Basic | Difference array over a time axis |
| 25 | Best Split of a Binary String | Basic | Two prefix counts at once |
| 26 | XOR Queries | Basic | Prefix XOR undoes itself |
| 27 | Smallest Start Value | Basic | The lowest running total decides |
| 28 | Three Equal Parts by Sum | Basic | Hitting a target of total / 3 |
| 29 | Smallest Left Part Below the Right | Basic | Prefix maximum and suffix minimum |
| 30 | Region Total Queries on a Grid | Basic | 2D prefix table in a class |
| 31 | Subarrays That Add Up to K | Intermediate | Running sum and a map, negatives allowed |
| 32 | Longest Subarray With Sum K | Intermediate | Remembering the first position of each prefix |
| 33 | Shortest Subarray With Sum K | Intermediate | Remembering the latest position instead |
| 34 | Subarrays Divisible by K | Intermediate | Equal remainders of prefix sums |
| 35 | Longest Balanced Binary Stretch | Intermediate | Mapping 0 to -1 so balanced means sum 0 |
| 36 | Matrix Block Sum | Intermediate | 2D totals with clamped edges |
| 37 | Can the Shuttle Carry Everyone | Intermediate | Difference array and a capacity check |
| 38 | Items That Fit Each Budget | Intermediate | Sort, prefix totals and binary search |
| 39 | Find an Obstacle-Free Square | Intermediate | A 2D table of counts, a total of 0 means free |
| 40 | Product of the Last K Numbers | Intermediate | Prefix products that reset on a zero |
| 41 | Longest Winning Stretch | Medium | Strictly more wins than losses |
| 42 | Smallest Removal to Fix the Remainder | Medium | Latest index of a needed remainder |
| 43 | Fair Array After Removing One | Medium | Prefix sums split by position parity |
| 44 | Best Stretch With a Minimum Length | Medium | Prefix table plus a running minimum |
| 45 | Increment Submatrices | Medium | A 2D difference array |
| 46 | Stretch of Two or More Divisible by K | Medium | Remainder map with a length rule |
| 47 | Updates First, Questions After | Medium | Difference array feeding a prefix table |
| 48 | Two Non-Overlapping Best Stretches | Medium | Best earlier stretch so far, tried in both orders |
| 49 | Good Splits of a String | Medium | Prefix and suffix distinct counts |
| 50 | Count Submatrices With Target Total | Medium | 2D prefix plus a map over row pairs |

## Problems

### Problem 01: Build the Prefix Array

- **Difficulty:** Beginner
- **Concepts:** prefix array, leading zero, accumulating a running total
- **Problem description:** A **prefix array** stores the total of the first `0` numbers, the first `1` number, the first `2` numbers, and so on up to all of them. It has one more slot than the input, and its first slot is always `0`. Write `buildPrefixArray(numbers)` that returns this array. It is the preparation step for every range question in this topic.
- **Input:** `numbers`, an array of whole numbers (they may be negative, and the array may be empty).
- **Output:** A new array with `numbers.length + 1` entries. Entry `i` is the total of `numbers[0]` to `numbers[i - 1]`.
- **Constraints:** `0 <= numbers.length <= 1000`. Do not change `numbers`.
- **Example:**

  ```text
  Input:  buildPrefixArray([3, 1, 4])
  Output: [0, 3, 4, 8]
  Input:  buildPrefixArray([])
  Output: [0]
  Input:  buildPrefixArray([-2, 5])
  Output: [0, -2, 3]
  ```

- **Explanation:** For `[3, 1, 4]`, zero numbers add up to 0, the first number gives 3, the first two give `3 + 1 = 4`, and all three give `4 + 4 = 8`. An empty list still has the single entry `0`.
- **Hints:**
  - **Hint 1:** What is the total of "no numbers at all"? Start the answer with that value.
  - **Hint 2:** Each new entry is the previous entry plus one more number from the input.
  - **Hint 3:** Start with `prefix = [0]`. For each `index` from 0 to the last position, push `prefix[index] + numbers[index]`. Return `prefix`.
- **Starter code:**

  ```js
  function buildPrefixArray(numbers) {
    // TODO: return the prefix array, starting with 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Total of a Range

- **Difficulty:** Beginner
- **Concepts:** range total, one subtraction, `right + 1`
- **Problem description:** Someone already built the prefix array for you (the format from Problem 01: first entry `0`, entry `i` is the total of the first `i` numbers). Write `totalOfRange(prefix, left, right)` that returns the total of the original numbers at positions `left` to `right`, **both included**, using only the prefix array. No loop is needed.
- **Input:** `prefix`, a prefix array; `left` and `right`, positions with `0 <= left <= right < prefix.length - 1`.
- **Output:** A number.
- **Constraints:** The call must take the same time for a range of 2 items and a range of 2 million items.
- **Example:**

  ```text
  Input:  totalOfRange([0, 3, 4, 8, 9, 14], 1, 3)
  Output: 6
  Input:  totalOfRange([0, 3, 4, 8, 9, 14], 0, 4)
  Output: 14
  Input:  totalOfRange([0, 3, 4, 8, 9, 14], 2, 2)
  Output: 4
  ```

- **Explanation:** The prefix array belongs to `[3, 1, 4, 1, 5]`. Positions 1 to 3 hold `1, 4, 1`, which add up to 6. The table says the same: entry 4 (the total of the first four numbers) is 9, entry 1 is 3, and `9 - 3 = 6`.
- **Hints:**
  - **Hint 1:** The entry for the right end contains the wanted numbers plus everything before them.
  - **Hint 2:** Which entry contains only "everything before the range"? How many numbers come before position `left`?
  - **Hint 3:** The total is `prefix[right + 1] - prefix[left]`. The table index equals how many numbers have been added.
- **Starter code:**

  ```js
  function totalOfRange(prefix, left, right) {
    // TODO: return the total of positions left..right using one subtraction
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Answer Many Range Questions

- **Difficulty:** Beginner
- **Concepts:** build once, answer many, list of queries
- **Problem description:** A shop wants the total sales between many pairs of days. Write `answerRangeQuestions(numbers, questions)` that builds the prefix array **once** and then answers every question with a subtraction. Each question is a pair `[left, right]` (both days included). Adding the days again for every question would be far too slow for the largest inputs.
- **Input:** `numbers`, an array of numbers; `questions`, an array of `[left, right]` pairs.
- **Output:** An array with one total per question, in the same order.
- **Constraints:** `0 <= numbers.length <= 100000`, `0 <= questions.length <= 100000`, and every question satisfies `0 <= left <= right < numbers.length`.
- **Example:**

  ```text
  Input:  answerRangeQuestions([2, 4, 6, 8, 10], [[0, 4], [1, 2], [3, 3]])
  Output: [30, 10, 8]
  Input:  answerRangeQuestions([5], [[0, 0]])
  Output: [5]
  Input:  answerRangeQuestions([1, 2, 3], [])
  Output: []
  ```

- **Explanation:** The prefix array is `[0, 2, 6, 12, 20, 30]`. Question `[0, 4]` is `30 - 0 = 30`, question `[1, 2]` is `12 - 2 = 10`, and question `[3, 3]` is `20 - 12 = 8`.
- **Hints:**
  - **Hint 1:** How many times does the data change? How many times do you need to read from it?
  - **Hint 2:** Do the preparation before you look at any question.
  - **Hint 3:** Build `prefix` with one loop. Then for each question push `prefix[right + 1] - prefix[left]` onto the answers.
- **Starter code:**

  ```js
  function answerRangeQuestions(numbers, questions) {
    // TODO: build the prefix array once, then answer every question
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Recover the Original Numbers

- **Difficulty:** Beginner
- **Concepts:** inverse of a prefix array, neighbour differences
- **Problem description:** A log file stores only the prefix array of some numbers and the original numbers were lost. Write `recoverNumbers(prefix)` that returns the original numbers. Because each entry is the previous entry plus one number, the number at position `i` is the gap between two neighbouring entries.
- **Input:** `prefix`, a prefix array whose first entry is `0`.
- **Output:** The original array, with `prefix.length - 1` numbers.
- **Constraints:** `1 <= prefix.length <= 1001`.
- **Example:**

  ```text
  Input:  recoverNumbers([0, 3, 4, 8])
  Output: [3, 1, 4]
  Input:  recoverNumbers([0])
  Output: []
  Input:  recoverNumbers([0, -2, 3])
  Output: [-2, 5]
  ```

- **Explanation:** In the first example the gaps are `3 - 0 = 3`, `4 - 3 = 1` and `8 - 4 = 4`. A prefix array with one entry belongs to an empty list. In the third example, `3 - (-2)` is `5`.
- **Hints:**
  - **Hint 1:** How was entry `i + 1` made from entry `i`?
  - **Hint 2:** If `new = old + number`, how do you get `number` back?
  - **Hint 3:** For `index` from 0 to `prefix.length - 2`, push `prefix[index + 1] - prefix[index]`.
- **Starter code:**

  ```js
  function recoverNumbers(prefix) {
    // TODO: return the original numbers from neighbouring differences
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Prefix Table Without the Leading Zero

- **Difficulty:** Beginner
- **Concepts:** table without a leading zero, special case at position 0, off-by-one
- **Problem description:** A colleague's table has **no** leading zero: `table[i]` is the total of `numbers[0]` to `numbers[i]`, so the table has the same length as the input. Write `inclusiveRangeTotal(table, left, right)` that returns the total of positions `left` to `right`, both included. The tricky case is `left = 0`: there is no entry before position 0 to subtract.
- **Input:** `table`, a prefix table without the leading zero; `left` and `right` with `0 <= left <= right < table.length`.
- **Output:** A number.
- **Constraints:** Never read `table[-1]`. Use only the table, not the original numbers.
- **Example:**

  ```text
  Input:  inclusiveRangeTotal([3, 4, 8, 9, 14], 1, 3)
  Output: 6
  Input:  inclusiveRangeTotal([3, 4, 8, 9, 14], 0, 2)
  Output: 8
  Input:  inclusiveRangeTotal([3, 4, 8, 9, 14], 4, 4)
  Output: 5
  ```

- **Explanation:** The table belongs to `[3, 1, 4, 1, 5]`. Positions 1 to 3 are `table[3] - table[0] = 9 - 3 = 6`. Positions 0 to 2 are just `table[2] = 8`, because nothing comes before position 0. A single position 4 is `table[4] - table[3] = 14 - 9 = 5`.
- **Hints:**
  - **Hint 1:** Which entry holds "everything up to and including `right`"? Which holds "everything before `left`"?
  - **Hint 2:** Everything before `left` is `table[left - 1]`, but only when `left` is at least 1.
  - **Hint 3:** If `left === 0`, return `table[right]`. Otherwise return `table[right] - table[left - 1]`.
- **Starter code:**

  ```js
  function inclusiveRangeTotal(table, left, right) {
    // TODO: handle left === 0 separately
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Prefix Table That Ate the Input

- **Difficulty:** Beginner
- **Concepts:** not changing the caller's array, building a new array, running total
- **Problem description:** A student builds running totals by overwriting the input, with `numbers[index] += numbers[index - 1]` for every position. The totals come out right, but the caller's array is destroyed, so calling the function a second time on the same array gives different, wrong answers. Write `runningTotals(numbers)` that returns a **new** array of the same length, where entry `i` is the total of `numbers[0]` to `numbers[i]`, and leaves `numbers` exactly as it was.
- **Input:** `numbers`, an array of whole numbers (may be negative or empty).
- **Output:** A new array with `numbers.length` entries.
- **Constraints:** `0 <= numbers.length <= 1000`. After the call, `numbers` must hold its original values, and two calls on the same array must return the same result.
- **Example:**

  ```text
  Input:  runningTotals([3, 1, 4])
  Output: [3, 4, 8]
  Input:  runningTotals([])
  Output: []
  Input:  runningTotals([5, -5, 5])
  Output: [5, 0, 5]
  ```

- **Explanation:** For `[3, 1, 4]` the totals after one, two and three numbers are 3, `3 + 1 = 4` and `4 + 4 = 8`. The input still reads `[3, 1, 4]` afterwards.
- **Hints:**
  - **Hint 1:** Where did the buggy version keep its answers? Where should they live instead?
  - **Hint 2:** Keep the total so far in a variable, and push each new total onto a fresh array.
  - **Hint 3:** Start `running` at 0 and `totals` empty. For each number, add it to `running`, then push `running` onto `totals`. Return `totals`.
- **Starter code:**

  ```js
  function runningTotals(numbers) {
    // TODO: return a new array of running totals; do not write into numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Count the Ones in Ranges

- **Difficulty:** Beginner
- **Concepts:** prefix counts, a yes/no value as 1 or 0, range count by subtraction
- **Problem description:** A door sensor records one reading per minute: `1` when the door was open and `0` when it was closed. Management asks many questions such as "in how many minutes between minute 2 and minute 5 was the door open?". Write `countOnesInRanges(bits, questions)` that builds a table of "ones among the first `i` readings" once and answers every question with a subtraction. A count of ones is a sum of the readings, so the table is a prefix sum.
- **Input:** `bits`, an array containing only `0` and `1`; `questions`, an array of `[left, right]` pairs (both minutes included).
- **Output:** An array with the number of ones in each range, in question order.
- **Constraints:** `0 <= bits.length <= 100000`; every question satisfies `0 <= left <= right < bits.length`.
- **Example:**

  ```text
  Input:  countOnesInRanges([1, 0, 1, 1, 0, 1], [[0, 5], [1, 2], [2, 3]])
  Output: [4, 1, 2]
  Input:  countOnesInRanges([0, 0, 0], [[0, 2]])
  Output: [0]
  Input:  countOnesInRanges([1], [[0, 0]])
  Output: [1]
  ```

- **Explanation:** The table of ones is `[0, 1, 1, 2, 3, 3, 4]`. Range `[0, 5]` is `4 - 0 = 4`, range `[1, 2]` is `2 - 1 = 1`, and range `[2, 3]` is `3 - 1 = 2`.
- **Hints:**
  - **Hint 1:** If every item is already 0 or 1, what does the total of a range tell you?
  - **Hint 2:** You can reuse the prefix table from Problem 01 on the readings themselves.
  - **Hint 3:** Build `ones` with a leading 0, adding each reading to the previous entry. Answer each question with `ones[right + 1] - ones[left]`.
- **Starter code:**

  ```js
  function countOnesInRanges(bits, questions) {
    // TODO: build a prefix table of ones, then answer each question
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Count a Chosen Letter in Ranges

- **Difficulty:** Beginner
- **Concepts:** prefix counts over a string, comparing characters, range count
- **Problem description:** An editor shows how often a letter appears between two positions of a text. Write `countLetterInRanges(text, letter, questions)` that returns, for each question `[left, right]` (both positions included), how many characters in that stretch equal `letter`. Build the table of "occurrences among the first `i` characters" once. Upper and lower case letters are different characters.
- **Input:** `text`, a string; `letter`, a one-character string; `questions`, an array of `[left, right]` pairs.
- **Output:** An array of counts, one per question.
- **Constraints:** `0 <= text.length <= 100000`; every question satisfies `0 <= left <= right < text.length`.
- **Example:**

  ```text
  Input:  countLetterInRanges('banana', 'a', [[0, 5], [1, 3], [4, 4]])
  Output: [3, 2, 0]
  Input:  countLetterInRanges('aaa', 'a', [[0, 2]])
  Output: [3]
  Input:  countLetterInRanges('', 'x', [])
  Output: []
  ```

- **Explanation:** In `'banana'` the letter `a` sits at positions 1, 3 and 5. The whole text has 3; positions 1 to 3 (`'ana'`) have 2; position 4 is an `n`, so 0.
- **Hints:**
  - **Hint 1:** Turn each character into 1 (it is the chosen letter) or 0 (it is not).
  - **Hint 2:** Characters of a string can be read with `text[index]` and compared with `===`.
  - **Hint 3:** `table[0]` is 0. For each index, `table[index + 1]` is `table[index]` plus 1 if `text[index]` equals `letter`, otherwise plus 0. Then subtract as before.
- **Starter code:**

  ```js
  function countLetterInRanges(text, letter, questions) {
    // TODO: prefix table of how many times `letter` appeared so far
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Words That Start and End With a Vowel

- **Difficulty:** Beginner
- **Concepts:** prefix counts over an array of strings, two conditions per item
- **Problem description:** A word is **vowel-bounded** when its first letter and its last letter are both vowels (`a`, `e`, `i`, `o`, `u`). A one-letter vowel word such as `'a'` counts. Write `countVowelBoundedWords(words, questions)` that returns, for each question `[left, right]` (both positions included), how many words in that stretch of the list are vowel-bounded.
- **Input:** `words`, an array of non-empty lowercase words; `questions`, an array of `[left, right]` pairs.
- **Output:** An array of counts, one per question.
- **Constraints:** `0 <= words.length <= 100000`; every question satisfies `0 <= left <= right < words.length`.
- **Example:**

  ```text
  Input:  countVowelBoundedWords(['apple', 'tree', 'eye', 'a', 'sky'], [[0, 4], [1, 2], [3, 4]])
  Output: [3, 1, 1]
  Input:  countVowelBoundedWords(['sky'], [[0, 0]])
  Output: [0]
  ```

- **Explanation:** `apple`, `eye` and `a` are vowel-bounded; `tree` ends in `e` but starts with `t`, and `sky` starts with `s`. The table is `[0, 1, 1, 2, 3, 3]`, so `[0, 4]` is 3, `[1, 2]` is `2 - 1 = 1` and `[3, 4]` is `3 - 2 = 1`.
- **Hints:**
  - **Hint 1:** Decide for one word first: yes (1) or no (0).
  - **Hint 2:** The last letter of a word is at position `word.length - 1`.
  - **Hint 3:** Give every word a 1 when both its first and last letters are in `'aeiou'`, else a 0, and build the prefix table of those values.
- **Starter code:**

  ```js
  function countVowelBoundedWords(words, questions) {
    // TODO: score each word 1 or 0, build the table, answer the questions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Average of a Range, Rounded Down

- **Difficulty:** Beginner
- **Concepts:** range total, range length, `Math.floor`
- **Problem description:** A coach wants the average score between two matches, for many pairs of matches. Write `rangeAveragesFloor(scores, questions)` that returns, for each question `[left, right]` (both matches included), the average of the scores in that range **rounded down** to a whole number. The average is the range total divided by the number of items in the range, which is `right - left + 1`.
- **Input:** `scores`, an array of non-negative whole numbers; `questions`, an array of `[left, right]` pairs.
- **Output:** An array of whole numbers, one per question.
- **Constraints:** `1 <= scores.length <= 100000`; every question satisfies `0 <= left <= right < scores.length`.
- **Example:**

  ```text
  Input:  rangeAveragesFloor([4, 8, 6, 10, 2], [[0, 4], [1, 3], [2, 2]])
  Output: [6, 8, 6]
  Input:  rangeAveragesFloor([1, 2], [[0, 1]])
  Output: [1]
  ```

- **Explanation:** Whole list: `30 / 5 = 6`. Positions 1 to 3: `(8 + 6 + 10) / 3 = 8`. Position 2 alone: 6. In the second example `3 / 2 = 1.5`, which rounds down to 1.
- **Hints:**
  - **Hint 1:** Two numbers are needed for one average. Which one comes from the table?
  - **Hint 2:** The number of items in `[left, right]` is `right - left + 1`, not `right - left`.
  - **Hint 3:** Compute `total = prefix[right + 1] - prefix[left]` and `count = right - left + 1`, then give back `Math.floor(total / count)`.
- **Starter code:**

  ```js
  function rangeAveragesFloor(scores, questions) {
    // TODO: use a prefix table for totals, then divide by the range length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Equilibrium Index

- **Difficulty:** Beginner
- **Concepts:** total, running left sum, right sum by subtraction
- **Problem description:** A train has cars with different loads. A **balance car** is a car where the total load of all cars in front of it equals the total load of all cars behind it. The balance car's own load belongs to neither side, and a side with no cars has a total of 0. Write `leftmostPivot(loads)` that returns the position of the **leftmost** balance car, or `-1` if there is none. Do not add up both sides again for each car.
- **Input:** `loads`, an array of whole numbers (may be negative or zero).
- **Output:** A position, or `-1`.
- **Constraints:** `0 <= loads.length <= 100000`. Aim for one pass after finding the total.
- **Example:**

  ```text
  Input:  leftmostPivot([4, 1, 2, 1, 4])
  Output: 2
  Input:  leftmostPivot([1, 2, 3])
  Output: -1
  Input:  leftmostPivot([7])
  Output: 0
  ```

- **Explanation:** In `[4, 1, 2, 1, 4]` the total is 12. At position 2 the left side is `4 + 1 = 5` and the right side is `12 - 5 - 2 = 5`. A single car has two empty sides, both 0, so position 0 is a balance car.
- **Hints:**
  - **Hint 1:** If you know the total and the left side, what is left for the right side?
  - **Hint 2:** The right side is the total minus the left side minus the current load.
  - **Hint 3:** Find `total` first. Keep `leftSum` at 0. For each position, compute `rightSum` and compare it with `leftSum`; if equal, return the position. Only then add the current load to `leftSum`.
- **Starter code:**

  ```js
  function leftmostPivot(loads) {
    // TODO: return the leftmost position where left total equals right total, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Totals on Both Sides

- **Difficulty:** Beginner
- **Concepts:** left total and right total for every position, prefix table
- **Problem description:** For every position of a list you want to know the total of the items **before** it and the total of the items **after** it (the item itself is in neither). Write `sidesAtEveryPosition(numbers)` that returns an array of `[leftTotal, rightTotal]` pairs, one per position. An empty side has total 0. This is the information behind pivot questions, laid out for every position.
- **Input:** `numbers`, an array of whole numbers (may be empty).
- **Output:** An array of `[leftTotal, rightTotal]` pairs with the same length as `numbers`.
- **Constraints:** `0 <= numbers.length <= 100000`. One prefix table, no inner loops.
- **Example:**

  ```text
  Input:  sidesAtEveryPosition([3, 1, 4])
  Output: [[0, 5], [3, 4], [4, 0]]
  Input:  sidesAtEveryPosition([7])
  Output: [[0, 0]]
  Input:  sidesAtEveryPosition([])
  Output: []
  ```

- **Explanation:** At position 0 nothing is on the left, and the right holds `1 + 4 = 5`. At position 1 the left holds 3 and the right holds 4. At position 2 the left holds `3 + 1 = 4` and nothing is on the right.
- **Hints:**
  - **Hint 1:** The left total of position `i` is the total of the first `i` numbers.
  - **Hint 2:** The right total is the grand total minus everything up to and including position `i`.
  - **Hint 3:** Build `prefix` with a leading 0. The grand total is the last entry. For each `index`, the pair is `prefix[index]` and `total - prefix[index + 1]`.
- **Starter code:**

  ```js
  function sidesAtEveryPosition(numbers) {
    // TODO: return [leftTotal, rightTotal] for each position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Count the Balance Points

- **Difficulty:** Beginner
- **Concepts:** counting every pivot, zeros create several pivots
- **Problem description:** A pivot is a position where the total before it equals the total after it (the item itself counts on neither side). Problem 11 stops at the first pivot, but zeros can create several. Write `countBalancePoints(numbers)` that returns **how many** positions are pivots.
- **Input:** `numbers`, an array of whole numbers (may be negative, zero or empty).
- **Output:** The number of pivot positions, a whole number.
- **Constraints:** `0 <= numbers.length <= 100000`. Do not stop at the first pivot.
- **Example:**

  ```text
  Input:  countBalancePoints([5, 0, 0, 5])
  Output: 2
  Input:  countBalancePoints([0, 0, 0])
  Output: 3
  Input:  countBalancePoints([1, 2, 3])
  Output: 0
  ```

- **Explanation:** In `[5, 0, 0, 5]` the total is 10. Position 1 has 5 on the left and `10 - 5 - 0 = 5` on the right, and so does position 2. Positions 0 and 3 are not pivots (0 against 5, and 5 against 0). In `[0, 0, 0]` every position has 0 on both sides.
- **Hints:**
  - **Hint 1:** Use the same check as Problem 11, but do not return when it succeeds.
  - **Hint 2:** Keep a counter and increase it each time the two sides match.
  - **Hint 3:** Find `total`. For each position compute `rightSum = total - leftSum - numbers[index]`; if it equals `leftSum`, add 1 to `count`. Then add the item to `leftSum`.
- **Starter code:**

  ```js
  function countBalancePoints(numbers) {
    // TODO: count the positions where the left total equals the right total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Fair Cut Between Items

- **Difficulty:** Beginner
- **Concepts:** cut positions between items, left total against right total
- **Problem description:** Two friends split a row of treasure chests by drawing a line **between** two neighbouring chests. A cut is **fair** when the chests on the left of the line hold the same total as the chests on the right. Each side must get at least one chest. A cut is named by `k`, the number of chests on its left. Write `fairCuts(chests)` that returns every fair `k`, in increasing order.
- **Input:** `chests`, an array of whole numbers (may be negative or zero).
- **Output:** An array of fair cut numbers `k`, with `1 <= k <= chests.length - 1`.
- **Constraints:** `0 <= chests.length <= 100000`. A list with fewer than two chests has no cut.
- **Example:**

  ```text
  Input:  fairCuts([1, 2, 3, 0, 6])
  Output: [3, 4]
  Input:  fairCuts([2, 2])
  Output: [1]
  Input:  fairCuts([4])
  Output: []
  ```

- **Explanation:** The total of `[1, 2, 3, 0, 6]` is 12. After three chests the left holds 6 and the right holds 6. After four chests the left still holds 6 (the 0 adds nothing) and so does the right. Cuts 1 and 2 give 1 against 11 and 3 against 9.
- **Hints:**
  - **Hint 1:** A cut after `k` chests is not the same as a position: it sits between positions `k - 1` and `k`.
  - **Hint 2:** The left total is the running total after `k` chests, and the right total is the grand total minus that.
  - **Hint 3:** Find `total`. Walk positions 0 to `length - 2`, adding each chest to `left`. After adding, the cut is `index + 1`; if `left * 2` equals `total`, record it.
- **Starter code:**

  ```js
  function fairCuts(chests) {
    // TODO: return the list of k where the first k chests equal the rest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Splits Where the Left Side Wins

- **Difficulty:** Beginner
- **Concepts:** counting valid cuts, running sum, strict comparison
- **Problem description:** A row of scores is cut into a non-empty left part and a non-empty right part. The left part **wins** when its total is strictly greater than the total of the right part. Write `countLeftWins(scores)` that returns the number of cuts (positions between two neighbouring scores) at which the left part wins. Scores can be negative, so the right total can be below zero.
- **Input:** `scores`, an array of whole numbers.
- **Output:** The number of winning cuts.
- **Constraints:** `0 <= scores.length <= 100000`. With fewer than two scores there is no cut, so the answer is 0. Equal totals are not a win.
- **Example:**

  ```text
  Input:  countLeftWins([10, 4, -8, 7])
  Output: 2
  Input:  countLeftWins([1, 1])
  Output: 0
  Input:  countLeftWins([3, 2, 1])
  Output: 1
  ```

- **Explanation:** For `[10, 4, -8, 7]` the total is 13. Cut after one score: 10 against 3, a win. After two: 14 against -1, a win. After three: 6 against 7, no. In `[3, 2, 1]` the first cut is a draw (3 against 3) and the second is a win (5 against 1).
- **Hints:**
  - **Hint 1:** For each cut you need the left total and the right total.
  - **Hint 2:** Keep the left total as a running sum and get the right total by subtracting it from the grand total.
  - **Hint 3:** Find `total`. Loop positions 0 to `length - 2`, adding each score to `left`. If `left` is greater than `total - left`, add 1 to the answer.
- **Starter code:**

  ```js
  function countLeftWins(scores) {
    // TODO: count the cuts where the left total is strictly greater than the right total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Prefix Products

- **Difficulty:** Beginner
- **Concepts:** prefix table for products, starting value 1
- **Problem description:** A prefix table does not have to hold sums. A **prefix product** table holds the product of the first `0` numbers, the first `1` number, the first `2` numbers, and so on. The product of no numbers at all is `1`, because multiplying by 1 changes nothing, so the table starts with `1` instead of `0`. Write `prefixProducts(numbers)` that returns this table.
- **Input:** `numbers`, an array of whole numbers from 0 to 9.
- **Output:** A new array with `numbers.length + 1` entries; entry `i` is the product of the first `i` numbers.
- **Constraints:** `0 <= numbers.length <= 15`, so every product fits comfortably in a JavaScript number.
- **Example:**

  ```text
  Input:  prefixProducts([2, 3, 4])
  Output: [1, 2, 6, 24]
  Input:  prefixProducts([])
  Output: [1]
  Input:  prefixProducts([2, 0, 5])
  Output: [1, 2, 0, 0]
  ```

- **Explanation:** In the first example the entries are `1`, `1 * 2`, `2 * 3` and `6 * 4`. After a `0` appears, every later product is 0, whatever the next numbers are.
- **Hints:**
  - **Hint 1:** What is the product of zero numbers? It must not change any product you multiply it into.
  - **Hint 2:** Each new entry is the previous entry times the next number.
  - **Hint 3:** Start with `table = [1]`. For each `index`, push `table[index] * numbers[index]`. Return `table`.
- **Starter code:**

  ```js
  function prefixProducts(numbers) {
    // TODO: return the table of products, starting with 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Product of a Range by Division

- **Difficulty:** Beginner
- **Concepts:** undoing a product with division, why zero breaks it
- **Problem description:** A product is undone by division the way a sum is undone by subtraction. With a prefix-product table (Problem 16), the product of positions `left` to `right` is `table[right + 1]` divided by `table[left]`. Write `productsOfRanges(numbers, questions)` that answers many questions `[left, right]` (both positions included) this way. The numbers are never 0, because dividing by a table entry of 0 would break the method.
- **Input:** `numbers`, an array of whole numbers from 1 to 9; `questions`, an array of `[left, right]` pairs.
- **Output:** An array of products, one per question.
- **Constraints:** `0 <= numbers.length <= 15`; every question satisfies `0 <= left <= right < numbers.length`.
- **Example:**

  ```text
  Input:  productsOfRanges([2, 3, 4, 5], [[0, 3], [1, 2], [3, 3]])
  Output: [120, 12, 5]
  Input:  productsOfRanges([7], [[0, 0]])
  Output: [7]
  ```

- **Explanation:** The table is `[1, 2, 6, 24, 120]`. Range `[1, 2]` is `24 / 2 = 12`, which is `3 * 4`. Range `[3, 3]` is `120 / 24 = 5`. Range `[0, 3]` divides by `table[0]`, which is 1.
- **Hints:**
  - **Hint 1:** Which table entry holds "everything up to the right end"? Which holds "everything before the range"?
  - **Hint 2:** A sum subtracts the part before the range. What undoes a product?
  - **Hint 3:** Build the table with a leading 1. For each question compute `table[right + 1] / table[left]`.
- **Starter code:**

  ```js
  function productsOfRanges(numbers, questions) {
    // TODO: build a prefix-product table, then divide for each question
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Count the Additions

- **Difficulty:** Beginner
- **Concepts:** counting operations, brute force against table, when a table does not pay off
- **Problem description:** A prefix table saves work only when there are many questions. Write `countOperations(numbers, questions)` that really answers the questions **both ways** and counts the steps. The brute force adds every number of the range (1 step per number added). The table way costs 1 step per number to build the table and 1 step per question (the subtraction). Return `{ bruteSteps, tableSteps, sameAnswers }`, where `sameAnswers` is `true` when both ways gave the same totals.
- **Input:** `numbers`, an array of whole numbers; `questions`, an array of `[left, right]` pairs (both ends included).
- **Output:** An object with three fields: two step counts and a boolean.
- **Constraints:** `0 <= numbers.length <= 1000`; every question satisfies `0 <= left <= right < numbers.length`.
- **Example:**

  ```text
  Input:  countOperations([1, 1, 1, 1, 1, 1], [[0, 5], [0, 5], [0, 5]])
  Output: { bruteSteps: 18, tableSteps: 9, sameAnswers: true }
  Input:  countOperations([1, 2, 3, 4, 5, 6], [[2, 2]])
  Output: { bruteSteps: 1, tableSteps: 7, sameAnswers: true }
  ```

- **Explanation:** In the first example each question covers 6 numbers, so the brute force takes `3 * 6 = 18` steps, while the table takes `6 + 3 = 9`. In the second example there is one tiny question: brute force takes 1 step, the table `6 + 1 = 7`. One question does not repay the building cost.
- **Hints:**
  - **Hint 1:** Keep two counters, one for each way, and add 1 each time a step happens.
  - **Hint 2:** A range `[left, right]` has `right - left + 1` numbers, and the brute force adds each one.
  - **Hint 3:** First loop over the questions with an inner loop from `left` to `right`, adding to `total` and to `bruteSteps`. Then build the table (count each number) and answer by subtraction (count each question). Compare the two answer lists.
- **Starter code:**

  ```js
  function countOperations(numbers, questions) {
    // TODO: answer every question both ways, count the steps, and compare the answers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Design a Range Summer

- **Difficulty:** Beginner
- **Concepts:** wrapping the prefix table in a class, build once in the constructor
- **Problem description:** Other code should not have to know about prefix tables. Write a class `RangeSummer`. Its constructor receives the numbers and builds the prefix table once, keeping it in `this.prefix`. The method `total(left, right)` returns the total of positions `left` to `right` (both included) with one subtraction, and `totalOfAll()` returns the total of every number. Neither method may loop.
- **Input:** The constructor takes `numbers` (an array of whole numbers). `total` takes two positions.
- **Output:** `total` and `totalOfAll` return numbers.
- **Constraints:** `0 <= numbers.length <= 100000`; every call to `total` satisfies `0 <= left <= right < numbers.length`.
- **Example:**

  ```text
  Input:  const summer = new RangeSummer([2, 4, 6, 8, 10]);
          summer.total(1, 3)
  Output: 18
  Input:  summer.totalOfAll()
  Output: 30
  Input:  new RangeSummer([]).totalOfAll()
  Output: 0
  ```

- **Explanation:** The table is `[0, 2, 6, 12, 20, 30]`. `total(1, 3)` is `20 - 2 = 18`, which is `4 + 6 + 8`. The total of everything is the last table entry, 30. An empty list has the table `[0]`, so its total is 0.
- **Hints:**
  - **Hint 1:** The constructor runs once per object, so it is the right place for the loop.
  - **Hint 2:** Store the table as `this.prefix` so the methods can read it later.
  - **Hint 3:** In the constructor build the table with a leading 0. `total` returns `this.prefix[right + 1] - this.prefix[left]`; `totalOfAll` returns the last entry of `this.prefix`.
- **Starter code:**

  ```js
  class RangeSummer {
    constructor(numbers) {
      // TODO: build the prefix table once and store it in this.prefix
    }

    total(left, right) {
      // TODO: one subtraction
    }

    totalOfAll() {
      // TODO: the total of every number
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Patch the Prefix After a Change

- **Difficulty:** Beginner
- **Concepts:** stale table, why changing data is costly, patching in place
- **Problem description:** A prefix table is a snapshot. When one number changes, every table entry from that number onward becomes wrong, because each of them includes it. Write `updateValue(prefix, position, newValue)` for a table with a leading zero. It changes the table **in place** so that it matches the list after `numbers[position]` is replaced by `newValue`, and returns how many entries it rewrote (every entry from `position + 1` to the end). The old number is not given: read it from the table.
- **Input:** `prefix`, a prefix table with a leading 0; `position`, a position in the original list; `newValue`, a whole number.
- **Output:** The number of entries rewritten. The table itself is changed.
- **Constraints:** `0 <= position < prefix.length - 1`.
- **Example:**

  ```text
  Input:  prefix = [0, 3, 4, 8]    (belongs to [3, 1, 4])
          updateValue(prefix, 1, 10)
  Output: 2, and prefix is now [0, 3, 13, 17]
  Input:  prefix = [0, 3, 4, 8]
          updateValue(prefix, 2, 0)
  Output: 1, and prefix is now [0, 3, 4, 4]
  ```

- **Explanation:** Position 1 held `4 - 3 = 1` and becomes 10, a change of `+9`. Entries 2 and 3 both contain that number, so both grow by 9: `4 + 9 = 13` and `8 + 9 = 17`. Entries 0 and 1 come before it and stay the same.
- **Hints:**
  - **Hint 1:** How do you recover the old number from two neighbouring entries?
  - **Hint 2:** Compute the change as the new value minus the old value. Which entries contain the changed number?
  - **Hint 3:** `oldValue = prefix[position + 1] - prefix[position]`. Add `newValue - oldValue` to every entry from `position + 1` to the end, counting them.
- **Starter code:**

  ```js
  function updateValue(prefix, position, newValue) {
    // TODO: patch the table in place and return how many entries were rewritten
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Zero-Sum Subarray Exists

- **Difficulty:** Basic
- **Concepts:** repeated prefix value, `Set`, early exit
- **Problem description:** A **stretch** is a non-empty run of neighbouring items. A bank wants to know whether any stretch of its daily changes adds up to exactly 0 (money in equals money out). Write `hasZeroSumStretch(changes)` that returns `true` when such a stretch exists. Write the obvious brute force first. Then notice that two equal prefix values mean the items between them add up to 0, and use a `Set` of the prefix values seen so far.
- **Input:** `changes`, an array of whole numbers (positive, negative or zero).
- **Output:** `true` or `false`.
- **Constraints:** `0 <= changes.length <= 100000`. A single `0` is a stretch with sum 0.
- **Example:**

  ```text
  Input:  hasZeroSumStretch([4, 2, -3, 1, 6])
  Output: true
  Input:  hasZeroSumStretch([1, 2, 3])
  Output: false
  Input:  hasZeroSumStretch([0])
  Output: true
  ```

- **Explanation:** In `[4, 2, -3, 1, 6]` the stretch `2, -3, 1` adds up to 0. The running sums are 4, 6, 3, 4: the value 4 appears twice, and the numbers added between the two appearances are `2, -3, 1`.
- **Hints:**
  - **Hint 1:** If the running sum is the same at two moments, what did the items in between add up to?
  - **Hint 2:** The empty prefix has sum 0, so a running sum of exactly 0 also counts.
  - **Hint 3:** Put `0` in a set. For each number, add it to `runningSum`. If the set already has `runningSum`, return `true`; otherwise add it to the set. Return `false` at the end.
- **Starter code:**

  ```js
  function hasZeroSumStretch(changes) {
    // TODO: brute force first, then try a Set of running sums
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Product of Array Except Self

- **Difficulty:** Basic
- **Concepts:** prefix and suffix products, no division, two passes
- **Problem description:** For every position, find the product of **all the other** numbers (everything except the item at that position). Division is not allowed, because a zero among the numbers breaks it. Write `productsExceptSelf(numbers)` that returns an array where entry `i` is the product of every number except `numbers[i]`. Brute force first. Then notice that the product of everything except position `i` is "the product before `i`" times "the product after `i`".
- **Input:** `numbers`, an array of whole numbers from 0 to 9.
- **Output:** An array of the same length. The product of no numbers (a one-item list has no others) is 1.
- **Constraints:** `0 <= numbers.length <= 15`. Do not divide.
- **Example:**

  ```text
  Input:  productsExceptSelf([1, 2, 3, 4])
  Output: [24, 12, 8, 6]
  Input:  productsExceptSelf([2, 0, 3])
  Output: [0, 6, 0]
  Input:  productsExceptSelf([5])
  Output: [1]
  ```

- **Explanation:** For `[1, 2, 3, 4]` position 0 gets `2 * 3 * 4 = 24`, and position 2 gets `1 * 2 * 4 = 8`. For `[2, 0, 3]` only position 1 avoids the zero: `2 * 3 = 6`.
- **Hints:**
  - **Hint 1:** Split "everything else" into the part to the left and the part to the right.
  - **Hint 2:** One pass from the left can store, for each position, the product of everything before it.
  - **Hint 3:** Pass 1 (left to right): store `leftProduct` in the answer, then multiply `leftProduct` by the item. Pass 2 (right to left): multiply the answer by `rightProduct`, then multiply `rightProduct` by the item.
- **Starter code:**

  ```js
  function productsExceptSelf(numbers) {
    // TODO: return the product of all other numbers for every position, without division
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Apply Range Additions

- **Difficulty:** Basic
- **Concepts:** difference array, many range updates, rebuilding with a running sum
- **Problem description:** A list of starting values receives many updates. An update `[left, right, amount]` adds `amount` to **every** position from `left` to `right` (both included); the amount may be negative. Write `applyAdditions(numbers, updates)` that returns the final list without changing `numbers`. Looping over each range works but costs the range length per update. Instead, write `+amount` at `left` and `-amount` at `right + 1` in a difference array, and rebuild with a running sum at the end.
- **Input:** `numbers`, an array of whole numbers; `updates`, an array of `[left, right, amount]` triples.
- **Output:** A new array with the updated values.
- **Constraints:** `0 <= numbers.length <= 100000`; every update has `0 <= left <= right < numbers.length`.
- **Example:**

  ```text
  Input:  applyAdditions([1, 1, 1, 1, 1], [[0, 2, 5], [1, 3, -2]])
  Output: [6, 4, 4, -1, 1]
  Input:  applyAdditions([3], [[0, 0, 4]])
  Output: [7]
  Input:  applyAdditions([2, 2], [])
  Output: [2, 2]
  ```

- **Explanation:** Position 0 gets only `+5`. Positions 1 and 2 get `+5 - 2 = +3`. Position 3 gets `-2`. Position 4 gets nothing. Added to the starting 1s this gives `6, 4, 4, -1, 1`.
- **Hints:**
  - **Hint 1:** Think of a note "the change starts here" and a note "the change stops after here".
  - **Hint 2:** The "stops" note goes at `right + 1`, so the difference array needs one spare slot.
  - **Hint 3:** Make `difference` with `numbers.length + 1` zeros. For each update add `amount` at `left` and subtract it at `right + 1`. Then keep a running sum of `difference` and add it to each starting value.
- **Starter code:**

  ```js
  function applyAdditions(numbers, updates) {
    // TODO: brute force first, then a difference array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Busiest Moment at the Festival

- **Difficulty:** Basic
- **Concepts:** difference array on a time axis, peak of a running sum
- **Problem description:** A festival has `hours` hours numbered `0` to `hours - 1`. Each visitor stays from an arrival hour to a leaving hour, **both included**, so someone with `[2, 4]` is present in hours 2, 3 and 4. Write `busiestHour(visits, hours)` that returns `{ hour, visitors }`: the **earliest** hour with the most visitors present, and how many. With no visits the answer is `{ hour: 0, visitors: 0 }`. Counting visitors hour by hour costs `hours * visits`; a difference array on the time axis does it in one pass.
- **Input:** `visits`, an array of `[arrive, leave]` pairs; `hours`, a whole number.
- **Output:** An object `{ hour, visitors }`.
- **Constraints:** `1 <= hours <= 100000`; every visit has `0 <= arrive <= leave < hours`.
- **Example:**

  ```text
  Input:  busiestHour([[1, 3], [2, 5], [3, 6]], 8)
  Output: { hour: 3, visitors: 3 }
  Input:  busiestHour([], 5)
  Output: { hour: 0, visitors: 0 }
  Input:  busiestHour([[0, 1], [2, 3]], 4)
  Output: { hour: 0, visitors: 1 }
  ```

- **Explanation:** In the first example hour 3 is the only hour when all three visitors are present. In the third example no two visits overlap, so the most visitors in any hour is 1, first reached at hour 0.
- **Hints:**
  - **Hint 1:** Arriving adds one person and leaving removes one person. Where does the removal take effect?
  - **Hint 2:** A visitor who leaves at hour `leave` is still there in that hour, so the removal belongs at `leave + 1`.
  - **Hint 3:** Add 1 at `arrive` and subtract 1 at `leave + 1` in an array of `hours + 1` zeros. Walk the hours with a running sum and keep the first hour where it is largest.
- **Starter code:**

  ```js
  function busiestHour(visits, hours) {
    // TODO: brute force first, then a difference array over the hours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Best Split of a Binary String

- **Difficulty:** Basic
- **Concepts:** two prefix counts at once, scoring every cut
- **Problem description:** Cut a string of `'0'` and `'1'` characters into a non-empty left part and a non-empty right part. The **score** of a cut is the number of `'0'` characters in the left part plus the number of `'1'` characters in the right part. Write `bestSplitScore(bits)` that returns the highest score over all cuts. Counting both parts from scratch for each cut is the brute force. Keep two running counts instead.
- **Input:** `bits`, a string of `'0'` and `'1'` characters.
- **Output:** The highest score, a whole number.
- **Constraints:** `2 <= bits.length <= 100000`.
- **Example:**

  ```text
  Input:  bestSplitScore('011101')
  Output: 5
  Input:  bestSplitScore('00')
  Output: 1
  Input:  bestSplitScore('1111')
  Output: 3
  ```

- **Explanation:** In `'011101'` cut after the first character: the left part `'0'` has one zero and the right part `'11101'` has four ones, so the score is 5. No cut does better.
- **Hints:**
  - **Hint 1:** The ones in the right part are all the ones minus the ones in the left part.
  - **Hint 2:** Keep two counters while the cut moves right: zeros in the left part and ones in the left part.
  - **Hint 3:** Count `totalOnes` first. For each cut position, update `leftZeros` or `leftOnes` with the new character, compute `leftZeros + (totalOnes - leftOnes)` and keep the best. The last character is never a cut position because the right part would be empty.
- **Starter code:**

  ```js
  function bestSplitScore(bits) {
    // TODO: brute force first, then keep running counts of zeros and ones on the left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: XOR Queries

- **Difficulty:** Basic
- **Concepts:** prefix XOR, an operation that undoes itself
- **Problem description:** The `^` operator (XOR) compares two whole numbers bit by bit and keeps a 1 where the bits differ, so `6 ^ 3` is `5`. XOR has two useful rules: `a ^ a` is `0`, and `a ^ 0` is `a`. So XOR undoes itself, and a prefix table can use `^` where a sum table uses `+` and `-`. Write `xorOfRanges(numbers, questions)` that returns, for each question `[left, right]` (both included), the XOR of `numbers[left]` to `numbers[right]`.
- **Input:** `numbers`, an array of whole numbers from 0 to 1,000,000; `questions`, an array of `[left, right]` pairs.
- **Output:** An array of whole numbers, one per question.
- **Constraints:** `0 <= numbers.length <= 100000`; every question satisfies `0 <= left <= right < numbers.length`.
- **Example:**

  ```text
  Input:  xorOfRanges([1, 3, 4, 8], [[0, 1], [1, 2], [0, 3], [3, 3]])
  Output: [2, 7, 14, 8]
  Input:  xorOfRanges([7, 7], [[0, 1]])
  Output: [0]
  Input:  xorOfRanges([5], [[0, 0]])
  Output: [5]
  ```

- **Explanation:** The XOR table is `[0, 1, 2, 6, 14]`. Range `[1, 2]` is `table[3] ^ table[1] = 6 ^ 1 = 7`, and indeed `3 ^ 4 = 7`. In the second example `7 ^ 7` is 0 because equal numbers cancel.
- **Hints:**
  - **Hint 1:** The prefix XOR of the first `i` numbers includes the numbers before `left` and the numbers in the range.
  - **Hint 2:** XORing the same value twice cancels it. Which two table entries share the part before `left`?
  - **Hint 3:** Start the table with 0. Each new entry is the previous entry XOR the next number. The answer is `table[right + 1] ^ table[left]`.
- **Starter code:**

  ```js
  function xorOfRanges(numbers, questions) {
    // TODO: build a prefix XOR table, then answer with one XOR per question
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Smallest Start Value

- **Difficulty:** Basic
- **Concepts:** lowest running total, scanning with a minimum, brute force against one pass
- **Problem description:** You choose a positive whole number to start with, then add the steps one after another. The running total must never drop **below 1** at any point (the start itself must also be at least 1). Write `smallestStartValue(steps)` that returns the smallest start that works. The brute force tries starts 1, 2, 3, ... until one survives. The prefix idea says that only the lowest running total of the steps matters.
- **Input:** `steps`, an array of whole numbers (positive, negative or zero).
- **Output:** The smallest valid positive start, a whole number.
- **Constraints:** `0 <= steps.length <= 100`; every step is between `-100` and `100`.
- **Example:**

  ```text
  Input:  smallestStartValue([-3, 2, -3, 4, 2])
  Output: 5
  Input:  smallestStartValue([1, 2])
  Output: 1
  Input:  smallestStartValue([-5])
  Output: 6
  ```

- **Explanation:** For `[-3, 2, -3, 4, 2]` a start of 5 gives running totals 2, 4, 1, 5, 7, and the lowest is 1. A start of 4 would reach 0. For `[-5]` a start of 6 gives 1.
- **Hints:**
  - **Hint 1:** The steps alone have running totals too. Which of them is the lowest?
  - **Hint 2:** If the lowest step-only total is `lowest`, then `start + lowest` must be at least 1.
  - **Hint 3:** Keep `running` and `lowest` (start `lowest` at 0 so that the answer is never below 1). After the loop the answer is `1 - lowest`.
- **Starter code:**

  ```js
  function smallestStartValue(steps) {
    // TODO: brute force first, then use the lowest running total of the steps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Three Equal Parts by Sum

- **Difficulty:** Basic
- **Concepts:** target of total / 3, hitting the target twice, non-empty parts
- **Problem description:** Can a list be cut into **three** non-empty parts of neighbouring items so that all three parts have the same total? Write `canSplitIntoThree(numbers)` that returns `true` or `false`. The numbers may be negative or zero. First check the grand total: if it cannot be divided by 3 into equal parts, the answer is `false`. Otherwise each part must total `total / 3`, so the running sum must reach `total / 3` once and `2 * total / 3` later, with at least one item left over for the third part.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= numbers.length <= 100000`. A list with fewer than three items always gives `false`.
- **Example:**

  ```text
  Input:  canSplitIntoThree([1, 2, 3, 0, 3])
  Output: true
  Input:  canSplitIntoThree([1, 1, 1, 1])
  Output: false
  Input:  canSplitIntoThree([0, 0, 0])
  Output: true
  ```

- **Explanation:** `[1, 2, 3, 0, 3]` has total 9, so each part needs 3: `[1, 2]`, `[3, 0]` and `[3]`. Four ones total 4, which cannot be divided into three equal parts.
- **Hints:**
  - **Hint 1:** If the three parts each total `target`, what is the grand total?
  - **Hint 2:** The first cut happens when the running sum equals `target`, the second when it equals `2 * target`, and the second must come after the first.
  - **Hint 3:** Stop if the total is not divisible by 3. Loop only up to the second-to-last position, so a third part remains. Before the first cut is found, look for `target`; after it is found, look for `2 * target` and return `true` when seen.
- **Starter code:**

  ```js
  function canSplitIntoThree(numbers) {
    // TODO: return true when three non-empty parts can have equal totals
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Smallest Left Part Below the Right

- **Difficulty:** Basic
- **Concepts:** prefix maximum, suffix minimum, a rule between two sides
- **Problem description:** Cut a list into a non-empty left part and a non-empty right part so that **every** number on the left is less than or equal to **every** number on the right. Write `smallestLeftPart(numbers)` that returns the smallest possible length of the left part, or `-1` if no cut works. Checking the biggest number on the left and the smallest on the right for every cut costs O(n²). A running maximum from the left and a running minimum from the right give both answers for every cut in two passes.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** The smallest left length, or `-1`.
- **Constraints:** `0 <= numbers.length <= 100000`. With fewer than two numbers the answer is `-1`.
- **Example:**

  ```text
  Input:  smallestLeftPart([5, 0, 3, 8, 6])
  Output: 3
  Input:  smallestLeftPart([1, 1, 1, 0, 6, 12])
  Output: 4
  Input:  smallestLeftPart([3, 2, 1])
  Output: -1
  ```

- **Explanation:** For `[5, 0, 3, 8, 6]`, a left part of length 1 has maximum 5 but the rest contains 0. Length 2 still has maximum 5 against a 3 on the right. Length 3 has maximum 5, and the rest, `[8, 6]`, has minimum 6, so it works.
- **Hints:**
  - **Hint 1:** A cut works when `largest on the left <= smallest on the right`.
  - **Hint 2:** The largest on the left of cut `k` is the largest of the first `k` numbers. Can you store it for every `k`?
  - **Hint 3:** Build `maxBefore[i]`, the largest of `numbers[0..i]`, from the left. Build `minAfter[i]`, the smallest of `numbers[i..end]`, from the right. The first `k` from 1 with `maxBefore[k - 1] <= minAfter[k]` is the answer.
- **Starter code:**

  ```js
  function smallestLeftPart(numbers) {
    // TODO: brute force first, then a running maximum and a running minimum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Region Total Queries on a Grid

- **Difficulty:** Basic
- **Concepts:** 2D prefix table in a class, inclusion and exclusion
- **Problem description:** A map stores the number of trees in each cell of a grid. A forester asks for the total of a **rectangle** of cells, many times. Write a class `GridSummer`. The constructor receives the grid and builds a 2D prefix table, with an extra row and column of zeros at the top and left. The method `regionTotal(top, left, bottom, right)` returns the total of the cells in rows `top` to `bottom` and columns `left` to `right`, all included, with four table reads.
- **Input:** The constructor takes `grid`, a non-empty rectangle of whole numbers. `regionTotal` takes four positions.
- **Output:** A number.
- **Constraints:** At least 1 row and 1 column; at most 300 rows and 300 columns; `0 <= top <= bottom < rows` and `0 <= left <= right < columns`.
- **Example:**

  ```text
  Input:  const forest = new GridSummer([[3, 0, 1, 4], [5, 6, 3, 2], [1, 2, 0, 1]]);
          forest.regionTotal(0, 0, 2, 3)
  Output: 28
  Input:  forest.regionTotal(1, 1, 2, 2)
  Output: 11
  Input:  forest.regionTotal(2, 0, 2, 0)
  Output: 1
  ```

- **Explanation:** The whole grid adds up to 28. The block of rows 1 to 2 and columns 1 to 2 holds `6 + 3 + 2 + 0 = 11`. A single cell is a rectangle with `top = bottom` and `left = right`.
- **Hints:**
  - **Hint 1:** Let `table[r][c]` be the total of the rectangle from the top-left corner to just before row `r` and column `c`.
  - **Hint 2:** To build a cell, add the cell, the total above it and the total to its left, then subtract the overlap that was added twice.
  - **Hint 3:** `table[r + 1][c + 1] = grid[r][c] + table[r][c + 1] + table[r + 1][c] - table[r][c]`. A region is `table[bottom + 1][right + 1] - table[top][right + 1] - table[bottom + 1][left] + table[top][left]`.
- **Starter code:**

  ```js
  class GridSummer {
    constructor(grid) {
      // TODO: build the (rows + 1) x (columns + 1) prefix table in this.table
    }

    regionTotal(top, left, bottom, right) {
      // TODO: four reads from this.table
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Subarrays That Add Up to K

- **Difficulty:** Intermediate
- **Concepts:** running sum, `Map` of earlier prefix values, negative numbers
- **Problem description:** A ledger lists the net change of money on each day, and some days are negative. An auditor wants to know how many **stretches** of neighbouring days add up to exactly `k`. Write `countStretchesWithSum(changes, k)` that returns that number. A sliding window cannot be trusted here because the numbers can be negative. Write the brute force first, then use a running sum and a `Map` from each prefix value to how many times it has appeared.
- **Input:** `changes`, an array of whole numbers; `k`, a whole number (may be negative or 0).
- **Output:** The number of non-empty stretches whose items add up to `k`.
- **Constraints:** `0 <= changes.length <= 100000`; each number is between `-1000` and `1000`.
- **Example:**

  ```text
  Input:  countStretchesWithSum([3, -1, 2, 1, -3, 4], 3)
  Output: 3
  Input:  countStretchesWithSum([2, -2, 5, -5], 0)
  Output: 3
  Input:  countStretchesWithSum([], 0)
  Output: 0
  ```

- **Explanation:** In the first example the stretches are `[3]`, `[2, 1]` and `[-1, 2, 1, -3, 4]`. In the second, `[2, -2]`, `[5, -5]` and the whole list all add up to 0.
- **Hints:**
  - **Hint 1:** A stretch ending here adds up to `k` when the running sum now minus the running sum before the stretch equals `k`.
  - **Hint 2:** Which earlier running sum do you need? Ask the map how many times it appeared.
  - **Hint 3:** Start the map with `0 -> 1` (the empty prefix). For each number: add it to `runningSum`, add the map's count for `runningSum - k` to the answer, and only then increase the map's count for `runningSum`.
- **Starter code:**

  ```js
  function countStretchesWithSum(changes, k) {
    // TODO: brute force first, then a running sum and a Map
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Longest Subarray With Sum K

- **Difficulty:** Intermediate
- **Concepts:** first position of each prefix value, longest stretch, `Map`
- **Problem description:** Among all stretches of neighbouring items that add up to `k`, which is the longest? Write `longestStretchWithSum(numbers, k)` that returns its length, or `0` when no stretch adds up to `k`. To make a stretch as long as possible, it should start as early as possible, so the map must remember the **first** position where each running sum appeared and must not overwrite it later.
- **Input:** `numbers`, an array of whole numbers (possibly negative); `k`, a whole number.
- **Output:** A length, or 0.
- **Constraints:** `0 <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  longestStretchWithSum([1, -1, 5, -2, 3], 3)
  Output: 4
  Input:  longestStretchWithSum([-2, -1, 2, 1], 1)
  Output: 2
  Input:  longestStretchWithSum([1, 2], 10)
  Output: 0
  ```

- **Explanation:** In the first example `[1, -1, 5, -2]` adds up to 3 and has length 4; no longer stretch does. In the second, `[-1, 2]` adds to 1; the whole list adds to 0.
- **Hints:**
  - **Hint 1:** A stretch is the gap between two prefix values that differ by `k`. Its length is the difference of their positions.
  - **Hint 2:** A smaller earlier position gives a longer stretch. Which occurrence of a repeated prefix value do you want to remember?
  - **Hint 3:** Map `0 -> 0` (the empty prefix is at position 0). Let `count` be how many numbers have been processed. After each number, look up `runningSum - k`; if found, the length is `count - storedPosition`. Store `runningSum` only when it is not already in the map.
- **Starter code:**

  ```js
  function longestStretchWithSum(numbers, k) {
    // TODO: brute force first, then a Map from running sum to its first position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Shortest Subarray With Sum K

- **Difficulty:** Intermediate
- **Concepts:** latest position of each prefix value, shortest stretch, look up before store
- **Problem description:** Now find the **shortest** stretch of neighbouring items that adds up to `k`, or return `0` if there is none. The numbers may be negative, so a sliding window does not apply. Mirror Problem 32: for a short stretch you want the **latest** earlier position of the needed prefix value, so the map is overwritten each time a value repeats. Look up before you store.
- **Input:** `numbers`, an array of whole numbers (possibly negative); `k`, a whole number.
- **Output:** The length of the shortest stretch, or 0.
- **Constraints:** `0 <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  shortestStretchWithSum([4, -3, 2, 1], 3)
  Output: 2
  Input:  shortestStretchWithSum([5], 5)
  Output: 1
  Input:  shortestStretchWithSum([1, 2], 9)
  Output: 0
  ```

- **Explanation:** In `[4, -3, 2, 1]`, the stretch `[4, -3, 2]` adds up to 3 (length 3) and so does `[2, 1]` (length 2). The shortest has length 2.
- **Hints:**
  - **Hint 1:** For each end, you want the closest earlier start that works.
  - **Hint 2:** The closest earlier prefix with a given value is the one stored most recently.
  - **Hint 3:** Map `0 -> 0`. Let `count` be how many numbers have been processed. After each number, if `runningSum - k` is in the map the length is `count - storedPosition`; keep the smallest. Then store `runningSum -> count`, replacing any older entry.
- **Starter code:**

  ```js
  function shortestStretchWithSum(numbers, k) {
    // TODO: brute force first, then a Map from running sum to its latest position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Subarrays Divisible by K

- **Difficulty:** Intermediate
- **Concepts:** equal remainders of prefix sums, negative remainders, counting pairs
- **Problem description:** Count the non-empty stretches whose total is divisible by `k` (the remainder after dividing by `k` is 0). Two prefix sums with the **same remainder** bound a stretch whose total is divisible by `k`, because the remainders cancel. Write `countStretchesDivisibleBy(numbers, k)`. Remember that in JavaScript `%` can return a negative number, so normalise each remainder with `((value % k) + k) % k` before using it as a key.
- **Input:** `numbers`, an array of whole numbers (possibly negative); `k`, a whole number with `k >= 1`.
- **Output:** The number of stretches.
- **Constraints:** `0 <= numbers.length <= 100000`; each number is between `-10000` and `10000`.
- **Example:**

  ```text
  Input:  countStretchesDivisibleBy([4, 5, 0, -2, -3, 1], 5)
  Output: 7
  Input:  countStretchesDivisibleBy([5], 9)
  Output: 0
  Input:  countStretchesDivisibleBy([-1, 2, 9], 2)
  Output: 2
  ```

- **Explanation:** In the first example the prefix remainders after each number are `4, 4, 4, 2, 4, 0`. Counting pairs of equal remainders (the empty prefix has remainder 0) gives seven stretches. In the third, `[2]` and `[-1, 2, 9]` (total 10) qualify.
- **Hints:**
  - **Hint 1:** If two prefix sums leave the same remainder, what is the remainder of their difference?
  - **Hint 2:** Count how many earlier prefixes had the same remainder as the current one. Seed the map with remainder 0.
  - **Hint 3:** Map `0 -> 1`. For each number add it to `runningSum`, compute `remainder = ((runningSum % k) + k) % k`, add the map's count for that remainder to the answer, then increase the count.
- **Starter code:**

  ```js
  function countStretchesDivisibleBy(numbers, k) {
    // TODO: brute force first, then count equal remainders of running sums
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Longest Balanced Binary Stretch

- **Difficulty:** Intermediate
- **Concepts:** mapping 0 to -1, balanced means sum 0, first position of a prefix value
- **Problem description:** A stretch of a list of `0`s and `1`s is **balanced** when it has as many zeros as ones. Write `longestBalancedStretch(bits)` that returns the length of the longest balanced stretch, or `0` if there is none. Replace every `0` by `-1` in your head: a balanced stretch then adds up to 0, which means two equal running sums, and the longest one starts at the **first** position where that running sum appeared.
- **Input:** `bits`, an array containing only `0` and `1`.
- **Output:** A length (always even), or 0.
- **Constraints:** `0 <= bits.length <= 100000`.
- **Example:**

  ```text
  Input:  longestBalancedStretch([0, 0, 1, 0, 0, 0, 1, 1])
  Output: 6
  Input:  longestBalancedStretch([0, 1, 0])
  Output: 2
  Input:  longestBalancedStretch([1, 1, 1])
  Output: 0
  ```

- **Explanation:** In the first example the positions 2 to 7 hold `1, 0, 0, 0, 1, 1`: three ones and three zeros. The whole list has 5 zeros and 3 ones, so it is not balanced.
- **Hints:**
  - **Hint 1:** Make the problem about sums: a one counts `+1` and a zero counts `-1`.
  - **Hint 2:** Two equal running sums mean the items between them add up to 0, so they are balanced.
  - **Hint 3:** Map `0 -> 0` (running sum to first position). Let `count` be how many items have been processed. For each item update `runningSum`. If it is in the map, the length is `count - storedPosition`, and the best length is kept; otherwise store it with the current `count`.
- **Starter code:**

  ```js
  function longestBalancedStretch(bits) {
    // TODO: brute force first, then +1 / -1 values and a Map of first positions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Matrix Block Sum

- **Difficulty:** Intermediate
- **Concepts:** 2D prefix table, clamping the corners to the grid, four reads per cell
- **Problem description:** A photo editor wants, for every cell of a grid of brightness numbers, the total of the **block** around it: all cells that are at most `radius` rows and at most `radius` columns away, cut off at the edges of the grid. Write `blockSums(grid, radius)` that returns a new grid of the same size holding those totals. Adding each block cell by cell costs about `rows * columns * radius²` steps. Build a 2D prefix table once instead, and for each cell read four entries, **clamping** the block's corners so they never leave the grid.
- **Input:** `grid`, a rectangle of whole numbers (it may be empty, `[]`); `radius`, a whole number with `radius >= 0`.
- **Output:** A new grid of the same shape. The input is not changed.
- **Constraints:** `0 <= rows, columns <= 300`; `0 <= radius <= 300`.
- **Example:**

  ```text
  Input:  blockSums([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1)
  Output: [[12, 21, 16], [27, 45, 33], [24, 39, 28]]
  Input:  blockSums([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0)
  Output: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
  Input:  blockSums([], 3)
  Output: []
  ```

- **Explanation:** The top-left cell's block covers rows 0 to 1 and columns 0 to 1: `1 + 2 + 4 + 5 = 12`. The centre cell's block is the whole grid, 45. With radius 0 each block is the cell itself.
- **Hints:**
  - **Hint 1:** For the cell at `(row, column)`, which rows and which columns does its block cover, and where does the grid stop?
  - **Hint 2:** Clamp each bound: the top is `row - radius` but never below 0, the bottom is `row + radius` but never beyond the last row. Do the same for columns. Then it is a region total like Problem 30.
  - **Hint 3:** Build the table once. For every cell compute `top`, `bottom`, `left`, `right` with `max(0, ...)` and `min(last, ...)`, then read `table[bottom + 1][right + 1] - table[top][right + 1] - table[bottom + 1][left] + table[top][left]`.
- **Starter code:**

  ```js
  function blockSums(grid, radius) {
    // TODO: brute force first, then a 2D prefix table with clamped corners
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Can the Shuttle Carry Everyone

- **Difficulty:** Intermediate
- **Concepts:** difference array with an end that is not included, peak against a limit
- **Problem description:** A shuttle drives along a road with stops numbered from 0. A booking `[passengers, from, to]` means that many people get on at stop `from` and get off at stop `to`. They are on board at the stops `from` up to `to - 1`, but **not** at stop `to`. Write `canCarryAll(trips, capacity)` that returns `true` when the number of people on board never goes above `capacity`. Counting every stop for every booking is slow when bookings are many. Write `+passengers` where they get on and `-passengers` where they get off in a difference array, then keep a running total.
- **Input:** `trips`, an array of `[passengers, from, to]` triples; `capacity`, a whole number.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= trips.length <= 100000`; `1 <= passengers`; `0 <= from < to <= 1000`.
- **Example:**

  ```text
  Input:  canCarryAll([[2, 1, 5], [3, 3, 7]], 4)
  Output: false
  Input:  canCarryAll([[2, 1, 5], [3, 5, 7]], 3)
  Output: true
  Input:  canCarryAll([], 0)
  Output: true
  ```

- **Explanation:** In the first example both groups are on board at stops 3 and 4, which makes `2 + 3 = 5` people, more than 4. In the second example the first group is off at stop 5, the stop where the second group gets on, so never more than 3 are on board.
- **Hints:**
  - **Hint 1:** In Problem 24 the leaving hour was still included. Here the end is excluded. Where does the "minus" note go now?
  - **Hint 2:** The "minus" goes at `to` itself, not at `to + 1`. Find the largest `to` to know how long the difference array must be.
  - **Hint 3:** Make `change` with `largestTo + 1` zeros. For each trip do `change[from] += passengers` and `change[to] -= passengers`. Walk the stops keeping `onBoard += change[stop]`, and return `false` as soon as `onBoard > capacity`.
- **Starter code:**

  ```js
  function canCarryAll(trips, capacity) {
    // TODO: brute force first, then a difference array with the minus note at `to`
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Items That Fit Each Budget

- **Difficulty:** Intermediate
- **Concepts:** sorted copy, prefix totals of sorted data, binary search on a table that never decreases
- **Problem description:** A shop sells items at the given `prices`. Each customer has a budget and buys as many items as possible by choosing the cheapest ones first. Write `itemsWithinBudgets(prices, budgets)` that returns, for each budget, how many items that customer can buy. Walking through the cheapest prices for every customer costs `prices * customers`. Instead, sort a **copy** of the prices once and build a prefix table of it. Because every price is positive the table only goes up, so you can binary search it for the largest count whose total fits the budget.
- **Input:** `prices`, an array of positive whole numbers; `budgets`, an array of whole numbers that are at least 0.
- **Output:** An array with one count per budget, in the same order.
- **Constraints:** `0 <= prices.length <= 100000`; `0 <= budgets.length <= 100000`; each price is between 1 and 10000. Do not change `prices`.
- **Example:**

  ```text
  Input:  itemsWithinBudgets([5, 2, 8, 1], [3, 8, 100, 0])
  Output: [2, 3, 4, 0]
  Input:  itemsWithinBudgets([], [5])
  Output: [0]
  Input:  itemsWithinBudgets([4, 4], [7, 8])
  Output: [1, 2]
  ```

- **Explanation:** The sorted prices are `1, 2, 5, 8` and the prefix totals are `0, 1, 3, 8, 16`. A budget of 3 affords two items (total 3), 8 affords three (total 8), 100 affords all four, and 0 affords none.
- **Hints:**
  - **Hint 1:** The cheapest `c` items cost the first `c` sorted prices added up. What does the prefix table hold?
  - **Hint 2:** The table never decreases, so the largest `c` with `prefix[c] <= budget` can be found by halving the search range.
  - **Hint 3:** Sort a copy with a comparator, then build `prefix`. For each budget set `low = 0`, `high = n`. While `low < high`, take `middle = floor((low + high + 1) / 2)`; if `prefix[middle] <= budget` move `low` up to `middle`, otherwise set `high = middle - 1`. The answer is `low`.
- **Starter code:**

  ```js
  function itemsWithinBudgets(prices, budgets) {
    // TODO: brute force first, then sort a copy, build the table and binary search it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Find an Obstacle-Free Square

- **Difficulty:** Intermediate
- **Concepts:** 2D prefix counts, a total of 0 means free, trying every top-left corner
- **Problem description:** A camping field is a grid where `0` is open ground and `1` is a rock. Write `findFreeSquare(grid, side)` that finds the **first** square patch of `side` by `side` cells that holds no rock, trying top-left corners from the top row downwards and from left to right within a row. Return `[row, column]` of that corner, or `null` when no patch is free (also when the square does not fit in the grid). Looking at every cell of every patch costs `side²` per patch. Build a 2D prefix table of the grid once; since rocks count as 1, a patch is free when its total is 0, which takes four reads.
- **Input:** `grid`, a rectangle of `0` and `1` (it may be empty, `[]`); `side`, a whole number with `side >= 1`.
- **Output:** `[row, column]` or `null`.
- **Constraints:** `0 <= rows, columns <= 300`.
- **Example:**

  ```text
  Input:  findFreeSquare([[0, 1, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]], 2)
  Output: [0, 2]
  Input:  findFreeSquare([[0, 1, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]], 3)
  Output: null
  Input:  findFreeSquare([[1]], 1)
  Output: null
  ```

- **Explanation:** In the first example the patch at column 0 and the patch at column 1 both contain the rock at row 0, column 1, but the patch at column 2 covers four open cells. With side 3 the only patches start at columns 0 and 1, and both include that same rock.
- **Hints:**
  - **Hint 1:** A rock counts as 1 and open ground as 0, so a patch with total 0 has no rocks.
  - **Hint 2:** Build the same table as in Problem 30. A patch with top-left `(top, left)` ends at row `top + side - 1`, so its table reads use `top + side` and `left + side`.
  - **Hint 3:** Build the table. For `top` from 0 while `top + side <= rows`, and `left` from 0 while `left + side <= columns`, compute `table[top + side][left + side] - table[top][left + side] - table[top + side][left] + table[top][left]`. Return `[top, left]` on the first 0, and `null` if none is found.
- **Starter code:**

  ```js
  function findFreeSquare(grid, side) {
    // TODO: brute force first, then count rocks with a 2D prefix table
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Product of the Last K Numbers

- **Difficulty:** Intermediate
- **Concepts:** prefix products, division, a zero restarts the table, streaming input in a class
- **Problem description:** Numbers arrive one at a time, and at any moment someone asks for the product of the last `k` numbers. Write a class `LastKProduct` with `add(number)` and `productOfLast(k)`. Multiplying `k` numbers for every question is slow when questions are many, so keep a table of prefix products that starts with `1` and divide, as in Problem 17. A `0` breaks the table, because you cannot divide by 0, but a zero also makes every product that includes it equal to 0. So when a zero arrives, **start the table over**, and answer 0 for any question that reaches back past it.
- **Input:** `add` takes a whole number from 0 to 100. `productOfLast` takes `k` with `1 <= k <=` the count of numbers added so far.
- **Output:** `add` returns nothing. `productOfLast` returns the product.
- **Constraints:** At most 40000 calls. The product of any stretch of consecutive numbers stays below `2 ** 31`.
- **Example:**

  ```text
  Input:  const stream = new LastKProduct();
          stream.add(3); stream.add(0); stream.add(2); stream.add(5); stream.add(4);
          stream.productOfLast(2)
  Output: 20
  Input:  stream.productOfLast(3)
  Output: 40
  Input:  stream.productOfLast(4)
  Output: 0
  ```

- **Explanation:** The last two numbers are `5` and `4`, product 20. The last three are `2, 5, 4`, product 40. The last four include the `0`, so the product is 0.
- **Hints:**
  - **Hint 1:** Keep prefix products, as in Problem 16, and answer a question with one division.
  - **Hint 2:** When a zero is added, throw the old table away and start a new one holding only `1`. If a question asks for more numbers than the new table holds, it reaches back past a zero.
  - **Hint 3:** Keep `products = [1]`. On `add(0)`, set `products = [1]`; otherwise push `last entry * number`. For `productOfLast(k)`: if `k >= products.length` return 0, else return `last entry / products[products.length - 1 - k]`.
- **Starter code:**

  ```js
  class LastKProduct {
    constructor() {
      // TODO: set up the table of prefix products
    }

    add(number) {
      // TODO: extend the table, or start it over on a zero
    }

    productOfLast(k) {
      // TODO: one division, or 0 when a zero is within the last k numbers
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Longest Winning Stretch

- **Difficulty:** Medium
- **Concepts:** `+1` / `-1` balance, "strictly more" instead of "equal", first position of `balance - 1`
- **Problem description:** A team's results are a string of `W` (win) and `L` (loss) characters, one per game. A stretch of consecutive games is **winning** when it has strictly more wins than losses. Write `longestWinningStretch(results)` that returns the length of the longest winning stretch, or `0` if there is none. Count a win as `+1` and a loss as `-1`, so a stretch is winning when its total is above 0. Problem 35 needed an *equal* earlier balance; "above 0" does not name one value to look up. Use two facts: if the current balance is above 0, the whole list so far is winning; otherwise, look for the earliest earlier prefix with balance exactly `balance - 1`.
- **Input:** `results`, a string made only of `W` and `L` (it may be empty).
- **Output:** A length, or 0.
- **Constraints:** `0 <= results.length <= 100000`.
- **Example:**

  ```text
  Input:  longestWinningStretch("LWLWWLLW")
  Output: 7
  Input:  longestWinningStretch("LLL")
  Output: 0
  Input:  longestWinningStretch("")
  Output: 0
  ```

- **Explanation:** In the first example the games at positions 1 to 7 are `W L W W L L W`: four wins and three losses. The whole string has four wins and four losses, which is a tie, not a win.
- **Hints:**
  - **Hint 1:** After each game, keep the balance of wins minus losses so far. When is the stretch from the very start winning?
  - **Hint 2:** The balance moves by exactly 1 each game. So to go from an earlier balance up to a higher one, it must pass through `balance - 1` first. The earliest start giving a total of at least 1 is therefore where `balance - 1` first appeared.
  - **Hint 3:** Keep a map from balance to the first count of games at which it appeared. For each game, update the balance and `count`. If `balance > 0`, the best length is `count`. Otherwise, store the balance if it is new, and if `balance - 1` is in the map, the length is `count - storedCount`.
- **Starter code:**

  ```js
  function longestWinningStretch(results) {
    // TODO: brute force first, then a balance and a Map of first positions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Smallest Removal to Fix the Remainder

- **Difficulty:** Medium
- **Concepts:** remainder of the total, needed remainder of a prefix, latest position, not removing everything
- **Problem description:** Crates with given weights stand in a row, and a truck only accepts a load whose total weight is a multiple of `p`. You may remove **one stretch** of consecutive crates, but not all of them, so that the weight left is a multiple of `p`. Write `shortestRemovalForDivisibility(numbers, p)` that returns the length of the shortest stretch to remove, `0` if the total already works, or `-1` if no stretch works. Let `target` be the remainder of the whole total divided by `p`. You need a stretch whose own remainder is `target`, so look for an earlier prefix whose remainder equals the current prefix remainder minus `target`.
- **Input:** `numbers`, an array of positive whole numbers; `p`, a whole number with `p >= 1`.
- **Output:** A length, or `-1`.
- **Constraints:** `0 <= numbers.length <= 100000`; each number is between 1 and `1000000000`; `1 <= p <= 1000000000`.
- **Example:**

  ```text
  Input:  shortestRemovalForDivisibility([3, 1, 4, 2], 6)
  Output: 1
  Input:  shortestRemovalForDivisibility([6, 3, 5, 2], 9)
  Output: 2
  Input:  shortestRemovalForDivisibility([1, 2, 3], 7)
  Output: -1
  ```

- **Explanation:** In the first example the total is 10, remainder 4 when divided by 6. Removing the single crate `4` leaves 6. In the third, the total 6 would need the whole list removed, which is not allowed.
- **Hints:**
  - **Hint 1:** Removing a stretch leaves a multiple of `p` exactly when the stretch's total has the same remainder as the whole list.
  - **Hint 2:** For a prefix with remainder `rem`, the start you want has remainder `(rem - target + p) % p`. The closest such start gives the shortest stretch, so store the **latest** position of each remainder.
  - **Hint 3:** If `target` is 0 return 0. Map `0 -> 0`. For each number update the running sum, compute `rem` and `needed`; if `needed` is in the map, the length is `count - storedPosition`, kept if it is shorter and less than the whole list. Then store `rem -> count`.
- **Starter code:**

  ```js
  function shortestRemovalForDivisibility(numbers, p) {
    // TODO: brute force first, then a Map from remainder to latest position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Fair Array After Removing One

- **Difficulty:** Medium
- **Concepts:** prefix sums split by position parity, positions shifting after a removal
- **Problem description:** A row of scores is **fair** when the total of the scores at even positions (0, 2, 4, ...) equals the total at odd positions (1, 3, 5, ...). You must remove exactly one score. Every score after it slides one place to the left, so its position changes from even to odd or the other way round. Write `countFairRemovals(numbers)` that returns how many choices of the removed score leave a fair row. Rebuilding the row for each choice costs `n²`. Instead keep two prefix tables, one adding only the even positions and one adding only the odd positions, and decide each choice with a few reads.
- **Input:** `numbers`, an array of whole numbers (it may be empty).
- **Output:** The number of removal positions that leave a fair row.
- **Constraints:** `0 <= numbers.length <= 100000`; each number is between 0 and 10000.
- **Example:**

  ```text
  Input:  countFairRemovals([2, 1, 6, 4])
  Output: 1
  Input:  countFairRemovals([1, 1, 1])
  Output: 3
  Input:  countFairRemovals([1, 2, 3])
  Output: 0
  ```

- **Explanation:** In the first example, removing the `1` leaves `[2, 6, 4]`: the even positions hold `2 + 4 = 6` and the odd position holds `6`. Removing any other score leaves unequal totals. A row with one score is fair after removal: the empty row has totals 0 and 0.
- **Hints:**
  - **Hint 1:** Before the removed position nothing moves. After it, every score swaps its role (even becomes odd).
  - **Hint 2:** The new even total is the even total before the removed position plus the odd total **after** it. The new odd total is the odd total before plus the even total after.
  - **Hint 3:** Build `evenBefore` and `oddBefore` with the leading zero. For each `index`, the totals after it are `evenBefore[n] - evenBefore[index + 1]` and `oddBefore[n] - oddBefore[index + 1]`. Count the indexes where `evenBefore[index] + oddAfter` equals `oddBefore[index] + evenAfter`.
- **Starter code:**

  ```js
  function countFairRemovals(numbers) {
    // TODO: brute force first, then two prefix tables split by position parity
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Best Stretch With a Minimum Length

- **Difficulty:** Medium
- **Concepts:** prefix table plus a running minimum, a lower bound on length, negative answers
- **Problem description:** A shop records its profit or loss for each day. A report must cover **at least** `minLength` consecutive days. Write `bestStretchAtLeast(numbers, minLength)` that returns the largest total of such a stretch. Because the numbers may be negative, the best total can be below 0. Trying every start and end costs `n²`. Use a prefix table: the total of a stretch ending at `end` is `prefix[end] - prefix[start]`, and the start you want is the one with the smallest prefix value among the starts that leave at least `minLength` days. That set of allowed starts grows by one each step, so a running minimum is enough.
- **Input:** `numbers`, a non-empty array of whole numbers; `minLength`, a whole number with `1 <= minLength <= numbers.length`.
- **Output:** The largest total.
- **Constraints:** `1 <= numbers.length <= 100000`; each number is between -10000 and 10000.
- **Example:**

  ```text
  Input:  bestStretchAtLeast([-4, 5, -1, 2, -6, 3], 2)
  Output: 6
  Input:  bestStretchAtLeast([-4, 5, -1, 2, -6, 3], 4)
  Output: 3
  Input:  bestStretchAtLeast([-3, -1, -2], 2)
  Output: -3
  ```

- **Explanation:** In the first example `[5, -1, 2]` adds up to 6. With at least 4 days the best is `[5, -1, 2, -6, 3]` with total 3. In the third example every stretch of two or more days is negative; the best is `[-1, -2]`.
- **Hints:**
  - **Hint 1:** Build the prefix table with the leading zero. A stretch from `start` to `end - 1` has the total `prefix[end] - prefix[start]`.
  - **Hint 2:** For a fixed `end`, only starts with `start <= end - minLength` are allowed. As `end` grows by one, exactly one new start becomes allowed.
  - **Hint 3:** Start with `lowest = Infinity` and `best = -Infinity`. For `end` from `minLength` up to `n`: set `lowest` to the smaller of `lowest` and `prefix[end - minLength]`, then set `best` to the larger of `best` and `prefix[end] - lowest`.
- **Starter code:**

  ```js
  function bestStretchAtLeast(numbers, minLength) {
    // TODO: brute force first, then a prefix table and a running minimum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Increment Submatrices

- **Difficulty:** Medium
- **Concepts:** 2D difference array, four notes per rectangle, 2D prefix sum to rebuild
- **Problem description:** A pixel grid with `rows` rows and `columns` columns starts with every cell at 0. Each operation `[top, left, bottom, right, amount]` adds `amount` to every cell of the rectangle from row `top` to row `bottom` and from column `left` to column `right`, all four edges included. Write `incrementRectangles(rows, columns, operations)` that returns the final grid. Looping over every cell costs the rectangle's area per operation. In a 2D difference array write four notes per rectangle: `+amount` at `(top, left)`, `-amount` at `(top, right + 1)`, `-amount` at `(bottom + 1, left)` and `+amount` at `(bottom + 1, right + 1)`. Then a 2D prefix sum of the notes rebuilds the grid.
- **Input:** `rows`, `columns`, whole numbers; `operations`, an array of five-number arrays.
- **Output:** A grid (array of rows) of whole numbers.
- **Constraints:** `0 <= rows, columns <= 300`; `0 <= operations.length <= 100000`; every operation has `0 <= top <= bottom < rows` and `0 <= left <= right < columns`; `amount` may be negative.
- **Example:**

  ```text
  Input:  incrementRectangles(3, 3, [[1, 1, 2, 2, 1], [0, 0, 1, 1, 1]])
  Output: [[1, 1, 0], [1, 2, 1], [0, 1, 1]]
  Input:  incrementRectangles(2, 3, [[0, 0, 1, 1, 5], [1, 1, 1, 2, -2]])
  Output: [[5, 5, 0], [5, 3, -2]]
  Input:  incrementRectangles(2, 2, [])
  Output: [[0, 0], [0, 0]]
  ```

- **Explanation:** In the first example the middle cell `(1, 1)` lies in both rectangles, so it gets `1 + 1 = 2`. In the second, the cell `(1, 1)` gets `5 - 2 = 3`.
- **Hints:**
  - **Hint 1:** In one dimension the notes were "start here" and "stop after here". A rectangle needs both in two directions.
  - **Hint 2:** The two minus notes stop the effect on the columns after `right` and on the rows after `bottom`. The corner `(bottom + 1, right + 1)` gets stopped twice, so a plus note there puts one back. Allow one extra row and column for the notes.
  - **Hint 3:** Make `notes` with `rows + 1` rows and `columns + 1` columns of zeros and add the four notes per operation. Rebuild with `value[r][c] = notes[r][c] + value[r - 1][c] + value[r][c - 1] - value[r - 1][c - 1]`, treating reads outside the grid as 0 (a padded table like Problem 30 does this for you).
- **Starter code:**

  ```js
  function incrementRectangles(rows, columns, operations) {
    // TODO: brute force first, then a 2D difference array rebuilt with a 2D prefix sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Stretch of Two or More Divisible by K

- **Difficulty:** Medium
- **Concepts:** equal prefix remainders, first position, a minimum length rule, not overwriting a stored position
- **Problem description:** Write `hasLongStretchDivisibleBy(numbers, k)` that returns `true` when some stretch of **at least two** consecutive numbers has a total that is a multiple of `k`. Zero counts as a multiple of every `k`, so two zeros in a row always qualify. Like Problem 34, two prefix sums with equal remainders bound a stretch whose total is a multiple of `k`. This time you only need to know that one exists, and the stretch must have at least two numbers. Keep the **first** position at which each remainder appeared, and never replace it: an older position is the one most likely to be far enough away.
- **Input:** `numbers`, an array of non-negative whole numbers; `k`, a whole number with `k >= 1`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= numbers.length <= 100000`; each number is between 0 and `1000000000`.
- **Example:**

  ```text
  Input:  hasLongStretchDivisibleBy([23, 2, 4, 6, 7], 6)
  Output: true
  Input:  hasLongStretchDivisibleBy([23, 2, 6, 4, 7], 13)
  Output: false
  Input:  hasLongStretchDivisibleBy([0], 1)
  Output: false
  ```

- **Explanation:** In the first example `[2, 4]` adds up to 6. In the second, the prefix remainders after dividing by 13 are `0, 10, 12, 5, 9, 3`, all different, so no stretch works. In the third, the only stretch has one number, which is too short even though 0 is a multiple of 1.
- **Hints:**
  - **Hint 1:** Two prefixes with the same remainder bound a stretch that is a multiple of `k`. How far apart must their counts be for the stretch to hold two numbers?
  - **Hint 2:** A prefix at count `a` and one at count `b` bound the stretch of `b - a` numbers. You need `b - a >= 2`.
  - **Hint 3:** Map `0 -> 0`. For each number update the running sum, compute its remainder and `count`. If the remainder is in the map and `count - storedPosition >= 2`, return `true`. If it is not in the map, store it with `count`. Never replace a stored position.
- **Starter code:**

  ```js
  function hasLongStretchDivisibleBy(numbers, k) {
    // TODO: brute force first, then a Map from remainder to first position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Updates First, Questions After

- **Difficulty:** Medium
- **Concepts:** difference array feeding a prefix table, building one structure from another
- **Problem description:** A row of `length` counters starts at 0. First, many updates arrive: `[left, right, amount]` adds `amount` to every counter from `left` to `right`, both included. Afterwards, many questions arrive: `[left, right]` asks for the **total** of the counters in that range. Write `totalsAfterUpdates(length, updates, questions)` that returns one answer per question. Applying every update by a loop and adding every range by a loop costs a lot. Chain two ideas instead: a difference array applies all updates, a running sum turns it into the final counters, and a prefix table of those counters answers every question with a subtraction.
- **Input:** `length`, a whole number; `updates`, an array of `[left, right, amount]` triples; `questions`, an array of `[left, right]` pairs.
- **Output:** An array of totals, one per question.
- **Constraints:** `1 <= length <= 100000`; up to 100000 updates and 100000 questions; all positions are between 0 and `length - 1` with `left <= right`; amounts may be negative.
- **Example:**

  ```text
  Input:  totalsAfterUpdates(5, [[0, 2, 3], [1, 4, -1]], [[0, 4], [1, 2], [3, 3]])
  Output: [5, 4, -1]
  Input:  totalsAfterUpdates(3, [], [[0, 2]])
  Output: [0]
  Input:  totalsAfterUpdates(1, [[0, 0, 4]], [[0, 0], [0, 0]])
  Output: [4, 4]
  ```

- **Explanation:** In the first example the counters end as `[3, 2, 2, -1, -1]`. The whole row adds up to 5, positions 1 to 2 add up to 4, and position 3 holds `-1`.
- **Hints:**
  - **Hint 1:** Do the work in two stages. Stage one answers "what is each counter now?". Stage two answers "what is each range's total?".
  - **Hint 2:** Stage one is a difference array with a spare slot at the end. Stage two is the prefix table of the counters you get from it.
  - **Hint 3:** `notes[left] += amount` and `notes[right + 1] -= amount` for each update. Walk the positions with a running value `value += notes[position]` and push `prefix[position] + value` into `prefix`. Each answer is `prefix[right + 1] - prefix[left]`.
- **Starter code:**

  ```js
  function totalsAfterUpdates(length, updates, questions) {
    // TODO: brute force first, then a difference array, a running sum and a prefix table
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Two Non-Overlapping Best Stretches

- **Difficulty:** Medium
- **Concepts:** prefix table for fixed-length totals, best-so-far from the left, trying both orders
- **Problem description:** A farm records the harvest of each field in a row. Choose **one stretch of exactly `firstLength` fields** and **one stretch of exactly `secondLength` fields** that do not share any field, in either order (the first-length stretch may come before or after the other). Write `bestTwoStretches(numbers, firstLength, secondLength)` that returns the largest total of the two stretches together. Trying every pair of starts costs about `n²` pairs. Instead, build a prefix table. Walk the position where the **later** stretch starts, and keep the best total of the earlier stretch that fits before it. Do this once for each order.
- **Input:** `numbers`, an array of whole numbers; `firstLength` and `secondLength`, whole numbers of at least 1.
- **Output:** The largest combined total.
- **Constraints:** `2 <= numbers.length <= 100000`; `firstLength + secondLength <= numbers.length`; each number is between -1000 and 1000.
- **Example:**

  ```text
  Input:  bestTwoStretches([0, 6, 5, 2, 2, 5, 1, 9, 4], 1, 2)
  Output: 20
  Input:  bestTwoStretches([4, 5], 1, 1)
  Output: 9
  Input:  bestTwoStretches([-1, -2, -3], 1, 2)
  Output: -6
  ```

- **Explanation:** In the first example the single field `9` together with the pair `[6, 5]` gives `9 + 11 = 20`; the two stretches do not touch. In the third, the lengths use up the whole row, so the total is `-1 - 2 - 3`.
- **Hints:**
  - **Hint 1:** Pick an order first, say "the first-length stretch comes before the second-length one". The other order is the same problem with the lengths swapped.
  - **Hint 2:** For each start of the later stretch, the earlier stretch must end at or before it. As the later start moves right by one, one more start for the earlier stretch becomes allowed.
  - **Hint 3:** With `prefix`, for `laterStart` from `earlierLength` while `laterStart + laterLength <= n`: update `bestEarlier` with the stretch that starts at `laterStart - earlierLength`, add the later stretch's total, and keep the best. Return the larger of the two orders.
- **Starter code:**

  ```js
  function bestTwoStretches(numbers, firstLength, secondLength) {
    // TODO: brute force first, then a prefix table and a best-so-far for the earlier stretch
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Good Splits of a String

- **Difficulty:** Medium
- **Concepts:** prefix counts from the left and suffix counts from the right, distinct letters
- **Problem description:** Cutting a string between two characters gives a left part and a right part. The cut is **good** when both parts contain the same number of *different* letters. Write `countGoodSplits(text)` that returns the number of good cuts. There are `n - 1` cuts, and building the sets of letters of both parts for each cut costs `n²`. A count of different letters cannot be subtracted like a total, so use two tables instead: `leftDistinct[i]` is the number of different letters among the first `i` characters, and `rightDistinct[i]` is the number among the characters from position `i` to the end. Fill the first from the left and the second from the right, each with a `Set`.
- **Input:** `text`, a string of lowercase letters (it may be empty).
- **Output:** The number of good cuts.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  countGoodSplits("aacaba")
  Output: 2
  Input:  countGoodSplits("abcd")
  Output: 1
  Input:  countGoodSplits("a")
  Output: 0
  ```

- **Explanation:** In `"aacaba"`, the cut `aac | aba` has 2 different letters on each side, and `aaca | ba` also has 2 on each side. The other three cuts are unbalanced. In `"abcd"` only `ab | cd` works. A string of one character has no cut.
- **Hints:**
  - **Hint 1:** For each cut you need two numbers: different letters on the left and on the right. Can you get all the left numbers in one pass?
  - **Hint 2:** Add each character to a `Set` as you go from the left and write down the set's size after each step. Do the same from the right end.
  - **Hint 3:** `leftDistinct[0] = 0`; for each position add the character to a set and push the set's size. Fill `rightDistinct` backwards with a fresh set, where `rightDistinct[i]` counts the characters from `i` to the end. For `cut` from 1 to `n - 1`, count the cuts where the two tables agree.
- **Starter code:**

  ```js
  function countGoodSplits(text) {
    // TODO: brute force first, then distinct counts from the left and from the right
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Count Submatrices With Target Total

- **Difficulty:** Medium
- **Concepts:** 2D prefix table, fixing a pair of rows, the running-sum map in one dimension
- **Problem description:** Write `countRectanglesWithTotal(grid, target)` that counts the rectangles of cells (at least one cell, any size and place) whose total equals `target`. Cells may be negative. Looking at every rectangle with four nested loops over its corners costs `rows² * columns²` even when each total takes four table reads. Do better by fixing the **top and bottom rows**. For that pair, the total of the rectangle from the top to the bottom row and from column 0 to column `c` is a one-dimensional prefix sum over the columns. Now the question is the same as Problem 31: count the column stretches whose total is `target`, using a map of the earlier running sums.
- **Input:** `grid`, a rectangle of whole numbers (it may be empty, `[]`); `target`, a whole number.
- **Output:** The number of rectangles.
- **Constraints:** `0 <= rows, columns <= 100`; cells are between -1000 and 1000.
- **Example:**

  ```text
  Input:  countRectanglesWithTotal([[0, 1, 0], [1, 1, 1], [0, 1, 0]], 0)
  Output: 4
  Input:  countRectanglesWithTotal([[1, -1], [-1, 1]], 0)
  Output: 5
  Input:  countRectanglesWithTotal([[904]], 0)
  Output: 0
  ```

- **Explanation:** In the first example the four rectangles are the four corner cells holding `0`. In the second, the five rectangles are the top row, the left column, the right column, the bottom row and the whole grid.
- **Hints:**
  - **Hint 1:** Build the 2D table as in Problem 30. A rectangle is described by its top row, bottom row, left column and right column.
  - **Hint 2:** For a fixed top and bottom, the value `table[bottom + 1][c + 1] - table[top][c + 1]` is a running sum across the columns. Two running sums that differ by `target` bound a rectangle you want.
  - **Hint 3:** For each `top` and each `bottom >= top`, set `seen = {0: 1}`. For each column `c`, compute `running`, add `seen.get(running - target) || 0` to the answer, then increase the count for `running`. Look up before storing.
- **Starter code:**

  ```js
  function countRectanglesWithTotal(grid, target) {
    // TODO: brute force over all corners with a 2D table first, then a Map per pair of rows
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can build a prefix table with the leading zero and answer an inclusive range with one subtraction.
- [ ] I can convert between inclusive and half-open ranges without an off-by-one error.
- [ ] I can find a pivot with a total and a running left sum.
- [ ] I can count subarrays with a given sum using a running sum and a `Map`, and explain the seed and the order of lookup and store.
- [ ] I can explain why a sliding window fails for sums when numbers can be negative.
- [ ] I can turn a balanced-subarray question into `+1` / `-1` values.
- [ ] I can apply range updates with a difference array and rebuild the result.
- [ ] I can total a rectangle with a 2D prefix table.
- [ ] I can name situations where prefix sums does not apply and the tool that fits better.
- [ ] I can write a brute force first, then explain what the prefix idea saved, with time and auxiliary space.

## Solutions and Explanations

### Solution 01: Build the Prefix Array

```js
const assert = require('node:assert/strict');

function buildPrefixArray(numbers) {
  const prefix = [0]; // prefix[i] = total of the first i numbers
  for (let index = 0; index < numbers.length; index += 1) {
    prefix.push(prefix[index] + numbers[index]);
  }
  return prefix;
}

assert.deepEqual(buildPrefixArray([3, 1, 4]), [0, 3, 4, 8]);
assert.deepEqual(buildPrefixArray([]), [0]);
assert.deepEqual(buildPrefixArray([-2, 5]), [0, -2, 3]);
const original = [2, 2];
assert.deepEqual(buildPrefixArray(original), [0, 2, 4]); // additional test
assert.deepEqual(original, [2, 2]); // the input is unchanged
console.log('Solution 01: all tests passed');
```

**Approach:** The total of zero numbers is 0, so the table starts with `0`. Every later entry is the previous entry plus the next number: the entry for `index + 1` numbers equals the entry for `index` numbers plus `numbers[index]`. Because we push in order, the new entry always lands in slot `index + 1`. The input is only read, never written.

**Dry run:** `numbers = [3, 1, 4]`.

| index | numbers[index] | pushed value | prefix after |
|---|---|---|---|
| start | | | 0 |
| 0 | 3 | 0 + 3 = 3 | 0, 3 |
| 1 | 1 | 3 + 1 = 4 | 0, 3, 4 |
| 2 | 4 | 4 + 4 = 8 | 0, 3, 4, 8 |

**Time complexity:** O(n), one pass over the `n` numbers.

**Space complexity:** O(n) for the returned array (total space). Auxiliary space beyond the output is O(1).

**Edge cases:** An empty input returns `[0]`. Negative numbers make the table go down, which is fine. The input array is not changed.

**Additional test:** `buildPrefixArray([2, 2])` returns `[0, 2, 4]` (also asserted above).

### Solution 02: Total of a Range

```js
const assert = require('node:assert/strict');

function totalOfRange(prefix, left, right) {
  // prefix[right + 1] counts the numbers up to and including right;
  // prefix[left] counts only the numbers before the range.
  return prefix[right + 1] - prefix[left];
}

const table = [0, 3, 4, 8, 9, 14]; // belongs to [3, 1, 4, 1, 5]
assert.equal(totalOfRange(table, 1, 3), 6);
assert.equal(totalOfRange(table, 0, 4), 14);
assert.equal(totalOfRange(table, 2, 2), 4);
assert.equal(totalOfRange([0, -5, -2], 0, 1), -2); // additional test: negative numbers
assert.equal(totalOfRange([0, -5, -2], 1, 1), 3);
console.log('Solution 02: all tests passed');
```

**Approach:** Entry `right + 1` is the total of the first `right + 1` numbers, which is everything up to and including position `right`. Entry `left` is the total of the `left` numbers before the range. The part before the range appears in both entries, so subtracting cancels it and leaves exactly the range. The leading `0` in the table makes `left = 0` work with no special case.

**Dry run:** `totalOfRange([0, 3, 4, 8, 9, 14], 1, 3)`.

| Step | expression | value |
|---|---|---|
| 1 | `right + 1` | 4 |
| 2 | `prefix[4]` (total of the first 4 numbers: 3, 1, 4, 1) | 9 |
| 3 | `prefix[left]` = `prefix[1]` (total of the first number: 3) | 3 |
| 4 | `9 - 3` | 6 |

**Time complexity:** O(1). Two reads and one subtraction, whatever the length of the range.

**Space complexity:** O(1) auxiliary. No extra storage is created.

**Edge cases:** `left = 0` reads `prefix[0]`, which is 0. A single-position range has `right = left`. Negative totals work because subtraction does not care about the sign.

**Additional test:** The table `[0, -5, -2]` belongs to `[-5, 3]`. Positions 0 to 1 total `-2` and position 1 alone is `3` (also asserted above).

### Solution 03: Answer Many Range Questions

```js
const assert = require('node:assert/strict');

function answerRangeQuestions(numbers, questions) {
  const prefix = [0]; // prefix[i] = total of the first i numbers
  for (let index = 0; index < numbers.length; index += 1) {
    prefix.push(prefix[index] + numbers[index]);
  }

  const answers = [];
  for (const question of questions) {
    const left = question[0];
    const right = question[1];
    answers.push(prefix[right + 1] - prefix[left]);
  }
  return answers;
}

assert.deepEqual(answerRangeQuestions([2, 4, 6, 8, 10], [[0, 4], [1, 2], [3, 3]]), [30, 10, 8]);
assert.deepEqual(answerRangeQuestions([5], [[0, 0]]), [5]);
assert.deepEqual(answerRangeQuestions([1, 2, 3], []), []);

// additional test: compare with adding every range by hand
const numbers = [];
for (let index = 0; index < 40; index += 1) {
  numbers.push((index * 7) % 11 - 5);
}
const questions = [[0, 39], [10, 20], [39, 39], [0, 0], [5, 30]];
const byHand = [];
for (const question of questions) {
  let total = 0;
  for (let index = question[0]; index <= question[1]; index += 1) {
    total += numbers[index];
  }
  byHand.push(total);
}
assert.deepEqual(answerRangeQuestions(numbers, questions), byHand);
console.log('Solution 03: all tests passed');
```

**Approach:** The data does not change between questions, so the table is built **once** before any question is read. After that each question costs one subtraction. Adding the days again for each question would repeat the same additions many times over.

**Dry run:** `numbers = [2, 4, 6, 8, 10]`, so `prefix = [0, 2, 6, 12, 20, 30]`.

| Question | right + 1 | prefix[right + 1] | prefix[left] | answer |
|---|---|---|---|---|
| `[0, 4]` | 5 | 30 | 0 | 30 |
| `[1, 2]` | 3 | 12 | 2 | 10 |
| `[3, 3]` | 4 | 20 | 12 | 8 |

**Time complexity:** O(n + q) where `n` is the number of numbers and `q` the number of questions. Adding every range by hand costs O(n * q) in the worst case.

**Space complexity:** O(n) auxiliary for the table, plus O(q) for the returned answers.

**Edge cases:** No questions gives an empty answer array. A single number. Ranges covering the whole array.

**Additional test:** The generated 40-number array with five questions (including `[0, 0]` and `[39, 39]`) matches the by-hand totals (asserted above).

### Solution 04: Recover the Original Numbers

```js
const assert = require('node:assert/strict');

function recoverNumbers(prefix) {
  const numbers = [];
  for (let index = 0; index + 1 < prefix.length; index += 1) {
    numbers.push(prefix[index + 1] - prefix[index]);
  }
  return numbers;
}

assert.deepEqual(recoverNumbers([0, 3, 4, 8]), [3, 1, 4]);
assert.deepEqual(recoverNumbers([0]), []);
assert.deepEqual(recoverNumbers([0, -2, 3]), [-2, 5]);
assert.deepEqual(recoverNumbers([0, 7]), [7]); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** Building the table made `prefix[i + 1] = prefix[i] + numbers[i]`. Subtraction undoes addition, so `numbers[i] = prefix[i + 1] - prefix[i]`. The loop condition `index + 1 < prefix.length` stops at the last pair of neighbours, so there is one number fewer than table entries.

**Dry run:** `prefix = [0, 3, 4, 8]`.

| index | prefix[index + 1] | prefix[index] | pushed | numbers after |
|---|---|---|---|---|
| 0 | 3 | 0 | 3 | 3 |
| 1 | 4 | 3 | 1 | 3, 1 |
| 2 | 8 | 4 | 4 | 3, 1, 4 |

**Time complexity:** O(n) for a table of `n + 1` entries.

**Space complexity:** O(n) for the returned array (total space). Auxiliary space beyond the output is O(1).

**Edge cases:** A one-entry table gives `[]`. Negative differences are normal when the numbers are negative.

**Additional test:** `recoverNumbers([0, 7])` is `[7]` (also asserted above).

### Solution 05: Prefix Table Without the Leading Zero

```js
const assert = require('node:assert/strict');

function inclusiveRangeTotal(table, left, right) {
  if (left === 0) {
    return table[right]; // nothing comes before position 0
  }
  return table[right] - table[left - 1];
}

const table = [3, 4, 8, 9, 14]; // belongs to [3, 1, 4, 1, 5]
assert.equal(inclusiveRangeTotal(table, 1, 3), 6);
assert.equal(inclusiveRangeTotal(table, 0, 2), 8);
assert.equal(inclusiveRangeTotal(table, 4, 4), 5);
assert.equal(inclusiveRangeTotal(table, 0, 4), 14); // additional test: the whole array
assert.equal(inclusiveRangeTotal([-1, -1], 0, 0), -1); // a one-number-per-entry table with a negative
console.log('Solution 05: all tests passed');
```

**Approach:** Here `table[i]` already includes the number at position `i`, so `table[right]` is "everything up to and including `right`". The part to remove is everything **before** `left`, which is `table[left - 1]`. When `left` is 0 there is nothing before it, and reading `table[-1]` would give `undefined` (and the answer `NaN`). That is the special case. A table with a leading `0` removes the special case, which is why the lesson uses it.

**Dry run:** `inclusiveRangeTotal([3, 4, 8, 9, 14], 0, 2)` and `(1, 3)`.

| Call | left === 0? | table[right] | table[left - 1] | result |
|---|---|---|---|---|
| `(0, 2)` | yes | 8 | not read | 8 |
| `(1, 3)` | no | 9 | `table[0]` = 3 | 6 |

**Time complexity:** O(1). At most two reads and one subtraction.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `left = 0` (special case). The whole array (`left = 0`, `right = length - 1`). A single position.

**Additional test:** `inclusiveRangeTotal(table, 0, 4)` is `14` (also asserted above).

### Solution 06: Prefix Table That Ate the Input

```js
const assert = require('node:assert/strict');

function runningTotals(numbers) {
  const totals = [];
  let running = 0; // total of the numbers seen so far
  for (let index = 0; index < numbers.length; index += 1) {
    running += numbers[index]; // read the input, never write to it
    totals.push(running);
  }
  return totals;
}

assert.deepEqual(runningTotals([3, 1, 4]), [3, 4, 8]);
assert.deepEqual(runningTotals([]), []);
assert.deepEqual(runningTotals([5, -5, 5]), [5, 0, 5]);

const original = [3, 1, 4];
const first = runningTotals(original);
const second = runningTotals(original); // additional test: a second call on the same array
assert.deepEqual(original, [3, 1, 4]);
assert.deepEqual(first, second);
console.log('Solution 06: all tests passed');
```

**Approach:** The buggy version stored each answer back into `numbers`, so the original values were lost. Here the answers go into a new array `totals`, and the running total lives in the variable `running`. The input is only ever read, which is why a second call gives the same answer.

**Dry run:** `numbers = [3, 1, 4]`.

| index | numbers[index] | running after | totals after |
|---|---|---|---|
| start | | 0 | (empty) |
| 0 | 3 | 3 | 3 |
| 1 | 1 | 4 | 3, 4 |
| 2 | 4 | 8 | 3, 4, 8 |

**Time complexity:** O(n), one pass over `n` numbers.

**Space complexity:** O(n) for the returned array (total space). Auxiliary space beyond the output is O(1).

**Edge cases:** An empty input returns an empty array. Negative numbers and a total of 0 are fine. The input array is not modified.

**Additional test:** Two calls on `[3, 1, 4]` return equal arrays and leave the input as `[3, 1, 4]` (asserted above).

### Solution 07: Count the Ones in Ranges

```js
const assert = require('node:assert/strict');

function countOnesInRanges(bits, questions) {
  const ones = [0]; // ones[i] = how many ones among the first i readings
  for (let index = 0; index < bits.length; index += 1) {
    ones.push(ones[index] + bits[index]); // a reading of 1 adds one, a 0 adds nothing
  }

  const answers = [];
  for (const question of questions) {
    answers.push(ones[question[1] + 1] - ones[question[0]]);
  }
  return answers;
}

assert.deepEqual(countOnesInRanges([1, 0, 1, 1, 0, 1], [[0, 5], [1, 2], [2, 3]]), [4, 1, 2]);
assert.deepEqual(countOnesInRanges([0, 0, 0], [[0, 2]]), [0]);
assert.deepEqual(countOnesInRanges([1], [[0, 0]]), [1]);
assert.deepEqual(countOnesInRanges([1, 1, 0, 1], [[2, 2], [0, 3]]), [0, 3]); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** Each reading is already 0 or 1, so the total of a range is the number of ones in it. That means the ordinary prefix table counts ones, and no conversion step is needed. Each question is one subtraction.

**Dry run:** `bits = [1, 0, 1, 1, 0, 1]`, so `ones = [0, 1, 1, 2, 3, 3, 4]`.

| Question | ones[right + 1] | ones[left] | answer |
|---|---|---|---|
| `[0, 5]` | `ones[6]` = 4 | `ones[0]` = 0 | 4 |
| `[1, 2]` | `ones[3]` = 2 | `ones[1]` = 1 | 1 |
| `[2, 3]` | `ones[4]` = 3 | `ones[2]` = 1 | 2 |

**Time complexity:** O(n + q) for `n` readings and `q` questions.

**Space complexity:** O(n) auxiliary for the table, plus O(q) for the answers.

**Edge cases:** All zeros gives 0 for every range. A single reading. No questions gives `[]`.

**Additional test:** For `[1, 1, 0, 1]` the question `[2, 2]` is 0 and `[0, 3]` is 3 (asserted above).

### Solution 08: Count a Chosen Letter in Ranges

```js
const assert = require('node:assert/strict');

function countLetterInRanges(text, letter, questions) {
  const seenBefore = [0]; // seenBefore[i] = how many times `letter` appears in the first i characters
  for (let index = 0; index < text.length; index += 1) {
    const isLetter = text[index] === letter ? 1 : 0;
    seenBefore.push(seenBefore[index] + isLetter);
  }

  const answers = [];
  for (const question of questions) {
    answers.push(seenBefore[question[1] + 1] - seenBefore[question[0]]);
  }
  return answers;
}

assert.deepEqual(countLetterInRanges('banana', 'a', [[0, 5], [1, 3], [4, 4]]), [3, 2, 0]);
assert.deepEqual(countLetterInRanges('aaa', 'a', [[0, 2]]), [3]);
assert.deepEqual(countLetterInRanges('', 'x', []), []);
assert.deepEqual(countLetterInRanges('AaAa', 'a', [[0, 3], [0, 0]]), [2, 0]); // additional test: case matters
console.log('Solution 08: all tests passed');
```

**Approach:** Every character becomes 1 when it equals `letter` and 0 otherwise, which turns the text into a list of numbers. The table of those numbers is a prefix sum, so a range count is one subtraction. Comparing with `===` keeps upper and lower case apart.

**Dry run:** `text = 'banana'`, `letter = 'a'`.

| index | character | isLetter | seenBefore after |
|---|---|---|---|
| start | | | 0 |
| 0 | b | 0 | 0, 0 |
| 1 | a | 1 | 0, 0, 1 |
| 2 | n | 0 | 0, 0, 1, 1 |
| 3 | a | 1 | 0, 0, 1, 1, 2 |
| 4 | n | 0 | 0, 0, 1, 1, 2, 2 |
| 5 | a | 1 | 0, 0, 1, 1, 2, 2, 3 |

Question `[1, 3]` is `seenBefore[4] - seenBefore[1] = 2 - 0 = 2`.

**Time complexity:** O(n + q) for a text of length `n` and `q` questions.

**Space complexity:** O(n) auxiliary for the table, plus O(q) for the answers.

**Edge cases:** An empty text with no questions. A letter that never appears. Upper case versus lower case.

**Additional test:** `'AaAa'` with the letter `'a'` has two matches in total and none at position 0 (asserted above).

### Solution 09: Words That Start and End With a Vowel

```js
const assert = require('node:assert/strict');

function isVowel(character) {
  return 'aeiou'.includes(character);
}

function countVowelBoundedWords(words, questions) {
  const boundedBefore = [0]; // boundedBefore[i] = vowel-bounded words among the first i words
  for (let index = 0; index < words.length; index += 1) {
    const word = words[index];
    const isBounded = isVowel(word[0]) && isVowel(word[word.length - 1]) ? 1 : 0;
    boundedBefore.push(boundedBefore[index] + isBounded);
  }

  const answers = [];
  for (const question of questions) {
    answers.push(boundedBefore[question[1] + 1] - boundedBefore[question[0]]);
  }
  return answers;
}

assert.deepEqual(
  countVowelBoundedWords(['apple', 'tree', 'eye', 'a', 'sky'], [[0, 4], [1, 2], [3, 4]]),
  [3, 1, 1]
);
assert.deepEqual(countVowelBoundedWords(['sky'], [[0, 0]]), [0]);
assert.deepEqual(countVowelBoundedWords(['a'], [[0, 0]]), [1]);
assert.deepEqual(countVowelBoundedWords(['ox', 'ice', 'out'], [[0, 2]]), [1]); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** Decide for each word whether it scores 1 (first and last letters are vowels) or 0, then use an ordinary prefix table of those scores. A one-letter word has the same first and last letter, so `'a'` scores 1 with no special case. The helper `isVowel` keeps the condition readable.

**Dry run:** `words = ['apple', 'tree', 'eye', 'a', 'sky']`.

| index | word | first, last | score | boundedBefore after |
|---|---|---|---|---|
| start | | | | 0 |
| 0 | apple | a, e | 1 | 0, 1 |
| 1 | tree | t, e | 0 | 0, 1, 1 |
| 2 | eye | e, e | 1 | 0, 1, 1, 2 |
| 3 | a | a, a | 1 | 0, 1, 1, 2, 3 |
| 4 | sky | s, y | 0 | 0, 1, 1, 2, 3, 3 |

Question `[1, 2]` is `boundedBefore[3] - boundedBefore[1] = 2 - 1 = 1`.

**Time complexity:** O(w + q) where `w` is the number of words, treating each word's first and last letter as a constant-time read.

**Space complexity:** O(w) auxiliary for the table, plus O(q) for the answers.

**Edge cases:** A one-letter vowel word. A word with a vowel only at one end. A single-word list.

**Additional test:** In `['ox', 'ice', 'out']` only `ice` is bounded, since `ox` starts with `o` but ends in `x` and `out` ends in `t` (asserted above).

### Solution 10: Average of a Range, Rounded Down

```js
const assert = require('node:assert/strict');

function rangeAveragesFloor(scores, questions) {
  const prefix = [0]; // prefix[i] = total of the first i scores
  for (let index = 0; index < scores.length; index += 1) {
    prefix.push(prefix[index] + scores[index]);
  }

  const averages = [];
  for (const question of questions) {
    const left = question[0];
    const right = question[1];
    const total = prefix[right + 1] - prefix[left];
    const count = right - left + 1; // both ends are included
    averages.push(Math.floor(total / count));
  }
  return averages;
}

assert.deepEqual(rangeAveragesFloor([4, 8, 6, 10, 2], [[0, 4], [1, 3], [2, 2]]), [6, 8, 6]);
assert.deepEqual(rangeAveragesFloor([1, 2], [[0, 1]]), [1]);
assert.deepEqual(rangeAveragesFloor([0, 0, 0], [[0, 2]]), [0]);
assert.deepEqual(rangeAveragesFloor([9], [[0, 0]]), [9]);
assert.deepEqual(rangeAveragesFloor([1, 1, 2], [[0, 2]]), [1]); // additional test: 4 / 3 rounds down
console.log('Solution 10: all tests passed');
```

**Approach:** An average needs a total and a count. The total comes from the table in O(1). The count is `right - left + 1`, because both ends belong to the range. `Math.floor` rounds the quotient down to a whole number.

**Dry run:** `scores = [4, 8, 6, 10, 2]`, so `prefix = [0, 4, 12, 18, 28, 30]`.

| Question | total | count | total / count | floored |
|---|---|---|---|---|
| `[0, 4]` | 30 - 0 = 30 | 5 | 6 | 6 |
| `[1, 3]` | 28 - 4 = 24 | 3 | 8 | 8 |
| `[2, 2]` | 18 - 12 = 6 | 1 | 6 | 6 |

**Time complexity:** O(n + q).

**Space complexity:** O(n) auxiliary for the table, plus O(q) for the answers.

**Edge cases:** A one-item range (count is 1). An average that is not whole (rounded down). All zeros.

**Additional test:** `[1, 1, 2]` over `[0, 2]` is `4 / 3`, about 1.33, which floors to 1 (asserted above).

### Solution 11: Equilibrium Index

```js
const assert = require('node:assert/strict');

function leftmostPivot(loads) {
  let total = 0;
  for (let index = 0; index < loads.length; index += 1) {
    total += loads[index];
  }

  let leftSum = 0; // total of the cars strictly in front of `index`
  for (let index = 0; index < loads.length; index += 1) {
    const rightSum = total - leftSum - loads[index];
    if (leftSum === rightSum) {
      return index;
    }
    leftSum += loads[index]; // the car joins the left side only after the comparison
  }
  return -1;
}

assert.equal(leftmostPivot([4, 1, 2, 1, 4]), 2);
assert.equal(leftmostPivot([1, 2, 3]), -1);
assert.equal(leftmostPivot([7]), 0);
assert.equal(leftmostPivot([]), -1);
assert.equal(leftmostPivot([0, 0]), 0); // additional test: the leftmost of several pivots
assert.equal(leftmostPivot([-1, 1, 0]), 2);
console.log('Solution 11: all tests passed');
```

**Approach:** The total of everything is fixed. At a position, the right side is what remains after removing the left side and the current load, so no inner loop is needed. The current load is added to `leftSum` only after the comparison, because the pivot's own load must not count on the left.

**Dry run:** `loads = [4, 1, 2, 1, 4]`, `total = 12`.

| index | loads[index] | leftSum | rightSum = 12 - leftSum - load | equal? |
|---|---|---|---|---|
| 0 | 4 | 0 | 8 | no |
| 1 | 1 | 4 | 7 | no |
| 2 | 2 | 5 | 5 | yes, return 2 |

**Time complexity:** O(n), two passes over `n` loads.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single car is a pivot (both sides are 0). An empty list returns `-1`. With `[0, 0]` position 0 is returned, the leftmost.

**Additional test:** `leftmostPivot([-1, 1, 0])` is 2: at position 2 the left total is `-1 + 1 = 0` and the right is empty (asserted above).

### Solution 12: Totals on Both Sides

```js
const assert = require('node:assert/strict');

function sidesAtEveryPosition(numbers) {
  const prefix = [0]; // prefix[i] = total of the first i numbers
  for (let index = 0; index < numbers.length; index += 1) {
    prefix.push(prefix[index] + numbers[index]);
  }
  const total = prefix[numbers.length];

  const sides = [];
  for (let index = 0; index < numbers.length; index += 1) {
    const leftTotal = prefix[index]; // the numbers before `index`
    const rightTotal = total - prefix[index + 1]; // everything minus the numbers up to `index`
    sides.push([leftTotal, rightTotal]);
  }
  return sides;
}

assert.deepEqual(sidesAtEveryPosition([3, 1, 4]), [[0, 5], [3, 4], [4, 0]]);
assert.deepEqual(sidesAtEveryPosition([7]), [[0, 0]]);
assert.deepEqual(sidesAtEveryPosition([]), []);
assert.deepEqual(sidesAtEveryPosition([-2, 5]), [[0, 5], [-2, 0]]); // additional test
console.log('Solution 12: all tests passed');
```

**Approach:** Position `i` has `i` numbers before it, so the left total is `prefix[i]`. The numbers up to and including position `i` add up to `prefix[i + 1]`, and everything else is on the right: `total - prefix[i + 1]`. The leading zero makes the left total of position 0 equal to 0 with no special case.

**Dry run:** `numbers = [3, 1, 4]`, `prefix = [0, 3, 4, 8]`, `total = 8`.

| index | prefix[index] (left) | prefix[index + 1] | total - prefix[index + 1] (right) | pair |
|---|---|---|---|---|
| 0 | 0 | 3 | 5 | [0, 5] |
| 1 | 3 | 4 | 4 | [3, 4] |
| 2 | 4 | 8 | 0 | [4, 0] |

**Time complexity:** O(n).

**Space complexity:** O(n) auxiliary for the table, plus O(n) for the returned pairs.

**Edge cases:** An empty list returns `[]`. A single number has two empty sides. Negative numbers work the same way.

**Additional test:** `sidesAtEveryPosition([-2, 5])` is `[[0, 5], [-2, 0]]` (asserted above).

### Solution 13: Count the Balance Points

```js
const assert = require('node:assert/strict');

function countBalancePoints(numbers) {
  let total = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    total += numbers[index];
  }

  let leftSum = 0;
  let count = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    const rightSum = total - leftSum - numbers[index];
    if (leftSum === rightSum) {
      count += 1; // keep going: zeros can create more pivots
    }
    leftSum += numbers[index];
  }
  return count;
}

assert.equal(countBalancePoints([5, 0, 0, 5]), 2);
assert.equal(countBalancePoints([0, 0, 0]), 3);
assert.equal(countBalancePoints([1, 2, 3]), 0);
assert.equal(countBalancePoints([]), 0);
assert.equal(countBalancePoints([1, 7, 3, 6, 5, 6]), 1); // additional test: a single pivot
console.log('Solution 13: all tests passed');
```

**Approach:** It is the pivot check of Problem 11 with a counter in place of the early `return`. Several positions can match when zeros sit next to each other, because a zero changes neither side.

**Dry run:** `numbers = [5, 0, 0, 5]`, `total = 10`.

| index | numbers[index] | leftSum | rightSum | equal? | count after |
|---|---|---|---|---|---|
| 0 | 5 | 0 | 5 | no | 0 |
| 1 | 0 | 5 | 5 | yes | 1 |
| 2 | 0 | 5 | 5 | yes | 2 |
| 3 | 5 | 5 | 0 | no | 2 |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list has no position, so the answer is 0. All zeros: every position counts.

**Additional test:** `[1, 7, 3, 6, 5, 6]` has exactly one pivot, at position 3 (asserted above).

### Solution 14: Fair Cut Between Items

```js
const assert = require('node:assert/strict');

function fairCuts(chests) {
  let total = 0;
  for (let index = 0; index < chests.length; index += 1) {
    total += chests[index];
  }

  const cuts = [];
  let left = 0; // total of the chests on the left of the cut
  // The last chest is never visited: a cut after it would leave the right side empty.
  for (let index = 0; index + 1 < chests.length; index += 1) {
    left += chests[index];
    if (left === total - left) {
      cuts.push(index + 1); // index + 1 chests are on the left
    }
  }
  return cuts;
}

assert.deepEqual(fairCuts([1, 2, 3, 0, 6]), [3, 4]);
assert.deepEqual(fairCuts([2, 2]), [1]);
assert.deepEqual(fairCuts([4]), []);
assert.deepEqual(fairCuts([]), []);
assert.deepEqual(fairCuts([0, 0, 0]), [1, 2]); // additional test: every cut is fair
console.log('Solution 14: all tests passed');
```

**Approach:** A cut sits between two chests, so a cut after `k` chests uses the running total after `k` items as its left side. The right side is the grand total minus the left. The loop stops one chest early, which keeps both sides non-empty. Note the difference from a pivot: no chest is skipped, because every chest belongs to one side.

**Dry run:** `chests = [1, 2, 3, 0, 6]`, `total = 12`.

| index | left after adding | right = 12 - left | fair? | cuts after |
|---|---|---|---|---|
| 0 | 1 | 11 | no | (empty) |
| 1 | 3 | 9 | no | (empty) |
| 2 | 6 | 6 | yes (k = 3) | 3 |
| 3 | 6 | 6 | yes (k = 4) | 3, 4 |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary, plus the returned list.

**Edge cases:** One chest or none: the loop does not run. Zeros next to a fair cut create more fair cuts.

**Additional test:** `[0, 0, 0]` has fair cuts 1 and 2 (asserted above).

### Solution 15: Splits Where the Left Side Wins

```js
const assert = require('node:assert/strict');

function countLeftWins(scores) {
  let total = 0;
  for (let index = 0; index < scores.length; index += 1) {
    total += scores[index];
  }

  let left = 0;
  let wins = 0;
  for (let index = 0; index + 1 < scores.length; index += 1) {
    left += scores[index];
    const right = total - left;
    if (left > right) {
      wins += 1;
    }
  }
  return wins;
}

assert.equal(countLeftWins([10, 4, -8, 7]), 2);
assert.equal(countLeftWins([1, 1]), 0);
assert.equal(countLeftWins([3, 2, 1]), 1);
assert.equal(countLeftWins([5]), 0);
assert.equal(countLeftWins([]), 0);
assert.equal(countLeftWins([-1, -5, 2]), 1); // additional test: negative scores
console.log('Solution 15: all tests passed');
```

**Approach:** The right total of a cut is the grand total minus the running left total, so both sides are known at each cut with no inner loop. The comparison is strict, so a draw is not counted. The loop stops before the last score because the right part must not be empty.

**Dry run:** `scores = [10, 4, -8, 7]`, `total = 13`.

| index | left | right = 13 - left | left > right? | wins after |
|---|---|---|---|---|
| 0 | 10 | 3 | yes | 1 |
| 1 | 14 | -1 | yes | 2 |
| 2 | 6 | 7 | no | 2 |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two scores gives 0. A draw is not a win. Negative right totals are fine.

**Additional test:** For `[-1, -5, 2]` the total is -4. The first cut is -1 against -3, a win; the second is -6 against 2, not a win. So the answer is 1 (asserted above).

### Solution 16: Prefix Products

```js
const assert = require('node:assert/strict');

function prefixProducts(numbers) {
  const table = [1]; // table[i] = product of the first i numbers; the product of none is 1
  for (let index = 0; index < numbers.length; index += 1) {
    table.push(table[index] * numbers[index]);
  }
  return table;
}

assert.deepEqual(prefixProducts([2, 3, 4]), [1, 2, 6, 24]);
assert.deepEqual(prefixProducts([]), [1]);
assert.deepEqual(prefixProducts([2, 0, 5]), [1, 2, 0, 0]);
assert.deepEqual(prefixProducts([9, 9]), [1, 9, 81]); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** The method is the sum table with two changes: `*` replaces `+`, and the starting value is `1` instead of `0`. Starting with 0 would make every product 0. The value 1 is the "do nothing" number for multiplication, just as 0 is for addition.

**Dry run:** `numbers = [2, 3, 4]`.

| index | numbers[index] | pushed value | table after |
|---|---|---|---|
| start | | | 1 |
| 0 | 2 | 1 * 2 = 2 | 1, 2 |
| 1 | 3 | 2 * 3 = 6 | 1, 2, 6 |
| 2 | 4 | 6 * 4 = 24 | 1, 2, 6, 24 |

**Time complexity:** O(n).

**Space complexity:** O(n) for the returned table (total space); auxiliary space beyond the output is O(1).

**Edge cases:** An empty list returns `[1]`. A zero turns every later entry into 0. Products grow fast, which is why the length is limited.

**Additional test:** `prefixProducts([9, 9])` is `[1, 9, 81]` (asserted above).

### Solution 17: Product of a Range by Division

```js
const assert = require('node:assert/strict');

function productsOfRanges(numbers, questions) {
  const productBefore = [1]; // productBefore[i] = product of the first i numbers
  for (let index = 0; index < numbers.length; index += 1) {
    productBefore.push(productBefore[index] * numbers[index]);
  }

  const answers = [];
  for (const question of questions) {
    const left = question[0];
    const right = question[1];
    answers.push(productBefore[right + 1] / productBefore[left]); // division cancels the front part
  }
  return answers;
}

assert.deepEqual(productsOfRanges([2, 3, 4, 5], [[0, 3], [1, 2], [3, 3]]), [120, 12, 5]);
assert.deepEqual(productsOfRanges([7], [[0, 0]]), [7]);
assert.deepEqual(productsOfRanges([], []), []);
assert.deepEqual(productsOfRanges([5, 5, 5], [[0, 2], [1, 1]]), [125, 5]); // additional test
console.log('Solution 17: all tests passed');
```

**Approach:** `table[right + 1]` is the product of everything up to the right end. `table[left]` is the product of everything before the range. The front part is a factor of both, so dividing cancels it and leaves exactly the range, just as subtraction does for sums. Because the numbers are at least 1, no table entry is 0, so the division is always safe, and each division is exact.

**Dry run:** `numbers = [2, 3, 4, 5]`, table `[1, 2, 6, 24, 120]`.

| Question | table[right + 1] | table[left] | answer |
|---|---|---|---|
| `[0, 3]` | 120 | 1 | 120 |
| `[1, 2]` | 24 | 2 | 12 |
| `[3, 3]` | 120 | 24 | 5 |

**Time complexity:** O(n + q).

**Space complexity:** O(n) auxiliary for the table, plus O(q) for the answers.

**Edge cases:** A zero in the numbers would put 0 in the table and the division would give `NaN` or `Infinity`. Problem 40 shows how to deal with zeros. Long ranges of large numbers overflow exact integers, which is why the length is limited.

**Additional test:** `[5, 5, 5]` with `[1, 1]` is `25 / 5 = 5` (asserted above together with `[0, 2]`, which is 125).

### Solution 18: Count the Additions

```js
const assert = require('node:assert/strict');

function countOperations(numbers, questions) {
  // Way 1: add every number of every range.
  let bruteSteps = 0;
  const bruteAnswers = [];
  for (const question of questions) {
    let total = 0;
    for (let index = question[0]; index <= question[1]; index += 1) {
      total += numbers[index];
      bruteSteps += 1;
    }
    bruteAnswers.push(total);
  }

  // Way 2: build the table once, then subtract.
  let tableSteps = 0;
  const prefix = [0];
  for (let index = 0; index < numbers.length; index += 1) {
    prefix.push(prefix[index] + numbers[index]);
    tableSteps += 1;
  }
  const tableAnswers = [];
  for (const question of questions) {
    tableAnswers.push(prefix[question[1] + 1] - prefix[question[0]]);
    tableSteps += 1;
  }

  let sameAnswers = bruteAnswers.length === tableAnswers.length;
  for (let index = 0; index < bruteAnswers.length; index += 1) {
    if (bruteAnswers[index] !== tableAnswers[index]) {
      sameAnswers = false;
    }
  }
  return { bruteSteps: bruteSteps, tableSteps: tableSteps, sameAnswers: sameAnswers };
}

assert.deepEqual(countOperations([1, 1, 1, 1, 1, 1], [[0, 5], [0, 5], [0, 5]]), {
  bruteSteps: 18,
  tableSteps: 9,
  sameAnswers: true,
});
assert.deepEqual(countOperations([1, 2, 3, 4, 5, 6], [[2, 2]]), {
  bruteSteps: 1,
  tableSteps: 7,
  sameAnswers: true,
});
assert.deepEqual(countOperations([], []), { bruteSteps: 0, tableSteps: 0, sameAnswers: true });
// additional test: one question over the whole list, where brute force is slightly cheaper
assert.deepEqual(countOperations([4, 4, 4, 4], [[0, 3]]), { bruteSteps: 4, tableSteps: 5, sameAnswers: true });
console.log('Solution 18: all tests passed');
```

**Approach:** Both ways run for real, so the counts are measured rather than guessed. The brute force repeats additions for every question, so its cost grows with `questions * range length`. The table costs `n` to build and then 1 per question. With few or short questions the building cost is not repaid.

**Dry run:** `numbers = [1, 2, 3, 4, 5, 6]`, one question `[2, 2]`.

| Part | What happens | steps |
|---|---|---|
| brute force | adds `numbers[2]` once | 1 |
| build the table | 6 additions | 6 |
| answer by subtraction | 1 question | 1 |
| totals | brute 1, table 7 | |

**Time complexity:** O(n + q * n) for the function as a whole, because it runs the brute force. The counted table way alone is O(n + q).

**Space complexity:** O(n + q) auxiliary for the table and the answer lists.

**Edge cases:** No questions and no numbers give zero steps. A single short question favours the brute force.

**Additional test:** `[4, 4, 4, 4]` with one question over everything gives brute 4 against table 5 (asserted above).

### Solution 19: Design a Range Summer

```js
const assert = require('node:assert/strict');

class RangeSummer {
  constructor(numbers) {
    this.prefix = [0]; // this.prefix[i] = total of the first i numbers
    for (let index = 0; index < numbers.length; index += 1) {
      this.prefix.push(this.prefix[index] + numbers[index]);
    }
  }

  total(left, right) {
    return this.prefix[right + 1] - this.prefix[left];
  }

  totalOfAll() {
    return this.prefix[this.prefix.length - 1];
  }
}

const summer = new RangeSummer([2, 4, 6, 8, 10]);
assert.equal(summer.total(1, 3), 18);
assert.equal(summer.totalOfAll(), 30);
assert.equal(new RangeSummer([]).totalOfAll(), 0);

// additional test: the table is a snapshot, so later changes to the original array are not seen
const original = [1, 2, 3];
const snapshot = new RangeSummer(original);
original[0] = 100;
assert.equal(snapshot.total(0, 2), 6);
console.log('Solution 19: all tests passed');
```

**Approach:** The constructor runs once for each object, so the loop that builds the table belongs there. Both methods only read `this.prefix`, so each call costs a few operations however many numbers there are. The caller sees only `total` and `totalOfAll`, so the table could be replaced later without changing any caller.

**Dry run:** `new RangeSummer([2, 4, 6, 8, 10])`, then `total(1, 3)`.

| Step | state | value |
|---|---|---|
| constructor ends | `this.prefix` | 0, 2, 6, 12, 20, 30 |
| `total(1, 3)` | `prefix[4] - prefix[1]` | 20 - 2 = 18 |
| `totalOfAll()` | last entry | 30 |

**Time complexity:** The constructor is O(n); each `total` and `totalOfAll` call is O(1).

**Space complexity:** O(n) for the stored table.

**Edge cases:** An empty list gives the table `[0]` and a total of 0. The table is built from the array at construction time and does not see later changes (the next problem is about that).

**Additional test:** After `original[0] = 100`, `snapshot.total(0, 2)` is still 6 (asserted above).

### Solution 20: Patch the Prefix After a Change

```js
const assert = require('node:assert/strict');

function updateValue(prefix, position, newValue) {
  const oldValue = prefix[position + 1] - prefix[position];
  const change = newValue - oldValue;
  let rewritten = 0;
  // Every entry from position + 1 on includes the changed number.
  for (let index = position + 1; index < prefix.length; index += 1) {
    prefix[index] += change;
    rewritten += 1;
  }
  return rewritten;
}

const first = [0, 3, 4, 8]; // belongs to [3, 1, 4]
assert.equal(updateValue(first, 1, 10), 2);
assert.deepEqual(first, [0, 3, 13, 17]);

const second = [0, 3, 4, 8];
assert.equal(updateValue(second, 2, 0), 1);
assert.deepEqual(second, [0, 3, 4, 4]);

const third = [0, 3, 4, 8]; // additional test: change position 0, so every entry after the leading 0 moves
assert.equal(updateValue(third, 0, 1), 3);
assert.deepEqual(third, [0, 1, 2, 6]);
console.log('Solution 20: all tests passed');
```

**Approach:** The old number is the gap between two neighbouring entries. The change is the new value minus the old one. Every entry from `position + 1` onward is the sum of a prefix that includes the changed number, so each moves by the same `change`. Entries before it are untouched. A change near the front rewrites almost the whole table, so a table is a poor fit for data that keeps changing.

**Dry run:** `prefix = [0, 3, 4, 8]`, `position = 1`, `newValue = 10`.

| Step | value |
|---|---|
| `oldValue = prefix[2] - prefix[1]` | 4 - 3 = 1 |
| `change = 10 - 1` | 9 |
| index 2: `4 + 9` | 13 |
| index 3: `8 + 9` | 17 |
| table after, `rewritten` | 0, 3, 13, 17 and 2 |

**Time complexity:** O(n) per update in the worst case, for a table of `n + 1` entries. Rebuilding from scratch is also O(n); patching saves little.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Changing position 0 rewrites every entry after the leading 0. Changing the last position rewrites one entry. Setting the same value rewrites entries by 0.

**Additional test:** Changing position 0 of `[0, 3, 4, 8]` to 1 gives `[0, 1, 2, 6]` and rewrites 3 entries (asserted above).

### Solution 21: Zero-Sum Subarray Exists

The brute force comes first.

```js
const assert = require('node:assert/strict');

function hasZeroSumStretch(changes) {
  for (let start = 0; start < changes.length; start += 1) {
    let sum = 0;
    for (let end = start; end < changes.length; end += 1) {
      sum += changes[end];
      if (sum === 0) {
        return true;
      }
    }
  }
  return false;
}

assert.equal(hasZeroSumStretch([4, 2, -3, 1, 6]), true);
assert.equal(hasZeroSumStretch([1, 2, 3]), false);
assert.equal(hasZeroSumStretch([0]), true);
assert.equal(hasZeroSumStretch([]), false);
assert.equal(hasZeroSumStretch([2, 2, -4, 7]), true); // additional test
console.log('Solution 21: all tests passed (brute force)');
```

**Approach:** Try every start and grow the end while keeping a running sum. Return as soon as a sum is 0.

**Dry run:** `[4, 2, -3, 1, 6]`.

| start | running sums as the end grows | zero found? |
|---|---|---|
| 0 | 4, 6, 3, 4, 10 | no |
| 1 | 2, -1, 0 | yes, return `true` |

**Time complexity:** O(n²) in the worst case (no zero-sum stretch), for `n` numbers.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list has no stretch. A single `0` is a stretch. Both are asserted.

**Additional test:** `[2, 2, -4, 7]` contains `2, 2, -4`, so the answer is `true` (asserted above).

#### Improved approach: a Set of running sums

If the running sum is the same at two moments, the items added between those moments add up to 0. Seed the set with `0` for the empty prefix, so a stretch that starts at the first item is found.

```js
const assert = require('node:assert/strict');

function hasZeroSumStretch(changes) {
  const seenSums = new Set([0]); // running sums seen so far, including the empty prefix
  let runningSum = 0;
  for (let index = 0; index < changes.length; index += 1) {
    runningSum += changes[index];
    if (seenSums.has(runningSum)) {
      return true;
    }
    seenSums.add(runningSum);
  }
  return false;
}

assert.equal(hasZeroSumStretch([4, 2, -3, 1, 6]), true);
assert.equal(hasZeroSumStretch([1, 2, 3]), false);
assert.equal(hasZeroSumStretch([0]), true);
assert.equal(hasZeroSumStretch([]), false);
assert.equal(hasZeroSumStretch([3, -3]), true); // found through the seeded 0
assert.equal(hasZeroSumStretch([2, 2, -4, 7]), true);
console.log('Solution 21: all tests passed (Set)');
```

**Dry run of the improved approach:** `[4, 2, -3, 1, 6]`.

| Step | number | runningSum | already in the set? | set after |
|---|---|---|---|---|
| start | | 0 | | 0 |
| 1 | 4 | 4 | no | 0, 4 |
| 2 | 2 | 6 | no | 0, 4, 6 |
| 3 | -3 | 3 | no | 0, 4, 6, 3 |
| 4 | 1 | 4 | yes, return `true` | |

**Time complexity of the improved approach:** O(n) on average, one set lookup and insert per number.

**Space complexity of the improved approach:** O(n) auxiliary for the set.

**Trade-offs:** The set removes the inner loop and spends O(n) memory to do it. For a short list the brute force is simpler and just as fast; for 100,000 numbers it would need billions of steps.

### Solution 22: Product of Array Except Self

The brute force comes first.

```js
const assert = require('node:assert/strict');

function productsExceptSelf(numbers) {
  const result = [];
  for (let skip = 0; skip < numbers.length; skip += 1) {
    let product = 1;
    for (let index = 0; index < numbers.length; index += 1) {
      if (index !== skip) {
        product *= numbers[index];
      }
    }
    result.push(product);
  }
  return result;
}

assert.deepEqual(productsExceptSelf([1, 2, 3, 4]), [24, 12, 8, 6]);
assert.deepEqual(productsExceptSelf([2, 0, 3]), [0, 6, 0]);
assert.deepEqual(productsExceptSelf([5]), [1]);
assert.deepEqual(productsExceptSelf([]), []);
assert.deepEqual(productsExceptSelf([3, 4]), [4, 3]); // additional test
console.log('Solution 22: all tests passed (brute force)');
```

**Approach:** For each position `skip`, multiply every other number. No division is needed.

**Dry run:** `[2, 0, 3]`.

| skip | numbers multiplied | product |
|---|---|---|
| 0 | 0, 3 | 0 |
| 1 | 2, 3 | 6 |
| 2 | 2, 0 | 0 |

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary, plus the returned array.

**Edge cases:** A single number: the product of nothing is 1. A zero makes every other entry 0.

**Additional test:** `[3, 4]` gives `[4, 3]` (asserted above).

#### Improved approach: left products, then right products

The product of everything except position `i` is (product of the items before `i`) times (product of the items after `i`). A pass from the left stores the first part; a pass from the right multiplies in the second part.

```js
const assert = require('node:assert/strict');

function productsExceptSelf(numbers) {
  const result = new Array(numbers.length).fill(1);

  let leftProduct = 1; // product of the items before `index`
  for (let index = 0; index < numbers.length; index += 1) {
    result[index] = leftProduct;
    leftProduct *= numbers[index];
  }

  let rightProduct = 1; // product of the items after `index`
  for (let index = numbers.length - 1; index >= 0; index -= 1) {
    result[index] *= rightProduct;
    rightProduct *= numbers[index];
  }
  return result;
}

assert.deepEqual(productsExceptSelf([1, 2, 3, 4]), [24, 12, 8, 6]);
assert.deepEqual(productsExceptSelf([2, 0, 3]), [0, 6, 0]);
assert.deepEqual(productsExceptSelf([5]), [1]);
assert.deepEqual(productsExceptSelf([]), []);
assert.deepEqual(productsExceptSelf([0, 0]), [0, 0]);
assert.deepEqual(productsExceptSelf([3, 4]), [4, 3]);
console.log('Solution 22: all tests passed (two passes)');
```

**Dry run of the improved approach:** `[1, 2, 3, 4]`.

| Pass | index | what is stored or multiplied | result after |
|---|---|---|---|
| left | 0 | store 1 | 1, 1, 1, 1 |
| left | 1 | store 1 (1 * 1) | 1, 1, 1, 1 |
| left | 2 | store 2 (1 * 2) | 1, 1, 2, 1 |
| left | 3 | store 6 (2 * 3) | 1, 1, 2, 6 |
| right | 3 | times 1 | 1, 1, 2, 6 |
| right | 2 | times 4 | 1, 1, 8, 6 |
| right | 1 | times 12 | 1, 12, 8, 6 |
| right | 0 | times 24 | 24, 12, 8, 6 |

**Time complexity of the improved approach:** O(n), two passes.

**Space complexity of the improved approach:** O(1) auxiliary beyond the returned array.

**Trade-offs:** The brute force is easy to read. The two-pass version is a prefix product and a suffix product folded into one array. It never divides, so zeros are harmless.

### Solution 23: Apply Range Additions

The brute force comes first.

```js
const assert = require('node:assert/strict');

function applyAdditions(numbers, updates) {
  const result = numbers.slice(); // a copy, so the input stays unchanged
  for (const update of updates) {
    for (let index = update[0]; index <= update[1]; index += 1) {
      result[index] += update[2];
    }
  }
  return result;
}

assert.deepEqual(applyAdditions([1, 1, 1, 1, 1], [[0, 2, 5], [1, 3, -2]]), [6, 4, 4, -1, 1]);
assert.deepEqual(applyAdditions([3], [[0, 0, 4]]), [7]);
assert.deepEqual(applyAdditions([2, 2], []), [2, 2]);
assert.deepEqual(applyAdditions([0, 0, 0, 0], [[0, 3, 1], [0, 3, 1]]), [2, 2, 2, 2]); // additional test
console.log('Solution 23: all tests passed (brute force)');
```

**Approach:** Copy the array, then walk each update's range and add the amount.

**Dry run:** `[1, 1, 1, 1, 1]`.

| After update | array |
|---|---|
| start | 1, 1, 1, 1, 1 |
| `[0, 2, 5]` | 6, 6, 6, 1, 1 |
| `[1, 3, -2]` | 6, 4, 4, -1, 1 |

**Time complexity:** O(n + u * n) in the worst case, for `u` updates that each cover up to `n` positions.

**Space complexity:** O(n) for the copy (the returned array); auxiliary space beyond it is O(1).

**Edge cases:** No updates returns a copy. A negative amount lowers values. The caller's array is not modified.

**Additional test:** Two updates of `+1` on all four zeros give `[2, 2, 2, 2]` (asserted above).

#### Improved approach: a difference array

Write the change once where it starts and once where it stops. A running sum over those notes gives the total change at each position.

```js
const assert = require('node:assert/strict');

function applyAdditions(numbers, updates) {
  const difference = new Array(numbers.length + 1).fill(0); // one spare slot for right + 1
  for (const update of updates) {
    difference[update[0]] += update[2]; // the change starts at left
    difference[update[1] + 1] -= update[2]; // and stops after right
  }

  const result = [];
  let running = 0; // the total change that applies at this position
  for (let index = 0; index < numbers.length; index += 1) {
    running += difference[index];
    result.push(numbers[index] + running);
  }
  return result;
}

assert.deepEqual(applyAdditions([1, 1, 1, 1, 1], [[0, 2, 5], [1, 3, -2]]), [6, 4, 4, -1, 1]);
assert.deepEqual(applyAdditions([3], [[0, 0, 4]]), [7]);
assert.deepEqual(applyAdditions([2, 2], []), [2, 2]);
assert.deepEqual(applyAdditions([0, 0, 0, 0], [[0, 3, 1], [0, 3, 1]]), [2, 2, 2, 2]);
const original = [5, 5];
assert.deepEqual(applyAdditions(original, [[1, 1, 1]]), [5, 6]);
assert.deepEqual(original, [5, 5]); // the input is unchanged
console.log('Solution 23: all tests passed (difference array)');
```

**Dry run of the improved approach:** `[1, 1, 1, 1, 1]` with `[0, 2, 5]` and `[1, 3, -2]`. The difference array ends as `5, -2, 0, -5, 2, 0`.

| index | difference[index] | running | numbers[index] + running |
|---|---|---|---|
| 0 | 5 | 5 | 6 |
| 1 | -2 | 3 | 4 |
| 2 | 0 | 3 | 4 |
| 3 | -5 | -2 | -1 |
| 4 | 2 | 0 | 1 |

**Time complexity of the improved approach:** O(n + u): two writes per update and one pass over `n` positions.

**Space complexity of the improved approach:** O(n) auxiliary for the difference array.

**Trade-offs:** For a few short updates the brute force is fine. The difference array wins when updates are many or long, and it only gives the final list, not the list between updates.

### Solution 24: Busiest Moment at the Festival

The brute force comes first.

```js
const assert = require('node:assert/strict');

function busiestHour(visits, hours) {
  let bestHour = 0;
  let bestCount = 0;
  for (let hour = 0; hour < hours; hour += 1) {
    let present = 0;
    for (const visit of visits) {
      if (visit[0] <= hour && hour <= visit[1]) {
        present += 1;
      }
    }
    if (present > bestCount) { // strictly greater keeps the earliest hour on ties
      bestCount = present;
      bestHour = hour;
    }
  }
  return { hour: bestHour, visitors: bestCount };
}

assert.deepEqual(busiestHour([[1, 3], [2, 5], [3, 6]], 8), { hour: 3, visitors: 3 });
assert.deepEqual(busiestHour([], 5), { hour: 0, visitors: 0 });
assert.deepEqual(busiestHour([[0, 1], [2, 3]], 4), { hour: 0, visitors: 1 });
assert.deepEqual(busiestHour([[0, 0], [0, 0]], 1), { hour: 0, visitors: 2 }); // additional test
console.log('Solution 24: all tests passed (brute force)');
```

**Approach:** For each hour, count the visits whose range contains it. Keep the first hour that reaches the highest count.

**Dry run:** `[[1, 3], [2, 5], [3, 6]]`, 8 hours.

| hour | visits present | best so far |
|---|---|---|
| 0 | 0 | hour 0, 0 |
| 1 | 1 | hour 1, 1 |
| 2 | 2 | hour 2, 2 |
| 3 | 3 | hour 3, 3 |
| 4 to 7 | 2, 2, 1, 0 | hour 3, 3 |

**Time complexity:** O(hours * v) for `v` visits.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No visits. Everyone present for the whole day. Ties (the earliest hour is kept).

**Additional test:** Two visits both lasting only hour 0 give 2 visitors at hour 0 (asserted above).

#### Improved approach: a difference array over the hours

Each visit adds 1 at its arrival hour and removes 1 just after its leaving hour. The running sum of those notes is the number of visitors present in each hour.

```js
const assert = require('node:assert/strict');

function busiestHour(visits, hours) {
  const change = new Array(hours + 1).fill(0); // spare slot: a visitor may leave in the last hour
  for (const visit of visits) {
    change[visit[0]] += 1; // arrives
    change[visit[1] + 1] -= 1; // gone from the next hour
  }

  let present = 0;
  let bestHour = 0;
  let bestCount = 0;
  for (let hour = 0; hour < hours; hour += 1) {
    present += change[hour];
    if (present > bestCount) {
      bestCount = present;
      bestHour = hour;
    }
  }
  return { hour: bestHour, visitors: bestCount };
}

assert.deepEqual(busiestHour([[1, 3], [2, 5], [3, 6]], 8), { hour: 3, visitors: 3 });
assert.deepEqual(busiestHour([], 5), { hour: 0, visitors: 0 });
assert.deepEqual(busiestHour([[0, 1], [2, 3]], 4), { hour: 0, visitors: 1 });
assert.deepEqual(busiestHour([[0, 0], [0, 0]], 1), { hour: 0, visitors: 2 });
assert.deepEqual(busiestHour([[3, 3]], 4), { hour: 3, visitors: 1 }); // leaves in the last hour
console.log('Solution 24: all tests passed (difference array)');
```

**Dry run of the improved approach:** `[[1, 3], [2, 5], [3, 6]]`, 8 hours. The array `change` is `0, 1, 1, 1, -1, 0, -1, -1, 0`.

| hour | change[hour] | present | best so far |
|---|---|---|---|
| 0 | 0 | 0 | hour 0, 0 |
| 1 | 1 | 1 | hour 1, 1 |
| 2 | 1 | 2 | hour 2, 2 |
| 3 | 1 | 3 | hour 3, 3 |
| 4 | -1 | 2 | hour 3, 3 |
| 5 | 0 | 2 | hour 3, 3 |
| 6 | -1 | 1 | hour 3, 3 |
| 7 | -1 | 0 | hour 3, 3 |

**Time complexity of the improved approach:** O(hours + v).

**Space complexity of the improved approach:** O(hours) auxiliary.

**Trade-offs:** The difference array handles huge numbers of visits quickly but needs one slot per hour, so it suits a bounded time axis. For very few visits over a huge time range, the brute force or sorting the arrival times may be lighter.

### Solution 25: Best Split of a Binary String

The brute force comes first.

```js
const assert = require('node:assert/strict');

function bestSplitScore(bits) {
  let best = 0;
  for (let cut = 1; cut < bits.length; cut += 1) {
    let score = 0;
    for (let index = 0; index < cut; index += 1) {
      if (bits[index] === '0') {
        score += 1; // a zero on the left
      }
    }
    for (let index = cut; index < bits.length; index += 1) {
      if (bits[index] === '1') {
        score += 1; // a one on the right
      }
    }
    if (score > best) {
      best = score;
    }
  }
  return best;
}

assert.equal(bestSplitScore('011101'), 5);
assert.equal(bestSplitScore('00'), 1);
assert.equal(bestSplitScore('1111'), 3);
assert.equal(bestSplitScore('10'), 0); // additional test: the lowest possible best score
console.log('Solution 25: all tests passed (brute force)');
```

**Approach:** For every cut, count the zeros on the left and the ones on the right from scratch.

**Dry run:** `'011101'`.

| cut | left | right | score |
|---|---|---|---|
| 1 | `0` | `11101` | 1 + 4 = 5 |
| 2 | `01` | `1101` | 1 + 3 = 4 |
| 3 | `011` | `101` | 1 + 2 = 3 |
| 4 | `0111` | `01` | 1 + 1 = 2 |
| 5 | `01110` | `1` | 2 + 1 = 3 |

The best is 5.

**Time complexity:** O(n²) for a string of length `n`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A two-character string has one cut. A string like `'10'` scores 0 for its only cut.

**Additional test:** `bestSplitScore('10')` is 0 (asserted above).

#### Improved approach: two running counts

Every cut moves one character from the right part to the left part. So keep `leftZeros` and `leftOnes` as running counts; the ones on the right are `totalOnes - leftOnes`.

```js
const assert = require('node:assert/strict');

function bestSplitScore(bits) {
  let totalOnes = 0;
  for (let index = 0; index < bits.length; index += 1) {
    if (bits[index] === '1') {
      totalOnes += 1;
    }
  }

  let leftZeros = 0;
  let leftOnes = 0;
  let best = 0;
  // The last character is never the end of the left part: the right part must not be empty.
  for (let index = 0; index + 1 < bits.length; index += 1) {
    if (bits[index] === '0') {
      leftZeros += 1;
    } else {
      leftOnes += 1;
    }
    const score = leftZeros + (totalOnes - leftOnes);
    if (score > best) {
      best = score;
    }
  }
  return best;
}

assert.equal(bestSplitScore('011101'), 5);
assert.equal(bestSplitScore('00'), 1);
assert.equal(bestSplitScore('1111'), 3);
assert.equal(bestSplitScore('10'), 0);
assert.equal(bestSplitScore('0000'), 3);
console.log('Solution 25: all tests passed (running counts)');
```

**Dry run of the improved approach:** `'011101'`, `totalOnes = 4`.

| index | character | leftZeros | leftOnes | score = leftZeros + 4 - leftOnes | best |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 5 | 5 |
| 1 | 1 | 1 | 1 | 4 | 5 |
| 2 | 1 | 1 | 2 | 3 | 5 |
| 3 | 1 | 1 | 3 | 2 | 5 |
| 4 | 0 | 2 | 3 | 3 | 5 |

**Time complexity of the improved approach:** O(n), two passes.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The brute force repeats the counting for every cut. The running counts reuse the previous cut's counts, which is exactly the prefix-count idea without storing a table.

### Solution 26: XOR Queries

```js
const assert = require('node:assert/strict');

function xorOfRanges(numbers, questions) {
  const xorBefore = [0]; // xorBefore[i] = XOR of the first i numbers (0 is the neutral value for XOR)
  for (let index = 0; index < numbers.length; index += 1) {
    xorBefore.push(xorBefore[index] ^ numbers[index]);
  }

  const answers = [];
  for (const question of questions) {
    // The part before `left` is XORed into both entries, so XORing them cancels it.
    answers.push(xorBefore[question[1] + 1] ^ xorBefore[question[0]]);
  }
  return answers;
}

assert.deepEqual(xorOfRanges([1, 3, 4, 8], [[0, 1], [1, 2], [0, 3], [3, 3]]), [2, 7, 14, 8]);
assert.deepEqual(xorOfRanges([7, 7], [[0, 1]]), [0]);
assert.deepEqual(xorOfRanges([5], [[0, 0]]), [5]);
assert.deepEqual(xorOfRanges([], []), []);
assert.deepEqual(xorOfRanges([6, 3, 5], [[0, 2], [1, 2]]), [0, 6]); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** `table[right + 1]` is the XOR of everything up to the right end and `table[left]` is the XOR of everything before the range. The part before the range appears in both, and `a ^ a` is 0, so it cancels and the range is left. XOR plays the role of both `+` and `-`. The table starts with 0 because `a ^ 0` is `a`.

**Dry run:** `numbers = [1, 3, 4, 8]`, table `[0, 1, 2, 6, 14]` (`0^1`, `1^3`, `2^4`, `6^8`).

| Question | table[right + 1] | table[left] | XOR |
|---|---|---|---|
| `[0, 1]` | 2 | 0 | 2 |
| `[1, 2]` | 6 | 1 | 7 |
| `[0, 3]` | 14 | 0 | 14 |
| `[3, 3]` | 14 | 6 | 8 |

**Time complexity:** O(n + q).

**Space complexity:** O(n) auxiliary for the table, plus O(q) for the answers.

**Edge cases:** A range of one number returns that number. Two equal numbers cancel to 0. The inputs stay below 2^31, so `^` (which works on 32-bit values) gives correct results.

**Additional test:** `6 ^ 3 ^ 5` is 0 and `3 ^ 5` is 6 (asserted above).

### Solution 27: Smallest Start Value

The brute force comes first.

```js
const assert = require('node:assert/strict');

function survives(start, steps) {
  let running = start;
  for (let index = 0; index < steps.length; index += 1) {
    running += steps[index];
    if (running < 1) {
      return false;
    }
  }
  return true;
}

function smallestStartValue(steps) {
  let start = 1;
  while (!survives(start, steps)) {
    start += 1; // ends because a large enough start always survives
  }
  return start;
}

assert.equal(smallestStartValue([-3, 2, -3, 4, 2]), 5);
assert.equal(smallestStartValue([1, 2]), 1);
assert.equal(smallestStartValue([-5]), 6);
assert.equal(smallestStartValue([]), 1);
assert.equal(smallestStartValue([2, -4]), 3); // additional test
console.log('Solution 27: all tests passed (brute force)');
```

**Approach:** Try each start from 1 upward and replay all the steps until one never drops below 1.

**Dry run:** `[-3, 2, -3, 4, 2]`.

| start | running totals | survives? |
|---|---|---|
| 1 | -2 | no |
| 2 | -1 | no |
| 3 | 0 | no |
| 4 | 1, 3, 0 | no |
| 5 | 2, 4, 1, 5, 7 | yes, return 5 |

**Time complexity:** O(n * answer), where the answer can be up to about `100 * n`. It gets slow for long lists with large drops.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No steps: start 1 survives. All positive steps: start 1.

**Additional test:** `[2, -4]` gives 3: a start of 3 reaches 5 then 1 (asserted above).

#### Improved approach: only the lowest running total matters

With start `s` the running totals are `s` plus the running totals of the steps. The lowest of those is `s + lowest`, and it must be at least 1, so `s >= 1 - lowest`. Including the empty prefix (total 0) in `lowest` keeps the answer at least 1.

```js
const assert = require('node:assert/strict');

function smallestStartValue(steps) {
  let running = 0; // total of the steps so far
  let lowest = 0; // the lowest running total seen, counting the empty prefix
  for (let index = 0; index < steps.length; index += 1) {
    running += steps[index];
    if (running < lowest) {
      lowest = running;
    }
  }
  return 1 - lowest;
}

assert.equal(smallestStartValue([-3, 2, -3, 4, 2]), 5);
assert.equal(smallestStartValue([1, 2]), 1);
assert.equal(smallestStartValue([-5]), 6);
assert.equal(smallestStartValue([]), 1);
assert.equal(smallestStartValue([2, -4]), 3);
console.log('Solution 27: all tests passed (lowest running total)');
```

**Dry run of the improved approach:** `[-3, 2, -3, 4, 2]`.

| index | step | running | lowest |
|---|---|---|---|
| start | | 0 | 0 |
| 0 | -3 | -3 | -3 |
| 1 | 2 | -1 | -3 |
| 2 | -3 | -4 | -4 |
| 3 | 4 | 0 | -4 |
| 4 | 2 | 2 | -4 |

The answer is `1 - (-4) = 5`.

**Time complexity of the improved approach:** O(n).

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The brute force is easy to trust, and is a good check for the formula. The formula needs one pass and no guessing, because the whole question reduces to "how low does the running total go?".

### Solution 28: Three Equal Parts by Sum

The brute force comes first.

```js
const assert = require('node:assert/strict');

function canSplitIntoThree(numbers) {
  const length = numbers.length;
  const prefix = [0]; // prefix[i] = total of the first i numbers
  for (let index = 0; index < length; index += 1) {
    prefix.push(prefix[index] + numbers[index]);
  }

  // The first part is numbers[0..first-1], the second numbers[first..second-1], the third the rest.
  for (let first = 1; first <= length - 2; first += 1) {
    for (let second = first + 1; second <= length - 1; second += 1) {
      const partOne = prefix[first];
      const partTwo = prefix[second] - prefix[first];
      const partThree = prefix[length] - prefix[second];
      if (partOne === partTwo && partTwo === partThree) {
        return true;
      }
    }
  }
  return false;
}

assert.equal(canSplitIntoThree([1, 2, 3, 0, 3]), true);
assert.equal(canSplitIntoThree([1, 1, 1, 1]), false);
assert.equal(canSplitIntoThree([0, 0, 0]), true);
assert.equal(canSplitIntoThree([1, 2]), false);
assert.equal(canSplitIntoThree([]), false);
assert.equal(canSplitIntoThree([2, -2, 2, -2, 2, -2]), true); // additional test: negatives
console.log('Solution 28: all tests passed (brute force)');
```

**Approach:** Try every pair of cut positions. Each part total is a prefix subtraction, so no part is re-added.

**Dry run:** `[1, 2, 3, 0, 3]`, `prefix = [0, 1, 3, 6, 6, 9]`.

| first | second | part one | part two | part three | equal? |
|---|---|---|---|---|---|
| 1 | 2 | 1 | 2 | 6 | no |
| 1 | 3 | 1 | 5 | 3 | no |
| 1 | 4 | 1 | 5 | 3 | no |
| 2 | 3 | 3 | 3 | 3 | yes, return `true` |

**Time complexity:** O(n²).

**Space complexity:** O(n) auxiliary for the table.

**Edge cases:** Fewer than three items: the loops do not run. All zeros. Negative numbers.

**Additional test:** `[2, -2, 2, -2, 2, -2]` has total 0 and splits as `[2, -2]` three times (asserted above).

#### Improved approach: reach the target twice in one pass

The grand total must be a multiple of 3, and each part must total `target = total / 3`. Scan with a running sum. The first part ends at the first time the sum equals `target`. After that, the second part ends the next time the sum equals `2 * target`. The scan stops one item early so the third part is never empty.

```js
const assert = require('node:assert/strict');

function canSplitIntoThree(numbers) {
  let total = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    total += numbers[index];
  }
  if (numbers.length < 3 || total % 3 !== 0) {
    return false;
  }

  const target = total / 3;
  let running = 0;
  let firstCutFound = false;
  for (let index = 0; index + 1 < numbers.length; index += 1) { // leave room for the third part
    running += numbers[index];
    if (!firstCutFound) {
      if (running === target) {
        firstCutFound = true;
      }
    } else if (running === 2 * target) {
      return true; // a later position, so the second part is not empty
    }
  }
  return false;
}

assert.equal(canSplitIntoThree([1, 2, 3, 0, 3]), true);
assert.equal(canSplitIntoThree([1, 1, 1, 1]), false);
assert.equal(canSplitIntoThree([0, 0, 0]), true);
assert.equal(canSplitIntoThree([1, 2]), false);
assert.equal(canSplitIntoThree([]), false);
assert.equal(canSplitIntoThree([2, -2, 2, -2, 2, -2]), true);
assert.equal(canSplitIntoThree([6, 0, 0]), false); // total 6, target 2 is never reached
console.log('Solution 28: all tests passed (one pass)');
```

**Dry run of the improved approach:** `[1, 2, 3, 0, 3]`, `total = 9`, `target = 3`.

| index | running | first cut found? | check | result |
|---|---|---|---|---|
| 0 | 1 | no | 1 equals 3? no | continue |
| 1 | 3 | no | 3 equals 3? yes | first cut found |
| 2 | 6 | yes | 6 equals 6? yes | return `true` |

The parts are `[1, 2]`, `[3]` and `[0, 3]`, a different split from the brute force's, and just as valid.

**Time complexity of the improved approach:** O(n).

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The one-pass version relies on a fact that is easy to miss: the earliest first cut never hurts, because it leaves the most room for the second cut. That is the reasoning to trust, and the brute force is a good way to test it.

### Solution 29: Smallest Left Part Below the Right

The brute force comes first.

```js
const assert = require('node:assert/strict');

function smallestLeftPart(numbers) {
  for (let leftLength = 1; leftLength < numbers.length; leftLength += 1) {
    let leftMax = -Infinity;
    for (let index = 0; index < leftLength; index += 1) {
      leftMax = Math.max(leftMax, numbers[index]);
    }
    let rightMin = Infinity;
    for (let index = leftLength; index < numbers.length; index += 1) {
      rightMin = Math.min(rightMin, numbers[index]);
    }
    if (leftMax <= rightMin) {
      return leftLength;
    }
  }
  return -1;
}

assert.equal(smallestLeftPart([5, 0, 3, 8, 6]), 3);
assert.equal(smallestLeftPart([1, 1, 1, 0, 6, 12]), 4);
assert.equal(smallestLeftPart([3, 2, 1]), -1);
assert.equal(smallestLeftPart([7]), -1);
assert.equal(smallestLeftPart([]), -1);
assert.equal(smallestLeftPart([1, 2]), 1); // additional test
console.log('Solution 29: all tests passed (brute force)');
```

**Approach:** For every left length, find the largest number on the left and the smallest on the right, and return the first length where the largest is not above the smallest.

**Dry run:** `[5, 0, 3, 8, 6]`.

| leftLength | left maximum | right minimum | works? |
|---|---|---|---|
| 1 | 5 | 0 | no |
| 2 | 5 | 3 | no |
| 3 | 5 | 6 | yes, return 3 |

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two numbers. A list in descending order has no valid cut. Equal values are allowed on both sides (`<=`).

**Additional test:** `[1, 2]` returns 1 (asserted above).

#### Improved approach: prefix maximum and suffix minimum

A maximum cannot be "undone", so a table cannot answer a range in the middle. But here only **prefixes** (the left part) and **suffixes** (the right part) are asked about, and those can be stored: `maxBefore[i]` is the largest of `numbers[0..i]` and `minAfter[i]` is the smallest of `numbers[i..end]`.

```js
const assert = require('node:assert/strict');

function smallestLeftPart(numbers) {
  const length = numbers.length;
  const maxBefore = []; // maxBefore[i] = largest of numbers[0] .. numbers[i]
  let highest = -Infinity;
  for (let index = 0; index < length; index += 1) {
    highest = Math.max(highest, numbers[index]);
    maxBefore.push(highest);
  }

  const minAfter = new Array(length); // minAfter[i] = smallest of numbers[i] .. numbers[length - 1]
  let lowest = Infinity;
  for (let index = length - 1; index >= 0; index -= 1) {
    lowest = Math.min(lowest, numbers[index]);
    minAfter[index] = lowest;
  }

  for (let leftLength = 1; leftLength < length; leftLength += 1) {
    if (maxBefore[leftLength - 1] <= minAfter[leftLength]) {
      return leftLength;
    }
  }
  return -1;
}

assert.equal(smallestLeftPart([5, 0, 3, 8, 6]), 3);
assert.equal(smallestLeftPart([1, 1, 1, 0, 6, 12]), 4);
assert.equal(smallestLeftPart([3, 2, 1]), -1);
assert.equal(smallestLeftPart([7]), -1);
assert.equal(smallestLeftPart([]), -1);
assert.equal(smallestLeftPart([1, 2]), 1);
console.log('Solution 29: all tests passed (prefix maximum, suffix minimum)');
```

**Dry run of the improved approach:** `[5, 0, 3, 8, 6]`. `maxBefore = 5, 5, 5, 8, 8` and `minAfter = 0, 0, 3, 6, 6`.

| leftLength | maxBefore[leftLength - 1] | minAfter[leftLength] | works? |
|---|---|---|---|
| 1 | 5 | 0 | no |
| 2 | 5 | 3 | no |
| 3 | 5 | 6 | yes, return 3 |

**Time complexity of the improved approach:** O(n), three passes.

**Space complexity of the improved approach:** O(n) auxiliary for the two tables.

**Trade-offs:** This is a "prefix" idea that does not subtract: it stores a running maximum from one end and a running minimum from the other. It works because the question compares a whole prefix with a whole suffix, never a range in the middle.

### Solution 30: Region Total Queries on a Grid

```js
const assert = require('node:assert/strict');

class GridSummer {
  constructor(grid) {
    const rows = grid.length;
    const columns = grid[0].length;
    // table[r][c] = total of the rectangle made of the first r rows and the first c columns
    this.table = [];
    for (let row = 0; row <= rows; row += 1) {
      this.table.push(new Array(columns + 1).fill(0)); // row 0 and column 0 stay 0
    }
    for (let row = 0; row < rows; row += 1) {
      for (let column = 0; column < columns; column += 1) {
        this.table[row + 1][column + 1] =
          grid[row][column] + this.table[row][column + 1] + this.table[row + 1][column] - this.table[row][column];
      }
    }
  }

  regionTotal(top, left, bottom, right) {
    const table = this.table;
    return table[bottom + 1][right + 1] - table[top][right + 1] - table[bottom + 1][left] + table[top][left];
  }
}

const forest = new GridSummer([[3, 0, 1, 4], [5, 6, 3, 2], [1, 2, 0, 1]]);
assert.equal(forest.regionTotal(0, 0, 2, 3), 28);
assert.equal(forest.regionTotal(1, 1, 2, 2), 11);
assert.equal(forest.regionTotal(2, 0, 2, 0), 1);
assert.equal(new GridSummer([[9]]).regionTotal(0, 0, 0, 0), 9);

// additional test: every rectangle of a generated grid matches adding the cells one by one
const grid = [];
for (let row = 0; row < 4; row += 1) {
  const line = [];
  for (let column = 0; column < 5; column += 1) {
    line.push((row * 5 + column * 3) % 7 - 3);
  }
  grid.push(line);
}
const summer = new GridSummer(grid);
for (let top = 0; top < 4; top += 1) {
  for (let bottom = top; bottom < 4; bottom += 1) {
    for (let left = 0; left < 5; left += 1) {
      for (let right = left; right < 5; right += 1) {
        let byHand = 0;
        for (let row = top; row <= bottom; row += 1) {
          for (let column = left; column <= right; column += 1) {
            byHand += grid[row][column];
          }
        }
        assert.equal(summer.regionTotal(top, left, bottom, right), byHand);
      }
    }
  }
}
console.log('Solution 30: all tests passed');
```

**Approach:** `table[r][c]` holds the total of the block from the top-left corner. Building a cell adds the cell, the block above it and the block to its left; those two blocks overlap, so the overlap is subtracted once. A region is the big block reaching its bottom-right corner, minus the strip above, minus the strip to the left, plus the corner that was removed twice.

**Dry run (building the table of `[[3, 0], [5, 6]]`, then the bottom row):**

| cell | formula | table value |
|---|---|---|
| (0, 0) | 3 + 0 + 0 - 0 | `table[1][1]` = 3 |
| (0, 1) | 0 + 0 + 3 - 0 | `table[1][2]` = 3 |
| (1, 0) | 5 + 3 + 0 - 0 | `table[2][1]` = 8 |
| (1, 1) | 6 + 3 + 8 - 3 | `table[2][2]` = 14 |

`regionTotal(1, 0, 1, 1)` is `table[2][2] - table[1][2] - table[2][0] + table[1][0] = 14 - 3 - 0 + 0 = 11`, which is `5 + 6`.

**Time complexity:** O(R * C) to build for `R` rows and `C` columns; each `regionTotal` call is O(1).

**Space complexity:** O((R + 1) * (C + 1)) for the stored table.

**Edge cases:** A single cell. A region touching the top or left edge reads the zero row or column. Negative cells work because only addition and subtraction are used.

**Additional test:** All 150 rectangles of a generated 4 by 5 grid, including negative cells, match a cell-by-cell total (asserted above).

### Solution 31: Subarrays That Add Up to K

The brute force comes first.

```js
const assert = require('node:assert/strict');

function countStretchesWithSum(changes, k) {
  let count = 0;
  for (let start = 0; start < changes.length; start += 1) {
    let sum = 0;
    for (let end = start; end < changes.length; end += 1) {
      sum += changes[end];
      if (sum === k) {
        count += 1;
      }
    }
  }
  return count;
}

assert.equal(countStretchesWithSum([3, -1, 2, 1, -3, 4], 3), 3);
assert.equal(countStretchesWithSum([2, -2, 5, -5], 0), 3);
assert.equal(countStretchesWithSum([], 0), 0);
assert.equal(countStretchesWithSum([1, -1, 0], 0), 3); // additional test: zeros and cancelling pairs
console.log('Solution 31: all tests passed (brute force)');
```

**Approach:** Fix a start, grow the end while keeping a running sum, and count each time the sum equals `k`. It checks every stretch.

**Dry run:** `[3, -1, 2, 1, -3, 4]`, `k = 3`.

| start | running sums as the end grows | matches |
|---|---|---|
| 0 | 3, 2, 4, 5, 2, 6 | 1 (the first) |
| 1 | -1, 1, 2, -1, 3 | 1 (the last) |
| 2 | 2, 3, 0, 4 | 1 |
| 3 | 1, -2, 2 | 0 |
| 4 | -3, 1 | 0 |
| 5 | 4 | 0 |

The total is 3.

**Time complexity:** O(n²) for `n` numbers.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list. A `k` that is never reached. Negative numbers, which are handled because every stretch is tried.

**Additional test:** `[1, -1, 0]` with `k = 0` has `[1, -1]`, `[0]` and the whole list (asserted above).

#### Improved approach: running sum and a Map

A stretch from prefix `a` to prefix `b` adds up to `k` when `prefixB - prefixA = k`. At each position, the number of valid starts is the number of earlier prefixes equal to `runningSum - k`.

```js
const assert = require('node:assert/strict');

function countStretchesWithSum(changes, k) {
  const seen = new Map(); // prefix value -> how many times it has appeared
  seen.set(0, 1); // the empty prefix
  let runningSum = 0;
  let count = 0;
  for (let index = 0; index < changes.length; index += 1) {
    runningSum += changes[index];
    count += seen.get(runningSum - k) || 0; // look up first ...
    seen.set(runningSum, (seen.get(runningSum) || 0) + 1); // ... store afterwards
  }
  return count;
}

assert.equal(countStretchesWithSum([3, -1, 2, 1, -3, 4], 3), 3);
assert.equal(countStretchesWithSum([2, -2, 5, -5], 0), 3);
assert.equal(countStretchesWithSum([], 0), 0);
assert.equal(countStretchesWithSum([1, -1, 0], 0), 3);
assert.equal(countStretchesWithSum([5], -5), 0);
console.log('Solution 31: all tests passed (running sum and Map)');
```

**Dry run of the improved approach:** `[3, -1, 2, 1, -3, 4]`, `k = 3`, the map starts as `{0: 1}`.

| Step | number | runningSum | needed (sum - 3) | times seen | count after |
|---|---|---|---|---|---|
| 1 | 3 | 3 | 0 | 1 | 1 |
| 2 | -1 | 2 | -1 | 0 | 1 |
| 3 | 2 | 4 | 1 | 0 | 1 |
| 4 | 1 | 5 | 2 | 1 | 2 |
| 5 | -3 | 2 | -1 | 0 | 2 |
| 6 | 4 | 6 | 3 | 1 | 3 |

**Time complexity of the improved approach:** O(n) on average, one lookup and one store per number.

**Space complexity of the improved approach:** O(n) auxiliary for the map.

**Trade-offs:** The map version gives the same count in one pass, and does not care about the signs of the numbers. It costs O(n) extra memory. The two details that matter are the seed `0 -> 1` and looking up before storing.

### Solution 32: Longest Subarray With Sum K

The brute force comes first.

```js
const assert = require('node:assert/strict');

function longestStretchWithSum(numbers, k) {
  let best = 0;
  for (let start = 0; start < numbers.length; start += 1) {
    let sum = 0;
    for (let end = start; end < numbers.length; end += 1) {
      sum += numbers[end];
      if (sum === k && end - start + 1 > best) {
        best = end - start + 1;
      }
    }
  }
  return best;
}

assert.equal(longestStretchWithSum([1, -1, 5, -2, 3], 3), 4);
assert.equal(longestStretchWithSum([-2, -1, 2, 1], 1), 2);
assert.equal(longestStretchWithSum([1, 2], 10), 0);
assert.equal(longestStretchWithSum([0, 0, 0], 0), 3); // additional test: zeros
console.log('Solution 32: all tests passed (brute force)');
```

**Approach:** Check every stretch with a running sum and remember the longest match.

**Dry run:** `[1, -1, 5, -2, 3]`, `k = 3`.

| start | running sums | longest match from this start |
|---|---|---|
| 0 | 1, 0, 5, 3, 6 | length 4 |
| 1 | -1, 4, 2, 5 | none |
| 2 | 5, 3, 6 | length 2 |
| 3 | -2, 1 | none |
| 4 | 3 | length 1 |

The best is 4.

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No match returns 0. A single number equal to `k` returns 1.

**Additional test:** `[0, 0, 0]` with `k = 0` returns 3 (asserted above).

#### Improved approach: remember the first position of each prefix value

```js
const assert = require('node:assert/strict');

function longestStretchWithSum(numbers, k) {
  const firstPosition = new Map(); // prefix value -> the smallest count of numbers that gave it
  firstPosition.set(0, 0); // the empty prefix: zero numbers added
  let runningSum = 0;
  let best = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    runningSum += numbers[index];
    const count = index + 1; // how many numbers have been added
    if (firstPosition.has(runningSum - k)) {
      best = Math.max(best, count - firstPosition.get(runningSum - k));
    }
    if (!firstPosition.has(runningSum)) {
      firstPosition.set(runningSum, count); // keep the earliest: it gives the longest stretch
    }
  }
  return best;
}

assert.equal(longestStretchWithSum([1, -1, 5, -2, 3], 3), 4);
assert.equal(longestStretchWithSum([-2, -1, 2, 1], 1), 2);
assert.equal(longestStretchWithSum([1, 2], 10), 0);
assert.equal(longestStretchWithSum([0, 0, 0], 0), 3);
assert.equal(longestStretchWithSum([5], 5), 1);
assert.equal(longestStretchWithSum([], 0), 0);
console.log('Solution 32: all tests passed (first positions)');
```

**Dry run of the improved approach:** `[1, -1, 5, -2, 3]`, `k = 3`, the map starts as `{0: 0}`.

| count | runningSum | needed | stored position | length | best | map change |
|---|---|---|---|---|---|---|
| 1 | 1 | -2 | none | | 0 | add 1 at 1 |
| 2 | 0 | -3 | none | | 0 | 0 already stored, keep 0 |
| 3 | 5 | 2 | none | | 0 | add 5 at 3 |
| 4 | 3 | 0 | 0 | 4 - 0 = 4 | 4 | add 3 at 4 |
| 5 | 6 | 3 | 4 | 5 - 4 = 1 | 4 | add 6 at 5 |

**Time complexity of the improved approach:** O(n) on average.

**Space complexity of the improved approach:** O(n) auxiliary.

**Trade-offs:** Compare with Problem 31: there the map stores **counts** (how many starts), here it stores **positions** (how far back a start is). The line `if (!firstPosition.has(runningSum))` is the whole difference between "longest" and "shortest".

### Solution 33: Shortest Subarray With Sum K

The brute force comes first.

```js
const assert = require('node:assert/strict');

function shortestStretchWithSum(numbers, k) {
  let best = 0; // 0 means "none found yet"
  for (let start = 0; start < numbers.length; start += 1) {
    let sum = 0;
    for (let end = start; end < numbers.length; end += 1) {
      sum += numbers[end];
      const length = end - start + 1;
      if (sum === k && (best === 0 || length < best)) {
        best = length;
      }
    }
  }
  return best;
}

assert.equal(shortestStretchWithSum([4, -3, 2, 1], 3), 2);
assert.equal(shortestStretchWithSum([5], 5), 1);
assert.equal(shortestStretchWithSum([1, 2], 9), 0);
assert.equal(shortestStretchWithSum([0, 0, 0], 0), 1); // additional test: a single zero is enough
console.log('Solution 33: all tests passed (brute force)');
```

**Approach:** Check every stretch and keep the smallest length among the ones that add up to `k`.

**Dry run:** `[4, -3, 2, 1]`, `k = 3`.

| start | running sums | matches (length) |
|---|---|---|
| 0 | 4, 1, 3, 4 | 3 |
| 1 | -3, -1, 0 | none |
| 2 | 2, 3 | 2 |
| 3 | 1 | none |

The smallest is 2.

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No match returns 0. When `k` is 0 a single `0` is a stretch of length 1.

**Additional test:** `[0, 0, 0]` with `k = 0` returns 1 (asserted above).

#### Improved approach: remember the latest position of each prefix value

```js
const assert = require('node:assert/strict');

function shortestStretchWithSum(numbers, k) {
  const latestPosition = new Map(); // prefix value -> the largest count of numbers that gave it
  latestPosition.set(0, 0);
  let runningSum = 0;
  let best = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    runningSum += numbers[index];
    const count = index + 1;
    if (latestPosition.has(runningSum - k)) {
      const length = count - latestPosition.get(runningSum - k);
      if (best === 0 || length < best) {
        best = length;
      }
    }
    latestPosition.set(runningSum, count); // overwrite: the latest start gives the shortest stretch
  }
  return best;
}

assert.equal(shortestStretchWithSum([4, -3, 2, 1], 3), 2);
assert.equal(shortestStretchWithSum([5], 5), 1);
assert.equal(shortestStretchWithSum([1, 2], 9), 0);
assert.equal(shortestStretchWithSum([0, 0, 0], 0), 1);
assert.equal(shortestStretchWithSum([1, 2], 3), 2);
assert.equal(shortestStretchWithSum([], 0), 0);
console.log('Solution 33: all tests passed (latest positions)');
```

**Dry run of the improved approach:** `[4, -3, 2, 1]`, `k = 3`, the map starts as `{0: 0}`.

| count | runningSum | needed | stored position | length | best | map after |
|---|---|---|---|---|---|---|
| 1 | 4 | 1 | none | | 0 | 0:0, 4:1 |
| 2 | 1 | -2 | none | | 0 | 0:0, 4:1, 1:2 |
| 3 | 3 | 0 | 0 | 3 | 3 | 0:0, 4:1, 1:2, 3:3 |
| 4 | 4 | 1 | 2 | 2 | 2 | 4 now at 4 |

**Time complexity of the improved approach:** O(n) on average.

**Space complexity of the improved approach:** O(n) auxiliary.

**Trade-offs:** The only change from Problem 32 is the store line: the map is overwritten every time. The lookup still happens first, so a prefix never pairs with itself, which matters when `k` is 0.

### Solution 34: Subarrays Divisible by K

The brute force comes first.

```js
const assert = require('node:assert/strict');

function countStretchesDivisibleBy(numbers, k) {
  let count = 0;
  for (let start = 0; start < numbers.length; start += 1) {
    let sum = 0;
    for (let end = start; end < numbers.length; end += 1) {
      sum += numbers[end];
      if (((sum % k) + k) % k === 0) {
        count += 1;
      }
    }
  }
  return count;
}

assert.equal(countStretchesDivisibleBy([4, 5, 0, -2, -3, 1], 5), 7);
assert.equal(countStretchesDivisibleBy([5], 9), 0);
assert.equal(countStretchesDivisibleBy([-1, 2, 9], 2), 2);
assert.equal(countStretchesDivisibleBy([1, 2, 3], 1), 6); // additional test: everything is divisible by 1
console.log('Solution 34: all tests passed (brute force)');
```

**Approach:** Check every stretch's total with a normalised remainder test.

**Dry run:** `[4, 5, 0, -2, -3, 1]`, `k = 5`.

| start | running sums | divisible by 5 |
|---|---|---|
| 0 | 4, 9, 9, 7, 4, 5 | 1 |
| 1 | 5, 5, 3, 0, 1 | 3 |
| 2 | 0, -2, -5, -4 | 2 |
| 3 | -2, -5, -4 | 1 |
| 4 | -3, -2 | 0 |
| 5 | 1 | 0 |

The total is 7.

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Negative totals: `-5 % 5` is `-0`, which `=== 0` accepts, and `((-2 % 5) + 5) % 5` is 3. A list with no matching stretch.

**Additional test:** With `k = 1` every one of the six stretches of `[1, 2, 3]` counts (asserted above).

#### Improved approach: equal remainders of running sums

If two prefix sums leave the same remainder, the numbers between them add up to a multiple of `k`. So count, for each prefix, how many earlier prefixes had the same remainder.

```js
const assert = require('node:assert/strict');

function countStretchesDivisibleBy(numbers, k) {
  const remainderCounts = new Map(); // remainder of a prefix sum -> how many prefixes have it
  remainderCounts.set(0, 1); // the empty prefix has remainder 0
  let runningSum = 0;
  let count = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    runningSum += numbers[index];
    const remainder = ((runningSum % k) + k) % k; // never negative
    count += remainderCounts.get(remainder) || 0;
    remainderCounts.set(remainder, (remainderCounts.get(remainder) || 0) + 1);
  }
  return count;
}

assert.equal(countStretchesDivisibleBy([4, 5, 0, -2, -3, 1], 5), 7);
assert.equal(countStretchesDivisibleBy([5], 9), 0);
assert.equal(countStretchesDivisibleBy([-1, 2, 9], 2), 2);
assert.equal(countStretchesDivisibleBy([1, 2, 3], 1), 6);
assert.equal(countStretchesDivisibleBy([-3, -3], 3), 3);
assert.equal(countStretchesDivisibleBy([], 4), 0);
console.log('Solution 34: all tests passed (remainder counts)');
```

**Dry run of the improved approach:** `[4, 5, 0, -2, -3, 1]`, `k = 5`, the map starts as `{0: 1}`.

| Step | number | runningSum | remainder | earlier with this remainder | count after |
|---|---|---|---|---|---|
| 1 | 4 | 4 | 4 | 0 | 0 |
| 2 | 5 | 9 | 4 | 1 | 1 |
| 3 | 0 | 9 | 4 | 2 | 3 |
| 4 | -2 | 7 | 2 | 0 | 3 |
| 5 | -3 | 4 | 4 | 3 | 6 |
| 6 | 1 | 5 | 0 | 1 | 7 |

**Time complexity of the improved approach:** O(n) on average.

**Space complexity of the improved approach:** O(min(n, k)) auxiliary, because there are at most `k` different remainders.

**Trade-offs:** The key is the remainder, not the sum, so the map stays small when `k` is small. Forgetting to normalise would put `-2` and `3` in different slots even though they are the same remainder class.

### Solution 35: Longest Balanced Binary Stretch

The brute force comes first.

```js
const assert = require('node:assert/strict');

function longestBalancedStretch(bits) {
  let best = 0;
  for (let start = 0; start < bits.length; start += 1) {
    let balance = 0; // ones count +1, zeros count -1
    for (let end = start; end < bits.length; end += 1) {
      balance += bits[end] === 1 ? 1 : -1;
      if (balance === 0 && end - start + 1 > best) {
        best = end - start + 1;
      }
    }
  }
  return best;
}

assert.equal(longestBalancedStretch([0, 0, 1, 0, 0, 0, 1, 1]), 6);
assert.equal(longestBalancedStretch([0, 1, 0]), 2);
assert.equal(longestBalancedStretch([1, 1, 1]), 0);
assert.equal(longestBalancedStretch([]), 0);
assert.equal(longestBalancedStretch([1, 0, 1, 0]), 4); // additional test: the whole list
console.log('Solution 35: all tests passed (brute force)');
```

**Approach:** For every start, keep a balance (`+1` for a one, `-1` for a zero) and remember the longest stretch where the balance returns to 0.

**Dry run:** `[0, 0, 1, 0, 0, 0, 1, 1]`.

| start | balances as the end grows | balanced lengths |
|---|---|---|
| 0 | -1, -2, -1, -2, -3, -4, -3, -2 | none |
| 1 | -1, 0, -1, -2, -3, -2, -1 | 2 |
| 2 | 1, 0, -1, -2, -1, 0 | 2 and 6 |
| 3 | -1, -2, -3, -2, -1 | none |
| 4 | -1, -2, -1, 0 | 4 |
| 5 to 7 | no balance of 0 after a length of 2 | at most 2 |

The best is 6.

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** All ones or all zeros give 0. An empty list gives 0.

**Additional test:** `[1, 0, 1, 0]` is balanced as a whole, so 4 (asserted above).

#### Improved approach: `+1` / `-1` and the first position of each running sum

```js
const assert = require('node:assert/strict');

function longestBalancedStretch(bits) {
  const firstPosition = new Map(); // running balance -> the first count at which it appeared
  firstPosition.set(0, 0);
  let balance = 0;
  let best = 0;
  for (let index = 0; index < bits.length; index += 1) {
    balance += bits[index] === 1 ? 1 : -1;
    const count = index + 1;
    if (firstPosition.has(balance)) {
      best = Math.max(best, count - firstPosition.get(balance)); // same balance: the part between is balanced
    } else {
      firstPosition.set(balance, count);
    }
  }
  return best;
}

assert.equal(longestBalancedStretch([0, 0, 1, 0, 0, 0, 1, 1]), 6);
assert.equal(longestBalancedStretch([0, 1, 0]), 2);
assert.equal(longestBalancedStretch([1, 1, 1]), 0);
assert.equal(longestBalancedStretch([]), 0);
assert.equal(longestBalancedStretch([1, 0, 1, 0]), 4);
console.log('Solution 35: all tests passed (first positions)');
```

**Dry run of the improved approach:** `[0, 0, 1, 0, 0, 0, 1, 1]`, the map starts as `{0: 0}`.

| count | item | balance | stored position | length | best |
|---|---|---|---|---|---|
| 1 | 0 | -1 | none, store 1 | | 0 |
| 2 | 0 | -2 | none, store 2 | | 0 |
| 3 | 1 | -1 | 1 | 2 | 2 |
| 4 | 0 | -2 | 2 | 2 | 2 |
| 5 | 0 | -3 | none, store 5 | | 2 |
| 6 | 0 | -4 | none, store 6 | | 2 |
| 7 | 1 | -3 | 5 | 2 | 2 |
| 8 | 1 | -2 | 2 | 6 | 6 |

**Time complexity of the improved approach:** O(n) on average.

**Space complexity of the improved approach:** O(n) auxiliary.

**Trade-offs:** Mapping `0` to `-1` turns "equal counts" into "sum 0", so the longest-with-sum-`k` idea from Problem 32 applies directly with `k = 0`. The balance has the same parity (odd or even) as the number of items added so far, so two equal balances are an even distance apart, which is why the answer is always even.

### Solution 36: Matrix Block Sum

The brute force comes first.

```js
const assert = require('node:assert/strict');

function blockSums(grid, radius) {
  const rows = grid.length;
  const result = [];
  for (let row = 0; row < rows; row += 1) {
    const line = [];
    for (let column = 0; column < grid[row].length; column += 1) {
      let total = 0;
      const bottom = Math.min(rows - 1, row + radius);
      const right = Math.min(grid[row].length - 1, column + radius);
      for (let r = Math.max(0, row - radius); r <= bottom; r += 1) {
        for (let c = Math.max(0, column - radius); c <= right; c += 1) {
          total += grid[r][c];
        }
      }
      line.push(total);
    }
    result.push(line);
  }
  return result;
}

const grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
assert.deepEqual(blockSums(grid, 1), [[12, 21, 16], [27, 45, 33], [24, 39, 28]]);
assert.deepEqual(blockSums(grid, 0), grid);
assert.deepEqual(blockSums([], 3), []);
assert.deepEqual(blockSums([[5, -2]], 1), [[3, 3]]); // additional test: one row, a negative number
console.log('Solution 36: all tests passed (brute force)');
```

**Approach:** For each cell, clamp the block to the grid and add its cells one by one.

**Dry run:** The top-left cell of the 3 by 3 grid, `radius = 1`.

| Step | what is added | total |
|---|---|---|
| rows 0 to 1, columns 0 to 1 | `grid[0][0]` = 1 | 1 |
| | `grid[0][1]` = 2 | 3 |
| | `grid[1][0]` = 4 | 7 |
| | `grid[1][1]` = 5 | 12 |

**Time complexity:** O(R * C * min(R, radius) * min(C, radius)) for `R` rows and `C` columns.

**Space complexity:** O(1) auxiliary besides the result grid.

**Edge cases:** An empty grid has no rows to visit. A radius larger than the grid just clamps to the whole grid.

**Additional test:** `[[5, -2]]` with radius 1 gives `[[3, 3]]` (asserted above).

#### Improved approach: 2D prefix table with clamped corners

```js
const assert = require('node:assert/strict');

function blockSums(grid, radius) {
  const rows = grid.length;
  if (rows === 0) {
    return [];
  }
  const columns = grid[0].length;
  // table[r][c] = total of the first r rows and first c columns
  const table = [];
  for (let row = 0; row <= rows; row += 1) {
    table.push(new Array(columns + 1).fill(0));
  }
  for (let row = 0; row < rows; row += 1) {
    for (let column = 0; column < columns; column += 1) {
      table[row + 1][column + 1] =
        grid[row][column] + table[row][column + 1] + table[row + 1][column] - table[row][column];
    }
  }

  const result = [];
  for (let row = 0; row < rows; row += 1) {
    const line = [];
    const top = Math.max(0, row - radius);
    const bottom = Math.min(rows - 1, row + radius);
    for (let column = 0; column < columns; column += 1) {
      const left = Math.max(0, column - radius);
      const right = Math.min(columns - 1, column + radius);
      line.push(table[bottom + 1][right + 1] - table[top][right + 1] - table[bottom + 1][left] + table[top][left]);
    }
    result.push(line);
  }
  return result;
}

const grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
assert.deepEqual(blockSums(grid, 1), [[12, 21, 16], [27, 45, 33], [24, 39, 28]]);
assert.deepEqual(blockSums(grid, 0), grid);
assert.deepEqual(blockSums(grid, 300), [[45, 45, 45], [45, 45, 45], [45, 45, 45]]);
assert.deepEqual(blockSums([], 3), []);
assert.deepEqual(blockSums([[5, -2]], 1), [[3, 3]]);
console.log('Solution 36: all tests passed (2D table)');
```

**Dry run of the improved approach:** The table of the 3 by 3 grid has rows `0 0 0 0`, `0 1 3 6`, `0 5 12 21`, `0 12 27 45`.

| Cell | top, bottom, left, right | reads | block total |
|---|---|---|---|
| (0, 0) | 0, 1, 0, 1 | `12 - 0 - 0 + 0` | 12 |
| (1, 1) | 0, 2, 0, 2 | `45 - 0 - 0 + 0` | 45 |
| (2, 2) | 1, 2, 1, 2 | `45 - 6 - 12 + 1` | 28 |

**Time complexity of the improved approach:** O(R * C), whatever the radius.

**Space complexity of the improved approach:** O((R + 1) * (C + 1)) for the table, plus the result.

**Trade-offs:** The brute force is shorter and fine for a tiny radius. The table costs extra memory but makes the cost of a block independent of its size. Clamping is the only new detail: without it the corners would point outside the table.

### Solution 37: Can the Shuttle Carry Everyone

The brute force comes first.

```js
const assert = require('node:assert/strict');

function canCarryAll(trips, capacity) {
  let lastStop = 0;
  for (const trip of trips) {
    lastStop = Math.max(lastStop, trip[2]);
  }
  for (let stop = 0; stop <= lastStop; stop += 1) {
    let onBoard = 0;
    for (const trip of trips) {
      if (trip[1] <= stop && stop < trip[2]) {
        onBoard += trip[0]; // on board from `from` up to, but not including, `to`
      }
    }
    if (onBoard > capacity) {
      return false;
    }
  }
  return true;
}

assert.equal(canCarryAll([[2, 1, 5], [3, 3, 7]], 4), false);
assert.equal(canCarryAll([[2, 1, 5], [3, 5, 7]], 3), true);
assert.equal(canCarryAll([], 0), true);
assert.equal(canCarryAll([[4, 0, 1]], 3), false); // additional test: one big group at the first stop
console.log('Solution 37: all tests passed (brute force)');
```

**Approach:** For every stop, add the passengers of every booking that covers it, and compare with the capacity.

**Dry run:** `[[2, 1, 5], [3, 3, 7]]`, capacity 4.

| stop | bookings covering it | onBoard | fits? |
|---|---|---|---|
| 0 | none | 0 | yes |
| 1 to 2 | the first | 2 | yes |
| 3 | both | 5 | no, return `false` |

**Time complexity:** O(S * t) for `S` stops (the largest `to`) and `t` bookings.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No bookings is always fine. A booking that ends at stop `to` is not counted at `to`.

**Additional test:** `[[4, 0, 1]]` with capacity 3 is `false` (asserted above).

#### Improved approach: difference array, minus note at `to`

```js
const assert = require('node:assert/strict');

function canCarryAll(trips, capacity) {
  let lastStop = 0;
  for (const trip of trips) {
    lastStop = Math.max(lastStop, trip[2]);
  }
  const change = new Array(lastStop + 1).fill(0); // change[stop] = people getting on minus people getting off
  for (const trip of trips) {
    change[trip[1]] += trip[0];
    change[trip[2]] -= trip[0]; // gone at `to` itself, so the note goes at `to`, not `to + 1`
  }
  let onBoard = 0;
  for (let stop = 0; stop <= lastStop; stop += 1) {
    onBoard += change[stop];
    if (onBoard > capacity) {
      return false;
    }
  }
  return true;
}

assert.equal(canCarryAll([[2, 1, 5], [3, 3, 7]], 4), false);
assert.equal(canCarryAll([[2, 1, 5], [3, 3, 7]], 5), true);
assert.equal(canCarryAll([[2, 1, 5], [3, 5, 7]], 3), true);
assert.equal(canCarryAll([], 0), true);
assert.equal(canCarryAll([[4, 0, 1]], 3), false);
console.log('Solution 37: all tests passed (difference array)');
```

**Dry run of the improved approach:** `[[2, 1, 5], [3, 3, 7]]`, capacity 5. The array `change` is `[0, 2, 0, 3, 0, -2, 0, -3]`.

| stop | change | onBoard |
|---|---|---|
| 0 | 0 | 0 |
| 1 | +2 | 2 |
| 2 | 0 | 2 |
| 3 | +3 | 5 |
| 4 | 0 | 5 |
| 5 | -2 | 3 |
| 6 to 7 | 0, -3 | 3, 0 |

The peak is 5, so with capacity 5 the answer is `true`.

**Time complexity of the improved approach:** O(t + S).

**Space complexity of the improved approach:** O(S) for the `change` array.

**Trade-offs:** With an included end (Problem 24) the minus goes at `right + 1`. With an excluded end the same idea puts it at `to`. The rule is "put the minus at the first position that no longer has the group". Both are the same difference array.

### Solution 38: Items That Fit Each Budget

The brute force comes first.

```js
const assert = require('node:assert/strict');

function itemsWithinBudgets(prices, budgets) {
  const sorted = prices.slice().sort((a, b) => a - b); // a sorted copy; the caller's array stays as it was
  const counts = [];
  for (const budget of budgets) {
    let remaining = budget;
    let bought = 0;
    while (bought < sorted.length && sorted[bought] <= remaining) {
      remaining -= sorted[bought];
      bought += 1;
    }
    counts.push(bought);
  }
  return counts;
}

const prices = [5, 2, 8, 1];
assert.deepEqual(itemsWithinBudgets(prices, [3, 8, 100, 0]), [2, 3, 4, 0]);
assert.deepEqual(prices, [5, 2, 8, 1]);
assert.deepEqual(itemsWithinBudgets([], [5]), [0]);
assert.deepEqual(itemsWithinBudgets([4, 4], [7, 8]), [1, 2]); // additional test: equal prices
console.log('Solution 38: all tests passed (brute force)');
```

**Approach:** Sort a copy, then for each budget buy the cheapest item again and again until the next one does not fit.

**Dry run:** Sorted `[1, 2, 5, 8]`, budget 8.

| bought | next price | remaining after buying |
|---|---|---|
| 0 | 1 | 7 |
| 1 | 2 | 5 |
| 2 | 5 | 0 |
| 3 | 8 | does not fit, stop with 3 |

**Time complexity:** O(n log n + q * n) for `n` prices and `q` budgets.

**Space complexity:** O(n) auxiliary for the sorted copy, plus the answers.

**Edge cases:** No prices gives 0 for every budget. A budget of 0 buys nothing because every price is at least 1.

**Additional test:** `[4, 4]` with budgets 7 and 8 gives `[1, 2]` (asserted above).

#### Improved approach: prefix totals and binary search

```js
const assert = require('node:assert/strict');

function itemsWithinBudgets(prices, budgets) {
  const sorted = prices.slice().sort((a, b) => a - b);
  const prefix = [0]; // prefix[c] = cost of the c cheapest items; it only goes up
  for (let index = 0; index < sorted.length; index += 1) {
    prefix.push(prefix[index] + sorted[index]);
  }

  const counts = [];
  for (const budget of budgets) {
    let low = 0; // a count that is known to fit
    let high = sorted.length; // the largest count that might fit
    while (low < high) {
      const middle = Math.floor((low + high + 1) / 2); // rounding up so that `low` always moves
      if (prefix[middle] <= budget) {
        low = middle;
      } else {
        high = middle - 1;
      }
    }
    counts.push(low);
  }
  return counts;
}

assert.deepEqual(itemsWithinBudgets([5, 2, 8, 1], [3, 8, 100, 0]), [2, 3, 4, 0]);
assert.deepEqual(itemsWithinBudgets([], [5]), [0]);
assert.deepEqual(itemsWithinBudgets([4, 4], [7, 8]), [1, 2]);
assert.deepEqual(itemsWithinBudgets([3], [2, 3]), [0, 1]);
console.log('Solution 38: all tests passed (prefix and binary search)');
```

**Dry run of the improved approach:** `prefix = [0, 1, 3, 8, 16]`, budget 8.

| low | high | middle | `prefix[middle]` | action |
|---|---|---|---|---|
| 0 | 4 | 2 | 3 | fits, `low = 2` |
| 2 | 4 | 3 | 8 | fits, `low = 3` |
| 3 | 4 | 4 | 16 | too much, `high = 3` |

`low` equals `high`, so the answer is 3.

**Time complexity of the improved approach:** O(n log n + q log n). The sort dominates the building.

**Space complexity of the improved approach:** O(n) auxiliary.

**Trade-offs:** The prefix table only ever grows because prices are positive; with zero or negative prices it would not be sorted and binary search would be wrong. For few budgets the simple loop is as good.

### Solution 39: Find an Obstacle-Free Square

The brute force comes first.

```js
const assert = require('node:assert/strict');

function findFreeSquare(grid, side) {
  const rows = grid.length;
  for (let top = 0; top + side <= rows; top += 1) {
    for (let left = 0; left + side <= grid[top].length; left += 1) {
      let rocks = 0;
      for (let row = top; row < top + side; row += 1) {
        for (let column = left; column < left + side; column += 1) {
          rocks += grid[row][column];
        }
      }
      if (rocks === 0) {
        return [top, left];
      }
    }
  }
  return null;
}

const field = [[0, 1, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]];
assert.deepEqual(findFreeSquare(field, 2), [0, 2]);
assert.equal(findFreeSquare(field, 3), null);
assert.equal(findFreeSquare([[1]], 1), null);
assert.equal(findFreeSquare(field, 4), null); // additional test: the square does not fit
console.log('Solution 39: all tests passed (brute force)');
```

**Approach:** For each top-left corner where a square fits, add up its cells; stop at the first total of 0.

**Dry run:** `field`, `side = 2`.

| corner | cells added | rocks |
|---|---|---|
| (0, 0) | 0, 1, 0, 0 | 1 |
| (0, 1) | 1, 0, 0, 0 | 1 |
| (0, 2) | 0, 0, 0, 0 | 0, return `[0, 2]` |

**Time complexity:** O(R * C * side²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty grid, or a square larger than the grid, never enters the loops and gives `null`.

**Additional test:** `side = 4` is larger than the 3 rows, so the answer is `null` (asserted above).

#### Improved approach: a 2D table of rock counts

```js
const assert = require('node:assert/strict');

function findFreeSquare(grid, side) {
  const rows = grid.length;
  if (rows === 0) {
    return null;
  }
  const columns = grid[0].length;
  const rocks = []; // rocks[r][c] = rocks among the first r rows and first c columns
  for (let row = 0; row <= rows; row += 1) {
    rocks.push(new Array(columns + 1).fill(0));
  }
  for (let row = 0; row < rows; row += 1) {
    for (let column = 0; column < columns; column += 1) {
      rocks[row + 1][column + 1] =
        grid[row][column] + rocks[row][column + 1] + rocks[row + 1][column] - rocks[row][column];
    }
  }

  for (let top = 0; top + side <= rows; top += 1) {
    for (let left = 0; left + side <= columns; left += 1) {
      const bottom = top + side; // one past the last row of the square
      const right = left + side;
      if (rocks[bottom][right] - rocks[top][right] - rocks[bottom][left] + rocks[top][left] === 0) {
        return [top, left];
      }
    }
  }
  return null;
}

const field = [[0, 1, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]];
assert.deepEqual(findFreeSquare(field, 2), [0, 2]);
assert.equal(findFreeSquare(field, 3), null);
assert.deepEqual(findFreeSquare(field, 1), [0, 0]);
assert.equal(findFreeSquare([[1]], 1), null);
assert.equal(findFreeSquare([], 1), null);
console.log('Solution 39: all tests passed (2D table)');
```

**Dry run of the improved approach:** The table `rocks` has rows `0 0 0 0 0`, `0 0 1 1 1`, `0 0 1 1 1`, `0 1 2 2 2`; `side = 2`.

| corner | reads | rocks in the square |
|---|---|---|
| (0, 0) | `rocks[2][2] - rocks[0][2] - rocks[2][0] + rocks[0][0]` = `1 - 0 - 0 + 0` | 1 |
| (0, 1) | `rocks[2][3] - rocks[0][3] - rocks[2][1] + rocks[0][1]` = `1 - 0 - 0 + 0` | 1 |
| (0, 2) | `rocks[2][4] - rocks[0][4] - rocks[2][2] + rocks[0][2]` = `1 - 0 - 1 + 0` | 0, return `[0, 2]` |

**Time complexity of the improved approach:** O(R * C) to build and to scan.

**Space complexity of the improved approach:** O(R * C) for the table.

**Trade-offs:** One table serves any `side`, so it pays off when the question is asked for many sizes. For a single small square the direct count is simpler.

### Solution 40: Product of the Last K Numbers

The brute force comes first.

```js
const assert = require('node:assert/strict');

class LastKProduct {
  constructor() {
    this.numbers = [];
  }

  add(number) {
    this.numbers.push(number);
  }

  productOfLast(k) {
    let product = 1;
    for (let index = this.numbers.length - k; index < this.numbers.length; index += 1) {
      product *= this.numbers[index];
    }
    return product;
  }
}

const stream = new LastKProduct();
for (const number of [3, 0, 2, 5, 4]) {
  stream.add(number);
}
assert.equal(stream.productOfLast(2), 20);
assert.equal(stream.productOfLast(3), 40);
assert.equal(stream.productOfLast(4), 0);
stream.add(8);
assert.equal(stream.productOfLast(2), 32); // additional test: a question after one more number
console.log('Solution 40: all tests passed (brute force)');
```

**Approach:** Store every number and multiply the last `k` on demand.

**Dry run:** After adding `3, 0, 2, 5, 4`, call `productOfLast(3)`.

| index | `numbers[index]` | product |
|---|---|---|
| start | | 1 |
| 2 | 2 | 2 |
| 3 | 5 | 10 |
| 4 | 4 | 40 |

**Time complexity:** O(1) per `add`, O(k) per question.

**Space complexity:** O(n) for the stored numbers.

**Edge cases:** A zero among the last `k` numbers makes the product 0 with no special code.

**Additional test:** After `add(8)`, the last two numbers are `4` and `8`, product 32 (asserted above).

#### Improved approach: prefix products that restart on a zero

```js
const assert = require('node:assert/strict');

class LastKProduct {
  constructor() {
    this.products = [1]; // products[i] = product of the numbers added since the last zero, first i of them
  }

  add(number) {
    if (number === 0) {
      this.products = [1]; // a zero cannot be divided out, so start over
    } else {
      this.products.push(this.products[this.products.length - 1] * number);
    }
  }

  productOfLast(k) {
    const products = this.products;
    if (k >= products.length) {
      return 0; // the last k numbers reach back past a zero
    }
    return products[products.length - 1] / products[products.length - 1 - k];
  }
}

const stream = new LastKProduct();
for (const number of [3, 0, 2, 5, 4]) {
  stream.add(number);
}
assert.equal(stream.productOfLast(2), 20);
assert.equal(stream.productOfLast(3), 40);
assert.equal(stream.productOfLast(4), 0);
assert.equal(stream.productOfLast(5), 0);
stream.add(8);
assert.equal(stream.productOfLast(2), 32);
const onlyZero = new LastKProduct();
onlyZero.add(0);
assert.equal(onlyZero.productOfLast(1), 0);
console.log('Solution 40: all tests passed (prefix products)');
```

**Dry run of the improved approach:** Adding `3, 0, 2, 5, 4`.

| after adding | `products` |
|---|---|
| 3 | `[1, 3]` |
| 0 | `[1]` (restart) |
| 2 | `[1, 2]` |
| 5 | `[1, 2, 10]` |
| 4 | `[1, 2, 10, 40]` |

`productOfLast(2)` is `products[3] / products[1] = 40 / 2 = 20`. `productOfLast(4)`: `4 >= 4`, so the answer is 0.

**Time complexity of the improved approach:** O(1) per `add` and per question.

**Space complexity of the improved approach:** O(n) for the table.

**Trade-offs:** Each question costs one division instead of `k` multiplications. This relies on the guarantee that products stay small, because a product that overflows safe integers would make the division inexact.

### Solution 41: Longest Winning Stretch

The brute force comes first.

```js
const assert = require('node:assert/strict');

function longestWinningStretch(results) {
  let best = 0;
  for (let start = 0; start < results.length; start += 1) {
    let balance = 0; // wins minus losses from `start` to `end`
    for (let end = start; end < results.length; end += 1) {
      balance += results[end] === 'W' ? 1 : -1;
      if (balance > 0 && end - start + 1 > best) {
        best = end - start + 1;
      }
    }
  }
  return best;
}

assert.equal(longestWinningStretch('LWLWWLLW'), 7);
assert.equal(longestWinningStretch('LLL'), 0);
assert.equal(longestWinningStretch(''), 0);
assert.equal(longestWinningStretch('LLWLW'), 3); // additional test: the winning part sits in the middle
console.log('Solution 41: all tests passed (brute force)');
```

**Approach:** From every start keep the balance of wins minus losses and remember the longest stretch where it is above 0.

**Dry run:** `"LLWLW"`.

| start | balance as the end grows | winning lengths |
|---|---|---|
| 0 | -1, -2, -1, -2, -1 | none |
| 1 | -1, 0, -1, 0 | none |
| 2 | 1, 0, 1 | 1 and 3 |
| 3 | -1, 0 | none |
| 4 | 1 | 1 |

The best is 3.

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty string and all losses give 0. A tie is not a win.

**Additional test:** `"LLWLW"` gives 3, from `W L W` (asserted above).

#### Improved approach: balance and the first position of `balance - 1`

```js
const assert = require('node:assert/strict');

function longestWinningStretch(results) {
  const firstPosition = new Map(); // balance -> first count of games at which it appeared
  let balance = 0;
  let best = 0;
  for (let index = 0; index < results.length; index += 1) {
    balance += results[index] === 'W' ? 1 : -1;
    const count = index + 1;
    if (balance > 0) {
      best = count; // winning from the very first game
    } else {
      if (!firstPosition.has(balance)) {
        firstPosition.set(balance, count);
      }
      if (firstPosition.has(balance - 1)) {
        // from just after that earlier prefix the total is exactly +1
        best = Math.max(best, count - firstPosition.get(balance - 1));
      }
    }
  }
  return best;
}

assert.equal(longestWinningStretch('LWLWWLLW'), 7);
assert.equal(longestWinningStretch('LLL'), 0);
assert.equal(longestWinningStretch(''), 0);
assert.equal(longestWinningStretch('LLWLW'), 3);
assert.equal(longestWinningStretch('WWW'), 3);
console.log('Solution 41: all tests passed (first position of balance - 1)');
```

**Dry run of the improved approach:** `"LWLWWLLW"`.

| count | game | balance | stored first positions | best |
|---|---|---|---|---|
| 1 | L | -1 | store -1 at 1; `-2` not found | 0 |
| 2 | W | 0 | store 0 at 2; `-1` at 1, length 1 | 1 |
| 3 | L | -1 | already stored; `-2` not found | 1 |
| 4 | W | 0 | `-1` at 1, length 3 | 3 |
| 5 | W | 1 | above 0, so the length is 5 | 5 |
| 6 | L | 0 | `-1` at 1, length 5 | 5 |
| 7 | L | -1 | `-2` not found | 5 |
| 8 | W | 0 | `-1` at 1, length 7 | 7 |

**Time complexity of the improved approach:** O(n) on average.

**Space complexity of the improved approach:** O(n) auxiliary.

**Trade-offs:** The balance changes by exactly 1 per game, so any earlier balance below the current one was reached only after passing `balance - 1`; the first `balance - 1` is always the earliest useful start. This shortcut would not work if values could jump by more than 1.

### Solution 42: Smallest Removal to Fix the Remainder

The brute force comes first.

```js
const assert = require('node:assert/strict');

function shortestRemovalForDivisibility(numbers, p) {
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  if (total % p === 0) {
    return 0;
  }
  let best = -1;
  for (let start = 0; start < numbers.length; start += 1) {
    let removed = 0;
    for (let end = start; end < numbers.length; end += 1) {
      removed += numbers[end];
      const length = end - start + 1;
      const leavesSomething = length < numbers.length;
      if (leavesSomething && (total - removed) % p === 0 && (best === -1 || length < best)) {
        best = length;
      }
    }
  }
  return best;
}

assert.equal(shortestRemovalForDivisibility([3, 1, 4, 2], 6), 1);
assert.equal(shortestRemovalForDivisibility([6, 3, 5, 2], 9), 2);
assert.equal(shortestRemovalForDivisibility([1, 2, 3], 7), -1);
assert.equal(shortestRemovalForDivisibility([1, 2, 3], 3), 0); // additional test: the total already works
console.log('Solution 42: all tests passed (brute force)');
```

**Approach:** If the total is already a multiple of `p`, nothing is removed. Otherwise, try every stretch that is not the whole list, and keep the shortest whose removal leaves a multiple of `p`.

**Dry run:** `[3, 1, 4, 2]`, `p = 6`, total 10.

| start | end | removed | left | multiple of 6? | best |
|---|---|---|---|---|---|
| 0 | 0 | 3 | 7 | no | -1 |
| 0 | 1 | 4 | 6 | yes | 2 |
| 0 | 2 | 8 | 2 | no | 2 |
| 0 | 3 | 10 | whole list, skipped | | 2 |
| 1 | 1 | 1 | 9 | no | 2 |
| 2 | 2 | 4 | 6 | yes | 1 |

The remaining stretches cannot beat length 1, so the answer is 1.

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list has total 0, so the answer is 0. Removing everything is never allowed, so a single-number list with a non-zero remainder gives -1.

**Additional test:** `[1, 2, 3]` with `p = 3` has total 6 and needs no removal (asserted above).

#### Improved approach: remainder map with the latest position

```js
const assert = require('node:assert/strict');

function shortestRemovalForDivisibility(numbers, p) {
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  const target = total % p; // the remainder the removed stretch must have
  if (target === 0) {
    return 0;
  }
  const latestPosition = new Map(); // remainder of a prefix -> latest count that had it
  latestPosition.set(0, 0);
  let runningSum = 0;
  let best = -1;
  for (let index = 0; index < numbers.length; index += 1) {
    runningSum += numbers[index];
    const count = index + 1;
    const remainder = runningSum % p;
    const needed = (remainder - target + p) % p; // an earlier prefix with this remainder starts a good stretch
    if (latestPosition.has(needed)) {
      const length = count - latestPosition.get(needed);
      if (length < numbers.length && (best === -1 || length < best)) {
        best = length;
      }
    }
    latestPosition.set(remainder, count); // after the lookup, replacing any older position
  }
  return best;
}

assert.equal(shortestRemovalForDivisibility([3, 1, 4, 2], 6), 1);
assert.equal(shortestRemovalForDivisibility([6, 3, 5, 2], 9), 2);
assert.equal(shortestRemovalForDivisibility([1, 2, 3], 7), -1);
assert.equal(shortestRemovalForDivisibility([1, 2, 3], 3), 0);
assert.equal(shortestRemovalForDivisibility([], 5), 0);
assert.equal(shortestRemovalForDivisibility([4], 3), -1);
console.log('Solution 42: all tests passed (latest remainder position)');
```

**Dry run of the improved approach:** `[6, 3, 5, 2]`, `p = 9`. The total is 16, so `target = 7`. The map starts as `{0: 0}`.

| count | runningSum | remainder | needed | found at | best |
|---|---|---|---|---|---|
| 1 | 6 | 6 | 8 | none | -1 |
| 2 | 9 | 0 | 2 | none | -1 |
| 3 | 14 | 5 | 7 | none | -1 |
| 4 | 16 | 7 | 0 | 2 (length 2) | 2 |

The stretch removed is `[5, 2]`, total 7.

**Time complexity of the improved approach:** O(n) on average.

**Space complexity of the improved approach:** O(min(n, p)) auxiliary.

**Trade-offs:** Problem 33 stored the latest position of a sum; here the key is a remainder, and the lookup key is shifted by `target`. The check `length < numbers.length` rejects removing the whole list, which happens when the match is the empty prefix.

### Solution 43: Fair Array After Removing One

The brute force comes first.

```js
const assert = require('node:assert/strict');

function countFairRemovals(numbers) {
  let fairChoices = 0;
  for (let removed = 0; removed < numbers.length; removed += 1) {
    let evenTotal = 0;
    let oddTotal = 0;
    let newPosition = 0; // the position in the row after the removal
    for (let index = 0; index < numbers.length; index += 1) {
      if (index === removed) {
        continue;
      }
      if (newPosition % 2 === 0) {
        evenTotal += numbers[index];
      } else {
        oddTotal += numbers[index];
      }
      newPosition += 1;
    }
    if (evenTotal === oddTotal) {
      fairChoices += 1;
    }
  }
  return fairChoices;
}

assert.equal(countFairRemovals([2, 1, 6, 4]), 1);
assert.equal(countFairRemovals([1, 1, 1]), 3);
assert.equal(countFairRemovals([1, 2, 3]), 0);
assert.equal(countFairRemovals([5]), 1); // additional test: the empty row is fair
assert.equal(countFairRemovals([]), 0);
console.log('Solution 43: all tests passed (brute force)');
```

**Approach:** For every choice, rebuild the row without that score, number the positions again and compare the two totals.

**Dry run:** `[2, 1, 6, 4]`.

| removed | row left | even total | odd total | fair? |
|---|---|---|---|---|
| 0 | `[1, 6, 4]` | 5 | 6 | no |
| 1 | `[2, 6, 4]` | 6 | 6 | yes |
| 2 | `[2, 1, 4]` | 6 | 1 | no |
| 3 | `[2, 1, 6]` | 8 | 1 | no |

The count is 1.

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** One score leaves an empty row with totals 0 and 0, so it is fair. An empty input has nothing to remove and gives 0.

**Additional test:** `[5]` gives 1 (asserted above).

#### Improved approach: two prefix tables by position parity

```js
const assert = require('node:assert/strict');

function countFairRemovals(numbers) {
  const size = numbers.length;
  const evenBefore = [0]; // evenBefore[i] = total of the scores at even positions among the first i
  const oddBefore = [0]; // the same for odd positions
  for (let index = 0; index < size; index += 1) {
    evenBefore.push(evenBefore[index] + (index % 2 === 0 ? numbers[index] : 0));
    oddBefore.push(oddBefore[index] + (index % 2 === 1 ? numbers[index] : 0));
  }

  let fairChoices = 0;
  for (let removed = 0; removed < size; removed += 1) {
    const evenAfter = evenBefore[size] - evenBefore[removed + 1];
    const oddAfter = oddBefore[size] - oddBefore[removed + 1];
    // scores after the removed one slide left, so odd-position scores become even and the reverse
    const newEvenTotal = evenBefore[removed] + oddAfter;
    const newOddTotal = oddBefore[removed] + evenAfter;
    if (newEvenTotal === newOddTotal) {
      fairChoices += 1;
    }
  }
  return fairChoices;
}

assert.equal(countFairRemovals([2, 1, 6, 4]), 1);
assert.equal(countFairRemovals([1, 1, 1]), 3);
assert.equal(countFairRemovals([1, 2, 3]), 0);
assert.equal(countFairRemovals([5]), 1);
assert.equal(countFairRemovals([]), 0);
assert.equal(countFairRemovals([0, 0]), 2);
console.log('Solution 43: all tests passed (parity tables)');
```

**Dry run of the improved approach:** `[2, 1, 6, 4]` gives `evenBefore = [0, 2, 2, 8, 8]` and `oddBefore = [0, 0, 1, 1, 5]`.

| removed | evenAfter | oddAfter | new even total | new odd total | fair? |
|---|---|---|---|---|---|
| 0 | 6 | 5 | `0 + 5` = 5 | `0 + 6` = 6 | no |
| 1 | 6 | 4 | `2 + 4` = 6 | `0 + 6` = 6 | yes |
| 2 | 0 | 4 | `2 + 4` = 6 | `1 + 0` = 1 | no |
| 3 | 0 | 0 | `8 + 0` = 8 | `1 + 0` = 1 | no |

**Time complexity of the improved approach:** O(n).

**Space complexity of the improved approach:** O(n) auxiliary for the two tables.

**Trade-offs:** Two tables cost memory but make each choice a few additions. The key insight is the swap: only the part after the removed score changes parity.

### Solution 44: Best Stretch With a Minimum Length

The brute force comes first.

```js
const assert = require('node:assert/strict');

function bestStretchAtLeast(numbers, minLength) {
  let best = -Infinity;
  for (let start = 0; start < numbers.length; start += 1) {
    let total = 0;
    for (let end = start; end < numbers.length; end += 1) {
      total += numbers[end];
      if (end - start + 1 >= minLength && total > best) {
        best = total;
      }
    }
  }
  return best;
}

const profits = [-4, 5, -1, 2, -6, 3];
assert.equal(bestStretchAtLeast(profits, 2), 6);
assert.equal(bestStretchAtLeast(profits, 4), 3);
assert.equal(bestStretchAtLeast([-3, -1, -2], 2), -3);
assert.equal(bestStretchAtLeast([7], 1), 7); // additional test: one number
console.log('Solution 44: all tests passed (brute force)');
```

**Approach:** From each start extend the stretch one number at a time, and compare only the totals of stretches that are long enough. The start value of `best` is `-Infinity` so that a negative answer can win.

**Dry run:** `profits`, `minLength = 2`.

| start | totals for lengths 2 and up | best of this start |
|---|---|---|
| 0 | 1, 0, 2, -4, -1 | 2 |
| 1 | 4, 6, 0, 3 | 6 |
| 2 | 1, -5, -2 | 1 |
| 3 | -4, -1 | -1 |
| 4 | -3 | -3 |

The overall best is 6.

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** All-negative input gives a negative answer, so `best` must not start at 0. `minLength` equal to the list length leaves only the whole list.

**Additional test:** `[7]` with `minLength = 1` gives 7 (asserted above).

#### Improved approach: prefix table and a running minimum

```js
const assert = require('node:assert/strict');

function bestStretchAtLeast(numbers, minLength) {
  const prefix = [0]; // prefix[i] = total of the first i numbers
  for (let index = 0; index < numbers.length; index += 1) {
    prefix.push(prefix[index] + numbers[index]);
  }
  let lowestStart = Infinity; // smallest prefix value among the starts that are allowed so far
  let best = -Infinity;
  for (let end = minLength; end < prefix.length; end += 1) {
    lowestStart = Math.min(lowestStart, prefix[end - minLength]); // the one start that just became allowed
    best = Math.max(best, prefix[end] - lowestStart);
  }
  return best;
}

const profits = [-4, 5, -1, 2, -6, 3];
assert.equal(bestStretchAtLeast(profits, 2), 6);
assert.equal(bestStretchAtLeast(profits, 4), 3);
assert.equal(bestStretchAtLeast([-3, -1, -2], 2), -3);
assert.equal(bestStretchAtLeast([7], 1), 7);
assert.equal(bestStretchAtLeast(profits, 6), -1);
console.log('Solution 44: all tests passed (running minimum)');
```

**Dry run of the improved approach:** `profits`, `minLength = 2`; `prefix = [0, -4, 1, 0, 2, -4, -1]`.

| end | newly allowed start | lowestStart | `prefix[end] - lowestStart` | best |
|---|---|---|---|---|
| 2 | `prefix[0]` = 0 | 0 | 1 | 1 |
| 3 | `prefix[1]` = -4 | -4 | 4 | 4 |
| 4 | `prefix[2]` = 1 | -4 | 6 | 6 |
| 5 | `prefix[3]` = 0 | -4 | 0 | 6 |
| 6 | `prefix[4]` = 2 | -4 | 3 | 6 |

**Time complexity of the improved approach:** O(n).

**Space complexity of the improved approach:** O(n) auxiliary for the table.

**Trade-offs:** Without the length rule the lowest start could be the previous prefix entry, giving a stretch that is too short. The delayed `end - minLength` is what enforces the rule.

### Solution 45: Increment Submatrices

The brute force comes first.

```js
const assert = require('node:assert/strict');

function incrementRectangles(rows, columns, operations) {
  const grid = [];
  for (let row = 0; row < rows; row += 1) {
    grid.push(new Array(columns).fill(0));
  }
  for (const operation of operations) {
    const [top, left, bottom, right, amount] = operation;
    for (let row = top; row <= bottom; row += 1) {
      for (let column = left; column <= right; column += 1) {
        grid[row][column] += amount;
      }
    }
  }
  return grid;
}

assert.deepEqual(incrementRectangles(3, 3, [[1, 1, 2, 2, 1], [0, 0, 1, 1, 1]]), [[1, 1, 0], [1, 2, 1], [0, 1, 1]]);
assert.deepEqual(incrementRectangles(2, 3, [[0, 0, 1, 1, 5], [1, 1, 1, 2, -2]]), [[5, 5, 0], [5, 3, -2]]);
assert.deepEqual(incrementRectangles(2, 2, []), [[0, 0], [0, 0]]);
assert.deepEqual(incrementRectangles(1, 1, [[0, 0, 0, 0, 7]]), [[7]]); // additional test: one cell
console.log('Solution 45: all tests passed (brute force)');
```

**Approach:** Visit every cell of every rectangle and add the amount.

**Dry run:** `incrementRectangles(2, 3, [[0, 0, 1, 1, 5], [1, 1, 1, 2, -2]])`.

| after | grid |
|---|---|
| start | `[0, 0, 0]`, `[0, 0, 0]` |
| operation 1 (rows 0 to 1, columns 0 to 1, +5) | `[5, 5, 0]`, `[5, 5, 0]` |
| operation 2 (row 1, columns 1 to 2, -2) | `[5, 5, 0]`, `[5, 3, -2]` |

**Time complexity:** O(R * C + sum of the rectangle areas).

**Space complexity:** O(R * C) for the result grid.

**Edge cases:** No operations returns zeros. Negative amounts subtract.

**Additional test:** A 1 by 1 grid with one `+7` operation gives `[[7]]` (asserted above).

#### Improved approach: 2D difference array

```js
const assert = require('node:assert/strict');

function incrementRectangles(rows, columns, operations) {
  // notes has one extra row and column so that `bottom + 1` and `right + 1` always exist
  const notes = [];
  const sums = []; // padded table: sums[r + 1][c + 1] is the rebuilt value of cell (r, c)
  for (let row = 0; row <= rows; row += 1) {
    notes.push(new Array(columns + 1).fill(0));
    sums.push(new Array(columns + 1).fill(0));
  }
  for (const operation of operations) {
    const [top, left, bottom, right, amount] = operation;
    notes[top][left] += amount;
    notes[top][right + 1] -= amount;
    notes[bottom + 1][left] -= amount;
    notes[bottom + 1][right + 1] += amount;
  }

  const grid = [];
  for (let row = 0; row < rows; row += 1) {
    const line = [];
    for (let column = 0; column < columns; column += 1) {
      sums[row + 1][column + 1] =
        notes[row][column] + sums[row][column + 1] + sums[row + 1][column] - sums[row][column];
      line.push(sums[row + 1][column + 1]);
    }
    grid.push(line);
  }
  return grid;
}

assert.deepEqual(incrementRectangles(3, 3, [[1, 1, 2, 2, 1], [0, 0, 1, 1, 1]]), [[1, 1, 0], [1, 2, 1], [0, 1, 1]]);
assert.deepEqual(incrementRectangles(2, 3, [[0, 0, 1, 1, 5], [1, 1, 1, 2, -2]]), [[5, 5, 0], [5, 3, -2]]);
assert.deepEqual(incrementRectangles(2, 2, []), [[0, 0], [0, 0]]);
assert.deepEqual(incrementRectangles(1, 1, [[0, 0, 0, 0, 7]]), [[7]]);
assert.deepEqual(incrementRectangles(0, 0, []), []);
console.log('Solution 45: all tests passed (2D difference array)');
```

**Dry run of the improved approach:** The same two operations. The notes are `[5, 0, -5, 0]`, `[0, -2, 0, 2]`, `[-5, 2, 5, -2]`.

| cell | formula | value |
|---|---|---|
| (0, 0) | `5 + 0 + 0 - 0` | 5 |
| (0, 1) | `0 + 0 + 5 - 0` | 5 |
| (0, 2) | `-5 + 0 + 5 - 0` | 0 |
| (1, 0) | `0 + 5 + 0 - 0` | 5 |
| (1, 1) | `-2 + 5 + 5 - 5` | 3 |
| (1, 2) | `0 + 0 + 3 - 5` | -2 |

**Time complexity of the improved approach:** O(R * C + number of operations).

**Space complexity of the improved approach:** O(R * C) for the two padded tables.

**Trade-offs:** The brute force is simplest when rectangles are small or few. The difference array makes each operation cost four writes, no matter how large the rectangle is. The rebuilding step is the same recurrence as building a 2D prefix table, because a difference array and a prefix table are opposites.

### Solution 46: Stretch of Two or More Divisible by K

The brute force comes first.

```js
const assert = require('node:assert/strict');

function hasLongStretchDivisibleBy(numbers, k) {
  for (let start = 0; start < numbers.length; start += 1) {
    let total = numbers[start];
    for (let end = start + 1; end < numbers.length; end += 1) {
      total += numbers[end]; // the stretch now holds at least two numbers
      if (total % k === 0) {
        return true;
      }
    }
  }
  return false;
}

assert.equal(hasLongStretchDivisibleBy([23, 2, 4, 6, 7], 6), true);
assert.equal(hasLongStretchDivisibleBy([23, 2, 6, 4, 7], 13), false);
assert.equal(hasLongStretchDivisibleBy([0], 1), false);
assert.equal(hasLongStretchDivisibleBy([1, 0, 0], 5), true); // additional test: two zeros in a row
console.log('Solution 46: all tests passed (brute force)');
```

**Approach:** From every start, add the next number first so the stretch has two numbers, and test each total.

**Dry run:** `[23, 2, 4, 6, 7]`, `k = 6`, start 0.

| end | total | `total % 6` |
|---|---|---|
| 1 | 25 | 1 |
| 2 | 29 | 5 |
| 3 | 35 | 5 |
| 4 | 42 | 0, return `true` |

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A list of one number has no stretch of two. An empty list gives `false`.

**Additional test:** `[1, 0, 0]` with `k = 5` is `true` because `[0, 0]` adds up to 0 (asserted above).

#### Improved approach: remainder map with the first position

```js
const assert = require('node:assert/strict');

function hasLongStretchDivisibleBy(numbers, k) {
  const firstPosition = new Map(); // remainder of a prefix -> the first count at which it appeared
  firstPosition.set(0, 0); // the empty prefix
  let runningSum = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    runningSum += numbers[index];
    const count = index + 1;
    const remainder = runningSum % k;
    if (firstPosition.has(remainder)) {
      if (count - firstPosition.get(remainder) >= 2) {
        return true; // equal remainders, and the stretch between them has two or more numbers
      }
    } else {
      firstPosition.set(remainder, count); // never replace: the oldest position gives the longest stretch
    }
  }
  return false;
}

assert.equal(hasLongStretchDivisibleBy([23, 2, 4, 6, 7], 6), true);
assert.equal(hasLongStretchDivisibleBy([23, 2, 6, 4, 7], 13), false);
assert.equal(hasLongStretchDivisibleBy([0], 1), false);
assert.equal(hasLongStretchDivisibleBy([1, 0, 0], 5), true);
assert.equal(hasLongStretchDivisibleBy([], 3), false);
assert.equal(hasLongStretchDivisibleBy([1, 5], 6), true);
console.log('Solution 46: all tests passed (first position)');
```

**Dry run of the improved approach:** `[23, 2, 4, 6, 7]`, `k = 6`, the map starts as `{0: 0}`.

| count | runningSum | remainder | stored position | action |
|---|---|---|---|---|
| 1 | 23 | 5 | none | store 5 at 1 |
| 2 | 25 | 1 | none | store 1 at 2 |
| 3 | 29 | 5 | 1 | gap `3 - 1 = 2`, return `true` |

**Time complexity of the improved approach:** O(n) on average.

**Space complexity of the improved approach:** O(min(n, k)) auxiliary.

**Trade-offs:** In `[1, 0, 0]` with `k = 5` the remainder 1 is stored at count 1 and found again at counts 2 and 3. The gap at count 2 is only 1, so it is skipped; if the stored position were replaced then, the gap at count 3 would also be 1 and the answer would wrongly be `false`.

### Solution 47: Updates First, Questions After

The brute force comes first.

```js
const assert = require('node:assert/strict');

function totalsAfterUpdates(length, updates, questions) {
  const counters = new Array(length).fill(0);
  for (const update of updates) {
    for (let position = update[0]; position <= update[1]; position += 1) {
      counters[position] += update[2];
    }
  }
  const answers = [];
  for (const question of questions) {
    let total = 0;
    for (let position = question[0]; position <= question[1]; position += 1) {
      total += counters[position];
    }
    answers.push(total);
  }
  return answers;
}

assert.deepEqual(totalsAfterUpdates(5, [[0, 2, 3], [1, 4, -1]], [[0, 4], [1, 2], [3, 3]]), [5, 4, -1]);
assert.deepEqual(totalsAfterUpdates(3, [], [[0, 2]]), [0]);
assert.deepEqual(totalsAfterUpdates(1, [[0, 0, 4]], [[0, 0], [0, 0]]), [4, 4]);
assert.deepEqual(totalsAfterUpdates(4, [[0, 3, 2]], [[0, 3], [2, 2]]), [8, 2]); // additional test: one update over everything
console.log('Solution 47: all tests passed (brute force)');
```

**Approach:** Apply each update to every counter in its range, then add the counters of each question's range.

**Dry run:** `length = 5`, updates `[0, 2, 3]` and `[1, 4, -1]`.

| step | counters |
|---|---|
| start | `[0, 0, 0, 0, 0]` |
| after `[0, 2, 3]` | `[3, 3, 3, 0, 0]` |
| after `[1, 4, -1]` | `[3, 2, 2, -1, -1]` |

Question `[1, 2]` adds `2 + 2 = 4`.

**Time complexity:** O(u * n + q * n) for `u` updates, `q` questions and `n = length`.

**Space complexity:** O(n) for the counters, plus the answers.

**Edge cases:** No updates leaves zeros. A question on one position reads one counter.

**Additional test:** One update `+2` over 4 counters gives a total of 8 and a single counter of 2 (asserted above).

#### Improved approach: difference array, then a prefix table

```js
const assert = require('node:assert/strict');

function totalsAfterUpdates(length, updates, questions) {
  const notes = new Array(length + 1).fill(0); // difference array with a spare slot at the end
  for (const update of updates) {
    notes[update[0]] += update[2];
    notes[update[1] + 1] -= update[2];
  }

  const prefix = [0]; // prefix[i] = total of the first i final counters
  let counterValue = 0;
  for (let position = 0; position < length; position += 1) {
    counterValue += notes[position]; // the running sum of the notes is this counter's final value
    prefix.push(prefix[position] + counterValue);
  }

  const answers = [];
  for (const question of questions) {
    answers.push(prefix[question[1] + 1] - prefix[question[0]]);
  }
  return answers;
}

assert.deepEqual(totalsAfterUpdates(5, [[0, 2, 3], [1, 4, -1]], [[0, 4], [1, 2], [3, 3]]), [5, 4, -1]);
assert.deepEqual(totalsAfterUpdates(3, [], [[0, 2]]), [0]);
assert.deepEqual(totalsAfterUpdates(1, [[0, 0, 4]], [[0, 0], [0, 0]]), [4, 4]);
assert.deepEqual(totalsAfterUpdates(4, [[0, 3, 2]], [[0, 3], [2, 2]]), [8, 2]);
assert.deepEqual(totalsAfterUpdates(3, [[1, 2, 5], [1, 2, -5]], [[0, 2]]), [0]);
console.log('Solution 47: all tests passed (difference array and prefix table)');
```

**Dry run of the improved approach:** The notes are `[3, -1, 0, -3, 0, 1]`.

| position | `notes[position]` | counter value | `prefix` after |
|---|---|---|---|
| 0 | 3 | 3 | `[0, 3]` |
| 1 | -1 | 2 | `[0, 3, 5]` |
| 2 | 0 | 2 | `[0, 3, 5, 7]` |
| 3 | -3 | -1 | `[0, 3, 5, 7, 6]` |
| 4 | 0 | -1 | `[0, 3, 5, 7, 6, 5]` |

Question `[1, 2]` is `prefix[3] - prefix[1] = 7 - 3 = 4`. Question `[0, 4]` is `5 - 0 = 5`.

**Time complexity of the improved approach:** O(n + u + q).

**Space complexity of the improved approach:** O(n) auxiliary.

**Trade-offs:** A difference array is a table of changes, and a prefix table is a table of running totals. Each one undoes the other, so using them one after the other gives range updates and range queries on data that changes only in a first stage. If updates and questions were mixed in time, the prefix table would go stale (Problem 20).

### Solution 48: Two Non-Overlapping Best Stretches

The brute force comes first.

```js
const assert = require('node:assert/strict');

function bestTwoStretches(numbers, firstLength, secondLength) {
  let best = -Infinity;
  for (let firstStart = 0; firstStart + firstLength <= numbers.length; firstStart += 1) {
    for (let secondStart = 0; secondStart + secondLength <= numbers.length; secondStart += 1) {
      const firstBeforeSecond = firstStart + firstLength <= secondStart;
      const secondBeforeFirst = secondStart + secondLength <= firstStart;
      if (!firstBeforeSecond && !secondBeforeFirst) {
        continue; // the stretches share a field
      }
      let total = 0;
      for (let index = firstStart; index < firstStart + firstLength; index += 1) {
        total += numbers[index];
      }
      for (let index = secondStart; index < secondStart + secondLength; index += 1) {
        total += numbers[index];
      }
      best = Math.max(best, total);
    }
  }
  return best;
}

assert.equal(bestTwoStretches([0, 6, 5, 2, 2, 5, 1, 9, 4], 1, 2), 20);
assert.equal(bestTwoStretches([4, 5], 1, 1), 9);
assert.equal(bestTwoStretches([-1, -2, -3], 1, 2), -6);
assert.equal(bestTwoStretches([1, 2, 3, 4], 2, 2), 10); // additional test: both stretches have the same length
console.log('Solution 48: all tests passed (brute force)');
```

**Approach:** Try every pair of starts, skip pairs that overlap, add both stretches and keep the largest.

**Dry run:** `[1, 2, 3, 4]`, `firstLength = 1`, `secondLength = 2`.

| first start | second start | total |
|---|---|---|
| 0 | 1 (`2 + 3`) | 1 + 5 = 6 |
| 0 | 2 (`3 + 4`) | 1 + 7 = 8 |
| 1 | 2 | 2 + 7 = 9 |
| 2 | 0 (`1 + 2`) | 3 + 3 = 6 |
| 3 | 0 | 4 + 3 = 7 |
| 3 | 1 | 4 + 5 = 9 |

The other pairs overlap. The best is 9.

**Time complexity:** O(n² * (firstLength + secondLength)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** When the lengths add up to `n`, only the two exact splits remain. The start value is `-Infinity`, so all-negative input works.

**Additional test:** `[1, 2, 3, 4]` with lengths 2 and 2 is `3 + 7 = 10` (asserted above).

#### Improved approach: prefix table and the best earlier stretch

```js
const assert = require('node:assert/strict');

// Best total of an earlier stretch plus a later stretch that starts after the earlier one ends.
function bestInOrder(prefix, earlierLength, laterLength) {
  let bestEarlier = -Infinity;
  let best = -Infinity;
  for (let laterStart = earlierLength; laterStart + laterLength < prefix.length; laterStart += 1) {
    const earlierStart = laterStart - earlierLength; // the earlier start that just became allowed
    bestEarlier = Math.max(bestEarlier, prefix[earlierStart + earlierLength] - prefix[earlierStart]);
    const laterTotal = prefix[laterStart + laterLength] - prefix[laterStart];
    best = Math.max(best, bestEarlier + laterTotal);
  }
  return best;
}

function bestTwoStretches(numbers, firstLength, secondLength) {
  const prefix = [0]; // prefix[i] = total of the first i numbers
  for (let index = 0; index < numbers.length; index += 1) {
    prefix.push(prefix[index] + numbers[index]);
  }
  return Math.max(
    bestInOrder(prefix, firstLength, secondLength),
    bestInOrder(prefix, secondLength, firstLength)
  );
}

assert.equal(bestTwoStretches([0, 6, 5, 2, 2, 5, 1, 9, 4], 1, 2), 20);
assert.equal(bestTwoStretches([3, 8, 1, 3, 2, 1, 8, 9, 0], 3, 2), 29);
assert.equal(bestTwoStretches([4, 5], 1, 1), 9);
assert.equal(bestTwoStretches([-1, -2, -3], 1, 2), -6);
assert.equal(bestTwoStretches([1, 2, 3, 4], 2, 2), 10);
console.log('Solution 48: all tests passed (best earlier stretch)');
```

**Dry run of the improved approach:** `[1, 2, 3, 4]`, `prefix = [0, 1, 3, 6, 10]`, lengths 1 and 2.

| order | later start | earlier stretch | `bestEarlier` | later total | best |
|---|---|---|---|---|---|
| 1 then 2 | 1 | `[1]` = 1 | 1 | `prefix[3] - prefix[1]` = 5 | 6 |
| 1 then 2 | 2 | `[2]` = 2 | 2 | `prefix[4] - prefix[2]` = 7 | 9 |
| 2 then 1 | 2 | `[1, 2]` = 3 | 3 | `prefix[3] - prefix[2]` = 3 | 6 |
| 2 then 1 | 3 | `[2, 3]` = 5 | 5 | `prefix[4] - prefix[3]` = 4 | 9 |

The answer is the larger of the two orders, 9.

**Time complexity of the improved approach:** O(n).

**Space complexity of the improved approach:** O(n) auxiliary for the table.

**Trade-offs:** Running `bestInOrder` twice covers both orders without a second algorithm. The running `bestEarlier` replaces a whole table of best-so-far values (as in Problem 29), because only the latest value is ever read.

### Solution 49: Good Splits of a String

The brute force comes first.

```js
const assert = require('node:assert/strict');

function countGoodSplits(text) {
  let goodCuts = 0;
  for (let cut = 1; cut < text.length; cut += 1) {
    const leftLetters = new Set();
    for (let index = 0; index < cut; index += 1) {
      leftLetters.add(text[index]);
    }
    const rightLetters = new Set();
    for (let index = cut; index < text.length; index += 1) {
      rightLetters.add(text[index]);
    }
    if (leftLetters.size === rightLetters.size) {
      goodCuts += 1;
    }
  }
  return goodCuts;
}

assert.equal(countGoodSplits('aacaba'), 2);
assert.equal(countGoodSplits('abcd'), 1);
assert.equal(countGoodSplits('a'), 0);
assert.equal(countGoodSplits('aaaaa'), 4); // additional test: one letter, every cut is good
assert.equal(countGoodSplits(''), 0);
console.log('Solution 49: all tests passed (brute force)');
```

**Approach:** For each cut, collect the letters of each side in a `Set` and compare the sizes.

**Dry run:** `"aacaba"`.

| cut | left | right | different letters |
|---|---|---|---|
| 1 | `a` | `acaba` | 1 and 3 |
| 2 | `aa` | `caba` | 1 and 3 |
| 3 | `aac` | `aba` | 2 and 2, good |
| 4 | `aaca` | `ba` | 2 and 2, good |
| 5 | `aacab` | `a` | 3 and 1 |

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary besides the sets; they hold at most 26 letters.

**Edge cases:** An empty string or one character has no cut. One repeated letter makes every cut good.

**Additional test:** `"aaaaa"` has four cuts, each with one letter on both sides (asserted above).

#### Improved approach: distinct counts from both ends

```js
const assert = require('node:assert/strict');

function countGoodSplits(text) {
  const size = text.length;
  const leftDistinct = [0]; // leftDistinct[i] = different letters among the first i characters
  const seenFromLeft = new Set();
  for (let index = 0; index < size; index += 1) {
    seenFromLeft.add(text[index]);
    leftDistinct.push(seenFromLeft.size);
  }

  const rightDistinct = new Array(size + 1).fill(0); // rightDistinct[i] = different letters from position i to the end
  const seenFromRight = new Set();
  for (let index = size - 1; index >= 0; index -= 1) {
    seenFromRight.add(text[index]);
    rightDistinct[index] = seenFromRight.size;
  }

  let goodCuts = 0;
  for (let cut = 1; cut < size; cut += 1) {
    if (leftDistinct[cut] === rightDistinct[cut]) {
      goodCuts += 1;
    }
  }
  return goodCuts;
}

assert.equal(countGoodSplits('aacaba'), 2);
assert.equal(countGoodSplits('abcd'), 1);
assert.equal(countGoodSplits('a'), 0);
assert.equal(countGoodSplits('aaaaa'), 4);
assert.equal(countGoodSplits(''), 0);
assert.equal(countGoodSplits('abcabc'), 1);
console.log('Solution 49: all tests passed (distinct counts from both ends)');
```

**Dry run of the improved approach:** `"aacaba"` gives `leftDistinct = [0, 1, 1, 2, 2, 3, 3]` and `rightDistinct = [3, 3, 3, 2, 2, 1, 0]`.

| cut | `leftDistinct[cut]` | `rightDistinct[cut]` | good? |
|---|---|---|---|
| 1 | 1 | 3 | no |
| 2 | 1 | 3 | no |
| 3 | 2 | 2 | yes |
| 4 | 2 | 2 | yes |
| 5 | 3 | 1 | no |

**Time complexity of the improved approach:** O(n).

**Space complexity of the improved approach:** O(n) auxiliary for the two tables (each set holds at most 26 letters).

**Trade-offs:** A prefix table does not have to hold sums: any value that depends only on "the first `i` items" can be tabulated from the left, and the mirror image from the right. A distinct count cannot be subtracted, which is why both sides need their own table.

### Solution 50: Count Submatrices With Target Total

The brute force comes first.

```js
const assert = require('node:assert/strict');

function countRectanglesWithTotal(grid, target) {
  const rows = grid.length;
  if (rows === 0) {
    return 0;
  }
  const columns = grid[0].length;
  const table = []; // table[r][c] = total of the first r rows and first c columns
  for (let row = 0; row <= rows; row += 1) {
    table.push(new Array(columns + 1).fill(0));
  }
  for (let row = 0; row < rows; row += 1) {
    for (let column = 0; column < columns; column += 1) {
      table[row + 1][column + 1] =
        grid[row][column] + table[row][column + 1] + table[row + 1][column] - table[row][column];
    }
  }

  let count = 0;
  for (let top = 0; top < rows; top += 1) {
    for (let bottom = top; bottom < rows; bottom += 1) {
      for (let left = 0; left < columns; left += 1) {
        for (let right = left; right < columns; right += 1) {
          const total = table[bottom + 1][right + 1] - table[top][right + 1] - table[bottom + 1][left] + table[top][left];
          if (total === target) {
            count += 1;
          }
        }
      }
    }
  }
  return count;
}

assert.equal(countRectanglesWithTotal([[0, 1, 0], [1, 1, 1], [0, 1, 0]], 0), 4);
assert.equal(countRectanglesWithTotal([[1, -1], [-1, 1]], 0), 5);
assert.equal(countRectanglesWithTotal([[904]], 0), 0);
assert.equal(countRectanglesWithTotal([[1, 2], [3, 4]], 3), 2); // additional test: `[1, 2]` and the single `3`
assert.equal(countRectanglesWithTotal([], 0), 0);
console.log('Solution 50: all tests passed (all corners)');
```

**Approach:** A 2D table gives any rectangle's total in four reads, so try every top, bottom, left and right.

**Dry run:** `[[1, -1], [-1, 1]]`, `target = 0`. The grid has 9 rectangles.

| rectangle (rows, columns) | total |
|---|---|
| row 0, column 0 | 1 |
| row 0, columns 0 to 1 | 0, counted |
| row 0, column 1 | -1 |
| rows 0 to 1, column 0 | 0, counted |
| rows 0 to 1, columns 0 to 1 | 0, counted |
| rows 0 to 1, column 1 | 0, counted |
| row 1, column 0 | -1 |
| row 1, columns 0 to 1 | 0, counted |
| row 1, column 1 | 1 |

Five rectangles have total 0.

**Time complexity:** O(R * C) to build the table, then O(R² * C²) for the corners.

**Space complexity:** O(R * C) for the table.

**Edge cases:** An empty grid has no rectangles. A single cell is a rectangle.

**Additional test:** In `[[1, 2], [3, 4]]` the rectangles with total 3 are the row `[1, 2]` and the single cell `3` (asserted above).

#### Improved approach: a map over every pair of rows

```js
const assert = require('node:assert/strict');

function countRectanglesWithTotal(grid, target) {
  const rows = grid.length;
  if (rows === 0) {
    return 0;
  }
  const columns = grid[0].length;
  const table = [];
  for (let row = 0; row <= rows; row += 1) {
    table.push(new Array(columns + 1).fill(0));
  }
  for (let row = 0; row < rows; row += 1) {
    for (let column = 0; column < columns; column += 1) {
      table[row + 1][column + 1] =
        grid[row][column] + table[row][column + 1] + table[row + 1][column] - table[row][column];
    }
  }

  let count = 0;
  for (let top = 0; top < rows; top += 1) {
    for (let bottom = top; bottom < rows; bottom += 1) {
      const seenSums = new Map(); // running sum across the columns -> how many times it appeared
      seenSums.set(0, 1); // the empty left edge
      for (let column = 0; column < columns; column += 1) {
        // total of rows top..bottom and columns 0..column: a prefix sum over the columns
        const runningSum = table[bottom + 1][column + 1] - table[top][column + 1];
        count += seenSums.get(runningSum - target) || 0;
        seenSums.set(runningSum, (seenSums.get(runningSum) || 0) + 1);
      }
    }
  }
  return count;
}

assert.equal(countRectanglesWithTotal([[0, 1, 0], [1, 1, 1], [0, 1, 0]], 0), 4);
assert.equal(countRectanglesWithTotal([[1, -1], [-1, 1]], 0), 5);
assert.equal(countRectanglesWithTotal([[904]], 0), 0);
assert.equal(countRectanglesWithTotal([[1, 2], [3, 4]], 3), 2);
assert.equal(countRectanglesWithTotal([[3]], 3), 1);
assert.equal(countRectanglesWithTotal([], 0), 0);
console.log('Solution 50: all tests passed (map over row pairs)');
```

**Dry run of the improved approach:** `[[1, -1], [-1, 1]]`, `target = 0`. The table has rows `0 0 0`, `0 1 0`, `0 0 0`.

| top, bottom | running sums by column | rectangles counted |
|---|---|---|
| 0, 0 | 1, 0 | 1 (running sum 0 matches the empty start) |
| 0, 1 | 0, 0 | 3 (the second 0 matches two earlier zeros) |
| 1, 1 | -1, 0 | 1 |

The total is `1 + 3 + 1 = 5`.

**Time complexity of the improved approach:** O(R * C) to build, then O(R² * C) for the row pairs.

**Space complexity of the improved approach:** O(R * C) for the table, plus O(C) for each map.

**Trade-offs:** Fixing two rows turns a 2D question into the one-dimensional "subarray sum equals k" of Problem 31. Choose the smaller dimension for the row pairs, because the cost is quadratic in the pair dimension and only linear in the other.

