# Phase 7 Checkpoint: Essential Problem-Solving Patterns

> **Time:** about 4 hours · **Pass mark:** 36 out of 45 points, and every coding task attempted
> **Covers:** all 16 topics of [Phase 7](../07-problem-solving-patterns/README.md)
> **Back to:** [all assessments](phase-assessments.md)

## How this checkpoint works

1. Do **Part A** on paper without looking at the lessons. Where a question gives data, trace the steps by hand and write them down, not only the answer. In the pattern-recognition questions, name the pattern **and** say which clue in the problem told you.
2. Do **Part B** in your editor and terminal. Write your `assert` lines from the examples **before** each function, add at least two edge cases of your own (empty input, one item, no answer), and run everything with `node`. Aim for the pattern, not a brute-force double loop: each task names the cost to reach.
3. Only then open the [answer key](#answer-key) and mark yourself honestly. Phase 8 combines these patterns, so a weak spot here shows up again there.

## Part A: Knowledge check (15 points, 1 point each)

1. (a) Build a `Map` of counts for `['a', 'b', 'a', 'c', 'b', 'a']`: what does it hold and which key wins? (b) Give two reasons to prefer `Map` over a plain object as a counter for arbitrary strings. (c) *Pattern recognition:* "does an array of 100,000 numbers contain a duplicate?" Name the structure and the cost, and say what a nested loop would cost.
2. In the sorted array `[1, 3, 4, 6, 8, 11]`, find two items that sum to `10` with one pointer at each end. Write each pair of pointers and what you do after it. Why is it safe to drop the right item when the sum is too big, and what does the method need that a hash map does not?
3. *Pattern recognition:* "Find the length of the longest substring of `eceba` that has at most 2 distinct characters." Name the pattern, say why it is `O(n)` although it has a loop inside a loop, and give the window after each step and the answer.
4. For `[2, 4, -1, 3, 5]` write the prefix-sum array (with its leading `0`) and use it to get the sum of indexes 1 to 3. Why is the leading `0` needed? Why does a sliding window fail for "count subarrays with sum `k`" when the numbers can be negative, and what do you use instead?
5. A linked list holds `1 → 2 → 3 → 4 → 5 → 6`. Trace `slow` and `fast` (one and two steps) until `while (fast !== null && fast.next !== null)` stops: which node is `slow` on? Why must two pointers in a cycle meet, and why can `fast` never jump over `slow`?
6. *Pattern recognition:* "Piles `[3, 6, 7, 11]`; an eater finishes `ceil(pile / speed)` hours per pile and has 8 hours. Find the smallest whole speed." Why can you binary search the answer, what are the lower and upper bounds, what is the check, and what is the answer?
7. (a) List the subsets of `[1, 2, 3]` in the order produced by "record the path, then for each `i >= start` push, recurse with `i + 1`, pop". (b) What goes wrong when you record `results.push(path)` without a copy? (c) How many permutations does a 4-item array have, and what does a `used` array do?
8. (a) Name the three steps of divide and conquer. (b) Write the recurrences of merge sort and binary search and their running times. (c) Finding the maximum of 8 items by splitting in halves takes how many comparisons? Why does this not need a cache, unlike dynamic programming?
9. *Pattern recognition:* (a) "Pick as many non-overlapping meetings as possible" from `(1,4) (3,5) (0,6) (5,7) (8,9) (5,9)`: which greedy rule, and what is picked? (b) Coins `[1, 3, 4]`, amount `6`: what does "always take the biggest coin" give, what is optimal, and what does that tell you about greedy?
10. A graph has the edges `A: [B, C]`, `B: [D]`, `C: [D, E]`, `D: [F]`, `E: [F]`, `F: []`. Give the BFS visiting order from `A` and the distance to `F`. Why does the queue guarantee the shortest path in an unweighted graph, why mark a node visited when it is **enqueued**, and why is `queue.shift()` a trap?
11. (a) Give the DFS preorder for the graph of question 10 (neighbours in the order listed). (b) Why can a recursive DFS fail on a path of 100,000 nodes, and what replaces it? (c) *Pattern recognition:* "Count the islands of `1`s in `['110', '010', '001']`." Name the approach, the neighbour offsets, the check done before reading a cell, and the answer.
12. (a) How many calls does plain recursive `fib(5)` make, and how many with a memo? (b) What must a memo key contain? (c) *Pattern recognition:* "In how many ways can you climb 10 stairs taking 1 or 2 steps?" Which two properties make it a DP problem, what is the recurrence, and what is the answer?
13. Fill the bottom-up table `dp[0..6]` of fewest coins for `[1, 3, 4]`. Why start the table with `Infinity` (and `0` at index 0), and why must `dp[x - coin]` be filled before `dp[x]`? How can the stair-climbing table shrink to two variables?
14. (a) Merge `[[8, 10], [1, 3], [2, 6], [15, 18], [17, 20]]`: why sort first, and by what? Give the result. (b) *Pattern recognition:* what is the minimum number of rooms for meetings `[0, 30]`, `[5, 10]`, `[15, 20]`, and what is the idea?
15. *Pattern recognition:* (a) "For each item, find the next larger item to its right" for `[2, 1, 5, 3, 4]`: name the structure, write the stack (of indexes) after every item, and give the result with `-1` for none. (b) Why is it `O(n)`? (c) Which structure gives the maximum of every window of size `k` over 100,000 items in `O(n)`, and what do you remove from its back?

## Part B: Coding tasks (30 points, 5 points each)

### Task 1: Pair with a sum

Write `pairWithSum(nums, target)` that returns `[i, j]` with `i < j` and `nums[i] + nums[j] === target`, or `null`. Use the smallest `j` that has a partner, and for it the smallest `i`. An item cannot pair with itself. One pass, with a `Map`: no nested loops.

```text
pairWithSum([2, 7, 11, 15], 9)  ->  [0, 1]
pairWithSum([3, 2, 4], 6)       ->  [1, 2]
pairWithSum([3, 3], 6)          ->  [0, 1]
pairWithSum([3], 6)             ->  null
```

### Task 2: Shortest subarray with enough sum

Write `shortestSubarray(nums, target)` for an array of positive whole numbers and a positive `target`. Return the length of the shortest contiguous piece whose sum is at least `target`, or `0` if no piece is. Use a sliding window: `O(n)`.

```text
shortestSubarray([2, 3, 1, 2, 4, 3], 7)  ->  2    the piece [4, 3]
shortestSubarray([1, 1, 1, 1], 11)       ->  0
shortestSubarray([5], 5)                 ->  1
```

### Task 3: Count subarrays with sum k

Write `countSubarraysWithSum(nums, k)` that returns how many contiguous, non-empty subarrays add up to `k`. The numbers may be negative or zero. Use running prefix sums and a `Map`: `O(n)`.

```text
countSubarraysWithSum([1, 1, 1], 2)   ->  2
countSubarraysWithSum([1, 2, 3], 3)   ->  2    [1, 2] and [3]
countSubarraysWithSum([1, -1, 0], 0)  ->  3    [1, -1], [0] and [1, -1, 0]
countSubarraysWithSum([], 0)          ->  0
```

### Task 4: Shortest path in a grid

Write `shortestPath(grid)` for an array of equal-length strings where `.` is open and `#` is a wall. Return the fewest moves (up, down, left, right) from the top-left cell to the bottom-right cell, or `-1` if there is no route (including an empty grid or a wall at either end). Use BFS with a queue and a visited marker for each cell.

```text
shortestPath(['..#',
              '#..',
              '...'])    ->  4
shortestPath(['.#', '#.'])  ->  -1
shortestPath(['.'])         ->  0
shortestPath([])            ->  -1
```

### Task 5: Fewest coins

Write `coinChange(coins, amount)` that returns the fewest coins (each value usable any number of times) that add up to `amount`, `-1` if impossible, and `0` for amount `0`. Use a bottom-up table of size `amount + 1`.

```text
coinChange([1, 3, 4], 6)      ->  2    3 + 3
coinChange([1, 2, 5], 11)     ->  3    5 + 5 + 1
coinChange([2], 3)            ->  -1
coinChange([5], 0)            ->  0
```

### Task 6: Days until warmer

Write `daysUntilWarmer(temps)` that returns, for each day, how many days later a **strictly** warmer temperature comes, or `0` if none does. Use a monotonic stack: `O(n)`.

```text
daysUntilWarmer([73, 74, 75, 71, 69, 72, 76, 73])  ->  [1, 1, 4, 2, 1, 1, 0, 0]
daysUntilWarmer([30, 40, 50, 60])                  ->  [1, 1, 1, 0]
daysUntilWarmer([60, 50, 40])                      ->  [0, 0, 0]
```

## Scoring and pass criteria

- **Part A:** 1 point per question answered correctly in substance; a question with several parts needs all its parts, and pattern-recognition questions need the pattern **and** the clue.
- **Part B:** 5 points per task: 2 for the right result on the examples, 2 for the edge cases the task names or implies (and your own), 1 for being able to explain the function and trace it by hand on one example.
- **Pass:** 36 or more points out of 45, with every coding task attempted.

### If you did not pass

| If you lost points on | Revisit |
|---|---|
| Question 1; Task 1 | [Hash Map and Hash Set Techniques](../07-problem-solving-patterns/01-hash-map-and-set-techniques/lesson.md) |
| Question 2 | [Two Pointers](../07-problem-solving-patterns/02-two-pointers/lesson.md) |
| Question 3; Task 2 | [Sliding Window](../07-problem-solving-patterns/03-sliding-window/lesson.md) |
| Question 4; Task 3 | [Prefix Sums](../07-problem-solving-patterns/04-prefix-sums/lesson.md) |
| Question 5 | [Fast and Slow Pointers](../07-problem-solving-patterns/05-fast-and-slow-pointers/lesson.md) |
| Question 6 | [Binary Search on the Answer Space](../07-problem-solving-patterns/06-binary-search-on-answer-space/lesson.md) |
| Question 7 | [Recursion and Backtracking](../07-problem-solving-patterns/07-recursion-and-backtracking/lesson.md) |
| Question 8 | [Divide and Conquer](../07-problem-solving-patterns/08-divide-and-conquer/lesson.md) |
| Question 9 | [Greedy Algorithms](../07-problem-solving-patterns/09-greedy-algorithms/lesson.md) |
| Question 10; Task 4 (the queue and the distances) | [Breadth-First Search (BFS)](../07-problem-solving-patterns/10-breadth-first-search/lesson.md) |
| Question 11 (a), (b) | [Depth-First Search (DFS)](../07-problem-solving-patterns/11-depth-first-search/lesson.md) |
| Question 12 | [Dynamic Programming: Memoization (Top-Down)](../07-problem-solving-patterns/12-dp-memoization/lesson.md) |
| Question 13; Task 5 | [Dynamic Programming: Tabulation (Bottom-Up)](../07-problem-solving-patterns/13-dp-tabulation/lesson.md) |
| Question 14 | [Intervals and Merging](../07-problem-solving-patterns/14-intervals-and-merging/lesson.md) |
| Question 11 (c); Task 4 (neighbours and bounds) | [Matrix Traversal](../07-problem-solving-patterns/15-matrix-traversal/lesson.md) |
| Question 15; Task 6 | [Monotonic Stacks and Queues (Introduction)](../07-problem-solving-patterns/16-monotonic-stacks-and-queues/lesson.md) |

Re-read the lesson's "Common mistakes", redo problems 21-40 of those topics without hints, wait a couple of days, and retake the questions you missed.

## Answer Key

### Part A answers

1. (a) `a -> 3`, `b -> 2`, `c -> 1`; `a` wins. (b) A plain object inherits keys such as `constructor` and `__proto__`, turns every key into a string, and has no `size`; `Map` has none of these problems and keeps insertion order. (c) A `Set`: add each number, and if `has` is already true there is a duplicate. `O(n)` time and `O(n)` memory on average, against `O(n²)` for a nested loop. The clue is "have I seen this before?".
2. Ends `(1, 11)`: sum 12, too big, move the right pointer left. `(1, 8)`: 9, too small, move the left pointer right. `(3, 8)`: 11, too big, right pointer left. `(3, 6)`: 9, too small, left pointer right. `(4, 6)`: 10, found at indexes 2 and 3. When the sum is too big, the current right item plus even the smallest remaining left item is too big, so it can pair with nothing: dropping it loses no answer. The same argument drops the left item when the sum is too small. The method needs **sorted** input (a hash map does not), but it uses no extra memory and runs in `O(n)`.
3. A variable-size sliding window: the clue is "longest/shortest contiguous piece that satisfies a condition", and the condition (at most 2 distinct) only breaks by growing and is repaired by shrinking from the left. Each item enters the window once and leaves at most once, so the total moves are at most `2n`: `O(n)`. Windows: `e`, `ec`, `ece` (length 3), add `b`: 3 distinct, shrink to `eb` (length 2), add `a`: shrink to `ba`. The answer is **3**.
4. Prefix `[0, 2, 6, 5, 8, 13]`. Sum of indexes 1 to 3 is `prefix[4] - prefix[1] = 8 - 2 = 6` (check: `4 + -1 + 3 = 6`). The leading `0` stands for "nothing before the first item", so a range that starts at index 0 is `prefix[end + 1] - prefix[0]` with no special case. With negative numbers, adding an item can lower the sum and removing one can raise it, so "grow while too small, shrink while too big" is no longer valid. Instead keep a `Map` of how often each prefix sum has occurred: at each position add the count of earlier prefixes equal to `current - k`.
5. `slow`/`fast`: `1/1`, `2/3`, `3/5`; `fast` (5) has a next, so one more round: `slow = 4`, `fast = null`: stop. `slow` is on **4**, the second of the two middle nodes. Inside a cycle, each round the gap between them shrinks by exactly one (fast gains one step per round), so the gap goes through every value down to 0 and cannot skip it: they must land on the same node. Without a cycle `fast` reaches `null` first.
6. The clue is "smallest value for which a yes/no check passes". The check is monotone: if speed `s` finishes in time, any faster speed does too. Bounds: lower 1, upper 11 (the biggest pile: one hour per pile, the time is then the number of piles, 4 at most). Check: `sum of ceil(pile / s) <= 8`. Speed 3 needs `1 + 2 + 3 + 4 = 10` hours (no), speed 4 needs `1 + 2 + 2 + 3 = 8` (yes). The answer is **4**, found in about `log2(11)`, so 4 checks.
7. (a) `[]`, `[1]`, `[1, 2]`, `[1, 2, 3]`, `[1, 3]`, `[2]`, `[2, 3]`, `[3]` (8 subsets, `2^3`). (b) `path` is one array that is changed all the time, so every stored entry is the same object and they all show its final state (empty): store `[...path]`. (c) `4! = 24`. `used[i]` marks the items already on the path so they are skipped; it is set before the recursive call and cleared after it, like the push and pop.
8. (a) **Divide** the problem into smaller copies of itself, **conquer** each (the base case stops the splitting), **combine** the answers. (b) Merge sort `T(n) = 2T(n/2) + O(n)` gives `O(n log n)`; binary search `T(n) = T(n/2) + O(1)` gives `O(log n)`. (c) 7 comparisons (`n - 1`, 4 + 2 + 1) in 3 levels; no better than a scan, so D&C pays off only when the combine is cheap or a half can be dropped. The halves never share a subproblem, so there is nothing to reuse and no cache is needed; DP is for **overlapping** subproblems.
9. (a) Sort by **earliest finish** and take every meeting that starts at or after the last taken end: `(1,4)`, then `(5,7)` (skip `(3,5)` and `(0,6)`), then `(8,9)`: **3** meetings. The clue is "as many as possible" with a conflict rule. (b) Greedy gives `4 + 1 + 1` (3 coins); optimal is `3 + 3` (2 coins). A greedy rule must be justified for the problem (here the local best choice can block a better whole): when no proof or exchange argument exists, use DP.
10. BFS order `A, B, C, D, E, F`; distance to `F` is **3** (`A, B, D, F`). The queue processes all nodes at distance `d` before any at `d + 1`, so the first time a node is reached is by a shortest route. Marking at enqueue stops the same node from being queued twice (`D` is reached from `B` and `C`) so each node enters once. `shift()` moves every remaining item, `O(n)` each: use an index that advances over the array, so each dequeue is `O(1)`.
11. (a) `A, B, D, F, C, E` (`C` finds `D` already visited, `E` finds `F` visited). (b) Each call adds a stack frame, and about 10,000 nested calls can raise `RangeError: Maximum call stack size exceeded`; use an explicit stack (an array with `push`/`pop`). (c) Scan every cell; at an unvisited `1` add one to the count and flood the whole island with DFS or BFS, marking cells visited. Offsets `[[1, 0], [-1, 0], [0, 1], [0, -1]]`, and a **bounds check** (row and column inside the grid) before reading a neighbour. Islands: `(0,0), (0,1), (1,1)` and `(2,2)`: **2**.
12. (a) Plain: **15** calls (`2 * fib(6) - 1`); with a memo: **9** (`fib(5)`, `4`, `3`, `2`, `1`, `0`, then cache hits for `1`, `2`, `3`), which is `2n - 1`, linear instead of exponential. (b) Every parameter that changes the answer (one number for `fib`; row and column for a grid): a missing parameter returns wrong cached values. (c) **Overlapping subproblems** (the ways to reach stair 7 are used by stairs 8 and 9) and **optimal substructure** (the count for `n` is built from smaller counts). `ways(n) = ways(n - 1) + ways(n - 2)`, with `ways(1) = 1`, `ways(2) = 2`: 1, 2, 3, 5, 8, 13, 21, 34, 55, **89**.
13. `dp = [0, 1, 2, 1, 1, 2, 2]`: `dp[5] = min(dp[4], dp[2], dp[1]) + 1 = 2`, `dp[6] = min(dp[5], dp[3], dp[2]) + 1 = 2`. `dp[0] = 0` (no coins make 0) and the rest start at `Infinity` so "not reachable yet" never wins a `min` (and adding 1 to it stays infinite). `dp[x]` is built from smaller amounts, so those must be done first: loop `x` upwards. Stairs only read the two previous values, so keep `previous` and `current` and slide them.
14. (a) Sort by **start**, so any interval that overlaps the current merged one comes right after it and one pass is enough: extend the last result's end with `max` while `start <= end`. `[1, 3]` and `[2, 6]` give `[1, 6]`; `[15, 18]` and `[17, 20]` give `[15, 20]`: `[[1, 6], [8, 10], [15, 20]]`. (b) **2** rooms. Sort the starts `[0, 5, 15]` and the ends `[10, 20, 30]`: at 5 the first meeting is still running (2 rooms), at 15 the `[5, 10]` meeting has ended (the end pointer moves, still 2 rooms). The most meetings running at once is the answer.
15. (a) A monotonic stack of indexes whose values decrease. After each item: `[0]`, `[0, 1]`, `[2]` (5 pops 1 and 0 and sets their answers to 5), `[2, 3]`, `[2, 4]` (4 pops 3, answer 4). Items still on the stack get `-1`: `[5, 5, -1, 4, -1]`. (b) Each index is pushed once and popped at most once, so at most `2n` stack operations. (c) A monotonic **deque** of indexes: drop from the front when it falls out of the window, and drop from the back every item **smaller** than the new item (it can never be a maximum again); the front is the window maximum.

### Part B solutions

Each solution is a complete program with assertions. The validator runs them all.

**Task 1.** Look up the needed partner before storing the current item; keep only the first index of each value, so the smallest `i` wins:

```js
const assert = require('node:assert/strict');

function pairWithSum(nums, target) {
  const firstIndex = new Map();
  for (let j = 0; j < nums.length; j += 1) {
    const need = target - nums[j];
    if (firstIndex.has(need)) {
      return [firstIndex.get(need), j];
    }
    if (!firstIndex.has(nums[j])) {
      firstIndex.set(nums[j], j);
    }
  }
  return null;
}

assert.deepEqual(pairWithSum([2, 7, 11, 15], 9), [0, 1]);
assert.deepEqual(pairWithSum([3, 2, 4], 6), [1, 2]);
assert.deepEqual(pairWithSum([3, 3], 6), [0, 1]);
assert.equal(pairWithSum([3], 6), null);
assert.equal(pairWithSum([], 6), null);
assert.equal(pairWithSum([1, 2], 7), null);
console.log('Task 1 passed');
```

```output
Task 1 passed
```

**Task 2.** Grow the window to the right; while it is big enough, record its length and shrink from the left. Every item enters and leaves once:

```js
const assert = require('node:assert/strict');

function shortestSubarray(nums, target) {
  let best = 0;
  let sum = 0;
  let left = 0;
  for (let right = 0; right < nums.length; right += 1) {
    sum += nums[right];
    while (sum >= target) {
      const length = right - left + 1;
      if (best === 0 || length < best) {
        best = length;
      }
      sum -= nums[left];
      left += 1;
    }
  }
  return best;
}

assert.equal(shortestSubarray([2, 3, 1, 2, 4, 3], 7), 2);
assert.equal(shortestSubarray([1, 1, 1, 1], 11), 0);
assert.equal(shortestSubarray([5], 5), 1);
assert.equal(shortestSubarray([], 3), 0);
console.log('Task 2 passed');
```

```output
Task 2 passed
```

**Task 3.** A subarray ending here sums to `k` when an earlier prefix equals `current - k`. The map starts with the empty prefix `0` seen once:

```js
const assert = require('node:assert/strict');

function countSubarraysWithSum(nums, k) {
  const seen = new Map([[0, 1]]);
  let prefix = 0;
  let count = 0;
  for (const value of nums) {
    prefix += value;
    count += seen.get(prefix - k) ?? 0;
    seen.set(prefix, (seen.get(prefix) ?? 0) + 1);
  }
  return count;
}

assert.equal(countSubarraysWithSum([1, 1, 1], 2), 2);
assert.equal(countSubarraysWithSum([1, 2, 3], 3), 2);
assert.equal(countSubarraysWithSum([1, -1, 0], 0), 3);
assert.equal(countSubarraysWithSum([], 0), 0);
assert.equal(countSubarraysWithSum([0, 0, 0], 0), 6);
console.log('Task 3 passed');
```

```output
Task 3 passed
```

**Task 4.** BFS from the top-left cell: the queue holds cells, `dist` the moves so far. A cell is marked visited when it is queued, and each neighbour is bounds-checked first:

```js
const assert = require('node:assert/strict');

function shortestPath(grid) {
  const rows = grid.length;
  if (rows === 0 || grid[0][0] === '#' || grid[rows - 1][grid[0].length - 1] === '#') {
    return -1;
  }
  const cols = grid[0].length;
  const dist = Array.from({ length: rows }, () => new Array(cols).fill(-1));
  dist[0][0] = 0;
  const queue = [[0, 0]];
  const steps = [[1, 0], [-1, 0], [0, 1], [0, -1]];
  for (let head = 0; head < queue.length; head += 1) {
    const [r, c] = queue[head];
    if (r === rows - 1 && c === cols - 1) {
      return dist[r][c];
    }
    for (const [dr, dc] of steps) {
      const nr = r + dr;
      const nc = c + dc;
      if (nr >= 0 && nr < rows && nc >= 0 && nc < cols
        && grid[nr][nc] === '.' && dist[nr][nc] === -1) {
        dist[nr][nc] = dist[r][c] + 1;
        queue.push([nr, nc]);
      }
    }
  }
  return -1;
}

assert.equal(shortestPath(['..#', '#..', '...']), 4);
assert.equal(shortestPath(['.#', '#.']), -1);
assert.equal(shortestPath(['.']), 0);
assert.equal(shortestPath([]), -1);
assert.equal(shortestPath(['.#.', '.#.', '...']), 4);
console.log('Task 4 passed');
```

```output
Task 4 passed
```

**Task 5.** `dp[x]` is the fewest coins for amount `x`: one more than the best `dp[x - coin]`. Unreachable amounts stay `Infinity`:

```js
const assert = require('node:assert/strict');

function coinChange(coins, amount) {
  const dp = new Array(amount + 1).fill(Infinity);
  dp[0] = 0;
  for (let x = 1; x <= amount; x += 1) {
    for (const coin of coins) {
      if (coin <= x && dp[x - coin] + 1 < dp[x]) {
        dp[x] = dp[x - coin] + 1;
      }
    }
  }
  return dp[amount] === Infinity ? -1 : dp[amount];
}

assert.equal(coinChange([1, 3, 4], 6), 2);
assert.equal(coinChange([1, 2, 5], 11), 3);
assert.equal(coinChange([2], 3), -1);
assert.equal(coinChange([5], 0), 0);
assert.equal(coinChange([], 5), -1);
console.log('Task 5 passed');
```

```output
Task 5 passed
```

**Task 6.** The stack holds the indexes of days still waiting for a warmer day, with falling temperatures. A warmer day pops and answers every colder one; days left on the stack stay `0`:

```js
const assert = require('node:assert/strict');

function daysUntilWarmer(temps) {
  const answer = new Array(temps.length).fill(0);
  const waiting = [];
  for (let day = 0; day < temps.length; day += 1) {
    while (waiting.length > 0 && temps[waiting[waiting.length - 1]] < temps[day]) {
      const colder = waiting.pop();
      answer[colder] = day - colder;
    }
    waiting.push(day);
  }
  return answer;
}

assert.deepEqual(daysUntilWarmer([73, 74, 75, 71, 69, 72, 76, 73]), [1, 1, 4, 2, 1, 1, 0, 0]);
assert.deepEqual(daysUntilWarmer([30, 40, 50, 60]), [1, 1, 1, 0]);
assert.deepEqual(daysUntilWarmer([60, 50, 40]), [0, 0, 0]);
assert.deepEqual(daysUntilWarmer([50, 50, 51]), [2, 1, 0]);
assert.deepEqual(daysUntilWarmer([]), []);
console.log('Task 6 passed');
```

```output
Task 6 passed
```

### Marking Part B

Add up Parts A and B, scoring each task as described above, and compare with the pass mark.

**Next:** [Phase 8: Applied DSA](../08-applied-dsa/README.md)
