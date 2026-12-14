# Dynamic Programming: Tabulation (Bottom-Up): 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 4**
> **Prerequisites:** [Dynamic Programming: Memoization (Top-Down)](../12-dp-memoization/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Define a table's **state** in one sentence and write the recurrence, base cases, fill order and answer cell before coding.
- Fill 1D tables upward and 2D tables row by row, and fill substring tables by length or backwards when the recurrence demands it.
- Initialise tables correctly: `Infinity` for minimums, `0` for maximums and counts, `false` for yes/no.
- Shrink a table to one or two rolling rows, choosing the correct loop direction for 0/1 and unbounded knapsack.
- Rebuild the actual coins, subsequence, string or path from a table.
- Model stock-style problems as a small state machine with one cell per state per day.
- Compare memoization and tabulation, and state time as cells times work per cell.

## The concept in brief

Tabulation answers the smallest versions of a problem first and writes each answer in a table. Every larger answer is built from cells that are already filled, so no recursion is needed.

```text
1. State       what does a cell mean?
2. Recurrence  which filled cells build it?
3. Base cases  which cells are known at the start? what do impossible cells hold?
4. Order       which loops guarantee every read cell is earlier?
5. Answer      which cell, or which best-of-the-table, is the answer?
```

Families used here: counting by total, unbounded choice (coins), 0/1 knapsack, sequence-ending-here (rising subsequences), grids, two-text tables, substring tables, and day-by-day state tables.

## Syntax and important rules

There is no new syntax: `new Array(n + 1).fill(value)`, `Array.from({ length: rows }, () => new Array(cols).fill(0))`, nested loops, `Math.min`, `Math.max`.

1. Size a table `n + 1` when index 0 means "nothing yet". Row 0 and column 0 of a text table are the empty prefix, so compare `a[i - 1]` with `b[j - 1]`.
2. Never write `new Array(rows).fill(new Array(cols).fill(0))`: every row would be the same array.
3. Before looping, check one cell: every cell its recurrence reads must come earlier in the loops.
4. 0/1 items: roll capacity **downwards**. Unlimited items: roll **upwards**.
5. Counting: choices outside and totals inside counts **combinations**; totals outside and choices inside counts **sequences**.
6. A rolled table cannot be read backwards. Keep the full table, or store the choices, when the actual solution is asked for.
7. State what `n` (and `m`, `k`) mean in every complexity line. Time is (number of cells) times (work per cell).

## Worked examples

### Worked Example 1: Which Spots Can the Frog Reach?

**Task.** A frog starts at spot 0 on a line of spots `0..spots`. Each jump moves it exactly `shortJump` or `longJump` spots forward. Return an array saying whether each spot can be landed on.

**By hand** (`spots = 11`, jumps 3 and 5): spot 3 (one short jump), 5, 6 (3+3), 8, 9, 10, 11 (3+3+5). Spots 1, 2, 4, 7 are not reachable.

**Five decisions.** State: `reachable[spot]` is true when some sequence of jumps lands on `spot`. Recurrence: `reachable[spot]` is true if `reachable[spot - shortJump]` or `reachable[spot - longJump]` is true (when those indexes exist). Base: `reachable[0] = true`, everything else starts `false`. Order: upward, because the reads are smaller spots. Answer: the whole array.

```js
function reachableSpots(spots, shortJump, longJump) {
  const reachable = new Array(spots + 1).fill(false);
  reachable[0] = true;
  for (let spot = 1; spot <= spots; spot += 1) {
    const fromShort = spot >= shortJump && reachable[spot - shortJump];
    const fromLong = spot >= longJump && reachable[spot - longJump];
    reachable[spot] = fromShort || fromLong;
  }
  return reachable;
}

console.log(reachableSpots(11, 3, 5).map((ok) => (ok ? 'Y' : '.')).join(''));
console.log(reachableSpots(3, 4, 6).map((ok) => (ok ? 'Y' : '.')).join(''));
```

```output
Y..Y.YY.YYYY
Y...
```

The guards `spot >= shortJump` stop reads at negative indexes. Time O(spots), space O(spots).

### Worked Example 2: Shared Letters in Order (a 2D table)

**Task.** Find the length of the longest sequence of letters that appears, in the same order but not necessarily side by side, in both words (`cab` and `abc` share `ab`, length 2).

**Five decisions.** State: `table[i][j]` is the answer for the first `i` letters of `first` and the first `j` letters of `second`. Recurrence: if the last letters match, `table[i - 1][j - 1] + 1`; otherwise the larger of `table[i - 1][j]` and `table[i][j - 1]`. Base: row 0 and column 0 are 0 (an empty word shares nothing). Order: rows, then columns. Answer: `table[first.length][second.length]`.

```js
function sharedLettersTable(first, second) {
  const table = Array.from({ length: first.length + 1 }, () => new Array(second.length + 1).fill(0));
  for (let i = 1; i <= first.length; i += 1) {
    for (let j = 1; j <= second.length; j += 1) {
      if (first[i - 1] === second[j - 1]) {
        table[i][j] = table[i - 1][j - 1] + 1;
      } else {
        table[i][j] = Math.max(table[i - 1][j], table[i][j - 1]);
      }
    }
  }
  return table;
}

const table = sharedLettersTable('cab', 'abc');
table.forEach((row) => console.log(row.join(' ')));
console.log(table[3][3]);
```

```output
0 0 0 0
0 0 0 1
0 1 1 1
0 1 2 2
2
```

Read the last row: `cab` against `a`, `ab`, `abc` shares 1, 2, 2 letters. Time O(n × m), space O(n × m).

## How to use this file

1. Read the problem, then write the five decisions on paper. Only then open an editor.
2. Run your function on the examples, then on an empty or smallest input.
3. Use hints one at a time. Hint 3 is the idea or pseudocode, never the code.
4. Open the solution only after a real attempt. Compare the table and its fill order, not only the answer.
5. Tick the two practice-status boxes under each problem.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Triangular Table | Beginner | 1D table, base case, read the previous cell |
| 2 | Toll Sequences Table | Beginner | counting sequences with several back-reads |
| 3 | Fewest Bundles to Fill an Order | Beginner | minimum table with `Infinity` |
| 4 | Coin Combinations Table | Beginner | counting combinations, choices outside |
| 5 | Swap the Loops | Beginner | fix a loop-nesting bug |
| 6 | Best Run Ending Here | Beginner | "best ending at i" table |
| 7 | Longest Rising Streak Table | Beginner | table over adjacent elements |
| 8 | Rolling Toll Count | Beginner | space optimisation to variables |
| 9 | Cheapest Crossing With Hops Up to k | Beginner | minimum over a window of earlier cells |
| 10 | Strings With No Double Ones | Beginner | two-state counting table |
| 11 | Count Dance Pairings | Beginner | recurrence with a multiplier |
| 12 | Fewest Squares Table | Beginner | minimum over perfect squares |
| 13 | Break a Rope for Best Product | Beginner | max over split points |
| 14 | Rebuild the Coins Used | Beginner | store the choice and rebuild |
| 15 | Longest Rising Subsequence Table | Beginner | LIS in O(n²) |
| 16 | Rabbit Pairs: Recurrence to Loop | Beginner | convert recursion to a table |
| 17 | Rod Revenue Table | Beginner | unbounded maximum |
| 18 | Cheapest Route Down-Right | Beginner | 2D grid, first row and column |
| 19 | Treasure Grid Maximum | Beginner | 2D grid maximum |
| 20 | Cheapest Route in One Row | Beginner | rolling one row of a grid |
| 21 | Longest Shared Stretch | Basic | 2D table, contiguous match resets |
| 22 | Largest Square of Open Cells | Basic | min of three neighbours |
| 23 | Count Square Patches | Basic | summing a square table |
| 24 | Grid Routes via a Waypoint | Basic | combining two table passes |
| 25 | Hit the Exact Weight | Basic | 0/1 yes/no table, downward loop |
| 26 | Two Equal-Weight Crates | Basic | partition into equal halves |
| 27 | Which Items Go in the Backpack | Basic | 0/1 knapsack with reconstruction |
| 28 | Unlimited Stock Backpack | Basic | unbounded knapsack, upward loop |
| 29 | Print One Longest Rising Subsequence | Basic | LIS with predecessor links |
| 30 | Heaviest Rising Subsequence | Basic | LIS with sums |
| 31 | Longest Mirror Subsequence | Intermediate | substring-range table by length |
| 32 | Palindrome Flag Table | Intermediate | boolean range table, fill order |
| 33 | Dungeon Entry Health | Intermediate | grid filled backwards |
| 34 | Fewest Insertions for a Mirror | Intermediate | reuse a table's answer |
| 35 | Stock Trades With Cooldown | Intermediate | three-state day table |
| 36 | Best Profit With k Trades | Intermediate | state table with a trade count |
| 37 | Trading With a Fee | Intermediate | two-state rolling variables |
| 38 | Cheapest Order to Multiply Matrices | Intermediate | matrix chain by length |
| 39 | Falling Down the Triangle | Intermediate | bottom-up in place |
| 40 | Count Subsequence Spellings | Intermediate | 2D counting table |
| 41 | Rolling Rows for Shared Subsequence Length | Medium | two-row space optimisation |
| 42 | Largest Divisible Group | Medium | sort, then LIS-style with rebuild |
| 43 | Nested Boxes Stack | Medium | sort then LIS on two dimensions |
| 44 | Count Longest Rising Subsequences | Medium | two parallel tables |
| 45 | Shortest Common Supersequence Rebuild | Medium | read a 2D table backwards |
| 46 | Weave Two Strings Into One | Medium | 2D yes/no table, rolled |
| 47 | Match a Pattern With Wildcards | Medium | 2D yes/no with `*` and `?` |
| 48 | Minimum Difference Between Two Piles | Medium | subset-sum table, then scan |
| 49 | Budgeted Message Set | Medium | 0/1 knapsack with two budgets |
| 50 | Mountain Subsequence | Medium | two tables, combined |

## Problems

### Problem 01: Triangular Table

- **Difficulty:** Beginner
- **Concepts:** 1D table, base case, reading the previous cell
- **Problem description:** The `i`-th triangular number is `1 + 2 + ... + i` (the dots in a triangle of `i` rows). Fill a table so that `table[i]` holds the `i`-th triangular number, using the previous cell instead of adding from scratch.
- **Input:** `n`, a whole number.
- **Output:** An array of length `n + 1` with `table[i]` for `i` from 0 to `n`.
- **Constraints:** `0 <= n <= 1000`.
- **Example:**

  ```text
  Input:  triangularTable(4)
  Output: [0, 1, 3, 6, 10]
  Input:  triangularTable(0)
  Output: [0]
  ```

- **Explanation:** `table[3] = table[2] + 3 = 3 + 3 = 6`. With `n = 0` only the base case exists.
- **Hints:**
  - **Hint 1:** Each row of the triangle adds one new row of dots.
  - **Hint 2:** The table needs `n + 1` slots because index 0 is a real state.
  - **Hint 3:** `table[0] = 0`; for `i` from 1 to `n`, `table[i] = table[i - 1] + i`.
- **Starter code:**

  ```js
  function triangularTable(n) {
    // TODO: build and return the table
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Toll Sequences Table

- **Difficulty:** Beginner
- **Concepts:** counting table, several earlier cells, order matters
- **Problem description:** A toll road accepts payments of 1, 3 or 4 credits at a time. Count the different **sequences** of payments that add up to exactly `total`. `1 + 3` and `3 + 1` are different sequences.
- **Input:** `total`, the credits to pay.
- **Output:** The number of sequences.
- **Constraints:** `0 <= total <= 40`. The empty sequence pays 0, so `total = 0` gives 1.
- **Example:**

  ```text
  Input:  tollSequences(4)
  Output: 4        (1+1+1+1, 1+3, 3+1, 4)
  Input:  tollSequences(6)
  Output: 9
  ```

- **Explanation:** For 4: the last payment is 1 (leaving 3, which has 2 sequences), 3 (leaving 1, one sequence) or 4 (leaving 0, one sequence): `2 + 1 + 1 = 4`.
- **Hints:**
  - **Hint 1:** Think about the **last** payment made.
  - **Hint 2:** `ways[t]` adds the ways for `t - 1`, `t - 3` and `t - 4`, when those exist.
  - **Hint 3:** `ways[0] = 1`; for `t` from 1 to `total`, add `ways[t - step]` for each step `<= t`.
- **Starter code:**

  ```js
  function tollSequences(total) {
    // TODO: fill ways[0..total] and return ways[total]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Fewest Bundles to Fill an Order

- **Difficulty:** Beginner
- **Concepts:** minimum table, `Infinity`, impossible states
- **Problem description:** A warehouse ships items in bundles of fixed sizes, with as many bundles of each size as needed. Find the fewest bundles that hold exactly `order` items, or `-1` when no mix of bundles works.
- **Input:** `sizes`, an array of bundle sizes (positive whole numbers); `order`, the item count.
- **Output:** The fewest bundles, or `-1`.
- **Constraints:** `1 <= sizes.length <= 10`, `0 <= order <= 1000`.
- **Example:**

  ```text
  Input:  fewestBundles([4, 7, 10], 14)
  Output: 2
  Input:  fewestBundles([5], 7)
  Output: -1
  ```

- **Explanation:** `7 + 7` (or `10 + 4`) uses two bundles. Bundles of 5 can only make multiples of 5.
- **Hints:**
  - **Hint 1:** What is the fewest bundles for an order of 0?
  - **Hint 2:** Start every other cell at `Infinity`, so impossible orders stay impossible.
  - **Hint 3:** `fewest[t] = min(fewest[t - size] + 1)` over sizes `<= t`; answer `-1` if `fewest[order]` is still `Infinity`.
- **Starter code:**

  ```js
  function fewestBundles(sizes, order) {
    // TODO: fill fewest[0..order] and return the answer or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Coin Combinations Table

- **Difficulty:** Beginner
- **Concepts:** counting combinations, coin loop outside
- **Problem description:** Count the different **combinations** of coins (order does not matter, unlimited supply) that add up to `amount`. `1 + 2` and `2 + 1` are the same combination.
- **Input:** `coins`, an array of distinct positive coin values; `amount`.
- **Output:** The number of combinations.
- **Constraints:** `0 <= amount <= 500`; the answer fits in a normal JavaScript number. `amount = 0` gives 1.
- **Example:**

  ```text
  Input:  coinCombinations([1, 2, 5], 5)
  Output: 4        (5, 2+2+1, 2+1+1+1, 1+1+1+1+1)
  Input:  coinCombinations([2], 3)
  Output: 0
  ```

- **Explanation:** Decide how many of each coin to use. Coin 5 once, or not at all and then 2s and 1s: three more.
- **Hints:**
  - **Hint 1:** Handle one coin at a time, from the first to the last.
  - **Hint 2:** After processing a coin, `ways[t]` counts combinations using only the coins seen so far.
  - **Hint 3:** `ways[0] = 1`; for each coin, for `t` from `coin` up to `amount`: `ways[t] += ways[t - coin]`.
- **Starter code:**

  ```js
  function coinCombinations(coins, amount) {
    // TODO: coins in the outer loop, totals in the inner loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Swap the Loops

- **Difficulty:** Beginner
- **Concepts:** loop nesting decides what is counted
- **Problem description:** The same recurrence counts **combinations** or **sequences** depending on which loop is outside. Write one function that returns both counts for unlimited coins.
- **Input:** `coins`, an array of distinct positive values; `amount`.
- **Output:** An object `{ combinations, sequences }`.
- **Constraints:** `0 <= amount <= 100`.
- **Example:**

  ```text
  Input:  compareCounts([1, 2], 3)
  Output: { combinations: 2, sequences: 3 }
  Input:  compareCounts([3], 6)
  Output: { combinations: 1, sequences: 1 }
  ```

- **Explanation:** For 3: combinations are `1+1+1` and `1+2`; sequences also count `2+1`.
- **Hints:**
  - **Hint 1:** Build two separate tables, both starting with `[0] = 1`.
  - **Hint 2:** Combinations: coins outside. Sequences: totals outside.
  - **Hint 3:** Both use `ways[t] += ways[t - coin]`; only the nesting order differs, and sequences need `coin <= t`.
- **Starter code:**

  ```js
  function compareCounts(coins, amount) {
    // TODO: return { combinations, sequences }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Best Run Ending Here

- **Difficulty:** Beginner
- **Concepts:** "best ending at index i" table, contiguous runs
- **Problem description:** Given daily profits (some negative), find the largest total of any non-empty run of **consecutive** days. Let `endingHere[i]` be the best run total that ends exactly on day `i`.
- **Input:** `profits`, a non-empty array of integers.
- **Output:** The largest run total.
- **Constraints:** `1 <= profits.length <= 10000`.
- **Example:**

  ```text
  Input:  bestRunSum([2, -3, 4, -1, 2, 1, -5, 4])
  Output: 6        (the run 4, -1, 2, 1)
  Input:  bestRunSum([-3, -1, -2])
  Output: -1
  ```

- **Explanation:** A run ending on day `i` either starts there or extends the best run ending on day `i - 1`.
- **Hints:**
  - **Hint 1:** The best overall run ends somewhere. Find the best run for each ending day.
  - **Hint 2:** Extending a negative total only hurts, so start fresh instead.
  - **Hint 3:** `endingHere[i] = max(profits[i], endingHere[i - 1] + profits[i])`; the answer is the largest cell.
- **Starter code:**

  ```js
  function bestRunSum(profits) {
    // TODO: fill endingHere and return its maximum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Longest Rising Streak Table

- **Difficulty:** Beginner
- **Concepts:** table over neighbouring elements, reset rule
- **Problem description:** A streak is a run of **neighbouring** readings where each is strictly bigger than the one before. Return the length of the longest streak. `streak[i]` is the length of the streak ending at index `i`.
- **Input:** `readings`, an array of numbers (may be empty).
- **Output:** The length of the longest streak, or 0 for an empty array.
- **Constraints:** `0 <= readings.length <= 10000`.
- **Example:**

  ```text
  Input:  longestStreak([1, 3, 5, 4, 7, 8, 9, 2])
  Output: 4        (4, 7, 8, 9)
  Input:  longestStreak([5, 5, 5])
  Output: 1
  ```

- **Explanation:** `streak` is `1 2 3 1 2 3 4 1`; the largest is 4. Equal readings break a strictly rising streak.
- **Hints:**
  - **Hint 1:** Every single reading is a streak of length 1.
  - **Hint 2:** Compare each reading with its left neighbour only.
  - **Hint 3:** If `readings[i] > readings[i - 1]` then `streak[i] = streak[i - 1] + 1`, otherwise 1; track the largest.
- **Starter code:**

  ```js
  function longestStreak(readings) {
    // TODO: return the longest strictly rising streak
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Rolling Toll Count

- **Difficulty:** Beginner
- **Concepts:** space optimisation, three rolling variables
- **Problem description:** A gate accepts payments of exactly 2 or 3 credits. Count the **sequences** of payments that add up to `total`. A full table works, but write it with three variables and no array, because each cell reads only the three cells before it.
- **Input:** `total`, the credits to pay.
- **Output:** The number of sequences (0 when impossible).
- **Constraints:** `0 <= total <= 60`. `total = 0` gives 1.
- **Example:**

  ```text
  Input:  rollingTollCount(7)
  Output: 3        (2+2+3, 2+3+2, 3+2+2)
  Input:  rollingTollCount(1)
  Output: 0
  ```

- **Explanation:** `ways[t] = ways[t - 2] + ways[t - 3]`. The cells 0 to 7 are `1 0 1 1 1 2 2 3`.
- **Hints:**
  - **Hint 1:** Write the full table for a small total first.
  - **Hint 2:** Handle totals 0, 1 and 2 directly; start the loop at 3.
  - **Hint 3:** Keep `a, b, c` for the cells `t - 3, t - 2, t - 1`; `next = a + b`; then shift `a = b; b = c; c = next`.
- **Starter code:**

  ```js
  function rollingTollCount(total) {
    // TODO: three variables instead of an array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Cheapest Crossing With Hops Up to k

- **Difficulty:** Beginner
- **Concepts:** minimum over a window of earlier cells
- **Problem description:** Stones in a row each charge a fee when you land on them. You start on stone 0 (and pay its fee) and each hop moves forward 1 to `k` stones. Find the smallest total fee to land on the last stone.
- **Input:** `fees`, an array of non-negative numbers; `k`, the longest hop.
- **Output:** The smallest total fee including the first and last stones.
- **Constraints:** `1 <= fees.length <= 1000`, `1 <= k <= 20`.
- **Example:**

  ```text
  Input:  cheapestCrossing([1, 5, 2, 8, 1], 2)
  Output: 4        (stones 0, 2, 4: 1 + 2 + 1)
  Input:  cheapestCrossing([4], 3)
  Output: 4
  ```

- **Explanation:** `best` is `1 6 3 11 4`. Stone 3 comes from stone 2 or 1; stone 4 from stone 2 or 3.
- **Hints:**
  - **Hint 1:** What is the cheapest way to land on stone 0?
  - **Hint 2:** Stone `i` can be reached from any of the `k` stones before it (those that exist).
  - **Hint 3:** `best[i] = fees[i] + min(best[i - hop])` for hop from 1 to `min(k, i)`.
- **Starter code:**

  ```js
  function cheapestCrossing(fees, k) {
    // TODO: fill best[0..n-1] and return the last cell
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Strings With No Double Ones

- **Difficulty:** Beginner
- **Concepts:** two-state table, state from the previous column
- **Problem description:** Count the binary strings (only `0` and `1`) of a given length that never contain two `1`s next to each other. Keep two tables: strings that end in `0` and strings that end in `1`.
- **Input:** `length`, the string length.
- **Output:** The number of valid strings.
- **Constraints:** `0 <= length <= 50`. The empty string counts, so `length = 0` gives 1.
- **Example:**

  ```text
  Input:  noDoubleOnes(3)
  Output: 5        (000, 001, 010, 100, 101)
  Input:  noDoubleOnes(1)
  Output: 2
  ```

- **Explanation:** Strings of length 2 are `00, 01, 10`: two end in `0`, one ends in `1`. A `0` may follow anything; a `1` may follow only a `0`.
- **Hints:**
  - **Hint 1:** Split the strings by their last character.
  - **Hint 2:** Which strings may a new `1` be added to? Which may a new `0` be added to?
  - **Hint 3:** `endZero[i] = endZero[i - 1] + endOne[i - 1]`; `endOne[i] = endZero[i - 1]`; answer is their sum at `length`.
- **Starter code:**

  ```js
  function noDoubleOnes(length) {
    // TODO: fill endZero and endOne, return their sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Count Dance Pairings

- **Difficulty:** Beginner
- **Concepts:** counting table, recurrence with a multiplier
- **Problem description:** At a dance, each of `people` guests either dances alone or is paired with exactly one other guest. Count the different ways the guests can be arranged. Only who dances with whom matters.
- **Input:** `people`, the number of guests.
- **Output:** The number of arrangements.
- **Constraints:** `0 <= people <= 20`. With no guests there is exactly 1 arrangement.
- **Example:**

  ```text
  Input:  dancePairings(4)
  Output: 10
  Input:  dancePairings(1)
  Output: 1
  ```

- **Explanation:** Look at the last guest. Alone: the other `n - 1` guests are arranged in `ways[n - 1]` ways. Paired with one of `n - 1` others: `(n - 1)` choices, and the remaining `n - 2` guests are arranged in `ways[n - 2]` ways. For 4: `ways[3] + 3 * ways[2] = 4 + 3 * 2 = 10`.
- **Hints:**
  - **Hint 1:** Focus on one guest and ask what they do.
  - **Hint 2:** A pairing choice multiplies, because for each partner the rest is independent.
  - **Hint 3:** `ways[0] = ways[1] = 1`; `ways[n] = ways[n - 1] + (n - 1) * ways[n - 2]`.
- **Starter code:**

  ```js
  function dancePairings(people) {
    // TODO: fill ways[0..people]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fewest Squares Table

- **Difficulty:** Beginner
- **Concepts:** minimum table, choices are perfect squares
- **Problem description:** Write `n` as a sum of perfect squares (1, 4, 9, 16, ...), each usable any number of times. Return the fewest squares needed.
- **Input:** `n`, a non-negative whole number.
- **Output:** The fewest squares that add up to `n` (0 for `n = 0`).
- **Constraints:** `0 <= n <= 5000`.
- **Example:**

  ```text
  Input:  fewestSquares(12)
  Output: 3        (4 + 4 + 4)
  Input:  fewestSquares(13)
  Output: 2        (4 + 9)
  ```

- **Explanation:** 12 cannot be made from two squares (`9 + 3`, `4 + 8` fail), so three is the best. Every `n` can be made from `n` ones, so the table never stays impossible.
- **Hints:**
  - **Hint 1:** This is the coin table where the "coins" are squares.
  - **Hint 2:** For each total, try every square `s * s <= total`.
  - **Hint 3:** `fewest[0] = 0`; `fewest[t] = min(fewest[t - s * s] + 1)` over `s * s <= t`.
- **Starter code:**

  ```js
  function fewestSquares(n) {
    // TODO: fill fewest[0..n] and return fewest[n]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Break a Rope for Best Product

- **Difficulty:** Beginner
- **Concepts:** maximum table, choice of split point
- **Problem description:** A rope of whole-number `length` must be cut into at least two pieces with whole-number lengths. Return the largest possible product of the piece lengths.
- **Input:** `length`, the rope length.
- **Output:** The largest product.
- **Constraints:** `2 <= length <= 60`.
- **Example:**

  ```text
  Input:  bestProductOfPieces(10)
  Output: 36       (3 * 3 * 4)
  Input:  bestProductOfPieces(2)
  Output: 1        (1 * 1)
  ```

- **Explanation:** For 10, pieces 3, 3, 4 give 36. The best table for 2 to 6 is `1 2 4 6 9`.
- **Hints:**
  - **Hint 1:** Cut off a first piece of length `p`. The rest is either kept whole or cut further.
  - **Hint 2:** The rest contributes the larger of `rest` and `best[rest]`.
  - **Hint 3:** `best[t] = max(p * max(t - p, best[t - p]))` for `p` from 1 to `t - 1`.
- **Starter code:**

  ```js
  function bestProductOfPieces(length) {
    // TODO: fill best[2..length]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Rebuild the Coins Used

- **Difficulty:** Beginner
- **Concepts:** reconstruction by re-deriving the choice
- **Problem description:** Return the actual fewest coins for `amount`. Do **not** store a `lastCoin` table. Fill the usual `fewest` table, then walk backwards from `amount`: a coin `c` was used when `fewest[left - c] + 1 === fewest[left]`.
- **Input:** `coins`, distinct positive values (unlimited supply); `amount`.
- **Output:** The coins in increasing order, `[]` for amount 0, or `null` if impossible. Examples have a single answer.
- **Constraints:** `0 <= amount <= 1000`, `1 <= coins.length <= 8`.
- **Example:**

  ```text
  Input:  coinsForAmount([1, 5, 6], 11)
  Output: [5, 6]
  Input:  coinsForAmount([2], 3)
  Output: null
  ```

- **Explanation:** `fewest[11] = 2`. Coin 5 fits (`fewest[6] + 1 = 2`), leaving 6, where coin 6 fits (`fewest[0] + 1 = 1`).
- **Hints:**
  - **Hint 1:** The table already says which neighbour was best.
  - **Hint 2:** From `left`, find a coin whose neighbour cell is exactly one smaller in count.
  - **Hint 3:** Repeat `while left > 0`: find that coin, push it, subtract it. Sort at the end.
- **Starter code:**

  ```js
  function coinsForAmount(coins, amount) {
    // TODO: fill fewest, then walk backwards to collect the coins
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Longest Rising Subsequence Table

- **Difficulty:** Beginner
- **Concepts:** "ending here" table, O(n²) with an inner loop over earlier cells
- **Problem description:** A subsequence keeps the original order but may skip numbers. Return the length of the longest **strictly increasing** subsequence. `endingHere[i]` is the longest one that ends at index `i`.
- **Input:** `numbers`, an array of integers (may be empty).
- **Output:** The length of the longest strictly increasing subsequence.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  risingLength([10, 9, 2, 5, 3, 7, 101, 18])
  Output: 4        (2, 3, 7, 18)
  Input:  risingLength([7, 7, 7])
  Output: 1
  ```

- **Explanation:** For 18, the earlier smaller numbers 2, 5, 3, 7 end at lengths 1, 2, 2, 3, so 18 ends at length 4.
- **Hints:**
  - **Hint 1:** Every number alone is a rising subsequence of length 1.
  - **Hint 2:** For index `i`, look at every earlier index `j` with a smaller number.
  - **Hint 3:** `endingHere[i] = 1 + max(endingHere[j])` over `j < i` with `numbers[j] < numbers[i]`; answer is the largest cell.
- **Starter code:**

  ```js
  function risingLength(numbers) {
    // TODO: fill endingHere and return its maximum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Rabbit Pairs: Recurrence to Loop

- **Difficulty:** Beginner
- **Concepts:** converting a recursion to a table
- **Problem description:** A farm starts with one new pair of rabbits. A pair needs one month to mature; after that, each month, every mature pair has a litter of 3 new pairs. The recursive rule is `pairs(1) = 1`, `pairs(2) = 1`, `pairs(m) = pairs(m - 1) + 3 * pairs(m - 2)`, but it recomputes the same months over and over. Write the bottom-up loop.
- **Input:** `month`, a whole number of at least 1.
- **Output:** The number of pairs in that month.
- **Constraints:** `1 <= month <= 30`.
- **Example:**

  ```text
  Input:  rabbitPairs(5)
  Output: 19
  Input:  rabbitPairs(1)
  Output: 1
  ```

- **Explanation:** Months 1 to 5 are `1, 1, 4, 7, 19`: month 5 is `7 + 3 * 4 = 19`.
- **Hints:**
  - **Hint 1:** The recursion reads only smaller months.
  - **Hint 2:** The base cases of the recursion become the first two cells of the table.
  - **Hint 3:** `pairs[1] = pairs[2] = 1`; for `m` from 3 up, `pairs[m] = pairs[m - 1] + 3 * pairs[m - 2]`.
- **Starter code:**

  ```js
  function rabbitPairs(month) {
    // TODO: fill pairs[1..month] with a loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Rod Revenue Table

- **Difficulty:** Beginner
- **Concepts:** unbounded maximum, choosing the first piece
- **Problem description:** A rod can be cut into whole-number pieces and each piece length sells at a fixed price. `prices[i]` is the price of a piece of length `i + 1`; pieces longer than `prices.length` cannot be sold. Find the largest total revenue for a rod of the given length.
- **Input:** `prices`, positive numbers; `length`, the rod length.
- **Output:** The largest revenue.
- **Constraints:** `1 <= prices.length <= 20`, `0 <= length <= 200`.
- **Example:**

  ```text
  Input:  rodRevenue([1, 5, 8, 9, 10, 17, 17, 20], 8)
  Output: 22       (cut 2 + 6: 5 + 17)
  Input:  rodRevenue([2, 5], 4)
  Output: 10
  ```

- **Explanation:** Selling the whole 8-piece earns 20, but a 2 and a 6 earn 22. For `[2, 5]` and length 4, two pieces of 2 earn 10.
- **Hints:**
  - **Hint 1:** Choose the length of one piece cut from the end.
  - **Hint 2:** What remains is a smaller rod with its own best revenue.
  - **Hint 3:** `best[0] = 0`; `best[t] = max(prices[p - 1] + best[t - p])` for pieces `p <= min(t, prices.length)`.
- **Starter code:**

  ```js
  function rodRevenue(prices, length) {
    // TODO: fill best[0..length]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Cheapest Route Down-Right

- **Difficulty:** Beginner
- **Concepts:** 2D grid, first row and column, blocked cells
- **Problem description:** A delivery robot starts at the top-left of a grid and moves only **right or down** to the bottom-right. Each open cell has a positive cost to enter (the start's cost counts too). A cell marked `-1` is blocked. Return the smallest total cost, or `-1` if no route exists.
- **Input:** `grid`, a non-empty rectangle of whole numbers (`-1` for blocked).
- **Output:** The smallest total cost, or `-1`.
- **Constraints:** `1 <= rows, cols <= 100`.
- **Example:**

  ```text
  Input:  cheapestRoute([[1, 3, 1], [1, -1, 1], [4, 2, 1]])
  Output: 7        (1 + 3 + 1 + 1 + 1)
  Input:  cheapestRoute([[1, -1], [-1, 1]])
  Output: -1
  ```

- **Explanation:** The middle cell is blocked, so only the top-right route (7) and the bottom-left route (9) remain.
- **Hints:**
  - **Hint 1:** A blocked cell can never be reached, so it should stay `Infinity`.
  - **Hint 2:** An open cell takes the smaller of its up and left cells, if they exist.
  - **Hint 3:** If the smaller neighbour is `Infinity`, the cell stays `Infinity`; at the end map `Infinity` to `-1`.
- **Starter code:**

  ```js
  function cheapestRoute(grid) {
    // TODO: fill a cost table of the same shape as the grid
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Treasure Grid Maximum

- **Difficulty:** Beginner
- **Concepts:** 2D grid maximum, three incoming moves, negative values
- **Problem description:** Each cell holds a treasure (positive) or a trap (negative). From the top-left you may move right, down or diagonally down-right, ending at the bottom-right. Return the largest possible total, counting both end cells.
- **Input:** `grid`, a non-empty rectangle of integers.
- **Output:** The largest total.
- **Constraints:** `1 <= rows, cols <= 100`.
- **Example:**

  ```text
  Input:  treasureMax([[1, -5], [-5, 2]])
  Output: 3        (diagonal: 1 + 2)
  Input:  treasureMax([[1, 2, 3], [4, 5, 6]])
  Output: 16       (1 + 4 + 5 + 6)
  ```

- **Explanation:** In the first grid, going around costs a `-5`. In the second, the best route goes down first.
- **Hints:**
  - **Hint 1:** A cell can be entered from up, left or diagonally up-left, when those exist.
  - **Hint 2:** Start each cell's best at `-Infinity` and compare with each neighbour that exists.
  - **Hint 3:** `best[r][c] = grid[r][c] + max(best[r - 1][c], best[r][c - 1], best[r - 1][c - 1])`, with the start cell as the base.
- **Starter code:**

  ```js
  function treasureMax(grid) {
    // TODO: fill best[row][col] and return the last cell
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Cheapest Route in One Row

- **Difficulty:** Beginner
- **Concepts:** rolling one row, space optimisation of a grid
- **Problem description:** Solve the cheapest right-or-down route (all costs positive, no blocked cells) using a **single array of `cols` numbers** instead of a full table. Each cell reads the cell above (the old value of the same slot) and the cell to its left (the slot just updated).
- **Input:** `grid`, a non-empty rectangle of positive numbers.
- **Output:** The smallest total cost from top-left to bottom-right, including both.
- **Constraints:** `1 <= rows, cols <= 500`.
- **Example:**

  ```text
  Input:  cheapestRouteRolling([[1, 3, 1], [1, 5, 1], [4, 2, 1]])
  Output: 7
  Input:  cheapestRouteRolling([[5]])
  Output: 5
  ```

- **Explanation:** The row after each grid row is `[1, 4, 5]`, `[2, 7, 6]`, `[6, 8, 7]`; the answer is the last slot.
- **Hints:**
  - **Hint 1:** Before a slot is overwritten it still holds the value from the row above.
  - **Hint 2:** The first column has no left neighbour; the first row has no "above" yet.
  - **Hint 3:** Start the row as `Infinity` except `row[0] = 0`; then `row[0] += cost`, and `row[c] = min(row[c], row[c - 1]) + cost`.
- **Starter code:**

  ```js
  function cheapestRouteRolling(grid) {
    // TODO: one array of grid[0].length numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Longest Shared Stretch

- **Difficulty:** Basic
- **Concepts:** 2D table over two texts, reset to 0 on a mismatch
- **Problem description:** Return the length of the longest stretch of **side-by-side** letters that appears in both words (a common substring). `table[i][j]` is the length of the common stretch that ends at `first[i - 1]` and `second[j - 1]`.
- **Input:** `first`, `second`: two strings.
- **Output:** The length of the longest common substring.
- **Constraints:** `0 <= length <= 500` for each string.
- **Example:**

  ```text
  Input:  longestSharedStretch('photograph', 'tomography')
  Output: 6        ("ograph")
  Input:  longestSharedStretch('abc', 'xyz')
  Output: 0
  ```

- **Explanation:** When the letters match, the stretch extends the one ending one letter earlier in both words. When they differ, the stretch is broken.
- **Hints:**
  - **Hint 1:** Use an empty row and column of zeros for "no letters yet".
  - **Hint 2:** Compare `first[i - 1]` with `second[j - 1]`; a mismatch means 0.
  - **Hint 3:** Match: `table[i][j] = table[i - 1][j - 1] + 1`. Keep the largest cell seen; it can be anywhere.
- **Starter code:**

  ```js
  function longestSharedStretch(first, second) {
    // TODO: fill the (first.length + 1) x (second.length + 1) table
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Largest Square of Open Cells

- **Difficulty:** Basic
- **Concepts:** grid table, minimum of three neighbours
- **Problem description:** A grid has open cells (`1`) and blocked cells (`0`). Find the area (side times side) of the largest square made only of open cells. `size[r][c]` is the side of the largest open square whose **bottom-right corner** is `(r, c)`.
- **Input:** `grid`, a non-empty rectangle of 0s and 1s.
- **Output:** The area of the largest open square (0 if none).
- **Constraints:** `1 <= rows, cols <= 200`.
- **Example:**

  ```text
  Input:  largestOpenSquare([[1,0,1,0,0],[1,0,1,1,1],[1,1,1,1,1],[1,0,0,1,0]])
  Output: 4
  Input:  largestOpenSquare([[0]])
  Output: 0
  ```

- **Explanation:** The best square has side 2 (rows 1 to 2, columns 2 to 3). No 3 by 3 block is fully open.
- **Hints:**
  - **Hint 1:** A blocked cell has size 0; an open cell on the top row or left column has size 1.
  - **Hint 2:** A square of side `s` at the corner needs squares of side `s - 1` above, left and diagonal.
  - **Hint 3:** Open interior cell: `size = 1 + min(up, left, diagonal)`. Answer is the biggest side squared.
- **Starter code:**

  ```js
  function largestOpenSquare(grid) {
    // TODO: fill size[r][c], return the biggest side squared
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Count Square Patches

- **Difficulty:** Basic
- **Concepts:** reading a whole table, not one cell
- **Problem description:** Count **all** the squares of any size (1 by 1, 2 by 2, ...) made only of open cells (`1`). Squares at different positions or sizes are counted separately. If `size[r][c]` is the largest square with its bottom-right corner at `(r, c)`, that cell is the corner of exactly `size[r][c]` squares.
- **Input:** `grid`, a non-empty rectangle of 0s and 1s.
- **Output:** The number of open squares.
- **Constraints:** `1 <= rows, cols <= 200`.
- **Example:**

  ```text
  Input:  countSquarePatches([[1,1,1],[1,1,1],[1,1,1]])
  Output: 14       (9 of size 1, 4 of size 2, 1 of size 3)
  Input:  countSquarePatches([[0,1],[1,0]])
  Output: 2
  ```

- **Explanation:** The size table of the first grid is `1 1 1 / 1 2 2 / 1 2 3`, which sums to 14.
- **Hints:**
  - **Hint 1:** Build the same table as for the largest square.
  - **Hint 2:** If the biggest square at a corner has side 3, then side 2 and side 1 also fit at that corner.
  - **Hint 3:** Add every cell of the table to a running total.
- **Starter code:**

  ```js
  function countSquarePatches(grid) {
    // TODO: fill size[r][c] and add all cells
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Grid Routes via a Waypoint

- **Difficulty:** Basic
- **Concepts:** counting grid table, two passes combined by multiplication
- **Problem description:** Move only right or down from the top-left to the bottom-right of a grid where `1` is a wall and `0` is open. Count the routes that pass through the checkpoint cell. Count routes from the start to the checkpoint, count routes from the checkpoint to the end, and combine them.
- **Input:** `grid`, a rectangle of 0s and 1s; `checkRow`, `checkCol`, the checkpoint.
- **Output:** The number of routes through the checkpoint (0 if the checkpoint, start or end is a wall).
- **Constraints:** `1 <= rows, cols <= 15`; the checkpoint is inside the grid.
- **Example:**

  ```text
  Input:  routesViaCheckpoint([[0,0,0],[0,0,0],[0,0,0]], 1, 1)
  Output: 4
  Input:  routesViaCheckpoint([[0,1,0],[0,0,0],[0,0,0]], 1, 1)
  Output: 2
  ```

- **Explanation:** In an open 3 by 3 grid there are 2 routes to the middle and 2 from it: `2 * 2 = 4`. With the wall at the top, only 1 route reaches the middle, so `1 * 2 = 2`.
- **Hints:**
  - **Hint 1:** Every route through the checkpoint is a route to it followed by a route from it.
  - **Hint 2:** One helper that counts routes between two cells can serve both halves.
  - **Hint 3:** `ways[r][c] = ways[r - 1][c] + ways[r][c - 1]` for open cells, 0 for walls; multiply the two counts.
- **Starter code:**

  ```js
  function routesViaCheckpoint(grid, checkRow, checkCol) {
    // TODO: count start -> checkpoint and checkpoint -> end, multiply
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Hit the Exact Weight

- **Difficulty:** Basic
- **Concepts:** 0/1 yes/no table, capacity loop downwards
- **Problem description:** Each item can be used **at most once**. Decide whether some choice of items has total weight exactly `target`. Use one array `reachable` where `reachable[t]` says "some chosen items weigh exactly `t`".
- **Input:** `weights`, an array of positive whole numbers; `target`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= weights.length <= 100`, `0 <= target <= 5000`. Target 0 is always `true` (choose nothing).
- **Example:**

  ```text
  Input:  canMakeWeight([3, 34, 4, 12, 5, 2], 9)
  Output: true     (4 + 5)
  Input:  canMakeWeight([3, 34, 4], 10)
  Output: false
  ```

- **Explanation:** With 4 and 5 chosen the total is 9. No choice from 3, 34 and 4 reaches 10 (possible totals: 0, 3, 4, 7, 34, ...).
- **Hints:**
  - **Hint 1:** Process one item at a time and update which totals become reachable.
  - **Hint 2:** Totals reachable with the item come from totals reachable without it, plus its weight.
  - **Hint 3:** For each weight `w`, for `t` from `target` down to `w`: `reachable[t] = reachable[t] || reachable[t - w]`.
- **Starter code:**

  ```js
  function canMakeWeight(weights, target) {
    // TODO: one boolean array, loop totals downwards
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Two Equal-Weight Crates

- **Difficulty:** Basic
- **Concepts:** partition into equal halves, reduction to subset sum
- **Problem description:** Packages must be loaded into two crates so that both crates weigh exactly the same, and every package goes into one of them. Decide whether that is possible. If the total weight is odd it cannot be; otherwise look for a group of packages that weighs exactly half.
- **Input:** `weights`, an array of positive whole numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= weights.length <= 100`, each weight at most 200. An empty array gives `true`.
- **Example:**

  ```text
  Input:  canSplitEvenly([1, 5, 11, 5])
  Output: true     (11 against 1 + 5 + 5)
  Input:  canSplitEvenly([1, 2, 3, 5])
  Output: false
  ```

- **Explanation:** The total of the first is 22 and 11 can be made. The total of the second is 11, which is odd.
- **Hints:**
  - **Hint 1:** If one crate weighs half the total, the other does too.
  - **Hint 2:** Rule out odd totals first.
  - **Hint 3:** Fill a 0/1 yes/no table up to `total / 2` (totals downwards) and read the last cell.
- **Starter code:**

  ```js
  function canSplitEvenly(weights) {
    // TODO: check parity, then a subset-sum table to half the total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Which Items Go in the Backpack

- **Difficulty:** Basic
- **Concepts:** 0/1 knapsack, 2D table, reconstruction
- **Problem description:** Each item has a weight and a value and can be taken once. Find the largest total value that fits in `capacity`, and also **which** items give it. Fill `table[item][room]`, the best value using the first `item` items and `room` capacity, then walk back from the last cell: if `table[item][room]` differs from `table[item - 1][room]`, item `item - 1` was taken.
- **Input:** `weights`, `values` (same length, positive whole numbers); `capacity`.
- **Output:** An object `{ value, items }` where `items` lists the taken indexes in increasing order. The examples have a single best choice.
- **Constraints:** `0 <= weights.length <= 100`, `0 <= capacity <= 1000`.
- **Example:**

  ```text
  Input:  packBackpack([1, 3, 4, 5], [1, 4, 5, 7], 7)
  Output: { value: 9, items: [1, 2] }
  Input:  packBackpack([2, 3], [3, 4], 1)
  Output: { value: 0, items: [] }
  ```

- **Explanation:** Items 1 and 2 weigh `3 + 4 = 7` and are worth `4 + 5 = 9`. Nothing fits capacity 1 in the second example.
- **Hints:**
  - **Hint 1:** Keep the whole 2D table; a rolled row cannot be walked back.
  - **Hint 2:** Walk `item` from the last to 1 with a moving `room`.
  - **Hint 3:** If the cell differs from the cell above, take the item and subtract its weight from `room`; finally reverse the list.
- **Starter code:**

  ```js
  function packBackpack(weights, values, capacity) {
    // TODO: fill table[item][room], then walk back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Unlimited Stock Backpack

- **Difficulty:** Basic
- **Concepts:** unbounded knapsack, capacity loop upwards
- **Problem description:** A shop has unlimited copies of each item. Each item has a weight and a value. Find the largest total value that fits within `capacity`. Use one array and decide the loop direction on purpose.
- **Input:** `weights`, `values` (same length, positive whole numbers); `capacity`.
- **Output:** The largest total value.
- **Constraints:** `0 <= weights.length <= 100`, `0 <= capacity <= 5000`.
- **Example:**

  ```text
  Input:  unlimitedBackpack([2, 3], [3, 5], 7)
  Output: 11       (3 + 2 + 2: values 5 + 3 + 3)
  Input:  unlimitedBackpack([5], [10], 4)
  Output: 0
  ```

- **Explanation:** One item of weight 3 and two of weight 2 fill capacity 7 for 11. Nothing weighs 4 or less in the second example.
- **Hints:**
  - **Hint 1:** The 0/1 version forbids reusing an item. What loop direction allowed that?
  - **Hint 2:** Here reuse is wanted, so a cell must be able to read an already-updated smaller cell.
  - **Hint 3:** For each item, for `room` from `weight` **up** to `capacity`: `best[room] = max(best[room], best[room - weight] + value)`.
- **Starter code:**

  ```js
  function unlimitedBackpack(weights, values, capacity) {
    // TODO: one array, capacity upwards
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Print One Longest Rising Subsequence

- **Difficulty:** Basic
- **Concepts:** LIS with predecessor links, rebuild
- **Problem description:** Return one longest strictly increasing subsequence, not only its length. Alongside `endingHere`, store `previous[i]`, the index before `i` in its best subsequence (`-1` if none). Update only when a candidate is **strictly** longer, and end at the first index with the maximum length, so ties are decided the same way for everyone.
- **Input:** `numbers`, an array of integers.
- **Output:** The subsequence as an array of values (empty for empty input).
- **Constraints:** `0 <= numbers.length <= 1000`. Examples have a single answer.
- **Example:**

  ```text
  Input:  risingSequence([3, 10, 2, 1, 20])
  Output: [3, 10, 20]
  Input:  risingSequence([5, 4, 3])
  Output: [5]
  ```

- **Explanation:** `endingHere` is `1 2 1 1 3`; 20 extends 10, which extends 3.
- **Hints:**
  - **Hint 1:** Remember which earlier index gave each cell its best length.
  - **Hint 2:** Remember the index where the overall best length ends.
  - **Hint 3:** Follow `previous` from that index back to `-1`, collecting values, then reverse them.
- **Starter code:**

  ```js
  function risingSequence(numbers) {
    // TODO: fill endingHere and previous, then walk back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Heaviest Rising Subsequence

- **Difficulty:** Basic
- **Concepts:** LIS variant, maximise a sum instead of a length
- **Problem description:** Among all strictly increasing subsequences, find the one with the largest **sum** and return that sum. `sumEnding[i]` is the largest sum of a rising subsequence that ends at index `i`. It is not necessarily the longest one.
- **Input:** `numbers`, an array of positive integers (may be empty).
- **Output:** The largest sum (0 for empty input).
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  heaviestRising([1, 101, 2, 3, 100, 4, 5])
  Output: 106      (1 + 2 + 3 + 100)
  Input:  heaviestRising([5, 4, 3])
  Output: 5
  ```

- **Explanation:** Taking 101 alone beats the others (101 + 1 = 102), but 1, 2, 3, 100 gives 106.
- **Hints:**
  - **Hint 1:** Same loops as the length version, different cell meaning.
  - **Hint 2:** A number alone has sum equal to itself.
  - **Hint 3:** `sumEnding[i] = numbers[i] + max(sumEnding[j])` over `j < i` with `numbers[j] < numbers[i]` (0 if none); answer is the largest cell.
- **Starter code:**

  ```js
  function heaviestRising(numbers) {
    // TODO: fill sumEnding and return its maximum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Longest Mirror Subsequence

- **Difficulty:** Intermediate
- **Concepts:** range table filled by length, subsequence (letters may be skipped)
- **Problem description:** Return the length of the longest **subsequence** of a text that reads the same forwards and backwards. Letters may be skipped, but their order is kept. `table[start][end]` is the answer for `text[start..end]`.
- **Input:** `text`, a string.
- **Output:** The length of the longest palindromic subsequence.
- **Constraints:** `0 <= text.length <= 500`.
- **Example:**

  ```text
  Input:  longestMirror('bbbab')
  Output: 4        ("bbbb")
  Input:  longestMirror('cbbd')
  Output: 2        ("bb")
  ```

- **Explanation:** If the two end letters match, they wrap the best answer for the inside, plus 2. If they differ, drop one end and take the better result.
- **Hints:**
  - **Hint 1:** One letter alone is a mirror of length 1.
  - **Hint 2:** The inside range is shorter, so fill ranges by increasing length.
  - **Hint 3:** Equal ends: `table[start + 1][end - 1] + 2` (inside is 0 when the range has length 2). Otherwise `max(table[start + 1][end], table[start][end - 1])`.
- **Starter code:**

  ```js
  function longestMirror(text) {
    // TODO: fill table[start][end] by length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Palindrome Flag Table

- **Difficulty:** Intermediate
- **Concepts:** yes/no range table, a second valid fill order (start backwards)
- **Problem description:** Return the longest palindromic **substring** (letters side by side). Fill `isPalindrome[start][end]` by looping `start` from the last index **down** to 0 and `end` from `start` **up**, instead of by length; check that this order is safe. If several have the same length, return the leftmost.
- **Input:** `text`, a string.
- **Output:** The longest palindromic substring (empty for empty input).
- **Constraints:** `0 <= text.length <= 500`.
- **Example:**

  ```text
  Input:  longestPalindromeText('babad')
  Output: 'bab'
  Input:  longestPalindromeText('cbbd')
  Output: 'bb'
  ```

- **Explanation:** In `babad`, `bab` and `aba` both have length 3, and `bab` is further left.
- **Hints:**
  - **Hint 1:** `isPalindrome[start][end]` reads `[start + 1][end - 1]`, which belongs to a row with a larger `start`.
  - **Hint 2:** With `start` descending, that row is already finished.
  - **Hint 3:** Flag when the ends match and (`end - start < 2` or the inner flag is true). Keep the longest, and on equal length the smaller `start`.
- **Starter code:**

  ```js
  function longestPalindromeText(text) {
    // TODO: fill the flag table with start descending
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Dungeon Entry Health

- **Difficulty:** Intermediate
- **Concepts:** grid filled backwards, defining the state from the end
- **Problem description:** A knight crosses a grid from top-left to bottom-right, moving only right or down. Each cell changes health by its number (negative hurts, positive heals). Health must stay at 1 or more at all times, including after the last cell. Find the smallest starting health. Define `need[r][c]` as the health required **on entering** cell `(r, c)` to finish the dungeon.
- **Input:** `dungeon`, a non-empty rectangle of integers.
- **Output:** The smallest positive starting health.
- **Constraints:** `1 <= rows, cols <= 100`.
- **Example:**

  ```text
  Input:  minimumStartHealth([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]])
  Output: 7
  Input:  minimumStartHealth([[100]])
  Output: 1
  ```

- **Explanation:** The route right, right, down, down needs 7: health goes `7, 5, 2, 5, 6, 1`.
- **Hints:**
  - **Hint 1:** Why does filling from the start fail? The best choice depends on the future.
  - **Hint 2:** Fill from the bottom-right: from a cell you continue to the cheaper-to-finish of the cell below and the cell to the right.
  - **Hint 3:** `need = max(1, min(needBelow, needRight) - dungeon[r][c])`; beyond the last cell the requirement is 1.
- **Starter code:**

  ```js
  function minimumStartHealth(dungeon) {
    // TODO: fill need[r][c] from the bottom-right corner upwards
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Fewest Insertions for a Mirror

- **Difficulty:** Intermediate
- **Concepts:** range table with a cost, filled by length
- **Problem description:** You may insert letters anywhere in a text. Return the fewest insertions that turn it into a palindrome. Use `insertions[start][end]`, the answer for `text[start..end]`.
- **Input:** `text`, a string.
- **Output:** The fewest insertions.
- **Constraints:** `0 <= text.length <= 500`.
- **Example:**

  ```text
  Input:  fewestInsertions('abcd')
  Output: 3
  Input:  fewestInsertions('aab')
  Output: 1        (insert one b: "baab")
  ```

- **Explanation:** For `aab`, matching the end `b` means inserting one `b` at the front.
- **Hints:**
  - **Hint 1:** Look at the two end letters of a range.
  - **Hint 2:** If they match, the cost is the inside's cost; otherwise one insertion fixes one end and you solve a shorter range.
  - **Hint 3:** Equal: `insertions[start + 1][end - 1]` (0 for short ranges). Different: `1 + min(insertions[start + 1][end], insertions[start][end - 1])`.
- **Starter code:**

  ```js
  function fewestInsertions(text) {
    // TODO: fill the table by length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Stock Trades With Cooldown

- **Difficulty:** Intermediate
- **Concepts:** state-machine table, one cell per state per day
- **Problem description:** Given a price for each day, you may buy and sell a share as often as you like, holding at most one share. After a sale you must wait one full day before buying again. Return the largest total profit. Track three states per day: `hold` (own a share), `sold` (just sold today), `rest` (own nothing and free to buy).
- **Input:** `prices`, an array of non-negative numbers (may be empty).
- **Output:** The largest profit (0 if no trade helps).
- **Constraints:** `0 <= prices.length <= 5000`.
- **Example:**

  ```text
  Input:  maxProfitCooldown([1, 2, 3, 0, 2])
  Output: 3        (buy 1, sell 2, cool down, buy 0, sell 2)
  Input:  maxProfitCooldown([1])
  Output: 0
  ```

- **Explanation:** Buy on day 0 (price 1) and sell on day 1 (price 2) for 1. Day 2 is the cooldown. Buy on day 3 (price 0) and sell on day 4 (price 2) for 2. Total 3.
- **Hints:**
  - **Hint 1:** Write which states can lead to which: you can only buy from `rest`; you can only sell from `hold`.
  - **Hint 2:** `sold` today comes from `hold` yesterday; `rest` today comes from `rest` or `sold` yesterday.
  - **Hint 3:** `hold = max(hold, rest - price)`, `sold = hold + price`, `rest = max(rest, sold)` (all using yesterday's values); the answer is `max(sold, rest)` on the last day.
- **Starter code:**

  ```js
  function maxProfitCooldown(prices) {
    // TODO: fill hold, sold, rest for each day
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Best Profit With k Trades

- **Difficulty:** Intermediate
- **Concepts:** state table indexed by trade count, rolling over days
- **Problem description:** Given daily prices, you may complete at most `k` buy-then-sell trades, holding at most one share at a time. Return the largest profit. For each trade number `j`, track `buy[j]` (best money after the `j`-th buy) and `sell[j]` (best money after the `j`-th sale), updating both for every price.
- **Input:** `k`, the maximum number of trades; `prices`, an array of non-negative numbers.
- **Output:** The largest profit.
- **Constraints:** `0 <= k <= 100`, `0 <= prices.length <= 1000`.
- **Example:**

  ```text
  Input:  maxProfitKTrades(2, [3, 2, 6, 5, 0, 3])
  Output: 7        (buy 2, sell 6; buy 0, sell 3)
  Input:  maxProfitKTrades(1, [7, 1, 5, 3, 6, 4])
  Output: 5
  ```

- **Explanation:** With two trades the best pair is `6 - 2 = 4` and `3 - 0 = 3`. With one trade it is buy 1, sell 6.
- **Hints:**
  - **Hint 1:** A `j`-th buy can only happen after `j - 1` sales have finished.
  - **Hint 2:** `sell[0]` is 0: no trades, no profit. Start every `buy[j]` at `-Infinity`.
  - **Hint 3:** For each price and each `j` from 1 to `k`: `buy[j] = max(buy[j], sell[j - 1] - price)`; `sell[j] = max(sell[j], buy[j] + price)`. Answer: `sell[k]`.
- **Starter code:**

  ```js
  function maxProfitKTrades(k, prices) {
    // TODO: update buy[j] and sell[j] for every price
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Trading With a Fee

- **Difficulty:** Intermediate
- **Concepts:** two-state machine, rolling variables instead of a table
- **Problem description:** You may trade as many times as you like, holding at most one share, but every sale costs a fixed `fee`. Return the largest profit. Two numbers describe each day: `hold` (best money while owning a share) and `free` (best money owning nothing). Keep only yesterday's pair.
- **Input:** `prices`, an array of non-negative numbers (may be empty); `fee`, a non-negative number.
- **Output:** The largest profit.
- **Constraints:** `0 <= prices.length <= 10000`.
- **Example:**

  ```text
  Input:  maxProfitWithFee([1, 3, 2, 8, 4, 9], 2)
  Output: 8        (buy 1, sell 8 paying 2: 5; buy 4, sell 9 paying 2: 3)
  Input:  maxProfitWithFee([1, 3, 7, 5, 10, 3], 3)
  Output: 6
  ```

- **Explanation:** Selling at 3 on day 1 would earn `3 - 1 - 2 = 0`, so it is better to wait for 8.
- **Hints:**
  - **Hint 1:** Charge the fee when you sell.
  - **Hint 2:** Today's `free` is the better of yesterday's `free` and "sell what I held".
  - **Hint 3:** Compute both from yesterday's values: `newFree = max(free, hold + price - fee)`, `newHold = max(hold, free - price)`; start with `hold = -prices[0]`, `free = 0`.
- **Starter code:**

  ```js
  function maxProfitWithFee(prices, fee) {
    // TODO: two variables, updated once per day
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Cheapest Order to Multiply Matrices

- **Difficulty:** Intermediate
- **Concepts:** range table over a chain, split points
- **Problem description:** Multiplying a matrix of size `a × b` by one of size `b × c` costs `a * b * c` number-multiplications. For a chain of matrices, the order of the brackets changes the total cost but not the result. `dims` lists the sizes: matrix `m` has `dims[m]` rows and `dims[m + 1]` columns. Return the fewest multiplications to compute the whole product.
- **Input:** `dims`, an array of at least 2 positive whole numbers.
- **Output:** The fewest multiplications (0 for a single matrix).
- **Constraints:** `2 <= dims.length <= 60`.
- **Example:**

  ```text
  Input:  cheapestMultiplyOrder([10, 30, 5, 60])
  Output: 4500     ((A B) C: 1500 + 3000)
  Input:  cheapestMultiplyOrder([5, 10])
  Output: 0
  ```

- **Explanation:** `(A B) C` costs `10*30*5 + 10*5*60 = 4500`; `A (B C)` costs `30*5*60 + 10*30*60 = 27000`.
- **Hints:**
  - **Hint 1:** Let `cost[i][j]` be the cheapest way to multiply matrices `i` to `j`. A single matrix costs 0.
  - **Hint 2:** Choose where the last multiplication splits the chain, then add both halves and the final product's cost.
  - **Hint 3:** For each length from 2 up, and each split `s` in `i..j-1`: `cost[i][s] + cost[s + 1][j] + dims[i] * dims[s + 1] * dims[j + 1]`; keep the minimum.
- **Starter code:**

  ```js
  function cheapestMultiplyOrder(dims) {
    // TODO: fill cost[i][j] by chain length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Falling Down the Triangle

- **Difficulty:** Intermediate
- **Concepts:** bottom-up in place, one rolling row
- **Problem description:** Numbers are arranged in a triangle with `r + 1` numbers in row `r`. Start at the top and move down one row at a time, to the number directly below or the one below-right. Return the smallest total of a top-to-bottom path. Work from the bottom row upward, reusing a single array.
- **Input:** `triangle`, an array of rows (row `r` has `r + 1` numbers).
- **Output:** The smallest path total.
- **Constraints:** `1 <= rows <= 200`.
- **Example:**

  ```text
  Input:  fallingTriangle([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]])
  Output: 11       (2 + 3 + 5 + 1)
  Input:  fallingTriangle([[5]])
  Output: 5
  ```

- **Explanation:** The bottom row is `4 1 8 3`. Row above becomes `7 6 10`, then `9 10`, then `11`.
- **Hints:**
  - **Hint 1:** Starting at the bottom means every cell already knows its best finish.
  - **Hint 2:** A cell chooses the smaller of the two cells under it.
  - **Hint 3:** Copy the bottom row; for each row above, for `c` in `0..r`: `row[c] = triangle[r][c] + min(row[c], row[c + 1])`. Answer `row[0]`.
- **Starter code:**

  ```js
  function fallingTriangle(triangle) {
    // TODO: start from a copy of the last row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Count Subsequence Spellings

- **Difficulty:** Intermediate
- **Concepts:** 2D counting table over two texts
- **Problem description:** Count how many different ways the letters of `target` can be picked, in order but not necessarily side by side, from `text`. Ways that use different positions count separately. `table[i][j]` is the count for the first `i` letters of `text` and the first `j` letters of `target`.
- **Input:** `text`, `target`: two strings.
- **Output:** The number of ways.
- **Constraints:** `0 <= text.length <= 200`, `0 <= target.length <= 50`; the answer fits in a JavaScript number. An empty target has exactly 1 way.
- **Example:**

  ```text
  Input:  countSpellings('rabbbit', 'rabbit')
  Output: 3
  Input:  countSpellings('babgbag', 'bag')
  Output: 5
  ```

- **Explanation:** In `rabbbit` any one of the three `b`s can be left out of `rabbit`'s `bb`, giving 3 ways.
- **Hints:**
  - **Hint 1:** The first column is all 1s: the empty target can be made from any prefix by choosing nothing.
  - **Hint 2:** The last letter of the text prefix is either unused or used to match the last target letter.
  - **Hint 3:** `table[i][j] = table[i - 1][j]`, plus `table[i - 1][j - 1]` when `text[i - 1] === target[j - 1]`.
- **Starter code:**

  ```js
  function countSpellings(text, target) {
    // TODO: fill the (text.length + 1) x (target.length + 1) table
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Rolling Rows for Shared Subsequence Length

- **Difficulty:** Medium
- **Concepts:** two-text table, two-row space optimisation
- **Problem description:** Return the length of the longest sequence of letters that appears in order (not necessarily side by side) in both words. The full table needs `n × m` cells, but row `i` reads only row `i - 1` and itself, so keep just a `previous` row and a `current` row, swapping them after each letter. Worked Example 2 shows the full table.
- **Input:** `first`, `second`: two strings.
- **Output:** The length of the longest shared subsequence.
- **Constraints:** `0 <= length <= 2000` for each string.
- **Example:**

  ```text
  Input:  sharedLengthRolling('abcde', 'ace')
  Output: 3        ("ace")
  Input:  sharedLengthRolling('abc', 'def')
  Output: 0
  ```

- **Explanation:** After each letter of `abcde` the current row (columns for `a`, `c`, `e`) is `1 1 1`, `1 1 1`, `1 2 2`, `1 2 2`, `1 2 3`.
- **Hints:**
  - **Hint 1:** Which cells does a cell read: above, left and diagonal?
  - **Hint 2:** Above and diagonal live in the previous row, left in the current row.
  - **Hint 3:** On a match `current[j] = previous[j - 1] + 1`, otherwise `max(previous[j], current[j - 1])`; then `previous = current` with a new zero row. Put the shorter string on the columns.
- **Starter code:**

  ```js
  function sharedLengthRolling(first, second) {
    // TODO: two rows of length (shorter.length + 1)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Largest Divisible Group

- **Difficulty:** Medium
- **Concepts:** sort, then a rising-subsequence table with a divisibility rule, rebuild
- **Problem description:** Find the largest group of **different** positive numbers in which, for every two numbers, one divides the other. After sorting, it is enough that each number is divisible by the previous one in the chain. Return the group in increasing order. Break ties the way Problem 29 does: update only when strictly longer, and end at the first index with the largest size.
- **Input:** `numbers`, an array of distinct positive integers (any order).
- **Output:** The largest group, sorted ascending (empty for empty input).
- **Constraints:** `0 <= numbers.length <= 1000`. Examples have a single answer.
- **Example:**

  ```text
  Input:  largestDivisibleGroup([1, 2, 4, 8])
  Output: [1, 2, 4, 8]
  Input:  largestDivisibleGroup([20, 3, 10, 5, 21])
  Output: [5, 10, 20]
  ```

- **Explanation:** In the second example `3` and `21` form a group of 2, but `5, 10, 20` has 3.
- **Hints:**
  - **Hint 1:** If `a` divides `b` and `b` divides `c`, then `a` divides `c`: only neighbours in the chain need checking.
  - **Hint 2:** Sort a copy first so a divisor always comes before its multiple.
  - **Hint 3:** `size[i] = 1 + max(size[j])` over earlier `j` with `sorted[i] % sorted[j] === 0`; keep `previous[i]` and rebuild from the best end.
- **Starter code:**

  ```js
  function largestDivisibleGroup(numbers) {
    // TODO: sort a copy, fill size and previous, rebuild
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Nested Boxes Stack

- **Difficulty:** Medium
- **Concepts:** sort by one dimension, then rising chain on two
- **Problem description:** A box `[width, height]` fits inside another only if **both** its width and its height are strictly smaller. Boxes cannot be rotated. Return the largest number of boxes that can be nested one inside the next. Sort a copy by width, then use a table where `depth[i]` is the longest nesting chain whose outermost box is box `i`.
- **Input:** `boxes`, an array of `[width, height]` pairs.
- **Output:** The longest nesting chain (0 for no boxes).
- **Constraints:** `0 <= boxes.length <= 1000`.
- **Example:**

  ```text
  Input:  maxNestedBoxes([[5, 4], [6, 4], [6, 7], [2, 3]])
  Output: 3        ([2, 3] inside [5, 4] inside [6, 7])
  Input:  maxNestedBoxes([[1, 1], [1, 1]])
  Output: 1
  ```

- **Explanation:** `[6, 4]` cannot hold `[5, 4]` because the heights are equal. Equal boxes cannot nest.
- **Hints:**
  - **Hint 1:** After sorting by width, an earlier box may fit in a later one.
  - **Hint 2:** Check both dimensions with strict `<`: equal widths never nest.
  - **Hint 3:** `depth[i] = 1 + max(depth[j])` over `j < i` with smaller width **and** smaller height; answer is the largest cell.
- **Starter code:**

  ```js
  function maxNestedBoxes(boxes) {
    // TODO: sort a copy by width, fill depth
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Count Longest Rising Subsequences

- **Difficulty:** Medium
- **Concepts:** two parallel tables (length and count)
- **Problem description:** Count how many different strictly increasing subsequences have the **longest** possible length. Subsequences that use different positions count separately. Keep `length[i]` (the longest ending at `i`) and `ways[i]` (how many reach that length).
- **Input:** `numbers`, an array of integers.
- **Output:** The number of longest strictly increasing subsequences (0 for empty input).
- **Constraints:** `0 <= numbers.length <= 1000`; the answer fits in a normal number.
- **Example:**

  ```text
  Input:  countLongestRising([1, 3, 5, 4, 7])
  Output: 2        (1,3,5,7 and 1,3,4,7)
  Input:  countLongestRising([2, 2, 2, 2, 2])
  Output: 5
  ```

- **Explanation:** In the second example every number alone has length 1, and there are five of them.
- **Hints:**
  - **Hint 1:** When a better length is found for index `i`, the counts restart from that predecessor's count.
  - **Hint 2:** When the same best length is found again, the counts add.
  - **Hint 3:** For `j < i` with `numbers[j] < numbers[i]`: if `length[j] + 1 > length[i]` set `length[i] = length[j] + 1` and `ways[i] = ways[j]`; else if equal, `ways[i] += ways[j]`. Finally add `ways[i]` for cells with the maximum length.
- **Starter code:**

  ```js
  function countLongestRising(numbers) {
    // TODO: fill length and ways, then add up the best ones
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Shortest Common Supersequence Rebuild

- **Difficulty:** Medium
- **Concepts:** reading a 2D table backwards to build a string
- **Problem description:** Return a shortest string that has both words as subsequences. Build the shared-subsequence table first, then walk back from the bottom-right: equal letters are written once; otherwise take the letter from `first` when `table[i - 1][j] >= table[i][j - 1]`, else from `second`. When one word is used up, copy the rest of the other. The letters come out reversed. Using exactly this rule makes the answer unique.
- **Input:** `first`, `second`: two strings.
- **Output:** The constructed string.
- **Constraints:** `0 <= length <= 200` for each string.
- **Example:**

  ```text
  Input:  shortestSupersequence('abac', 'cab')
  Output: 'cabac'
  Input:  shortestSupersequence('abc', 'ab')
  Output: 'abc'
  ```

- **Explanation:** Its length is `4 + 3 - 2 = 5`: the two words share a subsequence of length 2 (`ab`), written once.
- **Hints:**
  - **Hint 1:** The answer's length is `first.length + second.length - sharedLength`.
  - **Hint 2:** Each step of the walk writes one letter and moves up, left or diagonally.
  - **Hint 3:** Loop `while i > 0 && j > 0`: equal letters push one and move diagonally; otherwise push from the larger neighbour's side; then push leftovers and reverse.
- **Starter code:**

  ```js
  function shortestSupersequence(first, second) {
    // TODO: fill the table, walk back, reverse
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Weave Two Strings Into One

- **Difficulty:** Medium
- **Concepts:** 2D yes/no table, rolled to a single row
- **Problem description:** A string `woven` is a **weave** of `first` and `second` if you can build it by repeatedly taking the next unused letter of either word, keeping each word's own order, until both are used up. Decide whether `woven` is a weave. Let `table[i][j]` say "the first `i + j` letters of `woven` can be built from `i` letters of `first` and `j` of `second`", then roll the table to one row over `j`.
- **Input:** `first`, `second`, `woven`: three strings.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= first.length, second.length <= 200`.
- **Example:**

  ```text
  Input:  isWeave('aab', 'axy', 'aaxaby')
  Output: true
  Input:  isWeave('aab', 'axy', 'abaaxy')
  Output: false
  ```

- **Explanation:** `a` (from `axy`), `a` (`aab`), `x` (`axy`), `a` (`aab`), `b` (`aab`), `y` (`axy`) spells `aaxaby`.
- **Hints:**
  - **Hint 1:** If the lengths do not add up, the answer is `false` at once.
  - **Hint 2:** The letter `woven[i + j - 1]` came either from `first[i - 1]` or from `second[j - 1]`.
  - **Hint 3:** `table[i][j]` is true if (`table[i - 1][j]` and `first[i - 1]` matches) or (`table[i][j - 1]` and `second[j - 1]` matches). In one row, `row[j]` before the update is the cell above.
- **Starter code:**

  ```js
  function isWeave(first, second, woven) {
    // TODO: one boolean row of length second.length + 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Match a Pattern With Wildcards

- **Difficulty:** Medium
- **Concepts:** 2D yes/no table, three kinds of pattern letter
- **Problem description:** A pattern may contain `?`, which matches exactly one letter, and `*`, which matches any run of letters (including none). Decide whether the pattern matches the **whole** text. Let `table[i][j]` say whether the first `i` pattern characters match the first `j` text letters.
- **Input:** `pattern`, `text`: two strings (`pattern` uses lowercase letters, `?` and `*`).
- **Output:** `true` or `false`.
- **Constraints:** `0 <= length <= 300` for each string.
- **Example:**

  ```text
  Input:  matchesWildcard('a*d?b', 'acdxb')
  Output: true     (a, * = "c", d, ? = "x", b)
  Input:  matchesWildcard('?a', 'cb')
  Output: false
  ```

- **Explanation:** In the first example the `*` swallows one letter. In the second, `?` matches `c` but `a` does not match `b`.
- **Hints:**
  - **Hint 1:** `table[0][0]` is true. `table[i][0]` is true only while the pattern so far is all `*`.
  - **Hint 2:** A `*` either matches nothing (look up) or one more letter (look left).
  - **Hint 3:** `*`: `table[i - 1][j] || table[i][j - 1]`. `?` or an equal letter: `table[i - 1][j - 1]`. Otherwise false.
- **Starter code:**

  ```js
  function matchesWildcard(pattern, text) {
    // TODO: fill table[i][j] for the pattern and text prefixes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Minimum Difference Between Two Piles

- **Difficulty:** Medium
- **Concepts:** subset-sum table, then scan for the best reachable value
- **Problem description:** Split stones into two piles (either may be empty) so that the weights of the piles differ as little as possible. Return that smallest difference. If one pile weighs `s`, the other weighs `total - s` and the difference is `total - 2 * s`, so you want the largest `s <= total / 2` that some choice of stones can reach.
- **Input:** `stones`, an array of positive whole numbers (may be empty).
- **Output:** The smallest possible difference.
- **Constraints:** `0 <= stones.length <= 100`, each stone at most 100.
- **Example:**

  ```text
  Input:  minPileDifference([2, 7, 4, 1, 8, 1])
  Output: 1        (piles 11 and 12)
  Input:  minPileDifference([31, 26, 33, 21, 40])
  Output: 5
  ```

- **Explanation:** The total of the first is 23. Stones 7 + 4 make 11, and no pile can reach 11.5, so the difference is `23 - 22 = 1`.
- **Hints:**
  - **Hint 1:** Build the 0/1 reachable-sums table only up to `floor(total / 2)`.
  - **Hint 2:** Scan from the top of the table downwards for the first reachable sum.
  - **Hint 3:** Answer `total - 2 * bestSum`.
- **Starter code:**

  ```js
  function minPileDifference(stones) {
    // TODO: reachable sums up to half, then scan downwards
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Budgeted Message Set

- **Difficulty:** Medium
- **Concepts:** 0/1 knapsack with two budgets, a 2D table rolled in both directions
- **Problem description:** Each message is a string of `'0'` and `'1'` characters. You may pick messages as long as the chosen ones contain at most `maxZeros` zeros and at most `maxOnes` ones in total. Return the largest number of messages you can pick. Use `table[z][o]`, the best count within `z` zeros and `o` ones, and update it once per message with both budgets looping **downwards**.
- **Input:** `messages`, an array of strings of `0`/`1`; `maxZeros`, `maxOnes`.
- **Output:** The largest number of messages.
- **Constraints:** `0 <= messages.length <= 100`, `0 <= maxZeros, maxOnes <= 100`.
- **Example:**

  ```text
  Input:  maxMessages(['10', '0001', '111001', '1', '0'], 5, 3)
  Output: 4        ('10', '0001', '1', '0')
  Input:  maxMessages(['10', '0', '1'], 1, 1)
  Output: 2
  ```

- **Explanation:** The first example uses `1 + 3 + 0 + 1 = 5` zeros and `1 + 1 + 1 + 0 = 3` ones. In the second, `'0'` and `'1'` fit together; `'10'` uses the whole budget alone.
- **Hints:**
  - **Hint 1:** Each message is an item that costs `zeros` of one budget and `ones` of another, worth 1.
  - **Hint 2:** Use each message once, so both loops go from the budget down to the message's cost.
  - **Hint 3:** `table[z][o] = max(table[z][o], table[z - zeros][o - ones] + 1)`.
- **Starter code:**

  ```js
  function maxMessages(messages, maxZeros, maxOnes) {
    // TODO: count zeros and ones per message, update the 2D table
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Mountain Subsequence

- **Difficulty:** Medium
- **Concepts:** two tables (from the left and from the right), combined
- **Problem description:** A mountain subsequence rises strictly and then falls strictly (a purely rising or purely falling one also counts, with its peak at an end). Return the length of the longest mountain subsequence. Compute `rising[i]`, the longest strictly rising subsequence **ending** at `i`, and `falling[i]`, the longest strictly falling subsequence **starting** at `i`.
- **Input:** `numbers`, an array of integers (may be empty).
- **Output:** The length of the longest mountain subsequence.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  longestMountain([1, 11, 2, 10, 4, 5, 2, 1])
  Output: 6        (for example 1, 2, 4, 5, 2, 1)
  Input:  longestMountain([5, 4, 3])
  Output: 3
  ```

- **Explanation:** For the peak at `5` (index 5): `rising = 4` (1, 2, 4, 5) and `falling = 3` (5, 2, 1), so `4 + 3 - 1 = 6`.
- **Hints:**
  - **Hint 1:** Choose each index as the peak and combine two answers.
  - **Hint 2:** The falling table is the rising table run from the right end.
  - **Hint 3:** `falling[i] = 1 + max(falling[j])` for `j > i` with `numbers[j] < numbers[i]`; answer is the largest `rising[i] + falling[i] - 1`.
- **Starter code:**

  ```js
  function longestMountain(numbers) {
    // TODO: fill rising from the left, falling from the right
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints



## Self-assessment checklist

- [ ] I wrote the five decisions before each solution.
- [ ] I can explain why each loop runs in its direction.
- [ ] I can fill a 1D, a 2D and a substring-by-length table by hand.
- [ ] I can roll a table to one row and say which direction is safe.
- [ ] I can rebuild a solution from a table.
- [ ] I can say time and space for the full and the rolled version.

## Solutions and Explanations

### Solution 01: Triangular Table

```js
const assert = require('node:assert/strict');

function triangularTable(n) {
  const table = new Array(n + 1).fill(0);
  for (let index = 1; index <= n; index += 1) {
    table[index] = table[index - 1] + index;
  }
  return table;
}

assert.deepEqual(triangularTable(4), [0, 1, 3, 6, 10]);
assert.deepEqual(triangularTable(0), [0]);
assert.equal(triangularTable(100)[100], 5050); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** Index 0 is the base case (an empty triangle has 0 dots). Each later cell is the previous cell plus the new row of `index` dots, so the loop runs upward and every read cell is already filled.

**Dry run (call triangularTable(4)):**

| index | table[index - 1] | table[index] |
|---|---|---|
| 0 (base) | | 0 |
| 1 | 0 | 1 |
| 2 | 1 | 3 |
| 3 | 3 | 6 |
| 4 | 6 | 10 |

**Time complexity:** O(n), one addition per cell.

**Space complexity:** O(n) for the returned table.

**Edge cases:** `n = 0` returns `[0]`; the loop body never runs.

**Additional test:** `triangularTable(100)[100]` is `5050`.

### Solution 02: Toll Sequences Table

```js
const assert = require('node:assert/strict');

function tollSequences(total) {
  const steps = [1, 3, 4];
  const ways = new Array(total + 1).fill(0);
  ways[0] = 1; // the empty sequence pays 0
  for (let credits = 1; credits <= total; credits += 1) {
    for (const step of steps) {
      if (step <= credits) {
        ways[credits] += ways[credits - step];
      }
    }
  }
  return ways[total];
}

assert.equal(tollSequences(4), 4);
assert.equal(tollSequences(6), 9);
assert.equal(tollSequences(0), 1);
assert.equal(tollSequences(2), 1); // additional test: only 1+1
console.log('Solution 02: all tests passed');
```

**Approach:** Every sequence ends with a last payment of 1, 3 or 4. Remove it and what is left is a sequence for a smaller total. So `ways[credits]` is the sum of `ways[credits - step]`. Totals are the outer loop, which counts each ordering separately, as the problem asks.

**Dry run (call tollSequences(6)):**

| credits | reads | ways[credits] |
|---|---|---|
| 1 | ways[0] | 1 |
| 2 | ways[1] | 1 |
| 3 | ways[2] + ways[0] | 2 |
| 4 | ways[3] + ways[1] + ways[0] | 4 |
| 5 | ways[4] + ways[2] + ways[1] | 6 |
| 6 | ways[5] + ways[3] + ways[2] | 9 |

**Time complexity:** O(total × 3), which is O(total).

**Space complexity:** O(total) for the table.

**Edge cases:** `total = 0` returns 1 (the empty sequence); totals 1 and 2 can only use step 1.

**Additional test:** `tollSequences(2)` is `1`.

### Solution 03: Fewest Bundles to Fill an Order

```js
const assert = require('node:assert/strict');

function fewestBundles(sizes, order) {
  const fewest = new Array(order + 1).fill(Infinity);
  fewest[0] = 0;
  for (let items = 1; items <= order; items += 1) {
    for (const size of sizes) {
      if (size <= items && fewest[items - size] + 1 < fewest[items]) {
        fewest[items] = fewest[items - size] + 1;
      }
    }
  }
  return fewest[order] === Infinity ? -1 : fewest[order];
}

assert.equal(fewestBundles([4, 7, 10], 14), 2);
assert.equal(fewestBundles([5], 7), -1);
assert.equal(fewestBundles([3], 0), 0);
assert.equal(fewestBundles([1, 5, 6], 10), 2); // additional test: greedy would give 5
console.log('Solution 03: all tests passed');
```

**Approach:** `fewest[items]` is the fewest bundles for exactly that many items. Zero items needs zero bundles; every other cell starts at `Infinity` (not reachable yet). Each cell tries every bundle size and keeps the best `fewest[items - size] + 1`. `Infinity + 1` stays `Infinity`, so impossible states never look good.

**Dry run (call fewestBundles([4, 7, 10], 14), selected cells):**

| items | candidates | fewest[items] |
|---|---|---|
| 4 | 0 + 1 | 1 |
| 7 | 0 + 1 | 1 |
| 8 | fewest[4] + 1 | 2 |
| 10 | 0 + 1 | 1 |
| 14 | fewest[10] + 1, fewest[7] + 1, fewest[4] + 1 | 2 |

**Time complexity:** O(order × s) with `s` the number of sizes.

**Space complexity:** O(order).

**Edge cases:** `order = 0` gives 0; unreachable orders give `-1`.

**Additional test:** sizes `[1, 5, 6]` and order 10 give 2 (`5 + 5`).

### Solution 04: Coin Combinations Table

```js
const assert = require('node:assert/strict');

function coinCombinations(coins, amount) {
  const ways = new Array(amount + 1).fill(0);
  ways[0] = 1; // one way to make 0: use nothing
  for (const coin of coins) {
    for (let total = coin; total <= amount; total += 1) {
      ways[total] += ways[total - coin];
    }
  }
  return ways[amount];
}

assert.equal(coinCombinations([1, 2, 5], 5), 4);
assert.equal(coinCombinations([2], 3), 0);
assert.equal(coinCombinations([7], 0), 1);
assert.equal(coinCombinations([1, 2], 4), 3); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** After the pass for one coin, `ways[total]` counts combinations that use only the coins processed so far. Adding a coin gives `ways[total]` (not using it) plus `ways[total - coin]` (using it at least once). Because every coin is finished before the next starts, each multiset is counted in one fixed order.

**Dry run (call coinCombinations([1, 2, 5], 5)):**

| after coin | ways[0..5] |
|---|---|
| start | 1 0 0 0 0 0 |
| 1 | 1 1 1 1 1 1 |
| 2 | 1 1 2 2 3 3 |
| 5 | 1 1 2 2 3 4 |

**Time complexity:** O(c × amount) with `c` coins.

**Space complexity:** O(amount).

**Edge cases:** Amount 0 returns 1; a coin larger than the amount never enters the inner loop.

**Additional test:** `coinCombinations([1, 2], 4)` is `3` (`2+2`, `2+1+1`, `1+1+1+1`).

### Solution 05: Swap the Loops

```js
const assert = require('node:assert/strict');

function compareCounts(coins, amount) {
  const combos = new Array(amount + 1).fill(0);
  combos[0] = 1;
  for (const coin of coins) {
    for (let total = coin; total <= amount; total += 1) {
      combos[total] += combos[total - coin];
    }
  }
  const orders = new Array(amount + 1).fill(0);
  orders[0] = 1;
  for (let total = 1; total <= amount; total += 1) {
    for (const coin of coins) {
      if (coin <= total) {
        orders[total] += orders[total - coin];
      }
    }
  }
  return { combinations: combos[amount], sequences: orders[amount] };
}

assert.deepEqual(compareCounts([1, 2], 3), { combinations: 2, sequences: 3 });
assert.deepEqual(compareCounts([3], 6), { combinations: 1, sequences: 1 });
assert.deepEqual(compareCounts([1, 2, 3], 4), { combinations: 4, sequences: 7 });
console.log('Solution 05: all tests passed');
```

**Approach:** The recurrence is identical; the loop nesting is the difference. With coins outside, all uses of one coin are decided before the next, so `1+2` and `2+1` collapse into one combination. With totals outside, each cell sums over every possible last coin, so each ordering is counted.

**Dry run (call compareCounts([1, 2], 3)):**

| table | cells 0..3 | meaning of cell 3 |
|---|---|---|
| combos | 1 1 2 2 | `1+1+1`, `1+2` |
| sequences | 1 1 2 3 | adds `2+1` |

**Time complexity:** O(c × amount) for each table.

**Space complexity:** O(amount) for the two tables.

**Edge cases:** Amount 0 gives 1 for both; a single coin gives equal counts.

**Additional test:** coins `[1, 2, 3]`, amount 4 give 4 combinations and 7 sequences.

### Solution 06: Best Run Ending Here

```js
const assert = require('node:assert/strict');

function bestRunSum(profits) {
  const endingHere = new Array(profits.length).fill(0);
  endingHere[0] = profits[0];
  let best = endingHere[0];
  for (let day = 1; day < profits.length; day += 1) {
    endingHere[day] = Math.max(profits[day], endingHere[day - 1] + profits[day]);
    best = Math.max(best, endingHere[day]);
  }
  return best;
}

assert.equal(bestRunSum([2, -3, 4, -1, 2, 1, -5, 4]), 6);
assert.equal(bestRunSum([-3, -1, -2]), -1);
assert.equal(bestRunSum([7]), 7);
assert.equal(bestRunSum([1, 2, 3]), 6); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** Any run must end on some day, so find the best run for each ending day. A run ending on day `d` is either just day `d` or the best run ending on day `d - 1` with day `d` added. The answer is the largest cell, not the last one, because the best run may end earlier.

**Dry run (call bestRunSum([2, -3, 4, -1, 2, 1, -5, 4])):**

| day | profit | endingHere | best |
|---|---|---|---|
| 0 | 2 | 2 | 2 |
| 1 | -3 | -1 | 2 |
| 2 | 4 | 4 | 4 |
| 3 | -1 | 3 | 4 |
| 5 | 1 | 6 | 6 |
| 7 | 4 | 5 | 6 |

**Time complexity:** O(n) with `n` days.

**Space complexity:** O(n) for the table (O(1) if you keep only the previous cell).

**Edge cases:** One day returns that day; all-negative input returns the largest (least negative) day.

**Additional test:** `[1, 2, 3]` gives `6`.

### Solution 07: Longest Rising Streak Table

```js
const assert = require('node:assert/strict');

function longestStreak(readings) {
  const streak = new Array(readings.length).fill(1); // each reading alone is a streak
  let longest = 0;
  for (let index = 0; index < readings.length; index += 1) {
    if (index > 0 && readings[index] > readings[index - 1]) {
      streak[index] = streak[index - 1] + 1;
    }
    longest = Math.max(longest, streak[index]);
  }
  return longest;
}

assert.equal(longestStreak([1, 3, 5, 4, 7, 8, 9, 2]), 4);
assert.equal(longestStreak([5, 5, 5]), 1);
assert.equal(longestStreak([]), 0);
assert.equal(longestStreak([9, 8, 7]), 1); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** `streak[i]` is the length of the strictly rising streak that ends at index `i`. It extends the left neighbour's streak when the reading is bigger; otherwise it restarts at 1 (the table starts as all 1s, so a restart needs no code). The answer is the largest cell.

**Dry run (call longestStreak([1, 3, 5, 4, 7, 8, 9, 2])):**

| index | reading | rises? | streak |
|---|---|---|---|
| 0 | 1 | no left | 1 |
| 2 | 5 | yes | 3 |
| 3 | 4 | no | 1 |
| 4 | 7 | yes | 2 |
| 6 | 9 | yes | 4 |
| 7 | 2 | no | 1 |

**Time complexity:** O(n) with `n` readings.

**Space complexity:** O(n) for the table.

**Edge cases:** An empty array returns 0 (the loop never runs); equal neighbours restart the streak.

**Additional test:** `[9, 8, 7]` gives `1`.

### Solution 08: Rolling Toll Count

```js
const assert = require('node:assert/strict');

function rollingTollCount(total) {
  if (total === 0) {
    return 1;
  }
  if (total === 1) {
    return 0;
  }
  if (total === 2) {
    return 1;
  }
  let a = 1; // ways[t - 3], starting with t = 3: ways[0]
  let b = 0; // ways[t - 2]: ways[1]
  let c = 1; // ways[t - 1]: ways[2]
  for (let credits = 3; credits <= total; credits += 1) {
    const next = a + b; // ways[t] = ways[t - 3] + ways[t - 2]
    a = b;
    b = c;
    c = next;
  }
  return c;
}

assert.equal(rollingTollCount(7), 3);
assert.equal(rollingTollCount(1), 0);
assert.equal(rollingTollCount(0), 1);
assert.equal(rollingTollCount(9), 5); // additional test: cells 0..9 are 1 0 1 1 1 2 2 3 4 5
console.log('Solution 08: all tests passed');
```

**Approach:** Each cell is the sum of the cells two and three places back (a last payment of 2 or 3), so only the last three cells ever matter. Three variables hold them and shift forward each step, exactly like a table whose old cells are thrown away.

**Dry run (call rollingTollCount(7)):**

| credits | a | b | c before | next | c after |
|---|---|---|---|---|---|
| 3 | 1 | 0 | 1 | 1 | 1 |
| 4 | 0 | 1 | 1 | 1 | 1 |
| 5 | 1 | 1 | 1 | 2 | 2 |
| 6 | 1 | 1 | 2 | 2 | 2 |
| 7 | 1 | 2 | 2 | 3 | 3 |

**Time complexity:** O(total).

**Space complexity:** O(1) auxiliary: three variables.

**Edge cases:** Totals 0, 1, 2 are answered before the loop (1, 0, 1).

**Additional test:** `rollingTollCount(9)` is `5`.

### Solution 09: Cheapest Crossing With Hops Up to k

```js
const assert = require('node:assert/strict');

function cheapestCrossing(fees, k) {
  const best = new Array(fees.length).fill(Infinity);
  best[0] = fees[0];
  for (let stone = 1; stone < fees.length; stone += 1) {
    for (let hop = 1; hop <= k && hop <= stone; hop += 1) {
      best[stone] = Math.min(best[stone], best[stone - hop] + fees[stone]);
    }
  }
  return best[fees.length - 1];
}

assert.equal(cheapestCrossing([1, 5, 2, 8, 1], 2), 4);
assert.equal(cheapestCrossing([4], 3), 4);
assert.equal(cheapestCrossing([3, 1, 1, 1], 3), 4);
assert.equal(cheapestCrossing([1, 9, 9, 1], 1), 20); // additional test: forced to land on every stone
console.log('Solution 09: all tests passed');
```

**Approach:** `best[stone]` is the cheapest total to land on that stone. It came from one of the `k` stones before it, so take the cheapest of those and add this stone's fee. Stone 0 is the base. Stones fill left to right, so every earlier cell is ready.

**Dry run (call cheapestCrossing([1, 5, 2, 8, 1], 2)):**

| stone | fee | candidates | best |
|---|---|---|---|
| 0 | 1 | base | 1 |
| 1 | 5 | best[0] + 5 | 6 |
| 2 | 2 | best[1] + 2, best[0] + 2 | 3 |
| 3 | 8 | best[2] + 8, best[1] + 8 | 11 |
| 4 | 1 | best[3] + 1, best[2] + 1 | 4 |

**Time complexity:** O(n × k) with `n` stones.

**Space complexity:** O(n).

**Edge cases:** One stone returns its own fee; `hop <= stone` stops reads before stone 0.

**Additional test:** `cheapestCrossing([1, 9, 9, 1], 1)` is `20`.

### Solution 10: Strings With No Double Ones

```js
const assert = require('node:assert/strict');

function noDoubleOnes(length) {
  if (length === 0) {
    return 1;
  }
  const endZero = new Array(length + 1).fill(0);
  const endOne = new Array(length + 1).fill(0);
  endZero[1] = 1; // "0"
  endOne[1] = 1; // "1"
  for (let size = 2; size <= length; size += 1) {
    endZero[size] = endZero[size - 1] + endOne[size - 1]; // a 0 may follow anything
    endOne[size] = endZero[size - 1]; // a 1 may follow only a 0
  }
  return endZero[length] + endOne[length];
}

assert.equal(noDoubleOnes(3), 5);
assert.equal(noDoubleOnes(1), 2);
assert.equal(noDoubleOnes(0), 1);
assert.equal(noDoubleOnes(5), 13); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** Splitting by last character makes the rule local. A valid string of length `size` ending in `0` is any valid shorter string plus `0`; ending in `1`, it must be a shorter string that ends in `0`, plus `1`. Two tables are filled together, left to right.

**Dry run (call noDoubleOnes(3)):**

| size | endZero | endOne | total |
|---|---|---|---|
| 1 | 1 | 1 | 2 |
| 2 | 1 + 1 = 2 | 1 | 3 |
| 3 | 2 + 1 = 3 | 2 | 5 |

**Time complexity:** O(length).

**Space complexity:** O(length) for the two tables.

**Edge cases:** Length 0 is the empty string, so 1.

**Additional test:** `noDoubleOnes(5)` is `13`.

### Solution 11: Count Dance Pairings

```js
const assert = require('node:assert/strict');

function dancePairings(people) {
  const ways = new Array(people + 2).fill(1); // ways[0] = ways[1] = 1; size >= 2 for safety
  for (let guests = 2; guests <= people; guests += 1) {
    ways[guests] = ways[guests - 1] + (guests - 1) * ways[guests - 2];
  }
  return ways[people];
}

assert.equal(dancePairings(4), 10);
assert.equal(dancePairings(1), 1);
assert.equal(dancePairings(0), 1);
assert.equal(dancePairings(5), 26); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** Take the last guest. Either they dance alone (the rest can be arranged in `ways[guests - 1]` ways) or they pick one of the `guests - 1` others (the remaining `guests - 2` guests are arranged independently, so the counts multiply). The two cases never overlap, so they add. Cells 0 and 1 are the base cases.

**Dry run (call dancePairings(4)):**

| guests | formula | ways |
|---|---|---|
| 0, 1 | base | 1, 1 |
| 2 | 1 + 1 * 1 | 2 |
| 3 | 2 + 2 * 1 | 4 |
| 4 | 4 + 3 * 2 | 10 |

**Time complexity:** O(n) with `n` guests.

**Space complexity:** O(n) for the table.

**Edge cases:** 0 or 1 guest gives 1; the table has `people + 2` cells so indexes 0 and 1 always exist.

**Additional test:** `dancePairings(5)` is `26`.

### Solution 12: Fewest Squares Table

```js
const assert = require('node:assert/strict');

function fewestSquares(n) {
  const fewest = new Array(n + 1).fill(Infinity);
  fewest[0] = 0;
  for (let total = 1; total <= n; total += 1) {
    for (let root = 1; root * root <= total; root += 1) {
      fewest[total] = Math.min(fewest[total], fewest[total - root * root] + 1);
    }
  }
  return fewest[n];
}

assert.equal(fewestSquares(12), 3);
assert.equal(fewestSquares(13), 2);
assert.equal(fewestSquares(0), 0);
assert.equal(fewestSquares(7), 4); // additional test: 4 + 1 + 1 + 1
console.log('Solution 12: all tests passed');
```

**Approach:** It is the coin table where the allowed "coins" are 1, 4, 9, ... up to `total`. `fewest[total]` is the best over every square `root * root` of one square plus the best for what is left. Since 1 is a square, no cell stays `Infinity`.

**Dry run (call fewestSquares(12), selected cells):**

| total | candidates | fewest |
|---|---|---|
| 1 | fewest[0] + 1 | 1 |
| 4 | fewest[3] + 1, fewest[0] + 1 | 1 |
| 8 | fewest[7] + 1, fewest[4] + 1 | 2 |
| 9 | fewest[8] + 1, fewest[5] + 1, fewest[0] + 1 | 1 |
| 12 | fewest[11] + 1, fewest[8] + 1, fewest[3] + 1 | 3 |

**Time complexity:** O(n √n): each of `n` cells tries up to √n squares.

**Space complexity:** O(n).

**Edge cases:** `n = 0` returns 0; perfect squares return 1.

**Additional test:** `fewestSquares(7)` is `4`.

### Solution 13: Break a Rope for Best Product

```js
const assert = require('node:assert/strict');

function bestProductOfPieces(length) {
  const best = new Array(length + 1).fill(0);
  best[1] = 1;
  for (let total = 2; total <= length; total += 1) {
    for (let first = 1; first < total; first += 1) {
      const rest = total - first;
      const restValue = Math.max(rest, best[rest]); // keep the rest whole or cut it further
      best[total] = Math.max(best[total], first * restValue);
    }
  }
  return best[length];
}

assert.equal(bestProductOfPieces(10), 36);
assert.equal(bestProductOfPieces(2), 1);
assert.equal(bestProductOfPieces(6), 9);
assert.equal(bestProductOfPieces(8), 18); // additional test: 3 * 3 * 2
console.log('Solution 13: all tests passed');
```

**Approach:** `best[t]` is the best product for a rope of length `t` cut into at least two pieces. Choose the length `first` of one piece. The remainder either stays one piece (its length) or is cut further (`best[rest]`), whichever is larger. The comparison matters: for `rest = 2`, keeping 2 beats `best[2] = 1`.

**Dry run (call bestProductOfPieces(6)):**

| total | best choice | best |
|---|---|---|
| 2 | 1 * max(1, best[1] = 1) | 1 |
| 3 | 1 * 2 or 2 * 1 | 2 |
| 4 | 2 * max(2, 1) | 4 |
| 5 | 2 * max(3, 2) | 6 |
| 6 | 3 * max(3, 2) | 9 |

**Time complexity:** O(n²) with `n` the rope length.

**Space complexity:** O(n).

**Edge cases:** Length 2 returns 1 (the only cut is 1 and 1).

**Additional test:** `bestProductOfPieces(8)` is `18`.

### Solution 14: Rebuild the Coins Used

```js
const assert = require('node:assert/strict');

function coinsForAmount(coins, amount) {
  const fewest = new Array(amount + 1).fill(Infinity);
  fewest[0] = 0;
  for (let total = 1; total <= amount; total += 1) {
    for (const coin of coins) {
      if (coin <= total) {
        fewest[total] = Math.min(fewest[total], fewest[total - coin] + 1);
      }
    }
  }
  if (fewest[amount] === Infinity) {
    return null;
  }
  const used = [];
  let left = amount;
  while (left > 0) {
    for (const coin of coins) {
      if (coin <= left && fewest[left - coin] + 1 === fewest[left]) {
        used.push(coin); // this coin could have produced the value in the table
        left -= coin;
        break;
      }
    }
  }
  return used.sort((a, b) => a - b);
}

assert.deepEqual(coinsForAmount([1, 5, 6], 11), [5, 6]);
assert.equal(coinsForAmount([2], 3), null);
assert.deepEqual(coinsForAmount([4, 7], 0), []);
assert.deepEqual(coinsForAmount([1, 2, 5], 11), [1, 5, 5]); // additional test
console.log('Solution 14: all tests passed');
```

**Approach:** The table already encodes every decision. From `left`, a coin `c` was part of an optimal answer exactly when `fewest[left - c] + 1` equals `fewest[left]`. Take the first such coin, subtract it, and repeat until nothing is left. The `break` is needed so only one coin is taken per step. Because the table is finished, such a coin always exists.

**Dry run (call coinsForAmount([1, 5, 6], 11), the walk):**

| left | fewest[left] | coin tested | match? | used |
|---|---|---|---|---|
| 11 | 2 | 1: fewest[10] + 1 = 3 | no | |
| 11 | 2 | 5: fewest[6] + 1 = 2 | yes | 5 |
| 6 | 1 | 1: 2, 5: 2 | no | 5 |
| 6 | 1 | 6: fewest[0] + 1 = 1 | yes | 5, 6 |

**Time complexity:** O(amount × c) to fill, plus O(amount × c) for the walk, with `c` coins.

**Space complexity:** O(amount) for the table, plus the answer.

**Edge cases:** Amount 0 returns `[]`; an impossible amount returns `null` before the walk.

**Additional test:** `coinsForAmount([1, 2, 5], 11)` is `[1, 5, 5]`.

### Solution 15: Longest Rising Subsequence Table

```js
const assert = require('node:assert/strict');

function risingLength(numbers) {
  const endingHere = new Array(numbers.length).fill(1);
  let longest = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    for (let before = 0; before < index; before += 1) {
      if (numbers[before] < numbers[index]) {
        endingHere[index] = Math.max(endingHere[index], endingHere[before] + 1);
      }
    }
    longest = Math.max(longest, endingHere[index]);
  }
  return longest;
}

assert.equal(risingLength([10, 9, 2, 5, 3, 7, 101, 18]), 4);
assert.equal(risingLength([7, 7, 7]), 1);
assert.equal(risingLength([]), 0);
assert.equal(risingLength([1, 2, 3, 4]), 4); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** `endingHere[i]` is the length of the longest strictly rising subsequence that ends at index `i`. It is 1 for the number alone, or one more than the best earlier cell whose number is smaller. The answer is the maximum cell, since the best subsequence can end anywhere.

**Dry run (call risingLength([10, 9, 2, 5, 3, 7, 101, 18])):**

| index | number | smaller earlier cells | endingHere |
|---|---|---|---|
| 2 | 2 | none | 1 |
| 3 | 5 | 2 (1) | 2 |
| 4 | 3 | 2 (1) | 2 |
| 5 | 7 | 2, 5, 3 (1, 2, 2) | 3 |
| 6 | 101 | all earlier smaller, best 3 | 4 |
| 7 | 18 | 2, 5, 3, 7 (1, 2, 2, 3) | 4 |

**Time complexity:** O(n²) with `n` numbers: a pair loop.

**Space complexity:** O(n).

**Edge cases:** Empty input returns 0; equal numbers do not extend each other (strict `<`).

**Additional test:** `risingLength([1, 2, 3, 4])` is `4`.

### Solution 16: Rabbit Pairs: Recurrence to Loop

```js
const assert = require('node:assert/strict');

function rabbitPairs(month) {
  const pairs = new Array(month + 2).fill(1); // pairs[1] = pairs[2] = 1
  for (let current = 3; current <= month; current += 1) {
    pairs[current] = pairs[current - 1] + 3 * pairs[current - 2];
  }
  return pairs[month];
}

assert.equal(rabbitPairs(5), 19);
assert.equal(rabbitPairs(1), 1);
assert.equal(rabbitPairs(2), 1);
assert.equal(rabbitPairs(6), 40); // additional test: 19 + 3 * 7
console.log('Solution 16: all tests passed');
```

**Approach:** The recursion's two base cases become the first two cells. Its recursive calls read months `m - 1` and `m - 2`, both smaller, so a loop from 3 upward always finds them filled. Each month is computed once instead of once per path through the recursion tree.

**Dry run (call rabbitPairs(5)):**

| current | pairs[current - 1] | pairs[current - 2] | pairs[current] |
|---|---|---|---|
| 1, 2 | | | 1, 1 (base) |
| 3 | 1 | 1 | 1 + 3 = 4 |
| 4 | 4 | 1 | 4 + 3 = 7 |
| 5 | 7 | 4 | 7 + 12 = 19 |

**Time complexity:** O(n) with `n` the month, against O(2^n)-style growth for the plain recursion.

**Space complexity:** O(n) for the table.

**Edge cases:** Months 1 and 2 return 1 without entering the loop.

**Additional test:** `rabbitPairs(6)` is `40`.

### Solution 17: Rod Revenue Table

```js
const assert = require('node:assert/strict');

function rodRevenue(prices, length) {
  const best = new Array(length + 1).fill(0);
  for (let total = 1; total <= length; total += 1) {
    for (let piece = 1; piece <= prices.length && piece <= total; piece += 1) {
      best[total] = Math.max(best[total], prices[piece - 1] + best[total - piece]);
    }
  }
  return best[length];
}

assert.equal(rodRevenue([1, 5, 8, 9, 10, 17, 17, 20], 8), 22);
assert.equal(rodRevenue([2, 5], 4), 10);
assert.equal(rodRevenue([3], 0), 0);
assert.equal(rodRevenue([1, 5, 8, 9], 4), 10); // additional test: 5 + 5
console.log('Solution 17: all tests passed');
```

**Approach:** `best[total]` is the largest revenue for a rod of length `total`. Choose the length of one piece, sell it, and add the best revenue of what remains. Pieces can repeat, so this is an unbounded choice: the table reads smaller cells, and the loop goes upward. `best[0] = 0` is the base.

**Dry run (call rodRevenue([2, 5], 4)):**

| total | candidates | best |
|---|---|---|
| 1 | 2 + best[0] | 2 |
| 2 | 2 + best[1] = 4, 5 + best[0] = 5 | 5 |
| 3 | 2 + best[2] = 7, 5 + best[1] = 7 | 7 |
| 4 | 2 + best[3] = 9, 5 + best[2] = 10 | 10 |

**Time complexity:** O(length × p) with `p` price entries.

**Space complexity:** O(length).

**Edge cases:** Length 0 returns 0; pieces longer than the rod or the price list are skipped by the loop bound.

**Additional test:** `rodRevenue([1, 5, 8, 9], 4)` is `10`.

### Solution 18: Cheapest Route Down-Right

```js
const assert = require('node:assert/strict');

function cheapestRoute(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const cost = Array.from({ length: rows }, () => new Array(cols).fill(Infinity));
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (grid[row][col] === -1) {
        continue; // blocked: stays Infinity
      }
      if (row === 0 && col === 0) {
        cost[row][col] = grid[row][col];
        continue;
      }
      const fromAbove = row > 0 ? cost[row - 1][col] : Infinity;
      const fromLeft = col > 0 ? cost[row][col - 1] : Infinity;
      cost[row][col] = Math.min(fromAbove, fromLeft) + grid[row][col];
    }
  }
  const answer = cost[rows - 1][cols - 1];
  return answer === Infinity ? -1 : answer;
}

assert.equal(cheapestRoute([[1, 3, 1], [1, -1, 1], [4, 2, 1]]), 7);
assert.equal(cheapestRoute([[1, -1], [-1, 1]]), -1);
assert.equal(cheapestRoute([[4]]), 4);
assert.equal(cheapestRoute([[-1, 2], [3, 4]]), -1); // additional test: blocked start
console.log('Solution 18: all tests passed');
```

**Approach:** `cost[row][col]` is the cheapest cost of a route that ends in that cell, or `Infinity` when none exists. Blocked cells are skipped and stay `Infinity`. Other cells take the cheaper of the two neighbours (missing neighbours count as `Infinity`) and add their own cost. `Infinity + number` stays `Infinity`, so unreachable cells propagate.

**Dry run (call cheapestRoute([[1, 3, 1], [1, -1, 1], [4, 2, 1]])):**

| row | cost row |
|---|---|
| 0 | 1, 4, 5 |
| 1 | 2, Infinity (blocked), 6 |
| 2 | 6, 8, 7 |

For (1, 2): min(above 5, left Infinity) + 1 = 6. For (2, 2): min(6, 8) + 1 = 7.

**Time complexity:** O(rows × cols).

**Space complexity:** O(rows × cols) for the table.

**Edge cases:** A blocked start or end returns `-1`; a 1×1 grid returns its cost.

**Additional test:** `[[-1, 2], [3, 4]]` gives `-1`.

### Solution 19: Treasure Grid Maximum

```js
const assert = require('node:assert/strict');

function treasureMax(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const best = Array.from({ length: rows }, () => new Array(cols).fill(-Infinity));
  best[0][0] = grid[0][0];
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (row === 0 && col === 0) {
        continue;
      }
      const up = row > 0 ? best[row - 1][col] : -Infinity;
      const left = col > 0 ? best[row][col - 1] : -Infinity;
      const diagonal = row > 0 && col > 0 ? best[row - 1][col - 1] : -Infinity;
      best[row][col] = Math.max(up, left, diagonal) + grid[row][col];
    }
  }
  return best[rows - 1][cols - 1];
}

assert.equal(treasureMax([[1, -5], [-5, 2]]), 3);
assert.equal(treasureMax([[1, 2, 3], [4, 5, 6]]), 16);
assert.equal(treasureMax([[-4]]), -4);
assert.equal(treasureMax([[1], [2], [3]]), 6); // additional test: a single column
console.log('Solution 19: all tests passed');
```

**Approach:** `best[row][col]` is the largest total of a route that ends in the cell. It can arrive from above, from the left or diagonally from up-left, so take the largest of those three that exist and add the cell's value. Missing neighbours count as `-Infinity` so they never win. The loops go rows then columns, so all three neighbours are finished.

**Dry run (call treasureMax([[1, -5], [-5, 2]])):**

| cell | up | left | diagonal | best |
|---|---|---|---|---|
| (0, 0) | | | | 1 (base) |
| (0, 1) | none | 1 | none | 1 - 5 = -4 |
| (1, 0) | 1 | none | none | 1 - 5 = -4 |
| (1, 1) | -4 | -4 | 1 | 1 + 2 = 3 |

**Time complexity:** O(rows × cols).

**Space complexity:** O(rows × cols).

**Edge cases:** A 1×1 grid returns its value, even if negative; one column or one row has only one incoming move.

**Additional test:** `[[1], [2], [3]]` gives `6`.

### Solution 20: Cheapest Route in One Row

```js
const assert = require('node:assert/strict');

function cheapestRouteRolling(grid) {
  const cols = grid[0].length;
  const row = new Array(cols).fill(Infinity);
  row[0] = 0; // lets the very first cell read "0" from above and add its own cost
  for (const gridRow of grid) {
    row[0] += gridRow[0]; // first column: only from above
    for (let col = 1; col < cols; col += 1) {
      // row[col] is still the cell above; row[col - 1] is already this row's left cell
      row[col] = Math.min(row[col], row[col - 1]) + gridRow[col];
    }
  }
  return row[cols - 1];
}

assert.equal(cheapestRouteRolling([[1, 3, 1], [1, 5, 1], [4, 2, 1]]), 7);
assert.equal(cheapestRouteRolling([[5]]), 5);
assert.equal(cheapestRouteRolling([[1, 2], [1, 1]]), 3);
assert.equal(cheapestRouteRolling([[1], [2], [3]]), 6); // additional test: one column
console.log('Solution 20: all tests passed');
```

**Approach:** Row `r` of the full table reads only row `r - 1` and itself, so one array is enough. Before a slot is updated it holds the value from the row above; the slot to its left has already been updated for the current row. The first row works because every slot starts at `Infinity`, which loses to the left neighbour.

**Dry run (call cheapestRouteRolling([[1, 3, 1], [1, 5, 1], [4, 2, 1]])):**

| after grid row | row |
|---|---|
| start | 0, Infinity, Infinity |
| 0 | 1, 4, 5 |
| 1 | 2, 7, 6 |
| 2 | 6, 8, 7 |

**Time complexity:** O(rows × cols).

**Space complexity:** O(cols) auxiliary, not counting the input grid.

**Edge cases:** One column never enters the inner loop and sums the column; a 1×1 grid returns its cost.

**Additional test:** `[[1], [2], [3]]` gives `6`.

### Solution 21: Longest Shared Stretch

```js
const assert = require('node:assert/strict');

function longestSharedStretch(first, second) {
  const table = Array.from({ length: first.length + 1 }, () => new Array(second.length + 1).fill(0));
  let best = 0;
  for (let i = 1; i <= first.length; i += 1) {
    for (let j = 1; j <= second.length; j += 1) {
      if (first[i - 1] === second[j - 1]) {
        table[i][j] = table[i - 1][j - 1] + 1; // extend the stretch ending one letter earlier
        best = Math.max(best, table[i][j]);
      } // a mismatch leaves the cell at 0: the stretch is broken
    }
  }
  return best;
}

assert.equal(longestSharedStretch('photograph', 'tomography'), 6);
assert.equal(longestSharedStretch('abc', 'xyz'), 0);
assert.equal(longestSharedStretch('', 'abc'), 0);
assert.equal(longestSharedStretch('cab', 'abc'), 2); // additional test: "ab"
console.log('Solution 21: all tests passed');
```

**Approach:** Unlike a subsequence, a stretch must be unbroken, so a mismatch resets the cell to 0 instead of carrying a value forward. A match extends the diagonal neighbour. Because a stretch can end anywhere, the answer is the largest cell, tracked as we fill.

**Dry run (call longestSharedStretch('cab', 'abc'), rows for `i`, columns for `a b c`):**

| i (letter) | table[i][1..3] | best |
|---|---|---|
| 1 (c) | 0 0 1 | 1 |
| 2 (a) | 1 0 0 | 1 |
| 3 (b) | 0 2 0 | 2 |

**Time complexity:** O(n × m) with `n`, `m` the string lengths.

**Space complexity:** O(n × m) for the table.

**Edge cases:** An empty string gives 0; no shared letters gives 0.

**Additional test:** `('cab', 'abc')` gives `2`.

### Solution 22: Largest Square of Open Cells

```js
const assert = require('node:assert/strict');

function largestOpenSquare(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const size = Array.from({ length: rows }, () => new Array(cols).fill(0));
  let bestSide = 0;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (grid[row][col] === 1) {
        if (row === 0 || col === 0) {
          size[row][col] = 1;
        } else {
          size[row][col] = 1 + Math.min(size[row - 1][col], size[row][col - 1], size[row - 1][col - 1]);
        }
        bestSide = Math.max(bestSide, size[row][col]);
      }
    }
  }
  return bestSide * bestSide;
}

const grid = [[1, 0, 1, 0, 0], [1, 0, 1, 1, 1], [1, 1, 1, 1, 1], [1, 0, 0, 1, 0]];
assert.equal(largestOpenSquare(grid), 4);
assert.equal(largestOpenSquare([[0]]), 0);
assert.equal(largestOpenSquare([[1]]), 1);
assert.equal(largestOpenSquare([[1, 1], [1, 1]]), 4); // additional test
console.log('Solution 22: all tests passed');
```

**Approach:** A square of side `s` with its bottom-right corner at a cell needs three squares of side `s - 1`: one ending above, one ending to the left, one ending diagonally up-left. So the side is one more than the smallest of those three, and any blocked neighbour forces a small side. Top row and left column cells can only be 1 by 1.

**Dry run (the `size` table of the first example):**

| row | size values |
|---|---|
| 0 | 1 0 1 0 0 |
| 1 | 1 0 1 1 1 |
| 2 | 1 1 1 2 2 |
| 3 | 1 0 0 1 0 |

Cell (2, 3): up 1, left 1, diagonal 1, so side 2. The largest side is 2, area 4.

**Time complexity:** O(rows × cols).

**Space complexity:** O(rows × cols).

**Edge cases:** All blocked returns 0; a single open cell returns 1.

**Additional test:** a fully open 2 by 2 grid gives `4`.

### Solution 23: Count Square Patches

```js
const assert = require('node:assert/strict');

function countSquarePatches(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const size = Array.from({ length: rows }, () => new Array(cols).fill(0));
  let total = 0;
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (grid[row][col] === 1) {
        if (row === 0 || col === 0) {
          size[row][col] = 1;
        } else {
          size[row][col] = 1 + Math.min(size[row - 1][col], size[row][col - 1], size[row - 1][col - 1]);
        }
        total += size[row][col]; // sides 1..size all fit at this corner
      }
    }
  }
  return total;
}

assert.equal(countSquarePatches([[1, 1, 1], [1, 1, 1], [1, 1, 1]]), 14);
assert.equal(countSquarePatches([[0, 1], [1, 0]]), 2);
assert.equal(countSquarePatches([[0]]), 0);
assert.equal(countSquarePatches([[1, 1], [1, 1]]), 5); // additional test: 4 + 1
console.log('Solution 23: all tests passed');
```

**Approach:** The same table as the largest square, but read differently. If the biggest open square with its bottom-right corner at a cell has side `s`, then squares of sides `1` to `s` all have that corner, so the cell contributes `s` squares. Every square has exactly one bottom-right corner, so no square is counted twice.

**Dry run (call countSquarePatches([[1, 1, 1], [1, 1, 1], [1, 1, 1]])):**

| row | size values | row sum |
|---|---|---|
| 0 | 1 1 1 | 3 |
| 1 | 1 2 2 | 5 |
| 2 | 1 2 3 | 6 |

The total is 3 + 5 + 6 = 14.

**Time complexity:** O(rows × cols).

**Space complexity:** O(rows × cols).

**Edge cases:** No open cells returns 0.

**Additional test:** a fully open 2 by 2 grid gives `5`.

### Solution 24: Grid Routes via a Waypoint

```js
const assert = require('node:assert/strict');

// Routes moving right or down from (r0, c0) to (r1, c1) over open cells (0).
function countRoutes(grid, r0, c0, r1, c1) {
  if (r1 < r0 || c1 < c0) {
    return 0;
  }
  const rows = r1 - r0 + 1;
  const cols = c1 - c0 + 1;
  const ways = Array.from({ length: rows }, () => new Array(cols).fill(0));
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (grid[r0 + row][c0 + col] === 1) {
        continue; // a wall has 0 routes
      }
      if (row === 0 && col === 0) {
        ways[row][col] = 1;
      } else {
        const above = row > 0 ? ways[row - 1][col] : 0;
        const left = col > 0 ? ways[row][col - 1] : 0;
        ways[row][col] = above + left;
      }
    }
  }
  return ways[rows - 1][cols - 1];
}

function routesViaCheckpoint(grid, checkRow, checkCol) {
  const lastRow = grid.length - 1;
  const lastCol = grid[0].length - 1;
  const toCheckpoint = countRoutes(grid, 0, 0, checkRow, checkCol);
  const fromCheckpoint = countRoutes(grid, checkRow, checkCol, lastRow, lastCol);
  return toCheckpoint * fromCheckpoint;
}

const open3 = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
assert.equal(routesViaCheckpoint(open3, 1, 1), 4);
assert.equal(routesViaCheckpoint([[0, 1, 0], [0, 0, 0], [0, 0, 0]], 1, 1), 2);
assert.equal(routesViaCheckpoint([[0, 0], [1, 0]], 1, 0), 0);
assert.equal(routesViaCheckpoint(open3, 0, 0), 6); // additional test: all routes pass the start
console.log('Solution 24: all tests passed');
```

**Approach:** A route through the checkpoint is a route to it followed by a route from it, and the two parts are independent, so the counts multiply. One helper fills a small table of route counts over the rectangle between two cells: the start cell has 1 route (if open), walls have 0, and every other cell adds the counts above and to its left.

**Dry run (the wall example, grid `[[0,1,0],[0,0,0],[0,0,0]]`, checkpoint (1, 1)):**

| pass | rectangle | ways table | result |
|---|---|---|---|
| to checkpoint | rows 0-1, cols 0-1 | `[1, 0]`, `[1, 1]` | 1 |
| from checkpoint | rows 1-2, cols 1-2 | `[1, 1]`, `[1, 2]` | 2 |

The answer is `1 * 2 = 2`.

**Time complexity:** O(rows × cols) for the two tables together.

**Space complexity:** O(rows × cols) for the larger table.

**Edge cases:** A checkpoint that is a wall (or is unreachable) gives 0 because one factor is 0.

**Additional test:** checkpoint `(0, 0)` in an open 3 by 3 grid gives `6`, the total number of routes.

### Solution 25: Hit the Exact Weight

```js
const assert = require('node:assert/strict');

function canMakeWeight(weights, target) {
  const reachable = new Array(target + 1).fill(false);
  reachable[0] = true; // choosing nothing weighs 0
  for (const weight of weights) {
    for (let total = target; total >= weight; total -= 1) { // downwards: use each item once
      reachable[total] = reachable[total] || reachable[total - weight];
    }
  }
  return reachable[target];
}

assert.equal(canMakeWeight([3, 34, 4, 12, 5, 2], 9), true);
assert.equal(canMakeWeight([3, 34, 4], 10), false);
assert.equal(canMakeWeight([], 0), true);
assert.equal(canMakeWeight([5, 5], 10), true); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** `reachable[t]` says whether some chosen items weigh exactly `t`. Adding an item makes `t` reachable if `t - weight` was reachable before this item. Looping totals from high to low means `reachable[total - weight]` has not yet been touched by the same item, so the item is used at most once.

**Dry run (call canMakeWeight([3, 4, 5], 9), reachable totals after each item):**

| after item | reachable totals |
|---|---|
| start | 0 |
| 3 | 0, 3 |
| 4 | 0, 3, 4, 7 |
| 5 | 0, 3, 4, 5, 7, 8, 9 |

Total 9 is reachable (4 + 5).

**Time complexity:** O(n × target) with `n` items.

**Space complexity:** O(target).

**Edge cases:** Target 0 is true even with no items; items heavier than the target never enter the inner loop.

**Additional test:** `canMakeWeight([5, 5], 10)` is `true`.

### Solution 26: Two Equal-Weight Crates

```js
const assert = require('node:assert/strict');

function canSplitEvenly(weights) {
  let total = 0;
  for (const weight of weights) {
    total += weight;
  }
  if (total % 2 !== 0) {
    return false;
  }
  const half = total / 2;
  const reachable = new Array(half + 1).fill(false);
  reachable[0] = true;
  for (const weight of weights) {
    for (let sum = half; sum >= weight; sum -= 1) {
      reachable[sum] = reachable[sum] || reachable[sum - weight];
    }
  }
  return reachable[half];
}

assert.equal(canSplitEvenly([1, 5, 11, 5]), true);
assert.equal(canSplitEvenly([1, 2, 3, 5]), false);
assert.equal(canSplitEvenly([]), true);
assert.equal(canSplitEvenly([2]), false); // additional test: one package cannot be split
console.log('Solution 26: all tests passed');
```

**Approach:** Two crates of equal weight each hold half the total. So the question becomes "can some packages weigh exactly half?", the subset-sum table from Problem 25 with target `total / 2`. An odd total is rejected first, because half of it is not a whole number.

**Dry run (call canSplitEvenly([1, 5, 11, 5]), half = 11, reachable sums):**

| after item | reachable sums (up to 11) |
|---|---|
| start | 0 |
| 1 | 0, 1 |
| 5 | 0, 1, 5, 6 |
| 11 | 0, 1, 5, 6, 11 |
| 5 | 0, 1, 5, 6, 10, 11 |

Sum 11 is reachable, so the answer is `true`.

**Time complexity:** O(n × S) with `n` items and `S` the total weight.

**Space complexity:** O(S).

**Edge cases:** An empty array has total 0 and `reachable[0]` is true; an odd total returns `false` early.

**Additional test:** `canSplitEvenly([2])` is `false`.

### Solution 27: Which Items Go in the Backpack

```js
const assert = require('node:assert/strict');

function packBackpack(weights, values, capacity) {
  const count = weights.length;
  const table = Array.from({ length: count + 1 }, () => new Array(capacity + 1).fill(0));
  for (let item = 1; item <= count; item += 1) {
    for (let room = 0; room <= capacity; room += 1) {
      table[item][room] = table[item - 1][room];
      if (weights[item - 1] <= room) {
        const take = table[item - 1][room - weights[item - 1]] + values[item - 1];
        table[item][room] = Math.max(table[item][room], take);
      }
    }
  }
  const items = [];
  let room = capacity;
  for (let item = count; item >= 1; item -= 1) {
    if (table[item][room] !== table[item - 1][room]) { // the value changed, so this item was taken
      items.push(item - 1);
      room -= weights[item - 1];
    }
  }
  return { value: table[count][capacity], items: items.reverse() };
}

assert.deepEqual(packBackpack([1, 3, 4, 5], [1, 4, 5, 7], 7), { value: 9, items: [1, 2] });
assert.deepEqual(packBackpack([2, 3], [3, 4], 1), { value: 0, items: [] });
assert.deepEqual(packBackpack([], [], 5), { value: 0, items: [] });
assert.deepEqual(packBackpack([4], [9], 4), { value: 9, items: [0] }); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** Fill the full table: each cell is the better of skipping the item (cell above) or taking it (value plus the cell above at the reduced room). To rebuild, walk the rows from the bottom. If a cell equals the one above, the item changed nothing and was skipped; if it is different, the item must have been taken, so we subtract its weight and continue one row up.

**Dry run (the table for rooms 0 to 7 and the walk):**

| row | table[item][0..7] |
|---|---|
| 0 | 0 0 0 0 0 0 0 0 |
| 1 (1, 1) | 0 1 1 1 1 1 1 1 |
| 2 (3, 4) | 0 1 1 4 5 5 5 5 |
| 3 (4, 5) | 0 1 1 4 5 6 6 9 |
| 4 (5, 7) | 0 1 1 4 5 7 8 9 |

Walk from room 7: row 4 equals row 3 (9), skip. Row 3 (9) differs from row 2 (5): take index 2, room 3. Row 2 (4) differs from row 1 (1): take index 1, room 0. Row 1 equals row 0, skip.

**Time complexity:** O(n × capacity) to fill, O(n) to walk back.

**Space complexity:** O(n × capacity) for the table; a rolled row would be smaller but could not be walked back.

**Edge cases:** No items, or nothing that fits, gives value 0 and an empty list.

**Additional test:** one item that exactly fits is taken.

### Solution 28: Unlimited Stock Backpack

```js
const assert = require('node:assert/strict');

function unlimitedBackpack(weights, values, capacity) {
  const best = new Array(capacity + 1).fill(0);
  for (let item = 0; item < weights.length; item += 1) {
    for (let room = weights[item]; room <= capacity; room += 1) { // upwards: reuse is allowed
      best[room] = Math.max(best[room], best[room - weights[item]] + values[item]);
    }
  }
  return best[capacity];
}

assert.equal(unlimitedBackpack([2, 3], [3, 5], 7), 11);
assert.equal(unlimitedBackpack([5], [10], 4), 0);
assert.equal(unlimitedBackpack([], [], 9), 0);
assert.equal(unlimitedBackpack([1], [2], 5), 10); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** Same table as 0/1 knapsack, but the loop over `room` goes **up**. When `best[room - weight]` has already been updated for this item, taking the item again is allowed, which is exactly "unlimited copies". Going down would forbid reuse (Problem 25 and the lesson's Mistake 4 show the contrast).

**Dry run (call unlimitedBackpack([2, 3], [3, 5], 7), `best[0..7]` after each item):**

| after item | best |
|---|---|
| start | 0 0 0 0 0 0 0 0 |
| (2, 3) | 0 0 3 3 6 6 9 9 |
| (3, 5) | 0 0 3 5 6 8 10 11 |

`best[7] = max(9, best[4] + 5) = 11`.

**Time complexity:** O(n × capacity).

**Space complexity:** O(capacity).

**Edge cases:** Items heavier than the capacity never run; no items gives 0.

**Additional test:** weight 1 and value 2 with capacity 5 gives `10`.

### Solution 29: Print One Longest Rising Subsequence

```js
const assert = require('node:assert/strict');

function risingSequence(numbers) {
  const count = numbers.length;
  const endingHere = new Array(count).fill(1);
  const previous = new Array(count).fill(-1);
  let bestLength = 0;
  let bestEnd = -1;
  for (let index = 0; index < count; index += 1) {
    for (let before = 0; before < index; before += 1) {
      if (numbers[before] < numbers[index] && endingHere[before] + 1 > endingHere[index]) {
        endingHere[index] = endingHere[before] + 1;
        previous[index] = before;
      }
    }
    if (endingHere[index] > bestLength) {
      bestLength = endingHere[index];
      bestEnd = index;
    }
  }
  const sequence = [];
  for (let at = bestEnd; at !== -1; at = previous[at]) {
    sequence.push(numbers[at]);
  }
  return sequence.reverse();
}

assert.deepEqual(risingSequence([3, 10, 2, 1, 20]), [3, 10, 20]);
assert.deepEqual(risingSequence([5, 4, 3]), [5]);
assert.deepEqual(risingSequence([]), []);
assert.deepEqual(risingSequence([1, 2, 3]), [1, 2, 3]); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** The length table says how long the best subsequence ending at each index is; `previous` says which earlier index gave that length. The best overall subsequence ends where `endingHere` is largest, so remember that index. To rebuild, follow `previous` links from that end back to `-1`, collecting values, and reverse them.

**Dry run (call risingSequence([3, 10, 2, 1, 20])):**

| index | number | endingHere | previous |
|---|---|---|---|
| 0 | 3 | 1 | -1 |
| 1 | 10 | 2 | 0 |
| 2 | 2 | 1 | -1 |
| 3 | 1 | 1 | -1 |
| 4 | 20 | 3 | 1 |

The best end is index 4. Walk: 4, 1, 0 gives values 20, 10, 3; reversed: `[3, 10, 20]`.

**Time complexity:** O(n²).

**Space complexity:** O(n) for the two tables and the answer.

**Edge cases:** Empty input: `bestEnd` stays `-1` and the walk produces `[]`; a decreasing list returns its first element.

**Additional test:** `[1, 2, 3]` returns `[1, 2, 3]`.

### Solution 30: Heaviest Rising Subsequence

```js
const assert = require('node:assert/strict');

function heaviestRising(numbers) {
  const sumEnding = new Array(numbers.length).fill(0);
  let best = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    let bestBefore = 0; // 0 means "start a new subsequence here"
    for (let before = 0; before < index; before += 1) {
      if (numbers[before] < numbers[index]) {
        bestBefore = Math.max(bestBefore, sumEnding[before]);
      }
    }
    sumEnding[index] = numbers[index] + bestBefore;
    best = Math.max(best, sumEnding[index]);
  }
  return best;
}

assert.equal(heaviestRising([1, 101, 2, 3, 100, 4, 5]), 106);
assert.equal(heaviestRising([5, 4, 3]), 5);
assert.equal(heaviestRising([]), 0);
assert.equal(heaviestRising([10, 5, 4, 3]), 10); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** The loops are those of the length version, but a cell now holds a sum. A subsequence ending at `index` is the number itself plus the heaviest rising subsequence that ends at some earlier, smaller number (or nothing). Because all numbers are positive, extending never hurts, but the heaviest overall may end anywhere, so keep the maximum cell.

**Dry run (call heaviestRising([1, 101, 2, 3, 100, 4, 5])):**

| index | number | best earlier smaller sum | sumEnding |
|---|---|---|---|
| 0 | 1 | none (0) | 1 |
| 1 | 101 | 1 | 102 |
| 2 | 2 | 1 | 3 |
| 3 | 3 | 3 (from index 2) | 6 |
| 4 | 100 | 6 | 106 |
| 6 | 5 | 10 (from index 5) | 15 |

(Index 5, number 4, gets `4 + 6 = 10`.) The largest cell is 106.

**Time complexity:** O(n²).

**Space complexity:** O(n).

**Edge cases:** Empty input returns 0; a decreasing list returns its largest element.

**Additional test:** `[10, 5, 4, 3]` gives `10`.

### Solution 31: Longest Mirror Subsequence

```js
const assert = require('node:assert/strict');

function longestMirror(text) {
  const size = text.length;
  const table = Array.from({ length: size }, () => new Array(size).fill(0));
  for (let length = 1; length <= size; length += 1) {
    for (let start = 0; start + length <= size; start += 1) {
      const end = start + length - 1;
      if (length === 1) {
        table[start][end] = 1;
      } else if (text[start] === text[end]) {
        const inside = length === 2 ? 0 : table[start + 1][end - 1];
        table[start][end] = inside + 2;
      } else {
        table[start][end] = Math.max(table[start + 1][end], table[start][end - 1]);
      }
    }
  }
  return size === 0 ? 0 : table[0][size - 1];
}

assert.equal(longestMirror('bbbab'), 4);
assert.equal(longestMirror('cbbd'), 2);
assert.equal(longestMirror(''), 0);
assert.equal(longestMirror('agbdba'), 5); // additional test: "abdba"
console.log('Solution 31: all tests passed');
```

**Approach:** `table[start][end]` is the longest mirror subsequence inside `text[start..end]`. If both ends match, they can wrap the best mirror of the inside, adding 2. If not, at least one end is unused, so take the better of dropping the left end or the right end. Both choices read shorter ranges, so we fill by length.

**Dry run (call longestMirror('cbbd')):**

| length | range | rule | value |
|---|---|---|---|
| 1 | c, b, b, d | single letters | 1 each |
| 2 | cb | differ: max(1, 1) | 1 |
| 2 | bb | equal: 0 + 2 | 2 |
| 2 | bd | differ: max(1, 1) | 1 |
| 3 | cbb | differ: max(`bb` 2, `cb` 1) | 2 |
| 4 | cbbd | differ: max(`bbd` 2, `cbb` 2) | 2 |

**Time complexity:** O(n²) with `n` the text length.

**Space complexity:** O(n²).

**Edge cases:** Empty text returns 0; one letter returns 1.

**Additional test:** `longestMirror('agbdba')` is `5`.

### Solution 32: Palindrome Flag Table

```js
const assert = require('node:assert/strict');

function longestPalindromeText(text) {
  const size = text.length;
  const isPalindrome = Array.from({ length: size }, () => new Array(size).fill(false));
  let bestStart = 0;
  let bestLength = 0;
  for (let start = size - 1; start >= 0; start -= 1) {
    for (let end = start; end < size; end += 1) {
      const innerOk = end - start < 2 || isPalindrome[start + 1][end - 1];
      if (text[start] === text[end] && innerOk) {
        isPalindrome[start][end] = true;
        const length = end - start + 1;
        if (length > bestLength || (length === bestLength && start < bestStart)) {
          bestLength = length;
          bestStart = start;
        }
      }
    }
  }
  return text.slice(bestStart, bestStart + bestLength);
}

assert.equal(longestPalindromeText('babad'), 'bab');
assert.equal(longestPalindromeText('cbbd'), 'bb');
assert.equal(longestPalindromeText(''), '');
assert.equal(longestPalindromeText('racecar'), 'racecar'); // additional test
console.log('Solution 32: all tests passed');
```

**Approach:** A range is a palindrome when its end letters match and its inside is a palindrome. The inside belongs to row `start + 1`, so looping `start` from the end down guarantees that row is finished. This is a second valid fill order beside "by length". Each flagged range updates the best, preferring longer ranges and, for equal lengths, the smaller `start`.

**Dry run (call longestPalindromeText('cbbd')):**

| start | end | flag | best so far |
|---|---|---|---|
| 3 | 3 | true (`d`) | `d` |
| 2 | 2, 3 | `b` true; `bd` false | `b` (start 2) is not longer than `d`, but start 2 < 3, so `b` |
| 1 | 1, 2 | `b` true; `bb` true | `bb` |
| 1 | 3 | `bbd` false | `bb` |
| 0 | 0..3 | `c` true; others false | `bb` |

**Time complexity:** O(n²) with `n` the text length.

**Space complexity:** O(n²).

**Edge cases:** Empty text returns `''`; with no repeats, the first letter is returned (leftmost length-1 palindrome).

**Additional test:** `racecar` returns itself.

### Solution 33: Dungeon Entry Health

```js
const assert = require('node:assert/strict');

function minimumStartHealth(dungeon) {
  const rows = dungeon.length;
  const cols = dungeon[0].length;
  const need = Array.from({ length: rows + 1 }, () => new Array(cols + 1).fill(Infinity));
  need[rows][cols - 1] = 1; // beyond the last cell we only need to be alive
  need[rows - 1][cols] = 1;
  for (let row = rows - 1; row >= 0; row -= 1) {
    for (let col = cols - 1; col >= 0; col -= 1) {
      const nextNeed = Math.min(need[row + 1][col], need[row][col + 1]);
      need[row][col] = Math.max(1, nextNeed - dungeon[row][col]);
    }
  }
  return need[0][0];
}

assert.equal(minimumStartHealth([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]), 7);
assert.equal(minimumStartHealth([[100]]), 1);
assert.equal(minimumStartHealth([[-3]]), 4);
assert.equal(minimumStartHealth([[0, -2], [5, 0]]), 1); // additional test: go down, heal, no damage
console.log('Solution 33: all tests passed');
```

**Approach:** From the start, the best move depends on the future, so define the state from the end: `need[r][c]` is the health required when entering `(r, c)`. After this cell you continue to the cheaper-to-finish neighbour, so you need `min(need below, need right) - cell value` here, but never less than 1. Borders hold `Infinity` (no such neighbour) except the two cells next to the exit, which hold 1. Loops run backwards so both neighbours are ready.

**Dry run (the `need` table of the first example):**

| row | need[row][0..2] |
|---|---|
| 2 | 1, 1, 6 |
| 1 | 6, 11, 5 |
| 0 | 7, 5, 2 |

Cell (0, 0): min(6 below, 5 right) = 5, minus -2 gives 7.

**Time complexity:** O(rows × cols).

**Space complexity:** O(rows × cols).

**Edge cases:** A healing-only dungeon still needs 1; the table has a border row and column so no cell reads outside.

**Additional test:** `[[0, -2], [5, 0]]` gives `1`.

### Solution 34: Fewest Insertions for a Mirror

```js
const assert = require('node:assert/strict');

function fewestInsertions(text) {
  const size = text.length;
  const insertions = Array.from({ length: size }, () => new Array(size).fill(0));
  for (let length = 2; length <= size; length += 1) {
    for (let start = 0; start + length <= size; start += 1) {
      const end = start + length - 1;
      if (text[start] === text[end]) {
        insertions[start][end] = length === 2 ? 0 : insertions[start + 1][end - 1];
      } else {
        insertions[start][end] = 1 + Math.min(insertions[start + 1][end], insertions[start][end - 1]);
      }
    }
  }
  return size === 0 ? 0 : insertions[0][size - 1];
}

assert.equal(fewestInsertions('abcd'), 3);
assert.equal(fewestInsertions('aab'), 1);
assert.equal(fewestInsertions(''), 0);
assert.equal(fewestInsertions('abcda'), 2); // additional test
console.log('Solution 34: all tests passed');
```

**Approach:** Ranges of length 1 already read as palindromes, so their cost stays 0. For a longer range, matching end letters cost whatever the inside costs. Otherwise one insertion mirrors one of the ends, and we continue with the range that drops the other end, whichever is cheaper. Filling by length keeps every read range ready.

**Dry run (call fewestInsertions('aab')):**

| length | range | rule | cost |
|---|---|---|---|
| 1 | a, a, b | already palindromes | 0 |
| 2 | aa | equal, inside empty | 0 |
| 2 | ab | differ: 1 + min(0, 0) | 1 |
| 3 | aab | differ: 1 + min(`ab` 1, `aa` 0) | 1 |

**Time complexity:** O(n²).

**Space complexity:** O(n²).

**Edge cases:** Empty and one-letter texts cost 0; an existing palindrome costs 0.

**Additional test:** `fewestInsertions('abcda')` is `2`.

### Solution 35: Stock Trades With Cooldown

```js
const assert = require('node:assert/strict');

function maxProfitCooldown(prices) {
  const days = prices.length;
  if (days === 0) {
    return 0;
  }
  const hold = new Array(days).fill(-Infinity);
  const sold = new Array(days).fill(-Infinity);
  const rest = new Array(days).fill(0);
  hold[0] = -prices[0]; // buy on day 0
  for (let day = 1; day < days; day += 1) {
    hold[day] = Math.max(hold[day - 1], rest[day - 1] - prices[day]); // keep, or buy from rest
    sold[day] = hold[day - 1] + prices[day]; // sell what we held yesterday
    rest[day] = Math.max(rest[day - 1], sold[day - 1]); // stay free, or cooldown ends
  }
  return Math.max(sold[days - 1], rest[days - 1]);
}

assert.equal(maxProfitCooldown([1, 2, 3, 0, 2]), 3);
assert.equal(maxProfitCooldown([1]), 0);
assert.equal(maxProfitCooldown([]), 0);
assert.equal(maxProfitCooldown([3, 2, 1]), 0); // additional test: falling prices
console.log('Solution 35: all tests passed');
```

**Approach:** Each day is in exactly one state, and each state's best profit depends only on yesterday's states. `hold` comes from holding yesterday or buying from `rest` (the cooldown means we cannot buy from `sold`). `sold` comes from holding yesterday and selling today. `rest` comes from resting yesterday or from yesterday's `sold` (the cooldown just ended). The answer cannot end while holding.

**Dry run (call maxProfitCooldown([1, 2, 3, 0, 2])):**

| day | price | hold | sold | rest |
|---|---|---|---|---|
| 0 | 1 | -1 | -Infinity | 0 |
| 1 | 2 | -1 | 1 | 0 |
| 2 | 3 | -1 | 2 | 1 |
| 3 | 0 | 1 | -1 | 2 |
| 4 | 2 | 1 | 3 | 2 |

The answer is `max(3, 2) = 3`.

**Time complexity:** O(n) with `n` days.

**Space complexity:** O(n) for the three tables; three variables would do, since each day reads only yesterday.

**Edge cases:** No prices returns 0; falling prices keep `rest` at 0.

**Additional test:** `[3, 2, 1]` gives `0`.

### Solution 36: Best Profit With k Trades

```js
const assert = require('node:assert/strict');

function maxProfitKTrades(k, prices) {
  const buy = new Array(k + 1).fill(-Infinity); // money after the j-th buy
  const sell = new Array(k + 1).fill(0); // money after the j-th sale; sell[0] = no trades
  for (const price of prices) {
    for (let trade = 1; trade <= k; trade += 1) {
      buy[trade] = Math.max(buy[trade], sell[trade - 1] - price);
      sell[trade] = Math.max(sell[trade], buy[trade] + price);
    }
  }
  return sell[k];
}

assert.equal(maxProfitKTrades(2, [3, 2, 6, 5, 0, 3]), 7);
assert.equal(maxProfitKTrades(1, [7, 1, 5, 3, 6, 4]), 5);
assert.equal(maxProfitKTrades(0, [1, 5]), 0);
assert.equal(maxProfitKTrades(2, [3, 3, 5, 0, 0, 3, 1, 4]), 6); // additional test
console.log('Solution 36: all tests passed');
```

**Approach:** The state is (trade number, owning or not). `buy[j]` is the best money right after the `j`-th buy, which can start only once `j - 1` sales are done (`sell[j - 1]`). `sell[j]` is the best money after the `j`-th sale. The table is rolled over days: each price updates every trade number, and a buy and sale on the same day is harmless (it adds 0). The answer is `sell[k]`.

**Dry run (call maxProfitKTrades(2, [3, 2, 6, 5, 0, 3])):**

| price | buy[1] | sell[1] | buy[2] | sell[2] |
|---|---|---|---|---|
| 3 | -3 | 0 | -3 | 0 |
| 2 | -2 | 0 | -2 | 0 |
| 6 | -2 | 4 | -2 | 4 |
| 5 | -2 | 4 | -1 | 4 |
| 0 | 0 | 4 | 4 | 4 |
| 3 | 0 | 4 | 4 | 7 |

**Time complexity:** O(n × k) with `n` days.

**Space complexity:** O(k).

**Edge cases:** `k = 0` gives 0; extra trades beyond what helps do not lower the profit.

**Additional test:** `maxProfitKTrades(2, [3, 3, 5, 0, 0, 3, 1, 4])` is `6`.

### Solution 37: Trading With a Fee

```js
const assert = require('node:assert/strict');

function maxProfitWithFee(prices, fee) {
  if (prices.length === 0) {
    return 0;
  }
  let hold = -prices[0]; // bought on day 0
  let free = 0; // owns nothing
  for (let day = 1; day < prices.length; day += 1) {
    const newFree = Math.max(free, hold + prices[day] - fee); // sell, paying the fee
    const newHold = Math.max(hold, free - prices[day]); // buy
    free = newFree;
    hold = newHold;
  }
  return free;
}

assert.equal(maxProfitWithFee([1, 3, 2, 8, 4, 9], 2), 8);
assert.equal(maxProfitWithFee([1, 3, 7, 5, 10, 3], 3), 6);
assert.equal(maxProfitWithFee([], 2), 0);
assert.equal(maxProfitWithFee([5, 4, 3], 1), 0); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** Two states per day, `hold` and `free`, each depending only on yesterday's pair. Selling from `hold` moves to `free` and pays the fee once per trade. Buying from `free` moves to `hold`. Both new values are computed from the old pair before either variable is overwritten. Ending the last day free is always at least as good as holding, so the answer is `free`.

**Dry run (call maxProfitWithFee([1, 3, 2, 8, 4, 9], 2)):**

| price | hold | free |
|---|---|---|
| 1 | -1 | 0 |
| 3 | -1 | 0 |
| 2 | -1 | 0 |
| 8 | -1 | 5 |
| 4 | 1 | 5 |
| 9 | 1 | 8 |

**Time complexity:** O(n) with `n` days.

**Space complexity:** O(1).

**Edge cases:** Empty prices return 0; falling prices never trade.

**Additional test:** `maxProfitWithFee([5, 4, 3], 1)` is `0`.

### Solution 38: Cheapest Order to Multiply Matrices

```js
const assert = require('node:assert/strict');

function cheapestMultiplyOrder(dims) {
  const count = dims.length - 1; // number of matrices
  const cost = Array.from({ length: count }, () => new Array(count).fill(0));
  for (let length = 2; length <= count; length += 1) {
    for (let first = 0; first + length <= count; first += 1) {
      const last = first + length - 1;
      cost[first][last] = Infinity;
      for (let split = first; split < last; split += 1) {
        const total = cost[first][split] + cost[split + 1][last] + dims[first] * dims[split + 1] * dims[last + 1];
        cost[first][last] = Math.min(cost[first][last], total);
      }
    }
  }
  return cost[0][count - 1];
}

assert.equal(cheapestMultiplyOrder([10, 30, 5, 60]), 4500);
assert.equal(cheapestMultiplyOrder([5, 10]), 0);
assert.equal(cheapestMultiplyOrder([40, 20, 30, 10, 30]), 26000);
assert.equal(cheapestMultiplyOrder([2, 3, 4]), 24); // additional test: 2 * 3 * 4
console.log('Solution 38: all tests passed');
```

**Approach:** `cost[first][last]` is the cheapest way to multiply the matrices `first` to `last`. The final multiplication joins a left part and a right part split at some `split`; the left part is a `dims[first] × dims[split + 1]` matrix and the right a `dims[split + 1] × dims[last + 1]` matrix, so joining costs `dims[first] * dims[split + 1] * dims[last + 1]`. Both parts are shorter chains, so we fill by chain length. One matrix costs 0.

**Dry run (call cheapestMultiplyOrder([10, 30, 5, 60])):**

| length | range | splits tried | cost |
|---|---|---|---|
| 1 | each matrix | none | 0 |
| 2 | 0..1 | split 0: 10 * 30 * 5 | 1500 |
| 2 | 1..2 | split 1: 30 * 5 * 60 | 9000 |
| 3 | 0..2 | split 0: 0 + 9000 + 10 * 30 * 60 = 27000 | |
| 3 | 0..2 | split 1: 1500 + 0 + 10 * 5 * 60 = 4500 | 4500 |

**Time complexity:** O(n³) with `n` matrices: O(n²) cells, O(n) splits each.

**Space complexity:** O(n²).

**Edge cases:** A single matrix (`dims.length === 2`) skips the loops and returns 0.

**Additional test:** `[2, 3, 4]` gives `24`.

### Solution 39: Falling Down the Triangle

```js
const assert = require('node:assert/strict');

function fallingTriangle(triangle) {
  const rows = triangle.length;
  const row = triangle[rows - 1].slice(); // copy: the input must stay unchanged
  for (let r = rows - 2; r >= 0; r -= 1) {
    for (let col = 0; col <= r; col += 1) {
      row[col] = triangle[r][col] + Math.min(row[col], row[col + 1]);
    }
  }
  return row[0];
}

const input = [[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]];
assert.equal(fallingTriangle(input), 11);
assert.equal(fallingTriangle([[5]]), 5);
assert.equal(fallingTriangle([[1], [2, 3]]), 3);
assert.deepEqual(input[3], [4, 1, 8, 3]); // additional test: the input is not modified
console.log('Solution 39: all tests passed');
```

**Approach:** Starting from the bottom, `row[col]` always means "the smallest total from this cell down to the bottom". A cell in the row above picks the smaller of the two cells below it. Moving up one row only needs the row just below, so one array is reused. Going left to right is safe: when we write `row[col]` we still need `row[col]` and `row[col + 1]`, both not yet overwritten.

**Dry run (call fallingTriangle([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]])):**

| after row | row array (first cells) |
|---|---|
| bottom copy | 4, 1, 8, 3 |
| row 2 | 6 + 1 = 7, 5 + 1 = 6, 7 + 3 = 10 |
| row 1 | 3 + 6 = 9, 4 + 6 = 10 |
| row 0 | 2 + 9 = 11 |

**Time complexity:** O(N) with `N` the number of numbers in the triangle.

**Space complexity:** O(rows) auxiliary for the copied row.

**Edge cases:** A one-row triangle returns its only number; the input is copied so it stays unchanged.

**Additional test:** the input array's last row is still `[4, 1, 8, 3]` after the call.

### Solution 40: Count Subsequence Spellings

```js
const assert = require('node:assert/strict');

function countSpellings(text, target) {
  const table = Array.from({ length: text.length + 1 }, () => new Array(target.length + 1).fill(0));
  for (let i = 0; i <= text.length; i += 1) {
    table[i][0] = 1; // the empty target: choose nothing
  }
  for (let i = 1; i <= text.length; i += 1) {
    for (let j = 1; j <= target.length; j += 1) {
      table[i][j] = table[i - 1][j]; // leave the last text letter unused
      if (text[i - 1] === target[j - 1]) {
        table[i][j] += table[i - 1][j - 1]; // or use it for the last target letter
      }
    }
  }
  return table[text.length][target.length];
}

assert.equal(countSpellings('rabbbit', 'rabbit'), 3);
assert.equal(countSpellings('babgbag', 'bag'), 5);
assert.equal(countSpellings('abc', ''), 1);
assert.equal(countSpellings('aab', 'ab'), 2); // additional test
console.log('Solution 40: all tests passed');
```

**Approach:** The last letter of the text prefix is either unused, which keeps `table[i - 1][j]` ways, or it matches the last target letter, which adds the ways to spell the shorter target from the shorter text, `table[i - 1][j - 1]`. The two cases use different positions, so they add without overlap. Column 0 is all 1s; row 0 is 0 except the corner.

**Dry run (call countSpellings('aab', 'ab'), columns j = 0, 1, 2):**

| i (letter) | table[i][0..2] | why |
|---|---|---|
| 0 | 1, 0, 0 | no text |
| 1 (a) | 1, 1, 0 | `a` matches target[0] |
| 2 (a) | 1, 2, 0 | second `a` adds a way for `a` |
| 3 (b) | 1, 2, 2 | `b` matches target[1]: 0 + table[2][1] = 2 |

**Time complexity:** O(n × m) with `n` the text and `m` the target length.

**Space complexity:** O(n × m).

**Edge cases:** An empty target gives 1; a target longer than the text gives 0.

**Additional test:** `countSpellings('aab', 'ab')` is `2`.

### Solution 41: Rolling Rows for Shared Subsequence Length

```js
const assert = require('node:assert/strict');

function sharedLengthRolling(first, second) {
  const columns = first.length >= second.length ? second : first; // shorter text on the columns
  const rowsText = first.length >= second.length ? first : second;
  let previous = new Array(columns.length + 1).fill(0);
  for (let i = 1; i <= rowsText.length; i += 1) {
    const current = new Array(columns.length + 1).fill(0);
    for (let j = 1; j <= columns.length; j += 1) {
      if (rowsText[i - 1] === columns[j - 1]) {
        current[j] = previous[j - 1] + 1;
      } else {
        current[j] = Math.max(previous[j], current[j - 1]);
      }
    }
    previous = current;
  }
  return previous[columns.length];
}

assert.equal(sharedLengthRolling('abcde', 'ace'), 3);
assert.equal(sharedLengthRolling('abc', 'def'), 0);
assert.equal(sharedLengthRolling('', 'abc'), 0);
assert.equal(sharedLengthRolling('ace', 'abcde'), 3); // additional test: order of arguments does not matter
console.log('Solution 41: all tests passed');
```

**Approach:** In the full table a cell reads the diagonal and above cells (previous row) and the left cell (same row). Only two rows are ever needed: `previous` and `current`. After a row is finished it becomes `previous`. Putting the shorter text on the columns makes each row as short as possible, so the extra space is O(min(n, m)). The cost is that the table is gone, so only the length, not the sequence, can be returned.

**Dry run (call sharedLengthRolling('abcde', 'ace'), the current row after each letter):**

| letter | current[0..3] |
|---|---|
| a | 0 1 1 1 |
| b | 0 1 1 1 |
| c | 0 1 2 2 |
| d | 0 1 2 2 |
| e | 0 1 2 3 |

**Time complexity:** O(n × m) with `n`, `m` the lengths.

**Space complexity:** O(min(n, m)) auxiliary: two rows.

**Edge cases:** An empty text gives 0; swapping the arguments gives the same answer.

**Additional test:** `('ace', 'abcde')` is `3`.

### Solution 42: Largest Divisible Group

```js
const assert = require('node:assert/strict');

function largestDivisibleGroup(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  const count = sorted.length;
  const size = new Array(count).fill(1);
  const previous = new Array(count).fill(-1);
  let bestSize = 0;
  let bestEnd = -1;
  for (let index = 0; index < count; index += 1) {
    for (let before = 0; before < index; before += 1) {
      if (sorted[index] % sorted[before] === 0 && size[before] + 1 > size[index]) {
        size[index] = size[before] + 1;
        previous[index] = before;
      }
    }
    if (size[index] > bestSize) {
      bestSize = size[index];
      bestEnd = index;
    }
  }
  const group = [];
  for (let at = bestEnd; at !== -1; at = previous[at]) {
    group.push(sorted[at]);
  }
  return group.reverse();
}

assert.deepEqual(largestDivisibleGroup([1, 2, 4, 8]), [1, 2, 4, 8]);
assert.deepEqual(largestDivisibleGroup([20, 3, 10, 5, 21]), [5, 10, 20]);
assert.deepEqual(largestDivisibleGroup([]), []);
assert.deepEqual(largestDivisibleGroup([7]), [7]); // additional test
console.log('Solution 42: all tests passed');
```

**Approach:** If every number in a chain divides the next one, then each divides all the later ones too (divisibility passes along), so checking neighbours in sorted order is enough. That is a rising-subsequence table with "divisible by" in place of "smaller than". Sorting a copy makes sure a divisor always comes before its multiples. Predecessor links let us rebuild the group.

**Dry run (call largestDivisibleGroup([20, 3, 10, 5, 21]), sorted `3 5 10 20 21`):**

| index | number | divisible earlier | size | previous |
|---|---|---|---|---|
| 0 | 3 | none | 1 | -1 |
| 1 | 5 | none | 1 | -1 |
| 2 | 10 | 5 | 2 | 1 |
| 3 | 20 | 5 (size 1), 10 (size 2) | 3 | 2 |
| 4 | 21 | 3 | 2 | 0 |

Best end is index 3: walk 20, 10, 5 and reverse.

**Time complexity:** O(n²) after an O(n log n) sort.

**Space complexity:** O(n).

**Edge cases:** Empty input returns `[]`; one number returns itself.

**Additional test:** `[7]` returns `[7]`.

### Solution 43: Nested Boxes Stack

```js
const assert = require('node:assert/strict');

function maxNestedBoxes(boxes) {
  const sorted = boxes.slice().sort((a, b) => a[0] - b[0]);
  const depth = new Array(sorted.length).fill(1);
  let best = 0;
  for (let index = 0; index < sorted.length; index += 1) {
    for (let before = 0; before < index; before += 1) {
      const fits = sorted[before][0] < sorted[index][0] && sorted[before][1] < sorted[index][1];
      if (fits) {
        depth[index] = Math.max(depth[index], depth[before] + 1);
      }
    }
    best = Math.max(best, depth[index]);
  }
  return best;
}

assert.equal(maxNestedBoxes([[5, 4], [6, 4], [6, 7], [2, 3]]), 3);
assert.equal(maxNestedBoxes([[1, 1], [1, 1]]), 1);
assert.equal(maxNestedBoxes([]), 0);
assert.equal(maxNestedBoxes([[1, 5], [2, 4], [3, 3]]), 1); // additional test: widths grow, heights shrink
console.log('Solution 43: all tests passed');
```

**Approach:** Sorting by width means that a box that can sit inside box `i` is always earlier in the order. Then it is a rising-chain table with a two-part rule: the width **and** the height must be strictly smaller. Equal widths simply fail the width test, so they never chain. `depth[i]` is the longest chain ending with box `i` as the outer box; the answer is the largest cell.

**Dry run (call maxNestedBoxes([[5, 4], [6, 4], [6, 7], [2, 3]]), sorted by width):**

| index | box | boxes that fit inside | depth |
|---|---|---|---|
| 0 | [2, 3] | none | 1 |
| 1 | [5, 4] | [2, 3] | 2 |
| 2 | [6, 4] | [2, 3] (not [5, 4]: heights equal) | 2 |
| 3 | [6, 7] | [2, 3], [5, 4] (not [6, 4]: widths equal) | 3 |

**Time complexity:** O(n²) after an O(n log n) sort.

**Space complexity:** O(n); the input is copied before sorting.

**Edge cases:** No boxes returns 0; identical boxes return 1.

**Additional test:** `[[1, 5], [2, 4], [3, 3]]` gives `1`.

### Solution 44: Count Longest Rising Subsequences

```js
const assert = require('node:assert/strict');

function countLongestRising(numbers) {
  const count = numbers.length;
  const length = new Array(count).fill(1);
  const ways = new Array(count).fill(1);
  let longest = 0;
  for (let index = 0; index < count; index += 1) {
    for (let before = 0; before < index; before += 1) {
      if (numbers[before] < numbers[index]) {
        if (length[before] + 1 > length[index]) {
          length[index] = length[before] + 1;
          ways[index] = ways[before]; // a longer length: restart the count
        } else if (length[before] + 1 === length[index]) {
          ways[index] += ways[before]; // same length through another predecessor
        }
      }
    }
    longest = Math.max(longest, length[index]);
  }
  let total = 0;
  for (let index = 0; index < count; index += 1) {
    if (length[index] === longest) {
      total += ways[index];
    }
  }
  return total;
}

assert.equal(countLongestRising([1, 3, 5, 4, 7]), 2);
assert.equal(countLongestRising([2, 2, 2, 2, 2]), 5);
assert.equal(countLongestRising([]), 0);
assert.equal(countLongestRising([1, 2, 4, 3, 5, 4, 7, 2]), 3); // additional test
console.log('Solution 44: all tests passed');
```

**Approach:** Two tables are filled together. `length[i]` is the longest rising subsequence ending at `i`; `ways[i]` is how many reach that length. A predecessor that gives a strictly longer length replaces the count; one that gives the same length adds its count, because those subsequences are different. The answer sums `ways` over every index whose length is the overall longest.

**Dry run (call countLongestRising([1, 3, 5, 4, 7])):**

| index | number | length | ways | reason |
|---|---|---|---|---|
| 0 | 1 | 1 | 1 | alone |
| 1 | 3 | 2 | 1 | after 1 |
| 2 | 5 | 3 | 1 | after 3 |
| 3 | 4 | 3 | 1 | after 3 |
| 4 | 7 | 4 | 2 | after 5 (1 way), then after 4 adds 1 |

The longest length is 4, only at index 4, so the answer is 2.

**Time complexity:** O(n²).

**Space complexity:** O(n).

**Edge cases:** Empty input returns 0; all equal numbers return `n`.

**Additional test:** `[1, 2, 4, 3, 5, 4, 7, 2]` gives `3`.

### Solution 45: Shortest Common Supersequence Rebuild

```js
const assert = require('node:assert/strict');

function shortestSupersequence(first, second) {
  const n = first.length;
  const m = second.length;
  const shared = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0));
  for (let i = 1; i <= n; i += 1) {
    for (let j = 1; j <= m; j += 1) {
      if (first[i - 1] === second[j - 1]) {
        shared[i][j] = shared[i - 1][j - 1] + 1;
      } else {
        shared[i][j] = Math.max(shared[i - 1][j], shared[i][j - 1]);
      }
    }
  }
  const letters = [];
  let i = n;
  let j = m;
  while (i > 0 && j > 0) {
    if (first[i - 1] === second[j - 1]) {
      letters.push(first[i - 1]); // shared letter written once
      i -= 1;
      j -= 1;
    } else if (shared[i - 1][j] >= shared[i][j - 1]) {
      letters.push(first[i - 1]);
      i -= 1;
    } else {
      letters.push(second[j - 1]);
      j -= 1;
    }
  }
  while (i > 0) {
    letters.push(first[i - 1]);
    i -= 1;
  }
  while (j > 0) {
    letters.push(second[j - 1]);
    j -= 1;
  }
  return letters.reverse().join('');
}

assert.equal(shortestSupersequence('abac', 'cab'), 'cabac');
assert.equal(shortestSupersequence('abc', 'ab'), 'abc');
assert.equal(shortestSupersequence('', 'xy'), 'xy');
assert.equal(shortestSupersequence('ab', 'cd'), 'cdab'); // additional test: nothing shared
console.log('Solution 45: all tests passed');
```

**Approach:** The shortest string contains every letter of both words, with the shared subsequence written once, so its length is `n + m - shared`. After filling the shared-length table, walk back from the corner. A matching pair of letters is emitted once and the walk goes diagonally; otherwise emit the letter on the side of the larger neighbour (up on a tie) and step that way. Leftover letters are copied, and since the walk goes backwards the result is reversed.

**Dry run (call shortestSupersequence('abac', 'cab'), the walk):**

| (i, j) | letters compared | move | pushed |
|---|---|---|---|
| (4, 3) | `c` vs `b`, up 2 >= left 1 | up | c |
| (3, 3) | `a` vs `b`, up 2 >= left 1 | up | a |
| (2, 3) | `b` vs `b` | diagonal | b |
| (1, 2) | `a` vs `a` | diagonal | a |
| (0, 1) | first is used up | copy rest of second | c |

Pushed `c a b a c`, reversed: `cabac`.

**Time complexity:** O(n × m).

**Space complexity:** O(n × m) for the table.

**Edge cases:** An empty word returns the other; no shared letters returns both words joined by the walk's rule.

**Additional test:** `('ab', 'cd')` returns `'cdab'`.

### Solution 46: Weave Two Strings Into One

```js
const assert = require('node:assert/strict');

function isWeave(first, second, woven) {
  if (first.length + second.length !== woven.length) {
    return false;
  }
  const row = new Array(second.length + 1).fill(false); // row[j]: first i letters of first + j of second
  for (let i = 0; i <= first.length; i += 1) {
    for (let j = 0; j <= second.length; j += 1) {
      if (i === 0 && j === 0) {
        row[0] = true;
        continue;
      }
      const letter = woven[i + j - 1];
      const fromFirst = i > 0 && row[j] && first[i - 1] === letter; // row[j] is still the cell above
      const fromSecond = j > 0 && row[j - 1] && second[j - 1] === letter; // row[j - 1] is the left cell
      row[j] = fromFirst || fromSecond;
    }
  }
  return row[second.length];
}

assert.equal(isWeave('aab', 'axy', 'aaxaby'), true);
assert.equal(isWeave('aab', 'axy', 'abaaxy'), false);
assert.equal(isWeave('', '', ''), true);
assert.equal(isWeave('ab', 'ab', 'abab'), true); // additional test
assert.equal(isWeave('a', 'b', 'abc'), false); // lengths do not add up
console.log('Solution 46: all tests passed');
```

**Approach:** The last letter used, `woven[i + j - 1]`, came from one of the two words. If it came from `first`, the shorter weave `(i - 1, j)` must be valid and `first[i - 1]` must equal the letter; symmetrically for `second` with `(i, j - 1)`. A full table is rows by columns; since a row reads only the row above and the cell on its left, one array is enough. For `i = 0` the "above" values are all `false`, as the array starts.

**Dry run (call isWeave('aab', 'axy', 'aaxaby'), `row[0..3]` after each `i`):**

| i | row |
|---|---|
| 0 | true, true, false, false |
| 1 | true, true, true, false |
| 2 | true, false, true, false |
| 3 | false, false, true, true |

`row[3]` is `true`, so the answer is `true`.

**Time complexity:** O(n × m) with `n`, `m` the lengths of `first` and `second`.

**Space complexity:** O(m) auxiliary.

**Edge cases:** Length mismatch returns `false` early; three empty strings return `true`.

**Additional test:** `isWeave('ab', 'ab', 'abab')` is `true`.

### Solution 47: Match a Pattern With Wildcards

```js
const assert = require('node:assert/strict');

function matchesWildcard(pattern, text) {
  const n = pattern.length;
  const m = text.length;
  const table = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(false));
  table[0][0] = true; // empty pattern matches empty text
  for (let i = 1; i <= n; i += 1) {
    if (pattern[i - 1] === '*') {
      table[i][0] = table[i - 1][0]; // a star can match the empty text
    }
    for (let j = 1; j <= m; j += 1) {
      if (pattern[i - 1] === '*') {
        table[i][j] = table[i - 1][j] || table[i][j - 1]; // match nothing, or one more letter
      } else if (pattern[i - 1] === '?' || pattern[i - 1] === text[j - 1]) {
        table[i][j] = table[i - 1][j - 1];
      }
    }
  }
  return table[n][m];
}

assert.equal(matchesWildcard('a*d?b', 'acdxb'), true);
assert.equal(matchesWildcard('?a', 'cb'), false);
assert.equal(matchesWildcard('', ''), true);
assert.equal(matchesWildcard('*a*', 'xay'), true); // additional test
assert.equal(matchesWildcard('a', ''), false);
console.log('Solution 47: all tests passed');
```

**Approach:** `table[i][j]` says whether the first `i` pattern characters match the first `j` text letters. A `?` or equal letter consumes one text letter and needs the diagonal cell. A `*` has two choices: match nothing (the cell above, `i - 1`) or swallow one more letter and stay on the star (the cell on the left, `j - 1`). Column 0 is true only while the pattern is made of stars.

**Dry run (call matchesWildcard('a*d?b', 'acdxb'), `T` = true, columns j = 0 to 5):**

| i (pattern char) | table[i][0..5] |
|---|---|
| 0 (none) | T . . . . . |
| 1 (a) | . T . . . . |
| 2 (*) | . T T T T T |
| 3 (d) | . . . T . . |
| 4 (?) | . . . . T . |
| 5 (b) | . . . . . T |

The corner cell is `T`, so the pattern matches.

**Time complexity:** O(n × m) with `n` the pattern and `m` the text length.

**Space complexity:** O(n × m).

**Edge cases:** Empty pattern matches only empty text; a pattern of stars matches anything.

**Additional test:** `('*a*', 'xay')` is `true`.

### Solution 48: Minimum Difference Between Two Piles

```js
const assert = require('node:assert/strict');

function minPileDifference(stones) {
  let total = 0;
  for (const stone of stones) {
    total += stone;
  }
  const half = Math.floor(total / 2);
  const reachable = new Array(half + 1).fill(false);
  reachable[0] = true;
  for (const stone of stones) {
    for (let sum = half; sum >= stone; sum -= 1) {
      reachable[sum] = reachable[sum] || reachable[sum - stone];
    }
  }
  let bestSum = 0;
  for (let sum = half; sum >= 0; sum -= 1) {
    if (reachable[sum]) {
      bestSum = sum;
      break;
    }
  }
  return total - 2 * bestSum;
}

assert.equal(minPileDifference([2, 7, 4, 1, 8, 1]), 1);
assert.equal(minPileDifference([31, 26, 33, 21, 40]), 5);
assert.equal(minPileDifference([]), 0);
assert.equal(minPileDifference([1, 2, 3]), 0); // additional test: 3 against 1 + 2
console.log('Solution 48: all tests passed');
```

**Approach:** If one pile weighs `s`, the other weighs `total - s`, so the difference is `total - 2 * s`. Smaller difference means larger `s`, and `s` never needs to exceed half the total (the other pile would be that size). So fill the 0/1 reachable-sums table up to `half`, then scan down from `half` for the first reachable sum.

**Dry run (call minPileDifference([2, 7, 4, 1, 8, 1]), total 23, half 11):**

| after stone | reachable sums up to 11 |
|---|---|
| start | 0 |
| 2 | 0, 2 |
| 7 | 0, 2, 7, 9 |
| 4 | 0, 2, 4, 6, 7, 9, 11 |
| 1 | every sum from 0 to 11 |

`bestSum = 11`, so the difference is `23 - 22 = 1`.

**Time complexity:** O(n × S) with `n` stones and `S` the total weight.

**Space complexity:** O(S).

**Edge cases:** No stones gives 0; one stone gives its own weight (`half` is below it, so `bestSum` stays 0).

**Additional test:** `[1, 2, 3]` gives `0`.

### Solution 49: Budgeted Message Set

```js
const assert = require('node:assert/strict');

function maxMessages(messages, maxZeros, maxOnes) {
  const table = Array.from({ length: maxZeros + 1 }, () => new Array(maxOnes + 1).fill(0));
  for (const message of messages) {
    let zeros = 0;
    let ones = 0;
    for (const character of message) {
      if (character === '0') {
        zeros += 1;
      } else {
        ones += 1;
      }
    }
    for (let z = maxZeros; z >= zeros; z -= 1) { // both budgets downwards: each message once
      for (let o = maxOnes; o >= ones; o -= 1) {
        table[z][o] = Math.max(table[z][o], table[z - zeros][o - ones] + 1);
      }
    }
  }
  return table[maxZeros][maxOnes];
}

assert.equal(maxMessages(['10', '0001', '111001', '1', '0'], 5, 3), 4);
assert.equal(maxMessages(['10', '0', '1'], 1, 1), 2);
assert.equal(maxMessages([], 3, 3), 0);
assert.equal(maxMessages(['0', '1'], 0, 1), 1); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** This is 0/1 knapsack with two capacities. A message is an item that costs `zeros` of the first budget and `ones` of the second, and is worth 1. `table[z][o]` is the most messages within those budgets. Taking a message reads the cell with the budgets reduced by its cost, so the update must read cells not yet changed for this message: both loops go from the largest budget down.

**Dry run (call maxMessages(['10', '0', '1'], 1, 1), cells `[0][0]`, `[0][1]`, `[1][0]`, `[1][1]`):**

| after message | table cells |
|---|---|
| start | 0, 0, 0, 0 |
| '10' (1 zero, 1 one) | 0, 0, 0, 1 |
| '0' (1 zero) | 0, 0, 1, 1 |
| '1' (1 one) | 0, 1, 1, 2 |

The answer is `table[1][1] = 2`.

**Time complexity:** O(L × (z × o + total characters)) with `L` messages and budgets `z`, `o`; the count loop is small.

**Space complexity:** O(z × o).

**Edge cases:** No messages gives 0; a message costing more than a budget never updates anything.

**Additional test:** `(['0', '1'], 0, 1)` gives `1`.

### Solution 50: Mountain Subsequence

```js
const assert = require('node:assert/strict');

function longestMountain(numbers) {
  const count = numbers.length;
  const rising = new Array(count).fill(1);
  const falling = new Array(count).fill(1);
  for (let index = 0; index < count; index += 1) {
    for (let before = 0; before < index; before += 1) {
      if (numbers[before] < numbers[index]) {
        rising[index] = Math.max(rising[index], rising[before] + 1);
      }
    }
  }
  for (let index = count - 1; index >= 0; index -= 1) {
    for (let after = count - 1; after > index; after -= 1) {
      if (numbers[after] < numbers[index]) {
        falling[index] = Math.max(falling[index], falling[after] + 1);
      }
    }
  }
  let best = 0;
  for (let index = 0; index < count; index += 1) {
    best = Math.max(best, rising[index] + falling[index] - 1); // the peak is counted twice
  }
  return best;
}

assert.equal(longestMountain([1, 11, 2, 10, 4, 5, 2, 1]), 6);
assert.equal(longestMountain([5, 4, 3]), 3);
assert.equal(longestMountain([]), 0);
assert.equal(longestMountain([1, 2, 3, 2, 1]), 5); // additional test
console.log('Solution 50: all tests passed');
```

**Approach:** Choose each index as the peak. The best mountain with that peak is the longest rising subsequence ending there plus the longest falling subsequence starting there, minus 1 because the peak is in both. The two tables are the rising-subsequence table from the left and its mirror image from the right (so the fill order is reversed). The answer is the best peak.

**Dry run (call longestMountain([1, 11, 2, 10, 4, 5, 2, 1])):**

| index | number | rising | falling | rising + falling - 1 |
|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 |
| 1 | 11 | 2 | 5 | 6 |
| 2 | 2 | 2 | 2 | 3 |
| 3 | 10 | 3 | 4 | 6 |
| 5 | 5 | 4 | 3 | 6 |
| 7 | 1 | 1 | 1 | 1 |

The largest is 6.

**Time complexity:** O(n²).

**Space complexity:** O(n) for the two tables.

**Edge cases:** Empty input returns 0; a purely rising or falling list returns its rising/falling length.

**Additional test:** `[1, 2, 3, 2, 1]` gives `5`.
