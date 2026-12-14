# Binary Search on the Answer Space

> **Phase 7 · Topic 6 of 16 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Fast and Slow Pointers](../../07-problem-solving-patterns/05-fast-and-slow-pointers/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

You are setting the speed limit on a new road. Too low and nobody arrives on time. Too high and accidents rise. You want the **lowest limit that still gets every delivery truck through in a day**. You cannot calculate it from a formula, but you can **test** any limit: simulate a day of traffic and see whether it works. Testing every limit from 1 to 200 km/h is slow. If you notice that "works at 80" always means "works at 90", you can test 100, then 50, then 75, and home in on the answer in a handful of tests.

That is **binary search on the answer space**. Instead of searching a sorted array for a value, you search the **range of possible answers** for the best one that passes a yes/no test. It appears in:

- **Capacity planning:** the smallest server size that finishes all jobs within a deadline; the smallest ship capacity for a shipping schedule.
- **Rates and speeds:** the slowest eating speed, download rate or worker speed that still finishes in time.
- **Fair splitting:** dividing work so the busiest person has as little as possible (minimize the maximum), or spacing things so the closest pair is as far apart as possible (maximize the minimum).
- **Numerical work:** square roots, cube roots and the nth root of a number, found without any special function.
- **DSA interviews:** "capacity to ship packages", "koko eating bananas", "split array largest sum", "allocate books" and "aggressive cows" are all this one idea.

The key skill is not the loop, which you already know from binary search. It is **recognising** when the answer itself can be searched, and **writing the yes/no test**.

## B. Prerequisites

- Binary search on a sorted array, the `low`, `high`, `mid` loop and why the range shrinks: [Binary Search](../../06-searching-and-sorting/02-binary-search/lesson.md).
- The first-yes and last-yes boundary versions, and the lower or upper middle: [Binary Search Variations and Boundary Handling](../../06-searching-and-sorting/03-binary-search-variations/lesson.md).
- Writing a function that returns `true` or `false`, and passing values between functions: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md).
- Loops that add things up and keep running totals: [Counters, Accumulators, Flags and State Variables](../../02-logic-building/02-counters-accumulators-flags/lesson.md).
- Counting work with Big O and comparing a slow idea with a faster one: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md) and [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md).
- Asking "is it safe to discard this?" before moving an edge: [Two Pointers](../../07-problem-solving-patterns/02-two-pointers/lesson.md).

## C. Explanation from zero

### C.1 The guessing game, with a twist

In the classic game you think of a number from 1 to 100 and a friend guesses. After each guess you say "higher" or "lower". Ten guesses are always enough, because each answer throws away half of the numbers.

Now change the game. Nobody thinks of a number. Instead you are asked: *"What is the smallest number of hours a machine must run to make 500 parts, if it makes 20 parts an hour?"* You could ask a friend to guess an hour count and check it yourself: "does 20 hours make 500 parts?" (20 × 20 = 400, no) so "too few". The friend learns only **"yes, enough"** or **"no, not enough"**, and that is exactly as useful as "higher" or "lower".

The new game has three parts:

1. A **search space**: the whole range of numbers that could be the answer (for example every whole number of hours from 1 to 1000).
2. A **feasibility test**: a function `canDo(x)` that answers *"is x good enough?"* with `true` or `false`. We call a candidate **feasible** when the test says yes.
3. A **monotonic** test: the answers form one unbroken block of "no" followed by one unbroken block of "yes" (or the other way round). "Monotonic" means the answer only changes direction once.

### C.2 What the search space looks like

Write every candidate in a row with the test result below it. A *minimize* question ("the smallest x that works") looks like this:

```text
candidate:  1    2    3    4    5    6    7    8    9   10
canDo:     no   no   no   no   no  YES  YES  YES  YES  YES
                                    ^ the answer: the FIRST yes
```

A *maximize* question ("the largest x that works") is the mirror image:

```text
candidate:  1    2    3    4    5    6    7    8    9   10
canDo:    YES  YES  YES  YES  YES   no   no   no   no   no
                              ^ the answer: the LAST yes
```

Compare this with the binary search you know. There, the array is sorted, and "is `items[mid]` at least the target?" gives no, no, no, yes, yes, yes. Here **there is no array at all**. The "items" are the numbers `low` to `high`, and `canDo(mid)` plays the role of the comparison. The loop from the previous topics works unchanged.

Why is the test monotonic? Because a bigger **capacity**, a faster **speed**, or more **time** only makes a job easier, and a bigger **demand** only makes it harder. Before you search, always ask: *"if x works, must x + 1 also work?"* (or the reverse). If yes, you may binary search. If the answer is "sometimes", the test is not monotonic and discarding half the range is unsafe.

### C.3 The four steps

1. **Name the answer.** "The answer is a whole number of days / a speed / a distance." This is what we search over.
2. **Write `canDo(x)`.** Pretend the answer is `x` and check whether the rules can be met. This is usually a short loop that **simulates** the situation greedily (take as much as you can, start a new group only when forced). Its cost is called the **check cost**.
3. **Pick bounds.** A `low` that is the smallest value that could possibly be the answer, and a `high` that is certainly feasible (minimize) or certainly the largest possible (maximize).
4. **Run the boundary search.** Use the first-yes loop for "smallest feasible" and the last-yes loop for "largest feasible".

### C.4 Choosing bounds

Bounds are the part beginners find hardest, so here are the usual sources.

| Question | `low` | `high` |
|---|---|---|
| Smallest capacity so a ship can carry every package in order | the heaviest single package (it must fit) | the total weight (everything in one day) |
| Slowest speed to finish piles within a time limit | 1 | the largest pile (finishing any pile takes one hour) |
| Smallest "largest part" when splitting a list into k parts | the largest item | the sum of all items |
| Largest "smallest gap" when placing k things | 0 (or 1) | last position minus first position |
| Integer square root of `n` | 0 | `n` |

Two rules of thumb. A bound that is **too wide** costs one extra step per doubling, which is harmless. A bound that is **too narrow** can exclude the true answer, which is a bug. When unsure, widen. But the bound must also keep `canDo` meaningful: a capacity below the heaviest package makes the test impossible, so there `low` must not be 0.

### C.5 Two loops, and why the middle matters

*Smallest feasible value* (the first yes). If `mid` is a yes, it might be the answer, so keep it: `high = mid`. If it is a no, discard it and everything below: `low = mid + 1`. The loop `while (low < high)` ends with `low === high`, which is the first yes. The **lower middle** `low + Math.floor((high - low) / 2)` is safe here.

*Largest feasible value* (the last yes). If `mid` is a yes, keep it: `low = mid`. If it is a no, discard it and everything above: `high = mid - 1`. This version needs the **upper middle** `low + Math.ceil((high - low) / 2)`. With the lower middle and `low = mid`, a range such as `low = 4, high = 5` gives `mid = 4`, sets `low = 4` again, and loops forever.

Both loops assume the answer exists inside `[low, high]`. For "smallest feasible", `high` must be a yes. For "largest feasible", `low` must be a yes.

### C.6 Minimise the maximum, maximise the minimum

Two phrases mark this pattern almost every time:

- **"Minimize the largest ..."** (the heaviest load, the longest shift, the biggest part). Search the largest value. `canDo(x)` asks: *can we arrange things so that nothing is bigger than x?* Larger `x` is easier, so you want the first yes.
- **"Maximize the smallest ..."** (the shortest gap, the least candy). Search the smallest value. `canDo(x)` asks: *can we arrange things so that nothing is smaller than x?* Larger `x` is harder, so you want the last yes.

The trick is that a hard "best arrangement" question becomes an easy "is this limit achievable" question, because checking one limit needs only a greedy pass, not a search over all arrangements.

### C.7 Numbers that are not whole

For a square root such as the square root of 2, the answer is a fraction, and there is no "next" candidate to step to. We search a range of real numbers instead, and stop when the range is smaller than a chosen **tolerance** (how much error we accept, for example 0.001). The middle is `(low + high) / 2` without flooring, and a yes/no moves one edge to `mid` exactly: there is no `+ 1` or `- 1`, because `mid` is not a whole position. A loop that runs a fixed number of times, such as 60, is also fine: each pass halves the range, and 60 halvings shrink any realistic range below the precision of a JavaScript number. Never compare two decimals with `===`; compare `Math.abs(a - b) < tolerance`.

### C.8 Cost

Let `R` be the number of candidates, `high - low + 1`. The search probes about log₂(R) values, and each probe costs one run of `canDo`. If `canDo` is one pass over `n` items, the total is O(n · log R), where R is the size of the range, not of the array. For ship capacity with 50,000 packages and a total weight of 25 million, that is about 25 probes of 50,000 steps each, roughly 1.25 million steps. Trying every capacity would be 25 million probes of 50,000 steps each. Auxiliary space is usually O(1).

## D. Syntax and rules

No new JavaScript appears. The two templates below are the boundary searches you know, with `canDo(mid)` as the comparison.

### Template 1: the smallest value that works (first yes)

```js
let low = smallestPossible;
let high = aValueThatSurelyWorks;
while (low < high) {
  const mid = low + Math.floor((high - low) / 2); // lower middle
  if (canDo(mid)) {
    high = mid; // mid works: keep it, look lower
  } else {
    low = mid + 1; // mid fails: discard it and everything below
  }
}
return low; // low === high, the first value that works
```

### Template 2: the largest value that works (last yes)

```js
let low = aValueThatSurelyWorks;
let high = largestPossible;
while (low < high) {
  const mid = low + Math.ceil((high - low) / 2); // upper middle
  if (canDo(mid)) {
    low = mid; // mid works: keep it, look higher
  } else {
    high = mid - 1; // mid fails: discard it and everything above
  }
}
return low;
```

### Template 3: decimals

```js
while (high - low > tolerance) {
  const mid = (low + high) / 2; // no flooring
  if (canDo(mid)) {
    low = mid; // for a "largest" search; swap the two lines for a "smallest" search
  } else {
    high = mid;
  }
}
```

Rules, with reasons:

1. **Write a comment that says what a candidate means** ("`mid` is a ship capacity in kilograms") before the loop. It prevents mixing up days and capacity.
2. **Test monotonicity first.** If x works and x + 1 might not, the search is invalid.
3. **Matching pair:** first-yes uses `high = mid` with the lower middle; last-yes uses `low = mid` with the upper middle. Mixing them can loop forever.
4. **`canDo` must be pure**: it only reads its inputs. A test that changes the data gives different answers on later probes.
5. **Check costs.** Say `n` is the number of items and `R` the range size: time O(n · log R).
6. **Whole numbers beyond about nine quadrillion** lose exactness in JavaScript (`Number.MAX_SAFE_INTEGER`, 2⁵³ − 1). A product such as `mid * mid` stays safe while `mid` is below about 94 million; keep the constraints small.

## E. Code examples

### Example 1: Integer square root

**Problem.** Return the largest whole number whose square is at most `n`, without `Math.sqrt`. For `n = 15` the answer is 3, because 3 × 3 = 9 fits and 4 × 4 = 16 does not.

**Plan.** The answer is a whole number from 0 to `n`. `canDo(x)` is "`x * x <= n`". It is a yes for small `x` and a no for large `x`: the **last yes** shape.

```text
low = 0 (surely yes), high = n
while low < high:
    mid = upper middle
    if mid * mid <= n: low = mid else: high = mid - 1
return low
```

```js
function integerSquareRoot(n) {
  let low = 0;
  let high = n;
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2);
    if (mid * mid <= n) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

console.log(integerSquareRoot(0), integerSquareRoot(15), integerSquareRoot(16), integerSquareRoot(1000000));
```

```output
0 3 4 1000
```

**Line by line.**

1. `let low = 0; let high = n;` The candidates are 0 up to `n`. 0 always passes, so a yes exists inside the range.
2. `while (low < high)` runs until one candidate is left.
3. `const mid = low + Math.ceil(...)` takes the upper middle. With `low = mid` below, the lower middle could repeat forever.
4. `if (mid * mid <= n) low = mid;` A yes: `mid` could be the answer, and a bigger one could be too, so keep `mid` and discard everything below it.
5. `else high = mid - 1;` A no: `mid` and every bigger candidate square too much, so discard them.
6. `return low;` When the range is one candidate wide, that candidate is the last yes.

Time: O(log n) probes of O(1) each. Space: O(1).

### Example 2: Least ship capacity

**Problem.** Packages with the weights `weights` must be shipped **in the given order**. A ship carries at most `capacity` per day, and packages cannot be split across days. Return the smallest capacity that ships everything within `maxDays` days.

**Plan.** The answer is a capacity. A bigger ship is never worse, so `canShip(capacity)` is no, no, ..., yes, yes. The bounds come from the table in C.4: the heaviest package to the total weight. To check one capacity, load packages greedily and start a new day only when the next package does not fit.

```text
canShip(capacity): days = 1, load = 0
    for each weight: if load + weight > capacity: days += 1, load = 0
                     load += weight
    return days <= maxDays
smallest-feasible search from max(weights) to sum(weights)
```

```js
function daysNeeded(weights, capacity) {
  let days = 1;
  let load = 0;
  for (const weight of weights) {
    if (load + weight > capacity) {
      days += 1;
      load = 0;
    }
    load += weight;
  }
  return days;
}

function leastCapacity(weights, maxDays) {
  let low = Math.max(...weights);
  let high = weights.reduce((total, weight) => total + weight, 0);
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (daysNeeded(weights, mid) <= maxDays) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

const weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
console.log(leastCapacity(weights, 5), leastCapacity(weights, 1), leastCapacity(weights, 10));
```

```output
15 55 10
```

**Line by line.**

1. `daysNeeded` is the whole feasibility test. `load` is today's weight so far.
2. `if (load + weight > capacity)` The package does not fit today, so it opens a new day and the load restarts. Because the order is fixed, nothing is gained by skipping ahead.
3. `load += weight;` Whether it started a day or not, the package joins today's load. A package heavier than `capacity` would still be counted, which is why `low` starts at the heaviest weight.
4. `Math.max(...weights)` is the smallest ship that could work at all. The sum is a ship that finishes in one day.
5. `daysNeeded(weights, mid) <= maxDays` is `canDo(mid)`.
6. `high = mid` keeps a working capacity; `low = mid + 1` discards a failing one. `maxDays = 1` gives 55 (the total) and `maxDays = 10` gives 10 (the heaviest package).

Time: O(n · log(sum)) where `n` is the number of packages. Space: O(1).

### Example 3: Spreading routers apart

**Problem.** `positions` is a sorted list of distinct spots along a corridor. Place `routerCount` routers on spots so that the **closest pair is as far apart as possible**, and return that closest distance.

**Plan.** The answer is a distance. A larger required distance is harder, so `canKeepApart(gap)` is yes, yes, ..., no, no: the **last yes**. To check one `gap`, place the first router at the first spot, and then the next router at the first spot at least `gap` further on. Placing early leaves the most room for later routers, so if even this greedy placement fits fewer than `routerCount` routers, no placement can.

```js
function canKeepApart(positions, routerCount, gap) {
  let placed = 1;
  let lastPosition = positions[0];
  for (let index = 1; index < positions.length; index += 1) {
    if (positions[index] - lastPosition >= gap) {
      placed += 1;
      lastPosition = positions[index];
    }
  }
  return placed >= routerCount;
}

function widestMinimumGap(positions, routerCount) {
  let low = 0;
  let high = positions[positions.length - 1] - positions[0];
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2);
    if (canKeepApart(positions, routerCount, mid)) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

const spots = [1, 2, 4, 8, 9];
console.log(widestMinimumGap(spots, 3), widestMinimumGap(spots, 2), widestMinimumGap(spots, 5));
```

```output
3 8 1
```

**Line by line.**

1. `placed = 1` counts the router on the first spot, `lastPosition` is where the latest router sits.
2. `>= gap` accepts a spot exactly `gap` away; the rule is "at least".
3. `return placed >= routerCount` can place at least enough routers. Extra spots mean extra routers could be placed, which is fine, since you may place fewer.
4. `low = 0` always works, so the range holds a yes. `high` is the span of the corridor: two routers cannot be further apart.
5. The loop is the last-yes template. For 3 routers on `1, 2, 4, 8, 9` the best is `1, 4, 8` with closest distance 3; for 2 routers it is `1` and `9`, distance 8; with 5 routers every spot is used and the closest pair is 1.

Time: O(n · log(span)). Space: O(1).

### Example 4: Square root of a decimal

**Problem.** Return a number within `tolerance` below the square root of `value`, where `value` may be a decimal such as 2 or 0.25.

**Plan.** Candidates are real numbers, so we keep halving until the range is tiny. For `value` below 1 the root is larger than the value, so `high` starts at `Math.max(1, value)`.

```js
function squareRootWithin(value, tolerance) {
  let low = 0;
  let high = Math.max(1, value);
  while (high - low > tolerance) {
    const mid = (low + high) / 2;
    if (mid * mid <= value) {
      low = mid;
    } else {
      high = mid;
    }
  }
  return low;
}

console.log(squareRootWithin(2, 0.001).toFixed(3), squareRootWithin(0.25, 0.0001).toFixed(3));
```

```output
1.414 0.500
```

**Line by line.**

1. `Math.max(1, value)` is a safe upper bound for any `value >= 0`: the root of a number above 1 is smaller than the number, and the root of a number below 1 is below 1.
2. `high - low > tolerance` keeps halving until the range is narrower than we accept.
3. `(low + high) / 2` has no flooring, since fractions are allowed.
4. A yes moves `low` to `mid` and a no moves `high` to `mid`. No `+ 1` or `- 1`: `mid` is not a position, only a real number we are testing.
5. `toFixed(3)` rounds the printed result, because a decimal such as 1.41421... would otherwise print many digits.

The range halves each pass, so the loop runs about log₂(range / tolerance) times. Space: O(1).

## F. Manual dry runs

### Dry run 1: `leastCapacity([3, 2, 2, 4, 1, 4], 3)`

`low = 4` (heaviest), `high = 16` (total). Each row tests one capacity with `daysNeeded`.

| Step | low | high | mid | days at mid | `<= 3`? | Next |
|---|---|---|---|---|---|---|
| 1 | 4 | 16 | 10 | 2 (`3+2+2 \| 4+1+4`) | yes | `high = 10` |
| 2 | 4 | 10 | 7 | 3 (`3+2+2 \| 4+1 \| 4`) | yes | `high = 7` |
| 3 | 4 | 7 | 5 | 4 (`3+2 \| 2 \| 4+1 \| 4`) | no | `low = 6` |
| 4 | 6 | 7 | 6 | 3 (`3+2 \| 2+4 \| 1+4`) | yes | `high = 6` |
| end | 6 | 6 | | | | return 6 |

The answer is 6: capacity 5 needs four days, capacity 6 needs three.

### Dry run 2: `integerSquareRoot(20)`

| Step | low | high | mid | `mid * mid` | `<= 20`? | Next |
|---|---|---|---|---|---|---|
| 1 | 0 | 20 | 10 | 100 | no | `high = 9` |
| 2 | 0 | 9 | 5 | 25 | no | `high = 4` |
| 3 | 0 | 4 | 2 | 4 | yes | `low = 2` |
| 4 | 2 | 4 | 3 | 9 | yes | `low = 3` |
| 5 | 3 | 4 | 4 | 16 | yes | `low = 4` |
| end | 4 | 4 | | | | return 4 |

Step 5 shows why the upper middle matters: with `low = 3` and `high = 4`, the lower middle would be 3, `low = 3` would not change, and the loop would run forever.

## G. Common mistakes

### Mistake 1: A test that is not monotonic

**What you see:** the search returns an answer that fails when you check it, or different bounds give different answers. **Why:** if "works at 7" does not imply "works at 8", halving the range throws away good candidates. **Fix:** before writing code, argue in one sentence why a larger (or smaller) value is never worse. If you cannot, this is not a binary-search problem.

### Mistake 2: Mixing the two loops

**What you see:** the program never ends, or returns a value one too high or too low. **Why:** `low = mid` with the lower middle repeats when `high = low + 1`; `high = mid` with the upper middle does the same on the other side. **Fix:** first yes means `high = mid` and the lower middle; last yes means `low = mid` and the upper middle.

### Mistake 3: A `low` that is too small

**What you see:** a capacity below the heaviest package "works", or a divide-by-zero when the speed is 0. **Why:** `canDo` was written assuming sensible candidates. **Fix:** start at the smallest candidate that makes the question meaningful (the heaviest package, speed 1), or make `canDo` return `false` for impossible values.

### Mistake 4: A `high` that is not a yes

**What you see:** for "smallest feasible", the search returns `high` even though it fails. **Why:** the loop only moves toward yes values it finds; if none exists in the range, it ends on the last edge. **Fix:** choose `high` that is certainly feasible, such as the total weight, or check `canDo(high)` first and return a sentinel such as `-1` when the problem allows no answer.

### Mistake 5: Searching on the wrong thing

**What you see:** a complicated `canDo` that tries every arrangement. **Why:** the search ran over something that is not the answer. **Fix:** the search variable must be the quantity that gets *tested*, such as the limit, never the arrangement. Ask: "what single number am I asked for?"

### Mistake 6: Decimal comparisons and endless float loops

**What you see:** `while (low !== high)` never ends with decimals, or `===` says two roots differ. **Why:** halving a decimal range may never produce two equal numbers. **Fix:** loop while `high - low > tolerance`, or run a fixed count such as 60 passes, and compare results with `Math.abs(a - b) < tolerance`.

## H. Guided exercises

### Guided exercise 1: Is the test monotonic?

For each question, say whether `canDo` is monotonic and in which direction. (a) "Can a chef cook all dishes in `t` minutes?" (b) "Is `x` a perfect square?" (c) "Can the parcels be shipped with a ship of size `c`?"

<details><summary>Check your answer</summary>

(a) Yes: more minutes is never worse, so the answers are no, ..., yes, ..., yes. (b) No: 4 is a perfect square, 5 is not, 9 is again. It cannot be binary searched as a yes/no block (but "is `x * x <= n`" can). (c) Yes: a bigger ship is never worse, so the first yes is the answer.

</details>

### Guided exercise 2: Choose the bounds

Books with the page counts `books = [4, 9, 2, 7]` are shared in order between 2 readers (each reader takes a block of neighbouring books), and you want the smallest possible maximum pages for any reader. State `low`, `high` and what `canDo(x)` checks.

<details><summary>Check your answer</summary>

`low = 9`, the biggest single book, since someone must read it. `high = 22`, the total, when one reader takes everything. `canDo(x)` walks through the books in order, starts a new reader when the next book would push the current reader above `x`, and checks `readersUsed <= 2`. The splits are `[4] | [9, 2, 7]` (largest 18), `[4, 9] | [2, 7]` (largest 13) and `[4, 9, 2] | [7]` (largest 15), so `canDo(12)` is no, `canDo(13)` is yes, and the answer is 13.

</details>

### Guided exercise 3: Pick the template

Write the loop header (`high = mid` or `low = mid`, and which middle) for: (a) the smallest speed that finishes in time, (b) the largest smallest-gap between k points.

<details><summary>Check your answer</summary>

(a) Smallest feasible: `high = mid`, `low = mid + 1`, lower middle `Math.floor`. (b) Largest feasible: `low = mid`, `high = mid - 1`, upper middle `Math.ceil`.

</details>

## I. Practice problems

Open [problems.md](./problems.md). The 50 problems move from naming candidates and writing `canDo`, through the classic shipping, eating, splitting and spacing questions, to decimals, hidden monotonicity and two-sided searches. Suggested pacing: attempt 1-10, then re-read section G; attempt 11-30 over two or three sittings, writing `canDo` before any loop; finish 31-50 after a break. For each problem, write the monotonic direction in a comment before coding.

## J. Mastery checklist

- [ ] I can say what the search space is for a question, and what one candidate means.
- [ ] I can explain why a `canDo` is monotonic, in one sentence.
- [ ] I can write a feasibility test as a single greedy pass over the input.
- [ ] I can choose `low` and `high` and justify both.
- [ ] I can write the first-yes and last-yes loops with the correct middle without looking.
- [ ] I can turn "minimize the maximum" and "maximize the minimum" into a `canDo(limit)`.
- [ ] I can find a square root or nth root to a given tolerance without `Math.sqrt`.
- [ ] I can state the cost as O(n · log R) and say what `n` and `R` are.

## K. Revision

### Recap

When the answer is a number you can test but not calculate, search the **range of possible answers**. Write `canDo(x)` as a yes/no check that gets easier (or harder) as `x` grows, choose bounds that surely contain the answer, and use the first-yes or last-yes binary search. "Minimize the maximum" and "maximize the minimum" are the classic disguises. For decimals, halve until the range is below a tolerance.

### Rules to remember

- The test must be **monotonic**: one block of no, one block of yes.
- First yes: `high = mid`, lower middle. Last yes: `low = mid`, upper middle.
- The search variable is the **answer**, not the arrangement.
- `canDo` is usually a greedy loop over the input, so the cost is O(n · log R).
- Choose `low` so `canDo` is meaningful and `high` so it is certainly feasible.
- For decimals, loop while `high - low > tolerance` and compare with a tolerance, never `===`.

### Self-test

1. What two things must you provide to binary search on the answer space?

   <details><summary>Answer</summary>

   A range of candidate answers (`low` to `high`), and a monotonic yes/no function `canDo(x)`.

   </details>

2. When searching for the smallest feasible value, which middle do you use and what do you do on a yes?

   <details><summary>Answer</summary>

   The lower middle `low + Math.floor((high - low) / 2)`; on a yes set `high = mid`, on a no set `low = mid + 1`.

   </details>

3. Why is `low` for ship capacity the heaviest package and not 1?

   <details><summary>Answer</summary>

   A ship smaller than the heaviest package can never carry it, so those capacities are impossible. Starting at the heaviest keeps `canDo` meaningful.

   </details>

4. The range is 1 to 1,000,000 and `canDo` loops over 10,000 items. About how many steps?

   <details><summary>Answer</summary>

   About 20 probes (log₂ of a million) times 10,000 steps, which is roughly 200,000 steps.

   </details>

5. Why is "is `x` a perfect square?" not a valid `canDo`?

   <details><summary>Answer</summary>

   It is not monotonic: it alternates between yes and no, so a no at `mid` says nothing about the numbers above or below it.

   </details>

---

**Previous:** [Fast and Slow Pointers](../05-fast-and-slow-pointers/lesson.md) · **Next:** [Recursion and Backtracking](../07-recursion-and-backtracking/lesson.md)
