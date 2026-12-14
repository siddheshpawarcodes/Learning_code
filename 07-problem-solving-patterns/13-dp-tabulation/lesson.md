# Dynamic Programming: Tabulation (Bottom-Up)

> **Phase 7 · Topic 13 of 16 · Level 4 · Estimated time: 12 hours**
> **Prerequisites:** [Dynamic Programming: Memoization (Top-Down)](../../07-problem-solving-patterns/12-dp-memoization/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

When a cashier counts out your change, a spreadsheet adds up a column, or a navigation app finds the cheapest route across a city grid, the answer to a big question is built from answers to smaller questions that were already worked out. Dynamic programming (DP) is the name for solving a problem by answering its smaller versions once and reusing them. The previous topic did it **top-down**: start with the big question, recurse, and remember answers in a cache. This topic does it **bottom-up**: answer the tiniest questions first, write each answer in a **table**, and climb until the big question's cell is filled. No recursion, no call stack, just loops.

Tabulation shows up in:

- **Money and budgets:** the fewest coins for a total, the number of ways to pay, the best items for a budget (knapsack).
- **Text:** the longest shared stretch of two texts, how many substrings are palindromes, whether a pattern with wildcards matches.
- **Grids:** the cheapest or most rewarding route through a map, the largest square of free cells.
- **Sequences and finance:** the longest rising run of values, the best profit from buying and selling with rules.
- **DSA interviews:** most "optimise this exponential recursion" questions end with "fill a table".

Why prefer a table over a cache? Loops cannot overflow the call stack, the order of work is visible, you can often throw away old rows to save memory (space optimisation), and the finished table can be read backwards to rebuild the actual answer, not just its size.

## B. Prerequisites

- The idea of overlapping subproblems, a recurrence, and caching answers: [Dynamic Programming: Memoization (Top-Down)](../../07-problem-solving-patterns/12-dp-memoization/lesson.md).
- Loops and nested loops, including loops that count down: [Loops](../../01-javascript-fundamentals/07-loops/lesson.md) and [Nested Loops](../../01-javascript-fundamentals/08-nested-loops/lesson.md).
- Arrays, `new Array(size).fill(value)`, and building a table with `Array.from`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Matrices and Two-Dimensional Arrays](../../03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md).
- Why every row of a 2D table must be its own array: [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Why a greedy choice can fail: [Greedy Algorithms](../../07-problem-solving-patterns/09-greedy-algorithms/lesson.md).
- Writing a dry-run table by hand: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).
- Counting time and space: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).

## C. Explanation from zero

### C.1 A table of small answers

Imagine a staircase of numbered steps with a notice board on each step. Standing on step 0 you write "answer for 0". On step 1 you read board 0 and write the answer for 1. On step 2 you read boards 0 and 1, and so on. When you reach the top step, the answer you need is on the last board, and every board you needed was already written because you only ever read boards **below** you.

That is tabulation. A **table** is an array (1D) or an array of arrays (2D) in which cell `i` (or cell `[row][col]`) holds the answer to one small version of the problem. A small version is called a **state**. The rule that builds one cell from earlier cells is the **recurrence**. The cells you must write before you can read anything are the **base cases**.

### C.2 The five decisions

Every tabulation solution is the same five decisions. Write them down before any code.

```text
1. State       What does table[i] (or table[i][j]) mean?  Say it in one sentence.
2. Recurrence  How is a cell built from cells that are already filled?
3. Base cases  Which cells are known without any recurrence (and what do "impossible" cells hold)?
4. Order       Which loops fill the cells so every read cell is already written?
5. Answer      Which cell (or which best-of-the-table) is the answer?
```

If you already solved the problem with memoization, you have decisions 1 to 3 and 5 for free: the memoized function's parameters are the table's indexes, its recursive calls are the recurrence's reads, its `if (n === 0) return ...` lines are the base cases. Only decision 4, the order, is new.

### C.3 From top-down to bottom-up

Take "the fewest coins that make `amount`". The memoized version asks `fewest(amount)` and recurses into `fewest(amount - coin)` for each coin. Every call reads a **smaller** amount. So if we fill amounts `0, 1, 2, ...` in increasing order, then when we reach `total`, every `total - coin` is already in the table.

| | Top-down (memoization) | Bottom-up (tabulation) |
|---|---|---|
| Direction | big question first, recursion discovers the small ones | small questions first, loops climb |
| Work | only the states the recursion actually reaches | every state in the table, needed or not |
| Memory | cache plus call stack | table only |
| Order | decided by the recursion | decided by you (decision 4) |
| Space saving | hard | easy when a row needs only the previous row |
| Rebuild the choice | extra bookkeeping | read the table backwards |

Neither is "better". Memoization is quicker to write when the recurrence is clear and many states are unreachable. Tabulation is the tool when you want loops, a small memory footprint, or the actual solution.

### C.4 Choosing the fill order

The order is the only creative decision, and it comes from the **direction of the reads**.

- **A cell reads only smaller indexes** (`best[total - coin]`): loop upward `0 → n`.
- **A cell reads the cell above and the cell to the left** (grids, text-against-text tables): loop rows top to bottom and, inside, columns left to right. Reads then always hit finished cells.
- **A cell reads cells at a smaller *distance* apart** (`isPalindrome[start][end]` reads `[start + 1][end - 1]`, which is a shorter substring): loop by **length**, `1, 2, 3, ...`. Row-by-row order would read cells that are not filled yet (Mistake 3).
- **A cell reads cells below and to the right** (a task that is easier to describe from the end, such as the health you need on entering a dungeon cell): loop backwards.

Check the order with one test: *pick any cell, list the cells its recurrence reads, and make sure each one comes earlier in the loops.*

### C.5 Base cases and "impossible"

Cell 0 of a "make the total" table is the **empty** answer: 0 coins make 0, 1 way makes 0 (the empty choice), 0 items weigh 0. Base cases that are a whole row or column (the first row and column of a grid, or "empty text" rows) are filled before, or inside, the loops.

When a state may have **no** answer ("cannot make 3 from coins of 2"), store a value that loses every comparison: `Infinity` for a minimum, `-Infinity` or `0` for a maximum, `false` for a yes/no table. `Infinity + 1` is still `Infinity`, so impossible states stay impossible without special cases. After the loops, turn `Infinity` into whatever the problem asks for, often `-1` or `null`. If you instead start a minimum table at `0`, every state looks reachable for free (Mistake 2).

### C.6 Space optimisation: rolling arrays

If row `i` of a 2D table reads only row `i - 1`, then rows older than that are never read again. Keep **one** row (or two) and overwrite it. A 2D table of `n × m` cells becomes `m` cells. This is a **rolling array**.

Overwriting in place needs care about **which values you read**:

- **Grids and text tables** (read the cell above and the cell to the left): one row works. When you update `row[col]`, it still holds the value from the row above (the "above" value), and `row[col - 1]` has just been updated (the "left" value).
- **0/1 knapsack** (each item may be used once): row `item` reads row `item - 1` at smaller capacities. Loop capacity **downwards** so the smaller capacities still hold the previous item's values.
- **Unbounded knapsack** (each item may be reused): the row may read **itself** at smaller capacities. Loop capacity **upwards**.

The price of rolling is that you lose the table, so you cannot read it backwards to rebuild the choices. Keep the full table when you need the actual solution, and roll when you need only the number.

### C.7 Rebuilding the answer from the table

A table that stores a minimum or maximum says *how good* the best answer is. To say *what* it is, walk the table backwards from the answer cell. Two ways:

1. **Store the choice.** Next to `best[total]`, keep `lastCoin[total]`, the coin that produced the best value. Rebuild: take `lastCoin[amount]`, subtract it, look at `lastCoin` of what is left, repeat until 0.
2. **Re-derive the choice.** Walk back and ask "which neighbour could have produced this value?" For a grid, the cheaper of the cell above and the cell to the left. For a 2D text table, compare the diagonal, above and left cells.

### C.8 The families you will meet

| Family | State | Typical recurrence | Order |
|---|---|---|---|
| Counting by total | `ways[t]` | add `ways[t - step]` for every step | upward |
| Unbounded choice | `best[t]` | best over coins of `best[t - coin] + 1` | upward |
| 0/1 knapsack | `best[room]` (after each item) | `max(skip, take)` | capacity downward |
| Sequence ending here | `end[i]` | best over earlier `j` with a rule on `items[j]`, `items[i]` | `i` upward |
| Grid | `cost[row][col]` | best of above and left, plus this cell | rows, then columns |
| Two texts | `table[i][j]` over prefixes | compare `a[i - 1]` and `b[j - 1]`, read diagonal, above, left | rows, then columns |
| Substring ranges | `table[start][end]` | depends on a shorter range inside | by length |
| State machine | one cell per state per day | each state reads yesterday's states | day by day |

## D. Syntax and rules

Tabulation uses no new JavaScript. These are the building blocks.

```js
const oneD = new Array(amount + 1).fill(0);                       // slots 0..amount
const twoD = Array.from({ length: rows + 1 }, () => new Array(cols + 1).fill(0));
```

Piece by piece: the `+ 1` gives indexes `0` to `amount`, because index 0 is a real state (the empty one). `Array.from({ length: rows + 1 }, () => ...)` calls the arrow function once per row, so each row is a **new** array. `new Array(rows).fill(new Array(cols).fill(0))` would put the *same* row everywhere (Mistake 5).

### Template 1: a 1D table that reads smaller indexes

```js
const table = new Array(n + 1).fill(startingValue);
table[0] = baseCase;
for (let index = 1; index <= n; index += 1) {
  // table[index] = best of table[index - something], for each allowed something
}
return table[n];
```

### Template 2: a 2D table over two sequences

```js
const table = Array.from({ length: a.length + 1 }, () => new Array(b.length + 1).fill(0));
for (let i = 1; i <= a.length; i += 1) {
  for (let j = 1; j <= b.length; j += 1) {
    // compare a[i - 1] with b[j - 1]; read table[i - 1][j - 1], table[i - 1][j], table[i][j - 1]
  }
}
```

Row 0 and column 0 stand for the **empty prefix**. That is why the table has one more row and column than the texts have characters, and why we compare `a[i - 1]`, not `a[i]`.

### Template 3: rolling to one row

```js
const row = new Array(cols).fill(0);
for (let i = 0; i < rows; i += 1) {
  for (let j = 0; j < cols; j += 1) {
    // row[j] is still the value from row i - 1; row[j - 1] is already row i
    row[j] = combine(row[j], j > 0 ? row[j - 1] : undefined);
  }
}
```

### Rules, with reasons

1. **Write the five decisions first.** Code written without them fills cells in the wrong order.
2. **Name tables by meaning** (`fewestCoins`, `ways`, `isPalindrome`), and write the meaning of an index in a comment.
3. **Size the table `n + 1`** whenever index 0 means "nothing yet".
4. **Initialise to the neutral value of the comparison:** `Infinity` for min, `0` for max or counting, `false` for yes/no.
5. **Every read cell must be filled earlier.** Check one cell by hand.
6. **Counting tables:** the loop that goes over *choices* (coins, items) decides whether order matters. Choices outside, totals inside: each combination counted once. Totals outside, choices inside: each ordering counted (Mistake 6).
7. **Roll only after the full table works.** First get a correct 2D answer, then check which rows are read, then shrink.
8. **State complexity as cells × work per cell.** Time = (number of cells) × (work to compute one). Space = the table (or the rolled row).

## E. Code examples

### Example 1: The fewest coins for a total (1D table and rebuild)

**The problem in words.** You have an unlimited supply of coins of the given values. Find the fewest coins that add up to exactly `amount`, and say which coins they are. Return `null` if it cannot be done.

**The plan.**

```text
State:      fewest[t] = fewest coins that make t;  lastCoin[t] = the coin that achieved it
Base:       fewest[0] = 0, every other cell Infinity
Recurrence: fewest[t] = min over coins c <= t of fewest[t - c] + 1
Order:      t from 1 up to amount
Answer:     fewest[amount]; rebuild by following lastCoin
```

**The code and its verified output.**

```js
function fewestCoins(coins, amount) {
  const fewest = new Array(amount + 1).fill(Infinity);
  const lastCoin = new Array(amount + 1).fill(0);
  fewest[0] = 0;
  for (let total = 1; total <= amount; total += 1) {
    for (const coin of coins) {
      if (coin <= total && fewest[total - coin] + 1 < fewest[total]) {
        fewest[total] = fewest[total - coin] + 1;
        lastCoin[total] = coin;
      }
    }
  }
  if (fewest[amount] === Infinity) {
    return null;
  }
  const used = [];
  let left = amount;
  while (left > 0) {
    used.push(lastCoin[left]);
    left -= lastCoin[left];
  }
  return { count: fewest[amount], used, table: fewest };
}

const answer = fewestCoins([1, 5, 6], 11);
console.log(answer.count, answer.used.join(' '));
console.log(answer.table.join(' '));
console.log(fewestCoins([2], 3));
console.log(fewestCoins([1, 5, 6], 0).count);
```

```output
2 5 6
0 1 2 3 4 1 1 2 3 4 2 2
null
0
```

**Line by line.**

1. `fewest` has `amount + 1` cells, all `Infinity` ("not reachable yet"), and `lastCoin` remembers the choice.
2. `fewest[0] = 0` is the base case: no coins make 0.
3. The outer loop fills totals upward, so `fewest[total - coin]` is always finished.
4. The condition skips coins that are too big and updates only when the new count is strictly better, saving the coin.
5. `Infinity` at the end means impossible, so we return `null`.
6. The `while` loop walks the table backwards: take the saved coin, subtract it, repeat until nothing is left.
7. Calls: a normal total (greedy would pick `6 + 1 + 1 + 1 + 1 + 1`, five coins, but the table finds `5 + 6`), an impossible total, and amount 0.

Time is O(amount × number of coins); space is O(amount) for the two tables.

### Example 2: 0/1 knapsack (a 2D table, then one row)

**The problem in words.** A thief can carry total weight `capacity`. Each item has a weight and a value, and can be taken **at most once**. Find the largest total value.

**The plan.**

```text
State:      table[item][room] = best value using the first `item` items with weight room `room`
Base:       row 0 (no items) is all 0
Recurrence: table[item][room] = max( skip: table[item-1][room],
                                      take: table[item-1][room - weight] + value  (if it fits) )
Order:      items upward, rooms upward (row `item` reads only row `item - 1`)
Answer:     table[items][capacity]
Rolling:    one row; loop rooms DOWNWARD so smaller rooms still hold the previous item's values
```

**The code and its verified output.**

```js
function bestLootTable(weights, values, capacity) {
  const rows = weights.length + 1;
  const table = Array.from({ length: rows }, () => new Array(capacity + 1).fill(0));
  for (let item = 1; item < rows; item += 1) {
    for (let room = 0; room <= capacity; room += 1) {
      table[item][room] = table[item - 1][room];
      if (weights[item - 1] <= room) {
        const take = table[item - 1][room - weights[item - 1]] + values[item - 1];
        table[item][room] = Math.max(table[item][room], take);
      }
    }
  }
  return table[rows - 1][capacity];
}

function bestLootRolling(weights, values, capacity) {
  const best = new Array(capacity + 1).fill(0);
  for (let item = 0; item < weights.length; item += 1) {
    for (let room = capacity; room >= weights[item]; room -= 1) {
      best[room] = Math.max(best[room], best[room - weights[item]] + values[item]);
    }
  }
  return best[capacity];
}

console.log(bestLootTable([1, 3, 4, 5], [1, 4, 5, 7], 7));
console.log(bestLootRolling([1, 3, 4, 5], [1, 4, 5, 7], 7));
console.log(bestLootRolling([6], [10], 5));
```

```output
9
9
0
```

**Line by line.**

1. The table has one row per item plus the empty row 0, and one column per capacity from 0 to `capacity`.
2. For each cell, first copy "skip the item" from the row above.
3. If the item fits (`weights[item - 1] <= room`), "take" reads the row above at the leftover room and adds the value. We keep the larger of skip and take.
4. The answer is the bottom-right cell. Time O(items × capacity), space O(items × capacity).
5. The rolling version keeps one row. `room` runs from `capacity` **down** to the item's weight (smaller rooms cannot fit it). Cell `best[room - weight]` is not yet updated for this item, so it still means "without this item".
6. Space is now O(capacity). The best value is 9 (weights 3 and 4, values 4 and 5). A single item of weight 6 does not fit capacity 5, so the answer is 0.

### Example 3: The cheapest route down and right (a 2D grid table)

**The problem in words.** Each cell of a grid has a toll. You start at the top-left, may only move **right or down**, and want the smallest total toll to reach every cell (the bottom-right is the answer).

**The plan.**

```text
State:      cost[row][col] = cheapest toll of any route that ends at (row, col)
Base:       cost[0][0] = grid[0][0]; first row only comes from the left, first column only from above
Recurrence: cost[row][col] = grid[row][col] + min(cost[row-1][col], cost[row][col-1])
Order:      rows top to bottom, columns left to right
Answer:     cost[last][last]
```

**The code and its verified output.**

```js
function cheapestRoute(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const cost = Array.from({ length: rows }, () => new Array(cols).fill(0));
  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (row === 0 && col === 0) {
        cost[row][col] = grid[row][col];
      } else if (row === 0) {
        cost[row][col] = cost[row][col - 1] + grid[row][col];
      } else if (col === 0) {
        cost[row][col] = cost[row - 1][col] + grid[row][col];
      } else {
        cost[row][col] = Math.min(cost[row - 1][col], cost[row][col - 1]) + grid[row][col];
      }
    }
  }
  return cost;
}

const cost = cheapestRoute([[1, 3, 1], [1, 5, 1], [4, 2, 1]]);
cost.forEach((line) => console.log(line.join(' ')));
console.log(cost[2][2]);
```

```output
1 4 5
2 7 6
6 8 7
7
```

**Line by line.**

1. The table has the same shape as the grid because here no "empty" row is needed: the start cell is the base.
2. The four branches handle the start, the first row, the first column and every other cell. The first row and column have only one neighbour, so reading `row - 1` or `col - 1` there would fall off the table.
3. In the general branch the cheaper of "arrived from above" and "arrived from the left" is added to this cell's own toll.
4. The answer `7` is the route 1 → 3 → 1 → 1 → 1. Time O(rows × cols); space O(rows × cols), or O(cols) when only the number is needed (Template 3).

### Example 4: Counting palindromic substrings (fill order by length)

**The problem in words.** A palindrome reads the same backwards. Count how many **substrings** (contiguous parts, counted by position) of a text are palindromes.

**The plan.**

```text
State:      isPalindrome[start][end] = is text[start..end] a palindrome?
Recurrence: true when text[start] === text[end] AND (length <= 2 OR isPalindrome[start+1][end-1])
Order:      by LENGTH 1, 2, 3, ... because the inner range is shorter
Answer:     the number of true cells
```

**The code and its verified output.**

```js
function countPalindromicSubstrings(text) {
  const size = text.length;
  const isPalindrome = Array.from({ length: size }, () => new Array(size).fill(false));
  let count = 0;
  for (let length = 1; length <= size; length += 1) {
    for (let start = 0; start + length <= size; start += 1) {
      const end = start + length - 1;
      const innerOk = length <= 2 || isPalindrome[start + 1][end - 1];
      if (text[start] === text[end] && innerOk) {
        isPalindrome[start][end] = true;
        count += 1;
      }
    }
  }
  return count;
}

console.log(countPalindromicSubstrings('abba'));
console.log(countPalindromicSubstrings('abc'));
console.log(countPalindromicSubstrings(''));
```

```output
6
3
0
```

**Line by line.**

1. The table is `size × size`; only cells with `start <= end` are ever used.
2. The outer loop is the **length**. Everything of length `L` reads cells of length `L - 2`, which are finished.
3. `end = start + length - 1` is the fence-post rule: a range of 3 starting at 0 ends at index 2.
4. `length <= 2 ||` covers the base cases: one letter is a palindrome, and two letters are one when they match, so no inner range is read.
5. Otherwise the ends must match and the inside must already be a palindrome.
6. For `abba`: `a`, `b`, `b`, `a`, `bb` and `abba` give 6. Time O(n²), space O(n²).

## F. Manual dry runs

### Dry run 1: Fewest coins, coins `[1, 5, 6]`, filling totals 5 to 11

Each cell is the best over the three coins. `best[t - coin]` was filled earlier.

| total | candidates `fewest[total - coin] + 1` (coin 1, 5, 6) | fewest | lastCoin |
|---|---|---|---|
| 5 | 4 + 1 = 5, 0 + 1 = 1 | 1 | 5 |
| 6 | 1 + 1 = 2, 1 + 1 = 2, 0 + 1 = 1 | 1 | 6 |
| 7 | 1 + 1 = 2, 2 + 1 = 3, 1 + 1 = 2 | 2 | 1 |
| 8 | 2 + 1 = 3, 3 + 1 = 4, 2 + 1 = 3 | 3 | 1 |
| 10 | 4 + 1 = 5, 1 + 1 = 2, 4 + 1 = 5 | 2 | 5 |
| 11 | 2 + 1 = 3, 1 + 1 = 2, 1 + 1 = 2 | 2 | 5 |

Rebuild from 11: `lastCoin[11] = 5`, left 6; `lastCoin[6] = 6`, left 0. The coins are `5, 6`.

### Dry run 2: Rolling knapsack, weights `[1, 3, 4, 5]`, values `[1, 4, 5, 7]`, capacity 7

The row shows `best[0..7]` after each item (rooms from 7 down to the weight).

| After item (weight, value) | best[0] ... best[7] | Cells that changed |
|---|---|---|
| start | 0 0 0 0 0 0 0 0 | none |
| (1, 1) | 0 1 1 1 1 1 1 1 | rooms 1 to 7 |
| (3, 4) | 0 1 1 4 5 5 5 5 | `best[7] = best[4] + 4 = 5`, down to `best[3] = best[0] + 4 = 4` |
| (4, 5) | 0 1 1 4 5 6 6 9 | `best[7] = best[3] + 5 = 9` |
| (5, 7) | 0 1 1 4 5 7 8 9 | `best[7]` stays 9 because `best[2] + 7 = 8` |

The answer is `best[7] = 9`.

### Dry run 3: Palindromes in `abba`, by length

| length | substrings checked | true cells | running count |
|---|---|---|---|
| 1 | a, b, b, a | all four | 4 |
| 2 | ab, bb, ba | only `bb` | 5 |
| 3 | abb, bba | none (ends differ) | 5 |
| 4 | abba | ends match and inner `bb` is true | 6 |

## G. Common mistakes

### Mistake 1: A table one cell too short

**What you see:** `undefined` or `NaN` where the answer should be.

```js
function brokenTable(amount) {
  const table = new Array(amount).fill(0); // should be amount + 1
  return table[amount];
}
console.log(brokenTable(5));
```

```output
undefined
```

**Why:** indexes `0` to `amount` need `amount + 1` slots. **Fix:** size the table `n + 1` whenever index 0 is a real state.

### Mistake 2: Starting a minimum table at 0

**What you see:** an impossible total reports 0 coins.

```js
function brokenFewest(coins, amount) {
  const fewest = new Array(amount + 1).fill(0); // should be Infinity, except fewest[0]
  for (let total = 1; total <= amount; total += 1) {
    for (const coin of coins) {
      if (coin <= total && fewest[total - coin] + 1 < fewest[total]) {
        fewest[total] = fewest[total - coin] + 1;
      }
    }
  }
  return fewest[amount];
}
console.log(brokenFewest([2], 3));
```

```output
0
```

**Why:** nothing is ever less than 0, so no cell updates. **Fix:** fill with `Infinity`, set only the base case to 0, and map `Infinity` to `-1` or `null` at the end.

### Mistake 3: Reading a cell that is not filled yet

**What you see:** a count that is too small, with no error message.

```js
function brokenCount(text) {
  const size = text.length;
  const isPalindrome = Array.from({ length: size }, () => new Array(size).fill(false));
  let count = 0;
  for (let start = 0; start < size; start += 1) { // row order: wrong for this recurrence
    for (let end = start; end < size; end += 1) {
      const innerOk = end - start < 2 || isPalindrome[start + 1][end - 1];
      if (text[start] === text[end] && innerOk) {
        isPalindrome[start][end] = true;
        count += 1;
      }
    }
  }
  return count;
}
console.log(brokenCount('abba'));
```

```output
5
```

**Why:** when `start` is 0 the inner row `start + 1` has not been visited, so `abba` reads an unfilled `false` for `bb`. **Fix:** loop by length, or loop `start` from the last index down to 0.

### Mistake 4: Rolling a 0/1 knapsack upwards

**What you see:** an item is used more than once.

```js
function brokenLoot(weights, values, capacity) {
  const best = new Array(capacity + 1).fill(0);
  for (let item = 0; item < weights.length; item += 1) {
    for (let room = weights[item]; room <= capacity; room += 1) { // should go downwards
      best[room] = Math.max(best[room], best[room - weights[item]] + values[item]);
    }
  }
  return best[capacity];
}
console.log(brokenLoot([3], [4], 6));
```

```output
8
```

**Why:** going upwards, `best[3]` is updated first, and `best[6]` then reads the new `best[3]`: the single item is taken twice. That loop order is exactly right for the unbounded version. **Fix:** loop `room` downwards for 0/1.

### Mistake 5: Sharing one row in a 2D table

**What you see:** changing one cell changes a whole column.

```js
const shared = new Array(2).fill(new Array(2).fill(0));
shared[0][0] = 1;
console.log(JSON.stringify(shared));
```

```output
[[1,0],[1,0]]
```

**Why:** `fill` puts the same inner array in every slot. **Fix:** `Array.from({ length: rows }, () => new Array(cols).fill(0))`.

### Mistake 6: The wrong loop nesting when counting

**What you see:** "ways to make 4 from 1, 2, 3" comes out as 7 when you expected 4 combinations.

```js
function waysCoinsOuter(coins, amount) {
  const ways = new Array(amount + 1).fill(0);
  ways[0] = 1;
  for (const coin of coins) {
    for (let total = coin; total <= amount; total += 1) {
      ways[total] += ways[total - coin];
    }
  }
  return ways[amount];
}

function waysTotalsOuter(coins, amount) {
  const ways = new Array(amount + 1).fill(0);
  ways[0] = 1;
  for (let total = 1; total <= amount; total += 1) {
    for (const coin of coins) {
      if (coin <= total) {
        ways[total] += ways[total - coin];
      }
    }
  }
  return ways[amount];
}

console.log(waysCoinsOuter([1, 2, 3], 4), waysTotalsOuter([1, 2, 3], 4));
```

```output
4 7
```

**Why:** with coins outside, all uses of coin 1 are decided before coin 2, so each multiset is built in one order only: 4 combinations (1111, 112, 22, 13). With totals outside, `1+2` and `2+1` both count: 7 sequences. **Fix:** decide whether order matters, then nest accordingly.

## H. Guided exercises

### Guided exercise 1: Fill a counting table by hand

Make `ways[0..5]` for "combinations of coins `1` and `2` that make the total", coins outside the loop. What is `ways[5]`?

<details><summary>Check your answer</summary>

Start `1 0 0 0 0 0`. After coin 1 (each `ways[t] += ways[t - 1]`): `1 1 1 1 1 1`. After coin 2: `ways[2] = 1 + 1 = 2`, `ways[3] = 1 + 1 = 2`, `ways[4] = 1 + 2 = 3`, `ways[5] = 1 + 2 = 3`. Table `1 1 2 2 3 3`; answer 3 (11111, 1112, 122).

</details>

### Guided exercise 2: The rising table

Write the table `endingHere` for `[3, 1, 4, 1, 5]`, where `endingHere[i]` is the length of the longest strictly rising subsequence that **ends at index `i`**. What is the answer, and where is it?

<details><summary>Check your answer</summary>

Each starts at 1. Index 1 (value 1): nothing before is smaller, stays 1. Index 2 (4): earlier smaller are 3 and 1 (both 1), so 2. Index 3 (1): 1. Index 4 (5): earlier smaller are 3 (1), 1 (1), 4 (2), 1 (1), so 3. Table `1 1 2 1 3`. The answer is the **largest value anywhere in the table**, 3 (for example 3, 4, 5), not the last cell, because the best subsequence need not end at the last number.

</details>

### Guided exercise 3: Which direction and how many rows?

(a) For a grid table where each cell reads the cell above and the cell to the left, how many rows must a rolling version keep? (b) For unbounded knapsack with a single row, should the capacity loop go up or down?

<details><summary>Check your answer</summary>

(a) One row: before a cell is overwritten it holds the "above" value, and the cell to its left was just overwritten with the "left" value. (b) Up, because a cell must be able to read an already-updated smaller capacity: that is what lets an item be used again. Down would give 0/1 behaviour.

</details>

## I. Practice problems

Open [problems.md](./problems.md). It has two worked examples and 50 problems with solutions, from small 1D tables to grids, knapsack, palindromes, stock-style state tables and rebuilding answers. Suggested pacing: do problems 1-10, then re-read section C.4 and G; problems 11-20 after Guided exercise 3; problems 21-30 using the five decisions on paper first; problems 31-40 trying a full table before rolling; then 41-50.

## J. Mastery checklist

- [ ] I can write the five decisions (state, recurrence, base cases, order, answer) for a new problem before coding.
- [ ] I can turn a memoized recursion into a bottom-up table.
- [ ] I can pick the loop direction by checking which cells a recurrence reads.
- [ ] I can size a table `n + 1` and fill an impossible state with `Infinity` or `false`.
- [ ] I can write 0/1 and unbounded knapsack in one rolling row, with the correct capacity direction.
- [ ] I can fill a 2D table over two sequences or a grid, and shrink it to one row.
- [ ] I can fill a substring table by length and explain why row order fails.
- [ ] I can rebuild the actual coins, subsequence or path from a table.
- [ ] I can state time as cells × work per cell and space for the full and rolled table.

## K. Revision

### Recap

Tabulation solves a DP problem by filling a table from the smallest states upward with loops. You decide what a cell means, how it is built from earlier cells, which cells are known at the start, the order that makes every read cell ready, and where the answer sits. Rolling a table into one or two rows saves space but loses the ability to rebuild the choices, so keep the full table when you need the solution itself.

### Rules to remember

- Define the state in one sentence; write the five decisions first.
- Size the table `n + 1` when index 0 is "nothing yet".
- Minimum tables start at `Infinity`, maximum and counting tables at `0`, yes/no tables at `false`.
- The order of the loops must make every read cell earlier: upward, rows then columns, by length, or backwards.
- 0/1 knapsack rolls downwards; unbounded knapsack rolls upwards.
- Counting with choices outside counts combinations; totals outside counts sequences.
- A rolled table cannot be read backwards; store the choice or keep the full table to rebuild.
- Time = cells × work per cell.

### Self-test

1. In `fewest[total] = min(fewest[total - coin] + 1)`, why must `total` loop upward?

<details><summary>Answer</summary>

Because `total - coin` is smaller than `total`, and it must already be filled when it is read. Looping upward guarantees that.

</details>

2. Why is the palindrome table filled by length rather than row by row?

<details><summary>Answer</summary>

`isPalindrome[start][end]` reads `[start + 1][end - 1]`, a shorter range. Filling by length guarantees all shorter ranges are done; row order reads rows not yet visited.

</details>

3. What does a rolling array lose?

<details><summary>Answer</summary>

The older rows. You can still get the final number, but you cannot walk the table backwards to rebuild which choices produced it.

</details>

4. Why store impossible minimum states as `Infinity` rather than `-1`?

<details><summary>Answer</summary>

`Infinity + 1` is `Infinity` and loses every `<` comparison, so impossible states propagate without special cases. A `-1` would look like the best value and corrupt the minimum.

</details>

5. A grid table has `r` rows and `c` columns and each cell does constant work. What are its time and its space (full and rolled)?

<details><summary>Answer</summary>

Time O(r × c). Space O(r × c) for the full table, O(c) for one rolled row (plus the input grid).

</details>

**Previous:** [Dynamic Programming: Memoization (Top-Down)](../12-dp-memoization/lesson.md) · **Next:** [Intervals and Merging](../14-intervals-and-merging/lesson.md)
