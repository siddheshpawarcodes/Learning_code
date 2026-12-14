# Phase 8 Checkpoint: Applied DSA and Interview Readiness

> **Time:** about 3 hours · **Pass mark:** 35 out of 44 points, and every coding task attempted
> **Covers:** all 5 topics of [Phase 8](../08-applied-dsa/README.md)
> **Back to:** [all assessments](phase-assessments.md)

## How this checkpoint works

1. Do **Part A** on paper without looking at the lessons. Trace code and data by hand and write the steps down. In the pattern-recognition questions, name the pattern **and** the clue that told you.
2. Do **Part B** in your editor and terminal, like a timed interview: clarify, write two examples as `assert` lines **before** the code, say the brute force, then write the solution, test it and explain it aloud. Add at least two edge cases of your own (empty input, one item, no answer).
3. Only then open the [answer key](#answer-key) and mark yourself honestly. The final [mixed practice](mixed-practice.md) names no patterns at all, so a weak spot here will show up there.

## Part A: Knowledge check (14 points, 1 point each)

1. *Bug families.* Name the family of each bug and give the fix. (a) `let best = 0; for (const n of nums) { if (n > best) { best = n; } } return best;` returns `0` for `[-5, -2]`. (b) `return nums.sort().pop()` is meant to give the largest of `[10, 9, 1]`. What does it return, and what else goes wrong for the caller? (c) `for (let i = 0; i <= arr.length; i += 1) { total += arr[i]; }`: what is `total` at the end?
2. *Debugging loop.* (a) Put these in order: fix the root cause, reproduce, shrink the input, add a regression test, observe with a trace, predict the right answer by hand. (b) A pipeline `clean -> split -> count` gives a wrong answer: how do you find the faulty stage? (c) `hasRepeat(nums)` uses a `const seen = new Set()` declared **outside** the function. What does the second call `hasRepeat([1, 2, 3])` return after a first call with the same array, and which bug family is that?
3. *Reading code.* What does `mystery('())(')` return, with the values of `a` and `b` after each character? Give the function a better name. `function mystery(s) { let a = 0; let b = 0; for (const c of s) { if (c === '(') { a += 1; } else if (a > 0) { a -= 1; } else { b += 1; } } return a + b; }`
4. *Interview method.* (a) List the six steps in order. (b) "Find the majority element (more than half the items)": name three clarifying questions, the brute force with its cost, and the better tool with its cost.
5. Run the voting method on `[3, 3, 4, 2, 4, 4, 2, 4]`: write the candidate and count after each item. Is the final candidate the majority? Why can the method not stop at the candidate?
6. *Complexity, stated honestly.* Give time and extra space of: (a) a `for` loop that calls `arr.includes(x)` on every item; (b) a BFS that takes items off an array with `queue.shift()`; (c) longest palindromic substring by expanding around centres. For `'abac'` how many centres are there, and what is the answer?
7. *Design.* An LRU cache with capacity 2 gets `put(1,'a')`, `put(2,'b')`, `get(1)`, `put(3,'c')`, `get(2)`, `put(4,'d')`, `get(1)`, `get(3)`. Give each `get` result (`undefined` for a miss) and the order from oldest to newest after every step. Why a `Map` **and** a doubly linked list, and what must eviction also do?
8. *Design.* A min stack pushes `5, 3, 7, 3, 1` and then pops three times. What is `min()` after each pop? Why can a single `min` variable not do it, and what is stored instead?
9. *Modelling.* `4` courses, prerequisites `[1, 0]`, `[2, 1]`, `[3, 1]`, `[3, 2]` (take `0` before `1`, and so on). Model it as a graph, run the indegree method and give one valid order. What does it mean when the queue empties before all courses are taken?
10. *Choosing structures.* (a) For "the 3 most frequent words in a list of `n` words", which two structures and what cost? (b) A BST check compares each node only with its parent. Give a 4-node tree that passes it and is **not** a BST, and name the fix.
11. *Pattern recognition.* Name the pattern and the clue for each. (a) "Fewest moves from `S` to `E` in a maze, each move costs 1": also, when is a cell marked as seen? (b) "Fewest coins for `6` from `[1, 3, 4]`": what does greedy give, and what is optimal? (c) "Smallest capacity so that `[7, 2, 5, 10, 8]` splits into at most 2 groups of consecutive items": the bounds and the answer. (d) "List every way to choose items so that the total is at most `k`."
12. *Backtracking and tests.* (a) Name the three parts of a backtracking step. What breaks if the undo is forgotten, and what breaks if `results.push(path)` records no copy? (b) What does it mean that the test of a binary search on the answer must be **monotonic**, and what happens if it is not?
13. *Refactoring.* (a) What is the safety net, and why does it come **before** the first edit? (b) Rewrite `if (x > 0) { return true; } else { return false; }`. (c) Adding the guard `if (user && user.active) { ...work... }` becomes `if (!user ...) { return; }`: write the full condition and name the mistake people make. (d) Why must a tier table `[{ min: 50, ... }, { min: 100, ... }]` be checked in a particular order?
14. *Explaining.* (a) Give the four parts of a good spoken explanation. (b) You replaced a nested-loop `hasRepeat` with a `Set`: state the before and after costs, and say whether a refactor may change the cost but must not change the behaviour. (c) Why is `[...nums].sort((a, b) => a - b)` safer than `nums.sort(...)` inside a helper?

## Part B: Coding tasks (30 points, 5 points each)

### Task 1: Find and fix the bug

This function should return the best profit from **one** buy followed by **one** later sell (`0` when no profit is possible). It has two bugs. Run it on the examples, find the **first** place where the values go wrong, name each bug's family, and fix it. Keep the one pass.

```js
function bestProfit(prices) {
  let lowest = 0;
  let best = 0;
  for (let i = 0; i <= prices.length; i += 1) {
    if (prices[i] < lowest) {
      lowest = prices[i];
    }
    best = Math.max(best, prices[i] - lowest);
  }
  return best;
}
```

```text
bestProfit([7, 1, 5, 3, 6, 4])  ->  5
bestProfit([7, 6, 4, 3, 1])     ->  0
bestProfit([])                  ->  0
```

### Task 2: Group the anagrams

Write `groupAnagrams(words)` that returns the words grouped by their letters: groups in the order of their first member, and words inside a group in input order. Do not change the input.

```text
groupAnagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat'])  ->  [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
groupAnagrams([''])                                        ->  [['']]
groupAnagrams([])                                          ->  []
```

### Task 3: A set with a random pick

Write `class RandomizedSet` with `insert(value)` (returns `true` if added, `false` if already present), `remove(value)` (returns `true` if removed, `false` if absent), `getRandom(random = Math.random)` (an item chosen by `Math.floor(random() * size)`, or `undefined` when empty) and a `size` getter. All four must be `O(1)` on average: no `indexOf`, no `splice`, no scan.

```text
const s = new RandomizedSet()
s.insert(1)  ->  true      s.insert(2)  ->  true      s.insert(3)  ->  true      s.insert(2)  ->  false
s.remove(1)  ->  true      s.remove(9)  ->  false     s.size  ->  2
s.getRandom(() => 0)  ->  3        s.getRandom(() => 0.99)  ->  2
```

### Task 4: Longest subarray with a given sum

Write `longestSubarrayWithSum(nums, k)` that returns the **length** of the longest contiguous subarray whose sum is exactly `k`, or `0`. The numbers may be negative, so a sliding window is not allowed; combine two patterns and finish in `O(n)`.

```text
longestSubarrayWithSum([1, -1, 5, -2, 3], 3)  ->  4
longestSubarrayWithSum([-2, -1, 2, 1], 1)     ->  2
longestSubarrayWithSum([1, 2, 3], 7)          ->  0
```

### Task 5: Refactor with a safety net

`legacyCost` (weight in whole kg, distance in km) works but is hard to read. Step 1: write `assert` lines that pin down **every branch** of its behaviour (including weights `0` and `-1`, the edges `1`, `5` and `6`, the distance edges `100` and `101`, and `express` being `true`, `false` and `undefined`). Step 2: write `shippingCost(weight, distance, express)` with guard clauses, named constants and a helper, and prove with a loop over a grid of inputs that it matches `legacyCost` everywhere. Do not change `legacyCost`.

```js
function legacyCost(w, d, e) {
  var r = 0;
  if (w > 0) {
    if (w <= 1) { r = 5; } else { if (w <= 5) { r = 8; } else { r = 8 + (w - 5) * 2; } }
    if (d > 100) { r = r + 10; }
    if (e === true) { r = r * 2; }
  } else {
    r = -1;
  }
  return r;
}
```

```text
shippingCost(1, 50, false)   ->  5
shippingCost(3, 150, false)  ->  18
shippingCost(8, 50, true)    ->  28
shippingCost(0, 10, false)   ->  -1
```

### Task 6: Minutes until everything rots

A grid of strings holds `'.'` (empty), `'F'` (fresh) and `'R'` (rotten). Every minute, each fresh cell next to a rotten one (up, down, left, right) turns rotten. Write `minutesToRot(grid)` that returns the number of minutes until no fresh cell is left, `0` if there are none at the start, or `-1` if some fresh cell can never rot. Do not change the input. Hint: start from **all** rotten cells at once.

```text
minutesToRot(['RF.', 'FF.', '.FF'])  ->  4
minutesToRot(['R.F'])                ->  -1
minutesToRot(['R.', '..'])           ->  0
```

## Scoring and pass criteria

- **Part A:** 1 point per question answered correctly in substance; a question with several parts needs all its parts.
- **Part B:** 5 points per task: 2 for the right result on the examples, 2 for the edge cases the task names or implies (and your own), 1 for being able to explain the solution aloud with its pattern and cost.
- **Pass:** 35 or more points out of 44, with every coding task attempted.

### If you did not pass

| If you lost points on | Revisit |
|---|---|
| Questions 1, 2, 3; Task 1 | [Debugging and Reading Unfamiliar Code](../08-applied-dsa/01-debugging-and-code-reading/lesson.md) |
| Questions 4, 5, 6; Task 2 | [Mixed Array and String Interview Problems](../08-applied-dsa/02-array-and-string-interview-problems/lesson.md) |
| Questions 7, 8, 9, 10; Task 3 | [Mixed Data Structure Interview Problems](../08-applied-dsa/03-data-structure-interview-problems/lesson.md) |
| Questions 11, 12; Tasks 4, 6 | [Mixed Algorithm and Pattern Interview Problems](../08-applied-dsa/04-algorithm-and-pattern-interview-problems/lesson.md) |
| Questions 13, 14; Task 5 | [Clean Code, Refactoring and Explaining Solutions](../08-applied-dsa/05-refactoring-and-clean-code/lesson.md) |

Re-read the lesson's "Common mistakes", redo its practice problems without hints, and retake only the questions you missed.

## Answer Key

### Part A answers

1. (a) Wrong initial value: `best` starts at `0`, which beats every negative number. Start with `-Infinity` or `nums[0]` (decide what an empty array returns). (b) It returns `9`: the default `sort()` compares as text, so the array becomes `[1, 10, 9]` (wrong comparator: pass `(a, b) => a - b`). Also `sort` and `pop` change the caller's array (mutation of input: copy first, or use `Math.max`). (c) The last pass reads `arr[arr.length]`, which is `undefined`, and `total + undefined` is `NaN`, so `total` is `NaN` (off-by-one: use `<`).
2. (a) Reproduce, shrink the input, predict the right answer by hand, observe with a trace, fix the root cause, add a regression test. (b) Run a small input and check the output of each stage against what you computed by hand; the first stage whose output is wrong holds the bug. (c) `true`: the set still holds `1, 2, 3` from the first call. It is stale state (a variable that outlives the call); declare the set inside the function.
3. Trace: `(` gives `a = 1, b = 0`; `)` gives `a = 0`; `)` gives `b = 1` (no open one to match); `(` gives `a = 1`. It returns `a + b = 2`. Better name: `minChangesToBalance` (unmatched opening plus unmatched closing brackets).
4. (a) Clarify, examples, brute force, optimise, test, explain. (b) Clarify: can the array be empty, may it have no majority (what is returned), may I change it, are the values numbers? Brute force: count every item with a loop over the array, `O(n²)` time, `O(1)` space; better: a `Map` of counts in `O(n)` time and `O(n)` space, or Boyer-Moore voting in `O(n)` time and `O(1)` space plus a check.
5. (candidate, count): `(3,1) (3,2) (3,1) (3,0) (4,1) (4,2) (4,1) (4,2)`. The candidate is `4`, which occurs only 4 times in 8 items, and a majority needs more than 4: **there is none**. Voting only finds the one possible candidate; a second pass that counts it must verify it.
6. (a) `O(n²)` time (each `includes` is `O(n)`), `O(1)` space; a `Set` makes it `O(n)` time and `O(n)` space. (b) `shift` moves every item, so a loop of `n` shifts is `O(n²)` in the worst case; use an index pointer or a real queue. (c) `O(n²)` time (`2n - 1` centres, each expanding up to about `n / 2`), `O(1)` extra space. `'abac'` has 7 centres (4 letters and 3 gaps); the answer is `'aba'`.
7. After `put(1)`, `put(2)`: `[1, 2]`. `get(1)` is `'a'` and 1 becomes newest: `[2, 1]`. `put(3)` evicts 2: `[1, 3]`. `get(2)` is `undefined`. `put(4)` evicts 1: `[3, 4]`. `get(1)` is `undefined`; `get(3)` is `'c'`. The `Map` finds a node in `O(1)`; the doubly linked list moves a node to the newest end and drops the oldest in `O(1)` because each node knows both neighbours. Eviction must also delete the evicted key from the `Map`, or the two structures drift apart.
8. Stored: values `[5, 3, 7, 3, 1]` with a parallel stack of minimums `[5, 3, 3, 3, 1]`. Pop `1`: `min()` is `3`; pop `3`: `3`; pop `7`: `3`; a fourth pop gives `5`. A single variable forgets the old minimum when the minimum is popped (after popping `1` it would not know `3`); the parallel stack remembers the minimum for every depth.
9. Nodes are courses and an edge `a -> b` means "`a` before `b`": `0 -> 1`, `1 -> 2`, `1 -> 3`, `2 -> 3`. Indegrees `0, 1, 1, 2`. Queue `[0]`; take `0`, `1` drops to 0; take `1`, so `2` and `3` drop (`3` to 1); take `2`, `3` drops to 0; take `3`. Order `0, 1, 2, 3` (all four taken). If the queue empties with fewer courses taken than exist, the rest sit on a cycle and the schedule is impossible.
10. (a) A `Map` of counts plus a min-heap of size `k` (or a sort of the distinct words): `O(n log k)`, with `O(n)` space for the counts. (b) Root `5`, right child `8`, and `8` has a left child `4`: `4 < 8` passes, but `4` is in the right subtree of `5`. Fix: pass a `(low, high)` range down, so every node is compared with all its ancestors.
11. (a) BFS (a queue, level by level): the clue is "fewest steps" with equal costs. Mark a cell seen when it is **enqueued**, so it enters the queue only once. (b) DP (a table of fewest coins per amount; overlapping subproblems and the best choice depends on later ones). Greedy takes `4 + 1 + 1` (3 coins); the best is `3 + 3` (2 coins). (c) Binary search on the answer with a greedy check: lower bound `10` (the largest item), upper bound `32` (the sum), answer `18` (with 17 the greedy split needs 3 groups). (d) Backtracking with a prune (stop a branch as soon as the total exceeds `k`).
12. (a) Choose (push), explore (recurse), un-choose (pop). Without the undo the path keeps stale choices and later branches start from a wrong state; recording `path` without a copy stores one shared array that ends up empty or wrong, so push `[...path]`. (b) If a capacity works, every larger capacity must work too. A test that flips back and forth lets the search discard a half that still holds an answer, so it returns a wrong value.
13. (a) Assertions that record what the code does now; without them you cannot tell a clean-up from a behaviour change. (b) `return x > 0;`. (c) `if (!user || !user.active) { return; }`: negate with De Morgan (`&&` becomes `||`, each part negated); the usual mistake is to flip only one part. (d) Check from the most specific (largest `min`) down: with `50` first, a value of `120` matches the `50` tier and the `100` tier is never reached.
14. (a) The pattern chosen, why it is correct, the time and space cost, and the edge cases handled. (b) Before `O(n²)` time, `O(1)` space; after `O(n)`, `O(n)`. A refactor must keep behaviour; the cost may change if the assertions still pass and the memory trade is stated. (c) `sort` reorders and returns the array it is called on, so a bare `nums.sort(...)` silently reorders the caller's array; the spread copy leaves it alone.

### Part B solutions

Each solution is a complete program with assertions. The validator runs them all.

**Task 1.** The first wrong value is `best`: with `lowest = 0` it becomes the highest price (a wrong initial value; start at `Infinity`), and the last pass reads `prices[prices.length]` which is `undefined`, so `Math.max` returns `NaN` (an off-by-one; use `<`):

```js
const assert = require('node:assert/strict');

function bestProfit(prices) {
  let lowest = Infinity;
  let best = 0;
  for (let i = 0; i < prices.length; i += 1) {
    if (prices[i] < lowest) {
      lowest = prices[i];
    }
    best = Math.max(best, prices[i] - lowest);
  }
  return best;
}

assert.equal(bestProfit([7, 1, 5, 3, 6, 4]), 5);
assert.equal(bestProfit([7, 6, 4, 3, 1]), 0);
assert.equal(bestProfit([]), 0);
assert.equal(bestProfit([-3, -1, -2]), 2);
const input = [3, 8, 1];
bestProfit(input);
assert.deepEqual(input, [3, 8, 1]);
console.log('Task 1 passed');
```

```output
Task 1 passed
```

**Task 2.** Words are anagrams exactly when their sorted letters are equal, so that string is the key of a `Map` (which keeps first-seen order):

```js
const assert = require('node:assert/strict');

function groupAnagrams(words) {
  const groups = new Map();
  for (const word of words) {
    const key = [...word].sort().join('');
    if (!groups.has(key)) {
      groups.set(key, []);
    }
    groups.get(key).push(word);
  }
  return [...groups.values()];
}

const words = ['eat', 'tea', 'tan', 'ate', 'nat', 'bat'];
assert.deepEqual(groupAnagrams(words), [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]);
assert.deepEqual(words, ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']);
assert.deepEqual(groupAnagrams(['']), [['']]);
assert.deepEqual(groupAnagrams([]), []);
console.log('Task 2 passed');
```

```output
Task 2 passed
```

**Task 3.** Two structures keep each other honest: an array for the random pick and a `Map` from value to index. To remove in `O(1)`, move the last item into the hole, update its index, and pop. The `Map` entry for the removed value is deleted **after** the move, which also covers the case that it was the last item:

```js
const assert = require('node:assert/strict');

class RandomizedSet {
  #items = [];
  #index = new Map();

  insert(value) {
    if (this.#index.has(value)) {
      return false;
    }
    this.#index.set(value, this.#items.length);
    this.#items.push(value);
    return true;
  }

  remove(value) {
    if (!this.#index.has(value)) {
      return false;
    }
    const hole = this.#index.get(value);
    const last = this.#items[this.#items.length - 1];
    this.#items[hole] = last;
    this.#index.set(last, hole);
    this.#items.pop();
    this.#index.delete(value);
    return true;
  }

  getRandom(random = Math.random) {
    if (this.#items.length === 0) {
      return undefined;
    }
    return this.#items[Math.floor(random() * this.#items.length)];
  }

  get size() {
    return this.#items.length;
  }
}

const s = new RandomizedSet();
assert.equal(s.getRandom(), undefined);
assert.equal(s.insert(1), true);
assert.equal(s.insert(2), true);
assert.equal(s.insert(3), true);
assert.equal(s.insert(2), false);
assert.equal(s.remove(1), true);
assert.equal(s.remove(9), false);
assert.equal(s.size, 2);
assert.equal(s.getRandom(() => 0), 3);
assert.equal(s.getRandom(() => 0.99), 2);
assert.equal(s.remove(2), true);
assert.equal(s.remove(3), true);
assert.equal(s.size, 0);
console.log('Task 3 passed');
```

```output
Task 3 passed
```

**Task 4.** Two patterns: the prefix sum `p[j] - p[i] = k` marks a subarray, and a `Map` finds the earlier prefix `p[j] - k` in `O(1)`. Keep only the **first** index of each prefix, because the earliest start gives the longest length; the empty prefix `0` sits at index `-1`:

```js
const assert = require('node:assert/strict');

function longestSubarrayWithSum(nums, k) {
  const firstSeen = new Map([[0, -1]]);
  let sum = 0;
  let best = 0;
  for (let i = 0; i < nums.length; i += 1) {
    sum += nums[i];
    if (firstSeen.has(sum - k)) {
      best = Math.max(best, i - firstSeen.get(sum - k));
    }
    if (!firstSeen.has(sum)) {
      firstSeen.set(sum, i);
    }
  }
  return best;
}

assert.equal(longestSubarrayWithSum([1, -1, 5, -2, 3], 3), 4);
assert.equal(longestSubarrayWithSum([-2, -1, 2, 1], 1), 2);
assert.equal(longestSubarrayWithSum([1, 2, 3], 7), 0);
assert.equal(longestSubarrayWithSum([0, 0, 0], 0), 3);
console.log('Task 4 passed');
```

```output
Task 4 passed
```

**Task 5.** The assertions come first and are written against `legacyCost`; the grid loop then proves the rewrite equal on `3 * 8 * 4` inputs. Guard first, named constants instead of magic numbers, and the weight tiers moved into a helper:

```js
const assert = require('node:assert/strict');

function legacyCost(w, d, e) {
  var r = 0;
  if (w > 0) {
    if (w <= 1) { r = 5; } else { if (w <= 5) { r = 8; } else { r = 8 + (w - 5) * 2; } }
    if (d > 100) { r = r + 10; }
    if (e === true) { r = r * 2; }
  } else {
    r = -1;
  }
  return r;
}

const LONG_DISTANCE = 100;
const LONG_SURCHARGE = 10;
const EXPRESS_FACTOR = 2;

function baseCost(weight) {
  if (weight <= 1) {
    return 5;
  }
  if (weight <= 5) {
    return 8;
  }
  return 8 + (weight - 5) * 2;
}

function shippingCost(weight, distance, express) {
  if (weight <= 0) {
    return -1;
  }
  let cost = baseCost(weight);
  if (distance > LONG_DISTANCE) {
    cost += LONG_SURCHARGE;
  }
  return express === true ? cost * EXPRESS_FACTOR : cost;
}

assert.equal(legacyCost(1, 50, false), 5);
assert.equal(legacyCost(3, 150, false), 18);
assert.equal(legacyCost(8, 50, true), 28);
assert.equal(legacyCost(0, 10, false), -1);
assert.equal(legacyCost(6, 101, true), 40);

for (const w of [-1, 0, 1, 2, 5, 6, 10, 0.5]) {
  for (const d of [0, 100, 101]) {
    for (const e of [true, false, undefined, 'yes']) {
      assert.equal(shippingCost(w, d, e), legacyCost(w, d, e), `w=${w} d=${d} e=${e}`);
    }
  }
}
console.log('Task 5 passed');
```

```output
Task 5 passed
```

**Task 6.** Multi-source BFS: queue every rotten cell first, then spread level by level; each completed level is one minute. A cell is marked when it is enqueued, and a leftover fresh count means `-1`. A `Set` of keys records the rotten cells:

```js
const assert = require('node:assert/strict');

function minutesToRot(grid) {
  const rotten = new Set();
  const queue = [];
  let fresh = 0;
  for (let r = 0; r < grid.length; r += 1) {
    for (let c = 0; c < grid[r].length; c += 1) {
      if (grid[r][c] === 'F') {
        fresh += 1;
      } else if (grid[r][c] === 'R') {
        rotten.add(`${r},${c}`);
        queue.push([r, c]);
      }
    }
  }
  let minutes = 0;
  let head = 0;
  while (fresh > 0 && head < queue.length) {
    const levelEnd = queue.length;
    while (head < levelEnd) {
      const [r, c] = queue[head];
      head += 1;
      for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const nr = r + dr;
        const nc = c + dc;
        if (grid[nr] !== undefined && grid[nr][nc] === 'F' && !rotten.has(`${nr},${nc}`)) {
          rotten.add(`${nr},${nc}`);
          queue.push([nr, nc]);
          fresh -= 1;
        }
      }
    }
    minutes += 1;
  }
  return fresh === 0 ? minutes : -1;
}

assert.equal(minutesToRot(['RF.', 'FF.', '.FF']), 4);
assert.equal(minutesToRot(['R.F']), -1);
assert.equal(minutesToRot(['R.', '..']), 0);
assert.equal(minutesToRot(['RF', '.F']), 2);
const grid = ['RF', 'FF'];
minutesToRot(grid);
assert.deepEqual(grid, ['RF', 'FF']);
console.log('Task 6 passed');
```

```output
Task 6 passed
```

### Marking Part B

Add up Parts A and B and compare with the pass mark.

**Next:** [Mixed practice](mixed-practice.md)
