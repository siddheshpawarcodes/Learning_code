# Dynamic Programming: Memoization (Top-Down): 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 4**
> **Prerequisites:** [Depth-First Search (DFS)](../11-depth-first-search/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Spot overlapping subproblems and show the saving by counting calls with and without a cache.
- Write the **state sentence** (`best(...)` is the answer for the part still left) and put every fact it depends on into the cache key.
- Add a cache to a recursion in the order base case, lookup, work, store, return, using a `Map` or an array.
- Turn one recursion into counting (add), optimising (`Math.max` / `Math.min`) or deciding (`||`) by changing how the options combine.
- Solve the classic families top-down: stairs, grids, house robber, coins, decoding, word break, subset sum, knapsack, common subsequences, edit distance, partitions and games.
- State the cost as **number of states x work per state**, and the space as cache plus recursion depth.

## The concept in brief

**Memoization** stores the answer of each subproblem the first time it is computed, so a recursion that repeats the same call (**overlapping subproblems**) does the work once per **state**.

```text
best(state):
    base case?  return its answer
    cached?     return the cached answer
    answer = combine(best(smaller states))      add / max / min / or
    store answer under state; return answer
```

| Question | Answer |
|---|---|
| What is the state? | the facts the remaining answer depends on, such as `n`, `(row, col)`, `(index, amount left)` |
| What is the key? | the number itself, or a string such as `` `${row},${col}` `` |
| What is the time? | states x work per state |
| What is the space? | one cache entry per state, plus the recursion depth |

## Syntax and important rules

No new syntax: functions, `Map`, arrays and recursion.

1. Create the `Map` inside the top-level function, so each call starts with an empty cache.
2. Check `memo.has(key)`, never whether the stored value is truthy: `0`, `false` and `''` are real answers.
3. Join key parts with a separator: `` `${a},${b}` ``, never `a + b`. Never use an array as a key.
4. Store before returning, after the work.
5. Say what each variable in the complexity means, and keep inputs small enough for the recursion depth (about ten thousand frames).
6. Several problems ask for the **number of calls**. Count a call at its very first line, including calls that stop at once and cache hits.

## Worked examples

### Worked Example 1: Move Sequences of Size One or Four

**Restate the task.** A game piece moves 1 or 4 squares per turn. Return how many different sequences of moves cover exactly `total` squares (order matters: `1,4` and `4,1` differ).

**By hand.** Total 4: `1,1,1,1` and `4`, so 2. The last move is 1 or 4, so `ways(n) = ways(n - 1) + ways(n - 4)`.

**State and pseudocode.**

```text
ways(left) = sequences covering the squares still left
    left < 0: 0;  left = 0: 1
    cached? return it
    answer = ways(left - 1) + ways(left - 4); store; return
```

```js
function countMoveSequences(total) {
  const memo = new Map();

  function ways(left) {
    if (left < 0) {
      return 0;
    }
    if (left === 0) {
      return 1;
    }
    if (memo.has(left)) {
      return memo.get(left);
    }
    const answer = ways(left - 1) + ways(left - 4);
    memo.set(left, answer);
    return answer;
  }

  return ways(total);
}

console.log(countMoveSequences(4), countMoveSequences(8), countMoveSequences(0));
```

```output
2 7 1
```

**Why it works.** There are `total` states with two additions each: O(total) time and O(total) space. Without the cache the calls would grow exponentially.

### Worked Example 2: Cheapest Walk Down a Triangle

**Restate the task.** A triangle of numbers has one number in row 0, two in row 1, and so on. Start at the top and step to one of the two numbers just below (same column, or one column to the right). Return the smallest possible total.

**By hand.** For `[[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]` the walk 2, 3, 5, 1 costs 11, and no other walk is cheaper.

**State and pseudocode.** The state is the cell `(row, col)`; the cost of finishing from a cell does not depend on how we arrived.

```text
costFrom(row, col): row past the last row: 0
    cached? return it
    answer = triangle[row][col] + min(costFrom(row + 1, col), costFrom(row + 1, col + 1))
```

```js
function cheapestTrianglePath(triangle) {
  const memo = new Map();

  function costFrom(row, col) {
    if (row === triangle.length) {
      return 0;
    }
    const key = row + ',' + col;
    if (memo.has(key)) {
      return memo.get(key);
    }
    const below = Math.min(costFrom(row + 1, col), costFrom(row + 1, col + 1));
    const answer = triangle[row][col] + below;
    memo.set(key, answer);
    return answer;
  }

  return costFrom(0, 0);
}

console.log(cheapestTrianglePath([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]));
console.log(cheapestTrianglePath([[5]]), cheapestTrianglePath([[1], [2, 3]]));
```

```output
11
5 3
```

**Why it works.** With `n` rows there are about `n x n / 2` cells, each doing one comparison: O(n^2) time and space. This is an optimising recursion (`Math.min`), and the structure is the same as the counting one.

## How to use this file

1. Read the statement and the `Example` block, then write the **state sentence** in a comment.
2. Say the recurrence in words: what are the options, and do they add, take the larger, take the smaller, or combine with `||`?
3. Write the plain recursion first, then add the cache. Count calls before and after when the problem asks.
4. Open hints one at a time. Hint 3 is the idea, never the finished code.
5. Write your code in a separate file, test it, then read the solution and compare the state and the cost.

Difficulty bands: 1 to 20 are **Beginner**, 21 to 30 **Basic**, 31 to 40 **Intermediate**, 41 to 50 **Medium**. Every problem promises valid input in `Constraints`, so no error handling is needed unless stated.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Count the Fibonacci Calls | Beginner | the call tree of plain recursion |
| 2 | Fibonacci With a Notebook | Beginner | the basic cache pattern |
| 3 | Count the Cached Calls | Beginner | counting calls with a cache |
| 4 | Which Values Get Stored | Beginner | when the store happens |
| 5 | Tribonacci With a Notebook | Beginner | three earlier states |
| 6 | Stair Routes of Size One to Three | Beginner | counting with several options |
| 7 | Fix the Forgotten Store | Beginner | the bug of a missing `set` |
| 8 | Fix the Zero That Never Sticks | Beginner | `has` against a truthy check |
| 9 | Weighted Two-Step Sequence | Beginner | a weighted recurrence |
| 10 | Routes Through a Checkpoint | Beginner | two sub-problems multiplied, string keys |
| 11 | Fix the Glued Coordinates | Beginner | key collisions |
| 12 | Routes With Diagonal Steps | Beginner | three moves per cell |
| 13 | Compare Grid Call Counts | Beginner | plain against cached calls on a grid |
| 14 | Pick k From n | Beginner | Pascal's rule with a cache |
| 15 | Cheapest Way Up the Stairs | Beginner | an optimising recursion |
| 16 | Memoize Through a Wrapper | Beginner | a cache wrapped around a function |
| 17 | Collatz Lengths With a Shared Cache | Beginner | a cache that outlives one call |
| 18 | Rob With a Wider Gap | Beginner | take or skip with a jump |
| 19 | Notebook as an Array | Beginner | an array cache and its marker |
| 20 | Fix the Cache Shared Across Settings | Beginner | a cache at the wrong level |
| 21 | Coin Combinations With a Notebook | Basic | state (amount, coin index) |
| 22 | Fewest Coins by Trying Every Coin | Basic | minimum with an impossible case |
| 23 | Decode the Digits | Basic | one or two digits per step |
| 24 | Can the Text Be Cut Into Words | Basic | yes/no with `||`, caching `false` |
| 25 | Total Reachable by Some Subset | Basic | subset sum state (index, left) |
| 26 | Reach the Target With Plus and Minus | Basic | running sum as part of the state |
| 27 | Rob a Circle of Houses | Basic | two linear problems, two caches |
| 28 | Cheapest Grid Walk | Basic | minimum on a grid |
| 29 | Shortest Common Supersequence Length | Basic | two string positions |
| 30 | Split Into Two Equal Halves | Basic | reducing to subset sum |
| 31 | Fewest Edits Between Words | Intermediate | edit distance |
| 32 | Count Number Partitions | Intermediate | state (left, largest part) |
| 33 | Win or Lose a Stone Pile | Intermediate | game states |
| 34 | Pick From Either End Duel | Intermediate | interval state, score difference |
| 35 | Pack the Backpack | Intermediate | 0/1 knapsack |
| 36 | Best Price for a Cut Rod | Intermediate | unlimited reuse by length |
| 37 | Longest Palindromic Subsequence | Intermediate | interval state on a string |
| 38 | Check an Interleaving | Intermediate | two positions decide a third |
| 39 | Count Sentences From a Dictionary | Intermediate | counting word breaks at scale |
| 40 | Fence Colouring Count | Intermediate | a state that remembers a run |
| 41 | Burst Balloons for Most Coins | Medium | interval state, choose the last one |
| 42 | Match Text With Wildcards | Medium | pattern matching state |
| 43 | Shortest Tour Over Few Towns | Medium | a bitmask in the state |
| 44 | Fewest Squares That Add Up | Medium | a loop of options per state |
| 45 | Fewest Cuts Into Palindromes | Medium | cuts with a helper check |
| 46 | Count Binary Search Tree Shapes | Medium | splitting into two sub-states |
| 47 | Trade With a Cooldown | Medium | a boolean in the state |
| 48 | Two-Pile Stone Game | Medium | game state with two numbers |
| 49 | Grid Walks With an Exact Total | Medium | three facts in the key |
| 50 | Count Distinct Subsequence Matches | Medium | counting matches of a word |

## Problems

### Problem 01: Count the Fibonacci Calls

- **Difficulty:** Beginner
- **Concepts:** recursion tree, closure counter
- **Problem description:** The plain recursion `fib(k) = fib(k - 1) + fib(k - 2)`, with `fib(0) = 0` and `fib(1) = 1`, repeats work. Write `countFibCalls(n)` that runs it **without any cache** and returns how many calls were made, counting the first call. Use an inner function and a counter variable it adds to.
- **Input:** `n`, a whole number.
- **Output:** the number of calls.
- **Constraints:** `0 <= n <= 25`.
- **Example:**

  ```text
  Input:  countFibCalls(3)
  Output: 5
  Input:  countFibCalls(10)
  Output: 177
  Input:  countFibCalls(0)
  Output: 1
  ```

- **Explanation:** `fib(3)` calls `fib(2)` and `fib(1)`; `fib(2)` calls `fib(1)` and `fib(0)`. That is 5 calls in total.
- **Hints:**
  - **Hint 1:** Add 1 to a counter as the first line of the inner function, before any `if`.
  - **Hint 2:** The counter lives in the outer function, so every call shares it.
  - **Hint 3:** `calls = 0; fib(k): calls += 1; if k < 2 return k; return fib(k-1) + fib(k-2); run fib(n); return calls`.
- **Starter code:**

  ```js
  function countFibCalls(n) {
    // TODO: count every call of the plain recursion and return the count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Fibonacci With a Notebook

- **Difficulty:** Beginner
- **Concepts:** `Map`, base case, lookup, store
- **Problem description:** Write `fibWithNotebook(n)` that returns the `n`-th Fibonacci number (`fib(0) = 0`, `fib(1) = 1`) using a `Map` created inside the function. Look in the `Map` before computing and store before returning.
- **Input:** `n`, a whole number.
- **Output:** the Fibonacci number.
- **Constraints:** `0 <= n <= 70` (the result stays below 2^53).
- **Example:**

  ```text
  Input:  fibWithNotebook(10)
  Output: 55
  Input:  fibWithNotebook(50)
  Output: 12586269025
  Input:  fibWithNotebook(0)
  Output: 0
  ```

- **Explanation:** `fib(10)` is the sum of `fib(9) = 34` and `fib(8) = 21`. Each of the 11 values is computed once.
- **Hints:**
  - **Hint 1:** What is the state? Just `n`.
  - **Hint 2:** Base cases first (`n < 2`), then the lookup, then the work.
  - **Hint 3:** `if n < 2 return n; if memo.has(n) return memo.get(n); answer = f(n-1) + f(n-2); memo.set(n, answer); return answer`.
- **Starter code:**

  ```js
  function fibWithNotebook(n) {
    const memo = new Map();
    // TODO: inner recursive function that uses memo
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Count the Cached Calls

- **Difficulty:** Beginner
- **Concepts:** cache hits, counting calls
- **Problem description:** Write `countMemoFibCalls(n)` that runs the **cached** Fibonacci recursion and returns how many calls were made, counting the first call, every call that stops at a base case and every cache hit. Compare with Problem 01: `n = 20` needed 21,891 calls there.
- **Input:** `n`, a whole number.
- **Output:** the number of calls.
- **Constraints:** `0 <= n <= 1000` (the recursion stays well within the stack).
- **Example:**

  ```text
  Input:  countMemoFibCalls(5)
  Output: 9
  Input:  countMemoFibCalls(20)
  Output: 39
  Input:  countMemoFibCalls(0)
  Output: 1
  ```

- **Explanation:** Every state from 2 to `n` makes two calls, and the first call is extra: `2n - 1` for `n >= 1`. For `n = 5` that is 9.
- **Hints:**
  - **Hint 1:** Count at the first line of the inner function, as in Problem 01.
  - **Hint 2:** The cached version stores the result of `k >= 2` before returning.
  - **Hint 3:** `calls += 1; if k < 2 return k; if cached return it; answer = f(k-1) + f(k-2); store; return`.
- **Starter code:**

  ```js
  function countMemoFibCalls(n) {
    // TODO: cached recursion plus a call counter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Which Values Get Stored

- **Difficulty:** Beginner
- **Concepts:** order of stores, base cases are not stored
- **Problem description:** In the cached Fibonacci, base cases (`k < 2`) are returned at once and **not** stored. Write `cacheKeysInOrder(n)` that runs the cached recursion and returns the array of keys in the order they were **stored** (a key is stored after its two recursive calls finish).
- **Input:** `n`, a whole number.
- **Output:** an array of numbers (empty when nothing is stored).
- **Constraints:** `0 <= n <= 50`.
- **Example:**

  ```text
  Input:  cacheKeysInOrder(5)
  Output: [2, 3, 4, 5]
  Input:  cacheKeysInOrder(1)
  Output: []
  Input:  cacheKeysInOrder(4)
  Output: [2, 3, 4]
  ```

- **Explanation:** `fib(5)` calls `fib(4)`, then `fib(3)`, then `fib(2)`. The deepest call finishes first, so `2` is stored first, then `3`, `4`, `5`.
- **Hints:**
  - **Hint 1:** A `Map` remembers the order in which keys were inserted.
  - **Hint 2:** `[...memo.keys()]` turns the keys into an array.
  - **Hint 3:** `run the cached recursion on n; return [...memo.keys()]`.
- **Starter code:**

  ```js
  function cacheKeysInOrder(n) {
    const memo = new Map();
    // TODO: cached recursion, then return the keys in insertion order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Tribonacci With a Notebook

- **Difficulty:** Beginner
- **Concepts:** three earlier states, base cases
- **Problem description:** The tribonacci numbers start `T(0) = 0`, `T(1) = 1`, `T(2) = 1`, and every later number is the sum of the **three** before it. Write `tribonacci(n)` with a cache.
- **Input:** `n`, a whole number.
- **Output:** `T(n)`.
- **Constraints:** `0 <= n <= 37`.
- **Example:**

  ```text
  Input:  tribonacci(4)
  Output: 4
  Input:  tribonacci(25)
  Output: 1389537
  Input:  tribonacci(0)
  Output: 0
  ```

- **Explanation:** `T(3) = 0 + 1 + 1 = 2`, `T(4) = 1 + 1 + 2 = 4`.
- **Hints:**
  - **Hint 1:** Three base cases this time: 0, 1 and 2.
  - **Hint 2:** Each state makes three recursive calls, but each state is still computed once.
  - **Hint 3:** `if n === 0 return 0; if n < 3 return 1; cached? return; answer = f(n-1) + f(n-2) + f(n-3); store; return`.
- **Starter code:**

  ```js
  function tribonacci(n) {
    // TODO: cached recursion with three earlier terms
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Stair Routes of Size One to Three

- **Difficulty:** Beginner
- **Concepts:** counting with several options, `left` as the state
- **Problem description:** You climb a staircase taking 1, 2 or 3 steps at a time. Write `stairRoutes(steps)` that returns how many different sequences of step sizes climb exactly `steps` steps (`1,2` and `2,1` are different). Zero steps has one route: do nothing.
- **Input:** `steps`, a whole number.
- **Output:** the number of routes.
- **Constraints:** `0 <= steps <= 35`.
- **Example:**

  ```text
  Input:  stairRoutes(4)
  Output: 7
  Input:  stairRoutes(10)
  Output: 274
  Input:  stairRoutes(0)
  Output: 1
  ```

- **Explanation:** For 4 steps: 1+1+1+1, 1+1+2, 1+2+1, 2+1+1, 2+2, 1+3, 3+1: seven routes.
- **Hints:**
  - **Hint 1:** The state is the number of steps still left.
  - **Hint 2:** The first move is 1, 2 or 3 (only if it fits), then the rest is a smaller staircase.
  - **Hint 3:** `ways(left): if left === 0 return 1; total = 0; for size in 1..3 with size <= left: total += ways(left - size); store; return total`.
- **Starter code:**

  ```js
  function stairRoutes(steps) {
    // TODO: cached recursion over the steps that are left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Fix the Forgotten Store

- **Difficulty:** Beginner
- **Concepts:** the store step, reading a counter
- **Problem description:** `countedFib(n)` below should return the Fibonacci number **and** the number of calls, using a cache. It returns the right value, but `calls` is huge for `n = 20`: the cache is read but never filled. Fix it so that `countedFib(20)` makes only 39 calls.
- **Input:** `n`, a whole number.
- **Output:** an object `{ value, calls }`.
- **Constraints:** `0 <= n <= 40`.
- **Example:**

  ```text
  Input:  countedFib(20)
  Output: { value: 6765, calls: 39 }
  Input:  countedFib(1)
  Output: { value: 1, calls: 1 }
  ```

- **Explanation:** With a working cache every state from 2 to 20 makes two calls, so `2 x 20 - 1 = 39`.
- **Hints:**
  - **Hint 1:** Find the line that would put an answer into `memo`. Is it there?
  - **Hint 2:** The `return` currently happens before any chance to store.
  - **Hint 3:** `answer = fib(k-1) + fib(k-2); memo.set(k, answer); return answer`.
- **Starter code:**

  ```js
  function countedFib(n) {
    const memo = new Map();
    let calls = 0;
    function fib(k) {
      calls += 1;
      if (k < 2) {
        return k;
      }
      if (memo.has(k)) {
        return memo.get(k);
      }
      return fib(k - 1) + fib(k - 2); // TODO: nothing is ever stored; fix this line
    }
    const value = fib(n);
    return { value, calls };
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Fix the Zero That Never Sticks

- **Difficulty:** Beginner
- **Concepts:** `has` against a truthy check, cached zeros
- **Problem description:** A staircase has steps `0` (ground) to `steps` (top). You climb 1 or 2 steps at a time and may not stand on a step listed in `broken`. `brokenStairs(steps, broken)` should return `{ ways, calls }`, where `calls` counts every call. The version below tests the cache with `memo.get(p)` as a condition, so answers of `0` are recomputed. Fix it.
- **Input:** `steps`, a whole number; `broken`, an array of step numbers.
- **Output:** `{ ways, calls }`.
- **Constraints:** `1 <= steps <= 40`; the ground and the top are never broken.
- **Example:**

  ```text
  Input:  brokenStairs(6, [3, 4])
  Output: { ways: 0, calls: 7 }
  Input:  brokenStairs(5, [2])
  Output: { ways: 2, calls: 9 }
  ```

- **Explanation:** In the first call, from step 2 both 3 and 4 are broken, so step 2 has 0 ways. That 0 must be cached, or step 2 is explored again from step 1.
- **Hints:**
  - **Hint 1:** Which stored values are falsy?
  - **Hint 2:** Ask whether the key is present, not whether the value is truthy.
  - **Hint 3:** replace the condition `memo.get(p)` with `memo.has(p)`.
- **Starter code:**

  ```js
  function brokenStairs(steps, broken) {
    const brokenSet = new Set(broken);
    const memo = new Map();
    let calls = 0;
    function waysFrom(position) {
      calls += 1;
      if (position === steps) {
        return 1;
      }
      if (position > steps || brokenSet.has(position)) {
        return 0;
      }
      if (memo.get(position)) { // TODO: a stored 0 is falsy; fix the check
        return memo.get(position);
      }
      const answer = waysFrom(position + 1) + waysFrom(position + 2);
      memo.set(position, answer);
      return answer;
    }
    const ways = waysFrom(0);
    return { ways, calls };
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Weighted Two-Step Sequence

- **Difficulty:** Beginner
- **Concepts:** a Fibonacci-style recurrence with a weight
- **Problem description:** A strip of `n` cells is covered by tiles. A 1-cell tile comes in one colour; a 2-cell tile comes in **two** colours. Write `stripCoverings(n)` that returns the number of different coverings. For `n = 0` there is one (empty) covering. This gives `a(n) = a(n-1) + 2 x a(n-2)`.
- **Input:** `n`, a whole number.
- **Output:** the number of coverings.
- **Constraints:** `0 <= n <= 40`.
- **Example:**

  ```text
  Input:  stripCoverings(2)
  Output: 3
  Input:  stripCoverings(5)
  Output: 21
  Input:  stripCoverings(10)
  Output: 683
  ```

- **Explanation:** For `n = 2`: two 1-cell tiles, or one 2-cell tile in colour A, or in colour B: 3 coverings.
- **Hints:**
  - **Hint 1:** Look at the last tile: it covers 1 cell or 2 cells.
  - **Hint 2:** A 2-cell tile has 2 colour choices, so multiply that branch by 2.
  - **Hint 3:** `a(n): if n < 2 return 1; cached? return; answer = a(n-1) + 2 * a(n-2); store; return`.
- **Starter code:**

  ```js
  function stripCoverings(n) {
    // TODO: cached recursion on the number of cells left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Routes Through a Checkpoint

- **Difficulty:** Beginner
- **Concepts:** string keys, two sub-problems, multiplication
- **Problem description:** A robot starts at the top-left cell of a grid with `rows` rows and `cols` columns, moves only right or down, and must end at the bottom-right cell, passing through the checkpoint cell `(stopRow, stopCol)`. Write `routesThrough(rows, cols, stopRow, stopCol)`. Count routes from the start to the checkpoint and from the checkpoint to the end, each with its own cached recursion, then multiply.
- **Input:** `rows`, `cols`, `stopRow`, `stopCol`: whole numbers (rows and columns counted from 0 for the checkpoint).
- **Output:** the number of routes.
- **Constraints:** `1 <= rows, cols <= 15`; the checkpoint lies inside the grid.
- **Example:**

  ```text
  Input:  routesThrough(3, 3, 1, 1)
  Output: 4
  Input:  routesThrough(3, 3, 0, 2)
  Output: 1
  Input:  routesThrough(5, 5, 2, 2)
  Output: 36
  ```

- **Explanation:** In a 3 by 3 grid there are 2 routes to the middle and 2 from the middle to the end: 2 x 2 = 4.
- **Hints:**
  - **Hint 1:** Every route through the checkpoint splits into a first part and a second part that do not depend on each other.
  - **Hint 2:** Write one helper that counts routes from one cell to another, with a fresh `Map` for each call.
  - **Hint 3:** `routes(row, col): if beyond the target return 0; if at the target return 1; cached? return; sum of routes(row+1, col) and routes(row, col+1)`; answer is the product of two helper calls.
- **Starter code:**

  ```js
  function routesThrough(rows, cols, stopRow, stopCol) {
    // TODO: helper routesBetween(fromRow, fromCol, toRow, toCol) with its own Map
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Glued Coordinates

- **Difficulty:** Beginner
- **Concepts:** cache key collisions, separators
- **Problem description:** `countRoutesGlued(rows, cols)` counts the right/down routes from the top-left to the bottom-right cell of a grid. It works on small grids but gives a wrong answer on bigger ones, because the key is built as `'' + row + col`: the cells `(1, 12)` and `(11, 2)` both give `'112'` and share one note. Fix the key.
- **Input:** `rows` and `cols`, whole numbers.
- **Output:** the number of routes.
- **Constraints:** `1 <= rows, cols <= 20`.
- **Example:**

  ```text
  Input:  countRoutesGlued(4, 4)
  Output: 20
  Input:  countRoutesGlued(13, 13)
  Output: 2704156
  ```

- **Explanation:** Two different cells with the same key read each other's answer. For a 13 by 13 grid the glued key gives 2,703,441 instead.
- **Hints:**
  - **Hint 1:** Write out the key for `(1, 12)` and for `(11, 2)`.
  - **Hint 2:** Put a character between the two numbers that cannot be part of a number.
  - **Hint 3:** key = row, then a comma, then col, as one string.
- **Starter code:**

  ```js
  function countRoutesGlued(rows, cols) {
    const memo = new Map();
    function routes(row, col) {
      if (row === rows - 1 || col === cols - 1) {
        return 1;
      }
      const key = '' + row + col; // TODO: this key can collide; fix it
      if (memo.has(key)) {
        return memo.get(key);
      }
      const answer = routes(row + 1, col) + routes(row, col + 1);
      memo.set(key, answer);
      return answer;
    }
    return routes(0, 0);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Routes With Diagonal Steps

- **Difficulty:** Beginner
- **Concepts:** three options per state, string keys
- **Problem description:** A robot at the top-left cell of a `rows` by `cols` grid may move one cell **right**, one cell **down**, or one cell **diagonally down-right**. Write `routesWithDiagonals(rows, cols)` that counts the routes to the bottom-right cell.
- **Input:** `rows` and `cols`, whole numbers.
- **Output:** the number of routes.
- **Constraints:** `1 <= rows, cols <= 18`.
- **Example:**

  ```text
  Input:  routesWithDiagonals(2, 2)
  Output: 3
  Input:  routesWithDiagonals(3, 3)
  Output: 13
  Input:  routesWithDiagonals(1, 1)
  Output: 1
  ```

- **Explanation:** A 2 by 2 grid has right-then-down, down-then-right and the diagonal.
- **Hints:**
  - **Hint 1:** The state is still `(row, col)`.
  - **Hint 2:** Leaving the grid counts as 0 routes; reaching the last cell counts as 1.
  - **Hint 3:** `routes(row, col) = routes(row+1, col) + routes(row, col+1) + routes(row+1, col+1)`, cached by `row,col`.
- **Starter code:**

  ```js
  function routesWithDiagonals(rows, cols) {
    // TODO: cached recursion with three moves
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Compare Grid Call Counts

- **Difficulty:** Beginner
- **Concepts:** plain against cached recursion, counting calls
- **Problem description:** In a `rows` by `cols` grid, `routes(row, col)` returns 1 at the last row or last column, and otherwise `routes(row + 1, col) + routes(row, col + 1)`. Write `gridCallCounts(rows, cols)` that returns `{ plain, cached }`: how many calls `routes(0, 0)` makes without a cache, and with a cache (a `Map` checked after the base case). Count a call at its first line.
- **Input:** `rows` and `cols`, whole numbers.
- **Output:** an object `{ plain, cached }`.
- **Constraints:** `1 <= rows, cols <= 12`.
- **Example:**

  ```text
  Input:  gridCallCounts(3, 3)
  Output: { plain: 11, cached: 9 }
  Input:  gridCallCounts(10, 10)
  Output: { plain: 97239, cached: 163 }
  Input:  gridCallCounts(1, 4)
  Output: { plain: 1, cached: 1 }
  ```

- **Explanation:** A 1 by 4 grid is already at the last row, so one call answers it. In the 10 by 10 grid the cache turns about 97 thousand calls into 163.
- **Hints:**
  - **Hint 1:** Write the recursion twice: one without a `Map`, one with.
  - **Hint 2:** Use two separate counters that start at 0.
  - **Hint 3:** both versions: `count += 1; if last row or last column return 1;` the cached one then checks and fills the `Map`.
- **Starter code:**

  ```js
  function gridCallCounts(rows, cols) {
    // TODO: run both recursions from (0, 0) and return { plain, cached }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Pick k From n

- **Difficulty:** Beginner
- **Concepts:** Pascal's rule, two-number state
- **Problem description:** The number of ways to choose `k` items from `n` (order ignored) obeys `C(n, k) = C(n - 1, k - 1) + C(n - 1, k)`, with `C(n, 0) = C(n, n) = 1`. Write `pickCount(n, k)` using this rule and a cache.
- **Input:** `n` and `k`, whole numbers.
- **Output:** `C(n, k)`.
- **Constraints:** `0 <= k <= n <= 40`.
- **Example:**

  ```text
  Input:  pickCount(5, 2)
  Output: 10
  Input:  pickCount(40, 20)
  Output: 137846528820
  Input:  pickCount(4, 0)
  Output: 1
  ```

- **Explanation:** Choosing 2 of 5: either the first item is in (choose 1 of the other 4: 4 ways) or it is out (choose 2 of the other 4: 6 ways). 4 + 6 = 10.
- **Hints:**
  - **Hint 1:** The state is the pair `(n, k)`.
  - **Hint 2:** The two base cases both return 1.
  - **Hint 3:** `if k === 0 or k === n return 1; cached by n,k; answer = pick(n-1, k-1) + pick(n-1, k)`.
- **Starter code:**

  ```js
  function pickCount(n, k) {
    // TODO: cached recursion on (n, k)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Cheapest Way Up the Stairs

- **Difficulty:** Beginner
- **Concepts:** an optimising recursion, `Math.min`
- **Problem description:** `costs[i]` is the toll for standing on step `i`. You may start on step 0 or on step 1, and each move climbs 1 or 2 steps. The top is any position past the last step. Write `cheapestClimb(costs)` that returns the smallest total toll.
- **Input:** `costs`, an array of at least 2 non-negative whole numbers.
- **Output:** the smallest total toll.
- **Constraints:** `2 <= costs.length <= 1000`.
- **Example:**

  ```text
  Input:  cheapestClimb([10, 15, 20])
  Output: 15
  Input:  cheapestClimb([1, 100, 1, 1, 1, 100, 1, 1, 100, 1])
  Output: 6
  Input:  cheapestClimb([7, 3])
  Output: 3
  ```

- **Explanation:** For `[10, 15, 20]`: start on step 1 (15), then jump 2 steps to the top. Total 15.
- **Hints:**
  - **Hint 1:** State: the toll still to pay if you stand on step `i`.
  - **Hint 2:** Standing on `i` costs `costs[i]`, then you choose the cheaper of moving 1 or 2.
  - **Hint 3:** `from(i): if i >= length return 0; cost[i] + min(from(i+1), from(i+2)), cached`; answer `min(from(0), from(1))`.
- **Starter code:**

  ```js
  function cheapestClimb(costs) {
    // TODO: cached minimum over the two starts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Memoize Through a Wrapper

- **Difficulty:** Beginner
- **Concepts:** function wrapper, closure, key from two arguments
- **Problem description:** Write `memoizeTwo(fn)` that takes a function of two numbers and returns a new function with the same behaviour that calls `fn` **at most once for each pair** `(a, b)`. Key the cache with `` `${a},${b}` `` and use `has`, so results such as `0` are cached too. The wrapper can be used for recursion: a function that calls its own wrapped name is memoized.
- **Input:** `fn`, a function of two numbers.
- **Output:** the wrapper function.
- **Constraints:** arguments are whole numbers; `fn` has no side effects besides a counter in the tests.
- **Example:**

  ```text
  Input:  const pick = memoizeTwo((n, k) => (k === 0 || k === n ? 1 : pick(n - 1, k - 1) + pick(n - 1, k)));
          pick(5, 2)
  Output: 10 (fn ran 11 times, once per different pair)
  Input:  a wrapped function that returns 0, called twice with (1, 2)
  Output: fn ran once
  ```

- **Explanation:** The wrapper hides the cache, so the recursion inside `fn` calls the wrapper and gets cached answers.
- **Hints:**
  - **Hint 1:** The `Map` is created in `memoizeTwo`, outside the returned function, so it lives as long as the wrapper does.
  - **Hint 2:** The wrapper builds the key, checks `has`, calls `fn` only on a miss.
  - **Hint 3:** `return function (a, b) { key = a,b; if not has: set(key, fn(a, b)); return get(key) }`.
- **Starter code:**

  ```js
  function memoizeTwo(fn) {
    // TODO: return a wrapper with its own Map
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Collatz Lengths With a Shared Cache

- **Difficulty:** Beginner
- **Concepts:** a cache that outlives one call, closures
- **Problem description:** From a positive whole number `n`, repeat: if `n` is even halve it, otherwise turn it into `3n + 1`, until `n` is 1. The number of moves is the Collatz length. Write `createCollatzCounter()` that returns `{ steps(n), cacheSize() }`. `steps` uses a recursion and one cache **shared by all calls**, so numbers met earlier are not re-walked. `cacheSize()` returns the number of stored entries. The value 1 is a base case and is not stored.
- **Input:** `n`, a positive whole number, passed to `steps`.
- **Output:** the number of moves; `cacheSize()` returns a number.
- **Constraints:** `1 <= n <= 100000`.
- **Example:**

  ```text
  Input:  const counter = createCollatzCounter(); counter.steps(6); counter.cacheSize()
  Output: 8, then 8
  Input:  counter.steps(12); counter.cacheSize()
  Output: 9, then 9
  Input:  counter.steps(27)
  Output: 111
  ```

- **Explanation:** 6 -> 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1 is 8 moves and 8 stored numbers. Then 12 -> 6 meets a stored number, so only 12 is added.
- **Hints:**
  - **Hint 1:** The `Map` goes in `createCollatzCounter`, outside `steps`.
  - **Hint 2:** `steps(n) = 1 + steps(next)`, stored under `n`.
  - **Hint 3:** `if n === 1 return 0; if cached return it; answer = 1 + steps(n even ? n/2 : 3n+1); store; return`.
- **Starter code:**

  ```js
  function createCollatzCounter() {
    const memo = new Map();
    // TODO: return { steps, cacheSize }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Rob With a Wider Gap

- **Difficulty:** Beginner
- **Concepts:** take or skip, a jump that depends on a parameter
- **Problem description:** Houses stand in a row, each with some loot. After you rob house `i`, the next `gap` houses are off limits (the alarm covers them). Write `lootWithGap(houses, gap)` returning the most loot. With `gap = 1` this is the classic "no two neighbours" rule; with `gap = 0` you may take everything.
- **Input:** `houses`, an array of non-negative whole numbers; `gap`, a whole number.
- **Output:** the most loot.
- **Constraints:** `0 <= houses.length <= 1000`; `0 <= gap <= 10`.
- **Example:**

  ```text
  Input:  lootWithGap([2, 7, 9, 3, 1], 1)
  Output: 12
  Input:  lootWithGap([2, 7, 9, 3, 1], 2)
  Output: 9
  Input:  lootWithGap([4, 1, 1, 9], 2)
  Output: 13
  ```

- **Explanation:** With `gap = 2`, robbing house 0 blocks houses 1 and 2. Best is house 2 alone (9), since 2 + 3 = 5 and 7 + 1 = 8 are smaller.
- **Hints:**
  - **Hint 1:** State: the index of the next house you may still rob.
  - **Hint 2:** Skip means index + 1; take means loot plus a jump of `gap + 1`.
  - **Hint 3:** `best(i): if i >= length return 0; max(best(i+1), houses[i] + best(i + gap + 1))`, cached.
- **Starter code:**

  ```js
  function lootWithGap(houses, gap) {
    // TODO: cached take-or-skip recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Notebook as an Array

- **Difficulty:** Beginner
- **Concepts:** array cache, marker value
- **Problem description:** Write `stairRoutesArray(steps)` that counts the sequences of 1-step and 2-step moves that climb `steps` steps, but keep the notebook in an **array** of length `steps + 1` filled with `-1` ("not computed"), not in a `Map`. Check for the marker with `!== -1`, so a real answer can never be mistaken for it.
- **Input:** `steps`, a whole number.
- **Output:** the number of routes.
- **Constraints:** `0 <= steps <= 70`.
- **Example:**

  ```text
  Input:  stairRoutesArray(10)
  Output: 89
  Input:  stairRoutesArray(40)
  Output: 165580141
  Input:  stairRoutesArray(0)
  Output: 1
  ```

- **Explanation:** The counts follow the Fibonacci pattern: 1, 1, 2, 3, 5, 8, ... so 10 steps give 89.
- **Hints:**
  - **Hint 1:** `new Array(steps + 1).fill(-1)` builds the notebook.
  - **Hint 2:** The index of the array is the state (steps left).
  - **Hint 3:** `ways(left): if left < 2 return 1; if notebook[left] !== -1 return it; notebook[left] = ways(left-1) + ways(left-2)`.
- **Starter code:**

  ```js
  function stairRoutesArray(steps) {
    // TODO: array notebook filled with -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Fix the Cache Shared Across Settings

- **Difficulty:** Beginner
- **Concepts:** cache scope, state must include every changing fact
- **Problem description:** `stairWaysLimit(steps, maxStep)` counts the ways to climb `steps` stairs taking between 1 and `maxStep` steps at a time. It shares one `memo` across calls, keyed only by `left`. Calling it with a new `maxStep` returns stale answers. Fix it so every call is correct, whatever was called before.
- **Input:** `steps` and `maxStep`, whole numbers.
- **Output:** the number of ways.
- **Constraints:** `0 <= steps <= 30`; `1 <= maxStep <= 5`.
- **Example:**

  ```text
  Input:  stairWaysLimit(5, 2), then stairWaysLimit(5, 3)
  Output: 8, then 13 (the buggy version prints 8 twice)
  Input:  stairWaysLimit(10, 2)
  Output: 89
  ```

- **Explanation:** The cached value for `left = 5` was computed for steps of 1 or 2. It is wrong for steps of 1, 2 or 3.
- **Hints:**
  - **Hint 1:** Which fact changes between the two calls but is missing from the key?
  - **Hint 2:** Either put it in the key, or give each top-level call its own cache.
  - **Hint 3:** move `const memo = new Map()` inside `stairWaysLimit`.
- **Starter code:**

  ```js
  const memo = new Map(); // TODO: this cache lives across calls and ignores maxStep

  function stairWaysLimit(steps, maxStep) {
    function ways(left) {
      if (left === 0) {
        return 1;
      }
      if (memo.has(left)) {
        return memo.get(left);
      }
      let total = 0;
      for (let size = 1; size <= maxStep && size <= left; size += 1) {
        total += ways(left - size);
      }
      memo.set(left, total);
      return total;
    }
    return ways(steps);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Coin Combinations With a Notebook

- **Difficulty:** Basic
- **Concepts:** counting, state `(amount left, coin index)`
- **Problem description:** Write `coinCombinations(amount, coins)` that counts the different **combinations** of the given coin values (each value may be used any number of times) that add up to `amount`. Order does not matter: `1+2` and `2+1` are one combination. Paying 0 has one combination (no coins). Decide coin by coin: use this coin again, or move on to the next coin.
- **Input:** `amount`, a whole number; `coins`, an array of different positive whole numbers.
- **Output:** the number of combinations.
- **Constraints:** `0 <= amount <= 500`; `0 <= coins.length <= 10`.
- **Example:**

  ```text
  Input:  coinCombinations(5, [1, 2, 5])
  Output: 4
  Input:  coinCombinations(3, [2])
  Output: 0
  Input:  coinCombinations(0, [])
  Output: 1
  ```

- **Explanation:** 5 = 5, 2+2+1, 2+1+1+1, 1+1+1+1+1: four combinations.
- **Hints:**
  - **Hint 1:** The answer depends on how much is left **and** which coins are still allowed.
  - **Hint 2:** Using a coin keeps the same coin index; moving on increases it.
  - **Hint 3:** `count(left, i): left === 0 -> 1; left < 0 or i === coins.length -> 0; count(left - coins[i], i) + count(left, i + 1)`, keyed by `left,i`.
- **Starter code:**

  ```js
  function coinCombinations(amount, coins) {
    // TODO: cached recursion on (left, coin index)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Fewest Coins by Trying Every Coin

- **Difficulty:** Basic
- **Concepts:** minimum, an impossible case, `Infinity`
- **Problem description:** Write `fewestCoins(amount, coins)` that returns the smallest number of coins (any value may repeat) that add up to exactly `amount`, or `-1` if it cannot be done. Try every coin as the **last** coin paid. Taking the biggest coin first is not always right: with coins 1, 3, 4 and amount 6, `4 + 1 + 1` uses three coins but `3 + 3` uses two.
- **Input:** `amount`, a whole number; `coins`, an array of positive whole numbers.
- **Output:** the fewest coins, or `-1`.
- **Constraints:** `0 <= amount <= 1000`; `1 <= coins.length <= 10`.
- **Example:**

  ```text
  Input:  fewestCoins(11, [1, 2, 5])
  Output: 3
  Input:  fewestCoins(6, [1, 3, 4])
  Output: 2
  Input:  fewestCoins(3, [2])
  Output: -1
  ```

- **Explanation:** 11 = 5 + 5 + 1. For 3 with only a coin of 2, no combination reaches exactly 3.
- **Hints:**
  - **Hint 1:** State: the amount still to pay.
  - **Hint 2:** An amount that cannot be paid can be treated as `Infinity` coins, so `Math.min` ignores it. Convert at the very end.
  - **Hint 3:** `best(left): 0 -> 0; negative -> Infinity; min over coins of 1 + best(left - coin)`, cached; answer `Infinity` becomes `-1`.
- **Starter code:**

  ```js
  function fewestCoins(amount, coins) {
    // TODO: cached minimum over the coins
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Decode the Digits

- **Difficulty:** Basic
- **Concepts:** one or two characters per step, index state
- **Problem description:** A message of letters was encoded by replacing `A` with 1, `B` with 2, ... `Z` with 26 and writing the numbers with no separators. Write `decodeWays(digits)` that returns how many different letter messages the string of digits could stand for. A group may not start with `0`, and a two-digit group must be 10 to 26.
- **Input:** `digits`, a string of digits.
- **Output:** the number of decodings.
- **Constraints:** `0 <= digits.length <= 45`.
- **Example:**

  ```text
  Input:  decodeWays('226')
  Output: 3
  Input:  decodeWays('06')
  Output: 0
  Input:  decodeWays('10')
  Output: 1
  ```

- **Explanation:** `'226'` is `BZ` (2, 26), `VF` (22, 6) or `BBF` (2, 2, 6). `'06'` starts with 0, so nothing decodes. `'10'` is only `J`.
- **Hints:**
  - **Hint 1:** State: the index where the unread digits start.
  - **Hint 2:** If the digit at the index is `'0'` the answer from there is 0.
  - **Hint 3:** `ways(i): i === length -> 1; digits[i] === '0' -> 0; ways(i + 1) plus, when two digits make 10..26, ways(i + 2)`, cached.
- **Starter code:**

  ```js
  function decodeWays(digits) {
    // TODO: cached recursion on the start index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Can the Text Be Cut Into Words

- **Difficulty:** Basic
- **Concepts:** yes/no recursion, caching `false`
- **Problem description:** Write `canCutIntoWords(text, words)` that says whether `text` can be cut into a sequence of words from the list (a word may be used many times). The empty text can be cut. Stop at the first successful cut, but cache failures too: a start position that failed once will fail again.
- **Input:** `text`, a string; `words`, an array of non-empty strings.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= text.length <= 300`; `0 <= words.length <= 20`.
- **Example:**

  ```text
  Input:  canCutIntoWords('applepenapple', ['apple', 'pen'])
  Output: true
  Input:  canCutIntoWords('catsandog', ['cats', 'dog', 'sand', 'and', 'cat'])
  Output: false
  Input:  canCutIntoWords('', ['a'])
  Output: true
  ```

- **Explanation:** `'applepenapple'` is apple + pen + apple. In `'catsandog'` every cut ends with `og`, which no word matches.
- **Hints:**
  - **Hint 1:** State: the position where the unmatched text starts.
  - **Hint 2:** `text.startsWith(word, start)` checks a word at a position without building a slice.
  - **Hint 3:** `can(start): start === length -> true; for each word that fits at start, if can(start + word.length) -> true; otherwise false`; store the result either way.
- **Starter code:**

  ```js
  function canCutIntoWords(text, words) {
    // TODO: cached yes/no recursion on the start position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Total Reachable by Some Subset

- **Difficulty:** Basic
- **Concepts:** subset sum, state `(index, amount left)`
- **Problem description:** Write `subsetReachesTotal(numbers, target)` that says whether some subset of `numbers` (each used at most once) adds up to exactly `target`. The empty subset adds up to 0. For each number you may take it or leave it.
- **Input:** `numbers`, an array of positive whole numbers; `target`, a whole number.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= numbers.length <= 40`; `0 <= target <= 1000`.
- **Example:**

  ```text
  Input:  subsetReachesTotal([3, 34, 4, 12, 5, 2], 9)
  Output: true
  Input:  subsetReachesTotal([3, 34, 4, 12, 5, 2], 30)
  Output: false
  Input:  subsetReachesTotal([], 0)
  Output: true
  ```

- **Explanation:** 4 + 5 = 9. No subset of that list adds up to 30.
- **Hints:**
  - **Hint 1:** The state has two facts: where you are in the list, and what is still needed.
  - **Hint 2:** Needing 0 is already a success; running out of numbers while still needing something is a failure.
  - **Hint 3:** `can(i, left): left === 0 -> true; i === length or left < 0 -> false; can(i + 1, left) or can(i + 1, left - numbers[i])`, cached by `i,left`.
- **Starter code:**

  ```js
  function subsetReachesTotal(numbers, target) {
    // TODO: cached take-or-skip recursion
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Reach the Target With Plus and Minus

- **Difficulty:** Basic
- **Concepts:** counting, the running sum as part of the state
- **Problem description:** Put a `+` or a `-` in front of every number and count the sign choices whose total equals `target`. Write `countSignWays(numbers, target)`. With 30 numbers there are about a billion choices, so a plain recursion would be far too slow; a cache keyed by the position and the running sum is fast, because many choices reach the same running sum.
- **Input:** `numbers`, an array of non-negative whole numbers; `target`, a whole number.
- **Output:** the number of sign choices.
- **Constraints:** `0 <= numbers.length <= 30`; each number is at most 20.
- **Example:**

  ```text
  Input:  countSignWays([1, 1, 1, 1, 1], 3)
  Output: 5
  Input:  countSignWays([1, 2, 3], 6)
  Output: 1
  Input:  countSignWays([5], 3)
  Output: 0
  ```

- **Explanation:** Five ones reach 3 with exactly one minus sign, which can sit in 5 places.
- **Hints:**
  - **Hint 1:** What do you need to know after deciding the first `i` signs? Only the sum so far.
  - **Hint 2:** The sum can be negative, so use a string key such as `i,sum`.
  - **Hint 3:** `ways(i, sum): i === length -> 1 if sum === target else 0; ways(i + 1, sum + numbers[i]) + ways(i + 1, sum - numbers[i])`, cached.
- **Starter code:**

  ```js
  function countSignWays(numbers, target) {
    // TODO: cached recursion on (index, running sum)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Rob a Circle of Houses

- **Difficulty:** Basic
- **Concepts:** reducing to two linear problems, one cache per problem
- **Problem description:** The houses stand in a **circle**, so the first and the last house are neighbours. Robbing two neighbours sets off the alarm. Write `lootOnCircle(houses)` returning the most loot. Because the first and last cannot both be robbed, solve two ordinary rows: without the last house, and without the first house, and keep the better answer.
- **Input:** `houses`, an array of non-negative whole numbers.
- **Output:** the most loot.
- **Constraints:** `0 <= houses.length <= 1000`.
- **Example:**

  ```text
  Input:  lootOnCircle([2, 3, 2])
  Output: 3
  Input:  lootOnCircle([1, 2, 3, 1])
  Output: 4
  Input:  lootOnCircle([5])
  Output: 5
  ```

- **Explanation:** In `[2, 3, 2]` the two 2s are neighbours around the circle, so the best is the single 3.
- **Hints:**
  - **Hint 1:** Cases of 0 and 1 houses are answered directly.
  - **Hint 2:** Write a helper for a range `lo..hi` of a row; give each call its own `Map`, since the range differs.
  - **Hint 3:** `max(row(0, n - 2), row(1, n - 1))`, each row being the take-or-skip recursion that stops past `hi`.
- **Starter code:**

  ```js
  function lootOnCircle(houses) {
    // TODO: helper for a row range with its own cache, then take the larger
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Cheapest Grid Walk

- **Difficulty:** Basic
- **Concepts:** minimum on a grid, string keys
- **Problem description:** A grid of non-negative costs is given. Starting at the top-left cell, move only right or down to the bottom-right cell, paying the cost of every cell you stand on (including the first and the last). Write `cheapestGridWalk(grid)` returning the smallest total.
- **Input:** `grid`, a non-empty rectangular array of arrays of non-negative whole numbers.
- **Output:** the smallest total cost.
- **Constraints:** `1 <= rows, cols <= 100`.
- **Example:**

  ```text
  Input:  cheapestGridWalk([[1, 3, 1], [1, 5, 1], [4, 2, 1]])
  Output: 7
  Input:  cheapestGridWalk([[5]])
  Output: 5
  Input:  cheapestGridWalk([[1, 2, 3]])
  Output: 6
  ```

- **Explanation:** The walk 1, 3, 1, 1, 1 (right, right, down, down) costs 7.
- **Hints:**
  - **Hint 1:** State: the cell `(row, col)`; the cost still to pay from it.
  - **Hint 2:** At the last cell the cost is just that cell. At an edge only one move exists.
  - **Hint 3:** `from(r, c) = grid[r][c] + min of the moves that stay inside`, cached by `r,c`.
- **Starter code:**

  ```js
  function cheapestGridWalk(grid) {
    // TODO: cached minimum over right and down
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Shortest Common Supersequence Length

- **Difficulty:** Basic
- **Concepts:** two string positions, minimum
- **Problem description:** A **supersequence** of two strings contains both as subsequences (letters in order, gaps allowed). Write `supersequenceLength(first, second)` that returns the length of the shortest string that has both `first` and `second` as subsequences. When the two current letters match, one letter serves both; when they differ, one of them must be written next.
- **Input:** `first` and `second`, strings.
- **Output:** the shortest length.
- **Constraints:** `0 <= first.length, second.length <= 200`.
- **Example:**

  ```text
  Input:  supersequenceLength('abac', 'cab')
  Output: 5
  Input:  supersequenceLength('', 'abc')
  Output: 3
  Input:  supersequenceLength('abc', 'def')
  Output: 6
  ```

- **Explanation:** `cabac` contains `abac` and `cab`, and nothing of length 4 does.
- **Hints:**
  - **Hint 1:** State: how many letters of each string are already covered.
  - **Hint 2:** When one string is used up, the rest of the other must still be written.
  - **Hint 3:** `len(i, j)`: used-up cases return the remaining count; equal letters: `1 + len(i + 1, j + 1)`; otherwise `1 + min(len(i + 1, j), len(i, j + 1))`.
- **Starter code:**

  ```js
  function supersequenceLength(first, second) {
    // TODO: cached recursion on (i, j)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Split Into Two Equal Halves

- **Difficulty:** Basic
- **Concepts:** reducing a problem to subset sum
- **Problem description:** Write `canSplitEqually(numbers)` that says whether the numbers can be divided into two groups with the same total (every number goes to exactly one group). If the total is odd the answer is `false` at once; otherwise look for a subset that adds up to half of it. An empty list can be split (two empty groups).
- **Input:** `numbers`, an array of positive whole numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= numbers.length <= 100`; each number is at most 100.
- **Example:**

  ```text
  Input:  canSplitEqually([1, 5, 11, 5])
  Output: true
  Input:  canSplitEqually([1, 2, 3, 5])
  Output: false
  Input:  canSplitEqually([])
  Output: true
  ```

- **Explanation:** `[1, 5, 11, 5]` totals 22; the subset `[11]` adds up to 11 and the rest `[1, 5, 5]` also does.
- **Hints:**
  - **Hint 1:** If one group adds up to half of the total, the other group automatically does too.
  - **Hint 2:** Compute the total with a loop, then reuse the subset-sum idea from Problem 25.
  - **Hint 3:** `if total is odd return false; can(i, left): left === 0 -> true; i === length or left < 0 -> false; skip or take`, cached; start with `can(0, total / 2)`.
- **Starter code:**

  ```js
  function canSplitEqually(numbers) {
    // TODO: total, then cached subset-sum recursion for half of it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Fewest Edits Between Words

- **Difficulty:** Intermediate
- **Concepts:** edit distance, two string positions
- **Problem description:** One **edit** inserts a letter, deletes a letter or replaces a letter. Write `fewestEdits(from, to)` returning the smallest number of edits that turns `from` into `to`. This is how spell checkers rank suggestions. When the current letters match, no edit is needed; otherwise try all three edits.
- **Input:** `from` and `to`, strings.
- **Output:** the smallest number of edits.
- **Constraints:** `0 <= from.length, to.length <= 100`.
- **Example:**

  ```text
  Input:  fewestEdits('kitten', 'sitting')
  Output: 3
  Input:  fewestEdits('', 'abc')
  Output: 3
  Input:  fewestEdits('same', 'same')
  Output: 0
  ```

- **Explanation:** kitten, then sitten (replace k with s), sittin (replace e with i), sitting (insert g).
- **Hints:**
  - **Hint 1:** State: how many letters of each word are already dealt with.
  - **Hint 2:** If one word is used up, every remaining letter of the other costs one edit.
  - **Hint 3:** `d(i, j)`: equal letters: `d(i + 1, j + 1)`; otherwise `1 + min(d(i, j + 1) insert, d(i + 1, j) delete, d(i + 1, j + 1) replace)`.
- **Starter code:**

  ```js
  function fewestEdits(from, to) {
    // TODO: cached recursion on (i, j)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Count Number Partitions

- **Difficulty:** Intermediate
- **Concepts:** state `(amount left, largest part allowed)`
- **Problem description:** A **partition** of `n` writes it as a sum of positive whole numbers where order does not matter. `4` has five: `4`, `3+1`, `2+2`, `2+1+1`, `1+1+1+1`. Write `countPartitions(n)`. To avoid counting orders twice, allow parts in decreasing order: at each step, use the largest allowed part (and stay at it), or lower the largest allowed part by one.
- **Input:** `n`, a whole number.
- **Output:** the number of partitions (`0` has one: the empty sum).
- **Constraints:** `0 <= n <= 100`.
- **Example:**

  ```text
  Input:  countPartitions(4)
  Output: 5
  Input:  countPartitions(10)
  Output: 42
  Input:  countPartitions(0)
  Output: 1
  ```

- **Explanation:** The five partitions of 4 are listed above.
- **Hints:**
  - **Hint 1:** The answer depends on the amount left and on the largest part you may still use.
  - **Hint 2:** Largest part 0 with something left means failure; amount 0 means one finished partition.
  - **Hint 3:** `count(left, largest): left === 0 -> 1; largest === 0 -> 0; count(left, largest - 1) plus, if largest <= left, count(left - largest, largest)`.
- **Starter code:**

  ```js
  function countPartitions(n) {
    // TODO: cached recursion on (left, largest)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Win or Lose a Stone Pile

- **Difficulty:** Intermediate
- **Concepts:** game states, win/lose recursion
- **Problem description:** Two players share a pile of stones and take turns. On a turn a player removes `m` stones, where `m` is one of the allowed `moves` and `m` does not exceed the pile. A player who cannot move **loses**. Both play perfectly. Write `canWinPile(stones, moves)` returning whether the player to move wins. A position is winning if **some** move leaves the opponent in a losing position.
- **Input:** `stones`, a whole number; `moves`, an array of positive whole numbers.
- **Output:** `true` if the player to move wins, else `false`.
- **Constraints:** `0 <= stones <= 3000`; `1 <= moves.length <= 5`.
- **Example:**

  ```text
  Input:  canWinPile(4, [1, 2, 3])
  Output: false
  Input:  canWinPile(5, [1, 2, 3])
  Output: true
  Input:  canWinPile(0, [1, 2, 3])
  Output: false
  ```

- **Explanation:** With 4 stones every move leaves 3, 2 or 1 stones, and the opponent takes all of them. With 5 stones, take 1 and leave 4.
- **Hints:**
  - **Hint 1:** State: the number of stones in the pile (whose turn it is does not change the answer).
  - **Hint 2:** With no legal move the position is lost: that is the base case, found by the loop finding nothing.
  - **Hint 3:** `win(left): for each move m <= left, if not win(left - m) then true; otherwise false`; cache both outcomes.
- **Starter code:**

  ```js
  function canWinPile(stones, moves) {
    // TODO: cached win/lose recursion on the pile size
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Pick From Either End Duel

- **Difficulty:** Intermediate
- **Concepts:** interval state `(left, right)`, score difference
- **Problem description:** Two players take turns. On a turn a player removes the **leftmost or the rightmost** value of a row of numbers and adds it to their own score. Both want the biggest possible lead. Write `bestLead(values)` returning how many points the first player finishes ahead (first score minus second score) with perfect play; it may be negative. Define the state as the part of the row still in play, and the result as the best lead for the player about to move.
- **Input:** `values`, an array of whole numbers.
- **Output:** the first player's best lead.
- **Constraints:** `0 <= values.length <= 100`.
- **Example:**

  ```text
  Input:  bestLead([1, 5, 2])
  Output: -2
  Input:  bestLead([1, 5, 233, 7])
  Output: 222
  Input:  bestLead([4])
  Output: 4
  ```

- **Explanation:** With `[1, 5, 2]` the first player takes 1 or 2; either way the second takes the 5, so the lead is 3 - 5 = -2.
- **Hints:**
  - **Hint 1:** State: the pair `(left, right)` of indexes still in play.
  - **Hint 2:** Taking an end gives its value, and then the **opponent** is the one with the best lead in the smaller row, so subtract it.
  - **Hint 3:** `lead(l, r): l > r -> 0; max(values[l] - lead(l + 1, r), values[r] - lead(l, r - 1))`, cached by `l,r`.
- **Starter code:**

  ```js
  function bestLead(values) {
    // TODO: cached recursion on (left, right)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Pack the Backpack

- **Difficulty:** Intermediate
- **Concepts:** 0/1 knapsack, state `(item, room left)`
- **Problem description:** Each item has a weight and a value. A backpack holds at most `capacity` weight. Write `bestPackedValue(weights, values, capacity)` returning the largest total value of items that fit, each item used at most once. For each item: leave it, or (if it fits) take it.
- **Input:** `weights` and `values`, arrays of positive whole numbers of the same length; `capacity`, a whole number.
- **Output:** the largest total value.
- **Constraints:** `0 <= weights.length <= 50`; `0 <= capacity <= 500`.
- **Example:**

  ```text
  Input:  bestPackedValue([1, 3, 4, 5], [1, 4, 5, 7], 7)
  Output: 9
  Input:  bestPackedValue([10, 20, 30], [60, 100, 120], 50)
  Output: 220
  Input:  bestPackedValue([2], [9], 1)
  Output: 0
  ```

- **Explanation:** In the first example the items with weights 3 and 4 fit (weight 7) and are worth 4 + 5 = 9.
- **Hints:**
  - **Hint 1:** State: which item you are deciding on, and how much room is left.
  - **Hint 2:** Taking an item is only allowed when its weight is at most the room left.
  - **Hint 3:** `best(i, room): i === length -> 0; skip = best(i + 1, room); take = values[i] + best(i + 1, room - weights[i]) if it fits; max(skip, take)`.
- **Starter code:**

  ```js
  function bestPackedValue(weights, values, capacity) {
    // TODO: cached recursion on (item, room)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Best Price for a Cut Rod

- **Difficulty:** Intermediate
- **Concepts:** unlimited reuse, state by remaining length
- **Problem description:** A rod of whole-number `length` can be cut into pieces of whole lengths. `prices[i]` is what a piece of length `i + 1` sells for; lengths longer than `prices.length` cannot be sold. Write `bestRodPrice(prices, length)` returning the largest total price. Piece sizes may repeat.
- **Input:** `prices`, an array of positive whole numbers; `length`, a whole number.
- **Output:** the largest total price.
- **Constraints:** `1 <= prices.length <= 30`; `0 <= length <= 1000`.
- **Example:**

  ```text
  Input:  bestRodPrice([1, 5, 8, 9, 10, 17, 17, 20], 8)
  Output: 22
  Input:  bestRodPrice([3, 5], 6)
  Output: 18
  Input:  bestRodPrice([1, 5, 8, 9], 0)
  Output: 0
  ```

- **Explanation:** Length 8 sells best as 2 + 6 (5 + 17 = 22); selling it whole gives only 20.
- **Hints:**
  - **Hint 1:** State: the length of rod that is still unsold.
  - **Hint 2:** Try every size for the **first** piece, then solve the rest of the rod.
  - **Hint 3:** `best(left): 0 -> 0; max over sizes c <= min(left, prices.length) of prices[c - 1] + best(left - c)`, cached.
- **Starter code:**

  ```js
  function bestRodPrice(prices, length) {
    // TODO: cached maximum over the first piece size
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Longest Palindromic Subsequence

- **Difficulty:** Intermediate
- **Concepts:** interval state on a string
- **Problem description:** A palindrome reads the same backwards. Write `longestPalindromicSubsequence(text)` returning the length of the longest subsequence of `text` (letters in order, gaps allowed) that is a palindrome. If the two outer letters match they can both be used; otherwise drop one of them.
- **Input:** `text`, a string.
- **Output:** the length.
- **Constraints:** `0 <= text.length <= 300`.
- **Example:**

  ```text
  Input:  longestPalindromicSubsequence('bbbab')
  Output: 4
  Input:  longestPalindromicSubsequence('cbbd')
  Output: 2
  Input:  longestPalindromicSubsequence('')
  Output: 0
  ```

- **Explanation:** In `'bbbab'` the subsequence `bbbb` has length 4. In `'cbbd'` it is `bb`.
- **Hints:**
  - **Hint 1:** State: the part of the text still in play, `(left, right)`.
  - **Hint 2:** One letter is a palindrome of length 1; an empty range has length 0.
  - **Hint 3:** `best(l, r)`: equal ends: `2 + best(l + 1, r - 1)`; otherwise `max(best(l + 1, r), best(l, r - 1))`.
- **Starter code:**

  ```js
  function longestPalindromicSubsequence(text) {
    // TODO: cached recursion on (left, right)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Check an Interleaving

- **Difficulty:** Intermediate
- **Concepts:** two positions decide a third
- **Problem description:** `mixed` is an **interleaving** of `first` and `second` if it can be built by taking letters from `first` and `second` one at a time, each keeping its own order, using every letter of both. Write `isInterleaving(first, second, mixed)`. After using `i` letters of `first` and `j` of `second`, the next letter of `mixed` is at index `i + j`.
- **Input:** three strings.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= first.length, second.length <= 100`.
- **Example:**

  ```text
  Input:  isInterleaving('aabcc', 'dbbca', 'aadbbcbcac')
  Output: true
  Input:  isInterleaving('aabcc', 'dbbca', 'aadbbbaccc')
  Output: false
  Input:  isInterleaving('', '', '')
  Output: true
  ```

- **Explanation:** In the first example `aa` comes from `first`, then `dbb` from `second`, and so on, in order. In the second, no choice works.
- **Hints:**
  - **Hint 1:** The state is `(i, j)`; the position in `mixed` follows from them.
  - **Hint 2:** If the lengths do not add up, answer `false` at once.
  - **Hint 3:** `ok(i, j)`: `i + j === mixed.length -> true`; true if `first[i]` equals `mixed[i + j]` and `ok(i + 1, j)`, or `second[j]` equals `mixed[i + j]` and `ok(i, j + 1)`.
- **Starter code:**

  ```js
  function isInterleaving(first, second, mixed) {
    // TODO: cached yes/no recursion on (i, j)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Count Sentences From a Dictionary

- **Difficulty:** Intermediate
- **Concepts:** counting word breaks at scale
- **Problem description:** Write `countSentences(text, words)` returning how many different ways `text` can be cut into words from the list (a word may repeat; different cuts count separately, even if they use the same words). The empty text has one cut. Do **not** build the sentences. A plain recursion would be far too slow for forty `'a'` letters with the words `'a'` and `'aa'`.
- **Input:** `text`, a string; `words`, an array of different non-empty strings.
- **Output:** the number of ways.
- **Constraints:** `0 <= text.length <= 300`; `0 <= words.length <= 20`; the answer stays below 2^53.
- **Example:**

  ```text
  Input:  countSentences('catsanddog', ['cat', 'cats', 'and', 'sand', 'dog'])
  Output: 2
  Input:  countSentences('abc', [])
  Output: 0
  Input:  countSentences('', ['a'])
  Output: 1
  ```

- **Explanation:** `cats and dog` and `cat sand dog`.
- **Hints:**
  - **Hint 1:** State: the start position of the uncut text.
  - **Hint 2:** The cuts that start with different words are different, so the counts add.
  - **Hint 3:** `count(start): start === length -> 1; sum of count(start + word.length) over words that fit at start`, cached.
- **Starter code:**

  ```js
  function countSentences(text, words) {
    // TODO: cached counting recursion on the start position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Fence Colouring Count

- **Difficulty:** Intermediate
- **Concepts:** a state that remembers a run
- **Problem description:** A fence has `posts` posts in a row, each painted one of `colours` colours. No **three** neighbouring posts may share a colour (two in a row is fine). Write `fenceWays(posts, colours)` returning the number of valid paintings. Remember, besides the position, how many posts at the end of the painted part have the same colour (1 or 2).
- **Input:** `posts` and `colours`, whole numbers.
- **Output:** the number of paintings.
- **Constraints:** `1 <= posts <= 30`; `1 <= colours <= 5`; the answer stays below 2^53.
- **Example:**

  ```text
  Input:  fenceWays(3, 2)
  Output: 6
  Input:  fenceWays(4, 3)
  Output: 66
  Input:  fenceWays(3, 1)
  Output: 0
  ```

- **Explanation:** With 2 colours there are 8 paintings of 3 posts, and the two single-colour ones are not allowed: 6.
- **Hints:**
  - **Hint 1:** The position alone is not enough: what is allowed next depends on the current run.
  - **Hint 2:** State: `(next post index, length of the run of equal colours at the end)`.
  - **Hint 3:** `paint(i, run): i === posts -> 1; (colours - 1) * paint(i + 1, 1) plus, if run < 2, paint(i + 1, run + 1)`; the first post has `colours` choices and a run of 1.
- **Starter code:**

  ```js
  function fenceWays(posts, colours) {
    // TODO: cached recursion on (index, run length)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Burst Balloons for Most Coins

- **Difficulty:** Medium
- **Concepts:** interval state, choosing the **last** item
- **Problem description:** A row of balloons carries numbers. Bursting balloon `i` earns `nums[left] x nums[i] x nums[right]` coins, where `left` and `right` are its current neighbours; outside the row counts as a balloon of value 1. Write `maxBurstCoins(balloons)` returning the most coins from bursting them all, in the best order. Choosing which balloon bursts **first** changes the neighbours of every later burst; choosing which bursts **last** inside a range fixes its neighbours, because its neighbours are then the fixed ends of the range.
- **Input:** `balloons`, an array of whole numbers from 0 to 100.
- **Output:** the most coins.
- **Constraints:** `0 <= balloons.length <= 60`.
- **Example:**

  ```text
  Input:  maxBurstCoins([3, 1, 5, 8])
  Output: 167
  Input:  maxBurstCoins([1, 5])
  Output: 10
  Input:  maxBurstCoins([])
  Output: 0
  ```

- **Explanation:** For `[1, 5]`: burst 1 first (1 x 1 x 5 = 5), then 5 (1 x 5 x 1 = 5): 10 coins.
- **Hints:**
  - **Hint 1:** Pad the row with a 1 at both ends and let the state be `(left, right)`: the balloons strictly between them.
  - **Hint 2:** If `k` bursts last between `left` and `right`, then `left` and `right` are its neighbours at that moment.
  - **Hint 3:** `best(l, r): no balloon between -> 0; max over k in (l, r) of best(l, k) + padded[l] * padded[k] * padded[r] + best(k, r)`.
- **Starter code:**

  ```js
  function maxBurstCoins(balloons) {
    // TODO: pad with 1s, then cached recursion on (left, right)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Match Text With Wildcards

- **Difficulty:** Medium
- **Concepts:** pattern matching, state `(text position, pattern position)`
- **Problem description:** A pattern may contain `?` (matches any single character) and `*` (matches any sequence of characters, including none). Other characters match themselves. Write `matchesPattern(text, pattern)` returning whether the **whole** text matches the **whole** pattern.
- **Input:** `text` and `pattern`, strings (the text has no `?` or `*`).
- **Output:** `true` or `false`.
- **Constraints:** `0 <= text.length, pattern.length <= 200`.
- **Example:**

  ```text
  Input:  matchesPattern('adceb', '*a*b')
  Output: true
  Input:  matchesPattern('cb', '?a')
  Output: false
  Input:  matchesPattern('', '*')
  Output: true
  ```

- **Explanation:** In `'*a*b'` the first `*` matches nothing, `a` matches `a`, the second `*` matches `dce`, and `b` matches `b`.
- **Hints:**
  - **Hint 1:** State: how much of the text and how much of the pattern are used up.
  - **Hint 2:** A `*` has two options: match nothing (move the pattern on) or match one more character (move the text on, keep the `*`).
  - **Hint 3:** `ok(i, j): j === pattern.length -> i === text.length; star: ok(i, j + 1) or (i < length and ok(i + 1, j)); otherwise a character must be available and match, then ok(i + 1, j + 1)`.
- **Starter code:**

  ```js
  function matchesPattern(text, pattern) {
    // TODO: cached yes/no recursion on (i, j)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Shortest Tour Over Few Towns

- **Difficulty:** Medium
- **Concepts:** a bitmask in the state
- **Problem description:** A courier starts in town 0, must visit every town exactly once and return to town 0. `distances[a][b]` is the distance from town `a` to town `b`. Write `shortestTour(distances)` returning the shortest total length of such a round trip. The state is the **set of towns visited** and the **current town**. Store the set as one whole number whose bit `t` is 1 when town `t` has been visited: `mask | (1 << t)` adds town `t`, and `(mask & (1 << t)) !== 0` tests it.
- **Input:** `distances`, a square array of arrays of positive whole numbers (zero on the diagonal).
- **Output:** the shortest round trip; 0 when there is a single town.
- **Constraints:** `1 <= towns <= 10`.
- **Example:**

  ```text
  Input:  shortestTour([[0, 10, 15, 20], [10, 0, 35, 25], [15, 35, 0, 30], [20, 25, 30, 0]])
  Output: 80
  Input:  shortestTour([[0, 5], [5, 0]])
  Output: 10
  Input:  shortestTour([[0]])
  Output: 0
  ```

- **Explanation:** In the first example the tour 0, 1, 3, 2, 0 costs 10 + 25 + 30 + 15 = 80.
- **Hints:**
  - **Hint 1:** What do you need to know to continue a tour? Which towns are done, and where you stand.
  - **Hint 2:** All visited means `mask === (1 << towns) - 1`; then return to town 0.
  - **Hint 3:** `tour(mask, current): if all visited -> distances[current][0]; min over unvisited t of distances[current][t] + tour(mask | (1 << t), t)`, key `mask,current`; start `tour(1, 0)`.
- **Starter code:**

  ```js
  function shortestTour(distances) {
    // TODO: cached recursion on (visited mask, current town)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Fewest Squares That Add Up

- **Difficulty:** Medium
- **Concepts:** a loop of options per state
- **Problem description:** Write `fewestSquares(n)` returning the smallest number of perfect squares (1, 4, 9, 16, ...; each may repeat) that add up to `n`. Every whole number can be written this way, since 1 is a square. For each state, try every square that is not larger than the amount left.
- **Input:** `n`, a whole number.
- **Output:** the smallest count (`0` for `n = 0`).
- **Constraints:** `0 <= n <= 2000`.
- **Example:**

  ```text
  Input:  fewestSquares(12)
  Output: 3
  Input:  fewestSquares(13)
  Output: 2
  Input:  fewestSquares(7)
  Output: 4
  ```

- **Explanation:** 12 = 4 + 4 + 4. 13 = 4 + 9. 7 = 4 + 1 + 1 + 1.
- **Hints:**
  - **Hint 1:** State: the amount still to write as squares.
  - **Hint 2:** Loop `j` from 1 while `j * j <= left`, and use `j * j` as the next square.
  - **Hint 3:** `best(left): 0 -> 0; min over j of 1 + best(left - j * j)`, cached by `left`.
- **Starter code:**

  ```js
  function fewestSquares(n) {
    // TODO: cached minimum over the squares that fit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Fewest Cuts Into Palindromes

- **Difficulty:** Medium
- **Concepts:** a state plus a helper check
- **Problem description:** Write `fewestPalindromeCuts(text)` returning the smallest number of cuts that split `text` into pieces that are all palindromes. A text that is already a palindrome needs 0 cuts. Use a small two-pointer helper `isPalindrome(low, high)` to test a piece, and a cached recursion over the start of the remaining text.
- **Input:** `text`, a string of lowercase letters.
- **Output:** the fewest cuts (`0` for the empty text).
- **Constraints:** `0 <= text.length <= 300`.
- **Example:**

  ```text
  Input:  fewestPalindromeCuts('aab')
  Output: 1
  Input:  fewestPalindromeCuts('abcba')
  Output: 0
  Input:  fewestPalindromeCuts('abcdef')
  Output: 5
  ```

- **Explanation:** `'aab'` splits as `aa | b`. `'abcdef'` has no palindrome longer than one letter, so it needs five cuts.
- **Hints:**
  - **Hint 1:** State: the index where the remaining text starts.
  - **Hint 2:** If the whole remainder is a palindrome, no more cuts are needed.
  - **Hint 3:** `cuts(start): remainder is a palindrome -> 0; min over end of 1 + cuts(end + 1) for each palindrome text[start..end]`, cached.
- **Starter code:**

  ```js
  function fewestPalindromeCuts(text) {
    // TODO: isPalindrome helper and a cached recursion on the start index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Count Binary Search Tree Shapes

- **Difficulty:** Medium
- **Concepts:** splitting into two independent sub-states, products
- **Problem description:** How many different binary search tree **shapes** can be built from `n` different values? Write `countTreeShapes(n)`. The smallest value is not special: pick any value as the root; the smaller values must form the left subtree and the larger ones the right subtree, and the two subtrees are shaped independently. The empty tree has 1 shape.
- **Input:** `n`, a whole number.
- **Output:** the number of shapes.
- **Constraints:** `0 <= n <= 19`.
- **Example:**

  ```text
  Input:  countTreeShapes(3)
  Output: 5
  Input:  countTreeShapes(4)
  Output: 14
  Input:  countTreeShapes(0)
  Output: 1
  ```

- **Explanation:** With 3 values the root can be the 1st, 2nd or 3rd smallest: 1 x 2 + 1 x 1 + 2 x 1 = 5.
- **Hints:**
  - **Hint 1:** State: how many values the subtree has to hold.
  - **Hint 2:** If the left subtree gets `i` values, the right one gets `n - 1 - i`.
  - **Hint 3:** `shapes(k): k <= 1 -> 1; sum over i from 0 to k - 1 of shapes(i) * shapes(k - 1 - i)`, cached.
- **Starter code:**

  ```js
  function countTreeShapes(n) {
    // TODO: cached recursion on the number of values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Trade With a Cooldown

- **Difficulty:** Medium
- **Concepts:** a boolean in the state
- **Problem description:** `prices[d]` is a share price on day `d`. You may buy and sell as many times as you like, but you hold at most one share, and after a sale you must wait one full day before buying again (the **cooldown**). Write `bestProfitWithCooldown(prices)` returning the largest profit. The state is the day and whether you currently hold a share.
- **Input:** `prices`, an array of non-negative whole numbers.
- **Output:** the largest profit (0 if no profit is possible).
- **Constraints:** `0 <= prices.length <= 1000`.
- **Example:**

  ```text
  Input:  bestProfitWithCooldown([1, 2, 3, 0, 2])
  Output: 3
  Input:  bestProfitWithCooldown([1])
  Output: 0
  Input:  bestProfitWithCooldown([6, 1, 3, 2, 4, 7])
  Output: 6
  ```

- **Explanation:** Buy at 1, sell at 2, wait a day, buy at 0, sell at 2: profit 1 + 2 = 3.
- **Hints:**
  - **Hint 1:** Key: `` `${day},${holding}` `` with `holding` true or false.
  - **Hint 2:** When holding: sell (gain the price, jump to day + 2) or wait. When not: buy (pay the price) or wait.
  - **Hint 3:** `best(day, holding): day >= length -> 0; holding: max(best(day + 1, true), prices[day] + best(day + 2, false)); otherwise max(best(day + 1, false), best(day + 1, true) - prices[day])`.
- **Starter code:**

  ```js
  function bestProfitWithCooldown(prices) {
    // TODO: cached recursion on (day, holding)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Two-Pile Stone Game

- **Difficulty:** Medium
- **Concepts:** a game state with two numbers
- **Problem description:** Two players share two piles of stones and take turns. On a turn a player picks **one** pile and removes between 1 and `maxTake` stones from it (not more than it holds). The player who cannot move (both piles empty) loses. Write `firstPlayerWinsTwoPiles(a, b, maxTake)` returning whether the player to move wins with perfect play. A state is winning when some move leads to a losing state.
- **Input:** `a` and `b`, the pile sizes; `maxTake`, the most stones per turn.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= a, b <= 60`; `1 <= maxTake <= 5`.
- **Example:**

  ```text
  Input:  firstPlayerWinsTwoPiles(1, 1, 1)
  Output: false
  Input:  firstPlayerWinsTwoPiles(1, 2, 1)
  Output: true
  Input:  firstPlayerWinsTwoPiles(0, 0, 3)
  Output: false
  ```

- **Explanation:** From `(1, 1)` with one stone per turn, the first player takes one and the second takes the other, so the first player is left with no move.
- **Hints:**
  - **Hint 1:** State: the two pile sizes `(x, y)`.
  - **Hint 2:** Try every amount `t` from 1 to `maxTake` on pile `x` and on pile `y`.
  - **Hint 3:** `wins(x, y): some t <= x with not wins(x - t, y), or some t <= y with not wins(x, y - t)`; `(0, 0)` has no move and is lost.
- **Starter code:**

  ```js
  function firstPlayerWinsTwoPiles(a, b, maxTake) {
    // TODO: cached win/lose recursion on (x, y)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Grid Walks With an Exact Total

- **Difficulty:** Medium
- **Concepts:** three facts in the key
- **Problem description:** Walk from the top-left to the bottom-right cell of a grid, moving only right or down, adding up the numbers of all cells you stand on (first and last included). Write `countWalksWithTotal(grid, target)` returning how many walks add up to exactly `target`. The answer depends on the cell **and** on how much of the total is still needed.
- **Input:** `grid`, a non-empty rectangular array of arrays of non-negative whole numbers; `target`, a whole number.
- **Output:** the number of walks.
- **Constraints:** `1 <= rows, cols <= 10`; each cell is at most 20.
- **Example:**

  ```text
  Input:  countWalksWithTotal([[1, 2], [3, 4]], 7)
  Output: 1
  Input:  countWalksWithTotal([[1, 2], [3, 4]], 9)
  Output: 0
  Input:  countWalksWithTotal([[0, 0], [0, 0]], 0)
  Output: 2
  ```

- **Explanation:** The walks give 1 + 2 + 4 = 7 and 1 + 3 + 4 = 8. Only the first matches 7.
- **Hints:**
  - **Hint 1:** State: `(row, col, amount still needed after paying earlier cells)`.
  - **Hint 2:** Standing on a cell uses up its value, so pass the reduced amount to the next cell.
  - **Hint 3:** `walks(r, c, need): left = need - grid[r][c]; at the last cell -> 1 if left === 0 else 0; otherwise walks(r + 1, c, left) + walks(r, c + 1, left)`, with out-of-grid cells counting 0.
- **Starter code:**

  ```js
  function countWalksWithTotal(grid, target) {
    // TODO: cached recursion on (row, col, need)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Count Distinct Subsequence Matches

- **Difficulty:** Medium
- **Concepts:** counting matches of a word inside a text
- **Problem description:** Write `countSubsequenceMatches(source, word)` returning how many different ways `word` can be picked out of `source` as a subsequence (letters in order, gaps allowed); ways that use different positions count separately. The empty word can be picked in exactly one way.
- **Input:** `source` and `word`, strings.
- **Output:** the number of ways.
- **Constraints:** `0 <= source.length <= 300`; `0 <= word.length <= 150`; the answer stays below 2^53.
- **Example:**

  ```text
  Input:  countSubsequenceMatches('rabbbit', 'rabbit')
  Output: 3
  Input:  countSubsequenceMatches('babgbag', 'bag')
  Output: 5
  Input:  countSubsequenceMatches('', 'a')
  Output: 0
  ```

- **Explanation:** `'rabbbit'` has three `b` letters in a row, and the word needs two of them: 3 choices of which one to leave out.
- **Hints:**
  - **Hint 1:** State: how far you are in `source` and in `word`.
  - **Hint 2:** Word used up means one complete match; source used up first means none.
  - **Hint 3:** `ways(i, j): j === word.length -> 1; i === source.length -> 0; ways(i + 1, j) plus, if source[i] === word[j], ways(i + 1, j + 1)`.
- **Starter code:**

  ```js
  function countSubsequenceMatches(source, word) {
    // TODO: cached counting recursion on (i, j)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can recognise overlapping subproblems and show the saving by counting calls.
- [ ] I can write the state sentence for a new problem and list every fact the answer depends on.
- [ ] I can add a cache using base case, lookup, work, store, return.
- [ ] I can choose a key (a number, a joined string, or an array of arrays) without collisions.
- [ ] I can explain why `has` beats a truthy check, and why the cache belongs inside the top-level call.
- [ ] I can change a counting recursion into a minimum, a maximum or a yes/no recursion.
- [ ] I can state the cost as states x work per state and name the extra space.
- [ ] I can predict when top-down recursion is too deep and when a cache cannot help.

## Solutions and Explanations

### Solution 01: Count the Fibonacci Calls

```js
const assert = require('node:assert/strict');

function countFibCalls(n) {
  let calls = 0;

  function fib(k) {
    calls += 1; // counted first, so base-case calls are counted too
    if (k < 2) {
      return k;
    }
    return fib(k - 1) + fib(k - 2);
  }

  fib(n);
  return calls;
}

assert.equal(countFibCalls(3), 5);
assert.equal(countFibCalls(10), 177);
assert.equal(countFibCalls(0), 1);
assert.equal(countFibCalls(20), 21891); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** The recursion is run for real and the counter grows at the top of every call. The counter belongs to the outer function so all calls share it. The count follows `calls(n) = 1 + calls(n-1) + calls(n-2)`, which grows by about 1.6 times per extra `n`.

**Dry run (n = 3):**

| Step | call | calls so far |
|---|---|---|
| 1 | fib(3) | 1 |
| 2 | fib(2) | 2 |
| 3 | fib(1) (base) | 3 |
| 4 | fib(0) (base) | 4 |
| 5 | fib(1) (base), from fib(3) | 5 |

**Time complexity:** O(1.6^n) calls, with `n` the input. The count itself is the answer.

**Space complexity:** O(n) auxiliary: the recursion is at most `n` deep.

**Edge cases:** `n = 0` and `n = 1` make exactly one call.

**Additional test:** `countFibCalls(20)` is 21,891 (also asserted above).

### Solution 02: Fibonacci With a Notebook

```js
const assert = require('node:assert/strict');

function fibWithNotebook(n) {
  const memo = new Map();

  function fib(k) {
    if (k < 2) {
      return k;
    }
    if (memo.has(k)) {
      return memo.get(k);
    }
    const answer = fib(k - 1) + fib(k - 2);
    memo.set(k, answer);
    return answer;
  }

  return fib(n);
}

assert.equal(fibWithNotebook(10), 55);
assert.equal(fibWithNotebook(50), 12586269025);
assert.equal(fibWithNotebook(0), 0);
assert.equal(fibWithNotebook(1), 1); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** The state is `k`. Base cases return at once, then the lookup, then the work, then the store. Each value from 2 to `n` is computed exactly once, because the second recursive call always finds the value that the first call stored.

**Dry run (n = 4):**

| Step | call | action | memo after |
|---|---|---|---|
| 1 | fib(2) (deepest) | 1 + 0 = 1, store | 2: 1 |
| 2 | fib(3) | fib(2) + fib(1) = 2, store | 2: 1, 3: 2 |
| 3 | fib(4) | fib(3) + fib(2) (hit) = 3, store | 2: 1, 3: 2, 4: 3 |

**Time complexity:** O(n): `n - 1` states, one addition each.

**Space complexity:** O(n) auxiliary: the `Map` plus a recursion depth of `n`.

**Edge cases:** `n = 0` and `n = 1` return without touching the cache.

**Additional test:** `fibWithNotebook(1)` is `1`.

### Solution 03: Count the Cached Calls

```js
const assert = require('node:assert/strict');

function countMemoFibCalls(n) {
  const memo = new Map();
  let calls = 0;

  function fib(k) {
    calls += 1;
    if (k < 2) {
      return k;
    }
    if (memo.has(k)) {
      return memo.get(k);
    }
    const answer = fib(k - 1) + fib(k - 2);
    memo.set(k, answer);
    return answer;
  }

  fib(n);
  return calls;
}

assert.equal(countMemoFibCalls(5), 9);
assert.equal(countMemoFibCalls(20), 39);
assert.equal(countMemoFibCalls(0), 1);
assert.equal(countMemoFibCalls(1000), 1999); // additional test: 2n - 1
console.log('Solution 03: all tests passed');
```

**Approach:** Same code as Problem 02 with a counter at the top. Each state from 2 to `n` makes two calls (one new, one that is a base case or a cache hit), and the first call adds one more: `2n - 1` calls.

**Dry run (n = 3):**

| Step | call | calls so far | note |
|---|---|---|---|
| 1 | fib(3) | 1 | not cached |
| 2 | fib(2) | 2 | not cached |
| 3 | fib(1) | 3 | base |
| 4 | fib(0) | 4 | base, then fib(2) stores 1 |
| 5 | fib(1) | 5 | base, then fib(3) stores 2 |

**Time complexity:** O(n): `2n - 1` calls with `n` the input.

**Space complexity:** O(n) auxiliary for the cache and the stack.

**Edge cases:** `n = 0` makes one call.

**Additional test:** `n = 1000` gives 1999 calls and recurses 1000 deep, which is safe.

### Solution 04: Which Values Get Stored

```js
const assert = require('node:assert/strict');

function cacheKeysInOrder(n) {
  const memo = new Map();

  function fib(k) {
    if (k < 2) {
      return k;
    }
    if (memo.has(k)) {
      return memo.get(k);
    }
    const answer = fib(k - 1) + fib(k - 2);
    memo.set(k, answer); // the store happens after both calls finish
    return answer;
  }

  fib(n);
  return [...memo.keys()];
}

assert.deepEqual(cacheKeysInOrder(5), [2, 3, 4, 5]);
assert.deepEqual(cacheKeysInOrder(1), []);
assert.deepEqual(cacheKeysInOrder(4), [2, 3, 4]);
assert.equal(cacheKeysInOrder(30).length, 29); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** A `Map` iterates in insertion order. The store comes after the recursive calls, so the deepest state finishes (and is stored) first, and the top state is stored last. Base cases never reach the store.

**Dry run (n = 4):**

| Step | event | stored keys |
|---|---|---|
| 1 | fib(4) calls fib(3), which calls fib(2) | none |
| 2 | fib(2) finishes | 2 |
| 3 | fib(3) finishes | 2, 3 |
| 4 | fib(4) finishes (its fib(2) is a hit) | 2, 3, 4 |

**Time complexity:** O(n) with `n` the input.

**Space complexity:** O(n) auxiliary; the result array also holds up to `n - 1` keys.

**Edge cases:** `n = 0` or `1` stores nothing and returns `[]`.

**Additional test:** `n = 30` stores the 29 keys from 2 to 30.

### Solution 05: Tribonacci With a Notebook

```js
const assert = require('node:assert/strict');

function tribonacci(n) {
  const memo = new Map();

  function trib(k) {
    if (k === 0) {
      return 0;
    }
    if (k < 3) {
      return 1;
    }
    if (memo.has(k)) {
      return memo.get(k);
    }
    const answer = trib(k - 1) + trib(k - 2) + trib(k - 3);
    memo.set(k, answer);
    return answer;
  }

  return trib(n);
}

assert.equal(tribonacci(4), 4);
assert.equal(tribonacci(25), 1389537);
assert.equal(tribonacci(0), 0);
assert.equal(tribonacci(37), 2082876103); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** The state is still one number. The base cases are `0 -> 0` and `1, 2 -> 1`. Every other state adds three earlier states, and each is computed once, so the work is three additions per state.

**Dry run (n = 5):**

| Step | state | computation | stored |
|---|---|---|---|
| 1 | trib(3) | 1 + 1 + 0 = 2 | 3: 2 |
| 2 | trib(4) | trib(3) + 1 + 1 = 4 | 4: 4 |
| 3 | trib(5) | trib(4) + trib(3) (hit) + 1 = 7 | 5: 7 |

**Time complexity:** O(n): about `n` states with three additions each.

**Space complexity:** O(n) auxiliary for the cache and the recursion.

**Edge cases:** `n = 0, 1, 2` use the base cases only.

**Additional test:** `tribonacci(37)` is `2082876103`.

### Solution 06: Stair Routes of Size One to Three

```js
const assert = require('node:assert/strict');

function stairRoutes(steps) {
  const memo = new Map();

  function ways(left) {
    if (left === 0) {
      return 1; // nothing left to climb: the empty plan
    }
    if (memo.has(left)) {
      return memo.get(left);
    }
    let total = 0;
    for (let size = 1; size <= 3 && size <= left; size += 1) {
      total += ways(left - size);
    }
    memo.set(left, total);
    return total;
  }

  return ways(steps);
}

assert.equal(stairRoutes(4), 7);
assert.equal(stairRoutes(10), 274);
assert.equal(stairRoutes(0), 1);
assert.equal(stairRoutes(35), 1132436852); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** State: the steps still left. The first move is 1, 2 or 3 steps (only when it fits), and each move leaves a smaller staircase. The answers of the options are added because we are counting. The loop replaces three separate calls.

**Dry run (steps = 4):**

| Step | state | options | stored |
|---|---|---|---|
| 1 | ways(1) | ways(0) = 1 | 1: 1 |
| 2 | ways(2) | ways(1) + ways(0) = 2 | 2: 2 |
| 3 | ways(3) | 2 + 1 + 1 = 4 | 3: 4 |
| 4 | ways(4) | ways(3) + ways(2) + ways(1) = 7 | 4: 7 |

**Time complexity:** O(steps): `steps` states, at most 3 additions each.

**Space complexity:** O(steps) auxiliary: cache plus recursion depth.

**Edge cases:** `steps = 0` returns 1; `steps = 1` and `2` use the `size <= left` guard.

**Additional test:** 35 steps give 1,132,436,852 routes, which plain recursion would reach only after hundreds of millions of calls.

### Solution 07: Fix the Forgotten Store

```js
const assert = require('node:assert/strict');

function countedFib(n) {
  const memo = new Map();
  let calls = 0;

  function fib(k) {
    calls += 1;
    if (k < 2) {
      return k;
    }
    if (memo.has(k)) {
      return memo.get(k);
    }
    const answer = fib(k - 1) + fib(k - 2);
    memo.set(k, answer); // the missing line
    return answer;
  }

  const value = fib(n);
  return { value, calls };
}

assert.deepEqual(countedFib(20), { value: 6765, calls: 39 });
assert.deepEqual(countedFib(1), { value: 1, calls: 1 });
assert.deepEqual(countedFib(2), { value: 1, calls: 3 });
assert.equal(countedFib(40).calls, 79); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** The bug is that the answer was returned straight from the expression, so there was never a moment to store it. Put the sum in a `const`, store it, then return it. The lookup was fine; it just never found anything.

**Dry run (n = 3, fixed code):**

| Step | call | memo after | calls |
|---|---|---|---|
| 1 | fib(3) starts | empty | 1 |
| 2 | fib(2) runs, stores 1 | 2: 1 | 4 (fib(2), fib(1), fib(0)) |
| 3 | fib(1), base | 2: 1 | 5 |
| 4 | fib(3) stores 2 | 2: 1, 3: 2 | 5 |

**Time complexity:** O(n) after the fix (it was exponential before), `n` the input.

**Space complexity:** O(n) auxiliary.

**Edge cases:** `n = 0` and `1` never reach the cache.

**Additional test:** `countedFib(40).calls` is `79`; unfixed it would be over 300 million.

### Solution 08: Fix the Zero That Never Sticks

```js
const assert = require('node:assert/strict');

function brokenStairs(steps, broken) {
  const brokenSet = new Set(broken);
  const memo = new Map();
  let calls = 0;

  function waysFrom(position) {
    calls += 1;
    if (position === steps) {
      return 1;
    }
    if (position > steps || brokenSet.has(position)) {
      return 0;
    }
    if (memo.has(position)) { // present, even when the stored answer is 0
      return memo.get(position);
    }
    const answer = waysFrom(position + 1) + waysFrom(position + 2);
    memo.set(position, answer);
    return answer;
  }

  const ways = waysFrom(0);
  return { ways, calls };
}

assert.deepEqual(brokenStairs(6, [3, 4]), { ways: 0, calls: 7 });
assert.deepEqual(brokenStairs(5, [2]), { ways: 2, calls: 9 });
assert.deepEqual(brokenStairs(4, []), { ways: 5, calls: 9 });
assert.equal(brokenStairs(10, [3, 4, 7]).ways, 0); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** Step 2 in the first example is a real, computed answer of `0` (both neighbours are broken). With `if (memo.get(position))` the 0 looks like "not found", so step 2 is computed again from step 1. `memo.has` tells present from absent.

**Dry run (steps = 6, broken 3 and 4):**

| Step | call | result | calls |
|---|---|---|---|
| 1 | waysFrom(0) -> waysFrom(1) -> waysFrom(2) | starts | 3 |
| 2 | waysFrom(3), waysFrom(4): both broken | 0 and 0 | 5 |
| 3 | waysFrom(2) stores 0 | 2: 0 | 5 |
| 4 | waysFrom(1) asks waysFrom(3): broken | 0 | 6 |
| 5 | waysFrom(0) asks waysFrom(2): **hit** | 0 | 7 |

**Time complexity:** O(steps) with `steps` the stair count.

**Space complexity:** O(steps) auxiliary.

**Edge cases:** No broken steps gives Fibonacci-like counts (`4` steps: 5 ways).

**Additional test:** `brokenStairs(10, [3, 4, 7])` has 0 ways.

### Solution 09: Weighted Two-Step Sequence

```js
const assert = require('node:assert/strict');

function stripCoverings(n) {
  const memo = new Map();

  function coverings(cells) {
    if (cells < 2) {
      return 1; // 0 or 1 cell left: exactly one way
    }
    if (memo.has(cells)) {
      return memo.get(cells);
    }
    const answer = coverings(cells - 1) + 2 * coverings(cells - 2);
    memo.set(cells, answer);
    return answer;
  }

  return coverings(n);
}

assert.equal(stripCoverings(2), 3);
assert.equal(stripCoverings(5), 21);
assert.equal(stripCoverings(10), 683);
assert.equal(stripCoverings(0), 1); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** Look at the last tile. A 1-cell tile leaves `cells - 1` cells and has one colour. A 2-cell tile leaves `cells - 2` cells and has two colours, so that branch counts twice. The only change from Fibonacci is the weight 2.

**Dry run (n = 4):**

| Step | state | computation | stored |
|---|---|---|---|
| 1 | coverings(2) | 1 + 2 x 1 = 3 | 2: 3 |
| 2 | coverings(3) | 3 + 2 x 1 = 5 | 3: 5 |
| 3 | coverings(4) | 5 + 2 x 3 = 11 | 4: 11 |

**Time complexity:** O(n) with `n` the strip length.

**Space complexity:** O(n) auxiliary.

**Edge cases:** `n = 0` and `n = 1` return 1.

**Additional test:** `stripCoverings(0)` is `1`.

### Solution 10: Routes Through a Checkpoint

```js
const assert = require('node:assert/strict');

function routesThrough(rows, cols, stopRow, stopCol) {
  // Routes from one cell to another cell, moving right or down.
  function routesBetween(fromRow, fromCol, toRow, toCol) {
    const memo = new Map();

    function routes(row, col) {
      if (row > toRow || col > toCol) {
        return 0;
      }
      if (row === toRow && col === toCol) {
        return 1;
      }
      const key = row + ',' + col;
      if (memo.has(key)) {
        return memo.get(key);
      }
      const answer = routes(row + 1, col) + routes(row, col + 1);
      memo.set(key, answer);
      return answer;
    }

    return routes(fromRow, fromCol);
  }

  const firstPart = routesBetween(0, 0, stopRow, stopCol);
  const secondPart = routesBetween(stopRow, stopCol, rows - 1, cols - 1);
  return firstPart * secondPart;
}

assert.equal(routesThrough(3, 3, 1, 1), 4);
assert.equal(routesThrough(3, 3, 0, 2), 1);
assert.equal(routesThrough(5, 5, 2, 2), 36);
assert.equal(routesThrough(1, 1, 0, 0), 1); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** A route through the checkpoint is a first part and a second part chosen independently, so the counts multiply. Each part is a cached grid recursion whose target is the part's end cell. The `Map` is created inside `routesBetween` because the target changes between the two calls.

**Dry run (`routesBetween(0, 0, 1, 1)`):**

| Step | call | result | stored |
|---|---|---|---|
| 1 | routes(2, 0) | 0 (row beyond target) | |
| 2 | routes(1, 1) | 1 (the target) | |
| 3 | routes(1, 0) | 0 + 1 = 1 | 1,0: 1 |
| 4 | routes(0, 1) | routes(1, 1) + routes(0, 2) = 1 | 0,1: 1 |
| 5 | routes(0, 0) | 1 + 1 = 2 | 0,0: 2 |

**Time complexity:** O(rows x cols): each cell is a state with one addition.

**Space complexity:** O(rows x cols) auxiliary for the cache; depth is `rows + cols`.

**Edge cases:** A checkpoint at the start or the end leaves one part with exactly 1 route.

**Additional test:** A 1 by 1 grid with the checkpoint at its only cell gives 1.

### Solution 11: Fix the Glued Coordinates

```js
const assert = require('node:assert/strict');

function countRoutesGlued(rows, cols) {
  const memo = new Map();

  function routes(row, col) {
    if (row === rows - 1 || col === cols - 1) {
      return 1;
    }
    const key = row + ',' + col; // the comma keeps (1, 12) and (11, 2) apart
    if (memo.has(key)) {
      return memo.get(key);
    }
    const answer = routes(row + 1, col) + routes(row, col + 1);
    memo.set(key, answer);
    return answer;
  }

  return routes(0, 0);
}

assert.equal(countRoutesGlued(4, 4), 20);
assert.equal(countRoutesGlued(13, 13), 2704156);
assert.equal(countRoutesGlued(1, 5), 1);
assert.equal(countRoutesGlued(15, 15), 40116600); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** `'' + 1 + 12` and `'' + 11 + 2` are both `'112'`, so two different cells shared one note. The comma cannot appear inside a number, so every pair gives a different string. The state was always right; only the key was ambiguous.

**Dry run (the colliding pair):**

| Step | cell | glued key | fixed key |
|---|---|---|---|
| 1 | (1, 12) | 112 | 1,12 |
| 2 | (11, 2) | 112 | 11,2 |
| 3 | same note? | yes (wrong) | no (correct) |

**Time complexity:** O(rows x cols): each cell is one state with one addition.

**Space complexity:** O(rows x cols) auxiliary for the cache.

**Edge cases:** Single-row or single-column grids hit the base case at once.

**Additional test:** A 15 by 15 grid gives 40,116,600 (the glued key gives 40,098,600).

### Solution 12: Routes With Diagonal Steps

```js
const assert = require('node:assert/strict');

function routesWithDiagonals(rows, cols) {
  const memo = new Map();

  function routes(row, col) {
    if (row >= rows || col >= cols) {
      return 0;
    }
    if (row === rows - 1 && col === cols - 1) {
      return 1;
    }
    const key = row + ',' + col;
    if (memo.has(key)) {
      return memo.get(key);
    }
    const answer = routes(row + 1, col) + routes(row, col + 1) + routes(row + 1, col + 1);
    memo.set(key, answer);
    return answer;
  }

  return routes(0, 0);
}

assert.equal(routesWithDiagonals(2, 2), 3);
assert.equal(routesWithDiagonals(3, 3), 13);
assert.equal(routesWithDiagonals(1, 1), 1);
assert.equal(routesWithDiagonals(4, 4), 63); // additional test
console.log('Solution 12: all tests passed');
```

**Approach:** The state is the cell, and the three moves lead to three smaller states, so the answers are added. Leaving the grid contributes 0; the last cell contributes 1. The diagonal move changes only the number of options, not the idea.

**Dry run (2 by 2):**

| Step | call | result |
|---|---|---|
| 1 | routes(1, 0) | routes(2, 0) + routes(1, 1) + routes(2, 1) = 0 + 1 + 0 = 1 |
| 2 | routes(0, 1) | routes(1, 1) + routes(0, 2) + routes(1, 2) = 1 |
| 3 | routes(0, 0) | 1 + 1 + routes(1, 1) = 3 |

**Time complexity:** O(rows x cols): one state per cell, three additions each.

**Space complexity:** O(rows x cols) auxiliary.

**Edge cases:** A 1 by 1 grid has one route (stay).

**Additional test:** A 4 by 4 grid has 63 routes.

### Solution 13: Compare Grid Call Counts

```js
const assert = require('node:assert/strict');

function gridCallCounts(rows, cols) {
  let plain = 0;
  let cached = 0;
  const memo = new Map();

  function plainRoutes(row, col) {
    plain += 1;
    if (row === rows - 1 || col === cols - 1) {
      return 1;
    }
    return plainRoutes(row + 1, col) + plainRoutes(row, col + 1);
  }

  function cachedRoutes(row, col) {
    cached += 1;
    if (row === rows - 1 || col === cols - 1) {
      return 1;
    }
    const key = row + ',' + col;
    if (memo.has(key)) {
      return memo.get(key);
    }
    const answer = cachedRoutes(row + 1, col) + cachedRoutes(row, col + 1);
    memo.set(key, answer);
    return answer;
  }

  plainRoutes(0, 0);
  cachedRoutes(0, 0);
  return { plain, cached };
}

assert.deepEqual(gridCallCounts(3, 3), { plain: 11, cached: 9 });
assert.deepEqual(gridCallCounts(10, 10), { plain: 97239, cached: 163 });
assert.deepEqual(gridCallCounts(1, 4), { plain: 1, cached: 1 });
assert.deepEqual(gridCallCounts(4, 4), { plain: 39, cached: 19 }); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** Two copies of the same recursion with their own counters. The plain one makes a call for every route prefix, which grows exponentially. The cached one makes at most two calls for each of the `(rows - 1) x (cols - 1)` interior cells, plus the first call.

**Dry run (3 by 3, cached):**

| Step | call | calls so far |
|---|---|---|
| 1 | (0,0) | 1 |
| 2 | (1,0), the first interior cell | 2 |
| 3 | (2,0), last row: base | 3 |
| 4 | (1,1), then its two base calls (2,1) and (1,2) | 6 |
| 5 | (0,1), then (1,1) is a **hit** | 8 |
| 6 | (0,2), last column: base | 9 |

**Time complexity:** plain O(2^(rows + cols)) calls; cached O(rows x cols).

**Space complexity:** O(rows x cols) auxiliary for the cache; depth `rows + cols`.

**Edge cases:** A grid with one row or column answers in one call either way.

**Additional test:** 4 by 4 gives 39 plain calls and 19 cached.

### Solution 14: Pick k From n

```js
const assert = require('node:assert/strict');

function pickCount(n, k) {
  const memo = new Map();

  function pick(items, chosen) {
    if (chosen === 0 || chosen === items) {
      return 1;
    }
    const key = items + ',' + chosen;
    if (memo.has(key)) {
      return memo.get(key);
    }
    const answer = pick(items - 1, chosen - 1) + pick(items - 1, chosen);
    memo.set(key, answer);
    return answer;
  }

  return pick(n, k);
}

assert.equal(pickCount(5, 2), 10);
assert.equal(pickCount(40, 20), 137846528820);
assert.equal(pickCount(4, 0), 1);
assert.equal(pickCount(6, 6), 1); // additional test
console.log('Solution 14: all tests passed');
```

**Approach:** Look at the first item: it is either in the group (choose `k - 1` from the other `n - 1`) or out (choose `k` from the other `n - 1`). The two counts add. The state is the pair `(items, chosen)`, so the key joins both.

**Dry run (pickCount(4, 2)):**

| Step | state | result |
|---|---|---|
| 1 | pick(2, 1) | pick(1, 0) + pick(1, 1) = 2, stored |
| 2 | pick(3, 1) | pick(2, 0) + pick(2, 1) = 1 + 2 = 3 |
| 3 | pick(3, 2) | pick(2, 1) (hit) + pick(2, 2) = 2 + 1 = 3 |
| 4 | pick(4, 2) | 3 + 3 = 6 |

**Time complexity:** O(n x k): at most `n x k` different states, one addition each.

**Space complexity:** O(n x k) auxiliary.

**Edge cases:** `k = 0` and `k = n` return 1 without recursion.

**Additional test:** `pickCount(6, 6)` is `1`.

### Solution 15: Cheapest Way Up the Stairs

```js
const assert = require('node:assert/strict');

function cheapestClimb(costs) {
  const memo = new Map();

  function tollFrom(index) {
    if (index >= costs.length) {
      return 0; // past the last step: at the top
    }
    if (memo.has(index)) {
      return memo.get(index);
    }
    const answer = costs[index] + Math.min(tollFrom(index + 1), tollFrom(index + 2));
    memo.set(index, answer);
    return answer;
  }

  return Math.min(tollFrom(0), tollFrom(1));
}

assert.equal(cheapestClimb([10, 15, 20]), 15);
assert.equal(cheapestClimb([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]), 6);
assert.equal(cheapestClimb([7, 3]), 3);
assert.equal(cheapestClimb([5, 5]), 5); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** State: the toll still to pay when standing on step `index`. You pay `costs[index]` and then take the cheaper of the two moves. Because we want the smallest total the options combine with `Math.min`. Starting on step 0 or 1 is a second `Math.min` outside the recursion.

**Dry run ([10, 15, 20]):**

| Step | state | computation | stored |
|---|---|---|---|
| 1 | tollFrom(2) | 20 + min(0, 0) = 20 | 2: 20 |
| 2 | tollFrom(1) | 15 + min(tollFrom(2), tollFrom(3)) = 15 + 0 | 1: 15 |
| 3 | tollFrom(0) | 10 + min(15, 20) = 25 | 0: 25 |
| 4 | answer | min(25, 15) | 15 |

**Time complexity:** O(n) with `n = costs.length`.

**Space complexity:** O(n) auxiliary for the cache and recursion.

**Edge cases:** Two steps: the answer is the smaller of the two tolls.

**Additional test:** `[5, 5]` gives 5.

### Solution 16: Memoize Through a Wrapper

```js
const assert = require('node:assert/strict');

function memoizeTwo(fn) {
  const memo = new Map();
  return function wrapped(a, b) {
    const key = a + ',' + b;
    if (!memo.has(key)) {
      memo.set(key, fn(a, b));
    }
    return memo.get(key);
  };
}

function makePick() {
  const counter = { runs: 0 };
  const pick = memoizeTwo((n, k) => {
    counter.runs += 1;
    if (k === 0 || k === n) {
      return 1;
    }
    return pick(n - 1, k - 1) + pick(n - 1, k);
  });
  return { pick, counter };
}

const small = makePick();
assert.equal(small.pick(5, 2), 10);
assert.equal(small.counter.runs, 11);

let zeroRuns = 0;
const zero = memoizeTwo(() => {
  zeroRuns += 1;
  return 0;
});
zero(1, 2);
zero(1, 2);
assert.equal(zeroRuns, 1); // a cached 0 is found

const large = makePick(); // additional test
assert.equal(large.pick(30, 15), 155117520);
assert.equal(large.counter.runs, 255);
console.log('Solution 16: all tests passed');
```

**Approach:** The wrapper owns a `Map` and a key built from both arguments. It runs `fn` only on a miss. Because the recursion inside `fn` calls the wrapped name, every nested call also goes through the cache, so no change to the recursion is needed. `has` makes cached `0` results work.

**Dry run (`pick(3, 1)` through the wrapper):**

| Step | wrapper call | action |
|---|---|---|
| 1 | pick(3, 1) | miss: run fn, which calls pick(2, 0) and pick(2, 1) |
| 2 | pick(2, 0) | miss: base case returns 1, stored |
| 3 | pick(2, 1) | miss: calls pick(1, 0) and pick(1, 1), both base, stored |
| 4 | pick(2, 1) done | 2, stored; then pick(3, 1) stores 3 |

**Time complexity:** O(1) per lookup plus `fn` once per different pair.

**Space complexity:** O(number of different pairs) for the cache.

**Edge cases:** Results of `0` are cached because of `has`.

**Additional test:** `pick(30, 15)` on a fresh wrapper runs `fn` 255 times, once per different pair, instead of billions of times.

### Solution 17: Collatz Lengths With a Shared Cache

```js
const assert = require('node:assert/strict');

function createCollatzCounter() {
  const memo = new Map(); // shared by every call of steps

  function steps(n) {
    if (n === 1) {
      return 0;
    }
    if (memo.has(n)) {
      return memo.get(n);
    }
    const next = n % 2 === 0 ? n / 2 : 3 * n + 1;
    const answer = 1 + steps(next);
    memo.set(n, answer);
    return answer;
  }

  function cacheSize() {
    return memo.size;
  }

  return { steps, cacheSize };
}

const counter = createCollatzCounter();
assert.equal(counter.steps(6), 8);
assert.equal(counter.cacheSize(), 8);
assert.equal(counter.steps(12), 9);
assert.equal(counter.cacheSize(), 9); // only 12 was new
assert.equal(createCollatzCounter().steps(27), 111); // additional test
console.log('Solution 17: all tests passed');
```

**Approach:** The rule never changes between calls and the state (`n`) fully decides the answer, so one cache can serve every call. A later call that reaches an earlier number stops there. Creating the cache inside `createCollatzCounter` still gives each counter its own fresh notebook.

**Dry run (`steps(12)` after `steps(6)`):**

| Step | call | action | cache size |
|---|---|---|---|
| 1 | steps(12) | not cached, next is 6 | 8 |
| 2 | steps(6) | **hit**: 8 | 8 |
| 3 | steps(12) stores 9 | 1 + 8 | 9 |

**Time complexity:** Each new number is computed once over all calls, `n` the numbers met; a lookup is O(1).

**Space complexity:** O(numbers met) for the shared cache, plus the depth of one chain.

**Edge cases:** `steps(1)` returns 0 and stores nothing.

**Additional test:** 27 takes 111 moves.

### Solution 18: Rob With a Wider Gap

```js
const assert = require('node:assert/strict');

function lootWithGap(houses, gap) {
  const memo = new Map();

  function bestFrom(index) {
    if (index >= houses.length) {
      return 0;
    }
    if (memo.has(index)) {
      return memo.get(index);
    }
    const skip = bestFrom(index + 1);
    const take = houses[index] + bestFrom(index + gap + 1);
    const answer = Math.max(skip, take);
    memo.set(index, answer);
    return answer;
  }

  return bestFrom(0);
}

assert.equal(lootWithGap([2, 7, 9, 3, 1], 1), 12);
assert.equal(lootWithGap([2, 7, 9, 3, 1], 2), 9);
assert.equal(lootWithGap([4, 1, 1, 9], 2), 13);
assert.equal(lootWithGap([], 3), 0); // additional test
assert.equal(lootWithGap([2, 7, 9], 0), 18);
console.log('Solution 18: all tests passed');
```

**Approach:** The state is the next house that may be robbed. Skipping moves one house on; taking adds the loot and jumps over the `gap` blocked houses. `Math.max` keeps the better option. The gap is fixed for a call, so it need not be in the key.

**Dry run ([4, 1, 1, 9], gap 2):**

| Step | state | skip / take | stored |
|---|---|---|---|
| 1 | bestFrom(3) | skip 0; take 9 | 3: 9 |
| 2 | bestFrom(2) | skip 9; take 1 + 0 | 2: 9 |
| 3 | bestFrom(1) | skip 9; take 1 + bestFrom(4) = 1 | 1: 9 |
| 4 | bestFrom(0) | skip 9; take 4 + bestFrom(3) = 13 | 0: 13 |

**Time complexity:** O(n) with `n` the number of houses.

**Space complexity:** O(n) auxiliary.

**Edge cases:** No houses give 0; `gap = 0` takes every house.

**Additional test:** `lootWithGap([], 3)` is `0`, and `[2, 7, 9]` with gap 0 gives 18.

### Solution 19: Notebook as an Array

```js
const assert = require('node:assert/strict');

function stairRoutesArray(steps) {
  const notebook = new Array(steps + 1).fill(-1); // -1 means "not computed yet"

  function ways(left) {
    if (left < 2) {
      return 1;
    }
    if (notebook[left] !== -1) {
      return notebook[left];
    }
    notebook[left] = ways(left - 1) + ways(left - 2);
    return notebook[left];
  }

  return ways(steps);
}

assert.equal(stairRoutesArray(10), 89);
assert.equal(stairRoutesArray(40), 165580141);
assert.equal(stairRoutesArray(0), 1);
assert.equal(stairRoutesArray(1), 1); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** When the state is a whole number from 0 to `steps`, an array indexed by the state is a simple cache. The marker `-1` can never be a real count, and we compare with `!==`, so the check works even if a legitimate answer were 0.

**Dry run (steps = 4):**

| Step | call | notebook after |
|---|---|---|
| 1 | ways(2) = ways(1) + ways(0) = 2 | `[-1, -1, 2, -1, -1]` |
| 2 | ways(3) = ways(2) + ways(1) = 3 | `[-1, -1, 2, 3, -1]` |
| 3 | ways(4) = ways(3) + ways(2) (hit) = 5 | `[-1, -1, 2, 3, 5]` |

**Time complexity:** O(steps).

**Space complexity:** O(steps) for the array and the recursion.

**Edge cases:** `steps = 0` makes an array of length 1 and returns 1 from the base case.

**Additional test:** `stairRoutesArray(1)` is `1`.

### Solution 20: Fix the Cache Shared Across Settings

```js
const assert = require('node:assert/strict');

function stairWaysLimit(steps, maxStep) {
  const memo = new Map(); // fresh for every call, because maxStep may differ

  function ways(left) {
    if (left === 0) {
      return 1;
    }
    if (memo.has(left)) {
      return memo.get(left);
    }
    let total = 0;
    for (let size = 1; size <= maxStep && size <= left; size += 1) {
      total += ways(left - size);
    }
    memo.set(left, total);
    return total;
  }

  return ways(steps);
}

assert.equal(stairWaysLimit(5, 2), 8);
assert.equal(stairWaysLimit(5, 3), 13);
assert.equal(stairWaysLimit(10, 2), 89);
assert.equal(stairWaysLimit(10, 4), 401); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** The answer for `left` depends on `maxStep` as well, so the notebook is valid only for one `maxStep`. The simplest repair is a new `Map` per top-level call. The other repair is a key like `` `${left},${maxStep}` ``; it works too, but wastes memory on settings that will not return.

**Dry run (two calls):**

| Step | call | memo for `left = 5` |
|---|---|---|
| 1 | stairWaysLimit(5, 2) | 8 (fresh `Map`) |
| 2 | stairWaysLimit(5, 3) | new `Map`, computes 13 |
| 3 | buggy version | reads the old 8 |

**Time complexity:** O(steps x maxStep): `steps` states, a loop of up to `maxStep` per state.

**Space complexity:** O(steps) auxiliary per call.

**Edge cases:** `steps = 0` returns 1.

**Additional test:** `stairWaysLimit(10, 4)` is `401`.

### Solution 21: Coin Combinations With a Notebook

```js
const assert = require('node:assert/strict');

function coinCombinations(amount, coins) {
  const memo = new Map();

  function count(left, index) {
    if (left === 0) {
      return 1;
    }
    if (left < 0 || index === coins.length) {
      return 0;
    }
    const key = left + ',' + index;
    if (memo.has(key)) {
      return memo.get(key);
    }
    const answer = count(left - coins[index], index) + count(left, index + 1);
    memo.set(key, answer);
    return answer;
  }

  return count(amount, 0);
}

assert.equal(coinCombinations(5, [1, 2, 5]), 4);
assert.equal(coinCombinations(3, [2]), 0);
assert.equal(coinCombinations(0, []), 1);
assert.equal(coinCombinations(100, [1, 5, 10, 25, 50]), 292); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** Fixing the coin order stops `1+2` and `2+1` being counted twice. At each state the options are "pay with this coin again" (same index) or "never use this coin again" (next index). The answers add. The state is two facts, so the key joins both.

**Dry run (4, [1, 2]):**

| Step | state `(left, index)` | computation | value |
|---|---|---|---|
| 1 | (1, 0) | (0, 0) + (1, 1) = 1 + 0 | 1 |
| 2 | (2, 1) | (0, 1) + (2, 2) = 1 + 0 | 1 |
| 3 | (2, 0) | (1, 0) + (2, 1) | 2 |
| 4 | (3, 1) | (1, 1) + (3, 2) | 0 |
| 5 | (3, 0) | (2, 0) + (3, 1) | 2 |
| 6 | (4, 0) | (3, 0) + (4, 1); (4, 1) is (2, 1) (hit) = 1 | 3 |

**Time complexity:** O(amount x coins.length): that many states, two additions each.

**Space complexity:** O(amount x coins.length) auxiliary for the cache.

**Edge cases:** Amount 0 returns 1 even with no coins.

**Additional test:** Paying 100 with US-style coins gives 292.

### Solution 22: Fewest Coins by Trying Every Coin

```js
const assert = require('node:assert/strict');

function fewestCoins(amount, coins) {
  const memo = new Map();

  function best(left) {
    if (left === 0) {
      return 0;
    }
    if (left < 0) {
      return Infinity; // cannot overpay
    }
    if (memo.has(left)) {
      return memo.get(left);
    }
    let answer = Infinity;
    for (const coin of coins) {
      answer = Math.min(answer, 1 + best(left - coin));
    }
    memo.set(left, answer);
    return answer;
  }

  const result = best(amount);
  return result === Infinity ? -1 : result;
}

assert.equal(fewestCoins(11, [1, 2, 5]), 3);
assert.equal(fewestCoins(6, [1, 3, 4]), 2);
assert.equal(fewestCoins(3, [2]), -1);
assert.equal(fewestCoins(0, [5]), 0); // additional test
assert.equal(fewestCoins(1000, [1, 7, 13]), 82);
console.log('Solution 22: all tests passed');
```

**Approach:** State: the amount left. We try each coin as the next payment and keep the smallest count. `Infinity` stands for "impossible": adding 1 to it stays `Infinity` and `Math.min` never prefers it, so no special case is needed until the end. Greedy fails here because the biggest coin is not always part of the best answer.

**Dry run (6, [1, 3, 4]):**

| Step | state | options | stored |
|---|---|---|---|
| 1 | best(1) | 1 + best(0) | 1 |
| 2 | best(2) | 1 + best(1) | 2 |
| 3 | best(3) | min(1 + best(2), 1 + best(0), ...) | 1 |
| 4 | best(4) | 1 + best(0) via coin 4 | 1 |
| 5 | best(5) | min(1 + best(4), 1 + best(2), 1 + best(1)) | 2 |
| 6 | best(6) | min(1 + best(5), 1 + best(3), 1 + best(2)) | 2 |

**Time complexity:** O(amount x number of coins): `amount` states, a loop over the coins in each.

**Space complexity:** O(amount) auxiliary: cache plus recursion depth up to `amount`.

**Edge cases:** Amount 0 needs 0 coins; an unreachable amount gives `-1`.

**Additional test:** 1000 with coins 1, 7, 13 needs 82 coins.

### Solution 23: Decode the Digits

```js
const assert = require('node:assert/strict');

function decodeWays(digits) {
  const memo = new Map();

  function ways(index) {
    if (index === digits.length) {
      return 1; // used every digit: one complete decoding
    }
    if (digits[index] === '0') {
      return 0; // a group cannot start with 0
    }
    if (memo.has(index)) {
      return memo.get(index);
    }
    let answer = ways(index + 1);
    if (index + 1 < digits.length && Number(digits.slice(index, index + 2)) <= 26) {
      answer += ways(index + 2);
    }
    memo.set(index, answer);
    return answer;
  }

  return ways(0);
}

assert.equal(decodeWays('226'), 3);
assert.equal(decodeWays('06'), 0);
assert.equal(decodeWays('10'), 1);
assert.equal(decodeWays(''), 1); // additional test
assert.equal(decodeWays('1'.repeat(40)), 165580141);
console.log('Solution 23: all tests passed');
```

**Approach:** The state is the index where unread digits start. A single digit `1` to `9` can always be a group; two digits form a group when the number is at most 26 (the leading digit is not 0, because we already rejected `'0'`). The counts of the two options add.

**Dry run ('226'):**

| Step | state | computation | stored |
|---|---|---|---|
| 1 | ways(3) | end of text | 1 (base) |
| 2 | ways(2) | `'6'` alone: ways(3) = 1; no second digit | 1 |
| 3 | ways(1) | `'2'`: ways(2) = 1; `'26'` fits: ways(3) = 1 | 2 |
| 4 | ways(0) | `'2'`: ways(1) = 2; `'22'` fits: ways(2) (hit) = 1 | 3 |

**Time complexity:** O(n) with `n = digits.length`: `n` states, O(1) work each.

**Space complexity:** O(n) auxiliary.

**Edge cases:** A `'0'` that is not part of `10` or `20` makes the whole answer 0; the empty string has one decoding.

**Additional test:** Forty `'1'` characters give 165,580,141.

### Solution 24: Can the Text Be Cut Into Words

```js
const assert = require('node:assert/strict');

function canCutIntoWords(text, words) {
  const memo = new Map();

  function canCut(start) {
    if (start === text.length) {
      return true;
    }
    if (memo.has(start)) {
      return memo.get(start); // also finds cached false answers
    }
    let answer = false;
    for (const word of words) {
      if (text.startsWith(word, start) && canCut(start + word.length)) {
        answer = true;
        break;
      }
    }
    memo.set(start, answer);
    return answer;
  }

  return canCut(0);
}

assert.equal(canCutIntoWords('applepenapple', ['apple', 'pen']), true);
assert.equal(canCutIntoWords('catsandog', ['cats', 'dog', 'sand', 'and', 'cat']), false);
assert.equal(canCutIntoWords('', ['a']), true);
assert.equal(canCutIntoWords('a'.repeat(60) + 'b', ['a', 'aa']), false); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** State: the start position of the text not yet matched. At a position we try every word that fits there and recurse after it. `has` matters because `false` is a real answer. Without the cache, the long `aaa...b` input would try about `1.6^60` cuts, each failing at the final `b`.

**Dry run ('applepenapple'):**

| Step | state | action | stored |
|---|---|---|---|
| 1 | canCut(13) | end of text | true (base) |
| 2 | canCut(8) | `apple` fits, canCut(13) | true |
| 3 | canCut(5) | `pen` fits (after `apple` fails to fit), canCut(8) | true |
| 4 | canCut(0) | `apple` fits, canCut(5) | true |

**Time complexity:** O(n x w x m): `n` positions, `w` words, and `m` the word length to compare (`n = text.length`).

**Space complexity:** O(n) auxiliary.

**Edge cases:** The empty text returns `true`; no words and non-empty text returns `false`.

**Additional test:** `'a'` x 60 followed by `'b'` is `false` quickly.

### Solution 25: Total Reachable by Some Subset

```js
const assert = require('node:assert/strict');

function subsetReachesTotal(numbers, target) {
  const memo = new Map();

  function can(index, left) {
    if (left === 0) {
      return true;
    }
    if (index === numbers.length || left < 0) {
      return false;
    }
    const key = index + ',' + left;
    if (memo.has(key)) {
      return memo.get(key);
    }
    const answer = can(index + 1, left) || can(index + 1, left - numbers[index]);
    memo.set(key, answer);
    return answer;
  }

  return can(0, target);
}

assert.equal(subsetReachesTotal([3, 34, 4, 12, 5, 2], 9), true);
assert.equal(subsetReachesTotal([3, 34, 4, 12, 5, 2], 30), false);
assert.equal(subsetReachesTotal([], 0), true);
assert.equal(subsetReachesTotal([7, 7, 7], 15), false); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** Two facts decide the answer: the index and the amount still needed. Needing 0 is success whatever remains; running out of numbers or overshooting is failure. `||` stops at the first success. Numbers are positive, so `left < 0` can be rejected at once.

**Dry run ([3, 4, 5], target 9):**

| Step | state `(index, left)` | result |
|---|---|---|
| 1 | (2, 9): 5 cannot reach 9 | false |
| 2 | (2, 5): take 5, left becomes 0 | true |
| 3 | (1, 9): skip gives (2, 9) false, take gives (2, 5) true | true |
| 4 | (0, 9): skip gives (1, 9) true | true |

**Time complexity:** O(n x target): at most that many states, O(1) work each, `n = numbers.length`.

**Space complexity:** O(n x target) auxiliary for the cache.

**Edge cases:** Target 0 is always `true`; an empty list with a positive target is `false`.

**Additional test:** `[7, 7, 7]` cannot make 15 (only 0, 7, 14, 21).

### Solution 26: Reach the Target With Plus and Minus

```js
const assert = require('node:assert/strict');

function countSignWays(numbers, target) {
  const memo = new Map();

  function ways(index, sum) {
    if (index === numbers.length) {
      return sum === target ? 1 : 0;
    }
    const key = index + ',' + sum;
    if (memo.has(key)) {
      return memo.get(key);
    }
    const answer = ways(index + 1, sum + numbers[index]) + ways(index + 1, sum - numbers[index]);
    memo.set(key, answer);
    return answer;
  }

  return ways(0, 0);
}

assert.equal(countSignWays([1, 1, 1, 1, 1], 3), 5);
assert.equal(countSignWays([1, 2, 3], 6), 1);
assert.equal(countSignWays([5], 3), 0);
assert.equal(countSignWays(new Array(30).fill(1), 0), 155117520); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** After deciding the first `index` signs, only the running sum matters for the future. Two different sign choices that reach the same sum at the same index share a state. With 30 ones, `2^30` choices collapse to at most `30 x 61` states.

**Dry run ([1, 2, 1], target 2):**

| Step | state `(index, sum)` | result |
|---|---|---|
| 1 | (2, 3): +1 gives 4, -1 gives 2 (target) | 1 |
| 2 | (1, 1): +2 gives (2, 3); -2 gives (2, -1) = 0 | 1 |
| 3 | (2, 1): +1 gives 2 (target), -1 gives 0 | 1 |
| 4 | (1, -1): +2 gives (2, 1) = 1; -2 gives (2, -3) = 0 | 1 |
| 5 | (0, 0): (1, 1) + (1, -1) | 2 |

**Time complexity:** O(n x S) states, where `n = numbers.length` and `S` is the largest total (sum of the numbers) times 2 + 1.

**Space complexity:** O(n x S) auxiliary for the cache.

**Edge cases:** Zeros double the count (`+0` and `-0` are different choices); an empty list gives 1 only if the target is 0.

**Additional test:** Thirty ones with target 0 give 155,117,520.

### Solution 27: Rob a Circle of Houses

```js
const assert = require('node:assert/strict');

function lootOnCircle(houses) {
  if (houses.length === 0) {
    return 0;
  }
  if (houses.length === 1) {
    return houses[0];
  }

  // Best loot from a straight row of houses[low..high]; each row gets its own cache.
  function lootOnRow(low, high) {
    const memo = new Map();

    function bestFrom(index) {
      if (index > high) {
        return 0;
      }
      if (memo.has(index)) {
        return memo.get(index);
      }
      const answer = Math.max(bestFrom(index + 1), houses[index] + bestFrom(index + 2));
      memo.set(index, answer);
      return answer;
    }

    return bestFrom(low);
  }

  return Math.max(lootOnRow(0, houses.length - 2), lootOnRow(1, houses.length - 1));
}

assert.equal(lootOnCircle([2, 3, 2]), 3);
assert.equal(lootOnCircle([1, 2, 3, 1]), 4);
assert.equal(lootOnCircle([5]), 5);
assert.equal(lootOnCircle([]), 0); // additional test
assert.equal(lootOnCircle([200, 3, 140, 20, 10]), 340);
console.log('Solution 27: all tests passed');
```

**Approach:** The first and last houses cannot both be robbed. Any good plan leaves out at least one of them, so the best plan is the better of "row without the last house" and "row without the first house". Each row recursion has a different end (`high`), so each gets its own `Map`.

**Dry run ([2, 3, 2]):**

| Step | row | computation | result |
|---|---|---|---|
| 1 | `lootOnRow(0, 1)`: houses 2, 3 | max(skip 2 = 3, take 2 + 0) | 3 |
| 2 | `lootOnRow(1, 2)`: houses 3, 2 | max(skip = 2, take 3 + 0) | 3 |
| 3 | answer | max(3, 3) | 3 |

**Time complexity:** O(n) with `n = houses.length`: two rows of about `n` states.

**Space complexity:** O(n) auxiliary.

**Edge cases:** Zero or one house must be handled before building the rows.

**Additional test:** `[200, 3, 140, 20, 10]` gives 340 (200 + 140).

### Solution 28: Cheapest Grid Walk

```js
const assert = require('node:assert/strict');

function cheapestGridWalk(grid) {
  const rows = grid.length;
  const cols = grid[0].length;
  const memo = new Map();

  function costFrom(row, col) {
    if (row === rows - 1 && col === cols - 1) {
      return grid[row][col];
    }
    const key = row + ',' + col;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let cheapestNext = Infinity;
    if (row + 1 < rows) {
      cheapestNext = Math.min(cheapestNext, costFrom(row + 1, col));
    }
    if (col + 1 < cols) {
      cheapestNext = Math.min(cheapestNext, costFrom(row, col + 1));
    }
    const answer = grid[row][col] + cheapestNext;
    memo.set(key, answer);
    return answer;
  }

  return costFrom(0, 0);
}

assert.equal(cheapestGridWalk([[1, 3, 1], [1, 5, 1], [4, 2, 1]]), 7);
assert.equal(cheapestGridWalk([[5]]), 5);
assert.equal(cheapestGridWalk([[1, 2, 3]]), 6);
assert.equal(cheapestGridWalk([[1, 2], [1, 1]]), 3); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** State: the cell. The cost still to pay from a cell is its own cost plus the cheaper of the moves that stay inside the grid. Edge cells have one move, so the `if` guards leave `Infinity` out of the `Math.min`.

**Dry run (the 3 by 3 example, cheapest costs from each cell):**

| Step | cell | computation | value |
|---|---|---|---|
| 1 | (2, 2) | the last cell | 1 |
| 2 | (2, 1) and (1, 2) | 2 + 1 and 1 + 1 | 3, 2 |
| 3 | (1, 1) | 5 + min(3, 2) | 7 |
| 4 | (2, 0) and (1, 0) | 4 + 3; 1 + min(7, 7) | 7, 8 |
| 5 | (0, 2) and (0, 1) | 1 + 2; 3 + min(7, 3) | 3, 6 |
| 6 | (0, 0) | 1 + min(8, 6) | 7 |

**Time complexity:** O(rows x cols): one state per cell.

**Space complexity:** O(rows x cols) auxiliary; the depth is `rows + cols`.

**Edge cases:** A single cell returns its own cost; one row or one column has a single route.

**Additional test:** `[[1, 2], [1, 1]]` gives 3 (down, right).

### Solution 29: Shortest Common Supersequence Length

```js
const assert = require('node:assert/strict');

function supersequenceLength(first, second) {
  const memo = new Map();

  function shortest(i, j) {
    if (i === first.length) {
      return second.length - j; // write the rest of second
    }
    if (j === second.length) {
      return first.length - i;
    }
    const key = i + ',' + j;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let answer;
    if (first[i] === second[j]) {
      answer = 1 + shortest(i + 1, j + 1);
    } else {
      answer = 1 + Math.min(shortest(i + 1, j), shortest(i, j + 1));
    }
    memo.set(key, answer);
    return answer;
  }

  return shortest(0, 0);
}

assert.equal(supersequenceLength('abac', 'cab'), 5);
assert.equal(supersequenceLength('', 'abc'), 3);
assert.equal(supersequenceLength('abc', 'def'), 6);
assert.equal(supersequenceLength('abc', 'abc'), 3); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** State: how many letters of each string are covered. Equal letters are written once. Different letters force us to write one of them next, and we try both. When a string is used up the other string's remaining letters are all still needed.

**Dry run ('ab', 'ba'):**

| Step | state `(i, j)` | computation | value |
|---|---|---|---|
| 1 | (1, 0): `b` against `b` | 1 + shortest(2, 1) = 1 + 1 | 2 |
| 2 | (0, 1): `a` against `a` | 1 + shortest(1, 2) = 1 + 1 | 2 |
| 3 | (0, 0): `a` against `b` differ | 1 + min(2, 2) | 3 |

**Time complexity:** O(a x b) with `a`, `b` the string lengths.

**Space complexity:** O(a x b) auxiliary for the cache; depth `a + b`.

**Edge cases:** An empty string returns the length of the other.

**Additional test:** Equal strings give their own length.

### Solution 30: Split Into Two Equal Halves

```js
const assert = require('node:assert/strict');

function canSplitEqually(numbers) {
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  if (total % 2 !== 0) {
    return false;
  }
  const memo = new Map();

  function can(index, left) {
    if (left === 0) {
      return true;
    }
    if (index === numbers.length || left < 0) {
      return false;
    }
    const key = index + ',' + left;
    if (memo.has(key)) {
      return memo.get(key);
    }
    const answer = can(index + 1, left) || can(index + 1, left - numbers[index]);
    memo.set(key, answer);
    return answer;
  }

  return can(0, total / 2);
}

assert.equal(canSplitEqually([1, 5, 11, 5]), true);
assert.equal(canSplitEqually([1, 2, 3, 5]), false);
assert.equal(canSplitEqually([]), true);
assert.equal(canSplitEqually([2, 2]), true); // additional test
assert.equal(canSplitEqually([3]), false);
console.log('Solution 30: all tests passed');
```

**Approach:** Two equal groups each add up to half of the total, so the total must be even. If one group adds up to half, the leftover numbers add up to the other half. That turns the question into subset sum (Problem 25) with target `total / 2`.

**Dry run ([1, 5, 11, 5]):**

| Step | state `(index, left)` | result |
|---|---|---|
| 1 | total 22 is even, target 11 | start `can(0, 11)` |
| 2 | (3, 11): 5 is too small | false |
| 3 | (2, 11): take 11, left becomes 0 | true |
| 4 | (1, 11): skip 5, reaches (2, 11) | true |
| 5 | (0, 11): skip 1, reaches (1, 11) | true |

**Time complexity:** O(n x total), `n = numbers.length`: states are `(index, left)`.

**Space complexity:** O(n x total) auxiliary.

**Edge cases:** An empty list has total 0, and `can(0, 0)` is `true`.

**Additional test:** `[2, 2]` splits into `[2]` and `[2]`; `[3]` has an odd total.

### Solution 31: Fewest Edits Between Words

```js
const assert = require('node:assert/strict');

function fewestEdits(from, to) {
  const memo = new Map();

  function distance(i, j) {
    if (i === from.length) {
      return to.length - j; // insert the rest of `to`
    }
    if (j === to.length) {
      return from.length - i; // delete the rest of `from`
    }
    const key = i + ',' + j;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let answer;
    if (from[i] === to[j]) {
      answer = distance(i + 1, j + 1);
    } else {
      const insert = distance(i, j + 1);
      const remove = distance(i + 1, j);
      const replace = distance(i + 1, j + 1);
      answer = 1 + Math.min(insert, remove, replace);
    }
    memo.set(key, answer);
    return answer;
  }

  return distance(0, 0);
}

assert.equal(fewestEdits('kitten', 'sitting'), 3);
assert.equal(fewestEdits('', 'abc'), 3);
assert.equal(fewestEdits('same', 'same'), 0);
assert.equal(fewestEdits('intention', 'execution'), 5); // additional test
console.log('Solution 31: all tests passed');
```

**Approach:** State: `(i, j)`, the letters of each word already dealt with. Equal letters cost nothing. Otherwise one edit is spent and we choose among inserting `to[j]`, deleting `from[i]` or replacing it. When one word is exhausted, the rest of the other is all inserts or deletes.

**Dry run ('ab' to 'ba'):**

| Step | state `(i, j)` | computation | value |
|---|---|---|---|
| 1 | (0, 1): `a` against `a` | equal, distance(1, 2) = 1 | 1 |
| 2 | (1, 0): `b` against `b` | equal, distance(2, 1) = 1 | 1 |
| 3 | (1, 1): `b` against `a` | 1 + min(1, 1, 0) | 1 |
| 4 | (0, 0): `a` against `b` | 1 + min(1, 1, 1) | 2 |

**Time complexity:** O(a x b) with `a`, `b` the lengths: that many states, three options each.

**Space complexity:** O(a x b) auxiliary for the cache.

**Edge cases:** Empty strings need only inserts or only deletes.

**Additional test:** `'intention'` to `'execution'` needs 5.

### Solution 32: Count Number Partitions

```js
const assert = require('node:assert/strict');

function countPartitions(n) {
  const memo = new Map();

  function count(left, largest) {
    if (left === 0) {
      return 1;
    }
    if (largest === 0) {
      return 0;
    }
    const key = left + ',' + largest;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let answer = count(left, largest - 1); // never use `largest`
    if (largest <= left) {
      answer += count(left - largest, largest); // use it once, and maybe again
    }
    memo.set(key, answer);
    return answer;
  }

  return count(n, n);
}

assert.equal(countPartitions(4), 5);
assert.equal(countPartitions(10), 42);
assert.equal(countPartitions(0), 1);
assert.equal(countPartitions(50), 204226); // additional test
assert.equal(countPartitions(100), 190569292);
console.log('Solution 32: all tests passed');
```

**Approach:** A partition is a list of parts in decreasing order. At each state we either stop using the current largest part (lower the limit by 1) or use it and stay at the same limit, so parts never increase and no order is counted twice. The state is two facts: the amount left and the limit.

**Dry run (n = 4, `count(4, m)` by limit):**

| Step | state | computation | value |
|---|---|---|---|
| 1 | (4, 1) | (4, 0) + (3, 1): only 1+1+1+1 | 1 |
| 2 | (4, 2) | (4, 1) + (2, 2) = 1 + 2 | 3 |
| 3 | (4, 3) | (4, 2) + (1, 3) = 3 + 1 | 4 |
| 4 | (4, 4) | (4, 3) + (0, 4) = 4 + 1 | 5 |

**Time complexity:** O(n^2): about `n x n` states, O(1) work each.

**Space complexity:** O(n^2) auxiliary for the cache; depth up to 2n.

**Edge cases:** `n = 0` has one partition (the empty sum).

**Additional test:** `n = 50` gives 204,226; `n = 100` gives 190,569,292.

### Solution 33: Win or Lose a Stone Pile

```js
const assert = require('node:assert/strict');

function canWinPile(stones, moves) {
  const memo = new Map();

  function wins(left) {
    if (memo.has(left)) {
      return memo.get(left);
    }
    let answer = false; // with no legal move the player loses
    for (const move of moves) {
      if (move <= left && !wins(left - move)) {
        answer = true; // this move leaves the opponent in a losing position
        break;
      }
    }
    memo.set(left, answer);
    return answer;
  }

  return wins(stones);
}

assert.equal(canWinPile(4, [1, 2, 3]), false);
assert.equal(canWinPile(5, [1, 2, 3]), true);
assert.equal(canWinPile(0, [1, 2, 3]), false);
assert.equal(canWinPile(10, [1, 3, 4]), true); // additional test
assert.equal(canWinPile(7, [2, 5]), false);
console.log('Solution 33: all tests passed');
```

**Approach:** The state is the pile size. A position is winning if at least one move leads to a losing position for the opponent. A position with no legal move is losing: the loop finds nothing and the answer stays `false`. The same size always has the same outcome, no matter who is to move, so the cache applies. `false` results must be stored too.

**Dry run (moves 1, 2, 3):**

| Step | pile | moves tried | result |
|---|---|---|---|
| 1 | 0 | none legal | lose |
| 2 | 1 | take 1, leaves 0 (lose) | win |
| 3 | 2 | take 1 leaves 1 (win); take 2 leaves 0 | win |
| 4 | 3 | take 3 leaves 0 | win |
| 5 | 4 | leaves 3, 2, 1: all winning for the opponent | lose |
| 6 | 5 | take 1 leaves 4 (lose) | win |

**Time complexity:** O(stones x moves.length): one state per pile size, a loop over the moves.

**Space complexity:** O(stones) auxiliary: cache plus recursion depth.

**Edge cases:** An empty pile is a loss; a move larger than the pile is skipped.

**Additional test:** `canWinPile(10, [1, 3, 4])` is `true`.

### Solution 34: Pick From Either End Duel

```js
const assert = require('node:assert/strict');

function bestLead(values) {
  const memo = new Map();

  // Best lead for the player to move when only values[left..right] remain.
  function lead(left, right) {
    if (left > right) {
      return 0;
    }
    const key = left + ',' + right;
    if (memo.has(key)) {
      return memo.get(key);
    }
    const takeLeft = values[left] - lead(left + 1, right);
    const takeRight = values[right] - lead(left, right - 1);
    const answer = Math.max(takeLeft, takeRight);
    memo.set(key, answer);
    return answer;
  }

  return lead(0, values.length - 1);
}

assert.equal(bestLead([1, 5, 2]), -2);
assert.equal(bestLead([1, 5, 233, 7]), 222);
assert.equal(bestLead([4]), 4);
assert.equal(bestLead([]), 0); // additional test
assert.equal(bestLead([5, 3]), 2);
console.log('Solution 34: all tests passed');
```

**Approach:** The state is the interval still in play. After taking an end, the opponent becomes the player to move in the smaller interval and gets *their* best lead there, so we subtract it from what we gained. Both players use the same function, which is why one state describes whoever moves next.

**Dry run ([1, 5, 2]):**

| Step | state | computation | value |
|---|---|---|---|
| 1 | (0, 0), (1, 1), (2, 2) | single values | 1, 5, 2 |
| 2 | (0, 1) | max(1 - 5, 5 - 1) | 4 |
| 3 | (1, 2) | max(5 - 2, 2 - 5) | 3 |
| 4 | (0, 2) | max(1 - lead(1, 2), 2 - lead(0, 1)) = max(-2, -2) | -2 |

**Time complexity:** O(n^2) with `n = values.length`: one state per interval, O(1) work.

**Space complexity:** O(n^2) auxiliary; depth `n`.

**Edge cases:** An empty row gives 0; a single value goes to the first player.

**Additional test:** `[5, 3]` gives 2.

### Solution 35: Pack the Backpack

```js
const assert = require('node:assert/strict');

function bestPackedValue(weights, values, capacity) {
  const memo = new Map();

  function best(index, room) {
    if (index === weights.length) {
      return 0;
    }
    const key = index + ',' + room;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let answer = best(index + 1, room); // leave the item
    if (weights[index] <= room) {
      const take = values[index] + best(index + 1, room - weights[index]);
      answer = Math.max(answer, take);
    }
    memo.set(key, answer);
    return answer;
  }

  return best(0, capacity);
}

assert.equal(bestPackedValue([1, 3, 4, 5], [1, 4, 5, 7], 7), 9);
assert.equal(bestPackedValue([10, 20, 30], [60, 100, 120], 50), 220);
assert.equal(bestPackedValue([2], [9], 1), 0);
assert.equal(bestPackedValue([], [], 10), 0); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** The state has two facts: the item being considered and the room left. For each item the options are "leave it" and "take it, if it fits". `Math.max` picks the better. Items are used at most once because taking moves on to the next index.

**Dry run (weights [2, 3], values [3, 4], capacity 4):**

| Step | state `(index, room)` | computation | value |
|---|---|---|---|
| 1 | (1, 4) | leave 0; take 4 + best(2, 1) | 4 |
| 2 | (1, 2) | leave 0; 3 > 2 cannot take | 0 |
| 3 | (0, 4) | leave: 4; take 3 + best(1, 2) = 3 | 4 |

**Time complexity:** O(n x capacity) with `n` the number of items: one state per `(index, room)`.

**Space complexity:** O(n x capacity) auxiliary.

**Edge cases:** An item heavier than the room can never be taken; no items gives 0.

**Additional test:** An empty backpack list gives 0.

### Solution 36: Best Price for a Cut Rod

```js
const assert = require('node:assert/strict');

function bestRodPrice(prices, length) {
  const memo = new Map();

  function best(left) {
    if (left === 0) {
      return 0;
    }
    if (memo.has(left)) {
      return memo.get(left);
    }
    let answer = 0;
    for (let size = 1; size <= left && size <= prices.length; size += 1) {
      answer = Math.max(answer, prices[size - 1] + best(left - size));
    }
    memo.set(left, answer);
    return answer;
  }

  return best(length);
}

const prices = [1, 5, 8, 9, 10, 17, 17, 20];
assert.equal(bestRodPrice(prices, 8), 22);
assert.equal(bestRodPrice([3, 5], 6), 18);
assert.equal(bestRodPrice([1, 5, 8, 9], 0), 0);
assert.equal(bestRodPrice(prices, 7), 18); // additional test
console.log('Solution 36: all tests passed');
```

**Approach:** State: the length still unsold. Choose the size of the first piece, collect its price, and solve what remains with the same rule. Pieces may repeat because the remaining rod is solved with the same size options. The maximum over first-piece sizes is the answer.

**Dry run (prices [1, 5, 8, 9], length 4):**

| Step | state | options | value |
|---|---|---|---|
| 1 | best(1) | 1 + best(0) | 1 |
| 2 | best(2) | 1 + best(1) = 2; 5 + best(0) = 5 | 5 |
| 3 | best(3) | 1 + 5 = 6; 5 + 1 = 6; 8 | 8 |
| 4 | best(4) | 1 + 8 = 9; 5 + 5 = 10; 8 + 1 = 9; 9 | 10 |

**Time complexity:** O(length x prices.length): one state per length, a loop over piece sizes.

**Space complexity:** O(length) auxiliary.

**Edge cases:** Length 0 earns 0; piece sizes beyond `prices.length` are not allowed.

**Additional test:** Length 7 earns 18 (1 + 6).

### Solution 37: Longest Palindromic Subsequence

```js
const assert = require('node:assert/strict');

function longestPalindromicSubsequence(text) {
  const memo = new Map();

  function best(left, right) {
    if (left > right) {
      return 0;
    }
    if (left === right) {
      return 1;
    }
    const key = left + ',' + right;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let answer;
    if (text[left] === text[right]) {
      answer = 2 + best(left + 1, right - 1);
    } else {
      answer = Math.max(best(left + 1, right), best(left, right - 1));
    }
    memo.set(key, answer);
    return answer;
  }

  return best(0, text.length - 1);
}

assert.equal(longestPalindromicSubsequence('bbbab'), 4);
assert.equal(longestPalindromicSubsequence('cbbd'), 2);
assert.equal(longestPalindromicSubsequence(''), 0);
assert.equal(longestPalindromicSubsequence('abcba'), 5); // additional test
assert.equal(longestPalindromicSubsequence('abcd'), 1);
console.log('Solution 37: all tests passed');
```

**Approach:** State: the interval still in play. If both ends are equal letters, use both and look inside. If not, at least one end is unused, so try dropping each. One letter is a palindrome of length 1 and an empty interval has length 0.

**Dry run ('cbbd'):**

| Step | state `(l, r)` | computation | value |
|---|---|---|---|
| 1 | (1, 2): `b`, `b` | 2 + best(2, 1) = 2 + 0 | 2 |
| 2 | (0, 1): `c`, `b` | max(best(1, 1), best(0, 0)) | 1 |
| 3 | (0, 2): `c`, `b` | max(best(1, 2), best(0, 1)) | 2 |
| 4 | (2, 3): `b`, `d` | max(1, 1) | 1 |
| 5 | (1, 3): `b`, `d` | max(best(2, 3), best(1, 2)) | 2 |
| 6 | (0, 3): `c`, `d` | max(best(1, 3), best(0, 2)) | 2 |

**Time complexity:** O(n^2) with `n = text.length`.

**Space complexity:** O(n^2) auxiliary for the cache; depth `n`.

**Edge cases:** Empty text gives 0.

**Additional test:** `'abcba'` is itself a palindrome (5); `'abcd'` gives 1.

### Solution 38: Check an Interleaving

```js
const assert = require('node:assert/strict');

function isInterleaving(first, second, mixed) {
  if (first.length + second.length !== mixed.length) {
    return false;
  }
  const memo = new Map();

  function ok(i, j) {
    if (i + j === mixed.length) {
      return true;
    }
    const key = i + ',' + j;
    if (memo.has(key)) {
      return memo.get(key);
    }
    const next = mixed[i + j];
    let answer = false;
    if (i < first.length && first[i] === next && ok(i + 1, j)) {
      answer = true;
    } else if (j < second.length && second[j] === next && ok(i, j + 1)) {
      answer = true;
    }
    memo.set(key, answer);
    return answer;
  }

  return ok(0, 0);
}

assert.equal(isInterleaving('aabcc', 'dbbca', 'aadbbcbcac'), true);
assert.equal(isInterleaving('aabcc', 'dbbca', 'aadbbbaccc'), false);
assert.equal(isInterleaving('', '', ''), true);
assert.equal(isInterleaving('a', 'b', 'abc'), false); // additional test
assert.equal(isInterleaving('ab', 'ab', 'aabb'), true);
console.log('Solution 38: all tests passed');
```

**Approach:** After using `i` letters of `first` and `j` of `second`, the next letter of `mixed` is at `i + j`, so two numbers are enough as the state. The next letter must be taken from `first` or from `second`; try both. A wrong length rules the answer out at once.

**Dry run (first `ab`, second `ac`, mixed `aacb`):**

| Step | state `(i, j)` | next letter | action |
|---|---|---|---|
| 1 | (0, 0) | `a` | `first[0]` matches, go to (1, 0) |
| 2 | (1, 0) | `a` | `first[1]` is `b`; `second[0]` matches, go to (1, 1) |
| 3 | (1, 1) | `c` | `second[1]` matches, go to (1, 2) |
| 4 | (1, 2) | `b` | `first[1]` matches, go to (2, 2) |
| 5 | (2, 2) | none | `i + j === 4`: true |

**Time complexity:** O(a x b) with `a`, `b` the lengths of `first` and `second`.

**Space complexity:** O(a x b) auxiliary for the cache.

**Edge cases:** Three empty strings are an interleaving; a length mismatch is not.

**Additional test:** `'ab'`, `'ab'` and `'aabb'` is `true`.

### Solution 39: Count Sentences From a Dictionary

```js
const assert = require('node:assert/strict');

function countSentences(text, words) {
  const memo = new Map();

  function count(start) {
    if (start === text.length) {
      return 1;
    }
    if (memo.has(start)) {
      return memo.get(start);
    }
    let answer = 0;
    for (const word of words) {
      if (text.startsWith(word, start)) {
        answer += count(start + word.length);
      }
    }
    memo.set(start, answer);
    return answer;
  }

  return count(0);
}

assert.equal(countSentences('catsanddog', ['cat', 'cats', 'and', 'sand', 'dog']), 2);
assert.equal(countSentences('abc', []), 0);
assert.equal(countSentences('', ['a']), 1);
assert.equal(countSentences('a'.repeat(40), ['a', 'aa']), 165580141); // additional test
console.log('Solution 39: all tests passed');
```

**Approach:** The state is the start of the uncut text. Each word that fits at the start begins a different family of cuts, so the counts add. The empty remainder is one complete cut. Forty letters have only 41 states, although the number of cuts is over 165 million.

**Dry run ('catsanddog'):**

| Step | state | words that fit | value |
|---|---|---|---|
| 1 | count(10) | end of text | 1 |
| 2 | count(7) | `dog` to count(10) | 1 |
| 3 | count(4) | `and` to count(7) | 1 |
| 4 | count(3) | `sand` to count(7) (hit) | 1 |
| 5 | count(0) | `cat` to count(3) + `cats` to count(4) | 2 |

**Time complexity:** O(n x w x m): `n` positions, `w` words, `m` for comparing a word.

**Space complexity:** O(n) auxiliary.

**Edge cases:** No words and non-empty text gives 0; empty text gives 1.

**Additional test:** Forty `'a'` letters with `'a'`, `'aa'` give 165,580,141 (a Fibonacci number).

### Solution 40: Fence Colouring Count

```js
const assert = require('node:assert/strict');

function fenceWays(posts, colours) {
  const memo = new Map();

  // Ways to paint posts index..posts-1, when the painted part ends in `run` equal colours.
  function paint(index, run) {
    if (index === posts) {
      return 1;
    }
    const key = index + ',' + run;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let answer = (colours - 1) * paint(index + 1, 1); // a different colour
    if (run < 2) {
      answer += paint(index + 1, run + 1); // the same colour again
    }
    memo.set(key, answer);
    return answer;
  }

  return colours * paint(1, 1); // the first post may take any colour
}

assert.equal(fenceWays(3, 2), 6);
assert.equal(fenceWays(4, 3), 66);
assert.equal(fenceWays(3, 1), 0);
assert.equal(fenceWays(1, 3), 3); // additional test
assert.equal(fenceWays(2, 5), 25);
console.log('Solution 40: all tests passed');
```

**Approach:** The next choice depends on how long the current run of one colour is, so the run length is part of the state. A different colour (there are `colours - 1` of them) resets the run to 1; the same colour is allowed only when the run is 1. The first post has `colours` choices and starts a run of 1.

**Dry run (3 posts, 2 colours):**

| Step | state `(index, run)` | computation | value |
|---|---|---|---|
| 1 | (3, 1) and (3, 2) | all posts painted | 1 each |
| 2 | (2, 1) | 1 x paint(3, 1) + paint(3, 2) | 2 |
| 3 | (2, 2) | 1 x paint(3, 1); no same colour | 1 |
| 4 | (1, 1) | 1 x paint(2, 1) + paint(2, 2) = 2 + 1 | 3 |
| 5 | answer | 2 colours x paint(1, 1) | 6 |

**Time complexity:** O(posts): `posts x 2` states, O(1) work each.

**Space complexity:** O(posts) auxiliary.

**Edge cases:** One colour with 3 or more posts gives 0; one post gives `colours`.

**Additional test:** Two posts with 5 colours give 25.

### Solution 41: Burst Balloons for Most Coins

```js
const assert = require('node:assert/strict');

function maxBurstCoins(balloons) {
  const padded = [1, ...balloons, 1];
  const memo = new Map();

  // Most coins from bursting every balloon strictly between padded[left] and padded[right].
  function best(left, right) {
    if (left + 1 >= right) {
      return 0;
    }
    const key = left + ',' + right;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let answer = 0;
    for (let last = left + 1; last < right; last += 1) {
      const coins = padded[left] * padded[last] * padded[right];
      answer = Math.max(answer, best(left, last) + coins + best(last, right));
    }
    memo.set(key, answer);
    return answer;
  }

  return best(0, padded.length - 1);
}

assert.equal(maxBurstCoins([3, 1, 5, 8]), 167);
assert.equal(maxBurstCoins([1, 5]), 10);
assert.equal(maxBurstCoins([]), 0);
assert.equal(maxBurstCoins([7]), 7); // additional test
console.log('Solution 41: all tests passed');
```

**Approach:** If balloon `last` bursts **last** in the range, everything else in the range is already gone, so its neighbours are exactly `padded[left]` and `padded[right]`. The two sides then burst independently, each being a smaller range with the same fixed ends. We try every balloon as the last one and keep the best.

**Dry run ([1, 5], padded 1, 1, 5, 1):**

| Step | state | computation | value |
|---|---|---|---|
| 1 | best(1, 3): balloon 5 between 1 and 1 | 1 x 5 x 1 | 5 |
| 2 | best(0, 2): balloon 1 between 1 and 5 | 1 x 1 x 5 | 5 |
| 3 | best(0, 3), last = index 1 | 0 + 1 x 1 x 1 + best(1, 3) | 6 |
| 4 | best(0, 3), last = index 2 | best(0, 2) + 1 x 5 x 1 + 0 | 10 |
| 5 | best(0, 3) keeps the larger | max(6, 10) | 10 |

**Time complexity:** O(n^3) with `n = balloons.length`: O(n^2) ranges, each trying up to `n` last balloons.

**Space complexity:** O(n^2) auxiliary for the cache.

**Edge cases:** No balloons gives 0 (the padded range is empty).

**Additional test:** A single balloon gives its own value (1 x 7 x 1).

### Solution 42: Match Text With Wildcards

```js
const assert = require('node:assert/strict');

function matchesPattern(text, pattern) {
  const memo = new Map();

  function ok(i, j) {
    if (j === pattern.length) {
      return i === text.length; // pattern used up: text must be too
    }
    const key = i + ',' + j;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let answer;
    if (pattern[j] === '*') {
      answer = ok(i, j + 1) || (i < text.length && ok(i + 1, j));
    } else {
      const sameLetter = pattern[j] === '?' || pattern[j] === text[i];
      answer = i < text.length && sameLetter && ok(i + 1, j + 1);
    }
    memo.set(key, answer);
    return answer;
  }

  return ok(0, 0);
}

assert.equal(matchesPattern('adceb', '*a*b'), true);
assert.equal(matchesPattern('cb', '?a'), false);
assert.equal(matchesPattern('', '*'), true);
assert.equal(matchesPattern('a'.repeat(30) + 'b', '*a*a*a*a*a*c'), false); // additional test
assert.equal(matchesPattern('abc', 'a?c'), true);
console.log('Solution 42: all tests passed');
```

**Approach:** The state is the pair of positions. An ordinary character or `?` must consume exactly one text character. A `*` has two options: match nothing, or swallow one character and stay on the `*`. `||` stops at the first success, and caching `false` stops the many `*` choices from re-exploring the same pairs.

**Dry run ('ab' against 'a*'):**

| Step | state `(i, j)` | action | result |
|---|---|---|---|
| 1 | (0, 0) | `a` matches `a`, go to (1, 1) | |
| 2 | (1, 1) | `*`: try (1, 2) first | |
| 3 | (1, 2) | pattern used up, text not | false |
| 4 | (1, 1) | `*` swallows `b`: (2, 1) | |
| 5 | (2, 1) | `*`: (2, 2) pattern and text used up | true |

**Time complexity:** O(t x p) with `t`, `p` the lengths of text and pattern.

**Space complexity:** O(t x p) auxiliary for the cache.

**Edge cases:** An empty text matches only patterns made of `*`.

**Additional test:** A text of thirty `a` and one `b` fails the pattern quickly, because the pattern needs a `c`.

### Solution 43: Shortest Tour Over Few Towns

```js
const assert = require('node:assert/strict');

function shortestTour(distances) {
  const towns = distances.length;
  if (towns === 1) {
    return 0;
  }
  const allVisited = (1 << towns) - 1;
  const memo = new Map();

  function tour(mask, current) {
    if (mask === allVisited) {
      return distances[current][0]; // go home
    }
    const key = mask + ',' + current;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let answer = Infinity;
    for (let next = 0; next < towns; next += 1) {
      if ((mask & (1 << next)) === 0) {
        answer = Math.min(answer, distances[current][next] + tour(mask | (1 << next), next));
      }
    }
    memo.set(key, answer);
    return answer;
  }

  return tour(1, 0); // only town 0 visited, standing in town 0
}

const four = [[0, 10, 15, 20], [10, 0, 35, 25], [15, 35, 0, 30], [20, 25, 30, 0]];
assert.equal(shortestTour(four), 80);
assert.equal(shortestTour([[0, 5], [5, 0]]), 10);
assert.equal(shortestTour([[0]]), 0);
assert.equal(shortestTour([[0, 1, 9], [1, 0, 2], [9, 2, 0]]), 12); // additional test
console.log('Solution 43: all tests passed');
```

**Approach:** To finish a tour you need to know which towns are done and where you stand. The visited set is stored as a bit pattern in one number, so `(mask, current)` is a small key. `1 << next` is a number with only bit `next` set; `mask | ...` adds the town and `mask & ...` tests it. Plain recursion tries `(n-1)!` orders; the cache keeps only `2^n x n` states.

**Dry run (3 towns, distances 0-1: 1, 1-2: 2, 0-2: 9):**

| Step | state `(mask, current)` | computation | value |
|---|---|---|---|
| 1 | (111, 2) | all visited: back to 0 | 9 |
| 2 | (011, 1) | go to 2: 2 + 9 | 11 |
| 3 | (111, 1) | all visited: back to 0 | 1 |
| 4 | (101, 2) | go to 1: 2 + 1 | 3 |
| 5 | (001, 0) | min(1 + 11, 9 + 3) | 12 |

**Time complexity:** O(2^n x n^2) with `n` towns: `2^n x n` states, a loop of `n` per state.

**Space complexity:** O(2^n x n) auxiliary for the cache.

**Edge cases:** A single town returns 0 before the mask logic.

**Additional test:** The 3-town example gives 12 either way round.

### Solution 44: Fewest Squares That Add Up

```js
const assert = require('node:assert/strict');

function fewestSquares(n) {
  const memo = new Map();

  function best(left) {
    if (left === 0) {
      return 0;
    }
    if (memo.has(left)) {
      return memo.get(left);
    }
    let answer = Infinity;
    for (let root = 1; root * root <= left; root += 1) {
      answer = Math.min(answer, 1 + best(left - root * root));
    }
    memo.set(left, answer);
    return answer;
  }

  return best(n);
}

assert.equal(fewestSquares(12), 3);
assert.equal(fewestSquares(13), 2);
assert.equal(fewestSquares(7), 4);
assert.equal(fewestSquares(0), 0); // additional test
assert.equal(fewestSquares(1999), 4);
console.log('Solution 44: all tests passed');
```

**Approach:** State: the amount still to write as squares. Try each square that fits as the next one, add 1 for it, and keep the smallest result. There is always an answer (the square 1 fits whenever `left >= 1`), so `Infinity` is only the starting value of `Math.min`.

**Dry run (n = 7):**

| Step | state | options | value |
|---|---|---|---|
| 1 | best(1), best(2), best(3) | only 1 fits each time | 1, 2, 3 |
| 2 | best(4) | 1 + best(3) = 4; 1 + best(0) = 1 | 1 |
| 3 | best(5) | 1 + best(4) = 2; 1 + best(1) = 2 | 2 |
| 4 | best(6) | 1 + best(5) = 3; 1 + best(2) = 3 | 3 |
| 5 | best(7) | 1 + best(6) = 4; 1 + best(3) = 4 | 4 |

**Time complexity:** O(n x sqrt(n)): `n` states, a loop of about `sqrt(n)` squares each.

**Space complexity:** O(n) auxiliary; the recursion can be `n` deep, which is why the limit is 2000.

**Edge cases:** `n = 0` needs no squares.

**Additional test:** 1999 needs 4 squares.

### Solution 45: Fewest Cuts Into Palindromes

```js
const assert = require('node:assert/strict');

function fewestPalindromeCuts(text) {
  const memo = new Map();

  function isPalindrome(low, high) {
    while (low < high) {
      if (text[low] !== text[high]) {
        return false;
      }
      low += 1;
      high -= 1;
    }
    return true;
  }

  function cuts(start) {
    if (start >= text.length || isPalindrome(start, text.length - 1)) {
      return 0; // the rest is one piece
    }
    if (memo.has(start)) {
      return memo.get(start);
    }
    let answer = Infinity;
    for (let end = start; end < text.length - 1; end += 1) {
      if (isPalindrome(start, end)) {
        answer = Math.min(answer, 1 + cuts(end + 1));
      }
    }
    memo.set(start, answer);
    return answer;
  }

  return cuts(0);
}

assert.equal(fewestPalindromeCuts('aab'), 1);
assert.equal(fewestPalindromeCuts('abcba'), 0);
assert.equal(fewestPalindromeCuts('abcdef'), 5);
assert.equal(fewestPalindromeCuts(''), 0); // additional test
assert.equal(fewestPalindromeCuts('abccbc'), 2);
console.log('Solution 45: all tests passed');
```

**Approach:** State: where the remaining text starts. If the whole remainder is a palindrome no cut is needed. Otherwise choose the end of the first piece (it must be a palindrome), pay one cut, and solve the rest. The palindrome helper is an ordinary two-pointer loop and is not cached itself.

**Dry run ('aab'):**

| Step | state | computation | value |
|---|---|---|---|
| 1 | cuts(2): `b` | a palindrome | 0 |
| 2 | cuts(1): `ab` | not a palindrome; piece `a` then 1 + cuts(2) | 1 |
| 3 | cuts(0): `aab` | piece `a`: 1 + cuts(1) = 2 | |
| 4 | cuts(0) | piece `aa`: 1 + cuts(2) = 1 | |
| 5 | cuts(0) | keeps the smaller | 1 |

**Time complexity:** O(n^3) with `n = text.length`: `n` states, a loop of `n` ends, and an O(n) palindrome check.

**Space complexity:** O(n) auxiliary.

**Edge cases:** Empty text and palindromes need 0 cuts.

**Additional test:** `'abccbc'` needs 2 cuts (`a | bccb | c`).

### Solution 46: Count Binary Search Tree Shapes

```js
const assert = require('node:assert/strict');

function countTreeShapes(n) {
  const memo = new Map();

  function shapes(values) {
    if (values <= 1) {
      return 1;
    }
    if (memo.has(values)) {
      return memo.get(values);
    }
    let answer = 0;
    for (let leftSize = 0; leftSize < values; leftSize += 1) {
      const rightSize = values - 1 - leftSize; // one value is the root
      answer += shapes(leftSize) * shapes(rightSize);
    }
    memo.set(values, answer);
    return answer;
  }

  return shapes(n);
}

assert.equal(countTreeShapes(3), 5);
assert.equal(countTreeShapes(4), 14);
assert.equal(countTreeShapes(0), 1);
assert.equal(countTreeShapes(15), 9694845); // additional test
console.log('Solution 46: all tests passed');
```

**Approach:** Once the root is chosen, the values below it go left and the values above it go right, and the two sides are built independently, so their shape counts **multiply**. Different roots give different shapes, so those products **add**. The state is just the number of values a subtree must hold.

**Dry run (n = 3):**

| Step | state | computation | value |
|---|---|---|---|
| 1 | shapes(2) | shapes(0) x shapes(1) + shapes(1) x shapes(0) | 2 |
| 2 | shapes(3), root is smallest | shapes(0) x shapes(2) | 2 |
| 3 | shapes(3), root is middle | shapes(1) x shapes(1) | 1 |
| 4 | shapes(3), root is largest | shapes(2) x shapes(0) | 2 |
| 5 | shapes(3) total | 2 + 1 + 2 | 5 |

**Time complexity:** O(n^2): `n` states, a loop of up to `n` per state.

**Space complexity:** O(n) auxiliary.

**Edge cases:** 0 and 1 values both have exactly one shape.

**Additional test:** 15 values give 9,694,845 shapes (a Catalan number).

### Solution 47: Trade With a Cooldown

```js
const assert = require('node:assert/strict');

function bestProfitWithCooldown(prices) {
  const memo = new Map();

  function best(day, holding) {
    if (day >= prices.length) {
      return 0;
    }
    const key = day + ',' + holding;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let answer;
    if (holding) {
      const wait = best(day + 1, true);
      const sell = prices[day] + best(day + 2, false); // day + 1 is the cooldown
      answer = Math.max(wait, sell);
    } else {
      const wait = best(day + 1, false);
      const buy = best(day + 1, true) - prices[day];
      answer = Math.max(wait, buy);
    }
    memo.set(key, answer);
    return answer;
  }

  return best(0, false);
}

assert.equal(bestProfitWithCooldown([1, 2, 3, 0, 2]), 3);
assert.equal(bestProfitWithCooldown([1]), 0);
assert.equal(bestProfitWithCooldown([6, 1, 3, 2, 4, 7]), 6);
assert.equal(bestProfitWithCooldown([]), 0); // additional test
assert.equal(bestProfitWithCooldown([5, 4, 3]), 0);
console.log('Solution 47: all tests passed');
```

**Approach:** What you may do today depends on whether you hold a share, so that fact joins the day in the state. Holding: wait, or sell and skip a day. Not holding: wait, or buy. Profit counts money received minus money paid, and `Math.max` picks the better option.

**Dry run ([1, 2, 3, 0, 2], best(day, false) and best(day, true)):**

| Step | day | best(day, false) | best(day, true) |
|---|---|---|---|
| 1 | 4 (price 2) | max(0, -2) = 0 | max(0, 2) = 2 |
| 2 | 3 (price 0) | max(0, 0 + 2) = 2 | max(2, 0 + best(5)) = 2 |
| 3 | 2 (price 3) | max(2, -3 + 2) = 2 | max(2, 3 + 0) = 3 |
| 4 | 1 (price 2) | max(2, -2 + 3) = 2 | max(3, 2 + 2) = 4 |
| 5 | 0 (price 1) | max(2, -1 + 4) = 3 | |

**Time complexity:** O(n) with `n = prices.length`: `2n` states, O(1) work each.

**Space complexity:** O(n) auxiliary; depth up to `n`.

**Edge cases:** No prices or one price gives 0; falling prices give 0.

**Additional test:** `[5, 4, 3]` gives 0.

### Solution 48: Two-Pile Stone Game

```js
const assert = require('node:assert/strict');

function firstPlayerWinsTwoPiles(a, b, maxTake) {
  const memo = new Map();

  function wins(x, y) {
    const key = x + ',' + y;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let answer = false; // no legal move means the player loses
    for (let take = 1; take <= maxTake && !answer; take += 1) {
      if (take <= x && !wins(x - take, y)) {
        answer = true;
      } else if (take <= y && !wins(x, y - take)) {
        answer = true;
      }
    }
    memo.set(key, answer);
    return answer;
  }

  return wins(a, b);
}

assert.equal(firstPlayerWinsTwoPiles(1, 1, 1), false);
assert.equal(firstPlayerWinsTwoPiles(1, 2, 1), true);
assert.equal(firstPlayerWinsTwoPiles(0, 0, 3), false);
assert.equal(firstPlayerWinsTwoPiles(5, 5, 2), false); // additional test
assert.equal(firstPlayerWinsTwoPiles(60, 59, 3), true);
console.log('Solution 48: all tests passed');
```

**Approach:** The state is the pair of pile sizes; whose turn it is does not matter because both players follow the same rule. A state is winning if some move leads to a losing state. The loop stops as soon as a winning move is found. The state `(0, 0)` has no move, so the loop finds nothing and it is lost.

**Dry run (1, 1, maxTake 1):**

| Step | state `(x, y)` | moves | result |
|---|---|---|---|
| 1 | (0, 0) | none | lose |
| 2 | (1, 0) | take 1 from x, leaves (0, 0) which is losing | win |
| 3 | (0, 1) | take 1 from y, leaves (0, 0) | win |
| 4 | (1, 1) | leaves (0, 1) or (1, 0), both winning for the opponent | lose |

**Time complexity:** O(a x b x maxTake): that many states and moves.

**Space complexity:** O(a x b) auxiliary for the cache; depth up to `a + b`.

**Edge cases:** `(0, 0)` is a loss; a pile smaller than `take` is skipped.

**Additional test:** Equal piles `(5, 5)` with `maxTake` 2 are lost for the first player (the second copies the first's moves on the other pile).

### Solution 49: Grid Walks With an Exact Total

```js
const assert = require('node:assert/strict');

function countWalksWithTotal(grid, target) {
  const rows = grid.length;
  const cols = grid[0].length;
  const memo = new Map();

  function walks(row, col, need) {
    if (row >= rows || col >= cols) {
      return 0;
    }
    const left = need - grid[row][col]; // standing here uses up this cell's value
    if (row === rows - 1 && col === cols - 1) {
      return left === 0 ? 1 : 0;
    }
    const key = row + ',' + col + ',' + need;
    if (memo.has(key)) {
      return memo.get(key);
    }
    const answer = walks(row + 1, col, left) + walks(row, col + 1, left);
    memo.set(key, answer);
    return answer;
  }

  return walks(0, 0, target);
}

assert.equal(countWalksWithTotal([[1, 2], [3, 4]], 7), 1);
assert.equal(countWalksWithTotal([[1, 2], [3, 4]], 9), 0);
assert.equal(countWalksWithTotal([[0, 0], [0, 0]], 0), 2);
const ones = [[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]];
assert.equal(countWalksWithTotal(ones, 9), 70); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** Three facts decide the future: the cell and how much total is still needed. Paying a cell reduces the need by its value. At the last cell exactly 0 must be left. The key needs all three numbers, and a key without `need` would mix walks with different totals.

**Dry run ([[1, 2], [3, 4]], target 7):**

| Step | state `(row, col, need)` | computation | value |
|---|---|---|---|
| 1 | (1, 1, 3): the last cell | left = 3 - 4 = -1 | 0 |
| 2 | (1, 0, 6): cell 3, left 3 | walks(2, 0, 3) + walks(1, 1, 3) = 0 + 0 | 0 |
| 3 | (1, 1, 4): the last cell | left = 4 - 4 = 0 | 1 |
| 4 | (0, 1, 6): cell 2, left 4 | walks(1, 1, 4) + walks(0, 2, 4) = 1 + 0 | 1 |
| 5 | (0, 0, 7): cell 1, left 6 | 0 + 1 | 1 |

**Time complexity:** O(rows x cols x target): at most that many different keys, O(1) work each.

**Space complexity:** O(rows x cols x target) auxiliary for the cache.

**Edge cases:** A one-cell grid gives 1 only when the cell equals the target.

**Additional test:** A 5 by 5 grid of ones has 70 walks of total 9 (every walk has 9 cells).

### Solution 50: Count Distinct Subsequence Matches

```js
const assert = require('node:assert/strict');

function countSubsequenceMatches(source, word) {
  const memo = new Map();

  function ways(i, j) {
    if (j === word.length) {
      return 1; // the whole word has been placed
    }
    if (i === source.length) {
      return 0;
    }
    const key = i + ',' + j;
    if (memo.has(key)) {
      return memo.get(key);
    }
    let answer = ways(i + 1, j); // do not use source[i]
    if (source[i] === word[j]) {
      answer += ways(i + 1, j + 1); // use it for word[j]
    }
    memo.set(key, answer);
    return answer;
  }

  return ways(0, 0);
}

assert.equal(countSubsequenceMatches('rabbbit', 'rabbit'), 3);
assert.equal(countSubsequenceMatches('babgbag', 'bag'), 5);
assert.equal(countSubsequenceMatches('', 'a'), 0);
assert.equal(countSubsequenceMatches('aaa', 'aa'), 3); // additional test
assert.equal(countSubsequenceMatches('a'.repeat(30), 'a'.repeat(15)), 155117520);
console.log('Solution 50: all tests passed');
```

**Approach:** State: how far we are in `source` and in `word`. A source letter can always be skipped. If it equals the current word letter it can also be used. Both options lead to different matches, so the counts add. The base cases check the word first, so an empty word always has exactly one way.

**Dry run ('aaa', 'aa'):**

| Step | state `(i, j)` | computation | value |
|---|---|---|---|
| 1 | (2, 1) | skip: 0; use: ways(3, 2) = 1 | 1 |
| 2 | (1, 1) | skip: ways(2, 1) = 1; use: ways(2, 2) = 1 | 2 |
| 3 | (2, 0) | skip: 0; use: ways(3, 1) = 0 | 0 |
| 4 | (1, 0) | skip: ways(2, 0) = 0; use: ways(2, 1) = 1 | 1 |
| 5 | (0, 0) | skip: ways(1, 0) = 1; use: ways(1, 1) = 2 | 3 |

**Time complexity:** O(s x w) with `s = source.length`, `w = word.length`.

**Space complexity:** O(s x w) auxiliary for the cache; depth up to `s`.

**Edge cases:** Empty word gives 1; empty source with a non-empty word gives 0.

**Additional test:** Thirty `'a'` letters hold fifteen `'a'` in 155,117,520 ways (30 choose 15).

