# Dynamic Programming: Memoization (Top-Down)

> **Phase 7 · Topic 12 of 16 · Level 4 · Estimated time: 12 hours**
> **Prerequisites:** [Depth-First Search (DFS)](../../07-problem-solving-patterns/11-depth-first-search/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Some recursive programs are correct and still useless, because they answer the same small question millions of times. A function that counts the ways to climb 50 stairs by trying every step choice would need billions of calls. Add a **cache** (a notebook of answers already found) and the same function finishes in 50 steps. That one idea is called **memoization**, and it is the entrance to **dynamic programming** (usually shortened to DP).

You meet it wherever a big question is built from smaller copies of itself:

- **Text tools:** spell checkers measure how many edits turn one word into another (edit distance). A "diff" tool finds the longest common subsequence of two files.
- **Planning and packing:** which items fit in a backpack for the most value, can a set of prices hit a budget exactly, how many ways can an amount be paid in coins.
- **Counting routes:** paths through a map, grid or staircase, decoding a message of digits, splitting a sentence into words.
- **Games:** a game engine stores every position it has already scored, so a position reached by two different move orders is evaluated once.

In interviews DP is a famous hurdle. The good news is that the top-down form is not new machinery. You already know recursion and backtracking; here you add **one lookup before the work and one store after it**, and you learn to describe a problem with a small **state**.

The previous topics searched, walked and listed. This topic **counts or optimises** without listing, and it asks one new question: *how many different questions does this recursion really ask?*

## B. Prerequisites

- Recursion, base cases and the call stack: [Basic Recursion Intuition](../../02-logic-building/08-recursion-intuition/lesson.md) and [Recursion, the Call Stack and Base Cases](../../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md).
- The tree of choices, and returning numbers or booleans instead of lists: [Recursion and Backtracking](../../07-problem-solving-patterns/07-recursion-and-backtracking/lesson.md).
- `Map` with `get`, `set`, `has`, and `Set`: [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md).
- Two-dimensional arrays: [Matrices and Two-Dimensional Arrays](../../03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md).
- Counting calls as a tree, and the idea of caching: [Analyzing Loops and Recursion](../../04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md) and [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md).

## C. Explanation from zero

### C.1 The student who re-solves the same sum

A teacher asks a student: "What is 17 + 26 + 38 + 49?" The student adds `17 + 26` and writes 43 on a sticky note. Later the teacher asks "What is 17 + 26 + 38?" A student without notes adds again from scratch. A student with notes reads 43 off the sticky note and adds 38. The second student does **less work for the same answers**.

Memoization is the sticky note. The word comes from "memo", a short written reminder. A function writes down each answer the first time it computes it, and looks in its notes before computing anything.

### C.2 Overlapping subproblems

Take the Fibonacci numbers: each one is the sum of the two before it, with `fib(0) = 0` and `fib(1) = 1`. The direct recursion is `fib(n) = fib(n - 1) + fib(n - 2)`. Draw the calls for `fib(5)`:

```text
                      fib(5)
                    /        \
               fib(4)          fib(3)
              /     \          /    \
          fib(3)   fib(2)   fib(2)  fib(1)
          /   \    /   \    /   \
      fib(2) fib(1) ...    ...
```

`fib(3)` appears twice, `fib(2)` three times. When the tree contains the **same call with the same arguments** in many places, the problem has **overlapping subproblems**. The tree has about `1.6^n` calls, yet only `n + 1` different questions exist: `fib(0)` to `fib(n)`. Backtracking had no such repetition: every path was different. The signal to look for is **the same arguments appearing again in different branches**.

### C.3 The state: what the answer depends on

A **state** is the smallest set of facts that fully decides the answer of a subproblem. For `fib(n)` the state is just `n`. For "ways to cross a grid from cell (row, col)" the state is the two numbers `row` and `col`: how you arrived does not matter, only where you stand. For house robbing the state is "which house am I looking at", because the earlier choices only matter through that position.

Choosing the state is the real skill of DP. Test it with this sentence:

```text
best(state) = the answer for the part of the problem that is still left
```

If you can say that sentence in plain words and the answer really depends on nothing else, the state is right. Too little in the state gives wrong answers (Mistake 3). Too much gives correct answers but more states than needed, so more time.

### C.4 Top-down: recursion plus a cache

**Top-down** means we start from the big question and let the recursion ask smaller ones, exactly as you did in backtracking. The cache gives the recursion a memory:

```text
best(state):
    if the state is a base case: return its known answer
    if the cache has state: return the cached answer     <- new line 1
    compute the answer from best(smaller states)
    store the answer in the cache under state            <- new line 2
    return the answer
```

Each different state is computed **once**. Every later request is answered by a lookup. The recursion tree shrinks from a bushy tree to a thin spine with short stubs where lookups happen.

### C.5 The cost formula

```text
time = (number of different states) x (work done in one state, excluding the recursive calls)
```

For `fib(n)` there are about `n` states and each does one addition, so O(n). For the grid with `rows x cols` cells there are `rows x cols` states and each does one addition: O(rows x cols). For the longest common subsequence of strings of lengths `a` and `b` there are about `a x b` states, each doing O(1) work: O(a x b). Space is the cache (one entry per state) plus the recursion depth.

A cache only helps if the number of states is small. If every state is different (permutations of 10 items), memoizing stores millions of entries and saves nothing.

## D. Syntax and rules

No new JavaScript appears: functions, `Map`, arrays and recursion. The one shape to learn:

```js
function solve(input) {
  const memo = new Map();              // the notebook: key -> answer

  function best(state) {               // inner function sees input and memo
    if (/* base case */ false) {
      return 0;
    }
    if (memo.has(state)) {             // look before working
      return memo.get(state);
    }
    const answer = 0;                  // combine best(smaller states) here
    memo.set(state, answer);           // write before returning
    return answer;
  }

  return best(0);                      // the state that means "the whole problem"
}
```

Piece by piece: `memo` is created **inside** `solve`, so each top-level call gets a fresh notebook. `best` is an inner function, so it shares `memo` and `input` without passing them down. `memo.has(state)` is asked before `memo.get(state)`.

### Choosing a key

| State | Cache | Key |
|---|---|---|
| One whole number (`n`, an index, a remainder) | `Map`, or an array filled with a marker | the number itself |
| Two numbers (row and column, two string positions) | `Map` with a string key, or an array of arrays | `` `${row},${col}` `` |
| Three or more facts | `Map` with a string key | `` `${a},${b},${c}` `` |
| A set of choices already made | `Map` with a string key | a sorted, joined description |

### Rules, with reasons

1. **Write the state sentence first** (`best(...)` is the answer for ...). It prevents most bugs.
2. **Base cases come first**, then the cache lookup, then the work. A base case is already cheap, so it is not stored.
3. **Store before every return** that comes after real work. A missing `set` makes the code correct and slow.
4. **Ask `has`, not "is the value truthy".** A stored answer of `0`, `false` or `''` is falsy and would be recomputed (Mistake 2).
5. **Join key parts with a separator.** `` `${r}${c}` `` makes `(1, 11)` and `(11, 1)` both `'111'`. Use `` `${r},${c}` ``.
6. **Never use an array as a Map key.** `[1, 2]` is a new object each time and never matches.
7. **Create the cache per top-level call** unless every call uses the same fixed rules (Mistake 4).
8. **State the cost as states x work per state**, say what each variable means, and add the cache to the space.
9. **Mind the depth.** Top-down recursion can be as deep as the longest chain of states. Node allows roughly ten thousand frames (Mistake 5).
10. **Counts can outgrow safe whole numbers** (above 9,007,199,254,740,991 a JavaScript number loses digits). The problems here stay below that.

### How to decide the recurrence

For a **counting** problem, add the answers of the options. For an **optimising** problem, take `Math.max` or `Math.min` of the options. For a **yes/no** problem, combine with `||`. The options are the same choices you listed in backtracking, but each option is a call to a smaller state instead of a longer path.

| Problem | State | Recurrence in words |
|---|---|---|
| Climbing stairs | steps left | ways(left) = ways(left - 1) + ways(left - 2) |
| Grid paths | (row, col) | routes(down) + routes(right) |
| House robber | index | max(skip: best(index + 1), take: value + best(index + 2)) |
| 0/1 knapsack | (index, room left) | max(skip, take if it fits) |
| Subset sum | (index, amount left) | can(skip) or can(take) |
| Longest common subsequence | (i, j) | equal letters: 1 + best(i + 1, j + 1); else max of dropping one |
| Edit distance | (i, j) | equal: best(i + 1, j + 1); else 1 + min(insert, delete, replace) |
| Word break | start position | some word fits at start and can(start + word length) |
| Partitions of n | (amount left, largest part allowed) | use the part, or allow only smaller parts |
| Take-from-a-pile game | stones left | I win if some move leaves the opponent in a losing state |

## E. Code examples

### Example 1: Fibonacci with and without a cache

**The problem in words.** Compute `fib(n)` and count how many calls each version makes.

**The plan.**

```text
plain: fib(n) = fib(n - 1) + fib(n - 2), base cases n < 2
memo:  same, but check the Map before working and set the Map before returning
```

**The code and its verified output.**

```js
function fibPlain(n, counter) {
  counter.calls += 1;
  if (n < 2) {
    return n;
  }
  return fibPlain(n - 1, counter) + fibPlain(n - 2, counter);
}

function fibMemo(n, memo, counter) {
  counter.calls += 1;
  if (n < 2) {
    return n;
  }
  if (memo.has(n)) {
    return memo.get(n);
  }
  const answer = fibMemo(n - 1, memo, counter) + fibMemo(n - 2, memo, counter);
  memo.set(n, answer);
  return answer;
}

const plainCounter = { calls: 0 };
const memoCounter = { calls: 0 };
console.log('plain', fibPlain(20, plainCounter), plainCounter.calls);
console.log('memo ', fibMemo(20, new Map(), memoCounter), memoCounter.calls);
```

```output
plain 6765 21891
memo  6765 39
```

**Line by line.**

1. `counter.calls += 1` counts every call, including those that stop at once. An object is used so all calls share one counter.
2. `n < 2` is the base case: `fib(0) = 0` and `fib(1) = 1`.
3. `fibPlain` calls itself twice, so the same work is repeated: 21,891 calls for `n = 20`.
4. `memo.has(n)` is the lookup. On a hit we return without any recursive call.
5. `memo.set(n, answer)` writes the notebook entry after the work is done.
6. 39 calls is `2n - 1`: each of the 19 states from 2 to 20 makes two calls, and the first call is the top one.

### Example 2: Grid paths with a string key

**The problem in words.** A robot starts at the top-left of a grid and moves only right or down to the bottom-right cell. Some cells are walls. Count the routes.

**The plan.**

```text
routesFrom(row, col):
    outside the grid or a wall: 0 routes;  the last cell: 1 route
    cached? return it
    answer = routesFrom(row + 1, col) + routesFrom(row, col + 1); store; return
```

**The code and its verified output.**

```js
function countGridPaths(rows, cols, walls) {
  const wallKeys = new Set(walls.map((wall) => wall[0] + ',' + wall[1]));
  const memo = new Map();

  function routesFrom(row, col) {
    const key = row + ',' + col;
    if (row >= rows || col >= cols || wallKeys.has(key)) {
      return 0;
    }
    if (row === rows - 1 && col === cols - 1) {
      return 1;
    }
    if (memo.has(key)) {
      return memo.get(key);
    }
    const answer = routesFrom(row + 1, col) + routesFrom(row, col + 1);
    memo.set(key, answer);
    return answer;
  }

  return { total: routesFrom(0, 0), statesStored: memo.size };
}

console.log(JSON.stringify(countGridPaths(3, 3, [])));
console.log(JSON.stringify(countGridPaths(3, 3, [[1, 1]])));
console.log(JSON.stringify(countGridPaths(18, 18, [])));
```

```output
{"total":6,"statesStored":8}
{"total":2,"statesStored":7}
{"total":2333606220,"statesStored":323}
```

**Line by line.**

1. The state is two numbers, so the key joins them with a comma: `'1,2'`.
2. A wall key is built the same way, so `wallKeys.has(key)` is a fast check.
3. Outside the grid or on a wall there are no routes, which is a number (0), so the sum still works.
4. The last cell counts as one route. It is not stored because it is a base case.
5. A 3 by 3 grid has 9 cells, and 8 get stored (all but the last). An 18 by 18 grid would take billions of calls without a cache; with it, only 323 entries are stored.

### Example 3: House robber, take or skip

**The problem in words.** Houses stand in a row, each holding some loot. Robbing two neighbouring houses sets off an alarm. Return the most loot possible.

**The plan.**

```text
bestFrom(index) = the most loot from houses[index] and later houses
    past the end: 0
    skip this house: bestFrom(index + 1)
    take this house: houses[index] + bestFrom(index + 2)    (the neighbour is off limits)
    answer = the larger one
```

**The code and its verified output.**

```js
function mostLoot(houses) {
  const memo = new Map();

  function bestFrom(index) {
    if (index >= houses.length) {
      return 0;
    }
    if (memo.has(index)) {
      return memo.get(index);
    }
    const skip = bestFrom(index + 1);
    const take = houses[index] + bestFrom(index + 2);
    const answer = Math.max(skip, take);
    memo.set(index, answer);
    return answer;
  }

  return bestFrom(0);
}

console.log(mostLoot([2, 7, 9, 3, 1]), mostLoot([5]), mostLoot([]));
```

```output
12 5 0
```

**Line by line.**

1. The state is one number, `index`. What happened before index does not change what is possible from index onward, because the only rule is about neighbours, and we jump over the neighbour when we take.
2. `skip` and `take` are the two choices, like "skip or take" in subsets, but each is a call on a smaller state.
3. `Math.max` picks the better option, because this is an optimising problem.
4. `[2, 7, 9, 3, 1]` gives 12: take 2, 9 and 1. Taking 7 and 3 gives only 10.

### Example 4: Longest common subsequence, two indexes

**The problem in words.** A **subsequence** keeps letters in their original order but may skip letters (`ace` is a subsequence of `abcde`). Return the length of the longest subsequence that two strings share.

**The plan.**

```text
best(i, j) = longest match between first from i onward and second from j onward
    either string used up: 0
    letters equal: 1 + best(i + 1, j + 1)
    otherwise: the larger of best(i + 1, j) and best(i, j + 1)
```

**The code and its verified output.**

```js
function longestCommonSubsequence(first, second) {
  const memo = [];
  for (let row = 0; row <= first.length; row += 1) {
    memo.push(new Array(second.length + 1).fill(-1)); // -1 means "not computed yet"
  }
  let calls = 0;

  function best(i, j) {
    calls += 1;
    if (i === first.length || j === second.length) {
      return 0;
    }
    if (memo[i][j] !== -1) {
      return memo[i][j];
    }
    let answer;
    if (first[i] === second[j]) {
      answer = 1 + best(i + 1, j + 1);
    } else {
      answer = Math.max(best(i + 1, j), best(i, j + 1));
    }
    memo[i][j] = answer;
    return answer;
  }

  return { length: best(0, 0), calls };
}

console.log(JSON.stringify(longestCommonSubsequence('ABCBDAB', 'BDCABA')));
console.log(JSON.stringify(longestCommonSubsequence('abc', 'xyz')));
```

```output
{"length":4,"calls":54}
{"length":0,"calls":19}
```

**Line by line.**

1. The cache is an array of arrays, one slot for every pair `(i, j)`. `-1` is the marker because a real answer is never negative.
2. A slot can hold a legitimate `0`, so we compare with `-1` instead of testing "truthy".
3. When the letters match, taking the match is always at least as good as skipping, so there is only one call.
4. Otherwise we try dropping a letter of either string and keep the better one.
5. The strings have 7 and 6 letters, so there are at most `7 x 6 = 42` states, each with O(1) work. Plain recursion could take about `2^13` calls on the same input.

## F. Manual dry runs

### Dry run 1: `fibMemo(4)` with a cache

Each row is one call. The cache is shown after the call finishes.

| Step | Call | What happens | Cache after |
|---|---|---|---|
| 1 | `fib(4)` | not cached, calls `fib(3)` | empty |
| 2 | `fib(3)` | not cached, calls `fib(2)` | empty |
| 3 | `fib(2)` | calls `fib(1)` (returns 1) and `fib(0)` (returns 0), stores 1 | 2: 1 |
| 4 | `fib(3)` continues | calls `fib(1)` (returns 1), stores 1 + 1 = 2 | 2: 1, 3: 2 |
| 5 | `fib(4)` continues | calls `fib(2)`: cache hit, returns 1 | 2: 1, 3: 2 |
| 6 | `fib(4)` finishes | stores 2 + 1 = 3 | 2: 1, 3: 2, 4: 3 |

The only repeated question, `fib(2)`, was answered by a lookup in step 5. Total calls: 7 (that is `2 x 4 - 1`).

### Dry run 2: `mostLoot([3, 1, 4])`

| Step | Call | What happens | Stored |
|---|---|---|---|
| 1 | `bestFrom(0)` | skip: calls `bestFrom(1)` | |
| 2 | `bestFrom(1)` | skip: calls `bestFrom(2)` | |
| 3 | `bestFrom(2)` | skip `bestFrom(3)` = 0; take 4 + `bestFrom(4)` = 4 + 0; max is 4 | 2: 4 |
| 4 | `bestFrom(1)` | take 1 + `bestFrom(3)` = 1; max(4, 1) = 4 | 1: 4 |
| 5 | `bestFrom(0)` | take 3 + `bestFrom(2)`: **cache hit** 4, so 7; max(4, 7) = 7 | 0: 7 |

The answer is 7 (houses 0 and 2). Step 5 reused the note from step 3.

## G. Common mistakes

### Mistake 1: Computing the answer but never storing it

**What you will see.** The answers are right, but the program is as slow as plain recursion. A call counter shows no savings.

```js
function fibForgot(n, memo) {
  if (n < 2) {
    return n;
  }
  if (memo.has(n)) {
    return memo.get(n);
  }
  return fibForgot(n - 1, memo) + fibForgot(n - 2, memo); // no memo.set: the cache stays empty
}
```

**Why it happens.** The lookup exists, but nothing ever fills the notebook.

**How to fix it.** Put the result in a `const answer`, call `memo.set(key, answer)`, and return `answer`.

### Mistake 2: Checking whether the cached value is truthy

**What you will see.** Correct answers, but far too many calls whenever some answers are `0`, `false` or an empty string.

```js
function routesFromWrong(memo, key) {
  if (memo.get(key)) {          // wrong: a stored 0 is falsy, so it is "not found"
    return memo.get(key);
  }
  return undefined;
}
```

**Why it happens.** `if (memo.get(key))` asks "is the value truthy", not "is the key present".

**How to fix it.** Use `memo.has(key)`. With an array cache, compare with a marker that no real answer equals (`-1`, or `undefined`) using `!==`.

### Mistake 3: A state that forgets a fact

**What you will see.** A wrong answer, often too large or too small, and no error at all.

```js
function brokenGridPaths(rows, cols) {
  const memo = new Map();
  function routes(row, col) {
    if (row === rows - 1 || col === cols - 1) {
      return 1;
    }
    if (memo.has(row)) {
      return memo.get(row);       // wrong: the key ignores col
    }
    const answer = routes(row + 1, col) + routes(row, col + 1);
    memo.set(row, answer);
    return answer;
  }
  return routes(0, 0);
}

console.log(brokenGridPaths(4, 4));
```

```output
40
```

**Why it happens.** The answer for a 4 by 4 grid is 20. The key `row` makes cells in the same row share one note, even though they have different answers.

**How to fix it.** Ask "what does this answer depend on?" and put **all** of it in the key: `` `${row},${col}` ``.

### Mistake 4: Keys that collide or never match, and caches in the wrong place

**What you will see.** Wrong answers (collision), no savings at all (never matching), or answers that are right for the first input and wrong for the next (cache at the wrong level).

```js
const sharedMemo = new Map();                   // wrong place if the rules change between calls

function keyGlued(row, col) {
  return '' + row + col;                        // (1, 11) and (11, 1) both give '111'
}

function keyAsArray(row, col) {
  const key = [row, col];
  sharedMemo.set(key, 1);
  return sharedMemo.has([row, col]);            // always false: two different array objects
}
```

**Why it happens.** Strings are compared by their characters, but arrays are compared by identity (whether they are the very same object). Without a separator, different pairs can give the same string. And a cache created outside the function keeps notes from an earlier call, even if the call used different coins or a different step limit.

**How to fix it.** Build keys as `` `${row},${col}` ``. Create the `Map` inside the top-level function. Share a cache across calls only when the rules never change.

### Mistake 5: Recursion that is too deep

**What you will see.** A crash for large inputs, even though the cache is correct.

```text
RangeError: Maximum call stack size exceeded
```

**Why it happens.** Top-down DP is recursion, so the call stack holds one frame for every state in the current chain. A chain of 20,000 states, such as `fib(20000)`, needs 20,000 frames, and Node stops at roughly ten thousand.

**How to fix it.** Read the constraints. For depths of a few thousand, top-down is fine. For very long chains, use a loop that fills answers from the small states upward, which the next topic teaches (tabulation).

## H. Guided exercises

### Guided exercise 1: Predict the calls

How many calls does `fibMemo(6)` make with a fresh cache (counting every call, including base cases and cache hits)? How many entries does the cache hold at the end?

<details><summary>Check your answer</summary>

The calls follow `2n - 1`, so `2 x 6 - 1 = 11`. The cache holds the states 2 to 6, which is **5** entries. Check by hand: `fib(6)` calls `fib(5)` and `fib(4)`. Every state from 2 up makes two calls, and the base cases and hits finish at once.

</details>

### Guided exercise 2: Choose the state for stairs

You may climb 1, 2 or 3 steps at a time. Write the state sentence and the recurrence for the number of ways to climb `n` steps.

<details><summary>Check your answer</summary>

State: `ways(left)` is the number of ways to climb the `left` steps that remain. Recurrence: `ways(left) = ways(left - 1) + ways(left - 2) + ways(left - 3)`, skipping any term where the argument would be negative. Base: `ways(0) = 1` (stop climbing: one way, the empty plan). The state is one number, so the cache is a `Map` keyed by `left`. There are `n` states with three additions each: O(n) time.

</details>

### Guided exercise 3: Count the states

Longest common subsequence of strings of 300 and 200 letters: how many states, and about how many steps in total? Why is plain recursion hopeless?

<details><summary>Check your answer</summary>

States: `(i, j)` with `i` from 0 to 300 and `j` from 0 to 200, so `301 x 201 = 60,501` at most. Each does O(1) work, so about 60,000 steps. Plain recursion can make up to roughly `2^500` calls, since each mismatch branches in two. That is the gap between "instant" and "never finishes".

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems: counting calls, Fibonacci-style and stair sequences, grid paths, house robber, coin change, decoding, word break, subset sum, knapsack, common subsequences, edit distance, partitions and games.

Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson. Write the state sentence in a comment before any code.
2. Re-read section G, then do 11 to 20.
3. For 21 to 30, say the recurrence in words, then code it, then count the calls with and without the cache.
4. For 31 to 40, work out the number of states and the work per state before you run anything.
5. Treat 41 to 50 as interview practice: name the state, the recurrence and the cost in one minute.
6. Do not open a solution until you have attempted the problem.

## J. Mastery checklist

- [ ] I can recognise overlapping subproblems by drawing a call tree and spotting repeated calls.
- [ ] I can write the state sentence `best(...)` for a new problem and name every fact the answer depends on.
- [ ] I can add a cache to a recursion using the pattern: base case, lookup, work, store, return.
- [ ] I can pick a key: a number, a joined string for two or more facts, or an array of arrays.
- [ ] I can explain why `memo.has(key)` is safer than checking whether the stored value is truthy.
- [ ] I can compute the cost as states x work per state, and the space as cache plus recursion depth.
- [ ] I can count calls with and without a cache and explain the difference.
- [ ] I can turn a counting recursion into a maximum, a minimum or a yes/no recursion by changing how the options combine.
- [ ] I can say when memoization will not help because every state is different.
- [ ] I can predict when top-down recursion will overflow the call stack.

## K. Revision

### Recap

Memoization adds a notebook to a recursion: look up the state before working, store the answer before returning. It helps when the recursion tree repeats the same calls (overlapping subproblems) and the number of different states is small. The skill is choosing the **state**, the facts the answer depends on, then writing the recurrence for counting (add), optimising (max or min) or deciding (or). The cost is the number of states times the work per state.

### Rules to remember

- Write the state sentence first; put every fact the answer depends on into the key.
- Base cases, then lookup, then work, then store, then return.
- Use `memo.has(key)`, never a truthiness test on the stored value.
- Join key parts with a separator, and never use an array as a `Map` key.
- Create the cache inside the top-level call unless the rules never change.
- Time is states x work per state; space is the cache plus the recursion depth.
- A cache cannot help when states almost never repeat.
- Very deep chains overflow the stack: check the constraints.

### Self-test

1. What makes a problem suitable for memoization?

<details><summary>Answer</summary>

Overlapping subproblems: the recursion asks the same question (same arguments) in many branches, and the number of different questions is small.

</details>

2. What is a "state"?

<details><summary>Answer</summary>

The smallest set of facts that fully decides the answer of a subproblem, such as `n`, `(row, col)` or `(index, amount left)`. It is also the key of the cache.

</details>

3. Why is `if (memo.get(key))` a bug?

<details><summary>Answer</summary>

A stored answer of `0`, `false` or `''` is falsy, so the check treats it as missing and recomputes it. Use `memo.has(key)` or compare with a marker such as `-1`.

</details>

4. A memoized function has 1,000 states, and each does 5 steps of work besides the recursive calls. What is the time?

<details><summary>Answer</summary>

States x work per state = `1,000 x 5 = 5,000` steps, which is O(states). The cache adds O(1,000) space.

</details>

5. Why did `brokenGridPaths(4, 4)` print 40 instead of 20?

<details><summary>Answer</summary>

The key was only `row`, so different cells in the same row shared one note and read each other's answers. The state must include `col` too.

</details>

**Previous:** [Depth-First Search (DFS)](../11-depth-first-search/lesson.md) · **Next:** [Dynamic Programming: Tabulation (Bottom-Up)](../13-dp-tabulation/lesson.md)
