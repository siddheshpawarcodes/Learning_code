# Binary Search on the Answer Space: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Fast and Slow Pointers](../05-fast-and-slow-pointers/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Say what the search space of a question is, and what one candidate answer means.
- Write a feasibility test `canDo(x)` as a short greedy pass, and argue that it is monotonic.
- Choose `low` and `high` so that the range surely holds the answer.
- Use the first-yes loop (smallest feasible) and the last-yes loop (largest feasible) with the correct middle.
- Turn "minimize the maximum" and "maximize the minimum" into a yes/no test on a limit.
- Search decimal answers with a tolerance, or scale them to whole units.
- State the cost as O(n · log R) and compare it with trying every candidate.

## The concept in brief

When a question asks for a **number you can test but not calculate** (a capacity, a speed, a distance, a number of days), you binary search the **range of possible answers** instead of an array.

| Part | Meaning |
|---|---|
| Search space | every candidate from `low` to `high` |
| `canDo(x)` | `true` if candidate `x` is good enough, usually one greedy loop over the input |
| Monotonic | the results are one block of no and one block of yes |
| First yes | the smallest feasible value ("minimize ...") |
| Last yes | the largest feasible value ("maximize ...") |

## Syntax and important rules

```text
Smallest feasible                      Largest feasible
while low < high:                      while low < high:
  mid = low + floor((high-low)/2)        mid = low + ceil((high-low)/2)
  if canDo(mid): high = mid              if canDo(mid): low = mid
  else:          low = mid + 1           else:          high = mid - 1
return low                             return low
```

1. Comment what a candidate means before the loop.
2. Before coding, say why a bigger (or smaller) candidate is never worse.
3. First yes pairs with `high = mid` and the lower middle. Last yes pairs with `low = mid` and the upper middle.
4. `high` must be feasible (first yes) and `low` must be feasible (last yes), or the loop ends on a candidate that fails.
5. `canDo` reads its inputs and changes nothing.
6. Decimals: loop while `high - low > tolerance`, with no `+ 1` or `- 1`, and compare with `Math.abs(a - b) < tolerance`.
7. Cost is O(n · log R): `n` is the input size, `R` is `high - low + 1`.
8. From Problem 21 on, solutions often show the slow idea first and then an `#### Improved approach`.

## Worked examples

### Worked Example 1: Fewest Printers

**Restate the task.** An office must print `pages` pages within `minutes` minutes. Each printer prints `pagesPerMinute` pages a minute. Return the fewest printers that finish in time.

**By hand.** 1000 pages, 10 minutes, 20 pages a minute: one printer prints 200 pages, so we need 1000 / 200 = 5 printers.

**Thinking.** The answer is a printer count from 1 to `pages` (one page each is always enough). `canDo(p)` is `p * pagesPerMinute * minutes >= pages`. More printers never hurt, so we want the first yes.

```text
low = 1, high = pages
while low < high: mid = lower middle
    if mid printers are enough: high = mid else low = mid + 1
return low
```

```js
function fewestPrinters(pages, minutes, pagesPerMinute) {
  let low = 1;
  let high = pages;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (mid * pagesPerMinute * minutes >= pages) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

console.log(fewestPrinters(1000, 10, 20));
console.log(fewestPrinters(1, 10, 20));
console.log(fewestPrinters(1001, 10, 20));
```

```output
5
1
6
```

**Why it works, by trace.** For 1000 pages: `low = 1, high = 1000, mid = 500` works, `high = 500`; `mid = 250` works; ... until `mid = 5` works and `mid = 4` fails (800 pages). Each step halves the range.

### Worked Example 2: Tallest Block Tower

**Restate the task.** Level 1 of a tower needs 1 block, level 2 needs 2 blocks, and so on. Return the tallest tower you can finish with `blocks` blocks.

**By hand.** 10 blocks: 1 + 2 + 3 + 4 = 10, so 4 levels. With 9 blocks: 1 + 2 + 3 = 6 and level 4 would need 4 more, so 3 levels.

**Thinking.** The answer is a height from 0 to `blocks`. `canDo(h)` is `h * (h + 1) / 2 <= blocks` (the blocks needed for `h` levels). Taller is harder, so we want the **last** yes: `low = mid` and the upper middle.

```js
function tallestTower(blocks) {
  let low = 0;
  let high = blocks;
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2);
    if ((mid * (mid + 1)) / 2 <= blocks) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

console.log(tallestTower(10));
console.log(tallestTower(9));
console.log(tallestTower(0));
```

```output
4
3
0
```

**Why it works, by trace.** For 9 blocks: `low = 0, high = 9`, `mid = 5` needs 15, no, `high = 4`; `mid = 2` needs 3, yes, `low = 2`; `mid = 3` needs 6, yes, `low = 3`; `mid = 4` needs 10, no, `high = 3`. Answer 3.

## How to use this file

1. Read the problem, then write in a comment: what is the answer, what does `canDo` check, and why is it monotonic?
2. Work the example by hand before opening the starter code.
3. Use hints one at a time. Hint 3 gives the idea, never the finished code.
4. Compare with the solution at the end, including its dry run and complexity.
5. Tick the practice status boxes. Revisit the ones you needed hints for after a week.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | First Yes in a Row | Beginner | first yes in a monotonic boolean row |
| 2 | Enough Parts in Time | Beginner | writing a one-line `canDo` |
| 3 | Days a Ship Needs | Beginner | the greedy day-counting simulation |
| 4 | Shrink on a Verdict | Beginner | which edge moves after yes or no |
| 5 | Smallest Hours for the Order | Beginner | first yes over a numeric range |
| 6 | Floor Cube Root | Beginner | last yes with a power test |
| 7 | Last Yes in a Row | Beginner | last yes in a boolean row |
| 8 | Trace the Answer Probes | Beginner | recording the middles a search visits |
| 9 | Is It a Perfect Square | Beginner | last yes, then compare |
| 10 | Hours at a Speed | Beginner | rounding up inside `canDo` |
| 11 | Slowest Eating Speed | Beginner | first yes with a sum of rounded-up hours |
| 12 | Fix the Stuck Answer Search | Beginner | repairing a mismatched middle |
| 13 | Pick the Bounds | Beginner | choosing `low` and `high` per question |
| 14 | Check a Claimed Capacity | Beginner | verifying a boundary with two probes |
| 15 | Check the Test Is Monotonic | Beginner | verifying one block of no and one of yes |
| 16 | Longest Equal Ribbon Cut | Beginner | last yes with a count of pieces |
| 17 | Smallest Divisor Under a Threshold | Beginner | first yes with a sum of ceilings |
| 18 | First Failing Build | Beginner | searching with a supplied predicate |
| 19 | Square Root Rounded Up | Beginner | first yes versus last yes |
| 20 | Scan or Halve the Answers | Beginner | counting `canDo` calls |
| 21 | Least Capacity With a Day Plan | Basic | search, then rebuild the greedy plan |
| 22 | Fewest Days for Bouquets | Basic | `canDo` on consecutive items; impossible case |
| 23 | Integer Nth Root | Basic | a power loop inside `canDo` |
| 24 | Allocate Pages to Students | Basic | minimize the maximum, with a guard |
| 25 | Magnetic Force Between Balls | Basic | maximize the minimum, sorting first |
| 26 | Minimum Time to Complete Trips | Basic | counting work done by time `t` |
| 27 | Minimum Limit of Balls in a Bag | Basic | counting operations needed for a limit |
| 28 | Smallest Square for Rectangles | Basic | a product of two divisions in `canDo` |
| 29 | Speed to Arrive on Time | Basic | mixed rounding, impossible answer |
| 30 | Safe Speed Range | Basic | one first-yes and one last-yes search |
| 31 | Maximum Weeks of Work | Intermediate | feasibility by counting, a cap per item |
| 32 | Try Every Capacity Versus Halving | Intermediate | comparing a scan with the search |
| 33 | Smallest Heating Radius | Intermediate | covering sorted points with a radius |
| 34 | Reusable firstTrue Helper | Intermediate | a generic search taking `canDo` |
| 35 | Cable Cutting to Whole Centimetres | Intermediate | scaling decimals to whole units |
| 36 | Cube Root to a Tolerance | Intermediate | decimal search with tolerance |
| 37 | Solve a Rising Equation | Intermediate | bisection on an increasing function |
| 38 | Nth Magical Number | Intermediate | counting multiples with gcd and lcm |
| 39 | Maximum Value at an Index | Intermediate | a budget `canDo` with a closed form |
| 40 | Kth Smallest in a Multiplication Table | Intermediate | counting values at most `x` |
| 41 | Minimize Gas Station Gap | Medium | decimal search with a counting test |
| 42 | Kth Smallest in a Sorted Matrix | Medium | staircase counting in a sorted grid |
| 43 | Maximum Running Time of Computers | Medium | sharing batteries, a sum test |
| 44 | Maximum Removable Characters | Medium | search on a count, subsequence check |
| 45 | Minimize Maximum Pair Difference | Medium | sorting plus greedy pairing |
| 46 | Kth Smallest Pair Distance | Medium | counting pairs with two pointers |
| 47 | Highest Average of a Long Stretch | Medium | decimal answer with prefix sums |
| 48 | Recover the Split | Medium | searching, then constructing the cuts |
| 49 | Ship With a Package Count Limit | Medium | two limits inside one `canDo` |
| 50 | Divide Chocolate | Medium | maximize the minimum of contiguous parts |

## Problems

### Problem 01: First Yes in a Row

- **Difficulty:** Beginner
- **Concepts:** monotonic row, first yes, `high = mid`
- **Problem description:** A row of test results is a block of `false` followed by a block of `true` (either block may be empty). Return the index of the first `true` using binary search, or `-1` if there is none.
- **Input:** `row`, an array of booleans that never goes from `true` back to `false`.
- **Output:** the index of the first `true`, or `-1`.
- **Constraints:** `0 <= row.length <= 100000`.
- **Example:**

  ```text
  Input:  firstYesIndex([false, false, true, true])
  Output: 2
  Input:  firstYesIndex([false, false])
  Output: -1
  ```

- **Explanation:** The first `true` sits at index 2. In the second row every entry is `false`.
- **Hints:**
  - **Hint 1:** The answer could be "one past the end" when no `true` exists. Let the range include that position.
  - **Hint 2:** Use `low = 0`, `high = row.length`, and read `row[mid]` only while `low < high` (so `mid < row.length`).
  - **Hint 3:** While `low < high`: if `row[mid]` is true set `high = mid`, else `low = mid + 1`. At the end, `low === row.length` means there was no yes.
- **Starter code:**

  ```js
  function firstYesIndex(row) {
    // TODO: binary search for the first true; return -1 when there is none
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Enough Parts in Time

- **Difficulty:** Beginner
- **Concepts:** writing `canDo`, a yes/no test
- **Problem description:** A machine makes `partsPerHour` parts every hour. Return `true` if running it for `hours` hours makes at least `target` parts. This is the kind of test `canDo` will be in every later problem.
- **Input:** `partsPerHour`, `hours`, `target` (whole numbers).
- **Output:** a boolean.
- **Constraints:** all three are `>= 0`.
- **Example:**

  ```text
  Input:  canMakeParts(20, 3, 50)
  Output: true
  Input:  canMakeParts(20, 2, 50)
  Output: false
  ```

- **Explanation:** In 3 hours the machine makes 60 parts, which is at least 50. In 2 hours it makes only 40.
- **Hints:**
  - **Hint 1:** How many parts are made in total?
  - **Hint 2:** Compare that total with `target`, and return the comparison itself.
  - **Hint 3:** Total made = `partsPerHour * hours`; the answer is whether it is `>= target`. A target of 0 is met even by a machine that makes nothing.
- **Starter code:**

  ```js
  function canMakeParts(partsPerHour, hours, target) {
    // TODO: return true when enough parts are made
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Days a Ship Needs

- **Difficulty:** Beginner
- **Concepts:** greedy simulation, counting groups
- **Problem description:** Packages must be shipped in the given order. A ship carries at most `capacity` per day. Load each day until the next package would not fit, then start a new day. Return the number of days needed.
- **Input:** `weights` (positive whole numbers, in shipping order) and `capacity`.
- **Output:** the number of days.
- **Constraints:** `1 <= weights.length`, and `capacity` is at least the heaviest package.
- **Example:**

  ```text
  Input:  daysNeeded([3, 2, 2, 4, 1, 4], 6)
  Output: 3
  Input:  daysNeeded([3, 2, 2, 4, 1, 4], 16)
  Output: 1
  ```

- **Explanation:** With capacity 6 the days are `3+2`, `2+4` and `1+4`.
- **Hints:**
  - **Hint 1:** Keep today's load in a variable.
  - **Hint 2:** Before adding a package, check whether it fits today.
  - **Hint 3:** Start with `days = 1` and `load = 0`. For each weight: if `load + weight > capacity`, count a new day and reset `load` to 0. Then add the weight to `load`.
- **Starter code:**

  ```js
  function daysNeeded(weights, capacity) {
    // TODO: count the days with a greedy loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Shrink on a Verdict

- **Difficulty:** Beginner
- **Concepts:** the four range updates
- **Problem description:** One step of the search has probed `mid` and `canDo(mid)` gave `verdict`. Return the new `[low, high]`. When `wantSmallest` is `true` we are looking for the first yes, otherwise the last yes.
- **Input:** `low`, `high`, `mid` (whole numbers), `verdict` (boolean), `wantSmallest` (boolean).
- **Output:** an array `[newLow, newHigh]`.
- **Constraints:** `low <= mid <= high`.
- **Example:**

  ```text
  Input:  shrinkRange(1, 10, 5, true, true)
  Output: [1, 5]
  Input:  shrinkRange(1, 10, 5, false, false)
  Output: [1, 4]
  ```

- **Explanation:** For the first yes, a yes keeps `mid` as the new `high`. For the last yes, a no discards `mid` and everything above it.
- **Hints:**
  - **Hint 1:** There are four cases: two for each kind of search.
  - **Hint 2:** A yes keeps `mid`; a no discards it.
  - **Hint 3:** First yes: yes gives `[low, mid]`, no gives `[mid + 1, high]`. Last yes: yes gives `[mid, high]`, no gives `[low, mid - 1]`.
- **Starter code:**

  ```js
  function shrinkRange(low, high, mid, verdict, wantSmallest) {
    // TODO: return [newLow, newHigh]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Smallest Hours for the Order

- **Difficulty:** Beginner
- **Concepts:** first yes over numbers, no array
- **Problem description:** A machine makes `partsPerHour` parts an hour. Return the smallest whole number of hours that makes at least `target` parts, using binary search over the hours.
- **Input:** `partsPerHour` (at least 1) and `target` (0 or more).
- **Output:** the smallest whole number of hours.
- **Constraints:** `1 <= partsPerHour <= 1000`, `0 <= target <= 10^9`.
- **Example:**

  ```text
  Input:  smallestHours(20, 50)
  Output: 3
  Input:  smallestHours(20, 0)
  Output: 0
  ```

- **Explanation:** 2 hours make 40 parts and 3 hours make 60, so the answer is 3. A target of 0 needs no hours.
- **Hints:**
  - **Hint 1:** The answer is a number of hours, and more hours never hurt.
  - **Hint 2:** `target` hours is always enough (at least 1 part an hour), so `high = target`. The lowest candidate is 0.
  - **Hint 3:** First-yes loop over `0..target`, where `canDo(h)` is "`h * partsPerHour >= target`".
- **Starter code:**

  ```js
  function smallestHours(partsPerHour, target) {
    // TODO: first-yes search over the number of hours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Floor Cube Root

- **Difficulty:** Beginner
- **Concepts:** last yes, a power test
- **Problem description:** Return the largest whole number `x` with `x * x * x <= n`, without `Math.cbrt` or `**`.
- **Input:** `n`, a whole number.
- **Output:** the whole-number cube root, rounded down.
- **Constraints:** `0 <= n <= 10^12`.
- **Example:**

  ```text
  Input:  floorCubeRoot(26)
  Output: 2
  Input:  floorCubeRoot(27)
  Output: 3
  ```

- **Explanation:** 3 cubed is 27, which is more than 26, so 2 is the largest cube root that fits. For 27 it fits exactly.
- **Hints:**
  - **Hint 1:** The bigger `x` is, the more likely `x` cubed is too large.
  - **Hint 2:** This is the last-yes shape, so use the upper middle.
  - **Hint 3:** `low = 0` always fits and `high = n`. If `mid * mid * mid <= n`, keep `mid` (`low = mid`); otherwise discard it (`high = mid - 1`).
- **Starter code:**

  ```js
  function floorCubeRoot(n) {
    // TODO: last-yes search for the largest x with x*x*x <= n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Last Yes in a Row

- **Difficulty:** Beginner
- **Concepts:** last yes, a sentinel `low`
- **Problem description:** A row is a block of `true` followed by a block of `false` (either may be empty). Return the index of the last `true`, or `-1` if there is none.
- **Input:** `row`, an array of booleans that never goes from `false` back to `true`.
- **Output:** the index of the last `true`, or `-1`.
- **Constraints:** `0 <= row.length <= 100000`.
- **Example:**

  ```text
  Input:  lastYesIndex([true, true, false])
  Output: 1
  Input:  lastYesIndex([false, false])
  Output: -1
  ```

- **Explanation:** The last `true` is at index 1. With no `true` at all the answer is `-1`.
- **Hints:**
  - **Hint 1:** "No yes at all" can be seen as a yes sitting at position `-1`, before the row starts.
  - **Hint 2:** Start with `low = -1` and `high = row.length - 1`, and use the upper middle.
  - **Hint 3:** If `row[mid]` is true set `low = mid`, else `high = mid - 1`. Return `low`.
- **Starter code:**

  ```js
  function lastYesIndex(row) {
    // TODO: last-yes search; return -1 when there is no true
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Trace the Answer Probes

- **Difficulty:** Beginner
- **Concepts:** predicting a search, first yes
- **Problem description:** A first-yes search runs over the candidates `low` to `high`, where `canDo(x)` is `x >= answer`. Return the list of `mid` values it probes, in order. First work out the list by hand, then write the code.
- **Input:** `low`, `high`, `answer` (whole numbers with `low <= answer <= high`).
- **Output:** an array of the probed middles.
- **Constraints:** `1 <= low <= high <= 10^6`. Use the lower middle `low + Math.floor((high - low) / 2)`.
- **Example:**

  ```text
  Input:  probesFirstYes(1, 10, 7)
  Output: [5, 8, 7, 6]
  Input:  probesFirstYes(4, 4, 4)
  Output: []
  ```

- **Explanation:** `mid = 5` is a no (`5 >= 7` is false), so `low = 6`. Then `mid = 8` is a yes (`high = 8`), `mid = 7` is a yes (`high = 7`), and `mid = 6` is a no (`low = 7`), which leaves one candidate. A range that starts with one candidate needs no probe.
- **Hints:**
  - **Hint 1:** Run the normal first-yes loop and note each `mid`.
  - **Hint 2:** Push `mid` onto an array before the yes/no decision.
  - **Hint 3:** `while low < high`: compute `mid`, record it, then `high = mid` if `mid >= answer`, else `low = mid + 1`.
- **Starter code:**

  ```js
  function probesFirstYes(low, high, answer) {
    // TODO: return the array of mid values probed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Is It a Perfect Square

- **Difficulty:** Beginner
- **Concepts:** last yes, then check the candidate
- **Problem description:** Return `true` if `n` is a perfect square (a whole number times itself), without `Math.sqrt`. "Is `x` a square?" is not monotonic, so search for the largest `x` with `x * x <= n` and then check it.
- **Input:** `n`, a whole number.
- **Output:** a boolean.
- **Constraints:** `0 <= n <= 10^12`.
- **Example:**

  ```text
  Input:  isPerfectSquare(16)
  Output: true
  Input:  isPerfectSquare(14)
  Output: false
  ```

- **Explanation:** The largest `x` with `x * x <= 16` is 4, and `4 * 4` equals 16. For 14 the largest is 3, and `3 * 3` is 9, not 14.
- **Hints:**
  - **Hint 1:** Which part of the question is monotonic: "is a square" or "square at most `n`"?
  - **Hint 2:** Find the floor root with a last-yes search, then multiply it by itself.
  - **Hint 3:** `low = 0, high = n`, upper middle, `mid * mid <= n` means `low = mid`. At the end return `low * low === n`.
- **Starter code:**

  ```js
  function isPerfectSquare(n) {
    // TODO: find the largest x with x*x <= n, then compare x*x with n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Hours at a Speed

- **Difficulty:** Beginner
- **Concepts:** rounding up inside `canDo`
- **Problem description:** A monkey eats from piles of bananas. At `speed` bananas per hour it finishes one pile at a time, and a pile with fewer than `speed` bananas still takes a whole hour (it does not start the next pile in that hour). Return the total hours to eat every pile.
- **Input:** `piles` (positive whole numbers) and `speed` (at least 1).
- **Output:** the total number of hours.
- **Constraints:** `1 <= piles.length <= 10^4`.
- **Example:**

  ```text
  Input:  hoursNeeded([3, 6, 7, 11], 4)
  Output: 8
  Input:  hoursNeeded([3, 6, 7, 11], 30)
  Output: 4
  ```

- **Explanation:** At speed 4 the piles take 1, 2, 2 and 3 hours, which is 8. At speed 30 each pile takes one hour.
- **Hints:**
  - **Hint 1:** A pile of 6 at speed 4 needs 6 / 4 = 1.5 hours, but hours are whole.
  - **Hint 2:** Round each pile's time up with `Math.ceil`.
  - **Hint 3:** Add `Math.ceil(pile / speed)` for every pile into one total.
- **Starter code:**

  ```js
  function hoursNeeded(piles, speed) {
    // TODO: sum the rounded-up hours of every pile
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Slowest Eating Speed

- **Difficulty:** Beginner
- **Concepts:** first yes, a sum of rounded-up hours
- **Problem description:** Using the rule from Problem 10, the guard returns in `hours` hours. Return the smallest whole speed that lets the monkey finish every pile in time.
- **Input:** `piles` and `hours`.
- **Output:** the smallest speed.
- **Constraints:** `piles.length <= hours <= 10^9`, so some speed always works.
- **Example:**

  ```text
  Input:  minEatingSpeed([3, 6, 7, 11], 8)
  Output: 4
  Input:  minEatingSpeed([30, 11, 23, 4, 20], 6)
  Output: 23
  ```

- **Explanation:** Speed 3 needs 1 + 2 + 3 + 4 = 10 hours, too many. Speed 4 needs 8. In the second example speed 22 needs 7 hours and speed 23 needs 6.
- **Hints:**
  - **Hint 1:** A faster monkey never takes longer, so the test is no, ..., yes.
  - **Hint 2:** The slowest sensible speed is 1; the fastest you could need is the biggest pile.
  - **Hint 3:** First-yes loop over `1..max(piles)` where `canDo(speed)` is "total hours at that speed `<= hours`".
- **Starter code:**

  ```js
  function minEatingSpeed(piles, hours) {
    // TODO: first-yes search over the speed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Stuck Answer Search

- **Difficulty:** Beginner
- **Concepts:** matching the middle to the update
- **Problem description:** A function should return the fewest pumps whose combined rate moves `litres` litres in an hour (each pump moves `rate` litres). It hangs for `fewestPumps(10, 10)`. Study the buggy code below, then write a corrected `fewestPumps`.

  ```text
  function fewestPumps(rate, litres) {
    let low = 1;
    let high = litres;
    while (low < high) {
      const mid = low + Math.ceil((high - low) / 2);
      if (mid * rate >= litres) {
        high = mid;
      } else {
        low = mid + 1;
      }
    }
    return low;
  }
  ```

- **Input:** `rate` (at least 1) and `litres` (at least 1).
- **Output:** the fewest pumps.
- **Constraints:** `1 <= rate, litres <= 10^9`.
- **Example:**

  ```text
  Input:  fewestPumps(10, 10)
  Output: 1
  Input:  fewestPumps(10, 45)
  Output: 5
  ```

- **Explanation:** One pump moves 10 litres, enough for 10. For 45 litres four pumps move 40 and five pumps move 50.
- **Hints:**
  - **Hint 1:** When `low = 1` and `high = 2`, which `mid` does the buggy code pick, and what does `high = mid` do?
  - **Hint 2:** `high = mid` can leave the range unchanged if `mid` equals `high`.
  - **Hint 3:** The first-yes update `high = mid` needs the lower middle: `Math.floor`.
- **Starter code:**

  ```js
  function fewestPumps(rate, litres) {
    // TODO: write the corrected first-yes search
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Pick the Bounds

- **Difficulty:** Beginner
- **Concepts:** choosing `low` and `high`
- **Problem description:** For each kind of question, return the `[low, high]` range the search should start with. The `kind` is `'ship'` (least capacity for ordered packages), `'eating'` (slowest speed over piles), `'spacing'` (largest closest gap, positions sorted) or `'root'` (floor square root of `numbers[0]`).
- **Input:** `kind` (a string) and `numbers` (an array of whole numbers).
- **Output:** `[low, high]`.
- **Constraints:** `numbers` is not empty. Use the bounds from the lesson's table: ship `[max, sum]`, eating `[1, max]`, spacing `[0, last - first]`, root `[0, n]`.
- **Example:**

  ```text
  Input:  searchBounds('ship', [3, 2, 2, 4, 1, 4])
  Output: [4, 16]
  Input:  searchBounds('spacing', [1, 2, 4, 8, 9])
  Output: [0, 8]
  ```

- **Explanation:** A ship must carry the heaviest package (4) and one day carries all 16. The corridor spans from 1 to 9, so no two routers are more than 8 apart.
- **Hints:**
  - **Hint 1:** Ask what is the smallest possible answer and what is surely enough.
  - **Hint 2:** Compute the largest and the total with a loop; do not use `Math.max(...numbers)` on huge arrays.
  - **Hint 3:** Branch on `kind` and return the pair for that kind.
- **Starter code:**

  ```js
  function searchBounds(kind, numbers) {
    // TODO: return [low, high] for the given kind
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Check a Claimed Capacity

- **Difficulty:** Beginner
- **Concepts:** verifying a boundary with two probes
- **Problem description:** A colleague claims `claimed` is the least ship capacity that moves ordered `weights` within `maxDays` days. Return `true` only when `claimed` works and `claimed - 1` does not. A capacity below the heaviest package never works.
- **Input:** `weights`, `maxDays`, `claimed`.
- **Output:** a boolean.
- **Constraints:** `1 <= weights.length`, all numbers positive.
- **Example:**

  ```text
  Input:  isLeastCapacity([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5, 15)
  Output: true
  Input:  isLeastCapacity([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5, 16)
  Output: false
  ```

- **Explanation:** Capacity 15 needs 5 days and capacity 14 needs 6. Capacity 16 works too, but 15 already works, so 16 is not the least.
- **Hints:**
  - **Hint 1:** The least feasible value is the first yes, so its left neighbour must be a no.
  - **Hint 2:** Write a helper `works(capacity)` that rejects capacities below the heaviest package, then counts days.
  - **Hint 3:** Return `works(claimed) && !works(claimed - 1)`.
- **Starter code:**

  ```js
  function isLeastCapacity(weights, maxDays, claimed) {
    // TODO: check claimed works and claimed - 1 does not
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Check the Test Is Monotonic

- **Difficulty:** Beginner
- **Concepts:** monotonic means one block of no, one block of yes
- **Problem description:** Before binary searching on the answer, you must know the test is monotonic. Given a function `canDo` and a range of whole numbers, return `true` if the results from `low` to `high` are a block of `false` followed by a block of `true` (either block may be empty), and `false` if the results ever go from `true` back to `false`. Check by testing every number.
- **Input:** `canDo` (a function taking a number and returning a boolean), `low`, `high`.
- **Output:** a boolean.
- **Constraints:** `low <= high <= low + 10^5`.
- **Example:**

  ```text
  Input:  isMonotonicYes(x => x >= 5, 1, 10)
  Output: true
  Input:  isMonotonicYes(x => x % 2 === 0, 1, 10)
  Output: false
  ```

- **Explanation:** The first test answers no for 1 to 4 and yes for 5 to 10. The second alternates between no and yes, so it goes from `true` back to `false`.
- **Hints:**
  - **Hint 1:** Walk through the range once, in order.
  - **Hint 2:** Remember whether you have already seen a yes.
  - **Hint 3:** If you see a `false` after a `true` has been seen, return `false`. If the loop ends, return `true`.
- **Starter code:**

  ```js
  function isMonotonicYes(canDo, low, high) {
    // TODO: return true when the results are no...no then yes...yes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Longest Equal Ribbon Cut

- **Difficulty:** Beginner
- **Concepts:** last yes, a count of pieces
- **Problem description:** Ribbons of the given lengths can each be cut into equal whole-number pieces of one chosen length. Return the longest piece length that gives at least `piecesWanted` pieces in total, or `0` when even pieces of length 1 are too few.
- **Input:** `ribbons` (positive whole numbers) and `piecesWanted` (at least 1).
- **Output:** the longest piece length, or `0`.
- **Constraints:** `1 <= ribbons.length <= 10^4`, lengths up to `10^9`.
- **Example:**

  ```text
  Input:  maxPieceLength([9, 7, 5], 5)
  Output: 3
  Input:  maxPieceLength([4], 5)
  Output: 0
  ```

- **Explanation:** Pieces of length 3 give 3 + 2 + 1 = 6 pieces. Length 4 gives 2 + 1 + 1 = 4 pieces, too few. The single ribbon of 4 gives at most 4 pieces of length 1, so 5 pieces are impossible.
- **Hints:**
  - **Hint 1:** Shorter pieces give more pieces, so the test is yes, ..., yes, no, ..., no as the length grows.
  - **Hint 2:** A ribbon of length `r` gives `Math.floor(r / length)` pieces. Treat length 0 as a pretend yes.
  - **Hint 3:** Last-yes loop with `low = 0` and `high` equal to the longest ribbon. Count the pieces in `canDo`.
- **Starter code:**

  ```js
  function maxPieceLength(ribbons, piecesWanted) {
    // TODO: last-yes search over the piece length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Smallest Divisor Under a Threshold

- **Difficulty:** Beginner
- **Concepts:** first yes, a sum of ceilings
- **Problem description:** Divide every number by a chosen divisor and round each result **up**. Return the smallest whole divisor for which the sum of the rounded results is at most `threshold`.
- **Input:** `numbers` (positive whole numbers) and `threshold`.
- **Output:** the smallest divisor.
- **Constraints:** `numbers.length <= threshold`, so a divisor always exists.
- **Example:**

  ```text
  Input:  smallestDivisor([1, 2, 5, 9], 6)
  Output: 5
  Input:  smallestDivisor([44, 22, 33, 11, 1], 5)
  Output: 44
  ```

- **Explanation:** Divisor 5 gives 1 + 1 + 1 + 2 = 5, which is at most 6. Divisor 4 gives 1 + 1 + 2 + 3 = 7, too much.
- **Hints:**
  - **Hint 1:** A bigger divisor makes every result smaller or equal.
  - **Hint 2:** The divisor 1 is the smallest candidate; the largest number is certainly enough.
  - **Hint 3:** First-yes loop over `1..max(numbers)` with `canDo(d)` = "sum of `Math.ceil(n / d)` is at most `threshold`".
- **Starter code:**

  ```js
  function smallestDivisor(numbers, threshold) {
    // TODO: first-yes search over the divisor
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: First Failing Build

- **Difficulty:** Beginner
- **Concepts:** searching with a supplied predicate
- **Problem description:** Builds are numbered `1` to `buildCount`. Once a build breaks, every later build is broken too. You may call `isBroken(build)` but each call is slow, so use as few as possible. Return the number of the first broken build, or `-1` if none is broken.
- **Input:** `buildCount` and `isBroken` (a function from a build number to a boolean).
- **Output:** the first broken build, or `-1`.
- **Constraints:** `1 <= buildCount <= 10^9`.
- **Example:**

  ```text
  Input:  firstFailingBuild(10, build => build >= 4)
  Output: 4
  Input:  firstFailingBuild(10, build => false)
  Output: -1
  ```

- **Explanation:** Builds 1 to 3 pass and build 4 is the first to fail. In the second call nothing fails.
- **Hints:**
  - **Hint 1:** This is Problem 01 again, but the "row" is only reachable by calling a function.
  - **Hint 2:** Let the range be `1..buildCount + 1`, where `buildCount + 1` stands for "no failure".
  - **Hint 3:** First-yes loop calling `isBroken(mid)`. If the loop ends on `buildCount + 1`, return `-1`.
- **Starter code:**

  ```js
  function firstFailingBuild(buildCount, isBroken) {
    // TODO: first-yes search using isBroken
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Square Root Rounded Up

- **Difficulty:** Beginner
- **Concepts:** first yes versus last yes on the same quantity
- **Problem description:** Return the smallest whole number `x` with `x * x >= n`, without `Math.sqrt` or `Math.ceil`. Compare it with the floor root you found earlier: same numbers, but the question is now "smallest that is big enough".
- **Input:** `n`, a whole number.
- **Output:** the rounded-up square root.
- **Constraints:** `0 <= n <= 10^12`.
- **Example:**

  ```text
  Input:  ceilSquareRoot(10)
  Output: 4
  Input:  ceilSquareRoot(16)
  Output: 4
  ```

- **Explanation:** 3 * 3 = 9 is below 10, and 4 * 4 = 16 is enough. For 16 the root 4 is exact.
- **Hints:**
  - **Hint 1:** Bigger `x` makes `x * x >= n` more likely, so the shape is no, ..., yes.
  - **Hint 2:** Smallest feasible means `high = mid` and the lower middle.
  - **Hint 3:** `low = 0`, `high = n` (since `n * n >= n` for whole `n`). If `mid * mid >= n` set `high = mid`, else `low = mid + 1`.
- **Starter code:**

  ```js
  function ceilSquareRoot(n) {
    // TODO: first-yes search for the smallest x with x*x >= n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Scan or Halve the Answers

- **Difficulty:** Beginner
- **Concepts:** counting `canDo` calls
- **Problem description:** The candidates are `low` to `high` and `canDo(x)` is `x >= answer`. A scan tests `low`, `low + 1`, ... until the first yes. The halving search is the first-yes binary search with the lower middle. Return how many times each approach calls `canDo`.
- **Input:** `low`, `high`, `answer` with `low <= answer <= high`.
- **Output:** an object `{ scan, halving }`.
- **Constraints:** `1 <= low <= high <= 10^6`.
- **Example:**

  ```text
  Input:  countChecks(1, 1000, 700)
  Output: { scan: 700, halving: 10 }
  Input:  countChecks(5, 5, 5)
  Output: { scan: 1, halving: 0 }
  ```

- **Explanation:** The scan stops at the 700th test. The halving search narrows 1000 candidates to one in 10 probes, and a single candidate needs no probe.
- **Hints:**
  - **Hint 1:** The scan's count has a formula; the halving count needs a loop.
  - **Hint 2:** The scan tests `answer - low + 1` numbers.
  - **Hint 3:** Run the first-yes loop and add 1 to a counter each time you compute `mid`.
- **Starter code:**

  ```js
  function countChecks(low, high, answer) {
    // TODO: return { scan, halving }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Least Capacity With a Day Plan

- **Difficulty:** Basic
- **Concepts:** search, then rebuild the greedy plan
- **Problem description:** Packages must ship in order within `maxDays` days. Return the least ship capacity and the day-by-day plan that uses it (each day is the list of weights loaded, filled greedily).
- **Input:** `weights` (positive whole numbers) and `maxDays` (`1 <= maxDays <= weights.length`).
- **Output:** an object `{ capacity, plan }`, where `plan` is an array of arrays.
- **Constraints:** `1 <= weights.length <= 10^4`.
- **Example:**

  ```text
  Input:  shipPlan([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5)
  Output: { capacity: 15, plan: [[1, 2, 3, 4, 5], [6, 7], [8], [9], [10]] }
  Input:  shipPlan([4], 1)
  Output: { capacity: 4, plan: [[4]] }
  ```

- **Explanation:** Capacity 15 loads days of 15, 13, 8, 9 and 10. Capacity 14 would need 6 days.
- **Hints:**
  - **Hint 1:** Find the capacity first; the plan is a second, separate pass.
  - **Hint 2:** The slow way is to try `max(weights)`, then one more, and so on until it fits. The fast way is to binary search it.
  - **Hint 3:** Search `[heaviest, total]` for the first capacity with `daysNeeded <= maxDays`, then run the greedy loop again, pushing each finished day into the plan.
- **Starter code:**

  ```js
  function shipPlan(weights, maxDays) {
    // TODO: return { capacity, plan }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Fewest Days for Bouquets

- **Difficulty:** Basic
- **Concepts:** `canDo` over consecutive items, an impossible case
- **Problem description:** Flower `i` blooms on day `bloomDay[i]` and stays bloomed. A bouquet needs `flowersPerBouquet` flowers that are **next to each other** in the row, all bloomed, and each flower is used once. Return the earliest day on which `bouquets` bouquets can be made, or `-1` if the garden has too few flowers.
- **Input:** `bloomDay` (positive whole numbers), `bouquets`, `flowersPerBouquet`.
- **Output:** the earliest day, or `-1`.
- **Constraints:** `1 <= bloomDay.length <= 10^5`, `bouquets` and `flowersPerBouquet` are at least 1.
- **Example:**

  ```text
  Input:  minDaysBouquets([1, 10, 3, 10, 2], 3, 1)
  Output: 3
  Input:  minDaysBouquets([1, 10, 3, 10, 2], 3, 2)
  Output: -1
  ```

- **Explanation:** By day 3 flowers 0, 2 and 4 have bloomed: three single-flower bouquets. Three bouquets of two flowers need 6 flowers, but the row has 5.
- **Hints:**
  - **Hint 1:** If a day works, every later day works as well.
  - **Hint 2:** For one day, walk along the row, counting the current run of bloomed flowers. Each time the run reaches `flowersPerBouquet`, count a bouquet and reset the run. A flower that has not bloomed resets it too.
  - **Hint 3:** Return `-1` first if `bouquets * flowersPerBouquet > bloomDay.length`. Otherwise first-yes over `[smallest bloom day, largest bloom day]`.
- **Starter code:**

  ```js
  function minDaysBouquets(bloomDay, bouquets, flowersPerBouquet) {
    // TODO: first-yes search over the day
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Integer Nth Root

- **Difficulty:** Basic
- **Concepts:** a power loop inside `canDo`
- **Problem description:** Return the largest whole number `x` with `x` multiplied by itself `k` times at most `n`, without `Math.pow`, `**` or `Math.cbrt`. Stop multiplying as soon as the product passes `n`, so the numbers never grow huge.
- **Input:** `n` and `k`.
- **Output:** the whole-number `k`th root, rounded down.
- **Constraints:** `0 <= n <= 10^12`, `1 <= k <= 40`.
- **Example:**

  ```text
  Input:  floorNthRoot(64, 3)
  Output: 4
  Input:  floorNthRoot(1000000, 6)
  Output: 10
  ```

- **Explanation:** 4 * 4 * 4 = 64 fits exactly. 10 multiplied 6 times is 1,000,000. With `k = 1` the root is `n` itself.
- **Hints:**
  - **Hint 1:** Write a helper `fitsUnder(x, k, n)` that multiplies in a loop.
  - **Hint 2:** If the running product exceeds `n`, return `false` at once.
  - **Hint 3:** Last-yes loop with `low = 0`, `high = n`, upper middle, `canDo(x) = fitsUnder(x, k, n)`.
- **Starter code:**

  ```js
  function floorNthRoot(n, k) {
    // TODO: last-yes search with a multiplication helper
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Allocate Pages to Students

- **Difficulty:** Basic
- **Concepts:** minimize the maximum, a guard for impossible input
- **Problem description:** Books with the given page counts sit on a shelf in order. Give each student a block of **neighbouring** books so that every book goes to exactly one student. Minimize the number of pages of the busiest student, and return that number, or `-1` if there are more students than books.
- **Input:** `pages` (positive whole numbers) and `students`.
- **Output:** the smallest possible largest load, or `-1`.
- **Constraints:** `1 <= pages.length <= 10^5`, `students >= 1`.
- **Example:**

  ```text
  Input:  allocatePages([12, 34, 67, 90], 2)
  Output: 113
  Input:  allocatePages([5], 2)
  Output: -1
  ```

- **Explanation:** `[12, 34, 67] | [90]` gives loads 113 and 90, and no split does better (`[12, 34] | [67, 90]` gives 157).
- **Hints:**
  - **Hint 1:** Ask "can the books be split so nobody reads more than `limit` pages?". A larger limit is easier.
  - **Hint 2:** For one limit, fill a student until the next book would exceed it, then use a new student. Compare the students used with `students`.
  - **Hint 3:** Guard first, then first-yes over `[largest book, total pages]`.
- **Starter code:**

  ```js
  function allocatePages(pages, students) {
    // TODO: return the smallest possible largest load, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Magnetic Force Between Balls

- **Difficulty:** Basic
- **Concepts:** maximize the minimum, sorting first
- **Problem description:** Baskets sit at distinct positions (in any order). Place `balls` balls into different baskets so that the **smallest distance between any two balls is as large as possible**, and return that distance.
- **Input:** `positions` (distinct whole numbers) and `balls`.
- **Output:** the largest possible smallest distance.
- **Constraints:** `2 <= balls <= positions.length <= 10^5`.
- **Example:**

  ```text
  Input:  maxMinForce([1, 2, 3, 4, 7], 3)
  Output: 3
  Input:  maxMinForce([5, 4, 3, 2, 1, 1000000000], 2)
  Output: 999999999
  ```

- **Explanation:** Balls in baskets 1, 4 and 7 are 3 apart. Four apart is impossible with three balls. With two balls, the best choice is the two ends.
- **Hints:**
  - **Hint 1:** A larger required distance is harder.
  - **Hint 2:** Sort a copy of the positions. For one distance, put a ball in the first basket and then in each next basket that is at least that far from the previous ball.
  - **Hint 3:** Last-yes over `[1, last - first]`; `canDo(d)` is "at least `balls` balls were placed".
- **Starter code:**

  ```js
  function maxMinForce(positions, balls) {
    // TODO: last-yes search over the distance
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Minimum Time to Complete Trips

- **Difficulty:** Basic
- **Concepts:** counting the work done by time `t`
- **Problem description:** Buses make trips one after another without pause, and `times[i]` is how long bus `i` takes per trip. All buses run at the same time. Return the least time `t` at which the buses together have completed at least `totalTrips` trips.
- **Input:** `times` (positive whole numbers) and `totalTrips`.
- **Output:** the least time.
- **Constraints:** `1 <= times.length <= 10^5`, `1 <= totalTrips <= 10^7`, `times[i] <= 10^7`.
- **Example:**

  ```text
  Input:  minTimeTrips([1, 2, 3], 5)
  Output: 3
  Input:  minTimeTrips([2], 1)
  Output: 2
  ```

- **Explanation:** By time 3 the buses have finished 3, 1 and 1 trips: 5 in total. By time 2 only 2 + 1 + 0 = 3.
- **Hints:**
  - **Hint 1:** More time never means fewer trips.
  - **Hint 2:** Trips done by bus `i` at time `t` is `Math.floor(t / times[i])`.
  - **Hint 3:** The fastest bus alone finishes everything by `min(times) * totalTrips`. First-yes over `[1, that]`.
- **Starter code:**

  ```js
  function minTimeTrips(times, totalTrips) {
    // TODO: first-yes search over the time
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Minimum Limit of Balls in a Bag

- **Difficulty:** Basic
- **Concepts:** counting the operations a limit needs
- **Problem description:** `bags[i]` balls are in bag `i`. One operation splits a bag into two bags with at least one ball each. You may do at most `maxOps` operations. Minimize the size of the **largest** bag afterwards and return it.
- **Input:** `bags` (positive whole numbers) and `maxOps`.
- **Output:** the smallest possible largest bag.
- **Constraints:** `1 <= bags.length <= 10^5`, `1 <= maxOps <= 10^9`, `bags[i] <= 10^9`.
- **Example:**

  ```text
  Input:  minimizePenalty([9], 2)
  Output: 3
  Input:  minimizePenalty([2, 4, 8, 2], 4)
  Output: 2
  ```

- **Explanation:** Splitting 9 into 3, 3, 3 takes 2 operations. In the second example the limit 2 needs 0 + 1 + 3 + 0 = 4 operations; limit 1 needs 12.
- **Hints:**
  - **Hint 1:** A larger limit needs fewer operations.
  - **Hint 2:** A bag of `b` balls with limit `L` needs `Math.ceil(b / L) - 1` splits.
  - **Hint 3:** First-yes over `[1, largest bag]` with `canDo(L)` = "total splits `<= maxOps`".
- **Starter code:**

  ```js
  function minimizePenalty(bags, maxOps) {
    // TODO: first-yes search over the largest-bag limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Smallest Square for Rectangles

- **Difficulty:** Basic
- **Concepts:** a product of two divisions in `canDo`
- **Problem description:** Identical rectangles of `width` by `height` (not rotated) are laid in a grid inside a square with whole-number sides. Return the smallest side length of a square that holds at least `count` rectangles.
- **Input:** `width`, `height`, `count` (all at least 1).
- **Output:** the smallest square side.
- **Constraints:** `width, height <= 10^4`, `count <= 10^9`.
- **Example:**

  ```text
  Input:  smallestSquareSide(2, 3, 10)
  Output: 9
  Input:  smallestSquareSide(1, 1, 1)
  Output: 1
  ```

- **Explanation:** A square of side 9 fits 4 columns and 3 rows, which is 12 rectangles. Side 8 fits 4 columns and 2 rows, which is 8, too few.
- **Hints:**
  - **Hint 1:** A bigger square never holds fewer rectangles.
  - **Hint 2:** A square of side `s` holds `Math.floor(s / width) * Math.floor(s / height)` rectangles.
  - **Hint 3:** `max(width, height) * count` is surely enough. First-yes over `[1, that]`.
- **Starter code:**

  ```js
  function smallestSquareSide(width, height, count) {
    // TODO: first-yes search over the side length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Speed to Arrive on Time

- **Difficulty:** Basic
- **Concepts:** mixed rounding in `canDo`, an impossible answer
- **Problem description:** You ride several trains in order. `distances[i]` is the length of ride `i`, and the speed (a whole number of km per hour) is the same for every ride. Each train leaves only on a whole hour, so the time of every ride **except the last** is rounded up to a whole number of hours; the last ride takes its exact time. Return the smallest whole speed that gets you there within `hour` hours, or `-1` if no speed can.
- **Input:** `distances` (positive whole numbers) and `hour` (a number with at most two decimals).
- **Output:** the smallest speed, or `-1`.
- **Constraints:** `1 <= distances.length <= 10^5`, `distances[i] <= 10^5`; the answer, when it exists, is at most `10^7`. Compare times with a small tolerance such as `1e-9`.
- **Example:**

  ```text
  Input:  minSpeedTrain([1, 3, 2], 2.7)
  Output: 3
  Input:  minSpeedTrain([1, 3, 2], 1.9)
  Output: -1
  ```

- **Explanation:** At speed 3 the rides take 1 + 1 hours (rounded up) plus 2/3 for the last: 2.67, within 2.7. Speed 2 takes 4 hours. With 3 rides the first two always take at least 2 hours, so 1.9 can never work.
- **Hints:**
  - **Hint 1:** A faster train never arrives later.
  - **Hint 2:** Sum `Math.ceil(distance / speed)` for all rides but the last, then add `last / speed`.
  - **Hint 3:** If `hour <= distances.length - 1`, return `-1` at once. Otherwise first-yes over `[1, 10^7]`.
- **Starter code:**

  ```js
  function minSpeedTrain(distances, hour) {
    // TODO: return the smallest whole speed, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Safe Speed Range

- **Difficulty:** Basic
- **Concepts:** one first-yes and one last-yes search together
- **Problem description:** A lorry drives `distance` km. To arrive in at most `maxHours` whole hours, its speed must be high enough: `Math.ceil(distance / speed) <= maxHours`. To stay within the fuel budget, the speed must be low enough: `distance * speed * speed <= fuelBudget`. Return `[slowest, fastest]` whole speeds that satisfy both, or `null` if none do.
- **Input:** `distance`, `maxHours`, `fuelBudget` (positive whole numbers).
- **Output:** `[slowest, fastest]` or `null`.
- **Constraints:** `distance, maxHours <= 10^4`, `fuelBudget <= 10^9`.
- **Example:**

  ```text
  Input:  safeSpeedRange(100, 4, 2000000)
  Output: [25, 141]
  Input:  safeSpeedRange(100, 1, 500000)
  Output: null
  ```

- **Explanation:** Speed 25 makes four hours exactly, and 24 needs five. Speed 141 uses 100 * 141 * 141 = 1,988,100 fuel, and 142 uses 2,016,400. In the second call the speed must be at least 100, but fuel allows at most 70.
- **Hints:**
  - **Hint 1:** The two limits point in opposite directions: one is a first yes, the other a last yes.
  - **Hint 2:** Search for the slowest speed over `[1, distance]`. Search for the fastest over `[0, fuelBudget]`, where 0 counts as a pretend yes.
  - **Hint 3:** Run both loops, then return `null` when `slowest > fastest`.
- **Starter code:**

  ```js
  function safeSpeedRange(distance, maxHours, fuelBudget) {
    // TODO: return [slowest, fastest] or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Maximum Weeks of Work

- **Difficulty:** Intermediate
- **Concepts:** feasibility by counting, a cap per item
- **Problem description:** Project `i` has `milestones[i]` milestones. Every week you finish exactly one milestone from one project, and you may not pick the same project in two consecutive weeks. You stop when you cannot continue. Return the largest number of weeks you can work.
- **Input:** `milestones`, an array of positive whole numbers.
- **Output:** the largest number of weeks.
- **Constraints:** `1 <= milestones.length <= 10^5`, each value `<= 10^9`.
- **Example:**

  ```text
  Input:  maxWeeks([1, 2, 3])
  Output: 6
  Input:  maxWeeks([5, 2, 1])
  Output: 7
  ```

- **Explanation:** In the first call all 6 milestones fit. In the second, project 0 can only be worked in weeks separated by other work. The 3 other milestones allow it 4 weeks (weeks 1, 3, 5 and 7), so the total is 4 + 3 = 7.
- **Hints:**
  - **Hint 1:** If `w` weeks can be worked, `w - 1` weeks can too, so the test is monotonic.
  - **Hint 2:** In `w` weeks with no two neighbours alike, a project can fill at most `Math.ceil(w / 2)` of them.
  - **Hint 3:** `w` is feasible when the sum of `Math.min(milestones[i], Math.ceil(w / 2))` is at least `w`. Last-yes over `[0, total]`.
- **Starter code:**

  ```js
  function maxWeeks(milestones) {
    // TODO: last-yes search over the number of weeks
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Try Every Capacity Versus Halving

- **Difficulty:** Intermediate
- **Concepts:** comparing a scan with the search, counting `canDo` calls
- **Problem description:** For ordered `weights` and `maxDays`, find the least ship capacity two ways and count the feasibility checks each makes. The **scan** tests capacities `max(weights)`, `max(weights) + 1`, ... until one fits. The **search** is the first-yes binary search over `[max(weights), total]`, with the lower middle. Return the capacity and both counts.
- **Input:** `weights` and `maxDays`.
- **Output:** `{ capacity, scanChecks, searchChecks }`.
- **Constraints:** `1 <= weights.length <= 1000`, `1 <= maxDays <= weights.length`.
- **Example:**

  ```text
  Input:  compareCapacitySearches([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5)
  Output: { capacity: 15, scanChecks: 6, searchChecks: 5 }
  Input:  compareCapacitySearches([5], 1)
  Output: { capacity: 5, scanChecks: 1, searchChecks: 0 }
  ```

- **Explanation:** The scan tests 10, 11, 12, 13, 14 and 15: six checks. The search probes 32, 21, 15, 12 and 14. A single package leaves one candidate, so the search never probes.
- **Hints:**
  - **Hint 1:** Write one helper `fits(capacity)` and count how often each approach calls it.
  - **Hint 2:** Count the scan's last successful check too.
  - **Hint 3:** Two loops, each with its own counter that increases at every `fits` call.
- **Starter code:**

  ```js
  function compareCapacitySearches(weights, maxDays) {
    // TODO: return { capacity, scanChecks, searchChecks }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Smallest Heating Radius

- **Difficulty:** Intermediate
- **Concepts:** covering sorted points with a radius
- **Problem description:** Houses and heaters sit on a line. Every heater warms all positions within the same radius `r` of it (distance at most `r`). Return the smallest whole radius that warms every house.
- **Input:** `houses` and `heaters`, arrays of whole positions in any order.
- **Output:** the smallest radius.
- **Constraints:** both arrays have at least one element and at most `10^4` elements.
- **Example:**

  ```text
  Input:  smallestRadius([1, 2, 3, 4], [1, 4])
  Output: 1
  Input:  smallestRadius([1, 5], [2])
  Output: 3
  ```

- **Explanation:** With radius 1, the heater at 1 covers houses 1 and 2, and the heater at 4 covers 3 and 4. In the second call the house at 5 is 3 away from the only heater.
- **Hints:**
  - **Hint 1:** A larger radius never leaves a house cold that was warm.
  - **Hint 2:** Sort both arrays. For one radius, move through the houses with a heater pointer: skip heaters that are too far to the left of the house.
  - **Hint 3:** For each house, the first heater that is not too far left (`heater + r >= house`) must also not be too far right (`heater - r <= house`). Search `[0, farthest distance between any two positions]`.
- **Starter code:**

  ```js
  function smallestRadius(houses, heaters) {
    // TODO: first-yes search over the radius
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Reusable firstTrue Helper

- **Difficulty:** Intermediate
- **Concepts:** a generic search that takes `canDo` as a parameter
- **Problem description:** Write two helpers that every later problem can reuse. `firstTrue(low, high, canDo)` returns the smallest `x` in `[low, high]` with `canDo(x)` true, or `high + 1` if none. `lastTrue(low, high, canDo)` returns the largest `x` in `[low, high]` with `canDo(x)` true, or `low - 1` if none. Return an object with both, ready to use.
- **Input:** `low`, `high` (whole numbers), `canDo` (monotonic: no then yes for `firstTrue`, yes then no for `lastTrue`).
- **Output:** the number described above.
- **Constraints:** `low <= high`.
- **Example:**

  ```text
  Input:  firstTrue(1, 100, x => x * x >= 50)
  Output: 8
  Input:  lastTrue(1, 5, x => false)
  Output: 0
  ```

- **Explanation:** 7 * 7 is 49 and 8 * 8 is 64, so 8 is the first. For `lastTrue` with no yes, the answer is `low - 1`, which is 0.
- **Hints:**
  - **Hint 1:** Include one extra position in the range to represent "none".
  - **Hint 2:** `firstTrue` searches `[low, high + 1]` and never calls `canDo` on `high + 1`. `lastTrue` searches `[low - 1, high]` and never calls `canDo` on `low - 1`.
  - **Hint 3:** Use the lower middle with `high = mid` for the first, the upper middle with `low = mid` for the last.
- **Starter code:**

  ```js
  function firstTrue(low, high, canDo) {
    // TODO: smallest x with canDo(x), or high + 1
  }

  function lastTrue(low, high, canDo) {
    // TODO: largest x with canDo(x), or low - 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Cable Cutting to Whole Centimetres

- **Difficulty:** Intermediate
- **Concepts:** scaling decimals to whole units
- **Problem description:** Cables have lengths in metres with two decimals (for example 8.02). Cut them into pieces of one equal length so that you get at least `piecesWanted` pieces. Return the longest piece length in metres, rounded **down** to whole centimetres, or `0` when not even 1 cm pieces are enough. Avoid decimal search: convert to centimetres, search whole numbers, and convert back.
- **Input:** `cables` (numbers with at most two decimals) and `piecesWanted`.
- **Output:** the length in metres (a multiple of 0.01), or `0`.
- **Constraints:** `1 <= cables.length <= 10^4`, each cable between 0.01 and 100000, `piecesWanted <= 10^6`.
- **Example:**

  ```text
  Input:  longestCablePiece([8.02, 7.43, 4.57, 5.39], 11)
  Output: 2
  Input:  longestCablePiece([1.5], 2)
  Output: 0.75
  ```

- **Explanation:** In centimetres the cables are 802, 743, 457 and 539. Pieces of 200 cm give 4 + 3 + 2 + 2 = 11 pieces. Pieces of 201 cm give 3 + 3 + 2 + 2 = 10.
- **Hints:**
  - **Hint 1:** Multiplying by 100 and rounding with `Math.round` removes the decimals safely.
  - **Hint 2:** This is the ribbon problem (Problem 16) on the centimetre values.
  - **Hint 3:** Last-yes over `[0, longest cable in cm]`, then divide the result by 100.
- **Starter code:**

  ```js
  function longestCablePiece(cables, piecesWanted) {
    // TODO: scale to centimetres, search whole numbers, scale back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints


### Problem 36: Cube Root to a Tolerance

- **Difficulty:** Intermediate
- **Concepts:** decimal search, tolerance, no `+ 1` or `- 1`
- **Problem description:** Return an approximation of the cube root of `x`. Whole-number steps cannot reach decimals, so shrink the range until it is narrower than `tolerance`.
- **Input:** `x` (a number) and `tolerance` (a small positive number).
- **Output:** a number within `tolerance` of the true cube root.
- **Constraints:** `0 <= x <= 10^9`, `10^-9 <= tolerance <= 1`.
- **Example:**

  ```text
  Input:  cubeRootApprox(27, 0.001)
  Output: a number between 2.999 and 3.001
  Input:  cubeRootApprox(0, 0.001)
  Output: a number between -0.001 and 0.001
  ```

- **Explanation:** The true cube roots are 3 and 0. Many answers are accepted, so a test checks `Math.abs(answer - 3) <= 0.001`, never `answer === 3`.
- **Hints:**
  - **Hint 1:** A bigger number has a bigger cube, so the test `mid * mid * mid >= x` is no, then yes.
  - **Hint 2:** The range is `[0, max(1, x)]`. For decimals, move an edge to `mid` itself.
  - **Hint 3:** Loop while `high - low > tolerance`; after the loop the root lies inside `[low, high]`, so return the midpoint of that pair.
- **Starter code:**

  ```js
  function cubeRootApprox(x, tolerance) {
    // TODO: halve a decimal range until it is narrower than tolerance
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Solve a Rising Equation

- **Difficulty:** Intermediate
- **Concepts:** bisection, increasing function, sign test
- **Problem description:** A function `f` always rises as `x` grows. Find an `x` where `f(x)` is zero (this is called bisection). The test for a candidate is `f(mid) >= 0`: while it is no, the root is to the right.
- **Input:** `f` (a function of one number), `low` and `high` with `f(low) <= 0 <= f(high)`, and `tolerance`.
- **Output:** a number within `tolerance` of the root.
- **Constraints:** `f` is increasing on `[low, high]`; `low < high`.
- **Example:**

  ```text
  Input:  findRoot(x => x * x * x + x - 10, 0, 10, 0.000001)
  Output: a number within 0.000001 of 2
  Input:  findRoot(x => x - 3, 0, 10, 0.000001)
  Output: a number within 0.000001 of 3
  ```

- **Explanation:** At 2, the first function gives 8 + 2 - 10 = 0. The second is zero at 3.
- **Hints:**
  - **Hint 1:** If `f(mid)` is below zero, a rising function cannot hit zero to the left of `mid`.
  - **Hint 2:** This is first yes on the test `f(mid) >= 0`, with decimal edges.
  - **Hint 3:** Loop while `high - low > tolerance`: yes gives `high = mid`, no gives `low = mid`; return the midpoint.
- **Starter code:**

  ```js
  function findRoot(f, low, high, tolerance) {
    // TODO: bisect until the range is narrower than tolerance
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Nth Magical Number

- **Difficulty:** Intermediate
- **Concepts:** counting multiples, gcd, lcm, inclusion-exclusion
- **Problem description:** A positive whole number is magical if it is divisible by `a` or by `b`. Return the `n`-th magical number, counting from 1. You cannot list them all when `n` is a billion, so search the answer and count how many magical numbers are at most `x`.
- **Input:** `n`, `a`, `b` (whole numbers).
- **Output:** the n-th magical number.
- **Constraints:** `1 <= n <= 10^9`, `2 <= a, b <= 40000`.
- **Example:**

  ```text
  Input:  nthMagical(4, 2, 3)
  Output: 6
  Input:  nthMagical(1, 2, 3)
  Output: 2
  ```

- **Explanation:** The magical numbers are 2, 3, 4, 6, 8, 9, ... The fourth is 6.
- **Hints:**
  - **Hint 1:** How many numbers up to `x` are divisible by `a`? By `b`?
  - **Hint 2:** Numbers divisible by both are counted twice, and those are the multiples of `lcm(a, b)`.
  - **Hint 3:** `count(x) = floor(x/a) + floor(x/b) - floor(x/lcm)`. Find the first `x` with `count(x) >= n`, searching `[1, n * min(a, b)]`.
- **Starter code:**

  ```js
  function nthMagical(n, a, b) {
    // TODO: first x whose count of magical numbers reaches n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Maximum Value at an Index

- **Difficulty:** Intermediate
- **Concepts:** a budget test with a closed-form sum
- **Problem description:** Build an array of `n` positive whole numbers where neighbours differ by at most 1 and the total is at most `maxSum`. Return the largest value that can sit at position `index`. To test a value `v`, build the cheapest array that has `v` there: it falls by 1 on each side until it reaches 1, then stays at 1.
- **Input:** `n`, `index`, `maxSum`.
- **Output:** the largest possible value at `index`.
- **Constraints:** `1 <= n <= maxSum <= 10^9`, `0 <= index < n`.
- **Example:**

  ```text
  Input:  maxAtIndex(4, 2, 6)
  Output: 2
  Input:  maxAtIndex(6, 1, 10)
  Output: 3
  ```

- **Explanation:** `[1, 2, 2, 1]` sums to 6, and a 3 at position 2 would need at least 7. For the second call, `[2, 3, 2, 1, 1, 1]` sums to 10.
- **Hints:**
  - **Hint 1:** If a value fits the budget, every smaller value fits too.
  - **Hint 2:** Count one side at a time: `count` cells, starting just below the peak.
  - **Hint 3:** If `peak - 1 >= count`, the side is an arithmetic run from `peak - 1` down to `peak - count`. Otherwise it is `1 + 2 + ... + (peak - 1)` plus ones for the leftover cells. Last yes over `[1, maxSum]`.
- **Starter code:**

  ```js
  function maxAtIndex(n, index, maxSum) {
    // TODO: last yes on "the cheapest array with peak v costs <= maxSum"
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Kth Smallest in a Multiplication Table

- **Difficulty:** Intermediate
- **Concepts:** counting values at most `x`, search on values
- **Problem description:** Imagine a table with `m` rows and `n` columns where the cell in row `i`, column `j` holds `i * j` (counting from 1). Return the k-th smallest number in the table, counting repeats. Do not build the table. Search the value and count the cells that hold at most `x`.
- **Input:** `m`, `n`, `k`.
- **Output:** the k-th smallest value.
- **Constraints:** `1 <= m, n <= 3 * 10^4`, `1 <= k <= m * n`.
- **Example:**

  ```text
  Input:  kthInTable(3, 3, 5)
  Output: 3
  Input:  kthInTable(2, 3, 6)
  Output: 6
  ```

- **Explanation:** The 3 by 3 table sorted is 1, 2, 2, 3, 3, 4, 6, 6, 9, and the fifth is 3. The 2 by 3 table sorted is 1, 2, 2, 3, 4, 6.
- **Hints:**
  - **Hint 1:** In row `i`, which columns hold a value of at most `x`?
  - **Hint 2:** Those are `j <= x / i`, but there are only `n` columns.
  - **Hint 3:** `count(x)` is the sum over rows of `min(floor(x / i), n)`. Find the first `x` in `[1, m * n]` with `count(x) >= k`.
- **Starter code:**

  ```js
  function kthInTable(m, n, k) {
    // TODO: first x with at least k cells holding a value <= x
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Minimize Gas Station Gap

- **Difficulty:** Medium
- **Concepts:** decimal search with a counting test
- **Problem description:** Gas stations stand at sorted positions on a road. You may add `extra` new stations anywhere, even at decimal positions. Return the smallest possible value for the largest distance between neighbouring stations. A gap of length `g` needs `ceil(g / d) - 1` new stations to be cut into pieces of at most `d`.
- **Input:** `stations` (sorted positions) and `extra` (how many may be added).
- **Output:** the smallest achievable largest gap, as a decimal.
- **Constraints:** `2 <= stations.length <= 2000`, positions strictly increasing, `0 <= extra <= 10^6`. An answer within `0.00001` is accepted.
- **Example:**

  ```text
  Input:  minGap([0, 10], 1)
  Output: about 5
  Input:  minGap([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 9)
  Output: about 0.5
  ```

- **Explanation:** One new station splits 10 into 5 and 5. Nine stations split each of the nine gaps of 1 in half.
- **Hints:**
  - **Hint 1:** A larger allowed gap needs fewer new stations.
  - **Hint 2:** Search `[0, the largest current gap]`.
  - **Hint 3:** `canDo(d)`: add up `ceil(gap / d) - 1` over all gaps and compare with `extra`. Yes means `high = mid`, no means `low = mid`.
- **Starter code:**

  ```js
  function minGap(stations, extra) {
    // TODO: decimal first-yes on the largest allowed gap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Kth Smallest in a Sorted Matrix

- **Difficulty:** Medium
- **Concepts:** staircase counting in a sorted grid
- **Problem description:** In a square matrix every row and every column is sorted in increasing order. Return the k-th smallest value (counting repeats). Search the **values**, between the top-left and bottom-right cells, and count how many cells are at most the candidate with one walk across the grid.
- **Input:** `matrix` (n by n numbers) and `k`.
- **Output:** the k-th smallest value.
- **Constraints:** `1 <= n <= 300`, `1 <= k <= n * n`.
- **Example:**

  ```text
  Input:  kthInMatrix([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8)
  Output: 13
  Input:  kthInMatrix([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 1)
  Output: 1
  ```

- **Explanation:** In order the values are 1, 5, 9, 10, 11, 12, 13, 13, 15, and the eighth is 13.
- **Hints:**
  - **Hint 1:** The answer is a value that is in the matrix, but the candidates you probe need not be.
  - **Hint 2:** Start at the bottom-left cell. If it is at most the candidate, the whole column above it is too, so move right. Otherwise move up.
  - **Hint 3:** Each walk takes at most `2n` steps. First yes on `count(x) >= k` over `[matrix[0][0], matrix[n-1][n-1]]`.
- **Starter code:**

  ```js
  function kthInMatrix(matrix, k) {
    // TODO: first x with at least k cells <= x, counted by a staircase walk
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Maximum Running Time of Computers

- **Difficulty:** Medium
- **Concepts:** sharing resources, a sum test
- **Problem description:** You have `n` computers and a list of batteries (each lasts a given number of minutes). A battery can be swapped between computers at any moment, but each computer holds one battery at a time. Return the longest time, in whole minutes, that all `n` computers can run together.
- **Input:** `n` and `batteries`.
- **Output:** the maximum whole number of minutes.
- **Constraints:** `1 <= n <= batteries.length <= 10^5`, each battery up to `10^9`.
- **Example:**

  ```text
  Input:  maxRunTime(2, [3, 3, 2])
  Output: 4
  Input:  maxRunTime(2, [1, 1, 1, 1])
  Output: 2
  ```

- **Explanation:** Running for 4 minutes needs 8 computer-minutes, and the batteries hold 3 + 3 + 2 = 8. In the second call the four batteries give 4, which covers 2 computers for 2 minutes.
- **Hints:**
  - **Hint 1:** If time `t` works, so does any shorter time.
  - **Hint 2:** One battery can give at most `t` minutes toward a run of length `t`, because it cannot be in two places.
  - **Hint 3:** `canDo(t)`: the sum of `min(battery, t)` must reach `n * t`. Last yes over `[0, total / n]`.
- **Starter code:**

  ```js
  function maxRunTime(n, batteries) {
    // TODO: last yes on t using the sum of min(battery, t)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Maximum Removable Characters

- **Difficulty:** Medium
- **Concepts:** search on a count, subsequence check
- **Problem description:** You have a string `s`, a shorter string `p`, and a list `removable` of positions in `s`. Removing the first `k` positions of the list erases those characters from `s`. Return the largest `k` such that `p` is still a subsequence of what is left (its letters appear in order, not necessarily next to each other).
- **Input:** `s`, `p`, `removable` (distinct positions in `s`).
- **Output:** the largest valid `k`.
- **Constraints:** `p` is a subsequence of `s` to begin with; `removable.length <= s.length <= 10^5`.
- **Example:**

  ```text
  Input:  maxRemovable("abcacb", "ab", [3, 1, 0])
  Output: 2
  Input:  maxRemovable("abc", "abc", [0])
  Output: 0
  ```

- **Explanation:** Removing positions 3 and 1 leaves `"accb"`, where `a` then `b` still appear in order. Removing position 0 as well leaves `"ccb"`, which has no `a`.
- **Hints:**
  - **Hint 1:** Removing more characters never helps `p` survive.
  - **Hint 2:** Put the first `k` positions in a `Set`, then scan `s` skipping those, matching `p` letter by letter.
  - **Hint 3:** Last yes over `k` in `[0, removable.length]`, using the upper middle.
- **Starter code:**

  ```js
  function maxRemovable(s, p, removable) {
    // TODO: last yes on k, with a subsequence scan as canDo
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Minimize Maximum Pair Difference

- **Difficulty:** Medium
- **Concepts:** sorting plus greedy pairing in `canDo`
- **Problem description:** Choose exactly `p` pairs of numbers from the array, where no number is used twice. The cost is the largest difference inside any chosen pair. Return the smallest possible cost. With `p = 0` the cost is 0.
- **Input:** `nums` and `p`.
- **Output:** the minimum possible largest difference.
- **Constraints:** `0 <= p`, `2 * p <= nums.length <= 10^5`, values up to `10^9`.
- **Example:**

  ```text
  Input:  minMaxPairDiff([10, 1, 2, 7, 1, 3], 2)
  Output: 1
  Input:  minMaxPairDiff([4, 2, 1, 2], 1)
  Output: 0
  ```

- **Explanation:** Sorted, the first array is 1, 1, 2, 3, 7, 10. Pair (1, 1) and (2, 3): both differences are at most 1. The second array has two 2s.
- **Hints:**
  - **Hint 1:** The best partners are neighbours in sorted order.
  - **Hint 2:** For a limit `d`, walk left to right: if the next number is within `d`, make a pair and skip both, otherwise move on by one.
  - **Hint 3:** First yes on `pairs(d) >= p` over `[0, max - min]`. Sort a copy so the input is not changed.
- **Starter code:**

  ```js
  function minMaxPairDiff(nums, p) {
    // TODO: sort, then first yes on the limit d
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Kth Smallest Pair Distance

- **Difficulty:** Medium
- **Concepts:** counting pairs with two pointers
- **Problem description:** The distance of a pair of positions is the absolute difference of their values. Among all pairs `(i, j)` with `i < j`, return the k-th smallest distance (counting repeats). Searching the distance and counting pairs with a distance of at most `d` avoids listing about `n * n / 2` pairs.
- **Input:** `nums` and `k`.
- **Output:** the k-th smallest distance.
- **Constraints:** `2 <= nums.length <= 10^4`, `1 <= k <= n * (n - 1) / 2`.
- **Example:**

  ```text
  Input:  kthPairDistance([1, 6, 1], 3)
  Output: 5
  Input:  kthPairDistance([1, 3, 1], 1)
  Output: 0
  ```

- **Explanation:** For `[1, 6, 1]` the distances are 0, 5 and 5, and the third is 5. In the second array the pair of 1s has distance 0.
- **Hints:**
  - **Hint 1:** Sorting does not change the set of distances.
  - **Hint 2:** For each right end, the valid left ends form one block. The left edge only moves forward.
  - **Hint 3:** `count(d)` adds `right - left` for each right end after moving `left` until the gap is at most `d`. First yes on `count(d) >= k` over `[0, max - min]`.
- **Starter code:**

  ```js
  function kthPairDistance(nums, k) {
    // TODO: sort a copy, then first yes on d using a two-pointer count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Highest Average of a Long Stretch

- **Difficulty:** Medium
- **Concepts:** decimal answer, prefix sums inside `canDo`
- **Problem description:** Return the highest average of any run of consecutive numbers that is at least `k` long. To test a target average `t`, subtract `t` from every number: some run of length at least `k` has an average of at least `t` exactly when some such run of the shifted numbers sums to 0 or more.
- **Input:** `nums` and `k`.
- **Output:** the highest average, as a decimal.
- **Constraints:** `1 <= k <= nums.length <= 10^4`; an answer within `0.00001` is accepted.
- **Example:**

  ```text
  Input:  highestAverage([1, 12, -5, -6, 50, 3], 4)
  Output: about 12.75
  Input:  highestAverage([5], 1)
  Output: about 5
  ```

- **Explanation:** The run `12, -5, -6, 50` has 4 numbers and sums to 51, an average of 12.75. No run of 4 or more does better.
- **Hints:**
  - **Hint 1:** A lower target is always reachable if a higher one is.
  - **Hint 2:** Build prefix sums of `nums[i] - t`. A run from `start` to `end` sums to `prefix[end] - prefix[start]`.
  - **Hint 3:** For each end that is at least `k` in, keep the smallest `prefix[start]` with `start <= end - k`, and check `prefix[end] - smallest >= 0`. Search decimals in `[min, max]`.
- **Starter code:**

  ```js
  function highestAverage(nums, k) {
    // TODO: decimal last yes on the target average
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Recover the Split

- **Difficulty:** Medium
- **Concepts:** search first, then construct the cuts
- **Problem description:** Split an array into exactly `k` non-empty consecutive parts so that the largest part sum is as small as possible, as in Problem 24. This time return the **lengths** of the parts. To make the answer unique, build parts from left to right, each as long as possible while its sum stays within the best limit and enough elements remain to give every later part at least one.
- **Input:** `nums` (positive whole numbers) and `k`.
- **Output:** an array of `k` part lengths.
- **Constraints:** `1 <= k <= nums.length <= 1000`.
- **Example:**

  ```text
  Input:  splitLengths([7, 2, 5, 10, 8], 2)
  Output: [3, 2]
  Input:  splitLengths([5, 1, 1, 1], 3)
  Output: [1, 2, 1]
  ```

- **Explanation:** The best limit for the first array is 18: `[7, 2, 5]` and `[10, 8]`. In the second, the limit is 5, but `[5]` and `[1, 1, 1]` makes only two parts, so we cut early to reach three.
- **Hints:**
  - **Hint 1:** First find the best limit with the Problem 24 search.
  - **Hint 2:** Walk once more, adding numbers to the current part.
  - **Hint 3:** Close the current part before number `i` if the sum would pass the limit, or if the numbers left (`n - i`) equal the parts still to start.
- **Starter code:**

  ```js
  function splitLengths(nums, k) {
    // TODO: find the limit, then walk and record the lengths
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Ship With a Package Count Limit

- **Difficulty:** Medium
- **Concepts:** two limits inside one `canDo`
- **Problem description:** Packages must ship in the given order within `days` days. Each day the ship carries at most `capacity` total weight and at most `maxPackages` packages. Return the smallest capacity that works, or `-1` if the package limit alone makes it impossible.
- **Input:** `weights`, `days`, `maxPackages`.
- **Output:** the least capacity, or `-1`.
- **Constraints:** `1 <= weights.length <= 5 * 10^4`, weights between 1 and 500, `days >= 1`, `maxPackages >= 1`.
- **Example:**

  ```text
  Input:  shipWithLimit([5, 1, 1, 1, 1, 1], 2, 3)
  Output: 7
  Input:  shipWithLimit([1, 1, 1], 1, 2)
  Output: -1
  ```

- **Explanation:** Without the count limit, 5 would do (`[5]`, then five 1s). With at most 3 packages a day the plan is `[5, 1, 1]` and `[1, 1, 1]`, so the first day carries 7. Three packages cannot go in one day with a limit of 2.
- **Hints:**
  - **Hint 1:** First check the impossible case: how many days do `n` packages need at `maxPackages` a day?
  - **Hint 2:** Bounds: the heaviest package up to the total weight.
  - **Hint 3:** In the greedy day count, start a new day when either the weight or the package count would pass its limit.
- **Starter code:**

  ```js
  function shipWithLimit(weights, days, maxPackages) {
    // TODO: guard, then first yes on capacity with two limits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Divide Chocolate

- **Difficulty:** Medium
- **Concepts:** maximize the minimum of contiguous parts
- **Problem description:** A chocolate bar has chunks with given sweetness in a row. You and `k` friends cut it into `k + 1` pieces of consecutive chunks. You keep the piece with the least sweetness. Return the largest sweetness that piece can have.
- **Input:** `sweetness` and `k`.
- **Output:** the best minimum piece sweetness.
- **Constraints:** `0 <= k < sweetness.length <= 10^4`; each chunk is at least 1.
- **Example:**

  ```text
  Input:  divideChocolate([1, 2, 3, 4, 5, 6, 7, 8, 9], 5)
  Output: 6
  Input:  divideChocolate([5, 6, 7, 8, 9, 1, 2, 3, 4], 8)
  Output: 1
  ```

- **Explanation:** Six pieces, each at least 6: `[1,2,3]`, `[4,5]`, `[6]`, `[7]`, `[8]`, `[9]`. In the second call there are 9 chunks and 9 pieces, so every chunk is a piece and the smallest is 1.
- **Hints:**
  - **Hint 1:** A smaller promised minimum is easier to keep.
  - **Hint 2:** For a promise `m`, cut as soon as the running sum reaches `m`, and count the cuts.
  - **Hint 3:** `canDo(m)` is `pieces >= k + 1`. Last yes over `[1, total / (k + 1)]`.
- **Starter code:**

  ```js
  function divideChocolate(sweetness, k) {
    // TODO: last yes on the promised minimum sweetness
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I can state the search space and the meaning of a candidate before writing code.
- [ ] I can write `canDo` as one greedy pass and explain why it is monotonic.
- [ ] I can choose bounds and justify both.
- [ ] I can pick first yes or last yes, and the matching middle, without looking.
- [ ] I can turn "minimize the maximum" and "maximize the minimum" into a test on a limit.
- [ ] I can search decimals with a tolerance or by scaling to whole units.
- [ ] I can state O(n · log R) and name `n` and `R`.

## Solutions and Explanations

### Solution 01: First Yes in a Row

```js
const assert = require('node:assert/strict');

function firstYesIndex(row) {
  let low = 0;
  let high = row.length; // one past the end means "no yes anywhere"
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (row[mid]) {
      high = mid; // mid is a yes: keep it, look for an earlier one
    } else {
      low = mid + 1; // mid is a no: discard it and everything before it
    }
  }
  return low === row.length ? -1 : low;
}

assert.equal(firstYesIndex([false, false, true, true]), 2);
assert.equal(firstYesIndex([false, false]), -1);
assert.equal(firstYesIndex([true]), 0); // additional test
assert.equal(firstYesIndex([]), -1); // edge case: empty row
console.log('Solution 01: all tests passed');
```

**Approach:** The row is already a no-block then a yes-block, so each probe discards half of it. The range includes the index `row.length` so that "no yes at all" is a possible answer, which is then turned into `-1`.

**Dry run (`[false, false, true, true]`):**

| Step | low | high | mid | `row[mid]` | Next |
|---|---|---|---|---|---|
| start | 0 | 4 | | | |
| 1 | 0 | 4 | 2 | true | `high = 2` |
| 2 | 0 | 2 | 1 | false | `low = 2` |
| end | 2 | 2 | | | return 2 |

**Time complexity:** O(log n), where `n` is the row length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty row gives `low = high = 0 = row.length`, so `-1`. A row that starts with `true` returns 0.

**Additional test:** `firstYesIndex([true])` returns `0`.

### Solution 02: Enough Parts in Time

```js
const assert = require('node:assert/strict');

function canMakeParts(partsPerHour, hours, target) {
  const partsMade = partsPerHour * hours;
  return partsMade >= target;
}

assert.equal(canMakeParts(20, 3, 50), true);
assert.equal(canMakeParts(20, 2, 50), false);
assert.equal(canMakeParts(20, 0, 0), true); // additional test: nothing needed
assert.equal(canMakeParts(0, 5, 1), false); // edge case: machine makes nothing
console.log('Solution 02: all tests passed');
```

**Approach:** The comparison already is a boolean, so the function returns it directly. This shape (compute what the candidate achieves, compare with what is required) is what every `canDo` in this topic does.

**Dry run (`canMakeParts(20, 3, 50)`):**

| Step | partsPerHour | hours | partsMade | `>= 50`? |
|---|---|---|---|---|
| inputs | 20 | 3 | not yet | |
| after multiply | 20 | 3 | 60 | true |

**Time complexity:** O(1). One multiplication and one comparison.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A target of 0 is always met. A machine with rate 0 only meets a target of 0.

**Additional test:** `canMakeParts(20, 0, 0)` returns `true`.

### Solution 03: Days a Ship Needs

```js
const assert = require('node:assert/strict');

function daysNeeded(weights, capacity) {
  let days = 1; // the first day always exists
  let load = 0; // weight already on today's ship
  for (const weight of weights) {
    if (load + weight > capacity) {
      days += 1; // this package does not fit, so it opens a new day
      load = 0;
    }
    load += weight;
  }
  return days;
}

assert.equal(daysNeeded([3, 2, 2, 4, 1, 4], 6), 3);
assert.equal(daysNeeded([3, 2, 2, 4, 1, 4], 16), 1);
assert.equal(daysNeeded([3, 2, 2, 4, 1, 4], 4), 5); // additional test
assert.equal(daysNeeded([7], 7), 1); // edge case: one package that exactly fits
console.log('Solution 03: all tests passed');
```

**Approach:** Because packages go in order, nothing is gained by leaving space unused except when the next package truly does not fit. So fill each day as far as possible and open a new day only when forced. This is the greedy test used by later problems.

**Dry run (capacity 6):**

| weight | load before | fits? | days | load after |
|---|---|---|---|---|
| 3 | 0 | yes | 1 | 3 |
| 2 | 3 | yes | 1 | 5 |
| 2 | 5 | no (7 > 6) | 2 | 2 |
| 4 | 2 | yes | 2 | 6 |
| 1 | 6 | no (7 > 6) | 3 | 1 |
| 4 | 1 | yes | 3 | 5 |

**Time complexity:** O(n), where `n` is the number of packages.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A capacity equal to a package fits it exactly (`>` and not `>=`). A capacity below the heaviest package is excluded by the constraints.

**Additional test:** capacity 4 gives 5 days: `3`, `2+2`, `4`, `1`, `4`.

### Solution 04: Shrink on a Verdict

```js
const assert = require('node:assert/strict');

function shrinkRange(low, high, mid, verdict, wantSmallest) {
  if (wantSmallest) {
    // first yes: a yes keeps mid as the right edge, a no discards mid
    return verdict ? [low, mid] : [mid + 1, high];
  }
  // last yes: a yes keeps mid as the left edge, a no discards mid
  return verdict ? [mid, high] : [low, mid - 1];
}

assert.deepEqual(shrinkRange(1, 10, 5, true, true), [1, 5]);
assert.deepEqual(shrinkRange(1, 10, 5, false, false), [1, 4]);
assert.deepEqual(shrinkRange(1, 10, 5, false, true), [6, 10]); // additional test
assert.deepEqual(shrinkRange(3, 3, 3, true, false), [3, 3]); // edge case: one candidate left
console.log('Solution 04: all tests passed');
```

**Approach:** Ask two questions: do we want the first yes or the last yes, and was `mid` a yes? A yes means `mid` could still be the answer, so it stays inside the range. A no means `mid` and everything on the failing side of it can go.

**Dry run (`shrinkRange(1, 10, 5, false, false)`):**

| Step | wantSmallest | verdict | branch taken | result |
|---|---|---|---|---|
| check kind | false | | skip the first-yes branch | |
| check verdict | false | false | `[low, mid - 1]` | `[1, 4]` |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary (the returned array has two items).

**Edge cases:** When `low = mid = high`, a yes keeps the single candidate in either mode.

**Additional test:** `shrinkRange(1, 10, 5, false, true)` returns `[6, 10]`.

### Solution 05: Smallest Hours for the Order

```js
const assert = require('node:assert/strict');

function smallestHours(partsPerHour, target) {
  let low = 0; // candidate: a whole number of hours
  let high = target; // at least one part an hour, so target hours always works
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (mid * partsPerHour >= target) {
      high = mid; // enough parts: keep it, try fewer hours
    } else {
      low = mid + 1; // not enough: discard it and every smaller number
    }
  }
  return low;
}

assert.equal(smallestHours(20, 50), 3);
assert.equal(smallestHours(20, 0), 0);
assert.equal(smallestHours(7, 7), 1); // additional test
assert.equal(smallestHours(1, 1000000000), 1000000000); // edge case: large target, slow machine
console.log('Solution 05: all tests passed');
```

**Approach:** More hours never make fewer parts, so the test is a block of no then a block of yes, and we want the first yes. The range 0 to `target` always holds a yes at its right end.

**Dry run (`smallestHours(20, 50)`):**

| Step | low | high | mid | parts at mid | Next |
|---|---|---|---|---|---|
| 1 | 0 | 50 | 25 | 500 | `high = 25` |
| 2 | 0 | 25 | 12 | 240 | `high = 12` |
| 3 | 0 | 12 | 6 | 120 | `high = 6` |
| 4 | 0 | 6 | 3 | 60 | `high = 3` |
| 5 | 0 | 3 | 1 | 20 | `low = 2` |
| 6 | 2 | 3 | 2 | 40 | `low = 3` |

Then `low = high = 3`.

**Time complexity:** O(log target).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Target 0 leaves `low = high = 0` immediately.

**Additional test:** `smallestHours(7, 7)` returns `1`.

### Solution 06: Floor Cube Root

```js
const assert = require('node:assert/strict');

function floorCubeRoot(n) {
  let low = 0; // 0 cubed is 0, which always fits
  let high = n; // no cube root is larger than n
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2); // upper middle, because low = mid below
    if (mid * mid * mid <= n) {
      low = mid; // fits: keep it, a bigger one might fit too
    } else {
      high = mid - 1; // too big: discard it and everything above
    }
  }
  return low;
}

assert.equal(floorCubeRoot(26), 2);
assert.equal(floorCubeRoot(27), 3);
assert.equal(floorCubeRoot(0), 0);
assert.equal(floorCubeRoot(1), 1);
assert.equal(floorCubeRoot(1000000000000), 10000); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** A larger `x` makes `x * x * x` larger, so "fits under `n`" is a block of yes followed by a block of no. We want the last yes, which needs the upper middle so that `low = mid` always makes progress.

**Dry run (`floorCubeRoot(26)`):**

| Step | low | high | mid | mid cubed | Next |
|---|---|---|---|---|---|
| 1 | 0 | 26 | 13 | 2197 | `high = 12` |
| 2 | 0 | 12 | 6 | 216 | `high = 5` |
| 3 | 0 | 5 | 3 | 27 | `high = 2` |
| 4 | 0 | 2 | 1 | 1 | `low = 1` |
| 5 | 1 | 2 | 2 | 8 | `low = 2` |

Then `low = high = 2`.

**Time complexity:** O(log n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` and `n = 1` return themselves. Cubes of values near 10^12 exceed the exact integer range of JavaScript, but they are far above `n`, so the comparison is still right.

**Additional test:** `floorCubeRoot(1000000000000)` returns `10000`.

### Solution 07: Last Yes in a Row

```js
const assert = require('node:assert/strict');

function lastYesIndex(row) {
  let low = -1; // a pretend yes before the row starts
  let high = row.length - 1;
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2); // upper middle
    if (row[mid]) {
      low = mid; // mid is a yes: keep it, look later
    } else {
      high = mid - 1; // mid is a no: discard it and everything after
    }
  }
  return low;
}

assert.equal(lastYesIndex([true, true, false]), 1);
assert.equal(lastYesIndex([false, false]), -1);
assert.equal(lastYesIndex([true, true, true]), 2); // additional test
assert.equal(lastYesIndex([]), -1); // edge case: empty row
console.log('Solution 07: all tests passed');
```

**Approach:** The pretend yes at `-1` means the range always contains a yes, so the answer needs no special case: if every real entry is a no, the search ends at `-1`. The upper middle is `-1 + ceil(...)`, which is at least 0 whenever `low < high`, so `row[mid]` is always a real entry.

**Dry run (`[true, true, false]`):**

| Step | low | high | mid | `row[mid]` | Next |
|---|---|---|---|---|---|
| start | -1 | 2 | | | |
| 1 | -1 | 2 | 1 | true | `low = 1` |
| 2 | 1 | 2 | 2 | false | `high = 1` |
| end | 1 | 1 | | | return 1 |

**Time complexity:** O(log n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty row gives `low = -1`, `high = -1`, so the loop is skipped and `-1` comes back.

**Additional test:** `lastYesIndex([true, true, true])` returns `2`.

### Solution 08: Trace the Answer Probes

```js
const assert = require('node:assert/strict');

function probesFirstYes(low, high, answer) {
  const probes = [];
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    probes.push(mid); // record the probe before deciding
    if (mid >= answer) {
      high = mid; // yes
    } else {
      low = mid + 1; // no
    }
  }
  return probes;
}

assert.deepEqual(probesFirstYes(1, 10, 7), [5, 8, 7, 6]);
assert.deepEqual(probesFirstYes(4, 4, 4), []);
assert.deepEqual(probesFirstYes(1, 8, 1), [4, 2, 1]); // additional test
assert.deepEqual(probesFirstYes(1, 2, 2), [1]); // edge case: two candidates
console.log('Solution 08: all tests passed');
```

**Approach:** The function is the ordinary first-yes loop with one extra line that remembers each `mid`. The count of probes is about log₂ of the range, because each probe throws away about half.

**Dry run (`probesFirstYes(1, 10, 7)`):**

| Step | low | high | mid | `mid >= 7`? | Next |
|---|---|---|---|---|---|
| 1 | 1 | 10 | 5 | no | `low = 6` |
| 2 | 6 | 10 | 8 | yes | `high = 8` |
| 3 | 6 | 8 | 7 | yes | `high = 7` |
| 4 | 6 | 7 | 6 | no | `low = 7` |
| end | 7 | 7 | | | return `[5, 8, 7, 6]` |

**Time complexity:** O(log R), where `R = high - low + 1`.

**Space complexity:** O(log R) for the recorded probes (auxiliary).

**Edge cases:** A single candidate means no loop and an empty list.

**Additional test:** `probesFirstYes(1, 8, 1)` returns `[4, 2, 1]`.

### Solution 09: Is It a Perfect Square

```js
const assert = require('node:assert/strict');

function isPerfectSquare(n) {
  let low = 0;
  let high = n;
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2);
    if (mid * mid <= n) {
      low = mid; // mid still fits under n
    } else {
      high = mid - 1; // mid is too big
    }
  }
  return low * low === n; // low is the floor root; it is exact only for a square
}

assert.equal(isPerfectSquare(16), true);
assert.equal(isPerfectSquare(14), false);
assert.equal(isPerfectSquare(0), true);
assert.equal(isPerfectSquare(1), true);
assert.equal(isPerfectSquare(999999999999), false); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** "Is a square" flips yes, no, yes as `x` grows, so it cannot be searched. "`x * x <= n`" is monotonic, so we search that and read the result: the floor root, squared, equals `n` exactly when `n` is a perfect square.

**Dry run (`isPerfectSquare(14)`):**

| Step | low | high | mid | `mid * mid` | Next |
|---|---|---|---|---|---|
| 1 | 0 | 14 | 7 | 49 | `high = 6` |
| 2 | 0 | 6 | 3 | 9 | `low = 3` |
| 3 | 3 | 6 | 5 | 25 | `high = 4` |
| 4 | 3 | 4 | 4 | 16 | `high = 3` |
| end | 3 | 3 | | 9 | `9 === 14` is false |

**Time complexity:** O(log n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** 0 and 1 are perfect squares. Large non-squares such as 999999999999 end at a floor root whose square differs from `n`.

**Additional test:** `isPerfectSquare(999999999999)` returns `false`.

### Solution 10: Hours at a Speed

```js
const assert = require('node:assert/strict');

function hoursNeeded(piles, speed) {
  let totalHours = 0;
  for (const pile of piles) {
    totalHours += Math.ceil(pile / speed); // a partly eaten pile still uses the whole hour
  }
  return totalHours;
}

assert.equal(hoursNeeded([3, 6, 7, 11], 4), 8);
assert.equal(hoursNeeded([3, 6, 7, 11], 30), 4);
assert.equal(hoursNeeded([5], 5), 1); // additional test: exact fit
assert.equal(hoursNeeded([1, 1, 1], 1), 3); // edge case: speed 1
console.log('Solution 10: all tests passed');
```

**Approach:** Each pile is independent, and its time is the division rounded **up**, because the monkey cannot use leftover time in an hour on another pile. Rounding down would undercount hours and make slow speeds look good.

**Dry run (speed 4):**

| pile | pile / 4 | `Math.ceil` | totalHours |
|---|---|---|---|
| 3 | 0.75 | 1 | 1 |
| 6 | 1.5 | 2 | 3 |
| 7 | 1.75 | 2 | 5 |
| 11 | 2.75 | 3 | 8 |

**Time complexity:** O(n), where `n` is the number of piles.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A pile exactly equal to the speed takes one hour (`5 / 5 = 1`, and `Math.ceil(1)` is 1).

**Additional test:** `hoursNeeded([5], 5)` returns `1`.

### Solution 11: Slowest Eating Speed

```js
const assert = require('node:assert/strict');

function hoursNeeded(piles, speed) {
  let totalHours = 0;
  for (const pile of piles) {
    totalHours += Math.ceil(pile / speed);
  }
  return totalHours;
}

function minEatingSpeed(piles, hours) {
  let low = 1; // slowest possible speed
  let high = 0;
  for (const pile of piles) {
    high = Math.max(high, pile); // at the biggest pile's size every pile takes one hour
  }
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (hoursNeeded(piles, mid) <= hours) {
      high = mid; // fast enough: keep it, try slower
    } else {
      low = mid + 1; // too slow: discard it and everything slower
    }
  }
  return low;
}

assert.equal(minEatingSpeed([3, 6, 7, 11], 8), 4);
assert.equal(minEatingSpeed([30, 11, 23, 4, 20], 6), 23);
assert.equal(minEatingSpeed([30, 11, 23, 4, 20], 5), 30); // additional test
assert.equal(minEatingSpeed([1000000000], 2), 500000000); // edge case: one huge pile
console.log('Solution 11: all tests passed');
```

**Approach:** A faster speed never needs more hours, so the test is monotonic and we want the first speed that fits in `hours`. The biggest pile is always enough speed, since every pile then takes exactly one hour and `hours >= piles.length`.

**Dry run (`[3, 6, 7, 11]`, 8 hours):**

| Step | low | high | mid | hours at mid | Next |
|---|---|---|---|---|---|
| 1 | 1 | 11 | 6 | 6 | `high = 6` |
| 2 | 1 | 6 | 3 | 10 | `low = 4` |
| 3 | 4 | 6 | 5 | 8 | `high = 5` |
| 4 | 4 | 5 | 4 | 8 | `high = 4` |
| end | 4 | 4 | | | return 4 |

**Time complexity:** O(n · log M), where `n` is the number of piles and `M` the biggest pile.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If `hours` equals the number of piles, only the biggest pile's size works.

**Additional test:** `minEatingSpeed([30, 11, 23, 4, 20], 5)` returns `30`.

### Solution 12: Fix the Stuck Answer Search

```js
const assert = require('node:assert/strict');

function fewestPumps(rate, litres) {
  let low = 1;
  let high = litres; // one litre per pump is the worst case
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2); // lower middle: matches high = mid
    if (mid * rate >= litres) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(fewestPumps(10, 10), 1);
assert.equal(fewestPumps(10, 45), 5);
assert.equal(fewestPumps(1000, 1), 1); // additional test
assert.equal(fewestPumps(1, 1), 1); // edge case: one candidate
console.log('Solution 12: all tests passed');
```

**Approach:** The buggy code used the upper middle with `high = mid`. When `high = low + 1`, the upper middle is `high`; if that is a yes then `high = mid` changes nothing and the loop never ends. The first-yes loop needs the lower middle, which is always smaller than `high` while `low < high`.

**Dry run (`fewestPumps(10, 10)`):**

| Step | low | high | mid | `mid * 10 >= 10`? | Next |
|---|---|---|---|---|---|
| 1 | 1 | 10 | 5 | yes | `high = 5` |
| 2 | 1 | 5 | 3 | yes | `high = 3` |
| 3 | 1 | 3 | 2 | yes | `high = 2` |
| 4 | 1 | 2 | 1 | yes | `high = 1` |

Then `low = high = 1`.

**Time complexity:** O(log litres).

**Space complexity:** O(1) auxiliary.

**Edge cases:** With `low = high` from the start (`litres = 1`) the loop is skipped.

**Additional test:** `fewestPumps(1000, 1)` returns `1`.

### Solution 13: Pick the Bounds

```js
const assert = require('node:assert/strict');

function searchBounds(kind, numbers) {
  let largest = numbers[0];
  let total = 0;
  for (const value of numbers) {
    largest = Math.max(largest, value);
    total += value;
  }
  if (kind === 'ship') {
    return [largest, total]; // must carry the heaviest; one day carries all
  }
  if (kind === 'eating') {
    return [1, largest]; // speed 1 is slowest; the biggest pile finishes each pile in an hour
  }
  if (kind === 'spacing') {
    return [0, numbers[numbers.length - 1] - numbers[0]]; // the span of the sorted positions
  }
  return [0, numbers[0]]; // 'root': the root of n is at most n
}

assert.deepEqual(searchBounds('ship', [3, 2, 2, 4, 1, 4]), [4, 16]);
assert.deepEqual(searchBounds('spacing', [1, 2, 4, 8, 9]), [0, 8]);
assert.deepEqual(searchBounds('eating', [3, 6, 7, 11]), [1, 11]); // additional test
assert.deepEqual(searchBounds('root', [50]), [0, 50]);
console.log('Solution 13: all tests passed');
```

**Approach:** For each question, the lower bound is the smallest candidate that makes sense and the upper bound is a candidate that surely works (or the largest possible). One pass collects the largest value and the total, and each kind picks what it needs.

**Dry run (`searchBounds('ship', [3, 2, 2, 4, 1, 4])`):**

| After value | largest | total |
|---|---|---|
| 3 | 3 | 3 |
| 2 | 3 | 5 |
| 2 | 3 | 7 |
| 4 | 4 | 11 |
| 1 | 4 | 12 |
| 4 | 4 | 16 |

The kind `'ship'` returns `[4, 16]`.

**Time complexity:** O(n), where `n` is `numbers.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single number gives `largest = total`. For `'root'` the list holds just `n`.

**Additional test:** `searchBounds('eating', [3, 6, 7, 11])` returns `[1, 11]`.

### Solution 14: Check a Claimed Capacity

```js
const assert = require('node:assert/strict');

function works(weights, maxDays, capacity) {
  let days = 1;
  let load = 0;
  for (const weight of weights) {
    if (weight > capacity) {
      return false; // a package that cannot fit on any day
    }
    if (load + weight > capacity) {
      days += 1;
      load = 0;
    }
    load += weight;
  }
  return days <= maxDays;
}

function isLeastCapacity(weights, maxDays, claimed) {
  return works(weights, maxDays, claimed) && !works(weights, maxDays, claimed - 1);
}

const tenWeights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
assert.equal(isLeastCapacity(tenWeights, 5, 15), true);
assert.equal(isLeastCapacity(tenWeights, 5, 16), false);
assert.equal(isLeastCapacity(tenWeights, 5, 14), false); // additional test: too small
assert.equal(isLeastCapacity([5], 1, 5), true); // edge case: claimed - 1 cannot hold the package
console.log('Solution 14: all tests passed');
```

**Approach:** Monotonic means the least feasible value is a yes whose left neighbour is a no. Two probes prove it: the claim works, and one less does not. The heaviest-package guard makes capacities that are too small fail cleanly.

**Dry run (`isLeastCapacity(tenWeights, 5, 15)`):**

| Probe | day loads | days | `<= 5`? |
|---|---|---|---|
| `works(15)` | 15, 13, 8, 9, 10 | 5 | true |
| `works(14)` | 10, 11, 7, 8, 9, 10 | 6 | false |

The result is `true && !false`, which is `true`.

**Time complexity:** O(n), two passes over the `n` packages.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For `[5]` with claim 5, `works(4)` is `false` through the guard, so the claim is accepted.

**Additional test:** `isLeastCapacity(tenWeights, 5, 14)` returns `false`, because 14 itself fails.

### Solution 15: Check the Test Is Monotonic

```js
const assert = require('node:assert/strict');

function isMonotonicYes(canDo, low, high) {
  let seenYes = false;
  for (let candidate = low; candidate <= high; candidate += 1) {
    if (canDo(candidate)) {
      seenYes = true;
    } else if (seenYes) {
      return false; // a no after a yes: the test flips back
    }
  }
  return true;
}

assert.equal(isMonotonicYes((x) => x >= 5, 1, 10), true);
assert.equal(isMonotonicYes((x) => x % 2 === 0, 1, 10), false);
assert.equal(isMonotonicYes(() => false, 1, 3), true); // additional test: all no
assert.equal(isMonotonicYes(() => true, 4, 4), true); // edge case: one candidate
console.log('Solution 15: all tests passed');
```

**Approach:** A no-block followed by a yes-block means that once a yes appears, no `false` may follow it. A single pass with a flag detects this. It is a testing tool: it costs one call per candidate, so it is for checking an idea on small ranges, not for the real search.

**Dry run (`x % 2 === 0`, range 1 to 10):**

| candidate | `canDo` | seenYes | action |
|---|---|---|---|
| 1 | false | false | continue |
| 2 | true | true | continue |
| 3 | false | true | return `false` |

**Time complexity:** O(R) calls to `canDo`, where `R` is the number of candidates.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A test that is always `false` or always `true` is monotonic.

**Additional test:** `isMonotonicYes(() => false, 1, 3)` returns `true`.

### Solution 16: Longest Equal Ribbon Cut

```js
const assert = require('node:assert/strict');

function piecesAt(ribbons, length) {
  let pieces = 0;
  for (const ribbon of ribbons) {
    pieces += Math.floor(ribbon / length); // whole pieces from this ribbon
  }
  return pieces;
}

function maxPieceLength(ribbons, piecesWanted) {
  let low = 0; // pretend yes: "no valid length" is reported as 0
  let high = 0;
  for (const ribbon of ribbons) {
    high = Math.max(high, ribbon); // no piece can be longer than the longest ribbon
  }
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2); // always at least 1 here
    if (piecesAt(ribbons, mid) >= piecesWanted) {
      low = mid; // enough pieces: keep it, try longer
    } else {
      high = mid - 1; // too few pieces: discard it and everything longer
    }
  }
  return low;
}

assert.equal(maxPieceLength([9, 7, 5], 5), 3);
assert.equal(maxPieceLength([4], 5), 0);
assert.equal(maxPieceLength([5, 5], 2), 5); // additional test
assert.equal(maxPieceLength([1000000000], 1), 1000000000); // edge case: whole ribbon is one piece
console.log('Solution 16: all tests passed');
```

**Approach:** Longer pieces give fewer pieces, so "at least `piecesWanted` pieces" is a block of yes (short lengths) then a block of no. We want the last yes. Starting `low` at 0 means "no length works" falls out of the loop as the answer 0, and since `low < high` forces `mid >= 1`, we never divide by zero.

**Dry run (`maxPieceLength([9, 7, 5], 5)`):**

| Step | low | high | mid | pieces at mid | Next |
|---|---|---|---|---|---|
| 1 | 0 | 9 | 5 | 1 + 1 + 1 = 3 | `high = 4` |
| 2 | 0 | 4 | 2 | 4 + 3 + 2 = 9 | `low = 2` |
| 3 | 2 | 4 | 3 | 3 + 2 + 1 = 6 | `low = 3` |
| 4 | 3 | 4 | 4 | 2 + 1 + 1 = 4 | `high = 3` |

Then `low = high = 3`.

**Time complexity:** O(n · log M), where `n` is the number of ribbons and `M` the longest.

**Space complexity:** O(1) auxiliary.

**Edge cases:** When even length 1 gives too few pieces, every probe fails and the answer stays at 0.

**Additional test:** `maxPieceLength([5, 5], 2)` returns `5`.

### Solution 17: Smallest Divisor Under a Threshold

```js
const assert = require('node:assert/strict');

function sumOfCeilings(numbers, divisor) {
  let total = 0;
  for (const value of numbers) {
    total += Math.ceil(value / divisor);
  }
  return total;
}

function smallestDivisor(numbers, threshold) {
  let low = 1;
  let high = 1;
  for (const value of numbers) {
    high = Math.max(high, value); // dividing by the largest makes every result 1
  }
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (sumOfCeilings(numbers, mid) <= threshold) {
      high = mid; // small enough sum: keep it, try a smaller divisor
    } else {
      low = mid + 1; // sum too big: discard it and every smaller divisor
    }
  }
  return low;
}

assert.equal(smallestDivisor([1, 2, 5, 9], 6), 5);
assert.equal(smallestDivisor([44, 22, 33, 11, 1], 5), 44);
assert.equal(smallestDivisor([8], 8), 1); // additional test
assert.equal(smallestDivisor([7, 7], 2), 7); // edge case: threshold equals the count
console.log('Solution 17: all tests passed');
```

**Approach:** A bigger divisor shrinks every term, so the sum only goes down as the divisor grows: no, ..., yes. We want the smallest divisor with a sum within the threshold. The largest number always works, because each term is then 1 and the threshold is at least the count.

**Dry run (`[1, 2, 5, 9]`, threshold 6):**

| Step | low | high | mid | sum of ceilings | Next |
|---|---|---|---|---|---|
| 1 | 1 | 9 | 5 | 1+1+1+2 = 5 | `high = 5` |
| 2 | 1 | 5 | 3 | 1+1+2+3 = 7 | `low = 4` |
| 3 | 4 | 5 | 4 | 1+1+2+3 = 7 | `low = 5` |

Then `low = high = 5`.

**Time complexity:** O(n · log M), where `n` is the count of numbers and `M` the largest.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A large threshold lets divisor 1 win.

**Additional test:** `smallestDivisor([8], 8)` returns `1`.

### Solution 18: First Failing Build

```js
const assert = require('node:assert/strict');

function firstFailingBuild(buildCount, isBroken) {
  let low = 1;
  let high = buildCount + 1; // buildCount + 1 stands for "nothing is broken"
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2); // always <= buildCount here
    if (isBroken(mid)) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low === buildCount + 1 ? -1 : low;
}

let calls = 0;
const countedBroken = (build) => {
  calls += 1;
  return build >= 4;
};
assert.equal(firstFailingBuild(10, countedBroken), 4);
assert.ok(calls <= 4, 'few slow calls');
assert.equal(firstFailingBuild(10, () => false), -1);
assert.equal(firstFailingBuild(1, () => true), 1); // additional test: single build, broken
console.log('Solution 18: all tests passed');
```

**Approach:** The array of Problem 01 is replaced by a function call, and the search is identical. The extra position `buildCount + 1` gives "no failure" a place in the range.

**Dry run (`isBroken = build >= 4`, 10 builds):**

| Step | low | high | mid | `isBroken(mid)` | Next |
|---|---|---|---|---|---|
| 1 | 1 | 11 | 6 | true | `high = 6` |
| 2 | 1 | 6 | 3 | false | `low = 4` |
| 3 | 4 | 6 | 5 | true | `high = 5` |
| 4 | 4 | 5 | 4 | true | `high = 4` |

Then `low = high = 4`, and 4 calls were made, not 10.

**Time complexity:** O(log n) calls, where `n` is `buildCount`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If nothing is broken the search ends on `buildCount + 1`, which is reported as `-1`.

**Additional test:** `firstFailingBuild(1, () => true)` returns `1`.

### Solution 19: Square Root Rounded Up

```js
const assert = require('node:assert/strict');

function ceilSquareRoot(n) {
  let low = 0;
  let high = n; // n * n >= n for whole n, so high is a yes
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (mid * mid >= n) {
      high = mid; // big enough: keep it, try smaller
    } else {
      low = mid + 1; // too small: discard it and everything smaller
    }
  }
  return low;
}

assert.equal(ceilSquareRoot(10), 4);
assert.equal(ceilSquareRoot(16), 4);
assert.equal(ceilSquareRoot(0), 0);
assert.equal(ceilSquareRoot(1), 1);
assert.equal(ceilSquareRoot(1000000000000), 1000000); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** The floor root is the **last** `x` with `x * x <= n`. The ceiling root is the **first** `x` with `x * x >= n`. The numbers are the same; the question flips from "largest that fits" to "smallest that is enough", so the template flips from last yes to first yes.

**Dry run (`ceilSquareRoot(10)`):**

| Step | low | high | mid | `mid * mid` | Next |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 25 | `high = 5` |
| 2 | 0 | 5 | 2 | 4 | `low = 3` |
| 3 | 3 | 5 | 4 | 16 | `high = 4` |
| 4 | 3 | 4 | 3 | 9 | `low = 4` |

Then `low = high = 4`.

**Time complexity:** O(log n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` returns 0 and `n = 1` returns 1.

**Additional test:** `ceilSquareRoot(1000000000000)` returns `1000000`.

### Solution 20: Scan or Halve the Answers

```js
const assert = require('node:assert/strict');

function countChecks(low, high, answer) {
  const scan = answer - low + 1; // a scan tests low, low + 1, ... up to the answer
  let halving = 0;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    halving += 1; // one canDo call
    if (mid >= answer) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return { scan, halving };
}

assert.deepEqual(countChecks(1, 1000, 700), { scan: 700, halving: 10 });
assert.deepEqual(countChecks(5, 5, 5), { scan: 1, halving: 0 });
assert.deepEqual(countChecks(1, 10, 7), { scan: 7, halving: 4 }); // additional test
assert.deepEqual(countChecks(1, 1000000, 123456), { scan: 123456, halving: 20 });
console.log('Solution 20: all tests passed');
```

**Approach:** The scan's cost grows in step with the answer. The halving search's cost is roughly log₂ of the range, however large the answer is. For a million candidates that is 20 calls against up to a million.

**Dry run (`countChecks(1, 10, 7)`):**

| Step | low | high | mid | `mid >= 7`? | halving |
|---|---|---|---|---|---|
| 1 | 1 | 10 | 5 | no | 1 |
| 2 | 6 | 10 | 8 | yes | 2 |
| 3 | 6 | 8 | 7 | yes | 3 |
| 4 | 6 | 7 | 6 | no | 4 |

The scan count is `7 - 1 + 1 = 7`.

**Time complexity:** O(log R) for the halving count, where `R` is the number of candidates (the scan count is a formula).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single candidate: the scan makes one call to confirm it, the halving search makes none.

**Additional test:** `countChecks(1, 10, 7)` returns `{ scan: 7, halving: 4 }`.

### Solution 21: Least Capacity With a Day Plan

```js
const assert = require('node:assert/strict');

function buildPlan(weights, capacity) {
  const plan = [[]];
  let load = 0;
  for (const weight of weights) {
    if (load + weight > capacity) {
      plan.push([]); // start a new day
      load = 0;
    }
    plan[plan.length - 1].push(weight);
    load += weight;
  }
  return plan;
}

function shipPlan(weights, maxDays) {
  let capacity = Math.max(...weights);
  while (buildPlan(weights, capacity).length > maxDays) {
    capacity += 1; // try every capacity in turn
  }
  return { capacity, plan: buildPlan(weights, capacity) };
}

const tenWeights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
assert.deepEqual(shipPlan(tenWeights, 5), {
  capacity: 15,
  plan: [[1, 2, 3, 4, 5], [6, 7], [8], [9], [10]],
});
assert.deepEqual(shipPlan([4], 1), { capacity: 4, plan: [[4]] });
assert.equal(shipPlan(tenWeights, 10).capacity, 10); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** Start at the heaviest package and raise the capacity until the greedy plan fits in `maxDays`. This is correct but slow when the answer is far above the start. The plan itself is built by the same greedy rule as the day counter, but it remembers each day's packages.

**Dry run (`[1..10]`, 5 days):**

| Capacity tried | days of the greedy plan | fits in 5? |
|---|---|---|
| 10 | 7 | no |
| 11 | 6 | no |
| 14 | 6 | no |
| 15 | 5 | yes |

**Time complexity:** O(n · (answer - heaviest)), where `n` is the number of packages.

**Space complexity:** O(n) auxiliary for the plan.

**Edge cases:** `maxDays` equal to the number of packages returns the heaviest weight.

**Additional test:** `shipPlan(tenWeights, 10).capacity` is `10`.

#### Improved approach: binary search the capacity

```js
const assert = require('node:assert/strict');

function buildPlan(weights, capacity) {
  const plan = [[]];
  let load = 0;
  for (const weight of weights) {
    if (load + weight > capacity) {
      plan.push([]);
      load = 0;
    }
    plan[plan.length - 1].push(weight);
    load += weight;
  }
  return plan;
}

function shipPlan(weights, maxDays) {
  let low = Math.max(...weights); // the heaviest package must fit
  let high = weights.reduce((total, weight) => total + weight, 0); // one day holds all
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (buildPlan(weights, mid).length <= maxDays) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return { capacity: low, plan: buildPlan(weights, low) };
}

const tenWeights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
assert.deepEqual(shipPlan(tenWeights, 5), {
  capacity: 15,
  plan: [[1, 2, 3, 4, 5], [6, 7], [8], [9], [10]],
});
assert.deepEqual(shipPlan([4], 1), { capacity: 4, plan: [[4]] });
assert.equal(shipPlan(tenWeights, 1).capacity, 55);
console.log('Solution 21 (improved): all tests passed');
```

**Trade-offs:** The search needs only about log₂(total) plan builds instead of one per capacity. Building a whole plan inside the loop wastes a little memory; counting days alone would be leaner, and the plan is needed only once at the end.

### Solution 22: Fewest Days for Bouquets

```js
const assert = require('node:assert/strict');

function bouquetsOnDay(bloomDay, day, flowersPerBouquet) {
  let bouquets = 0;
  let run = 0; // bloomed flowers in a row that are not yet used
  for (const bloom of bloomDay) {
    if (bloom <= day) {
      run += 1;
      if (run === flowersPerBouquet) {
        bouquets += 1;
        run = 0; // the flowers are used up
      }
    } else {
      run = 0; // an unbloomed flower breaks the row
    }
  }
  return bouquets;
}

function minDaysBouquets(bloomDay, bouquets, flowersPerBouquet) {
  if (bouquets * flowersPerBouquet > bloomDay.length) {
    return -1;
  }
  let low = Math.min(...bloomDay);
  let high = Math.max(...bloomDay); // by this day every flower has bloomed
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (bouquetsOnDay(bloomDay, mid, flowersPerBouquet) >= bouquets) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(minDaysBouquets([1, 10, 3, 10, 2], 3, 1), 3);
assert.equal(minDaysBouquets([1, 10, 3, 10, 2], 3, 2), -1);
assert.equal(minDaysBouquets([7, 7, 7, 7, 12, 7, 7], 2, 3), 12); // additional test
assert.equal(minDaysBouquets([5], 1, 1), 5); // edge case: one flower
console.log('Solution 22: all tests passed');
```

**Approach:** On a later day more flowers are bloomed, so the number of possible bouquets never drops: no, ..., yes. The test walks the row once, growing a run of bloomed neighbours and cutting a bouquet whenever the run is long enough. The guard rejects gardens that are too small before any search.

**Dry run (`[1, 10, 3, 10, 2]`, 3 bouquets of 1):**

| Step | low | high | mid | bouquets on day `mid` | Next |
|---|---|---|---|---|---|
| 1 | 1 | 10 | 5 | 3 (flowers 1, 3, 2) | `high = 5` |
| 2 | 1 | 5 | 3 | 3 | `high = 3` |
| 3 | 1 | 3 | 2 | 2 | `low = 3` |

Then `low = high = 3`.

**Time complexity:** O(n · log D), where `n` is the number of flowers and `D` the range of bloom days.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Too few flowers returns `-1`. A bouquet size of 1 reduces to counting bloomed flowers.

**Additional test:** `minDaysBouquets([7, 7, 7, 7, 12, 7, 7], 2, 3)` returns `12`, since the 12 splits the row until it blooms.

### Solution 23: Integer Nth Root

```js
const assert = require('node:assert/strict');

function fitsUnder(base, times, limit) {
  let product = 1;
  for (let count = 0; count < times; count += 1) {
    product *= base;
    if (product > limit) {
      return false; // stop early: the product only grows
    }
  }
  return true;
}

function floorNthRoot(n, k) {
  let low = 0; // 0 multiplied k times is 0, which always fits
  let high = n;
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2);
    if (fitsUnder(mid, k, n)) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

assert.equal(floorNthRoot(64, 3), 4);
assert.equal(floorNthRoot(1000000, 6), 10);
assert.equal(floorNthRoot(5, 1), 5); // additional test
assert.equal(floorNthRoot(0, 7), 0); // edge case: zero
assert.equal(floorNthRoot(1000000000000, 2), 1000000);
console.log('Solution 23: all tests passed');
```

**Approach:** For whole `x >= 1`, multiplying more times only gives a bigger product, and a bigger `x` also gives a bigger product, so "`x` to the `k` fits under `n`" is yes, ..., yes, no, ..., no: last yes. Quitting the multiplication loop once the product passes `n` keeps every number small enough to be exact.

**Dry run (`floorNthRoot(64, 3)`):**

| Step | low | high | mid | mid cubed | Next |
|---|---|---|---|---|---|
| 1 | 0 | 64 | 32 | 32768 | `high = 31` |
| 2 | 0 | 31 | 16 | 4096 | `high = 15` |
| 3 | 0 | 15 | 8 | 512 | `high = 7` |
| 4 | 0 | 7 | 4 | 64 | `low = 4` |
| 5 | 4 | 7 | 6 | 216 | `high = 5` |
| 6 | 4 | 5 | 5 | 125 | `high = 4` |

**Time complexity:** O(k · log n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `n = 0` returns 0 (the loop is skipped). `k = 1` returns `n`, because `x` itself is compared with `n`.

**Additional test:** `floorNthRoot(5, 1)` returns `5`.

### Solution 24: Allocate Pages to Students

```js
const assert = require('node:assert/strict');

function studentsNeeded(pages, limit) {
  let students = 1;
  let load = 0;
  for (const bookPages of pages) {
    if (load + bookPages > limit) {
      students += 1; // the next student takes over from this book
      load = 0;
    }
    load += bookPages;
  }
  return students;
}

function allocatePages(pages, students) {
  if (students > pages.length) {
    return -1; // somebody would get no book
  }
  let low = 0;
  let high = 0;
  for (const bookPages of pages) {
    low = Math.max(low, bookPages); // someone must read the biggest book
    high += bookPages; // one student reads everything
  }
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (studentsNeeded(pages, mid) <= students) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(allocatePages([12, 34, 67, 90], 2), 113);
assert.equal(allocatePages([5], 2), -1);
assert.equal(allocatePages([10, 20, 30, 40], 2), 60); // additional test
assert.equal(allocatePages([7, 7, 7], 3), 7); // edge case: one book each
console.log('Solution 24: all tests passed');
```

**Approach:** "Minimize the largest load" becomes "can nobody exceed `limit`?". A bigger limit needs fewer students, so the test is monotonic. Using fewer students than allowed is fine because splitting further never makes the largest load bigger.

**Dry run (`[10, 20, 30, 40]`, 2 students):**

| Step | low | high | mid | students needed | Next |
|---|---|---|---|---|---|
| 1 | 40 | 100 | 70 | 2 | `high = 70` |
| 2 | 40 | 70 | 55 | 3 | `low = 56` |
| 3 | 56 | 70 | 63 | 2 | `high = 63` |
| 4 | 56 | 63 | 59 | 3 | `low = 60` |
| 5 | 60 | 63 | 61 | 2 | `high = 61` |
| 6 | 60 | 61 | 60 | 2 | `high = 60` |

**Time complexity:** O(n · log S), where `n` is the number of books and `S` the total pages.

**Space complexity:** O(1) auxiliary.

**Edge cases:** More students than books returns `-1`. With as many students as books the answer is the biggest book.

**Additional test:** `allocatePages([10, 20, 30, 40], 2)` returns `60`.

### Solution 25: Magnetic Force Between Balls

```js
const assert = require('node:assert/strict');

function ballsPlaced(sortedPositions, distance) {
  let placed = 1; // the first ball goes into the first basket
  let lastBall = sortedPositions[0];
  for (let index = 1; index < sortedPositions.length; index += 1) {
    if (sortedPositions[index] - lastBall >= distance) {
      placed += 1;
      lastBall = sortedPositions[index];
    }
  }
  return placed;
}

function maxMinForce(positions, balls) {
  const sorted = [...positions].sort((a, b) => a - b); // copy, so the caller's array is untouched
  let low = 1; // distinct positions are at least 1 apart
  let high = sorted[sorted.length - 1] - sorted[0];
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2);
    if (ballsPlaced(sorted, mid) >= balls) {
      low = mid; // this spacing works: try a wider one
    } else {
      high = mid - 1;
    }
  }
  return low;
}

assert.equal(maxMinForce([1, 2, 3, 4, 7], 3), 3);
assert.equal(maxMinForce([5, 4, 3, 2, 1, 1000000000], 2), 999999999);
assert.equal(maxMinForce([10, 20, 30], 3), 10); // additional test
const input = [3, 1, 2];
maxMinForce(input, 2);
assert.deepEqual(input, [3, 1, 2]); // edge case: input not mutated
console.log('Solution 25: all tests passed');
```

**Approach:** The positions must be sorted so that greedy placement means "leftmost first". A wider required distance is harder, so the test is yes, ..., no: last yes with the upper middle. Placing each ball as early as possible leaves the most room for the rest, so if the greedy placement cannot fit `balls`, no placement can.

**Dry run (`[1, 2, 3, 4, 7]`, 3 balls):**

| Step | low | high | mid | balls placed | Next |
|---|---|---|---|---|---|
| 1 | 1 | 6 | 4 | 2 (at 1, 7) | `high = 3` |
| 2 | 1 | 3 | 2 | 3 (at 1, 3, 7) | `low = 2` |
| 3 | 2 | 3 | 3 | 3 (at 1, 4, 7) | `low = 3` |

**Time complexity:** O(n log n + n log S), where `n` is the number of baskets and `S` the span of positions.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** With `balls = positions.length` the answer is the smallest gap between neighbours.

**Additional test:** `maxMinForce([10, 20, 30], 3)` returns `10`.

### Solution 26: Minimum Time to Complete Trips

```js
const assert = require('node:assert/strict');

function tripsBy(times, time) {
  let trips = 0;
  for (const perTrip of times) {
    trips += Math.floor(time / perTrip); // whole trips only
  }
  return trips;
}

function minTimeTrips(times, totalTrips) {
  let fastest = times[0];
  for (const perTrip of times) {
    fastest = Math.min(fastest, perTrip);
  }
  let low = 1;
  let high = fastest * totalTrips; // the fastest bus alone would finish by then
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (tripsBy(times, mid) >= totalTrips) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(minTimeTrips([1, 2, 3], 5), 3);
assert.equal(minTimeTrips([2], 1), 2);
assert.equal(minTimeTrips([5, 10, 10], 9), 25); // additional test
assert.equal(minTimeTrips([10000000], 10000000), 100000000000000); // edge case: largest values
console.log('Solution 26: all tests passed');
```

**Approach:** The number of trips completed by time `t` only grows with `t`, so we want the first `t` with enough trips. Each bus contributes `floor(t / its time)` trips because a half-finished trip does not count.

**Dry run (`[1, 2, 3]`, 5 trips):**

| Step | low | high | mid | trips by `mid` | Next |
|---|---|---|---|---|---|
| 1 | 1 | 5 | 3 | 3 + 1 + 1 = 5 | `high = 3` |
| 2 | 1 | 3 | 2 | 2 + 1 + 0 = 3 | `low = 3` |

Then `low = high = 3`.

**Time complexity:** O(n · log(fastest · totalTrips)), where `n` is the number of buses.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One bus returns `time * trips`. The upper bound can reach 10^14, which is still exact in JavaScript.

**Additional test:** `minTimeTrips([5, 10, 10], 9)` returns `25` (5 + 2 + 2 = 9 trips).

### Solution 27: Minimum Limit of Balls in a Bag

```js
const assert = require('node:assert/strict');

function opsNeeded(bags, limit) {
  let ops = 0;
  for (const balls of bags) {
    ops += Math.ceil(balls / limit) - 1; // a bag of b needs ceil(b / limit) parts, one split fewer
  }
  return ops;
}

function minimizePenalty(bags, maxOps) {
  let low = 1;
  let high = 1;
  for (const balls of bags) {
    high = Math.max(high, balls); // with limit = largest bag, no splits are needed
  }
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (opsNeeded(bags, mid) <= maxOps) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(minimizePenalty([9], 2), 3);
assert.equal(minimizePenalty([2, 4, 8, 2], 4), 2);
assert.equal(minimizePenalty([7, 17], 2), 7); // additional test
assert.equal(minimizePenalty([1], 5), 1); // edge case: a bag of one cannot shrink
console.log('Solution 27: all tests passed');
```

**Approach:** Flip the question: instead of "how do I split best?", ask "how many splits does a limit `L` need?". Cutting a bag of `b` balls into pieces of at most `L` needs `ceil(b / L)` pieces, so `ceil(b / L) - 1` splits. A larger limit needs fewer splits, so we want the first `L` within the budget.

**Dry run (`[2, 4, 8, 2]`, 4 operations):**

| Step | low | high | mid | splits per bag | total | Next |
|---|---|---|---|---|---|---|
| 1 | 1 | 8 | 4 | 0, 0, 1, 0 | 1 | `high = 4` |
| 2 | 1 | 4 | 2 | 0, 1, 3, 0 | 4 | `high = 2` |
| 3 | 1 | 2 | 1 | 1, 3, 7, 1 | 12 | `low = 2` |

**Time complexity:** O(n · log M), where `n` is the number of bags and `M` the largest bag.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A bag with 1 ball needs `ceil(1 / L) - 1 = 0` splits for every `L >= 1`.

**Additional test:** `minimizePenalty([7, 17], 2)` returns `7`: splitting 17 into 7, 7, 3 takes two operations.

### Solution 28: Smallest Square for Rectangles

```js
const assert = require('node:assert/strict');

function fitsCount(width, height, side) {
  return Math.floor(side / width) * Math.floor(side / height);
}

function smallestSquareSide(width, height, count) {
  let low = 1;
  let high = Math.max(width, height) * count; // a single row or column of that length is enough
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (fitsCount(width, height, mid) >= count) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(smallestSquareSide(2, 3, 10), 9);
assert.equal(smallestSquareSide(1, 1, 1), 1);
assert.equal(smallestSquareSide(3, 3, 9), 9); // additional test
assert.equal(smallestSquareSide(10000, 10000, 1000000000), 316230000); // edge case: large values
console.log('Solution 28: all tests passed');
```

**Approach:** In a square of side `s` the columns are `floor(s / width)` and the rows `floor(s / height)`, so the number of rectangles is their product. It never decreases as `s` grows, so we want the first `s` that holds `count`. A total area formula would be wrong, because the floors waste edge space.

**Dry run (`smallestSquareSide(2, 3, 10)`):**

| Step | low | high | mid | columns × rows | Next |
|---|---|---|---|---|---|
| 1 | 1 | 30 | 15 | 7 × 5 = 35 | `high = 15` |
| 2 | 1 | 15 | 8 | 4 × 2 = 8 | `low = 9` |
| 3 | 9 | 15 | 12 | 6 × 4 = 24 | `high = 12` |
| 4 | 9 | 12 | 10 | 5 × 3 = 15 | `high = 10` |
| 5 | 9 | 10 | 9 | 4 × 3 = 12 | `high = 9` |

**Time complexity:** O(log(max(width, height) · count)).

**Space complexity:** O(1) auxiliary.

**Edge cases:** `count = 1` returns `max(width, height)`.

**Additional test:** `smallestSquareSide(3, 3, 9)` returns `9`.

### Solution 29: Speed to Arrive on Time

```js
const assert = require('node:assert/strict');

function rideHours(distances, speed) {
  let hours = 0;
  for (let index = 0; index < distances.length - 1; index += 1) {
    hours += Math.ceil(distances[index] / speed); // trains leave on whole hours
  }
  return hours + distances[distances.length - 1] / speed; // the last ride takes its exact time
}

function minSpeedTrain(distances, hour) {
  if (hour <= distances.length - 1) {
    return -1; // the earlier rides alone need at least one hour each
  }
  let low = 1;
  let high = 10000000;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (rideHours(distances, mid) <= hour + 1e-9) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(minSpeedTrain([1, 3, 2], 2.7), 3);
assert.equal(minSpeedTrain([1, 3, 2], 1.9), -1);
assert.equal(minSpeedTrain([1, 3, 2], 6), 1); // additional test
assert.equal(minSpeedTrain([5], 0.5), 10); // edge case: one ride, exact time
console.log('Solution 29: all tests passed');
```

**Approach:** Higher speed never lengthens a ride or its rounded-up time, so the total is non-increasing in speed: no, ..., yes. The guard handles the impossible case, because without it the search would end on the top of the range even though that speed fails. The `1e-9` absorbs tiny decimal errors such as `0.1 + 0.2`.

**Dry run (`rideHours` for `[1, 3, 2]`, `hour = 2.7`):**

| Speed | rounded-up rides | last ride | total | `<= 2.7`? |
|---|---|---|---|---|
| 1 | 1 + 3 | 2 | 6 | no |
| 2 | 1 + 2 | 1 | 4 | no |
| 3 | 1 + 1 | 0.667 | 2.667 | yes |

The search therefore stops at 3.

**Time complexity:** O(n · log V), where `n` is the number of rides and `V = 10^7` the speed range.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `hour <= n - 1` returns `-1`. One ride has no rounded-up rides, so the speed is `distance / hour` rounded up.

**Additional test:** `minSpeedTrain([1, 3, 2], 6)` returns `1`.

### Solution 30: Safe Speed Range

```js
const assert = require('node:assert/strict');

function safeSpeedRange(distance, maxHours, fuelBudget) {
  // slowest speed that still arrives in time: first yes
  let low = 1;
  let high = distance; // at that speed the trip takes one hour
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (Math.ceil(distance / mid) <= maxHours) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  const slowest = low;

  // fastest speed within the fuel budget: last yes, with 0 as a pretend yes
  low = 0;
  high = fuelBudget; // a speed above the budget would already use too much fuel
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2);
    if (distance * mid * mid <= fuelBudget) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  const fastest = low;

  return slowest <= fastest ? [slowest, fastest] : null;
}

assert.deepEqual(safeSpeedRange(100, 4, 2000000), [25, 141]);
assert.equal(safeSpeedRange(100, 1, 500000), null);
assert.deepEqual(safeSpeedRange(10, 10, 10000), [1, 31]); // additional test
assert.equal(safeSpeedRange(50, 3, 40), null); // edge case: budget below the distance
console.log('Solution 30: all tests passed');
```

**Approach:** Two limits, two directions. Time says "speed must be at least this" (a block of no then yes: first yes). Fuel says "speed must be at most this" (yes then no: last yes). Together they give an interval, which is empty when the lower end passes the upper end.

**Dry run (the slowest-speed search, `distance = 100`, `maxHours = 4`):**

| Step | low | high | mid | `ceil(100 / mid)` | Next |
|---|---|---|---|---|---|
| 1 | 1 | 100 | 50 | 2 | `high = 50` |
| 2 | 1 | 50 | 25 | 4 | `high = 25` |
| 3 | 1 | 25 | 13 | 8 | `low = 14` |
| 4 | 14 | 25 | 19 | 6 | `low = 20` |
| 5 | 20 | 25 | 22 | 5 | `low = 23` |
| 6 | 23 | 25 | 24 | 5 | `low = 25` |

The slowest speed is 25. The second loop gives 141.

**Time complexity:** O(log distance + log fuelBudget).

**Space complexity:** O(1) auxiliary.

**Edge cases:** When the budget is below the distance, even speed 1 costs too much, the fastest speed is 0, and `null` comes back.

**Additional test:** `safeSpeedRange(10, 10, 10000)` returns `[1, 31]`.

### Solution 31: Maximum Weeks of Work

```js
const assert = require('node:assert/strict');

function canWork(milestones, weeks) {
  const cap = Math.ceil(weeks / 2); // no project can take more than every other week
  let available = 0;
  for (const count of milestones) {
    available += Math.min(count, cap);
  }
  return available >= weeks;
}

function maxWeeks(milestones) {
  let low = 0; // zero weeks is always possible
  let high = 0;
  for (const count of milestones) {
    high += count; // you cannot work more weeks than there are milestones
  }
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2);
    if (canWork(milestones, mid)) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

assert.equal(maxWeeks([1, 2, 3]), 6);
assert.equal(maxWeeks([5, 2, 1]), 7);
assert.equal(maxWeeks([1]), 1); // additional test: one milestone
assert.equal(maxWeeks([100, 1]), 3); // edge case: one dominant project
console.log('Solution 31: all tests passed');
```

**Approach:** If `w` weeks are possible, then `w - 1` are (drop the last week), so feasibility is yes, ..., yes, no, ..., no. A week plan of length `w` with no two equal neighbours uses any project at most `ceil(w / 2)` times, so a project contributes at most `min(count, ceil(w / 2))` weeks; `w` weeks are possible when these contributions add up to at least `w`.

**Dry run (`[5, 2, 1]`, total 8):**

| Step | low | high | mid | cap = `ceil(mid / 2)` | available | Next |
|---|---|---|---|---|---|---|
| 1 | 0 | 8 | 4 | 2 | 2 + 2 + 1 = 5 (needs 4) | `low = 4` |
| 2 | 4 | 8 | 6 | 3 | 3 + 2 + 1 = 6 | `low = 6` |
| 3 | 6 | 8 | 7 | 4 | 4 + 2 + 1 = 7 | `low = 7` |
| 4 | 7 | 8 | 8 | 4 | 4 + 2 + 1 = 7 (needs 8) | `high = 7` |

**Time complexity:** O(n · log T), where `n` is the number of projects and `T` the total milestones.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For `[100, 1]` the big project can only be worked in weeks separated by the other project's single milestone: 2 + 1 = 3 weeks.

**Additional test:** `maxWeeks([1])` returns `1`.

### Solution 32: Try Every Capacity Versus Halving

```js
const assert = require('node:assert/strict');

function fits(weights, maxDays, capacity) {
  let days = 1;
  let load = 0;
  for (const weight of weights) {
    if (load + weight > capacity) {
      days += 1;
      load = 0;
    }
    load += weight;
  }
  return days <= maxDays;
}

function compareCapacitySearches(weights, maxDays) {
  let heaviest = 0;
  let total = 0;
  for (const weight of weights) {
    heaviest = Math.max(heaviest, weight);
    total += weight;
  }

  let scanChecks = 1; // the first capacity is always tested
  let capacity = heaviest;
  while (!fits(weights, maxDays, capacity)) {
    capacity += 1; // the first capacity that fits is the least
    scanChecks += 1;
  }

  let searchChecks = 0;
  let low = heaviest;
  let high = total;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    searchChecks += 1;
    if (fits(weights, maxDays, mid)) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  assert.equal(low, capacity); // both approaches must agree
  return { capacity, scanChecks, searchChecks };
}

assert.deepEqual(compareCapacitySearches([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5), {
  capacity: 15,
  scanChecks: 6,
  searchChecks: 5,
});
assert.deepEqual(compareCapacitySearches([5], 1), { capacity: 5, scanChecks: 1, searchChecks: 0 });
const hundred = Array.from({ length: 100 }, (unused, index) => index + 1);
assert.deepEqual(compareCapacitySearches(hundred, 10), { capacity: 540, scanChecks: 441, searchChecks: 12 }); // additional test
console.log('Solution 32: all tests passed');
```

**Approach:** Both loops answer the same question and must agree. The scan pays one check for every capacity from the heaviest package upward, so its cost grows with the answer. The search pays about log₂ of the range. The scan always stops, because the total weight fits in one day.

**Dry run (`[1..10]`, 5 days, search side):**

| Step | low | high | mid | fits? | Next |
|---|---|---|---|---|---|
| 1 | 10 | 55 | 32 | yes | `high = 32` |
| 2 | 10 | 32 | 21 | yes | `high = 21` |
| 3 | 10 | 21 | 15 | yes | `high = 15` |
| 4 | 10 | 15 | 12 | no | `low = 13` |
| 5 | 13 | 15 | 14 | no | `low = 15` |

The scan tested 10, 11, 12, 13, 14 and 15 (six checks).

**Time complexity:** scan O(n · A), search O(n · log T), where `n` is the number of packages, `A` the distance from the heaviest weight to the answer and `T` the total weight.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One package: the scan makes its one confirming check and the search has a single candidate.

**Additional test:** weights 1 to 100 over 10 days: capacity 540, 441 scan checks against 12 search checks.

### Solution 33: Smallest Heating Radius

```js
const assert = require('node:assert/strict');

function warmsAll(sortedHouses, sortedHeaters, radius) {
  let heater = 0;
  for (const house of sortedHouses) {
    while (heater < sortedHeaters.length && sortedHeaters[heater] + radius < house) {
      heater += 1; // this heater's reach ends before the house, and before every later house
    }
    if (heater === sortedHeaters.length || sortedHeaters[heater] - radius > house) {
      return false; // no heater reaches this house
    }
  }
  return true;
}

function smallestRadius(houses, heaters) {
  const sortedHouses = [...houses].sort((a, b) => a - b);
  const sortedHeaters = [...heaters].sort((a, b) => a - b);
  const leftmost = Math.min(sortedHouses[0], sortedHeaters[0]);
  const rightmost = Math.max(sortedHouses[sortedHouses.length - 1], sortedHeaters[sortedHeaters.length - 1]);
  let low = 0;
  let high = rightmost - leftmost; // the full span always covers everything
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (warmsAll(sortedHouses, sortedHeaters, mid)) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(smallestRadius([1, 2, 3, 4], [1, 4]), 1);
assert.equal(smallestRadius([1, 5], [2]), 3);
assert.equal(smallestRadius([1, 2, 3], [2]), 1); // additional test
assert.equal(smallestRadius([5], [5]), 0); // edge case: heater on the house
console.log('Solution 33: all tests passed');
```

**Approach:** A larger radius covers everything a smaller one did, so we want the first radius that warms every house. With both lists sorted, one left-to-right sweep tests a radius: skip heaters whose right edge falls short of the current house (they also fall short of later houses), then check that the first remaining heater's left edge reaches the house. If it does not, every later heater is even further right.

**Dry run (`houses [1, 5]`, `heaters [2]`):**

| Step | low | high | mid | sweep result | Next |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | house 1 ok; house 5: `2 + 2 = 4 < 5`, no heater left | `low = 3` |
| 2 | 3 | 4 | 3 | house 1 ok; house 5: `2 + 3 = 5` reaches | `high = 3` |

**Time complexity:** O(h log h + n log n + (n + h) · log S), where `n` is the number of houses, `h` the heaters and `S` the span.

**Space complexity:** O(n + h) auxiliary for the sorted copies.

**Edge cases:** A heater exactly on every house needs radius 0.

**Additional test:** `smallestRadius([1, 2, 3], [2])` returns `1`.

### Solution 34: Reusable firstTrue Helper

```js
const assert = require('node:assert/strict');

function firstTrue(low, high, canDo) {
  let left = low;
  let right = high + 1; // high + 1 stands for "none"
  while (left < right) {
    const mid = left + Math.floor((right - left) / 2); // always <= high here
    if (canDo(mid)) {
      right = mid;
    } else {
      left = mid + 1;
    }
  }
  return left;
}

function lastTrue(low, high, canDo) {
  let left = low - 1; // low - 1 stands for "none"
  let right = high;
  while (left < right) {
    const mid = left + Math.ceil((right - left) / 2); // always >= low here
    if (canDo(mid)) {
      left = mid;
    } else {
      right = mid - 1;
    }
  }
  return left;
}

assert.equal(firstTrue(1, 100, (x) => x * x >= 50), 8);
assert.equal(lastTrue(1, 100, (x) => x * x <= 50), 7);
assert.equal(lastTrue(1, 5, () => false), 0);
assert.equal(firstTrue(1, 5, () => false), 6); // additional test
assert.equal(firstTrue(3, 3, () => true), 3); // edge case: one candidate
console.log('Solution 34: all tests passed');
```

**Approach:** The two templates are the same loops with `canDo` passed in. The extra position (`high + 1` or `low - 1`) acts as a pretend answer for "no candidate works", the same trick as Problems 01 and 07. Because the loop only probes while `left < right`, `canDo` is never called on the pretend position.

**Dry run (`firstTrue(1, 20, x => x * x >= 50)`):**

| Step | left | right | mid | `mid * mid >= 50`? | Next |
|---|---|---|---|---|---|
| 1 | 1 | 21 | 11 | yes | `right = 11` |
| 2 | 1 | 11 | 6 | no | `left = 7` |
| 3 | 7 | 11 | 9 | yes | `right = 9` |
| 4 | 7 | 9 | 8 | yes | `right = 8` |
| 5 | 7 | 8 | 7 | no | `left = 8` |

**Time complexity:** O(log R) calls to `canDo`, where `R = high - low + 1`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With no yes at all, `firstTrue` returns `high + 1` and `lastTrue` returns `low - 1`.

**Additional test:** `firstTrue(1, 5, () => false)` returns `6`.

### Solution 35: Cable Cutting to Whole Centimetres

```js
const assert = require('node:assert/strict');

function longestCablePiece(cables, piecesWanted) {
  const centimetres = cables.map((metres) => Math.round(metres * 100)); // whole numbers: no decimal trouble
  let low = 0; // pretend yes: "no valid length"
  let high = 0;
  for (const length of centimetres) {
    high = Math.max(high, length);
  }
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2); // at least 1 here
    let pieces = 0;
    for (const length of centimetres) {
      pieces += Math.floor(length / mid);
    }
    if (pieces >= piecesWanted) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  return low / 100; // back to metres
}

assert.equal(longestCablePiece([8.02, 7.43, 4.57, 5.39], 11), 2);
assert.equal(longestCablePiece([1.5], 2), 0.75);
assert.equal(longestCablePiece([0.05], 5), 0.01); // additional test
assert.equal(longestCablePiece([0.01], 2), 0); // edge case: too short for two pieces
console.log('Solution 35: all tests passed');
```

**Approach:** Decimal lengths make a floating-point search awkward, but since only two decimals matter, every length is a whole number of centimetres. `Math.round(metres * 100)` repairs tiny representation errors such as `8.02 * 100 = 802.0000000000001`. The search is then the ribbon search of Problem 16 on whole numbers.

**Dry run (`longestCablePiece([0.05], 5)`, which is 5 cm):**

| Step | low | high | mid | pieces | Next |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 3 | 1 | `high = 2` |
| 2 | 0 | 2 | 1 | 5 | `low = 1` |
| 3 | 1 | 2 | 2 | 2 | `high = 1` |

The answer is `1 / 100 = 0.01` metres.

**Time complexity:** O(n · log L), where `n` is the number of cables and `L` the longest in centimetres.

**Space complexity:** O(n) auxiliary for the centimetre copy.

**Edge cases:** When even 1 cm pieces are too few, the search stays at 0.

**Additional test:** `longestCablePiece([0.05], 5)` returns `0.01`.


### Solution 36: Cube Root to a Tolerance

```js
const assert = require('node:assert/strict');

function cubeRootApprox(x, tolerance) {
  let low = 0;
  let high = Math.max(1, x); // the cube root of x never exceeds max(1, x)
  while (high - low > tolerance) {
    const mid = (low + high) / 2; // decimals: a true middle, no rounding
    if (mid * mid * mid >= x) {
      high = mid; // mid is big enough, so the root is at or below it
    } else {
      low = mid; // no "+ 1": decimals have no next candidate
    }
  }
  return (low + high) / 2;
}

assert.ok(Math.abs(cubeRootApprox(27, 0.001) - 3) <= 0.001);
assert.ok(Math.abs(cubeRootApprox(0, 0.001)) <= 0.001);
assert.ok(Math.abs(cubeRootApprox(0.125, 0.000001) - 0.5) <= 0.000001); // additional test
console.log('Solution 36: all tests passed');
```

**Approach:** The range `[low, high]` always contains the root: `high` is large enough and `low` is too small (or equal to the root). Each step halves its width. Decimals have no "next" number, so edges move to `mid` itself and the loop stops when the width is within `tolerance`. The midpoint of the final range is at most half the width from the root.

**Dry run (`cubeRootApprox(8, 0.5)`):**

| Step | low | high | mid | `mid³ >= 8`? | Next |
|---|---|---|---|---|---|
| 1 | 0 | 8 | 4 | yes | `high = 4` |
| 2 | 0 | 4 | 2 | yes | `high = 2` |
| 3 | 0 | 2 | 1 | no | `low = 1` |
| 4 | 1 | 2 | 1.5 | no | `low = 1.5` |

The width is now 0.5, so the loop stops and the answer is `1.75`, within 0.5 of 2.

**Time complexity:** O(log(x / tolerance)). The width halves each step.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `x = 0` and `x < 1` work because the upper edge starts at `max(1, x)`.

**Additional test:** `cubeRootApprox(0.125, 0.000001)` is within `0.000001` of `0.5` (also asserted above).

### Solution 37: Solve a Rising Equation

```js
const assert = require('node:assert/strict');

function findRoot(f, low, high, tolerance) {
  while (high - low > tolerance) {
    const mid = (low + high) / 2;
    if (f(mid) >= 0) {
      high = mid; // f is already at or above zero here
    } else {
      low = mid; // f is still negative: the root is to the right
    }
  }
  return (low + high) / 2;
}

const near = (a, b) => Math.abs(a - b) <= 0.00001;
assert.ok(near(findRoot((x) => x * x * x + x - 10, 0, 10, 0.000001), 2));
assert.ok(near(findRoot((x) => x - 3, 0, 10, 0.000001), 3));
assert.ok(near(findRoot((x) => x * x - 2, 0, 2, 0.000001), Math.SQRT2)); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** Because `f` only rises, the answers to "is `f(mid) >= 0`?" form a block of no then a block of yes, which is exactly the first-yes shape. The root sits at the boundary. Keeping `f(low) <= 0 <= f(high)` is the invariant: each branch keeps one negative side and one non-negative side.

**Dry run (`f(x) = x - 3`, range `[0, 10]`, tolerance 2):**

| Step | low | high | mid | `f(mid)` | Next |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 2 | `high = 5` |
| 2 | 0 | 5 | 2.5 | -0.5 | `low = 2.5` |
| 3 | 2.5 | 5 | 3.75 | 0.75 | `high = 3.75` |

The width 1.25 is within 2, so the answer is `(2.5 + 3.75) / 2 = 3.125`.

**Time complexity:** O(log((high - low) / tolerance)) calls to `f`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If `f(low)` is exactly 0, the search still converges to a point within `tolerance` of the root.

**Additional test:** the root of `x * x - 2` on `[0, 2]` is close to `Math.SQRT2` (also asserted above).

### Solution 38: Nth Magical Number

```js
const assert = require('node:assert/strict');

function gcd(a, b) {
  while (b !== 0) {
    const rest = a % b;
    a = b;
    b = rest;
  }
  return a;
}

function nthMagical(n, a, b) {
  const lcm = (a / gcd(a, b)) * b;
  let low = 1;
  let high = n * Math.min(a, b); // the n-th multiple of the smaller number is a magical number
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    const count = Math.floor(mid / a) + Math.floor(mid / b) - Math.floor(mid / lcm);
    if (count >= n) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(nthMagical(4, 2, 3), 6);
assert.equal(nthMagical(1, 2, 3), 2);
assert.equal(nthMagical(5, 2, 4), 10); // additional test: b is a multiple of a
assert.equal(nthMagical(1000000000, 2, 3), 1500000000); // edge case: huge n, instant
console.log('Solution 38: all tests passed');
```

**Approach:** Multiples of both `a` and `b` are counted once in each of the first two terms, so we subtract the multiples of `lcm(a, b)` once. `count(x)` never decreases as `x` grows, so the first `x` with `count(x) >= n` is the answer (and it is magical, since the count just went up there).

**Dry run (`nthMagical(4, 2, 3)`, lcm 6, `high = 8`):**

| Step | low | high | mid | count | Next |
|---|---|---|---|---|---|
| 1 | 1 | 8 | 4 | 2 + 1 - 0 = 3 | `low = 5` |
| 2 | 5 | 8 | 6 | 3 + 2 - 1 = 4 | `high = 6` |
| 3 | 5 | 6 | 5 | 2 + 1 - 0 = 3 | `low = 6` |

**Time complexity:** O(log(n · min(a, b))) for the search plus O(log(min(a, b))) for the gcd.

**Space complexity:** O(1) auxiliary.

**Edge cases:** If one number divides the other, the lcm equals the larger one, so nothing is double counted incorrectly.

**Additional test:** `nthMagical(5, 2, 4)` returns `10` (multiples of 2: 2, 4, 6, 8, 10).

### Solution 39: Maximum Value at an Index

```js
const assert = require('node:assert/strict');

// Cheapest total of `cells` cells on one side of a peak value.
function sideSum(peak, cells) {
  if (peak - 1 >= cells) {
    const first = peak - 1;
    const last = peak - cells;
    return (cells * (first + last)) / 2; // an arithmetic run
  }
  const slope = ((peak - 1) * peak) / 2; // peak-1, ..., 2, 1
  return slope + (cells - (peak - 1)); // then ones
}

function maxAtIndex(n, index, maxSum) {
  let low = 1; // the cheapest array (all ones) always fits because n <= maxSum
  let high = maxSum;
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2);
    const cost = mid + sideSum(mid, index) + sideSum(mid, n - 1 - index);
    if (cost <= maxSum) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

assert.equal(maxAtIndex(4, 2, 6), 2);
assert.equal(maxAtIndex(6, 1, 10), 3);
assert.equal(maxAtIndex(1, 0, 5), 5); // additional test: one cell takes the whole budget
assert.equal(maxAtIndex(3, 0, 3), 1); // edge case: budget only allows all ones
console.log('Solution 39: all tests passed');
```

**Approach:** A higher peak costs more, so the feasible values are yes then no and we want the last yes (upper middle). The cheapest array for a peak `v` falls by 1 each step towards 1 and then stays at 1. A closed-form sum for each side gives the cost in O(1), so `canDo` needs no loop.

**Dry run (`maxAtIndex(6, 1, 10)`):**

| Step | low | high | mid | cost | Next |
|---|---|---|---|---|---|
| 1 | 1 | 10 | 6 | 25 | `high = 5` |
| 2 | 1 | 5 | 3 | 10 | `low = 3` |
| 3 | 3 | 5 | 4 | 14 | `high = 3` |

At 3 the cost is `3 + 2 + 5 = 10` (array `[2, 3, 2, 1, 1, 1]`).

**Time complexity:** O(log maxSum). Each cost is O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** When `n == maxSum`, only all ones fit and the answer is 1.

**Additional test:** `maxAtIndex(1, 0, 5)` returns `5`.

### Solution 40: Kth Smallest in a Multiplication Table

```js
const assert = require('node:assert/strict');

function kthInTable(m, n, k) {
  let low = 1;
  let high = m * n; // the largest cell
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    let cellsAtMost = 0;
    for (let row = 1; row <= m; row++) {
      cellsAtMost += Math.min(Math.floor(mid / row), n); // at most n columns
    }
    if (cellsAtMost >= k) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(kthInTable(3, 3, 5), 3);
assert.equal(kthInTable(2, 3, 6), 6);
assert.equal(kthInTable(1, 5, 3), 3); // additional test: a single row
assert.equal(kthInTable(1, 1, 1), 1); // edge case: one cell
console.log('Solution 40: all tests passed');
```

**Approach:** The answer is the smallest `x` such that at least `k` cells hold a value of at most `x`. That count never shrinks as `x` grows, so this is first yes. Row `i` holds `i, 2i, 3i, ...`, so its cells at most `x` number `floor(x / i)`, capped at `n`. The smallest such `x` is always a value in the table, because the count only jumps at table values.

**Dry run (`kthInTable(3, 3, 5)`):**

| Step | low | high | mid | cells at most mid | Next |
|---|---|---|---|---|---|
| 1 | 1 | 9 | 5 | 3 + 2 + 1 = 6 | `high = 5` |
| 2 | 1 | 5 | 3 | 3 + 1 + 1 = 5 | `high = 3` |
| 3 | 1 | 3 | 2 | 2 + 1 + 0 = 3 | `low = 3` |

**Time complexity:** O(m · log(m · n)): one pass over the `m` rows per probe.

**Space complexity:** O(1) auxiliary; the table is never built.

**Edge cases:** A single cell returns 1.

**Additional test:** `kthInTable(1, 5, 3)` returns `3`.

### Solution 41: Minimize Gas Station Gap

```js
const assert = require('node:assert/strict');

function minGap(stations, extra) {
  let low = 0;
  let high = 0; // the largest current gap already works with zero new stations
  for (let i = 1; i < stations.length; i++) {
    high = Math.max(high, stations[i] - stations[i - 1]);
  }
  while (high - low > 0.0000001) {
    const mid = (low + high) / 2;
    let needed = 0;
    for (let i = 1; i < stations.length; i++) {
      needed += Math.ceil((stations[i] - stations[i - 1]) / mid) - 1;
    }
    if (needed <= extra) {
      high = mid; // this largest-gap limit is achievable
    } else {
      low = mid;
    }
  }
  return high;
}

const near = (a, b) => Math.abs(a - b) <= 0.00001;
assert.ok(near(minGap([0, 10], 1), 5));
assert.ok(near(minGap([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 9), 0.5));
assert.ok(near(minGap([3, 8], 0), 5)); // additional test: no new stations
console.log('Solution 41: all tests passed');
```

**Approach:** A larger allowed gap needs fewer new stations, so feasibility is no then yes and we move towards the smallest feasible gap with decimal edges. Cutting a gap `g` into pieces of at most `d` needs `ceil(g / d)` pieces, which is `ceil(g / d) - 1` new stations. We return `high`, the edge that is known to work.

**Dry run (`minGap([0, 10], 1)`):**

| Step | low | high | mid | stations needed | Next |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 1 | `high = 5` |
| 2 | 0 | 5 | 2.5 | 3 | `low = 2.5` |
| 3 | 2.5 | 5 | 3.75 | 2 | `low = 3.75` |
| 4 | 3.75 | 5 | 4.375 | 2 | `low = 4.375` |

`low` keeps creeping up towards 5 while `high` stays at 5.

**Time complexity:** O(n · log(L / ε)), where `n` is the number of stations, `L` the largest gap and `ε` the precision.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With `extra = 0` the answer is the largest existing gap.

**Additional test:** `minGap([3, 8], 0)` is about `5` (also asserted above).

### Solution 42: Kth Smallest in a Sorted Matrix

```js
const assert = require('node:assert/strict');

function kthInMatrix(matrix, k) {
  const n = matrix.length;
  let low = matrix[0][0];
  let high = matrix[n - 1][n - 1];
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    let cellsAtMost = 0;
    let row = n - 1; // start at the bottom-left corner
    let col = 0;
    while (row >= 0 && col < n) {
      if (matrix[row][col] <= mid) {
        cellsAtMost += row + 1; // the whole column above is at most mid too
        col++;
      } else {
        row--;
      }
    }
    if (cellsAtMost >= k) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

const grid = [[1, 5, 9], [10, 11, 13], [12, 13, 15]];
assert.equal(kthInMatrix(grid, 8), 13);
assert.equal(kthInMatrix(grid, 1), 1);
assert.equal(kthInMatrix([[1, 2], [1, 3]], 2), 1); // additional test: repeated values
assert.equal(kthInMatrix([[-5]], 1), -5); // edge case: one cell, negative
console.log('Solution 42: all tests passed');
```

**Approach:** The answer is the first value `x` with at least `k` cells at most `x`. Counting uses the sorted rows and columns: from the bottom-left, a cell at most `mid` means its entire column above qualifies, so we add that column and step right; otherwise we step up. Every step moves one way, so a count costs at most `2n` steps.

**Dry run (`k = 8` on the example grid):**

| Step | low | high | mid | cells at most mid | Next |
|---|---|---|---|---|---|
| 1 | 1 | 15 | 8 | 2 | `low = 9` |
| 2 | 9 | 15 | 12 | 6 | `low = 13` |
| 3 | 13 | 15 | 14 | 8 | `high = 14` |
| 4 | 13 | 14 | 13 | 8 | `high = 13` |

**Time complexity:** O(n · log(max - min)), where the matrix is `n` by `n`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Probes like 8 or 12 are not in the matrix, which is fine; the final answer always is.

**Additional test:** `kthInMatrix([[1, 2], [1, 3]], 2)` returns `1`.

### Solution 43: Maximum Running Time of Computers

```js
const assert = require('node:assert/strict');

function maxRunTime(n, batteries) {
  let total = 0;
  for (const minutes of batteries) {
    total += minutes;
  }
  let low = 0; // zero minutes always works
  let high = Math.floor(total / n); // even perfect sharing cannot beat this
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2);
    let supply = 0;
    for (const minutes of batteries) {
      supply += Math.min(minutes, mid); // one battery gives at most mid minutes
    }
    if (supply >= n * mid) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

assert.equal(maxRunTime(2, [3, 3, 2]), 4);
assert.equal(maxRunTime(2, [1, 1, 1, 1]), 2);
assert.equal(maxRunTime(3, [10, 10, 3, 5]), 8); // additional test: big batteries are capped
assert.equal(maxRunTime(1, [7]), 7); // edge case: one computer
console.log('Solution 43: all tests passed');
```

**Approach:** A run of `t` minutes needs `n * t` battery-minutes. A battery cannot power two machines at once, so it contributes at most `t`. If the capped supply covers `n * t`, swapping batteries can always fill the schedule. A shorter run is never harder, so this is last yes with the upper middle.

**Dry run (`maxRunTime(2, [3, 3, 2])`):**

| Step | low | high | mid | supply | needed `2 * mid` | Next |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | 6 | 4 | `low = 2` |
| 2 | 2 | 4 | 3 | 8 | 6 | `low = 3` |
| 3 | 3 | 4 | 4 | 8 | 8 | `low = 4` |

**Time complexity:** O(b · log(S / n)), where `b` is the number of batteries and `S` their total.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With one computer the answer is the total of all batteries.

**Additional test:** `maxRunTime(3, [10, 10, 3, 5])` returns `8`.

### Solution 44: Maximum Removable Characters

```js
const assert = require('node:assert/strict');

function maxRemovable(s, p, removable) {
  function stillSubsequence(k) {
    const removed = new Set();
    for (let i = 0; i < k; i++) {
      removed.add(removable[i]);
    }
    let matched = 0;
    for (let i = 0; i < s.length && matched < p.length; i++) {
      if (!removed.has(i) && s[i] === p[matched]) {
        matched++;
      }
    }
    return matched === p.length;
  }

  let low = 0; // removing nothing works because p starts as a subsequence
  let high = removable.length;
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2);
    if (stillSubsequence(mid)) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

assert.equal(maxRemovable('abcacb', 'ab', [3, 1, 0]), 2);
assert.equal(maxRemovable('abc', 'abc', [0]), 0);
assert.equal(maxRemovable('abcbddddd', 'abcd', [3, 2, 1, 4, 5, 6]), 1); // additional test
assert.equal(maxRemovable('abc', 'a', [1, 2]), 2); // edge case: remove everything not needed
console.log('Solution 44: all tests passed');
```

**Approach:** The search space is the count `k` itself. Removing more characters can only break the subsequence, never repair it, so it is yes then no. `canDo(k)` collects the first `k` positions in a `Set` and scans `s` once, matching `p` letter by letter while skipping removed positions.

**Dry run (`maxRemovable('abcacb', 'ab', [3, 1, 0])`):**

| Step | low | high | mid | letters left | `p` still inside? | Next |
|---|---|---|---|---|---|---|
| 1 | 0 | 3 | 2 | `accb` | yes | `low = 2` |
| 2 | 2 | 3 | 3 | `ccb` | no | `high = 2` |

**Time complexity:** O((|s| + r) · log r), where `r` is the length of `removable`.

**Space complexity:** O(r) auxiliary for the set.

**Edge cases:** If `p` equals `s`, nothing can go and the answer is 0.

**Additional test:** `maxRemovable('abcbddddd', 'abcd', [3, 2, 1, 4, 5, 6])` returns `1`.

### Solution 45: Minimize Maximum Pair Difference

```js
const assert = require('node:assert/strict');

function minMaxPairDiff(nums, p) {
  if (p === 0) {
    return 0;
  }
  const sorted = [...nums].sort((a, b) => a - b); // copy: the input stays unchanged
  let low = 0;
  let high = sorted[sorted.length - 1] - sorted[0];
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    let pairs = 0;
    let i = 0;
    while (i + 1 < sorted.length) {
      if (sorted[i + 1] - sorted[i] <= mid) {
        pairs++;
        i += 2; // both numbers are used up
      } else {
        i++;
      }
    }
    if (pairs >= p) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(minMaxPairDiff([10, 1, 2, 7, 1, 3], 2), 1);
assert.equal(minMaxPairDiff([4, 2, 1, 2], 1), 0);
assert.equal(minMaxPairDiff([1, 9], 1), 8); // additional test
assert.equal(minMaxPairDiff([1, 5], 0), 0); // edge case: no pairs needed
console.log('Solution 45: all tests passed');
```

**Approach:** For a limit `d`, taking pairs greedily from the left of the sorted list gives the most pairs: if two neighbours fit, pairing them never blocks a better plan. Allowing a bigger `d` can only create more pairs, so this is first yes on `pairs >= p`.

**Dry run (sorted `[1, 1, 2, 3, 7, 10]`, `p = 2`):**

| Step | low | high | mid | pairs found | Next |
|---|---|---|---|---|---|
| 1 | 0 | 9 | 4 | 3 | `high = 4` |
| 2 | 0 | 4 | 2 | 2 | `high = 2` |
| 3 | 0 | 2 | 1 | 2 | `high = 1` |
| 4 | 0 | 1 | 0 | 1 | `low = 1` |

**Time complexity:** O(n log n + n log D), where `n` is the length and `D` the spread of the values.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** `p = 0` returns 0 before any work.

**Additional test:** `minMaxPairDiff([1, 9], 1)` returns `8`.

### Solution 46: Kth Smallest Pair Distance

```js
const assert = require('node:assert/strict');

function kthPairDistance(nums, k) {
  const sorted = [...nums].sort((a, b) => a - b);
  let low = 0;
  let high = sorted[sorted.length - 1] - sorted[0];
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    let pairs = 0;
    let left = 0;
    for (let right = 0; right < sorted.length; right++) {
      while (sorted[right] - sorted[left] > mid) {
        left++; // left only ever moves forward
      }
      pairs += right - left; // partners left..right-1 are all close enough
    }
    if (pairs >= k) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(kthPairDistance([1, 6, 1], 3), 5);
assert.equal(kthPairDistance([1, 3, 1], 1), 0);
assert.equal(kthPairDistance([1, 3, 1], 2), 2); // additional test
assert.equal(kthPairDistance([62, 100, 4], 2), 58); // edge case: all distances differ
console.log('Solution 46: all tests passed');
```

**Approach:** The number of pairs with a distance of at most `d` never shrinks as `d` grows, so the k-th smallest distance is the first `d` with count at least `k`. Sorting lets a two-pointer sweep count the pairs: for each `right`, every position from `left` up to `right - 1` is close enough.

**Dry run (sorted `[1, 1, 6]`, `k = 3`):**

| Step | low | high | mid | pairs at most mid | Next |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | 1 | `low = 3` |
| 2 | 3 | 5 | 4 | 1 | `low = 5` |

**Time complexity:** O(n log n + n log D), with `D` the largest spread.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Equal values give distance 0, found when the range starts at 0.

**Additional test:** `kthPairDistance([1, 3, 1], 2)` returns `2`.

### Solution 47: Highest Average of a Long Stretch

```js
const assert = require('node:assert/strict');

function highestAverage(nums, k) {
  let low = nums[0];
  let high = nums[0];
  for (const value of nums) {
    low = Math.min(low, value);
    high = Math.max(high, value);
  }

  function reachesTarget(target) {
    const prefix = [0]; // prefix[i] = sum of the first i shifted numbers
    for (let i = 0; i < nums.length; i++) {
      prefix.push(prefix[i] + nums[i] - target);
    }
    let smallestStart = Infinity;
    for (let end = k; end <= nums.length; end++) {
      smallestStart = Math.min(smallestStart, prefix[end - k]); // starts that keep length >= k
      if (prefix[end] - smallestStart >= 0) {
        return true;
      }
    }
    return false;
  }

  while (high - low > 0.0000001) {
    const mid = (low + high) / 2;
    if (reachesTarget(mid)) {
      low = mid; // a run averages at least mid, so try higher
    } else {
      high = mid;
    }
  }
  return low;
}

const near = (a, b) => Math.abs(a - b) <= 0.00001;
assert.ok(near(highestAverage([1, 12, -5, -6, 50, 3], 4), 12.75));
assert.ok(near(highestAverage([5], 1), 5));
assert.ok(near(highestAverage([-3, -1], 1), -1)); // additional test: negatives
console.log('Solution 47: all tests passed');
```

**Approach:** If some long enough run averages at least `t`, it also averages at least any smaller target, so feasibility is yes then no and we want the last yes. Subtracting `t` from every number turns "average at least `t`" into "sum at least 0". With prefix sums, a run from `start` to `end` sums to `prefix[end] - prefix[start]`, so for each `end` we compare against the smallest allowed `prefix[start]`.

**Dry run (`[1, 12, -5, -6, 50, 3]`, `k = 4`, first probes):**

| Step | low | high | mid | long run reaches mid? | Next |
|---|---|---|---|---|---|
| 1 | -6 | 50 | 22 | no | `high = 22` |
| 2 | -6 | 22 | 8 | yes | `low = 8` |
| 3 | 8 | 22 | 15 | no | `high = 15` |
| 4 | 8 | 15 | 11.5 | yes | `low = 11.5` |
| 5 | 11.5 | 15 | 13.25 | no | `high = 13.25` |

The range keeps closing around 12.75.

**Time complexity:** O(n · log(range / ε)), where `n` is the length and `ε` the precision.

**Space complexity:** O(n) auxiliary for the prefix array.

**Edge cases:** With `k = nums.length` only the whole array counts.

**Additional test:** `highestAverage([-3, -1], 1)` is about `-1`.

### Solution 48: Recover the Split

```js
const assert = require('node:assert/strict');

function partsNeeded(nums, limit) {
  let parts = 1;
  let sum = 0;
  for (const value of nums) {
    if (sum + value > limit) {
      parts++;
      sum = value;
    } else {
      sum += value;
    }
  }
  return parts;
}

function splitLengths(nums, k) {
  const n = nums.length;
  let low = 0;
  let high = 0;
  for (const value of nums) {
    low = Math.max(low, value);
    high += value;
  }
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (partsNeeded(nums, mid) <= k) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  const limit = low; // best largest sum

  const lengths = [];
  let sum = 0;
  let length = 0;
  for (let i = 0; i < n; i++) {
    const laterParts = k - lengths.length - 1; // parts still to start after this one
    const mustCut = n - i <= laterParts; // not enough numbers left otherwise
    if (length > 0 && (sum + nums[i] > limit || mustCut)) {
      lengths.push(length);
      sum = 0;
      length = 0;
    }
    sum += nums[i];
    length++;
  }
  lengths.push(length);
  return lengths;
}

assert.deepEqual(splitLengths([7, 2, 5, 10, 8], 2), [3, 2]);
assert.deepEqual(splitLengths([5, 1, 1, 1], 3), [1, 2, 1]);
assert.deepEqual(splitLengths([1, 2, 3, 4], 3), [2, 1, 1]); // additional test
assert.deepEqual(splitLengths([4], 1), [1]); // edge case: one part
console.log('Solution 48: all tests passed');
```

**Approach:** The first half is the Problem 24 search, which gives the best limit. The second half rebuilds the parts with the rule from the problem. A part grows until the next number would pass the limit, or until the remaining numbers are only just enough to give every later part one number.

**Dry run (`[5, 1, 1, 1]`, `k = 3`; the search finds limit 5):**

| `i` | number | cut before it? | part sum after | lengths so far |
|---|---|---|---|---|
| 0 | 5 | no (nothing to close) | 5 | `[]` |
| 1 | 1 | yes, `5 + 1 > 5` | 1 | `[1]` |
| 2 | 1 | no | 2 | `[1]` |
| 3 | 1 | yes, forced (1 number left, 1 part to start) | 1 | `[1, 2]` |

The last open part has length 1, so the result is `[1, 2, 1]`.

**Time complexity:** O(n log S), where `S` is the total of all numbers; the rebuild is O(n).

**Space complexity:** O(k) auxiliary for the result.

**Edge cases:** When `k` equals `n`, every part has length 1.

**Additional test:** `splitLengths([1, 2, 3, 4], 3)` returns `[2, 1, 1]`.

### Solution 49: Ship With a Package Count Limit

```js
const assert = require('node:assert/strict');

function shipWithLimit(weights, days, maxPackages) {
  if (Math.ceil(weights.length / maxPackages) > days) {
    return -1; // even unlimited capacity cannot beat the package limit
  }
  let low = 0;
  let high = 0;
  for (const weight of weights) {
    low = Math.max(low, weight);
    high += weight;
  }
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    let daysUsed = 1;
    let load = 0;
    let count = 0;
    for (const weight of weights) {
      if (load + weight > mid || count + 1 > maxPackages) {
        daysUsed++; // a new day starts when either limit would break
        load = 0;
        count = 0;
      }
      load += weight;
      count++;
    }
    if (daysUsed <= days) {
      high = mid;
    } else {
      low = mid + 1;
    }
  }
  return low;
}

assert.equal(shipWithLimit([5, 1, 1, 1, 1, 1], 2, 3), 7);
assert.equal(shipWithLimit([1, 1, 1], 1, 2), -1);
assert.equal(shipWithLimit([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5, 2), 19); // additional test
assert.equal(shipWithLimit([4], 1, 1), 4); // edge case: one package
console.log('Solution 49: all tests passed');
```

**Approach:** This is the ship search of Problem 21 with one more rule in the day count. Once capacity is large enough, the package limit alone decides the days, so the guard at the top checks that case first. Otherwise a larger capacity never needs more days, so this is first yes.

**Dry run (`[5, 1, 1, 1, 1, 1]`, 2 days, at most 3 packages):**

| Step | low | high | mid | days used | Next |
|---|---|---|---|---|---|
| 1 | 5 | 10 | 7 | 2 | `high = 7` |
| 2 | 5 | 7 | 6 | 3 | `low = 7` |

At capacity 6 the count limit forces `[5, 1]`, `[1, 1, 1]` and `[1]`, which is 3 days.

**Time complexity:** O(n log S), where `n` is the number of packages and `S` their total weight.

**Space complexity:** O(1) auxiliary.

**Edge cases:** `-1` when `ceil(n / maxPackages) > days`.

**Additional test:** `shipWithLimit([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5, 2)` returns `19`, since the pairs `(9, 10)` weigh 19.

### Solution 50: Divide Chocolate

```js
const assert = require('node:assert/strict');

function divideChocolate(sweetness, k) {
  let total = 0;
  for (const chunk of sweetness) {
    total += chunk;
  }
  let low = 1; // every chunk is at least 1, so a promise of 1 always works
  let high = Math.floor(total / (k + 1)); // k + 1 equal shares cannot beat this
  while (low < high) {
    const mid = low + Math.ceil((high - low) / 2);
    let pieces = 0;
    let running = 0;
    for (const chunk of sweetness) {
      running += chunk;
      if (running >= mid) {
        pieces++; // cut as soon as the piece is sweet enough
        running = 0;
      }
    }
    if (pieces >= k + 1) {
      low = mid;
    } else {
      high = mid - 1;
    }
  }
  return low;
}

assert.equal(divideChocolate([1, 2, 3, 4, 5, 6, 7, 8, 9], 5), 6);
assert.equal(divideChocolate([5, 6, 7, 8, 9, 1, 2, 3, 4], 8), 1);
assert.equal(divideChocolate([1, 2, 2, 1, 2, 2, 1, 2, 2], 2), 5); // additional test
assert.equal(divideChocolate([7], 0), 7); // edge case: keep the whole bar
console.log('Solution 50: all tests passed');
```

**Approach:** Maximize the minimum: a smaller promise is easier to keep, so feasibility is yes then no and we want the last yes. For a promise `m`, cutting as soon as a piece reaches `m` makes the most pieces possible. Leftover chunks at the end join the last piece, which only makes it sweeter. We need at least `k + 1` pieces.

**Dry run (`[1..9]`, `k = 5`, so 6 pieces):**

| Step | low | high | mid | pieces | Next |
|---|---|---|---|---|---|
| 1 | 1 | 7 | 4 | 7 | `low = 4` |
| 2 | 4 | 7 | 6 | 6 | `low = 6` |
| 3 | 6 | 7 | 7 | 5 | `high = 6` |

**Time complexity:** O(n log S), where `n` is the number of chunks and `S` the total sweetness.

**Space complexity:** O(1) auxiliary.

**Edge cases:** With `k = 0` there is one piece and the answer is the whole bar.

**Additional test:** `divideChocolate([1, 2, 2, 1, 2, 2, 1, 2, 2], 2)` returns `5`.

