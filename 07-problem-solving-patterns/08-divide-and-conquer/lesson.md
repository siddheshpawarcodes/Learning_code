# Divide and Conquer

> **Phase 7 · Topic 8 of 16 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Recursion and Backtracking](../../07-problem-solving-patterns/07-recursion-and-backtracking/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Think about how a school counts the votes of a whole city. Nobody stands in one room and counts a million papers. Each polling station counts its own box, each district adds up its stations, and the city adds up the districts. Every level does a small, simple job: **split** the work, let someone else **solve** the smaller piece, then **combine** the answers.

Programs use the same trick:

- **Sorting.** Merge sort and quicksort are divide and conquer. You have met both. This topic shows the shape they share so you can reuse it on problems that are not sorting.
- **Fast arithmetic.** Raising a number to the power 1,000,000 with only about 21 recursive calls. The same trick on matrices reaches a huge Fibonacci number in a few dozen steps.
- **Searching by discarding.** Binary search throws away half the data each step. Finding the k-th smallest value without sorting everything (quickselect) does the same.
- **Trees.** Almost every tree function ("height", "count the nodes", "is it balanced") is divide and conquer: solve the left subtree, solve the right subtree, combine at the root.
- **Geometry and graphics.** Merging two city skylines, finding the two closest points among a million, or splitting an image into quadrants until each block has one colour.
- **Parallel computing.** Pieces that do not depend on each other can be given to different workers. That is why big-data systems love this shape.

In interviews, "can you do better than O(n²)?" is very often answered by "split it in half". This topic teaches you when the split is worth it, how to write the combine step, and how to **count the cost** with a recurrence, which is a short formula describing a recursive algorithm's running time.

## B. Prerequisites

- Writing a recursive function with a base case, and what the call stack does while calls wait: [Recursion, the Call Stack and Base Cases](../../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md) and [Recursion and Backtracking](../../07-problem-solving-patterns/07-recursion-and-backtracking/lesson.md).
- Counting the work of loops and recursive calls, and the meaning of O(n), O(log n) and O(n log n): [Analyzing Loops and Recursion](../../04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md) and [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).
- The merge step, and why merge sort is O(n log n): [Merge Sort](../../06-searching-and-sorting/05-merge-sort/lesson.md).
- Partitioning around a pivot: [Quicksort and Partitioning](../../06-searching-and-sorting/06-quicksort/lesson.md).
- Halving a sorted range: [Binary Search](../../06-searching-and-sorting/02-binary-search/lesson.md).
- Trees as nodes with `left` and `right`: [Trees and Binary Trees](../../05-data-structures/07-trees-and-binary-trees/lesson.md).
- Arrays, indexes and objects used to return several values at once: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- Tracing a function by hand in a table: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).

## C. Explanation from zero

### C.1 The three steps

**Divide and conquer** is a way of designing a function in three steps:

1. **Divide.** Cut the problem into smaller problems of the same kind. Usually the cut is in half.
2. **Conquer.** Solve each smaller problem. You do this by calling the same function. When a piece is so small that the answer is known (one number, an empty list), return it directly. That is the **base case**.
3. **Combine.** Use the answers of the pieces to build the answer for the whole.

Analogy: a manager has to find the tallest person in a stadium. She splits the stadium into two stands and asks two assistants "who is tallest in your stand?" Each assistant splits their stand again and asks two more. At the bottom someone is looking at a single person, who is, by definition, the tallest in a group of one. Answers travel back up, and at every level the boss only compares **two** heights.

```text
function solve(problem):
    if problem is tiny:           # base case
        return the known answer
    left, right = divide(problem)
    leftAnswer  = solve(left)     # conquer
    rightAnswer = solve(right)
    return combine(leftAnswer, rightAnswer)
```

### C.2 Is this the same as the recursion you already know?

Divide and conquer **is** recursion, with a promise attached: the pieces are **separate** (they do not share any part of the data) and **smaller by a fixed fraction** (half, usually), not smaller by one. Compare:

- "Sum of a list = first item + sum of the rest" shrinks by one. It makes n calls in a chain. It is plain recursion.
- "Sum of a list = sum of left half + sum of right half" shrinks by half. The chain of calls is only about log n deep.

Backtracking, from the last topic, explores many **choices** and undoes them. Divide and conquer makes **no** choices: it always splits in the same way, and every piece is solved exactly once.

### C.3 Where the real work hides

In the "tallest person" example the combine step is one comparison. In other problems the combine step carries the whole idea:

- **Merge sort:** combine = merge two sorted halves (a walk with two pointers).
- **Maximum subarray:** the best stretch is entirely in the left half, entirely in the right half, or **crosses the middle**. The first two come from recursion. Combine must compute the third.
- **Counting inversions** (pairs that are out of order, such as `5` before `3`): count them in the left half, count them in the right half, and count the pairs where one item is on each side. While merging two sorted halves you can count the cross pairs for free: every time a right item is taken before some left items, it jumps over all the left items still waiting.
- **Merging skylines:** combine = sweep along both outlines and keep the higher one.

Designing a divide and conquer solution is therefore mostly one question: **"If I already had correct answers for both halves, what is still missing for the whole?"** Whatever is missing is your combine step. If the answer is "nothing, just pick one", you have a quick job. If it is "things that cross the split", you need a crossing step.

### C.4 One half, or both halves?

Some algorithms recurse into **both** halves and combine (merge sort, maximum subarray). Others recurse into **only one** half because the other half is provably useless (binary search, quickselect, fast power). The second kind is cheaper and often needs no combine step at all. Always ask: do I really need both halves?

### C.5 Counting the cost: recurrences

A **recurrence** writes the time `T(n)` of a recursive function in terms of the time on smaller inputs. For a function that splits `n` items in two halves, solves both, and spends `f(n)` on splitting and combining:

```text
T(n) = 2 * T(n / 2) + f(n)
```

You do not need heavy theory. Picture the **tree of calls** and add up the work **level by level**:

- Level 0 has 1 call on `n` items. Level 1 has 2 calls on `n/2` items each. Level 2 has 4 calls on `n/4` items. Level k has 2^k calls on `n / 2^k` items.
- Halving stops when pieces have 1 item, after about **log₂ n** levels.
- If the combine step costs about the size of the piece, every level costs about `n` in total (2 pieces of n/2, 4 pieces of n/4, and so on). With log₂ n levels the total is **n × log₂ n**.

| Recurrence | What it looks like | Level costs | Total |
|---|---|---|---|
| `T(n) = T(n/2) + 1` | one half, constant extra work (binary search, fast power) | 1 per level | O(log n) |
| `T(n) = T(n/2) + n` | one half, linear extra work (quickselect, on a lucky split) | n, n/2, n/4, ... | about 2n, so O(n) |
| `T(n) = 2T(n/2) + 1` | both halves, constant combine (highest value by halves) | 1, 2, 4, 8, ... | about 2n, so O(n) |
| `T(n) = 2T(n/2) + n` | both halves, linear combine (merge sort, maximum subarray) | n per level | O(n log n) |
| `T(n) = T(n - 1) + 1` | shrink by one (not divide and conquer) | 1 per level | O(n) |

Two notes. First, the table assumes the split is **balanced**. An unbalanced split (quicksort with a bad pivot) behaves like shrink-by-one, and `n` levels cost O(n²). Second, we do not prove these here (the general proof is called the master theorem, which is not needed for this topic). The level-by-level picture is enough to predict the answer and to notice when a change makes a solution slower.

**Space.** The call stack is as deep as the number of levels, so a balanced split uses O(log n) stack space. If you also copy the halves into new arrays (`slice`), each level copies about n items, which costs extra time and memory. The examples below pass index ranges instead of slices.

### C.6 When it pays off, and when it does not

Divide and conquer helps when:

- the pieces are **independent** and the combine step is cheap compared with solving them directly;
- a direct approach is O(n²) and the split brings it to O(n log n), O(n) or O(log n);
- the data splits naturally (arrays, ranges, trees, grids, numbers by their binary digits).

It does **not** help when pieces overlap heavily. Computing Fibonacci numbers by calling `fib(n-1)` and `fib(n-2)` splits into overlapping pieces: `fib(3)` is solved many times, so the cost explodes. That is a job for caching, which later topics teach. If you see the same sub-input being solved again and again, divide and conquer is the wrong tool.

## D. Syntax and rules

No new JavaScript is needed. Two templates cover most of this topic.

### Template 1: split a range by indexes

```js
function solve(values, low, high) {
  if (low === high) {
    return values[low];          // base case: one item
  }
  const middle = Math.floor((low + high) / 2);
  const leftAnswer = solve(values, low, middle);
  const rightAnswer = solve(values, middle + 1, high);
  return combine(leftAnswer, rightAnswer);
}
```

Piece by piece:

- `low` and `high` are the **first and last index** of the piece, both included. Passing indexes instead of cutting new arrays keeps the cost low.
- `Math.floor((low + high) / 2)` is the middle. The left piece is `low..middle` and the right piece is `middle + 1..high`. For two items (`low = 0, high = 1`) the middle is 0, so each piece has one item.
- `low === high` means one item. Add a check for an empty input **before** the first call, because `solve(values, 0, -1)` would never meet `low === high`.

### Template 2: keep one side

```js
let low = 0;
let high = values.length - 1;
while (low <= high) {
  // decide which side holds the answer
  // then set low or high so the other side is thrown away
}
```

This is the loop form of "recurse into one half". Binary search and quickselect use it.

### Rules, with reasons

1. **The pieces must be strictly smaller.** If a call can receive the same range it was given, the recursion never ends. With `middle = floor((low + high) / 2)` both pieces are smaller than `low..high` as long as `low < high`.
2. **Write the base case first** and say what it returns for the smallest legal input, including the empty one if it is allowed.
3. **State what your function returns for a piece.** Sometimes one number is not enough: maximum subarray summaries, for example, return several values (use an object). Decide the shape of the answer before writing code.
4. **Name the crossing work.** If the answer for the whole can involve items from both halves, write the combine step for that explicitly.
5. **Solve each piece once.** Calling the same recursive call twice and discarding one result (a classic fast-power mistake) wastes the whole benefit.
6. **Pass index ranges, not slices,** unless the problem is small. A `slice` copies items, and copying n items at every level adds O(n) per level.
7. **State the recurrence and the stack depth** when you analyse your solution.

## E. Code examples

### Example 1: Highest temperature by halves

**The problem in words.** Given the temperatures of a week, return the highest one, using split, solve and combine. (A loop is simpler, but this is the smallest complete example of the shape.)

**The plan.**

```text
highestOf(values, low, high):
    if low equals high: return values[low]
    middle = floor((low + high) / 2)
    leftBest  = highestOf(values, low, middle)
    rightBest = highestOf(values, middle + 1, high)
    return the larger of the two
```

**The code and its verified output.**

```js
let calls = 0;

function highestOf(temperatures, low, high) {
  calls += 1;
  if (low === high) {
    return temperatures[low];
  }
  const middle = Math.floor((low + high) / 2);
  const leftBest = highestOf(temperatures, low, middle);
  const rightBest = highestOf(temperatures, middle + 1, high);
  return leftBest > rightBest ? leftBest : rightBest;
}

const week = [21, 24, 19, 30, 27, 22, 25];
console.log('highest:', highestOf(week, 0, week.length - 1));
console.log('calls:', calls);
```

```output
highest: 30
calls: 13
```

**Line by line.**

1. `calls += 1;` counts every call so we can measure the tree of calls.
2. `if (low === high) return temperatures[low];` the base case: a piece with one item answers itself.
3. `const middle = Math.floor((low + high) / 2);` cuts `low..high` into `low..middle` and `middle + 1..high`.
4. The two recursive calls are the **conquer** step. Each piece is solved once.
5. `return leftBest > rightBest ? leftBest : rightBest;` is the **combine** step: one comparison.
6. Seven values produce 13 calls, which is `2n - 1`. That matches the row `T(n) = 2T(n/2) + 1`: linear time, and a stack only about 3 calls deep.

### Example 2: Fast exponentiation

**The problem in words.** Compute `base` to the power `exponent` (a whole number, 0 or more) with far fewer multiplications than `exponent` of them.

**The idea.** `b^10 = (b^5)^2`, and `b^5 = (b^2)^2 × b`. Rule: compute `half = b^(floor(exponent / 2))` **once**. If the exponent is even the answer is `half × half`; if odd it is `half × half × b`. Only one half is needed, so this keeps one side.

**The code and its verified output.**

```js
let multiplications = 0;

function power(base, exponent) {
  if (exponent === 0) {
    return 1;
  }
  const half = power(base, Math.floor(exponent / 2));
  multiplications += 1;
  if (exponent % 2 === 0) {
    return half * half;
  }
  multiplications += 1;
  return half * half * base;
}

console.log('2^10 =', power(2, 10), 'using', multiplications, 'multiplications');
multiplications = 0;
console.log('3^13 =', power(3, 13), 'using', multiplications, 'multiplications');
multiplications = 0;
power(1.0000001, 1000000);
console.log('exponent 1000000 used', multiplications, 'multiplications');
console.log('5^0 =', power(5, 0));
```

```output
2^10 = 1024 using 6 multiplications
3^13 = 1594323 using 7 multiplications
exponent 1000000 used 27 multiplications
5^0 = 1
```

**Line by line.**

1. `if (exponent === 0) return 1;` the base case: anything to the power 0 is 1.
2. `const half = power(base, Math.floor(exponent / 2));` one recursive call on half the exponent. This is stored in a variable, so it is computed **once**.
3. `half * half` squares the answer for the half exponent. When the exponent is odd, the lost one is put back with one extra `* base`.
4. The recurrence is `T(n) = T(n/2) + 1`, so the number of calls is about log₂ of the exponent. A million needs about 20 levels and 27 multiplications, not a million.

### Example 3: Maximum subarray by halves

**The problem in words.** Given numbers that may be negative, find the largest sum of a **contiguous stretch** (one or more neighbouring items).

**The plan.** For `values[low..high]` the best stretch is in the left half, in the right half, or **crosses the middle**. A crossing stretch contains `values[middle]` and `values[middle + 1]`, so its best sum is the best sum ending at `middle` going left, plus the best sum starting at `middle + 1` going right. Two short loops find those.

```text
bestStretch(low, high):
    if one item: return it
    leftBest, rightBest = recursive answers for both halves
    leftReach  = best sum of a stretch that ends at middle (walk left)
    rightReach = best sum of a stretch that starts at middle + 1 (walk right)
    return max(leftBest, rightBest, leftReach + rightReach)
```

**The code and its verified output.**

```js
function bestStretch(values, low, high) {
  if (low === high) {
    return values[low];
  }
  const middle = Math.floor((low + high) / 2);
  const leftBest = bestStretch(values, low, middle);
  const rightBest = bestStretch(values, middle + 1, high);

  let running = 0;
  let leftReach = -Infinity;
  for (let index = middle; index >= low; index -= 1) {
    running += values[index];
    if (running > leftReach) {
      leftReach = running;
    }
  }

  running = 0;
  let rightReach = -Infinity;
  for (let index = middle + 1; index <= high; index += 1) {
    running += values[index];
    if (running > rightReach) {
      rightReach = running;
    }
  }

  return Math.max(leftBest, rightBest, leftReach + rightReach);
}

const changes = [-2, 1, -3, 4, -1, 2, 1, -5, 4];
console.log('best stretch:', bestStretch(changes, 0, changes.length - 1));
console.log('all negative:', bestStretch([-3, -1, -2], 0, 2));
```

```output
best stretch: 6
all negative: -1
```

**Line by line.**

1. The base case returns the single value, even if it is negative, because a stretch must contain at least one item.
2. The two recursive calls answer "best stretch fully inside the left half" and "fully inside the right half".
3. The first loop starts at `middle` and walks left, adding as it goes. `leftReach` remembers the largest running total seen, so it is the best stretch **ending exactly at the middle**.
4. The second loop does the mirror image from `middle + 1` going right.
5. `leftReach + rightReach` is the best stretch that crosses the split.
6. `Math.max(...)` picks the best of the three cases. The crossing loops visit every item of the piece once, so combine costs O(n) and `T(n) = 2T(n/2) + n` gives O(n log n). (A single pass with a running total can do it in O(n), but the divide and conquer version is the pattern to learn, and its idea carries to harder problems.)

### Example 4: Quickselect, the k-th smallest

**The problem in words.** Find the value that would sit at position `k` (0 means smallest) if the list were sorted, without sorting all of it.

**The plan.** Partition around a pivot as in quicksort: items smaller than the pivot go left, the pivot lands at its final position `boundary`. If `boundary === k`, done. If `k < boundary`, the answer is in the left part. Otherwise it is in the right part. Throw away the other part, and repeat. This is Template 2: one side kept, no combine.

**The code and its verified output.**

```js
function kthSmallest(values, k) {
  const items = values.slice();
  let low = 0;
  let high = items.length - 1;

  while (true) {
    const pivot = items[high];
    let boundary = low;
    for (let scan = low; scan < high; scan += 1) {
      if (items[scan] < pivot) {
        const held = items[scan];
        items[scan] = items[boundary];
        items[boundary] = held;
        boundary += 1;
      }
    }
    const pivotHeld = items[boundary];
    items[boundary] = items[high];
    items[high] = pivotHeld;

    if (boundary === k) {
      return items[boundary];
    }
    if (k < boundary) {
      high = boundary - 1;
    } else {
      low = boundary + 1;
    }
  }
}

const scores = [9, 4, 7, 1, 8, 3, 6];
console.log('smallest:', kthSmallest(scores, 0));
console.log('3rd smallest:', kthSmallest(scores, 2));
console.log('largest:', kthSmallest(scores, 6));
console.log('input untouched:', scores.join(' '));
```

```output
smallest: 1
3rd smallest: 4
largest: 9
input untouched: 9 4 7 1 8 3 6
```

**Line by line.**

1. `values.slice()` copies the input so the caller's array is not scrambled.
2. `low` and `high` mark the part that could still hold position `k`.
3. The `for` loop is the Lomuto partition: `boundary` marks where the next "smaller than pivot" item should go.
4. The swap after the loop drops the pivot into its final place. Every item left of `boundary` is smaller and every item right of it is not.
5. `boundary === k` means the pivot is exactly the item we want.
6. Otherwise the answer is in one part only, so the other part is cut off by moving `high` or `low`. With balanced splits the sizes are `n + n/2 + n/4 ...`, about 2n in total: O(n) on average. With a poor pivot every pass removes only one item and the cost becomes O(n²) in the worst case.

## F. Manual dry runs

### Dry run 1: `highestOf` on `[4, 9, 2, 7]`

Each row is one call, listed in the order the calls **finish** (the answer is returned).

| Call (low..high) | Middle | Left answer | Right answer | Returns |
|---|---|---|---|---|
| 0..0 | none (base) | | | 4 |
| 1..1 | none (base) | | | 9 |
| 0..1 | 0 | 4 | 9 | 9 |
| 2..2 | none (base) | | | 2 |
| 3..3 | none (base) | | | 7 |
| 2..3 | 2 | 2 | 7 | 7 |
| 0..3 | 1 | 9 | 7 | 9 |

Seven calls for four items: 2n - 1. The stack was never deeper than three calls.

### Dry run 2: `power(3, 5)`

The calls go down first, then the answers come back up.

| Step | Call | What happens | Value |
|---|---|---|---|
| 1 | `power(3, 5)` | exponent 5, wait for `power(3, 2)` | pending |
| 2 | `power(3, 2)` | wait for `power(3, 1)` | pending |
| 3 | `power(3, 1)` | wait for `power(3, 0)` | pending |
| 4 | `power(3, 0)` | base case | 1 |
| 5 | back in `power(3, 1)` | odd: 1 × 1 × 3 | 3 |
| 6 | back in `power(3, 2)` | even: 3 × 3 | 9 |
| 7 | back in `power(3, 5)` | odd: 9 × 9 × 3 | 243 |

### Dry run 3: crossing step for `[-2, 1, -3, 4, -1, 2, 1, -5, 4]`

The top call has `low = 0`, `high = 8`, `middle = 4`.

| Walk | Index | Item | Running total | Best so far |
|---|---|---|---|---|
| left | 4 | -1 | -1 | -1 |
| left | 3 | 4 | 3 | 3 |
| left | 2 | -3 | 0 | 3 |
| left | 1 | 1 | 1 | 3 |
| left | 0 | -2 | -1 | 3 |
| right | 5 | 2 | 2 | 2 |
| right | 6 | 1 | 3 | 3 |
| right | 7 | -5 | -2 | 3 |
| right | 8 | 4 | 2 | 3 |

`leftReach = 3` (items `4, -1`), `rightReach = 3` (items `2, 1`), so the crossing stretch `4, -1, 2, 1` has sum 6.

## G. Common mistakes

### Mistake 1: Calling the recursive function twice for the same piece

You will see: a "fast" power that is as slow as a loop.

```js
function slowPower(base, exponent) {
  if (exponent === 0) {
    return 1;
  }
  if (exponent % 2 === 0) {
    return slowPower(base, exponent / 2) * slowPower(base, exponent / 2);
  }
  return base * slowPower(base, exponent - 1);
}
```

Why: two calls on the same half give `T(n) = 2T(n/2) + 1`, which is O(n), the same as a plain loop. Fix: store the half in a variable, `const half = power(base, Math.floor(exponent / 2));`, and use it twice.

### Mistake 2: Dropping the crossing case

You will see: wrong answers on inputs where the best stretch sits across the middle, such as `[5, -1, 5]` split as `[5, -1]` and `[5]`, where the answer 9 is lost and 5 is returned. Why: the halves only know about stretches inside themselves. Fix: always ask "what can involve both halves?" and write that step.

### Mistake 3: A split that does not shrink

You will see: `RangeError: Maximum call stack size exceeded`. Why: for example, the base case is missing, so a range of one item is split again into itself and an empty range. Another cause is rounding the middle up (`Math.ceil`) while recursing on `low..middle`, which hands the whole range back when `middle === high`. Fix: check that both new ranges are strictly smaller than the old one, and test ranges of length 1, 2 and 3 by hand.

### Mistake 4: Off-by-one at the boundary between halves

You will see: one item counted twice, or never. Why: the left range `low..middle` and the right range `middle + 1..high` must not overlap and must not leave a gap. Writing the right range as `middle..high` double-counts `values[middle]`. Fix: write down both ranges for a tiny example (`0..3` gives `0..1` and `2..3`) before coding.

### Mistake 5: Copying halves with `slice` and expecting O(n log n)

You will see: a correct but slower and memory-hungry solution. Why: each `slice` copies items, so every level of the call tree copies about n items. For n log n total that is acceptable, but a one-sided search that copies its half at every step turns O(log n) into O(n). Fix: pass `low` and `high` indexes.

### Mistake 6: Mutating the caller's array in a selection routine

You will see: the original list in a different order after calling `kthSmallest`. Why: partitioning swaps items. Fix: work on a copy (`values.slice()`) unless the problem says in-place is fine, and say so in a comment.

## H. Guided exercises

### Guided exercise 1: Predict the call count

How many calls does `highestOf(values, 0, 7)` make for 8 values? And for 1 value? Use the formula and then check it by drawing the tree.

<details><summary>Check your answer</summary>

A split tree with `n` leaves (one per value) has `n - 1` internal nodes, so the number of calls is `2n - 1`. For 8 values: 15 calls (1 + 2 + 4 + 8 across four levels). For one value: 1 call, the base case.

</details>

### Guided exercise 2: Choose the recurrence

For each, write the recurrence and the total cost. (a) Count how many items of a list equal a target, by halves, combining by addition. (b) Binary search for a value in a sorted array. (c) Merge sort.

<details><summary>Check your answer</summary>

(a) `T(n) = 2T(n/2) + 1`, which is O(n). Both halves must be visited and combining is one addition. (b) `T(n) = T(n/2) + 1`, which is O(log n). One half is thrown away. (c) `T(n) = 2T(n/2) + n`, which is O(n log n). Combining is a merge that touches every item.

</details>

### Guided exercise 3: Find the missing combine

You split a list of numbers in half and ask each half for its **count of even numbers**. Write the combine step. Then change the question to "does the list contain a run of three equal neighbours?" and say what the combine step must also look at.

<details><summary>Check your answer</summary>

Counting evens: `countLeft + countRight`. For the run of three equal neighbours, the halves cannot see a run that crosses the split: combine must also check the items around the middle, such as `values[middle - 1], values[middle], values[middle + 1]` and `values[middle], values[middle + 1], values[middle + 2]` (staying inside `low..high`).

</details>

### Guided exercise 4: Spot the overlap

`fib(n) = fib(n - 1) + fib(n - 2)` has two recursive calls. Is it divide and conquer in the useful sense? Why or why not?

<details><summary>Check your answer</summary>

No. The two pieces overlap: `fib(n - 1)` itself calls `fib(n - 2)`, so the same sub-problems are solved again and again. The pieces are also smaller by one or two, not by a fixed fraction. Divide and conquer needs independent pieces.

</details>

## I. Practice problems

Open [problems.md](./problems.md). It has 50 problems: halves, recurrences and fast powers first, then the crossing step (maximum subarray, counting pairs), trees and grids, then selection, skyline merging and closest points. A good pacing: attempt problems 1 to 10 and re-read C.3 and C.5; do 11 to 20 and re-read section G; then continue in groups of ten, drawing the tree of calls on paper whenever a recurrence puzzles you.

## J. Mastery checklist

- [ ] I can name the three steps of divide and conquer and write the base case first.
- [ ] I can say, for any problem, what the combine step must produce.
- [ ] I can write a function that splits a range with `low`, `high` and `middle` without overlapping or leaving gaps.
- [ ] I can find the crossing case in a problem and write the step for it.
- [ ] I can write the recurrence for a recursive function and get its cost by adding up the levels.
- [ ] I can explain why fast power uses O(log n) multiplications and why calling it twice breaks that.
- [ ] I can tell a "both halves" algorithm from a "keep one half" algorithm.
- [ ] I can recognise overlapping sub-problems and explain why divide and conquer is the wrong tool for them.

## K. Revision

### Recap

Divide and conquer splits a problem into independent smaller pieces, solves each piece with the same function, and combines the answers. The skill is in the combine step: ask what is missing once both halves are solved, and pay attention to anything that crosses the split. The cost is found by adding the work on each level of the call tree: `2T(n/2) + n` gives O(n log n), `T(n/2) + 1` gives O(log n). Keeping only one half (binary search, fast power, quickselect) is cheaper still.

### Rules to remember

- Divide, conquer, combine. Base case first.
- Ask: "given both halves' answers, what is still missing?"
- Pieces must be independent and strictly smaller, usually half the size.
- Solve each piece once: store the result in a variable before reusing it.
- Use index ranges (`low`, `high`) instead of copying slices.
- Check the boundary: `low..middle` and `middle + 1..high` cover everything exactly once.
- Cost is levels times work per level. Balanced splits give about log₂ n levels.
- Overlapping sub-problems (naive Fibonacci) are not a divide and conquer job.

### Self-test

1. What are the three steps of divide and conquer?

<details><summary>Answer</summary>

Divide the problem into smaller pieces of the same kind, conquer each piece by solving it (recursively, with a base case for tiny pieces), then combine the pieces' answers into the answer for the whole.

</details>

2. In the maximum subarray problem, which case do the two recursive calls not cover, and how is it computed?

<details><summary>Answer</summary>

The stretch that crosses the middle. It is the best sum ending at `middle` (walking left) plus the best sum starting at `middle + 1` (walking right).

</details>

3. What is the cost of `T(n) = 2T(n/2) + n`, and why?

<details><summary>Answer</summary>

O(n log n). There are about log₂ n levels. At every level the pieces together hold n items, so the combine work adds up to about n per level.

</details>

4. Why does `power(base, e / 2) * power(base, e / 2)` lose the speed-up of fast exponentiation?

<details><summary>Answer</summary>

It makes two calls on the same half, so the recurrence is `T(n) = 2T(n/2) + 1`, which is O(n). Storing the half in a variable makes one call per level and gives O(log n).

</details>

5. Why is quickselect O(n) on average but O(n²) in the worst case?

<details><summary>Answer</summary>

With a reasonable pivot each pass keeps about half of the items, so the work is n + n/2 + n/4 + ... which is about 2n. With a bad pivot (always the smallest or largest item) each pass removes only one item, so the work is n + (n-1) + (n-2) + ..., which is O(n²).

</details>

**Previous:** [Recursion and Backtracking](../07-recursion-and-backtracking/lesson.md) · **Next:** [Greedy Algorithms](../09-greedy-algorithms/lesson.md)
