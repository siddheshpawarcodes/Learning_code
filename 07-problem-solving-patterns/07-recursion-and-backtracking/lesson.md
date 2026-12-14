# Recursion and Backtracking

> **Phase 7 · Topic 7 of 16 · Level 3 · Estimated time: 12 hours**
> **Prerequisites:** [Binary Search on the Answer Space](../../07-problem-solving-patterns/06-binary-search-on-answer-space/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Some questions cannot be answered by a formula or by one clever pass over the data. They ask you to **find, list or count every way** something can be arranged: every team of three from ten players, every order in which a delivery van can visit five shops, every placement of eight queens on a chessboard so none attacks another, every way to split a sentence into dictionary words. The honest method is to try the possibilities one decision at a time, and to **step back and try something else** when a decision leads nowhere. That method is **backtracking**.

You meet it in real programs more often than you might think:

- **Puzzle and game solvers:** Sudoku helpers, crossword fillers, chess and Go engines (the search is much larger than ours, but the skeleton is the same).
- **Configuration and scheduling:** "assign these tasks to these workers with no clashes", "pick a set of products under a budget".
- **Text and search:** auto-complete over a letter grid (word games), finding every way to type a phone number as letters, splitting text into valid words.
- **Testing:** generating every combination of options (browser, language, plan) to test.

In DSA interviews, subsets, permutations, combinations, "generate parentheses", "N-Queens" and "word search" are standard. They all use one template that you will learn here, so learning that template once solves a whole family.

The previous topics searched **sorted data** or an **answer range**, where each step threw away half of the work. Backtracking is different: the work really is large, and the skill is to **organise** it, **prune** hopeless parts early, and **measure** how big it is before you run it.

## B. Prerequisites

You should already be comfortable with these ideas. Each item links to the lesson that taught it.

- Functions that call themselves, base cases and the call stack: [Basic Recursion Intuition](../../02-logic-building/08-recursion-intuition/lesson.md) and [Recursion, the Call Stack and Base Cases](../../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md).
- Arrays, `push`, `pop`, and loops over an array: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- The fact that an array is shared by reference, and that `[...array]` makes a copy: [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Two-dimensional arrays (grids): [Matrices and Two-Dimensional Arrays](../../03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md).
- Counting the work of a recursion as a tree of calls: [Analyzing Loops and Recursion](../../04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md).

## C. Explanation from zero

### C.1 A walk through a maze of decisions

Imagine a combination lock with three wheels, each with the digits `0` and `1`. You do not know the code, so you try combinations in an organised way: set wheel one to `0`, then wheel two to `0`, then wheel three to `0`, test. Then change **only the last wheel** to `1` and test. Then go back one wheel, change it, and try both settings of the last wheel again.

Notice three things. You make **one decision at a time**. After the last decision you **check** the result. And to try the next possibility you **undo** the most recent decision and choose differently. That undoing is the "back" in backtracking. It is the same as walking a maze: when you reach a dead end you return to the last junction and take another turn. You never teleport, you retrace.

### C.2 The tree of calls

A recursive function that makes one decision per call draws a **tree**. The first call is the **root**. Each decision it can make is a **branch** leading to a call one level lower. A call with no calls below it is a **leaf**: either the path is complete (a solution) or it is a dead end.

```text
                 (nothing chosen)
                /                \
          wheel1=0                wheel1=1
          /      \                /      \
   wheel2=0   wheel2=1     wheel2=0   wheel2=1      ... and so on
```

The string of decisions from the root down to a call is the **path** (also called the partial solution). The call stack holds exactly the current path, so the computer "remembers" where you are in the maze for free. Backtracking is a **depth-first walk** over this tree: go down as far as you can, come back one step, go down the next branch.

### C.3 Choose, explore, un-choose

Every backtracking function does the same three things around each decision:

```text
for each possible choice at this step:
    choose it        (add it to the path, mark it used)
    explore          (recursive call for the next step)
    un-choose it     (remove it from the path, unmark it)
```

The un-choose step puts the shared state back **exactly** as it was before the choose step. That matters because a single `path` array is shared by all calls: if you forget to restore it, the next branch begins with leftovers from the last one. Think of it as returning every tool to its hook before the next job.

Where does a solution get recorded? Either at **every** call (subsets: every path is a valid subset) or only when the path is **complete** (permutations: only a path with all items is an ordering). A recorded path must be a **copy** (`[...path]`), because `path` keeps changing afterwards.

### C.4 Three questions that design any backtracking function

Before writing code, answer these in plain English:

1. **What is one choice?** (take this item, put a queen in this column, move in this direction)
2. **When is the path complete?** (all items placed, `k` items chosen, the word is fully matched)
3. **When is a path hopeless?** (the total is already too big, two queens attack, we left the grid) This is the **pruning** rule.

### C.5 The four families you will meet

| Family | One choice | State besides the path | Number of leaves |
|---|---|---|---|
| **Subsets** | take or skip an item (or "pick the next item at index `start` or later") | a `start` index so we never go backwards | `2^n` subsets |
| **Permutations** | pick any item not used yet | a `used` flag per item | `n!` orderings |
| **Combinations** | pick a later item until `k` are chosen | a `start` index | `n choose k` |
| **Constraint search** | place a queen, a letter, a step | rows or cells already taken | as many as survive pruning |

A **subset** ignores order (`{1, 2}` and `{2, 1}` are the same subset). A **combination** is a subset with a fixed size `k`. A **permutation** uses order (`12` and `21` differ). The `start` index is what makes a subset ignore order: after choosing item `index`, the next choices come only from `index + 1` onward, so `{2, 1}` is never built.

### C.6 Pruning: cutting off hopeless branches

**Pruning** means abandoning a branch as soon as you can prove it cannot lead to a solution, so you never walk below it. Picture a gardener cutting a diseased branch: everything that would have grown from it disappears with one cut.

For "choose numbers that add to 7", once the running total passes 7 no further positive number can fix it, so we stop at once. If the candidates are **sorted**, the first candidate that is too big proves that every later one is too big too, so a `break` (not `continue`) cuts the whole rest of the loop.

Pruning never changes the answer; it only skips work that could not have mattered. The rule must be **safe**: you may prune only when you are certain. A pruning rule that is wrong silently loses solutions, so test against a version without it on small inputs.

### C.7 Duplicates in the input

With input `[1, 2, 2]` the two `2`s are different positions but the same value, so a naive subset search produces `[1, 2]` twice. The standard cure: **sort** the items, and inside one loop **skip an item equal to the one chosen just before it at the same level** (`index > start && items[index] === items[index - 1]`). At one level, only the first of a group of equal values may start a branch. Deeper levels still use the later copies, so `[2, 2]` is still produced once. For permutations the same idea uses the `used` flags: skip a copy if its equal twin to the left is not currently in use.

### C.8 Listing, counting, or finding one

The same tree can answer different questions, and the code changes only in what the function **returns**.

| Question | What each call returns | Cost note |
|---|---|---|
| **List** every solution | nothing; it pushes copies into a shared `results` | memory grows with the output |
| **Count** solutions | a number: the sum of its branches' counts | no `results`, no copying |
| **Find one** (exists?) | `true` or `false`; stop at the first `true` | skips the rest of the tree |
| **Best** solution | nothing; it updates a shared `best` | must look at everything unless pruned |

For "find one", the recursive call's result is checked straight away: `if (explore(...)) return true;`. Otherwise the function would go on searching although the answer is known.

### C.9 How big is the tree?

Backtracking is expensive, so estimate before you run.

| Problem | Leaves | Rough time (n = input size) |
|---|---|---|
| all subsets of `n` items | `2^n` | `O(n · 2^n)` (each recorded copy costs up to `n`) |
| all orderings of `n` items | `n!` | `O(n · n!)` |
| all `k`-item combinations | `n choose k` | `O(k · C(n, k))` |
| words of length `n` over `a` letters | `a^n` | `O(n · a^n)` |

The numbers explode: 10 items give 1,024 subsets but 3,628,800 orderings, and 20 items give about a million subsets while 20! is past 2 × 10^18. Backtracking is therefore for **small inputs** (about 20 items for subsets, about 10 for permutations) or for problems where pruning cuts most of the tree. Auxiliary space (not counting the results) is the depth of the recursion, usually `O(n)`, plus any `used` array.

When is backtracking the **wrong** tool? When a formula answers the count (the number of subsets is `2^n`: do not enumerate them), when a greedy rule is correct (next topics), or when many branches repeat the same sub-problem (that is the idea of dynamic programming, a later topic). This topic stays with plain search.

## D. Syntax and rules

No new JavaScript appears: functions, arrays, `for` loops and recursion. What is new is the **shape**. Two templates cover almost everything.

### Template 1: record at every step (subsets, combinations of any size)

```js
function listSubsets(items) {
  const results = [];
  const path = [];

  function explore(start) {
    results.push([...path]); // every path is a valid answer; copy it
    for (let index = start; index < items.length; index += 1) {
      path.push(items[index]); // choose
      explore(index + 1); // explore: only later items
      path.pop(); // un-choose
    }
  }

  explore(0);
  return results;
}
```

Piece by piece: `results` collects answers, `path` is the one shared partial solution, and `explore` is an **inner function** (it can read `items`, `path` and `results` from the outer function, which saves passing them as parameters). `[...path]` spreads the items of `path` into a brand new array. `explore(index + 1)` passes the next allowed start.

### Template 2: record only at the end (permutations, constraint search)

```js
function explore() {
  if (path.length === items.length) {   // the path is complete
    results.push([...path]);
    return;                             // stop: nothing below a complete path
  }
  for (let index = 0; index < items.length; index += 1) {
    if (used[index]) {
      continue;                         // already in the path
    }
    used[index] = true;                 // choose (two changes)
    path.push(items[index]);
    explore();                          // explore
    path.pop();                         // un-choose (both changes)
    used[index] = false;
  }
}
```

### Rules, with reasons

1. **Name the three questions** (choice, complete, hopeless) in a comment before coding.
2. **Check for completeness first**, then loop over the choices. The base case is what stops the recursion.
3. **Every change made before the recursive call is undone right after it.** Write the undo line the moment you write the choose line.
4. **Store copies** of `path`, never `path` itself.
5. **Prune with a test before the recursive call** (so the dead call is never made), and use `break` only when the loop is sorted.
6. **Decide the return type up front:** nothing (list or best), a number (count), or a boolean (find one, with an early `return true`).
7. **Never change the input array while looping over it** unless you restore it; prefer `path` and `used`.
8. **Estimate the tree size** (`2^n`, `n!`, `n choose k`) before running on a big input.
9. For **duplicates**, sort first, then skip equal neighbours at the same level.
10. **Complexity:** state `n`, and say time counts the leaves times the copy cost; space is the recursion depth, plus `results` if you count the output.

## E. Code examples

### Example 1: All subsets

**The problem in words.** Given a list of different numbers, return every subset (including the empty one), each as an array.

**The plan.**

```text
explore(start):
    record a copy of the path
    for each index from start to the end:
        choose items[index]; explore(index + 1); un-choose it
```

**The code and its verified output.**

```js
function listSubsets(items) {
  const results = [];
  const path = [];

  function explore(start) {
    results.push([...path]);
    for (let index = start; index < items.length; index += 1) {
      path.push(items[index]);
      explore(index + 1);
      path.pop();
    }
  }

  explore(0);
  return results;
}

const subsets = listSubsets([1, 2, 3]);
console.log(subsets.map((subset) => '[' + subset.join(',') + ']').join(' '));
console.log(subsets.length, listSubsets([]).length);
```

```output
[] [1] [1,2] [1,2,3] [1,3] [2] [2,3] [3]
8 1
```

**Line by line.**

1. `results.push([...path])` records the current path at **every** call, so the empty path is recorded first.
2. The `for` loop tries each item from `start` onward as the next choice.
3. `path.push(items[index])` chooses; `explore(index + 1)` explores with only later items allowed.
4. `path.pop()` un-chooses, so the next loop turn starts from the same path.
5. Eight subsets for three items is `2 × 2 × 2`. The empty list has exactly one subset, the empty one.

### Example 2: All orderings (permutations)

**The problem in words.** Return every way to arrange all the items of a list, each item used once.

**The plan.**

```text
explore():
    if path holds every item: record a copy and return
    for each index: skip it if used; choose it; explore(); un-choose it
```

**The code and its verified output.**

```js
function listPermutations(items) {
  const results = [];
  const path = [];
  const used = items.map(() => false);

  function explore() {
    if (path.length === items.length) {
      results.push([...path]);
      return;
    }
    for (let index = 0; index < items.length; index += 1) {
      if (used[index]) {
        continue;
      }
      used[index] = true;
      path.push(items[index]);
      explore();
      path.pop();
      used[index] = false;
    }
  }

  explore();
  return results;
}

const orderings = listPermutations(['a', 'b', 'c']);
console.log(orderings.map((order) => order.join('')).join(' '));
console.log(orderings.length, listPermutations([1, 2, 3, 4]).length);
```

```output
abc acb bac bca cab cba
6 24
```

**Line by line.**

1. `used` has one flag per **position**, so equal values at different positions would still count as different items (see Section C.7).
2. The base case records only complete paths and returns, because there is nothing left to choose.
3. The loop starts at `0` every time (not at a `start`), because any unused item may come next.
4. Choose changes two things (`used` and `path`), so un-choose must restore both.
5. Counts: `3! = 6` and `4! = 24`. The results come in "dictionary order" because the loop tries items from left to right.

### Example 3: Combination sum, and what pruning saves

**The problem in words.** Given different positive numbers and a target, list every combination that adds up to the target. A number may be used any number of times. Also count how many calls the search makes, with and without pruning.

**The plan.**

```text
sort the candidates
explore(start, remaining):
    if remaining is 0: record a copy and return
    for index from start:
        if candidate > remaining: break           (pruning: the rest are bigger)
        choose it; explore(index, remaining - candidate); un-choose it
```

Passing `index` (not `index + 1`) allows the same number again, while `start` still prevents going backwards, so `3, 2, 2` is never built beside `2, 2, 3`.

**The code and its verified output.**

```js
function combinationSum(candidates, target) {
  const sorted = [...candidates].sort((a, b) => a - b);
  const results = [];
  const path = [];
  let calls = 0;

  function explore(start, remaining) {
    calls += 1;
    if (remaining === 0) {
      results.push([...path]);
      return;
    }
    for (let index = start; index < sorted.length; index += 1) {
      if (sorted[index] > remaining) {
        break;
      }
      path.push(sorted[index]);
      explore(index, remaining - sorted[index]);
      path.pop();
    }
  }

  explore(0, target);
  return { results, calls };
}

function callsWithoutPruning(sorted, target) {
  let calls = 0;
  function explore(start, remaining) {
    calls += 1;
    if (remaining <= 0) {
      return;
    }
    for (let index = start; index < sorted.length; index += 1) {
      explore(index, remaining - sorted[index]);
    }
  }
  explore(0, target);
  return calls;
}

const found = combinationSum([2, 3, 6, 7], 7);
console.log(JSON.stringify(found.results));
console.log('calls with pruning:', found.calls);
console.log('calls without pruning:', callsWithoutPruning([2, 3, 6, 7], 7));
```

```output
[[2,2,3],[7]]
calls with pruning: 10
calls without pruning: 28
```

**Line by line.**

1. `calls += 1` at the top counts every call, so it measures the size of the tree that was really walked.
2. `remaining === 0` is the "complete" test: the path adds up to the target.
3. `if (sorted[index] > remaining) break;` is the prune. The candidates are sorted, so once one is too large all later ones are too.
4. `explore(index, ...)` allows reuse of the same number.
5. The second function does the same search with no prune and walks into negative totals, which is why it makes 28 calls instead of 10. The answer is the same; only the work differs.

### Example 4: Word search on a grid

**The problem in words.** Given a grid of letters and a word, say whether the word can be spelled by walking to **neighbouring** cells (up, down, left, right), using each cell at most once in the same word.

**The plan.**

```text
for every cell as a start: if explore(row, col, 0) is true, return true
explore(row, col, matched):
    if matched equals the word length: return true
    if outside the grid, or visited, or the letter is wrong: return false
    mark visited; try the 4 neighbours with matched + 1; unmark visited
    return whether any neighbour worked
```

**The code and its verified output.**

```js
function wordExists(grid, word) {
  const rows = grid.length;
  const cols = grid[0].length;
  const visited = grid.map((row) => row.map(() => false));

  function explore(row, col, matched) {
    if (matched === word.length) {
      return true;
    }
    if (row < 0 || col < 0 || row >= rows || col >= cols) {
      return false;
    }
    if (visited[row][col] || grid[row][col] !== word[matched]) {
      return false;
    }
    visited[row][col] = true;
    const found =
      explore(row + 1, col, matched + 1) ||
      explore(row - 1, col, matched + 1) ||
      explore(row, col + 1, matched + 1) ||
      explore(row, col - 1, matched + 1);
    visited[row][col] = false;
    return found;
  }

  for (let row = 0; row < rows; row += 1) {
    for (let col = 0; col < cols; col += 1) {
      if (explore(row, col, 0)) {
        return true;
      }
    }
  }
  return false;
}

const letters = [
  ['A', 'B', 'C'],
  ['S', 'F', 'C'],
  ['A', 'D', 'E'],
];
console.log(wordExists(letters, 'ABCCED'));
console.log(wordExists(letters, 'ABCB'));
```

```output
true
false
```

**Line by line.**

1. The checks in order: the word is fully matched (success), the cell is off the grid, the cell is used or holds the wrong letter. Each failing check is a **prune**: no call goes below it.
2. `visited[row][col] = true` is the choose step; the same cell cannot be used twice in this walk.
3. The four recursive calls are joined by `||`. JavaScript stops at the first `true`, so once a path is found the other directions are not tried: "find one" with an early exit.
4. `visited[row][col] = false` is the un-choose step. A cell blocked in this branch must be free again for other branches.
5. `'ABCB'` is false: the only way to the second `B` would reuse the first one.

## F. Manual dry runs

A **dry run** means executing the code by hand with a table, one row per step.

### Dry run 1: Subsets of `[1, 2]`

Calls to `explore(start)`, with `path` shown after each action.

| Step | Action | `path` | Recorded |
|---|---|---|---|
| 1 | `explore(0)` starts | `[]` | `[]` |
| 2 | choose `1`, call `explore(1)` | `[1]` | `[1]` |
| 3 | choose `2`, call `explore(2)` (loop does not run) | `[1, 2]` | `[1, 2]` |
| 4 | return, un-choose `2` | `[1]` | |
| 5 | loop of `explore(1)` ends, return, un-choose `1` | `[]` | |
| 6 | back in `explore(0)`, next index: choose `2`, `explore(2)` | `[2]` | `[2]` |
| 7 | un-choose `2`, loop ends | `[]` | |

The result is `[], [1], [1, 2], [2]`: four subsets, `2^2`. Notice that `path` is back to `[]` at the end, which is the proof that every choose has its un-choose.

### Dry run 2: Orderings of `a, b, c` (first moves)

| Step | Action | `path` | `used` | Recorded |
|---|---|---|---|---|
| 1 | choose `a` | `a` | a | |
| 2 | choose `b` | `ab` | a, b | |
| 3 | choose `c` (path is complete) | `abc` | a, b, c | `abc` |
| 4 | un-choose `c`; no unused item is left | `ab` | a, b | |
| 5 | un-choose `b`; next unused is `c` | `a` | a | |
| 6 | choose `c` | `ac` | a, c | |
| 7 | choose `b` (path is complete) | `acb` | a, c, b | `acb` |

The search goes **deep first**, and the second result differs from the first only in the last two places, because the deepest choice was undone first.

### Dry run 3: Combination sum with pruning

Input: `combinationSum([2, 3, 6, 7], 7)`. Each row is one call.

| Call | `path` | `remaining` | What happens |
|---|---|---|---|
| 1 | `[]` | 7 | tries 2 |
| 2 | `[2]` | 5 | tries 2 |
| 3 | `[2, 2]` | 3 | tries 2, then 3 |
| 4 | `[2, 2, 2]` | 1 | 2 > 1: `break`, dead end |
| 5 | `[2, 2, 3]` | 0 | record `[2, 2, 3]` |
| 6 | `[2, 3]` | 2 | 3 > 2: `break`, dead end |
| 7 | `[3]` | 4 | tries 3 |
| 8 | `[3, 3]` | 1 | 3 > 1: `break`, dead end |
| 9 | `[6]` | 1 | 6 > 1: `break`, dead end |
| 10 | `[7]` | 0 | record `[7]` |

Ten calls, which matches the output in Example 3. Calls 4, 6, 8 and 9 are the pruned dead ends: they are made, but they stop at once and create nothing below them.

## G. Common mistakes

### Mistake 1: Storing the path instead of a copy

**What you will see.** A result full of identical empty lists.

```js
function subsetsNoCopy(items) {
  const results = [];
  const path = [];
  function explore(start) {
    results.push(path); // wrong: stores the shared array itself
    for (let index = start; index < items.length; index += 1) {
      path.push(items[index]);
      explore(index + 1);
      path.pop();
    }
  }
  explore(0);
  return results;
}

console.log(JSON.stringify(subsetsNoCopy([1, 2])));
```

```output
[[],[],[],[]]
```

**Why it happens.** `results.push(path)` stores a reference to the one array that every call shares. At the very end all pushes and pops have cancelled out, so that array is empty, and all four "answers" are that same empty array.

**How to fix it.** Store a copy: `results.push([...path])`.

### Mistake 2: Forgetting the un-choose

**What you will see.** Paths that keep growing and contain items they should not.

```js
function subsetsNoUndo(items) {
  const results = [];
  const path = [];
  function explore(start) {
    results.push([...path]);
    for (let index = start; index < items.length; index += 1) {
      path.push(items[index]);
      explore(index + 1);
      // the line path.pop() is missing here
    }
  }
  explore(0);
  return results;
}

console.log(JSON.stringify(subsetsNoUndo([1, 2, 3])));
```

```output
[[],[1],[1,2],[1,2,3],[1,2,3,3],[1,2,3,3,2],[1,2,3,3,2,3],[1,2,3,3,2,3,3]]
```

**Why it happens.** Each choice stays in `path` after its branch is finished, so every later branch begins with the old choices still in place.

**How to fix it.** Put `path.pop()` straight after the recursive call. For permutations also reset `used[index] = false`.

### Mistake 3: Starting the loop at 0 when order should not matter

**What you will see.** Both `a, b` and `b, a` (and even `a, a`) when you wanted pairs.

```js
function pairsWrongStart(items) {
  const results = [];
  const path = [];
  function explore() {
    if (path.length === 2) {
      results.push([...path]);
      return;
    }
    for (let index = 0; index < items.length; index += 1) {
      path.push(items[index]);
      explore();
      path.pop();
    }
  }
  explore();
  return results;
}

console.log(pairsWrongStart(['a', 'b', 'c']).map((pair) => pair.join('')).join(' '));
```

```output
aa ab ac ba bb bc ca cb cc
```

**Why it happens.** With no `start` index and no `used` flags, every level may pick any item, so the same item repeats and each pair appears in both orders. These are the 9 "words" of length 2.

**How to fix it.** For combinations pass `start`: the next loop begins at `index + 1`. For permutations add a `used` array. Choose the tool that matches the question: order matters or not, repeats allowed or not.

### Mistake 4: Duplicate answers from duplicate input

**What you will see.** The same subset twice.

```js
function subsetsOfDuplicates(items) {
  const results = [];
  const path = [];
  function explore(start) {
    results.push([...path]);
    for (let index = start; index < items.length; index += 1) {
      path.push(items[index]);
      explore(index + 1);
      path.pop();
    }
  }
  explore(0);
  return results;
}

console.log(JSON.stringify(subsetsOfDuplicates([1, 2, 2])));
```

```output
[[],[1],[1,2],[1,2,2],[1,2],[2],[2,2],[2]]
```

**Why it happens.** The search treats the two `2`s as two different items (they sit at two positions), so `[1, 2]` and `[2]` each appear twice.

**How to fix it.** Sort the items, and at the top of the loop skip a repeat of the previous value at the same level: `if (index > start && items[index] === items[index - 1]) continue;`.

### Mistake 5: Not unmarking a visited cell

**What you will see.** A word that exists is reported as missing, but only for some grids.

```js
function wordExistsNoUnmark(grid, word) {
  const visited = grid.map((row) => row.map(() => false));
  function explore(row, col, matched) {
    if (matched === word.length) {
      return true;
    }
    if (row < 0 || col < 0 || row >= grid.length || col >= grid[0].length) {
      return false;
    }
    if (visited[row][col] || grid[row][col] !== word[matched]) {
      return false;
    }
    visited[row][col] = true; // marked, but never unmarked
    return (
      explore(row + 1, col, matched + 1) ||
      explore(row - 1, col, matched + 1) ||
      explore(row, col + 1, matched + 1) ||
      explore(row, col - 1, matched + 1)
    );
  }
  for (let row = 0; row < grid.length; row += 1) {
    for (let col = 0; col < grid[0].length; col += 1) {
      if (explore(row, col, 0)) {
        return true;
      }
    }
  }
  return false;
}

console.log(wordExistsNoUnmark([['a', 'a'], ['b', 'c']], 'aab'));
```

```output
false
```

**Why it happens.** The grid does hold `aab` (the top right `a`, the top left `a`, then the `b` below it). But an earlier attempt from the top left cell walked into dead ends and left cells marked, so the correct walk later finds them "used".

**How to fix it.** Set `visited[row][col] = false` after the four calls, and return the saved result.

### Mistake 6: Running a huge input

**What you will see.** The program seems to hang, or runs out of memory.

**Why it happens.** The tree grows as `2^n` or `n!`. Listing all orderings of 12 items means 479,001,600 arrays. No code trick makes that quick.

**How to fix it.** Compute the expected size first. If the count alone answers the question, use the formula. If you only need one answer, return early. If the limits are large, use pruning, or a different method from a later topic.

## H. Guided exercises

### Guided exercise 1: Predict the tree

How many calls does `listSubsets([1, 2, 3])` make in total (counting the first call), and how many are leaves? Which result comes right after `[1, 2, 3]`?

<details><summary>Check your answer</summary>

Every subset is recorded by exactly one call, so there are 8 calls: `2^3`. The leaves are the calls whose loop does not run: `[1, 2, 3]`, `[1, 3]`, `[2, 3]` and `[3]`, so 4 leaves (a path ending at the last item). After `[1, 2, 3]` the search un-chooses back to `[1]` and takes `3`, so the next result is `[1, 3]`.

</details>

### Guided exercise 2: Fill in the blanks

This function lists all binary strings of length `n` (for example `'00'`, `'01'`, `'10'`, `'11'` for `n = 2`). Fill in the three blanks marked `___`.

```text
function binaryStrings(n) {
  const results = [];
  function explore(text) {
    if (text.length === ___) {
      results.push(text);
      return;
    }
    explore(text + '0');
    explore(___);
  }
  explore('');
  return results;
}
```

<details><summary>Check your answer</summary>

The blanks are `n` (the path is complete when it has `n` characters) and `text + '1'` (the second choice). There is no un-choose line because a string is never changed in place: `text + '0'` creates a new string, and the old `text` is untouched. Only a shared array or flag needs an explicit undo. Counting the leaves gives `2^n`.

</details>

### Guided exercise 3: Which family is it?

For each question, say whether it is subsets, permutations, combinations or constraint search, and how many leaves to expect for the unpruned tree.

1. Every team of 2 from 5 players.
2. Every seating order of 4 guests in a row.
3. Every way to pick any items from 6 gifts.
4. Every 3-letter code over the letters `a`, `b`, `c` where letters may repeat.

<details><summary>Check your answer</summary>

1. Combinations: `5 choose 2 = 10`.
2. Permutations: `4! = 24`.
3. Subsets: `2^6 = 64`.
4. Neither of the three exactly: it is "words with repeats" (a path where each level may pick any letter), and the leaves number `3^3 = 27`. This is the shape of Mistake 3 with no `start` and no `used`.

</details>

### Guided exercise 4: Where does the prune go?

In Example 3 the line `if (sorted[index] > remaining) break;` is replaced by `continue`. Does the answer change? Does the number of calls change?

<details><summary>Check your answer</summary>

The answer does not change: skipping one too-big candidate and checking the next also never builds a wrong path, and the later ones are too big as well, so they are skipped one by one. The calls do not change either, because a skipped candidate makes no call. Only the loop does a few more comparisons. `break` is a small speed-up here; it matters more when the test is expensive. If the candidates were **not sorted**, `break` would be wrong, because a smaller candidate could follow a too-big one.

</details>

## I. Practice problems

Now it is your turn. The file [problems.md](./problems.md) holds 50 problems: from listing small trees of choices to classic puzzles, grid walks and counting with pruning. Each solution has a dry run and a note on how large the search tree is.

Suggested pacing:

1. Attempt problems 1 to 10 directly after this lesson. Draw the tree for a tiny input on paper before you code.
2. Re-read section G (common mistakes), then attempt 11 to 20.
3. For 21 to 30, answer the three questions (choice, complete, hopeless) in a comment first.
4. For 31 to 40, write the unpruned version first, then count calls and add the pruning.
5. Treat 41 to 50 as interview practice: say out loud why every prune is safe.
6. Do not open a solution until you have attempted the problem.

## J. Mastery checklist

- [ ] I can explain choose, explore and un-choose, and why the shared `path` must be restored after each branch.
- [ ] I can write the subsets template (record at every call, `start` index) from memory.
- [ ] I can write the permutations template (record at the end, `used` flags) from memory.
- [ ] I can answer the three design questions (choice, complete, hopeless) for a new problem.
- [ ] I can explain why a result must store `[...path]` and not `path`.
- [ ] I can add a safe prune and measure what it saves by counting calls.
- [ ] I can skip duplicate values at one level by sorting and comparing with the previous item.
- [ ] I can turn a listing function into a counting function and into an early-exit "does one exist" function.
- [ ] I can estimate the number of leaves (`2^n`, `n!`, `n choose k`) before running a search.
- [ ] I can trace a backtracking function by hand with a table, one row per call or per choice.

## K. Revision

### Recap

Backtracking explores a tree of decisions depth first. At each step it chooses, explores the rest with a recursive call, and un-chooses, so the shared state is exactly restored for the next branch. Subsets and combinations use a `start` index, permutations use `used` flags, and grid and puzzle searches mark and unmark cells. Pruning cuts hopeless branches, sorting lets us skip duplicates, and the same tree can list, count or find one answer.

### Rules to remember

- Ask three questions first: what is a choice, when is the path complete, when is it hopeless.
- Every change before the recursive call is undone right after it.
- Store `[...path]`, never `path`.
- Subsets and combinations: a `start` index. Permutations: `used` flags.
- Prune before the recursive call; use `break` only when the choices are sorted.
- Duplicates: sort, then skip a value equal to the previous one at the same level.
- Return nothing to list, a number to count, a boolean to find one (stop at the first `true`).
- Estimate the tree: `2^n` subsets, `n!` orderings, `n choose k` combinations.
- Time is leaves times copy cost; auxiliary space is the recursion depth.

### Self-test

1. What are the three steps around every decision in backtracking?

<details><summary>Answer</summary>

Choose (change the shared state), explore (recursive call), un-choose (restore the shared state).

</details>

2. Why does a subsets function record `[...path]` and not `path`?

<details><summary>Answer</summary>

`path` is one array shared by every call and it keeps changing (and ends up empty). Pushing it stores a reference, so every stored result would show the same final state. A spread copy freezes the current contents.

</details>

3. How many orderings do 5 different items have, and how many subsets?

<details><summary>Answer</summary>

`5! = 120` orderings and `2^5 = 32` subsets.

</details>

4. In a combination sum with sorted candidates, why can the loop `break` when a candidate is bigger than the remaining total?

<details><summary>Answer</summary>

Every later candidate is at least as big, so it is also too big. No later choice in this loop can lead to a solution, so the rest of the loop is skipped.

</details>

5. For input `[1, 2, 2]`, how do we stop `[1, 2]` appearing twice in the subsets?

<details><summary>Answer</summary>

Sort the items, then inside the loop skip an item when `index > start` and it equals the item just before it. Only the first of a group of equal values may begin a branch at that level.

</details>

**Previous:** [Binary Search on the Answer Space](../06-binary-search-on-answer-space/lesson.md) · **Next:** [Divide and Conquer](../08-divide-and-conquer/lesson.md)
