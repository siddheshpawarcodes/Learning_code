# Mixed Practice: Problems From Every Phase, Pattern Not Named

> **Time:** about 4 hours · **Pass mark:** 34 out of 42 points, and every coding task attempted
> **Covers:** [Phase 3](../03-javascript-for-dsa/README.md) to [Phase 8](../08-applied-dsa/README.md), mixed together
> **Back to:** [all assessments](phase-assessments.md)

## How this assessment works

Earlier checkpoints named their topics. This one does not: nothing says "use a sliding window". You read the problem, spot the clue and pick the tool, as in a real interview.

1. Set a timer. Do **Part A** on paper without the lessons, tracing code and data by hand. In recognition questions, name the technique **and** the clue that told you.
2. Do **Part B** in your editor and terminal, with the interview method: restate the problem; write the examples as `assert` lines **before** the function; say the brute-force solution and its cost; name the pattern and data structure and why; code it; add two edge cases of your own; say the time and space out loud. Stuck for 20 minutes? Note what you tried and move on.
3. Only then open the [answer key](#answer-key) and mark yourself honestly. A task solved without naming its pattern is a weak spot.

## Part A: Knowledge check (12 points, 1 point each)

1. Give the time and the extra space of each function.

   ```js
   function a(items) {
     let pairs = 0;
     for (let i = 0; i < items.length; i += 1) {
       for (let j = i + 1; j < items.length; j += 1) pairs += 1;
     }
     return pairs;
   }
   function b(n) {
     let steps = 0;
     for (let i = 1; i < n; i *= 2) {
       for (let j = 0; j < n; j += 1) steps += 1;
     }
     return steps;
   }
   const c = (items) => items.map((x) => x * 2).filter((x) => x > 10);
   function d(n) {
     return n <= 1 ? 1 : d(n - 1) + d(n - 1);
   }
   ```

2. Name the best structure and the cost of its main operations. (a) An editor's undo history. (b) Print jobs served in arrival order. (c) Tasks that arrive at random, and you always take the most urgent next. (d) "Have I seen this id?" for a million ids. (e) Towns joined by roads: which can be reached from one town?
3. Name the technique and the clue. (a) The longest substring with at most two different characters. (b) Two numbers of an unsorted array that add up to a target. (c) Does a linked list contain a cycle, with no extra memory? (d) The smallest speed that finishes all piles of bananas within `h` hours. (e) The fewest moves from the start to the exit of a maze. (f) 1,000 questions "what is the sum from position `i` to `j`?" on 100,000 numbers.
4. Predict the output or error and say why. (a) `[10, 9, 1].sort()` (b) `['1', '2', '3'].map(parseInt)` (c) `const g = new Array(2).fill([0, 0]); g[0][0] = 5;` then `g` (d) `[].reduce((a, b) => a + b)`
5. A search for the smallest working capacity runs `while (low < high) { const mid = Math.floor((low + high) / 2); if (works(mid)) { high = mid; } else { low = mid; } }`. With `low = 5`, `high = 6` and `works(5)` false, what happens, and what is the fix? Why start `low` at the heaviest item and `high` at the sum?
6. Ways to climb `n` stairs with 1 or 2 steps: `ways(n) = ways(n - 1) + ways(n - 2)`, `ways(0) = ways(1) = 1`. Give `ways(5)`, the time of plain recursion, the memoized version and the table, and the least space that is enough.
7. (a) Why does breadth-first search give the shortest path in an unweighted grid and depth-first search not? (b) Why is `queue.shift()` a poor queue for a big search, and what replaces it? (c) Why can a recursive flood fill crash on an empty 1000 by 1000 grid? (d) Mark a cell visited when queued or when removed, and what goes wrong with the other?
8. Report the 3 largest of a stream of a million numbers using almost no memory. (a) Which heap, how big, and what happens for each new number? (b) Time and space, against sorting everything? (c) In an array-backed heap, which indexes are the parent and children of index 4?
9. A stack of indexes finds, for each item, the next strictly greater item to its right (`-1` if none). Run it on `[2, 7, 3, 5, 4, 6, 1]`: give the result and the values on the stack right after item `4`. Why is it `O(n)` despite a loop inside a loop?
10. Merge `[[1, 3], [8, 10], [2, 6], [15, 18], [17, 20]]`. Why sort by start first (show what breaks otherwise), what is the cost, and how do you decide whether `[1, 4]` and `[4, 5]` overlap?
11. Count the subarrays with sum exactly `k = 1` in `[1, -1, 1, 1]` and show the prefix sums. Why does "grow the window, shrink it from the left" fail here, and when is it valid for sums?
12. Coins `[1, 3, 4]`, amount `6`: what does "take the largest coin that fits" give, what is the best answer, and why did greedy fail? Which technique solves it, with what table and cost? Name one problem where greedy is correct and what you must argue.

## Part B: Coding tasks (30 points, 5 points each)

Each task uses a different family of ideas and none is hard: the work is seeing which. The cost to reach is part of the task. No built-in `sort()` or library heap.

### Task 1: Longest stretch without a repeat

Write `longestUnique(text)` returning the length of the longest run of **consecutive** characters with no character twice. `O(n)` time: one pass.

```text
longestUnique('abcabcbb')  ->  3     (abc)
longestUnique('bbbbb')     ->  1
longestUnique('pwwkew')    ->  3     (wke)
longestUnique('')          ->  0
```

### Task 2: Smallest capacity

Packages ship **in the given order**; one trip carries consecutive packages weighing at most the capacity. Write `minCapacity(weights, days)` returning the smallest capacity that ships everything within `days` trips (positive whole weights, `days >= 1`). An empty list needs `0`. Aim for `O(n log(sum))`.

```text
minCapacity([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5)  ->  15
minCapacity([3, 2, 2, 4, 1, 4], 3)                ->  6
minCapacity([5], 1)                               ->  5
minCapacity([], 3)                                ->  0
```

### Task 3: Fewest steps through a maze

`grid` holds `0` (open) and `1` (wall). Write `shortestPath(grid)` returning the fewest moves (up, down, left, right, through open cells) from the top-left to the bottom-right cell, or `-1` if there is no way (also when the start or end is a wall). Handle each cell at most once.

```text
shortestPath([[0, 0, 0], [1, 1, 0], [0, 0, 0]])  ->  4
shortestPath([[0, 1], [1, 0]])                   ->  -1
shortestPath([[0]])                              ->  0
shortestPath([[1]])                              ->  -1
```

### Task 4: Ways to cross a board

A piece starts at the top-left cell of `grid` (`0` open, `1` blocked) and moves only **right** or **down**. Write `countPaths(grid)` returning the number of paths to the bottom-right cell. A blocked start or end, or an empty grid, gives `0`. `O(rows * cols)`.

```text
countPaths([[0, 0, 0], [0, 1, 0], [0, 0, 0]])  ->  2
countPaths([[0, 1], [0, 0]])                   ->  1
countPaths([[1]])                              ->  0
countPaths([[0]])                              ->  1
```

### Task 5: The k-th largest so far

Write `class KthLargest` with `constructor(k, nums)` and `add(value)`. After each `add` it returns the `k`th largest of all numbers seen (duplicates count), or `null` while fewer than `k` exist. Keep only `k` numbers; `add` costs `O(log k)`: write the small heap yourself. A `k` that is not a whole number of at least 1 throws a `RangeError`.

```text
const kth = new KthLargest(3, [4, 5, 8, 2])
kth.add(3) -> 4    kth.add(5) -> 5    kth.add(10) -> 5    kth.add(9) -> 8    kth.add(4) -> 8
new KthLargest(3, [1]).add(2)  ->  null
```

### Task 6: Slot in a new booking

`intervals` is a list of `[start, end]` bookings, sorted by start, not overlapping. Write `insertInterval(intervals, extra)` returning a **new** list with `extra` added, merging every booking it overlaps or touches (`[1, 2]` and `[2, 3]` become `[1, 3]`). Do not change the input, do not re-sort, one pass.

```text
insertInterval([[1, 3], [6, 9]], [2, 5])                             ->  [[1, 5], [6, 9]]
insertInterval([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8])  ->  [[1, 2], [3, 10], [12, 16]]
insertInterval([], [5, 7])                                           ->  [[5, 7]]
insertInterval([[1, 2], [5, 6]], [3, 4])                             ->  [[1, 2], [3, 4], [5, 6]]
```

## Scoring and pass criteria

- **Part A:** 1 point per question answered correctly in substance; all parts are needed, and a recognition answer needs the clue as well as the name.
- **Part B:** 5 points per task: 2 for the right result on the examples, 2 for the edge cases the task names or implies (and your own), 1 for naming the pattern, tracing the function by hand and stating its time and space.
- **Pass:** 34 or more points out of 42, with every coding task attempted.

### If you did not pass

First look at *how* you missed: wrong answer, right answer without the pattern name, or right idea with a buggy loop.

| If you lost points on | Revisit |
|---|---|
| Question 1 | [Big O Notation](../04-complexity-analysis/02-big-o-notation/lesson.md), [Analyzing Loops and Recursion](../04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md) |
| Question 2 | [Stacks](../05-data-structures/04-stacks/lesson.md), [Queues and Deques](../05-data-structures/05-queues-and-deques/lesson.md) |
| Question 3 | [Hash Map and Hash Set Techniques](../07-problem-solving-patterns/01-hash-map-and-set-techniques/lesson.md), [Fast and Slow Pointers](../07-problem-solving-patterns/05-fast-and-slow-pointers/lesson.md), [the patterns cheatsheet](../cheatsheets/dsa-patterns.md) |
| Question 4 | [Sorting Basics](../03-javascript-for-dsa/03-sorting-basics/lesson.md), [JavaScript Pitfalls](../03-javascript-for-dsa/12-javascript-pitfalls/lesson.md) |
| Question 5; Task 2 | [Binary Search Variations](../06-searching-and-sorting/03-binary-search-variations/lesson.md), [Binary Search on the Answer Space](../07-problem-solving-patterns/06-binary-search-on-answer-space/lesson.md) |
| Question 6; Task 4 | [DP: Memoization](../07-problem-solving-patterns/12-dp-memoization/lesson.md), [DP: Tabulation](../07-problem-solving-patterns/13-dp-tabulation/lesson.md) |
| Question 7; Task 3 | [Breadth-First Search](../07-problem-solving-patterns/10-breadth-first-search/lesson.md), [Depth-First Search](../07-problem-solving-patterns/11-depth-first-search/lesson.md) |
| Question 8; Task 5 | [Heaps and Priority Queues](../05-data-structures/09-heaps-and-priority-queues/lesson.md) |
| Question 9 | [Monotonic Stacks and Queues](../07-problem-solving-patterns/16-monotonic-stacks-and-queues/lesson.md) |
| Question 10; Task 6 | [Intervals and Merging](../07-problem-solving-patterns/14-intervals-and-merging/lesson.md) |
| Question 11; Task 1 | [Sliding Window](../07-problem-solving-patterns/03-sliding-window/lesson.md), [Prefix Sums](../07-problem-solving-patterns/04-prefix-sums/lesson.md) |
| Question 12 | [Greedy Algorithms](../07-problem-solving-patterns/09-greedy-algorithms/lesson.md) |
| Could not name the pattern; unclear code | [Mixed Algorithm and Pattern Interview Problems](../08-applied-dsa/04-algorithm-and-pattern-interview-problems/lesson.md), [Clean Code and Explaining Solutions](../08-applied-dsa/05-refactoring-and-clean-code/lesson.md) |

Re-read the lessons' "Common mistakes", redo problems 21-40 without hints, wait a couple of days, and retake only what you missed.

## Answer Key

### Part A answers

1. (a) `O(n^2)` time, `O(1)` space. (b) About `log2 n` rounds of `n` steps: `O(n log n)` time, `O(1)` space. (c) `O(n)` time, `O(n)` space: `map` and `filter` build new arrays. (d) Two calls per call, `n` levels deep: `O(2^n)` time, `O(n)` space (the stack depth).
2. (a) A **stack**: push each edit, pop to undo, `O(1)`. (b) A **queue**: `O(1)` at both ends with a linked list, a deque or a head index (not `shift()`). (c) A **min-heap** keyed by urgency: push and pop `O(log n)`, peek `O(1)`. (d) A **`Set`**: add and `has` are `O(1)` on average. (e) A **graph** as an adjacency list, reached by a traversal in `O(towns + roads)`.
3. (a) **Sliding window**: contiguous answer, constraint repaired by moving the left edge. (b) **Hash map of complements**: look up `target - number` among numbers seen, `O(n)`. (c) **Fast and slow pointers**: a cycle plus "no extra memory". (d) **Binary search on the answer**: a speed can be tested, and if one works every larger one works. (e) **Breadth-first search**: fewest moves, equal-cost steps. (f) **Prefix sums**: many range sums on fixed data; `prefix[j + 1] - prefix[i]` is `O(1)` after an `O(n)` build.
4. (a) `[1, 10, 9]`: `sort` compares strings and `'10'` precedes `'9'`; use `(a, b) => a - b`. (b) `[1, NaN, NaN]`: `map` passes `(item, index)`, so `parseInt` gets the index as the radix; use `Number`. (c) `[[5, 0], [5, 0]]`: `fill` shares the **same** inner array; build rows with `Array.from({ length: 2 }, () => [0, 0])`. (d) `TypeError`: `reduce` on an empty array needs an initial value.
5. It never ends: `mid = 5`, `works(5)` is false, `low = mid` stays 5. With `high = mid` on one side the other must be `low = mid + 1`. `low` starts at the heaviest item (a smaller capacity can never carry it); `high` is the sum (it ships everything in one trip), so the answer lies between.
6. `ways` is 1, 1, 2, 3, 5, 8, so `ways(5) = 8`. Plain recursion: `O(2^n)`. Memoized and table: each of the `n + 1` values once, `O(n)`. Each value needs only the previous two, so two variables give `O(1)` space.
7. (a) BFS visits cells in layers (1 move, then 2, ...), so the first arrival at a cell is by a shortest route; DFS arrives by whatever route it tries first. (b) `shift()` can be `O(n)`, making the search quadratic; use a moving head index. (c) A million calls deep, far past the stack limit (about ten thousand): `RangeError`. Use an explicit stack or BFS. (d) Mark when **queued**: otherwise neighbours queue the same cell repeatedly before it is removed.
8. (a) A **min-heap of size 3**. While it has fewer than 3 items push the number; otherwise compare with the root (the smallest of the best three) and, if larger, pop the root and push the number. The root is the one to evict. (b) `O(n log k)`, effectively `O(n)` for `k = 3`, and `O(k)` space; sorting is `O(n log n)` with all numbers in memory. (c) Parent `floor((4 - 1) / 2) = 1`; children `9` and `10`.
9. Result `[7, -1, 5, 6, 6, -1, -1]`. The stack holds indexes still waiting for a greater item. 2: push. 7: pop 2 (answer 7), push. 3: push. 5: pop 3 (5), push. 4: push, so the values are `[7, 5, 4]`. 6: pop 4 and 5 (6 each), push. 1: push. Leftovers get `-1`. Each index is pushed once and popped at most once: `O(n)` pops in all.
10. Sorted: `[1, 3], [2, 6], [8, 10], [15, 18], [17, 20]`; merged `[[1, 6], [8, 10], [15, 20]]`. After sorting, an interval can only touch the **last merged** one; unsorted, `[2, 6]` follows `[8, 10]`, is compared with it only, and `[1, 3]` stays unmerged. Cost `O(n log n)` for the sort plus `O(n)`. Test `next.start <= last.end`: `[1, 4]` and `[4, 5]` merge with `<=`, not with `<`; the statement decides, so ask.
11. Prefix sums `[0, 1, 0, 1, 2]`. For each prefix, count earlier prefixes equal to `prefix - 1` (a map from value to count): 1, 0, 2, 2, so **5**. The window assumes adding an item never lowers the sum; a negative item breaks that, so past `k` a longer window can return to `k` and answers are skipped. It is valid when all items are non-negative.
12. Greedy takes 4, 1, 1: **3 coins**; the best is 3 + 3: **2 coins**. The largest coin leaves a bad remainder and greedy never reconsiders. **Dynamic programming**: `best[0] = 0`, `best[a] = 1 + min(best[a - coin])` over coins that fit, a table of `amount + 1` values, `O(amount * coins)` time. Greedy is correct for the most non-overlapping meetings by always taking the one that **ends earliest**; you must argue it with an exchange argument (an optimal solution can start with that choice).

### Part B solutions

**Task 1.** Keep a window with no repeats and each character's last position. If the new character was last seen **inside** the window, the start jumps past it; `>= start` ignores old positions outside it (try `'abba'`):

```js
const assert = require('node:assert/strict');

function longestUnique(text) {
  const lastSeen = new Map();
  let start = 0;
  let best = 0;
  for (let end = 0; end < text.length; end += 1) {
    const ch = text[end];
    if (lastSeen.has(ch) && lastSeen.get(ch) >= start) {
      start = lastSeen.get(ch) + 1;
    }
    lastSeen.set(ch, end);
    best = Math.max(best, end - start + 1);
  }
  return best;
}

assert.equal(longestUnique('abcabcbb'), 3);
assert.equal(longestUnique('bbbbb'), 1);
assert.equal(longestUnique(''), 0);
assert.equal(longestUnique('abba'), 2);
console.log('Task 1 passed');
```

```output
Task 1 passed
```

**Task 2.** A capacity can be tested by filling each trip greedily, and a working capacity makes every larger one work: binary search from the heaviest package to the total. `high = mid` keeps a working middle, `low = mid + 1` drops a failing one:

```js
const assert = require('node:assert/strict');

function tripsNeeded(weights, capacity) {
  let trips = 1;
  let load = 0;
  for (const weight of weights) {
    if (load + weight > capacity) {
      trips += 1;
      load = 0;
    }
    load += weight;
  }
  return trips;
}

function minCapacity(weights, days) {
  if (weights.length === 0) {
    return 0;
  }
  let low = weights.reduce((a, b) => Math.max(a, b));
  let high = weights.reduce((a, b) => a + b);
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (tripsNeeded(weights, mid) <= days) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(minCapacity([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5), 15);
assert.equal(minCapacity([3, 2, 2, 4, 1, 4], 3), 6);
assert.equal(minCapacity([5], 1), 5);
assert.equal(minCapacity([], 3), 0);
console.log('Task 2 passed');
```

```output
Task 2 passed
```

**Task 3.** Fewest moves on equal-cost steps is a breadth-first search. The distance grid doubles as the visited record (marked when queued); a head index replaces `shift()`:

```js
const assert = require('node:assert/strict');

function shortestPath(grid) {
  const rows = grid.length;
  if (rows === 0 || grid[0].length === 0) {
    return -1;
  }
  const cols = grid[0].length;
  if (grid[0][0] === 1 || grid[rows - 1][cols - 1] === 1) {
    return -1;
  }
  const dist = grid.map((row) => row.map(() => -1));
  dist[0][0] = 0;
  const queue = [[0, 0]];
  for (let head = 0; head < queue.length; head += 1) {
    const [row, col] = queue[head];
    if (row === rows - 1 && col === cols - 1) {
      return dist[row][col];
    }
    for (const [nr, nc] of [[row + 1, col], [row - 1, col], [row, col + 1], [row, col - 1]]) {
      if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] === 0 && dist[nr][nc] === -1) {
        dist[nr][nc] = dist[row][col] + 1;
        queue.push([nr, nc]);
      }
    }
  }
  return -1;
}

assert.equal(shortestPath([[0, 0, 0], [1, 1, 0], [0, 0, 0]]), 4);
assert.equal(shortestPath([[0, 1], [1, 0]]), -1);
assert.equal(shortestPath([[0]]), 0);
assert.equal(shortestPath([[1]]), -1);
console.log('Task 3 passed');
```

```output
Task 3 passed
```

**Task 4.** Paths into a cell = paths into the cell above + paths into the cell to the left (a blocked cell has none):

```js
const assert = require('node:assert/strict');

function countPaths(grid) {
  const rows = grid.length;
  if (rows === 0 || grid[0].length === 0) {
    return 0;
  }
  const cols = grid[0].length;
  const ways = grid.map((row) => row.map(() => 0));
  for (let r = 0; r < rows; r += 1) {
    for (let c = 0; c < cols; c += 1) {
      if (grid[r][c] === 1) {
        ways[r][c] = 0;
      } else if (r === 0 && c === 0) {
        ways[r][c] = 1;
      } else {
        ways[r][c] = (r > 0 ? ways[r - 1][c] : 0) + (c > 0 ? ways[r][c - 1] : 0);
      }
    }
  }
  return ways[rows - 1][cols - 1];
}

assert.equal(countPaths([[0, 0, 0], [0, 1, 0], [0, 0, 0]]), 2);
assert.equal(countPaths([[0, 1], [0, 0]]), 1);
assert.equal(countPaths([[1]]), 0);
assert.equal(countPaths([[0]]), 1);
console.log('Task 4 passed');
```

```output
Task 4 passed
```

**Task 5.** A min-heap of the `k` largest numbers: its root is the `k`th largest, and a new number matters only if it beats the root. `push` sifts up, `pop` sifts down, `O(log k)` each:

```js
const assert = require('node:assert/strict');

class MinHeap {
  constructor() {
    this.items = [];
  }

  peek() {
    return this.items[0];
  }

  push(value) {
    const items = this.items;
    items.push(value);
    let i = items.length - 1;
    while (i > 0 && items[Math.floor((i - 1) / 2)] > items[i]) {
      const parent = Math.floor((i - 1) / 2);
      [items[parent], items[i]] = [items[i], items[parent]];
      i = parent;
    }
  }

  pop() {
    const items = this.items;
    const top = items[0];
    const last = items.pop();
    if (items.length > 0) {
      items[0] = last;
      let i = 0;
      while (true) {
        let smallest = i;
        for (const child of [2 * i + 1, 2 * i + 2]) {
          if (child < items.length && items[child] < items[smallest]) {
            smallest = child;
          }
        }
        if (smallest === i) {
          break;
        }
        [items[smallest], items[i]] = [items[i], items[smallest]];
        i = smallest;
      }
    }
    return top;
  }
}

class KthLargest {
  constructor(k, nums) {
    if (!Number.isInteger(k) || k < 1) {
      throw new RangeError(`k must be a whole number of at least 1, got ${k}`);
    }
    this.k = k;
    this.heap = new MinHeap();
    for (const value of nums) {
      this.add(value);
    }
  }

  add(value) {
    if (this.heap.items.length < this.k) {
      this.heap.push(value);
    } else if (value > this.heap.peek()) {
      this.heap.pop();
      this.heap.push(value);
    }
    return this.heap.items.length === this.k ? this.heap.peek() : null;
  }
}

const kth = new KthLargest(3, [4, 5, 8, 2]);
assert.deepEqual([3, 5, 10, 9, 4].map((n) => kth.add(n)), [4, 5, 5, 8, 8]);
assert.equal(new KthLargest(3, [1]).add(2), null);
assert.throws(() => new KthLargest(0, []), RangeError);
console.log('Task 5 passed');
```

```output
Task 5 passed
```

**Task 6.** Three stretches of the sorted list: bookings that end before `extra` starts (copy), those that overlap or touch it (absorb), and the rest (copy):

```js
const assert = require('node:assert/strict');

function insertInterval(intervals, extra) {
  const result = [];
  let [start, end] = extra;
  let i = 0;
  while (i < intervals.length && intervals[i][1] < start) {
    result.push(intervals[i].slice());
    i += 1;
  }
  while (i < intervals.length && intervals[i][0] <= end) {
    start = Math.min(start, intervals[i][0]);
    end = Math.max(end, intervals[i][1]);
    i += 1;
  }
  result.push([start, end]);
  while (i < intervals.length) {
    result.push(intervals[i].slice());
    i += 1;
  }
  return result;
}

assert.deepEqual(insertInterval([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]]);
assert.deepEqual(
  insertInterval([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]),
  [[1, 2], [3, 10], [12, 16]],
);
assert.deepEqual(insertInterval([], [5, 7]), [[5, 7]]);
assert.deepEqual(insertInterval([[1, 2], [5, 6]], [3, 4]), [[1, 2], [3, 4], [5, 6]]);
assert.deepEqual(insertInterval([[1, 2]], [2, 3]), [[1, 3]]);
const original = [[1, 3], [6, 9]];
insertInterval(original, [2, 5])[0][0] = 99;
assert.deepEqual(original, [[1, 3], [6, 9]]);
console.log('Task 6 passed');
```

```output
Task 6 passed
```

### Marking Part B

Add up both parts and compare with the pass mark. Even after passing, write for each task: "The clue was ..., so I used ...".

**Finished the course?** Tick it off in [PROGRESS-TRACKER.md](../PROGRESS-TRACKER.md) and keep the [patterns cheatsheet](../cheatsheets/dsa-patterns.md) close.
