# Mixed Algorithm and Pattern Interview Problems

> **Phase 8 · Topic 4 of 5 · Level 4 · Estimated time: 12 hours**
> **Prerequisites:** [Mixed Data Structure Interview Problems](../03-data-structure-interview-problems/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Every pattern lesson so far came with a label. The topic was called "Sliding Window", so you knew a window was coming. A real interview, a coding test or a bug ticket at work has no label. It says: "Given a maze, how many steps does the shortest route take?" or "Split these parcels between three trucks so the heaviest truck carries as little as possible." Nobody tells you "this is breadth-first search" or "this is binary search on the answer". Spotting that is the skill.

You will use it in three places:

- **Interviews.** Interviewers choose problems where the first step is recognising the family. They then watch whether you can name the idea, explain why it fits, state the cost and mention an alternative.
- **Everyday engineering.** "Fewest hops between two services" is a graph search. "Smallest server size that handles the load" is a search over an answer. "Combine overlapping maintenance windows" is an interval merge. The words differ from the textbook, the shape does not.
- **Later DSA study.** Harder problems are often two familiar patterns glued together: a binary search whose test is a greedy scan, or a depth-first search that remembers its answers. If each piece is automatic, the glued problem is a small step.

This topic is practice in **choosing**. The 50 problems never name their pattern, and each solution starts with how the pattern was recognised.

## B. Prerequisites

You should be comfortable with the patterns below. Each lesson explains one of them in detail, and this lesson only reminds you how to *recognise* them.

- Choosing a data structure for a job: [Mixed Data Structure Interview Problems](../03-data-structure-interview-problems/lesson.md).
- Halving a sorted range, including the answer-space version: [Binary Search on the Answer Space](../../07-problem-solving-patterns/06-binary-search-on-answer-space/lesson.md).
- Trying choices and undoing them: [Recursion and Backtracking](../../07-problem-solving-patterns/07-recursion-and-backtracking/lesson.md).
- Splitting a problem in halves and combining: [Divide and Conquer](../../07-problem-solving-patterns/08-divide-and-conquer/lesson.md).
- Locally best choices: [Greedy Algorithms](../../07-problem-solving-patterns/09-greedy-algorithms/lesson.md).
- Searching a graph or grid layer by layer, or as deep as possible: [Breadth-First Search](../../07-problem-solving-patterns/10-breadth-first-search/lesson.md) and [Depth-First Search](../../07-problem-solving-patterns/11-depth-first-search/lesson.md).
- Remembering sub-answers: [DP: Memoization](../../07-problem-solving-patterns/12-dp-memoization/lesson.md) and [DP: Tabulation](../../07-problem-solving-patterns/13-dp-tabulation/lesson.md).
- Sorting and merging ranges: [Intervals and Merging](../../07-problem-solving-patterns/14-intervals-and-merging/lesson.md).
- Walking grids: [Matrix Traversal](../../07-problem-solving-patterns/15-matrix-traversal/lesson.md).
- Stacks that stay sorted: [Monotonic Stacks and Queues](../../07-problem-solving-patterns/16-monotonic-stacks-and-queues/lesson.md).
- Comparing a slow idea with a faster one, and reading Big O: [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md).

## C. Explanation from zero

### C.1 A problem without a label

Imagine a toolbox where the lids of all the compartments have been removed. You still know what a hammer, a saw and a screwdriver look like, so you can choose by looking at the job: nail, plank, screw. Pattern recognition works the same way. The patterns are the tools you already own. What is new is looking at a job and deciding which tool it needs **before** you start.

The skill is not magic. A problem statement leaks clues through its **wording**, its **input shape** and its **question**. Training yourself to read those three things is what this topic is about.

### C.2 Clues in the wording, the input and the question

Read a statement three times, each time for something different.

1. **The question word.** "Fewest steps", "shortest route" and "minimum moves" on an unweighted map point to breadth-first search (BFS). "Is there a route", "how many separate groups" and "size of each region" point to depth-first search (DFS), or BFS used as a counter. "How many ways" and "best total" point to dynamic programming (DP). "List all" and "every arrangement" point to backtracking. "Smallest value such that it still works" points to binary search on the answer. "Merge", "overlap" and "free time" point to intervals. "Next bigger" or "nearest smaller" points to a monotonic stack.
2. **The input shape.** A grid is a graph in disguise (matrix traversal, BFS, DFS). A sorted array invites binary search. Pairs like `[start, end]` are intervals. A list where each item can be taken or skipped suggests backtracking or DP. A tree or a list of connections suggests DFS or BFS.
3. **The size limit.** Constraints are a hint about the cost allowed. `n <= 20` allows trying every subset: `2^20` is about a million. `n <= 1,000` allows O(n²). `n` up to a million needs O(n) or O(n log n). Limits like `n <= 12` almost announce backtracking, and limits like `10^9` almost announce binary search or arithmetic.

| Clue in the statement | First pattern to test | Why it fits |
|---|---|---|
| "fewest steps/moves", all moves cost 1 | BFS | BFS reaches things in order of distance |
| "can I reach", "how many regions" | DFS (or BFS) | any full exploration answers it |
| "how many ways", "best total", overlapping sub-questions | DP | the same sub-question repeats |
| "list every", `n` very small | backtracking | try, recurse, undo |
| "smallest/largest X that still works", yes/no test is monotonic | binary search on the answer | halve the range of X |
| choosing one thing at a time, and a local rule never regrets | greedy | take the best now |
| a problem splits into two independent halves | divide and conquer | solve halves, combine |
| ranges `[start, end]` | sort by start, sweep | sorting lines overlaps up |
| "next greater", "nearest smaller", "span" | monotonic stack | each item is popped once |
| grid with neighbours | matrix traversal, BFS or DFS | cells are vertices |

### C.3 Five questions before any code

Ask these in order. They take under two minutes and prevent most wrong turns.

1. **What exactly is asked?** A count, a yes/no, a best value, one example, or every example? "Every example" costs more than "the best one".
2. **How big can the input be?** Use the limits to rule out slow ideas.
3. **Can I say the brute force in one sentence?** If yes, you have a correct fallback and a base for improvement. If not, you do not yet understand the problem.
4. **What repeats?** Repeated sub-questions mean DP. Repeated scanning of the same stretch means a stack, prefix idea or window. Repeated "is X enough?" tests mean binary search.
5. **Is there an order that makes the choice safe?** Sorted by end time, cheapest first, nearest first. A safe order is what makes greedy and BFS correct.

### C.4 Combining patterns

Many interview problems are two patterns:

- **Binary search + greedy check.** The binary search guesses an answer. A greedy scan tests the guess. (Example 3.)
- **DFS + memoization = top-down DP.** Walk the choices recursively, store each answer once. A longest path in a grid, or the best robbery in a tree, are of this kind.
- **DFS to find, BFS to measure.** Colour one region with DFS, then BFS outward to find the distance to the next region.
- **Sort + greedy.** Sort the intervals, then decide in one sweep.
- **Heap + greedy.** Always pick the largest remaining count, and the heap hands it over in O(log n).
- **Backtracking + pruning.** Cut a branch as soon as it cannot succeed. (Example 4.)
- **Greedy first, DP when greedy fails.** Always test a greedy idea against a small counter-example. (Example 1.)

### C.5 How to explain a solution

An interviewer wants more than code. Use five sentences, in this order:

1. **Recognition:** "The question asks for the fewest moves on equal-cost steps, so I think BFS."
2. **Approach:** "Start from the source, expand layer by layer, record the layer number."
3. **Complexity:** "Each cell enters the queue once, so O(rows · cols) time and space."
4. **Alternative:** "A DFS with a best-so-far would also find it but explores far more paths, because DFS does not reach cells in order of distance."
5. **Edge cases:** "Start equals goal, blocked start, no route."

Every solution in `problems.md` is written in this shape, plus a **Follow-up** line: a variation an interviewer might ask next.

### C.6 Timed practice

Practice under a clock, because the real skill includes time. A 25-minute plan for one problem:

| Minutes | Do |
|---|---|
| 0-3 | Restate the problem, ask about limits and edge cases, write one example by hand |
| 3-6 | Say the brute force and its cost, then name the pattern you think fits |
| 6-8 | Write the plan as pseudocode and check it on the example |
| 8-18 | Write the code |
| 18-22 | Dry-run on the example and one edge case |
| 22-25 | State complexity, the alternative, and a follow-up |

If you have no idea at minute 6, stop and read Hint 1, then Hint 2. Marking "Solved without hints" only when the clock was kept honest makes the data useful. The header of `problems.md` has suggested timed sets.

## D. Syntax and rules

There is no new syntax. Here are the skeletons you will reuse. They are pseudocode, so they are `text` blocks.

```text
BFS shortest steps:          queue = [start]; steps[start] = 0
                             while queue not empty: take front; for each neighbour not yet seen:
                               steps[neighbour] = steps[front] + 1; push it
DFS count regions:           for each cell: if unseen and valid: count++, explore(cell)
                             explore(cell): mark seen; explore each valid unseen neighbour
Backtracking:                explore(state): if done, record; for each choice:
                               choose; explore(next); undo
DP (top-down):               solve(state): if in notebook, return it;
                             compute from smaller states; store; return
DP (bottom-up):              table[0] = base; for each size from small to large: fill from smaller entries
Binary search on answer:     low = smallest possible, high = largest possible
                             while low < high: mid; if works(mid) high = mid else low = mid + 1
Greedy:                      sort by the safe key; take the next item if it still fits
Intervals:                   sort by start; keep a current block; extend it or close it
Monotonic stack:             for each item: while top breaks the order: pop and settle it; push
```

Rules, with reasons:

- **Mark visited when you add to the queue**, not when you remove, otherwise one cell can enter many times and the cost is no longer linear.
- **Undo exactly what you chose** in backtracking, or one branch leaks into the next.
- **State must be complete.** A DP or memo key must contain every fact that changes the answer (position, remaining amount, whether the last item was used).
- **The test in binary search on the answer must be monotonic**: once X works, every larger X works (or the reverse).
- **A greedy rule needs a reason or a counter-example search.** "It worked on my example" is not a reason.
- **State the unit of n** in every complexity statement: cells, items, vertices plus edges.

## E. Code examples

### Example 1: Fewest coins, greedy against a table

**Problem:** Using coins of given values (unlimited copies of each), find the fewest coins that make an amount, or `-1` if impossible.

**Plan:** Try the greedy rule "always take the biggest coin that still fits". Then test it on `[1, 3, 4]` with amount 6, where taking `4` first leaves `2 = 1 + 1`, a total of three coins, while `3 + 3` needs two. A DP table `best[total]` holds the fewest coins for each total from 0 to `amount`.

```js
function greedyCoins(coins, amount) {
  let count = 0;
  let left = amount;
  for (let i = coins.length - 1; i >= 0; i -= 1) {
    while (coins[i] <= left) {
      left -= coins[i];
      count += 1;
    }
  }
  return left === 0 ? count : -1;
}

function tableCoins(coins, amount) {
  const best = new Array(amount + 1).fill(Infinity);
  best[0] = 0;
  for (let total = 1; total <= amount; total += 1) {
    for (const coin of coins) {
      if (coin <= total && best[total - coin] + 1 < best[total]) {
        best[total] = best[total - coin] + 1;
      }
    }
  }
  return best[amount] === Infinity ? -1 : best[amount];
}

console.log('greedy:', greedyCoins([1, 3, 4], 6), 'table:', tableCoins([1, 3, 4], 6));
console.log('greedy:', greedyCoins([1, 5, 10], 28), 'table:', tableCoins([1, 5, 10], 28));
```

```output
greedy: 3 table: 2
greedy: 6 table: 6
```

**Line by line:**

1. `greedyCoins` assumes `coins` is sorted ascending and starts from the biggest.
2. The inner `while` takes the same coin repeatedly while it fits.
3. `left === 0` checks the amount was made exactly.
4. `tableCoins` creates `best` with `Infinity` meaning "not reachable yet", and `best[0] = 0` because zero coins make zero.
5. For each `total`, every coin gives a candidate: the fewest coins for `total - coin`, plus this one.
6. The final answer is `best[amount]`, or `-1` when it is still `Infinity`.

The two agree on `[1, 5, 10]`, and disagree on `[1, 3, 4]`. A greedy idea is only trusted after you try small counter-examples. The table costs O(amount · coins) time and O(amount) space.

### Example 2: Fewest steps through a maze

**Problem:** A maze is rows of `.` (open) and `#` (wall). Moves are up, down, left, right. Return the fewest steps from the top-left to the bottom-right cell, or `-1`.

**Plan:** Equal-cost moves and "fewest" mean BFS. A `steps` grid starts at `-1` (unseen). Put the start in a queue. Repeatedly take the front cell and push every open, unseen neighbour with `steps + 1`.

```js
function fewestSteps(maze) {
  const rows = maze.length;
  const cols = maze[0].length;
  const steps = maze.map((row) => row.split('').map(() => -1));
  const queue = [[0, 0]];
  steps[0][0] = 0;
  let head = 0;
  const moves = [[1, 0], [-1, 0], [0, 1], [0, -1]];
  while (head < queue.length) {
    const [r, c] = queue[head];
    head += 1;
    for (const [dr, dc] of moves) {
      const nr = r + dr;
      const nc = c + dc;
      if (nr >= 0 && nr < rows && nc >= 0 && nc < cols &&
          maze[nr][nc] === '.' && steps[nr][nc] === -1) {
        steps[nr][nc] = steps[r][c] + 1;
        queue.push([nr, nc]);
      }
    }
  }
  return steps[rows - 1][cols - 1];
}

console.log('maze steps =', fewestSteps(['..#', '#..', '##.']));
```

```output
maze steps = 4
```

**Line by line:**

1. `steps` mirrors the maze and doubles as the "visited" record: `-1` means unseen.
2. `queue` plus the moving index `head` is a queue with O(1) removal (`shift` would cost O(n) per call).
3. `moves` holds the four direction changes.
4. The `if` guards the edges first, then the wall, then "unseen". The order matters because indexing outside the grid would be an error.
5. Setting `steps` **before** pushing marks the cell as seen at once.
6. The answer is whatever the BFS wrote in the last cell, still `-1` if it was never reached.

Each cell enters the queue at most once and looks at four neighbours: O(rows · cols) time and space.

### Example 3: Binary search on the answer with a greedy test

**Problem:** Parcels with weights `[7, 2, 5, 10, 8]` must be handed to 2 trucks, in order, each truck taking a consecutive run. Minimise the weight of the heaviest truck's load.

**Plan:** Brute force would try every way to cut the line. Instead, **guess** the heaviest allowed load `limit`. A greedy scan answers "can the line be split into at most `groups` runs, none heavier than `limit`?" by filling a truck until the next parcel would not fit. The answer is monotonic (if `limit` works, any bigger limit works), so binary search finds the smallest limit between the heaviest single parcel and the total weight.

```js
function canSplit(weights, groups, limit) {
  let used = 1;
  let load = 0;
  for (const weight of weights) {
    if (weight > limit) {
      return false;
    }
    if (load + weight > limit) {
      used += 1;
      load = 0;
    }
    load += weight;
  }
  return used <= groups;
}

function smallestLargestLoad(weights, groups) {
  let low = Math.max(...weights);
  let high = weights.reduce((sum, w) => sum + w, 0);
  while (low < high) {
    const mid = Math.floor((low + high) / 2);
    if (canSplit(weights, groups, mid)) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

console.log('best split =', smallestLargestLoad([7, 2, 5, 10, 8], 2));
```

```output
best split = 18
```

**Line by line:**

1. `canSplit` starts with one truck in use and an empty load.
2. A single parcel heavier than `limit` can never fit, so it returns `false`.
3. When the next parcel would overflow, a new truck starts. The parcel is then added to the new empty load.
4. `low` is the heaviest single parcel (no limit below it works) and `high` the total (one truck carries all).
5. When `mid` works, the answer is `mid` or smaller, so `high = mid`. Otherwise it must be larger, so `low = mid + 1`.
6. The loop ends when `low === high`, the smallest working limit.

Time is O(n · log(total)) where `n` is the number of parcels, and auxiliary space is O(1).

### Example 4: Backtracking with a prune

**Problem:** From the sorted list `[1, 2, 3, 4, 5]`, list every group of distinct items that adds up to 6.

**Plan:** Decide item by item. `explore(start, remaining)` tries each item from `start` on, remembers it in `chosen`, recurses with the next index, then removes it. When `remaining` reaches 0, record a copy. Because the list is sorted, once an item is bigger than `remaining`, every later one is too, so `break`.

```js
function combosToTarget(sortedItems, target) {
  const found = [];
  const chosen = [];
  function explore(start, remaining) {
    if (remaining === 0) {
      found.push([...chosen]);
      return;
    }
    for (let i = start; i < sortedItems.length; i += 1) {
      if (sortedItems[i] > remaining) {
        break;
      }
      chosen.push(sortedItems[i]);
      explore(i + 1, remaining - sortedItems[i]);
      chosen.pop();
    }
  }
  explore(0, target);
  return found;
}

const combos = combosToTarget([1, 2, 3, 4, 5], 6);
console.log(combos.map((combo) => combo.join('+')).join(' | '));
```

```output
1+2+3 | 1+5 | 2+4
```

**Line by line:**

1. `found` collects answers and `chosen` is the current partial group, shared by all calls.
2. `remaining === 0` is the success base case. Pushing `[...chosen]` stores a **copy**, because `chosen` keeps changing.
3. The loop starts at `start`, so each item is used at most once and no group appears in two orders.
4. The `break` is the prune: it skips the whole rest of the loop.
5. `push`, `explore`, `pop` is choose, recurse, undo.

The worst case is O(2^n) groups of `n` items, and the prune makes typical runs much smaller. Auxiliary space is O(n) for the recursion depth.

## F. Manual dry runs

### Dry run 1: The coin table for `[1, 3, 4]`

Each row fills `best[total]` from the cheapest candidate `best[total - coin] + 1`.

| total | candidates | best[total] |
|---|---|---|
| 0 | base case | 0 |
| 1 | coin 1: best[0] + 1 = 1 | 1 |
| 2 | coin 1: best[1] + 1 = 2 | 2 |
| 3 | coin 1: 3, coin 3: best[0] + 1 = 1 | 1 |
| 4 | coin 1: 2, coin 3: 2, coin 4: 1 | 1 |
| 5 | coin 1: 2, coin 3: best[2] + 1 = 3, coin 4: best[1] + 1 = 2 | 2 |
| 6 | coin 1: 3, coin 3: best[3] + 1 = 2, coin 4: best[2] + 1 = 3 | 2 |

### Dry run 2: The maze queue for `['..#', '#..', '##.']`

Cells are `(row, col)`. The queue is read left to right.

| Step | Cell taken | New cells pushed (steps) | Queue after |
|---|---|---|---|
| start | | | (0,0) steps 0 |
| 1 | (0,0) | (0,1) = 1 | (0,1) |
| 2 | (0,1) | (1,1) = 2 | (1,1) |
| 3 | (1,1) | (1,2) = 3 | (1,2) |
| 4 | (1,2) | (2,2) = 4 | (2,2) |
| 5 | (2,2) | none | empty |

The goal `(2,2)` holds 4, which is returned.

### Dry run 3: Probes of the parcel split

`weights = [7, 2, 5, 10, 8]`, `groups = 2`. The start is `low = 10`, `high = 32`.

| low | high | mid | loads while scanning | trucks | works? |
|---|---|---|---|---|---|
| 10 | 32 | 21 | 14, then 18 | 2 | yes, high = 21 |
| 10 | 21 | 15 | 14, then 10, then 8 | 3 | no, low = 16 |
| 16 | 21 | 18 | 14, then 18 | 2 | yes, high = 18 |
| 16 | 18 | 17 | 14, then 10, then 8 | 3 | no, low = 18 |

`low === high === 18`, the answer.

## G. Common mistakes

### Mistake 1: Trusting a greedy rule because it passed one example

**What you see:** The code passes the sample but fails a hidden test (Example 1 with `[1, 3, 4]`). **Why:** a greedy rule is only correct when a local best choice can never block a better global result. **Fix:** try the rule on three tiny counter-examples. If you cannot argue why it is safe, use DP.

### Mistake 2: Marking visited when you remove from the queue

**What you see:** Correct answers on small grids, but timeouts on big ones, or the same cell queued many times. **Why:** several neighbours push the same cell before it is taken out. **Fix:** set `steps` (or `seen`) at the moment you push.

### Mistake 3: Forgetting to undo a choice

**What you see:** Results contain extra items, or later branches start with leftovers. **Why:** `chosen.pop()` was skipped, or a shared array was stored instead of a copy. **Fix:** pair every `push` with a `pop`, and store `[...chosen]`.

### Mistake 4: A binary-search test that is not monotonic

**What you see:** The search returns a value that fails when checked directly. **Why:** the yes/no test flips more than once, so halving discards the true answer. **Fix:** check a few probes by hand: the test must read `no no no yes yes yes`, never `no yes no yes`.

### Mistake 5: A DP key that misses part of the state

**What you see:** A cached answer is reused where it does not apply. **Why:** the notebook key forgot a fact such as "the previous house was robbed". **Fix:** list every variable that changes the future answer and put all of them in the key.

### Mistake 6: Choosing the pattern from a keyword alone

**What you see:** You spend 15 minutes on a pattern that cannot work. **Why:** "shortest" can mean BFS (equal costs), but with different costs per step it does not. "Subarray" is not always a window (negative numbers). **Fix:** after naming a pattern, name the property that makes it valid, and test it on the example.

## H. Guided exercises

### Guided exercise 1: Name the pattern

For each statement, name the likely pattern and the clue that gave it away. (a) "How many distinct ways can you climb 30 steps taking 1 or 2 at a time?" (b) "Find the smallest cable length so that you can cut at least 10 pieces." (c) "Given a list of `[start, end]` meetings, can one person attend all of them?" (d) "For each day, how many days until a warmer one?"

<details><summary>Check your answer</summary>

(a) DP: "how many ways" with overlapping sub-questions (ways to reach step `k` use ways to reach `k - 1` and `k - 2`). (b) Binary search on the answer: "smallest/largest value such that it still works" with a monotonic test. (c) Intervals: sort by start and check that each start is not earlier than the previous end. (d) Monotonic stack: "next greater" for every position.

</details>

### Guided exercise 2: Spot the bug

The BFS below marks a cell as seen when it is taken from the queue. State the symptom, and fix it.

```text
queue = [start]
while queue not empty:
  cell = take front
  mark cell seen
  for each unseen neighbour: push neighbour
```

<details><summary>Check your answer</summary>

Two cells can both push the same neighbour before it is taken out, so a cell is queued more than once and the work can grow far beyond one entry per cell. Fix: mark the start seen before the loop and mark each neighbour seen at the moment you push it.

</details>

### Guided exercise 3: Choose the check and the range

Parcels `[3, 1, 4, 1, 5]` go to 3 trucks in order. Give `low` and `high` for the binary search and the answer of the first probe `mid`.

<details><summary>Check your answer</summary>

`low` is the heaviest parcel, 5, and `high` is the total, 14. The first `mid` is `floor((5 + 14) / 2) = 9`. With limit 9 the loads are 3 + 1 + 4 = 8, then 1 + 5 = 6: two trucks, which is at most 3, so 9 works and `high` becomes 9.

</details>

## I. Practice problems

The 50 problems in [problems.md](./problems.md) mix every family from this lesson, and none says which pattern it needs. Suggested pacing: attempt problems 1-10, then re-read section C.2 and G. Do 11-20, then 21-30 using the timed plan in C.6, and so on. Treat 41-50 as mock interview questions: speak your five-sentence explanation aloud before you open the solution.

## J. Mastery checklist

- [ ] I can name the likely pattern for an unlabelled problem from its question word, input shape and size limit.
- [ ] I can state the brute force of a problem in one sentence and its cost.
- [ ] I can write BFS for the fewest steps on a grid with the visited mark placed correctly.
- [ ] I can write a binary search on the answer with a greedy test and explain why the test is monotonic.
- [ ] I can write a backtracking function with choose, recurse and undo, and add a prune.
- [ ] I can turn a repeated sub-question into a memo or a table and list the state it needs.
- [ ] I can find a counter-example that breaks a wrong greedy rule.
- [ ] I can explain a solution in five sentences: recognition, approach, complexity, alternative, edge cases.
- [ ] I can finish a medium problem in 25 minutes using the timed plan.

## K. Revision

### Recap

Real problems do not name their pattern, so you choose it from three clues: the question word, the shape of the input and the size limits. Name the brute force, then name the pattern and the property that makes it valid. Many problems combine two patterns, such as a binary search with a greedy test, or a DFS with a notebook. Finish by explaining recognition, approach, complexity, an alternative and edge cases. Practise against a clock.

### Rules to remember

- Read for the question word, the input shape and the size limit.
- "Fewest steps" on equal-cost moves is BFS, and the visited mark goes on the push.
- "How many ways" or "best total" with repeated sub-questions is DP, and the key holds the whole state.
- "Smallest X that works" needs a monotonic yes/no test: binary search on the answer.
- "List all" with small `n` is backtracking: choose, recurse, undo, and prune early.
- Test every greedy rule on a small counter-example before trusting it.
- Sort first when the problem is about ranges, deadlines or pairs by order.
- Always give time and space, naming what `n` means.

### Self-test

1. A statement says "return the fewest moves for a knight to reach a square" on a small board. Which pattern, and why?

<details><summary>Answer</summary>

BFS. Every move costs one, and BFS reaches squares in order of distance, so the first time the target is reached is the fewest moves.

</details>

2. Why must a binary-search-on-the-answer test be monotonic?

<details><summary>Answer</summary>

Binary search throws away half of the range after each probe. That is only safe if one outcome guarantees that everything on one side behaves the same, so once a value works, all larger values (or all smaller ones) work.

</details>

3. In Example 4, why is a copy `[...chosen]` stored instead of `chosen`?

<details><summary>Answer</summary>

`chosen` is one array reused by every call. Storing it directly would store a reference, and later pushes and pops would change the stored answers.

</details>

4. Why does greedy fail for coins `[1, 3, 4]` and amount 6?

<details><summary>Answer</summary>

The biggest coin first takes 4, leaving 2, which needs two more coins: three in total. The best is 3 + 3, two coins. A locally best first choice blocked the best overall result.

</details>

5. What five things should a spoken solution contain?

<details><summary>Answer</summary>

How you recognised the pattern, the approach, the time and space complexity (with what `n` is), one alternative approach, and the edge cases you checked.

</details>

**Previous:** [Mixed Data Structure Interview Problems](../03-data-structure-interview-problems/lesson.md) · **Next:** [Clean Code, Refactoring and Explaining Solutions](../05-refactoring-and-clean-code/lesson.md)
