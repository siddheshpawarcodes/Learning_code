# Greedy Algorithms: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Divide and Conquer](../08-divide-and-conquer/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- State a greedy rule in one sentence and say why it is safe, using an exchange argument.
- Build counterexamples that show a tempting rule is wrong, and compare a greedy answer with a brute force.
- Solve activity selection and its relatives: choose talks, cancel the fewest, shoot balloons, cover a time span.
- Solve reach problems (jump game, fewest jumps) and the gas station circuit with a running summary.
- Order work with the right sort key: shortest job first, earliest deadline, highest profit, best ratio.
- Merge items cheapest-first (Huffman style) and cut a string into pieces with a last-seen table.

## The concept in brief

A **greedy algorithm** builds its answer one decision at a time. At each step it takes the option that looks best by a fixed rule, and it never goes back. It is correct only when the rule is **safe**: after taking the greedy choice, some best answer still exists.

| Shape | Idea | Typical tasks |
|---|---|---|
| Sort, then scan | sort a copy by the right key, take what fits | talks, deadlines, ratios |
| One pass, running summary | keep `furthest`, `tank` or a balance | jump game, gas station |
| Merge the lightest two | repeat until one item is left | sticks, Huffman |
| Last-seen table, then cut | cut as soon as the piece is complete | partition labels |
| Check against brute force | try every option on small inputs | counterexamples, stress tests |

## Syntax and important rules

There is no new syntax: loops, `sort` with a comparator, a few variables, and sometimes a `Map` or object.

1. **Copy before sorting:** `[...items].sort(...)`, so the caller's array is unchanged.
2. **Comparators return numbers** such as `a[1] - b[1]`, never booleans.
3. **Decide touching:** two talks `[1, 3]` and `[3, 5]` may share the moment 3 unless the problem says otherwise (`>=` or `>`).
4. **Never undo a choice.** Problems 33, 44 and 46 replace a tentative choice with a better one; each solution says why that is safe.
5. **Say why the rule is safe** in one sentence before coding, or find a counterexample.
6. **Costs:** state `n`; a sort costs O(n log n) time and O(n) space for the copy.
7. From Problem 21 on, most solutions show the idea and one tested program; Problems 42, 43, 49 and 50 compare greedy against brute force.

## Worked examples

### Worked Example 1: Most Tasks Before Closing Time

**Restate.** Given `durations` (minutes per task) and `minutesLeft`, return the most tasks that can be finished one after another.

**By hand.** `[30, 10, 20, 50]` with 65 minutes: the cheapest three take `10 + 20 + 30 = 60`; adding 50 would make 110. Answer 3.

**Why shortest first is safe.** Any best answer that skips a short task for a longer one can swap them: the total time does not grow, so the count stays.

```text
sort a copy ascending; used = 0; count = 0
for each duration: if used + duration > minutesLeft stop; else used += duration; count += 1
```

```js
function mostTasks(durations, minutesLeft) {
  const shortestFirst = [...durations].sort((a, b) => a - b);
  let used = 0;
  let count = 0;
  for (let index = 0; index < shortestFirst.length; index += 1) {
    if (used + shortestFirst[index] > minutesLeft) {
      break;
    }
    used += shortestFirst[index];
    count += 1;
  }
  return count;
}

console.log(mostTasks([30, 10, 20, 50], 65));
console.log(mostTasks([40], 30));
console.log(mostTasks([], 30));
```

```output
3
0
0
```

Time O(n log n), extra space O(n) for the copy.

### Worked Example 2: Fewest Refills on a Trail

**Restate.** A trail is `trailLength` km long. A bottle lets a hiker walk `reach` km. `stops` (sorted) are the km marks with water. Return the fewest refills, or `-1` if the hiker gets stuck.

**By hand.** Stops `[3, 6, 8, 11, 13]`, reach 5, trail 15: walk to 3, then to 8 (the furthest stop within 3 + 5), then to 13. Three refills.

**Rule.** Always walk to the **furthest** stop you can still reach. Stopping earlier can only leave you with less distance.

```text
current = 0; refills = 0
while current + reach < trailLength:
    furthestStop = the last stop with position <= current + reach (at least current)
    if furthestStop == current: return -1
    current = furthestStop; refills += 1
return refills
```

```js
function fewestRefills(stops, reach, trailLength) {
  let current = 0;
  let refills = 0;
  let next = 0;
  while (current + reach < trailLength) {
    let furthestStop = current;
    while (next < stops.length && stops[next] <= current + reach) {
      furthestStop = stops[next];
      next += 1;
    }
    if (furthestStop === current) {
      return -1;
    }
    current = furthestStop;
    refills += 1;
  }
  return refills;
}

console.log(fewestRefills([3, 6, 8, 11, 13], 5, 15));
console.log(fewestRefills([3, 9], 5, 12));
console.log(fewestRefills([4], 20, 15));
```

```output
3
-1
0
```

`next` only moves forward, so the time is O(n) for `n` stops; extra space O(1).

## How to use this file

1. Read the problem, then write the greedy rule in a comment before any code.
2. Try to break your rule with a tiny counterexample. If it survives, code it.
3. Use hints in order. Hint 3 is an idea, never finished code.
4. Run your code against the examples, then open the solution and compare the reasoning.
5. Pacing: 01 to 10 after the lesson; 11 to 20 after re-reading section G; 21 to 30 with counterexamples first; 31 to 40 with an exchange argument; 41 to 50 as interview practice.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 01 | Pick the Best k Prizes | Beginner | take the k largest values |
| 02 | Nearest Stop First | Beginner | trace a greedy loop by hand |
| 03 | Lemonade Stand Change | Beginner | hand back change with the biggest bill |
| 04 | Collect Every Rise | Beginner | add every positive step |
| 05 | Split Into Balanced Pieces | Beginner | cut as soon as a balance is reached |
| 06 | Plant Flowers in Gaps | Beginner | plant at the first safe spot |
| 07 | Talks Sorted by End Time | Beginner | activity selection scan |
| 08 | Greedy Triangle Walk | Beginner | first counterexample: local choice loses |
| 09 | Tank Never Negative | Beginner | gas simulation from one start |
| 10 | Furthest Reach So Far | Beginner | running maximum of reach |
| 11 | First Square You Cannot Reach | Beginner | jump game with a running reach |
| 12 | Fix the Jump Check | Beginner | fix a bug: reach overwritten instead of maximised |
| 13 | Enough Gas in Total | Beginner | total versus start |
| 14 | Shortest Job First Waiting | Beginner | order that minimises total waiting |
| 15 | Three Rules for Talks | Beginner | compare three sort keys on the same input |
| 16 | Biggest Number After One Digit Change | Beginner | change the leftmost improvable digit |
| 17 | Largest Odd Prefix | Beginner | trim from the right |
| 18 | Raise to Strictly Increasing | Beginner | smallest repair at each step |
| 19 | Free Third Item | Beginner | sort descending, skip every third |
| 20 | Best Total After k Negations | Beginner | flip the most negative first |
| 21 | Which Talks Get a Slot | Basic | return the chosen talks |
| 22 | Fewest Talks to Cancel | Basic | complement of activity selection |
| 23 | Arrows for Balloons | Basic | shoot at the earliest end |
| 24 | Fewest Jumps to the End | Basic | jump game in levels |
| 25 | Where to Start the Circuit | Basic | gas station |
| 26 | Partition Labels | Basic | last-seen table and cuts |
| 27 | Fractional Fill | Basic | sort by value per weight |
| 28 | Split the Team Between Offices | Basic | sort by cost difference |
| 29 | Connect Sticks Cheapest | Basic | merge the two lightest |
| 30 | Smallest Maximum Lateness | Basic | earliest deadline first |
| 31 | Best Single Swap | Intermediate | swap with the last occurrence of a bigger digit |
| 32 | Maximum Chunks to Sort | Intermediate | running maximum equals index |
| 33 | Remove k Digits | Intermediate | stack of increasing digits |
| 34 | Fair Rewards | Intermediate | two passes of local rules |
| 35 | Job Sequencing With Deadlines | Intermediate | highest profit into the latest free slot |
| 36 | Huffman Encoded Length | Intermediate | merge frequencies of letters |
| 37 | Valid Brackets With Wildcards | Intermediate | range of possible balances |
| 38 | Rebuild the Queue | Intermediate | sort, then insert by position |
| 39 | Longest Wiggle | Intermediate | count direction changes |
| 40 | Increasing Triplet Exists | Intermediate | two smallest-so-far variables |
| 41 | Cover the Time Span | Medium | furthest end among the usable clips |
| 42 | Weighted Talks: Greedy Fails | Medium | counterexample for activity selection |
| 43 | Ratio Greedy Fails for Packing | Medium | counterexample against brute force |
| 44 | Most Courses Before Deadlines | Medium | replace the longest choice |
| 45 | Unique Frequencies by Deletion | Medium | lower duplicates as little as possible |
| 46 | Smallest Distinct Subsequence | Medium | last-seen table and a stack |
| 47 | Largest Non-Decreasing Number | Medium | lower a digit and fill with nines |
| 48 | Hands of Consecutive Cards | Medium | always start from the smallest card |
| 49 | Check the Exchange by Brute Force | Medium | verify a rule against all orders |
| 50 | Stress Test a Greedy Rule | Medium | find the first counterexample |

## Problems

### Problem 01: Pick the Best k Prizes

- **Difficulty:** Beginner
- **Concepts:** greedy choice, sorting a copy, summing
- **Problem description:** A game lets you choose `k` prizes from a table, and each prize has a point value. Write `bestKTotal(values, k)` that returns the largest total you can get. If there are fewer than `k` prizes, take them all.
- **Input:** `values`, an array of numbers that are 0 or more; `k`, a whole number that is 0 or more.
- **Output:** The largest possible total.
- **Constraints:** `0 <= values.length <= 1000`. Do not change the caller's array.
- **Example:**

  ```text
  Input:  bestKTotal([4, 9, 1, 7], 2)
  Output: 16
  Input:  bestKTotal([5, 3], 5)
  Output: 8
  ```

- **Explanation:** The two largest values are 9 and 7, and `9 + 7 = 16`. With only two prizes and `k = 5`, both are taken.
- **Hints:**
  - **Hint 1:** Which prize would you grab first if you could only take one?
  - **Hint 2:** Sort a copy so the best prizes come first, then add up the first `k` of them.
  - **Hint 3:** Copy and sort in descending order; loop `index` from 0 while `index < k` and `index < length`, adding `sorted[index]`.
- **Starter code:**

  ```js
  function bestKTotal(values, k) {
    // TODO: return the largest total of k values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Nearest Stop First

- **Difficulty:** Beginner
- **Concepts:** greedy loop, tracing, tie-breaking
- **Problem description:** A courier stands at position `start` on a straight road. Stops are at the given `positions`. The courier always walks to the nearest stop not yet visited; if two stops are equally near, the one with the smaller position wins. Write `nearestStopRoute(positions, start)` that returns the stops in the order they are visited.
- **Input:** `positions`, an array of different whole numbers; `start`, a whole number.
- **Output:** An array with the same stops in visiting order.
- **Constraints:** `0 <= positions.length <= 200`.
- **Example:**

  ```text
  Input:  nearestStopRoute([2, 9, 4, 12], 5)
  Output: [4, 2, 9, 12]
  Input:  nearestStopRoute([1, 5], 3)
  Output: [1, 5]
  ```

- **Explanation:** From 5 the nearest stop is 4 (distance 1). From 4 it is 2 (distance 2), then 9 (distance 7), then 12. In the second example 1 and 5 are both 2 away from 3, and 1 is smaller.
- **Hints:**
  - **Hint 1:** After each visit, the courier's current position changes.
  - **Hint 2:** Keep a list of "visited" flags and scan all stops each time for the best unvisited one.
  - **Hint 3:** Repeat `n` times: best = none; for each unvisited stop compare `Math.abs(stop - current)`, with ties going to the smaller stop; mark it, push it, set `current`.
- **Starter code:**

  ```js
  function nearestStopRoute(positions, start) {
    // TODO: return the stops in the order the courier visits them
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Lemonade Stand Change

- **Difficulty:** Beginner
- **Concepts:** greedy change, counters
- **Problem description:** Each lemonade costs 5 dollars. Customers queue up and pay with a 5, 10 or 20 dollar bill, one lemonade each, in the given order. You start with no money. Write `canMakeChange(bills)` that returns `true` if you can give the correct change to every customer. When a 20 arrives, prefer giving back one 10 and one 5 over three 5s, because 5s are more useful later.
- **Input:** `bills`, an array whose items are 5, 10 or 20.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= bills.length <= 10000`.
- **Example:**

  ```text
  Input:  canMakeChange([5, 5, 5, 10, 20])
  Output: true
  Input:  canMakeChange([5, 5, 10, 10, 20])
  Output: false
  ```

- **Explanation:** In the second example, after two 10s you hold no 5s, so the 20 needs 15 back and only 10s are available.
- **Hints:**
  - **Hint 1:** Which bills do you need to keep to give change later?
  - **Hint 2:** Count your 5s and your 10s. A 20 is never given back as change.
  - **Hint 3:** For 5: fives + 1. For 10: need a five, fives - 1, tens + 1. For 20: if tens > 0 and fives > 0 use one of each, else if fives >= 3 use three, else return false.
- **Starter code:**

  ```js
  function canMakeChange(bills) {
    // TODO: return true if every customer gets the right change
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Collect Every Rise

- **Difficulty:** Beginner
- **Concepts:** local gain, running total
- **Problem description:** You know a share price for each day. You may buy and sell as often as you like, but hold at most one share and must sell before you buy again. Write `totalOfRises(prices)` that returns the largest profit. The trick: a long climb is the sum of its daily rises, so collect every day-to-day rise and ignore every fall.
- **Input:** `prices`, an array of numbers that are 0 or more.
- **Output:** The largest profit (0 if none).
- **Constraints:** `0 <= prices.length <= 100000`.
- **Example:**

  ```text
  Input:  totalOfRises([7, 1, 5, 3, 6, 4])
  Output: 7
  Input:  totalOfRises([5, 4, 3])
  Output: 0
  ```

- **Explanation:** Buy at 1 and sell at 5 (profit 4), buy at 3 and sell at 6 (profit 3): 7 in total. That equals the rises 4 and 3.
- **Hints:**
  - **Hint 1:** Compare each day with the day before.
  - **Hint 2:** If today is higher, the difference is profit you can collect.
  - **Hint 3:** total = 0; for index from 1: gain = prices[index] - prices[index - 1]; if gain > 0, total += gain.
- **Starter code:**

  ```js
  function totalOfRises(prices) {
    // TODO: return the sum of all positive day-to-day changes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Split Into Balanced Pieces

- **Difficulty:** Beginner
- **Concepts:** greedy cut, balance counter
- **Problem description:** A string contains only `'L'` and `'R'` and has equally many of each. Cut it into the largest number of pieces so that every piece also has equally many `'L'` and `'R'`. Write `countBalancedPieces(text)`.
- **Input:** `text`, a string of `'L'` and `'R'` with equal counts of both (possibly empty).
- **Output:** The number of pieces.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  countBalancedPieces('RLRRLLRLRL')
  Output: 4
  Input:  countBalancedPieces('LLLLRRRR')
  Output: 1
  ```

- **Explanation:** The first example splits into `RL`, `RRLL`, `RL`, `RL`. In the second, no cut before the end gives equal counts.
- **Hints:**
  - **Hint 1:** Keep one number that goes up for `'R'` and down for `'L'`.
  - **Hint 2:** When the number is 0, the text so far is balanced.
  - **Hint 3:** Cutting at the first balanced spot never hurts: the rest is balanced too. pieces += 1 each time the balance returns to 0.
- **Starter code:**

  ```js
  function countBalancedPieces(text) {
    // TODO: cut as early as possible and count the pieces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Plant Flowers in Gaps

- **Difficulty:** Beginner
- **Concepts:** greedy placement, neighbour checks
- **Problem description:** A flower bed is an array where `1` is a planted spot and `0` an empty one. No two flowers may be in neighbouring spots. Write `canPlantFlowers(bed, count)` that returns `true` if `count` more flowers can be planted. Plant greedily: put a flower in every empty spot whose neighbours are both empty (or missing at the ends).
- **Input:** `bed`, an array of 0 and 1 with no two neighbouring 1s; `count`, a whole number 0 or more.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= bed.length <= 10000`. Do not change the caller's array.
- **Example:**

  ```text
  Input:  canPlantFlowers([1, 0, 0, 0, 1], 1)
  Output: true
  Input:  canPlantFlowers([1, 0, 0, 0, 1], 2)
  Output: false
  ```

- **Explanation:** Only the middle spot (index 2) is free, so one flower fits and two do not.
- **Hints:**
  - **Hint 1:** Look at the spot before and the spot after.
  - **Hint 2:** Treat a missing neighbour at either end as empty. Work on a copy and mark planted spots.
  - **Hint 3:** For each index: if the spot is 0, the left is 0 or missing, and the right is 0 or missing, set it to 1 and add 1 to `planted`. Planting early leaves the most room.
- **Starter code:**

  ```js
  function canPlantFlowers(bed, count) {
    // TODO: plant at every safe spot from the left and compare with count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Talks Sorted by End Time

- **Difficulty:** Beginner
- **Concepts:** activity selection scan, touching rule
- **Problem description:** Talks are `[start, end]` pairs, **already sorted by end time**. A talk may start at the exact moment the previous one ends. Write `countSortedTalks(talks)` that returns the most talks that can be attended without overlap. Take a talk whenever it starts at or after the end of the last chosen one.
- **Input:** `talks`, an array of `[start, end]` with `start < end`, sorted by `end`.
- **Output:** The number of talks chosen.
- **Constraints:** `0 <= talks.length <= 10000`.
- **Example:**

  ```text
  Input:  countSortedTalks([[1, 3], [2, 4], [3, 6], [5, 8]])
  Output: 2
  Input:  countSortedTalks([[0, 1], [1, 2], [2, 3]])
  Output: 3
  ```

- **Explanation:** In the first example `[1,3]` and `[3,6]` fit. `[2,4]` starts before 3 and `[5,8]` before 6.
- **Hints:**
  - **Hint 1:** What single number do you need to remember about the talks already chosen?
  - **Hint 2:** Start `lastEnd` at `-Infinity`.
  - **Hint 3:** For each talk: if `talk[0] >= lastEnd`, count it and set `lastEnd = talk[1]`.
- **Starter code:**

  ```js
  function countSortedTalks(talks) {
    // TODO: count the talks chosen by the earliest-finish scan
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Greedy Triangle Walk

- **Difficulty:** Beginner
- **Concepts:** local choice, first counterexample
- **Problem description:** Numbers are arranged in a triangle (an array of rows; row `r` has `r + 1` numbers). A walker starts at the top. From position `p` in a row, the walker may step to position `p` or `p + 1` in the next row. The greedy walker always steps to the larger of the two; on a tie, to position `p`. Write `greedyTriangleTotal(rows)` that returns the total of the numbers the greedy walker collects. This rule is **not** optimal: try to see why.
- **Input:** `rows`, a non-empty triangle of numbers.
- **Output:** The greedy walker's total.
- **Constraints:** `1 <= rows.length <= 100`.
- **Example:**

  ```text
  Input:  greedyTriangleTotal([[1], [3, 2], [1, 1, 50]])
  Output: 5
  Input:  greedyTriangleTotal([[5]])
  Output: 5
  ```

- **Explanation:** Greedy collects 1, then 3, then a tie between 1 and 1 (takes the first): 5. The path 1, 2, 50 totals 53, so the local choice lost 48 points.
- **Hints:**
  - **Hint 1:** Keep the walker's current position as a number.
  - **Hint 2:** In each next row compare `row[position]` and `row[position + 1]`.
  - **Hint 3:** total = top; for each next row: if row[position + 1] > row[position], position += 1; total += row[position].
- **Starter code:**

  ```js
  function greedyTriangleTotal(rows) {
    // TODO: walk down, always stepping to the larger neighbour
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Tank Never Negative

- **Difficulty:** Beginner
- **Concepts:** running tank, simulation
- **Problem description:** `n` gas stations lie on a circular road. At station `i` you add `gas[i]` litres, then the drive to station `i + 1` (or back to station 0 after the last) costs `cost[i]`. You start at station 0 with an empty tank. Write `canFinishFromStart(gas, cost)` that returns `true` if the tank never goes below 0 during one full lap.
- **Input:** `gas` and `cost`, arrays of whole numbers 0 or more, same length.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= gas.length <= 10000`. An empty road counts as `true`.
- **Example:**

  ```text
  Input:  canFinishFromStart([3, 1, 1], [1, 2, 2])
  Output: true
  Input:  canFinishFromStart([1, 2, 3], [3, 2, 2])
  Output: false
  ```

- **Explanation:** In the first example the tank is 2, 1, 0 after each leg. In the second, after leg 0 it holds `1 - 3 = -2`: stuck.
- **Hints:**
  - **Hint 1:** Add the gas, subtract the cost, and look at the tank.
  - **Hint 2:** A tank of exactly 0 is fine; a negative tank is not.
  - **Hint 3:** tank = 0; for each station: tank += gas[i] - cost[i]; if tank < 0 return false. After the loop return true.
- **Starter code:**

  ```js
  function canFinishFromStart(gas, cost) {
    // TODO: simulate the lap from station 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Furthest Reach So Far

- **Difficulty:** Beginner
- **Concepts:** running maximum, jump game building block
- **Problem description:** `jumps[i]` is the longest hop allowed from square `i`, so square `i` reaches as far as `i + jumps[i]`. Write `reachTable(jumps)` that returns an array whose entry `i` is the furthest square reachable by any square from 0 up to `i`. Ignore whether those squares can be stood on; this is only the table of running maxima.
- **Input:** `jumps`, an array of whole numbers 0 or more.
- **Output:** An array of the same length.
- **Constraints:** `0 <= jumps.length <= 10000`.
- **Example:**

  ```text
  Input:  reachTable([2, 3, 1, 1, 4])
  Output: [2, 4, 4, 4, 8]
  Input:  reachTable([0, 1])
  Output: [0, 2]
  ```

- **Explanation:** Square 0 reaches 2; square 1 reaches 4; squares 2 and 3 reach 3 and 4, which do not beat 4; square 4 reaches 8.
- **Hints:**
  - **Hint 1:** Entry `i` can only be as small as entry `i - 1`.
  - **Hint 2:** Use `Math.max` of the previous entry and `i + jumps[i]`.
  - **Hint 3:** best = 0; for each index: best = max(best, index + jumps[index]); push best.
- **Starter code:**

  ```js
  function reachTable(jumps) {
    // TODO: return the running maximum of index + jumps[index]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: First Square You Cannot Reach

- **Difficulty:** Beginner
- **Concepts:** jump game, running reach
- **Problem description:** `jumps[i]` is the longest hop allowed from square `i`, and you start on square 0. Write `firstUnreachable(jumps)` that returns the index of the first square you can **never** stand on, or `-1` if every square can be reached.
- **Input:** `jumps`, an array of whole numbers 0 or more.
- **Output:** An index, or `-1`.
- **Constraints:** `0 <= jumps.length <= 10000`.
- **Example:**

  ```text
  Input:  firstUnreachable([2, 3, 1, 1, 4])
  Output: -1
  Input:  firstUnreachable([1, 0, 1, 1])
  Output: 2
  ```

- **Explanation:** In the second example square 0 reaches square 1, whose jump of 0 goes nowhere. Square 2 is beyond everything reachable.
- **Hints:**
  - **Hint 1:** Only one number about the past matters: the furthest square you can get to.
  - **Hint 2:** If the current index is bigger than that number, you could never have arrived here.
  - **Hint 3:** furthest = 0; for each index: if index > furthest return index; furthest = max(furthest, index + jumps[index]). Return -1 at the end.
- **Starter code:**

  ```js
  function firstUnreachable(jumps) {
    // TODO: return the first index you cannot stand on, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Jump Check

- **Difficulty:** Beginner
- **Concepts:** debugging, `Math.max`, running reach
- **Problem description:** The function below should return `true` when the last square of a jump game can be reached (`jumps[i]` is the longest hop from square `i`). It gives `false` for rows that can be crossed. Find the bug and fix it so that `canReachEndFixed` is correct.
- **Input:** `jumps`, an array of whole numbers 0 or more.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= jumps.length <= 10000`; an empty array is `true`.
- **Example:**

  ```text
  Input:  canReachEndFixed([3, 0, 0, 0])
  Output: true
  Input:  canReachEndFixed([1, 0, 1])
  Output: false
  ```

- **Explanation:** In the first example square 0 jumps straight to square 3. The buggy version forgets that and decides square 2 is out of reach.
- **Hints:**
  - **Hint 1:** Trace `[3, 0, 0, 0]` by hand and watch `furthest` at index 1.
  - **Hint 2:** What happens to the reach of square 0 when square 1 overwrites `furthest`?
  - **Hint 3:** The reach must never shrink: keep the larger of the old `furthest` and `index + jumps[index]`.
- **Starter code:**

  ```js
  function canReachEndFixed(jumps) {
    let furthest = 0;
    for (let index = 0; index < jumps.length; index += 1) {
      if (index > furthest) {
        return false;
      }
      furthest = index + jumps[index]; // TODO: this line loses earlier reach
    }
    return true;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Enough Gas in Total

- **Difficulty:** Beginner
- **Concepts:** totals, necessary condition
- **Problem description:** On a circular road, station `i` gives `gas[i]` litres and the leg after it costs `cost[i]`. Before searching for a starting station, a driver wants a quick test. Write `enoughGasOverall(gas, cost)` that returns `true` when the total gas is at least the total cost. If it returns `false`, no starting station can work.
- **Input:** `gas`, `cost`: arrays of whole numbers 0 or more with the same length.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= gas.length <= 10000`.
- **Example:**

  ```text
  Input:  enoughGasOverall([1, 2, 3, 4, 5], [3, 4, 5, 1, 2])
  Output: true
  Input:  enoughGasOverall([2, 3, 4], [3, 4, 3])
  Output: false
  ```

- **Explanation:** The first example has 15 litres for 15 of cost. The second has 9 for 10: one litre short, whatever the start.
- **Hints:**
  - **Hint 1:** The lap uses every leg exactly once.
  - **Hint 2:** Add `gas[i] - cost[i]` over all stations.
  - **Hint 3:** surplus = 0; for each index: surplus += gas[index] - cost[index]; return surplus >= 0.
- **Starter code:**

  ```js
  function enoughGasOverall(gas, cost) {
    // TODO: compare the total gas with the total cost
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Shortest Job First Waiting

- **Difficulty:** Beginner
- **Concepts:** scheduling order, exchange argument
- **Problem description:** A printer handles jobs one at a time starting at time 0. A job's **waiting time** is the time at which it starts. You may choose the order. Write `totalWaitingTime(durations)` that returns the smallest possible sum of all waiting times.
- **Input:** `durations`, an array of whole numbers 1 or more (minutes per job).
- **Output:** The smallest total waiting time.
- **Constraints:** `0 <= durations.length <= 10000`.
- **Example:**

  ```text
  Input:  totalWaitingTime([3, 1, 2])
  Output: 4
  Input:  totalWaitingTime([5])
  Output: 0
  ```

- **Explanation:** Order 1, 2, 3: the jobs start at 0, 1 and 3, so the waits are `0 + 1 + 3 = 4`.
- **Hints:**
  - **Hint 1:** A long job makes everyone behind it wait.
  - **Hint 2:** If a long job stands right before a short one, would swapping them help the short job more than it hurts the long one?
  - **Hint 3:** Sort ascending; clock = 0; for each job: total += clock; clock += duration.
- **Starter code:**

  ```js
  function totalWaitingTime(durations) {
    // TODO: run the shortest jobs first and add up the start times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Three Rules for Talks

- **Difficulty:** Beginner
- **Concepts:** comparing sort keys, overlap test
- **Problem description:** Talks are `[start, end]` pairs. Three greedy rules go through the talks in a different order and take each talk that does not overlap one already taken (touching is allowed): `'shortest'` (shortest talk first), `'start'` (earliest start first) and `'end'` (earliest end first). Write `countByRule(talks, rule)` that returns how many talks the named rule takes. Running all three on the examples shows which rule to trust.
- **Input:** `talks`, an array of `[start, end]` with `start < end`; `rule`, one of the three strings.
- **Output:** The number of talks taken.
- **Constraints:** `0 <= talks.length <= 200`. Do not change the caller's array.
- **Example:**

  ```text
  Input:  countByRule([[1, 5], [4, 7], [6, 10]], 'shortest')   Output: 1
  Input:  countByRule([[0, 10], [1, 2], [3, 4]], 'start')      Output: 1
  Input:  countByRule([[0, 10], [1, 2], [3, 4]], 'end')        Output: 2
  ```

- **Explanation:** Shortest-first takes `[4,7]` and blocks both neighbours. Earliest-start takes `[0,10]` and blocks the other two. Earliest-end took 2 in both inputs.
- **Hints:**
  - **Hint 1:** The only difference between the rules is the order of the sorted copy.
  - **Hint 2:** Two talks overlap when `a[0] < b[1]` and `b[0] < a[1]`.
  - **Hint 3:** Sort a copy by the rule's key; for each talk, take it if it overlaps none of the taken talks.
- **Starter code:**

  ```js
  function countByRule(talks, rule) {
    // TODO: sort by the chosen key and take every talk that fits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Biggest Number After One Digit Change

- **Difficulty:** Beginner
- **Concepts:** leftmost improvement, digits as a string
- **Problem description:** You may change **at most one** digit of a non-negative whole number to any other digit (0 to 9). Write `biggestAfterChange(number)` that returns the largest number you can make.
- **Input:** `number`, a whole number from 0 to 999999999.
- **Output:** The largest number after at most one change.
- **Constraints:** Leading zeros do not occur except for the number 0 itself.
- **Example:**

  ```text
  Input:  biggestAfterChange(1234)
  Output: 9234
  Input:  biggestAfterChange(9993)
  Output: 9999
  ```

- **Explanation:** Changing the first digit to 9 adds the most. In `9993` the first three digits are already 9, so the first non-9 digit is the last.
- **Hints:**
  - **Hint 1:** Which position changes the value the most: the leftmost or the rightmost?
  - **Hint 2:** A digit that is already 9 cannot improve. Skip it.
  - **Hint 3:** Convert to a string; find the first character that is not `'9'`; replace it with `'9'`. If none exists, return the number unchanged.
- **Starter code:**

  ```js
  function biggestAfterChange(number) {
    // TODO: turn the first digit that is not 9 into 9
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Largest Odd Prefix

- **Difficulty:** Beginner
- **Concepts:** trimming from the right, parity
- **Problem description:** A string of digits is given. Among its **prefixes** (the first `m` characters for some `m >= 1`), find the one that, read as a number, is the largest odd number. Write `largestOddPrefix(digits)` that returns it as a string, or `''` if no prefix is odd. A longer prefix is a bigger number, so drop trailing even digits until an odd digit ends the string.
- **Input:** `digits`, a string of the characters `'0'` to `'9'`.
- **Output:** The prefix as a string, or the empty string.
- **Constraints:** `0 <= digits.length <= 10000`.
- **Example:**

  ```text
  Input:  largestOddPrefix('3542')
  Output: '35'
  Input:  largestOddPrefix('4206')
  Output: ''
  ```

- **Explanation:** In `3542` the digits `2` and `4` at the end are even; `5` is odd, so `35` is the longest prefix ending in an odd digit.
- **Hints:**
  - **Hint 1:** A number is odd when its last digit is odd.
  - **Hint 2:** Longer prefixes are bigger, so start from the whole string.
  - **Hint 3:** end = length; while end > 0 and the character at end - 1 is even: end -= 1. Return the first `end` characters.
- **Starter code:**

  ```js
  function largestOddPrefix(digits) {
    // TODO: shorten the string from the right until it ends in an odd digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Raise to Strictly Increasing

- **Difficulty:** Beginner
- **Concepts:** smallest repair, running previous value
- **Problem description:** In one move you add 1 to one number. Write `raisesNeeded(numbers)` that returns the fewest moves needed to make the array **strictly increasing** (each number bigger than the one before). Never raise a number more than necessary: the smallest value that works keeps the later numbers cheap.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** The fewest moves.
- **Constraints:** `0 <= numbers.length <= 10000`.
- **Example:**

  ```text
  Input:  raisesNeeded([1, 1, 1])
  Output: 3
  Input:  raisesNeeded([1, 5, 2, 4, 1])
  Output: 14
  ```

- **Explanation:** `[1, 1, 1]` becomes `[1, 2, 3]`: 0 + 1 + 2 moves. `[1, 5, 2, 4, 1]` becomes `[1, 5, 6, 7, 8]`: 0 + 0 + 4 + 3 + 7.
- **Hints:**
  - **Hint 1:** Each number only has to beat the one before it (after its own fix).
  - **Hint 2:** Remember the previous value after raising.
  - **Hint 3:** previous = -Infinity; for each number: if number <= previous, raise it to previous + 1 and add the difference to total; set previous to the (possibly raised) value.
- **Starter code:**

  ```js
  function raisesNeeded(numbers) {
    // TODO: raise each number the least amount needed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Free Third Item

- **Difficulty:** Beginner
- **Concepts:** sorting, grouping rule
- **Problem description:** A shop runs a deal: when you buy items in groups of three, the cheapest item in each group is free. You may form groups as you like; leftover items (fewer than three) get no discount. Write `totalWithFreeThird(prices)` that returns the smallest total you must pay. Put the most expensive items together, so that the free item in each group is as expensive as possible.
- **Input:** `prices`, an array of whole numbers 0 or more.
- **Output:** The smallest total to pay.
- **Constraints:** `0 <= prices.length <= 10000`.
- **Example:**

  ```text
  Input:  totalWithFreeThird([6, 5, 4, 3, 2, 1])
  Output: 16
  Input:  totalWithFreeThird([10, 10])
  Output: 20
  ```

- **Explanation:** Groups `6, 5, 4` (4 is free) and `3, 2, 1` (1 is free): `21 - 4 - 1 = 16`.
- **Hints:**
  - **Hint 1:** Which items would you like to get for free?
  - **Hint 2:** Sort from the most expensive; the first three items form one group.
  - **Hint 3:** Sort a copy descending; add `sorted[index]` for every index except those where `index % 3 === 2`.
- **Starter code:**

  ```js
  function totalWithFreeThird(prices) {
    // TODO: pay for every item except each third most expensive one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Best Total After k Negations

- **Difficulty:** Beginner
- **Concepts:** repeated greedy choice, sign flips
- **Problem description:** You must flip the sign of one number, exactly `k` times in total (the same number may be flipped again). Write `bestTotalAfterNegations(numbers, k)` that returns the largest possible sum. Each flip should change the **smallest** number currently in the array, because that gains the most (or loses the least).
- **Input:** `numbers`, an array of whole numbers (non-empty); `k`, a whole number from 0 to 1000.
- **Output:** The largest possible sum.
- **Constraints:** `1 <= numbers.length <= 1000`. Do not change the caller's array.
- **Example:**

  ```text
  Input:  bestTotalAfterNegations([4, 2, 3], 1)
  Output: 5
  Input:  bestTotalAfterNegations([2, -3, -1, 5, -4], 2)
  Output: 13
  ```

- **Explanation:** In the first example flipping 2 gives `4 - 2 + 3 = 5`. In the second, flip `-4` and then `-3`: `2 + 3 - 1 + 5 + 4 = 13`.
- **Hints:**
  - **Hint 1:** Flipping a negative number raises the sum; flipping a positive one lowers it.
  - **Hint 2:** After the negatives are gone, flipping 0 or the same small number twice cancels out.
  - **Hint 3:** Repeat `k` times: find the index of the smallest value in a copy and negate it. Finally add everything.
- **Starter code:**

  ```js
  function bestTotalAfterNegations(numbers, k) {
    // TODO: flip the smallest number k times, then return the sum
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Which Talks Get a Slot

- **Difficulty:** Basic
- **Concepts:** activity selection, sort by end time, stable ties
- **Problem description:** A hall hosts talks given as `[start, end]` pairs in any order. A talk may start at the moment another ends. Write `chooseTalks(talks)` that returns the chosen talks (the pairs themselves) in the order of their end times, using the most talks possible. If two talks end at the same time, the one that appears first in `talks` is preferred.
- **Input:** `talks`, an array of `[start, end]` with `start < end`.
- **Output:** An array of the chosen `[start, end]` pairs.
- **Constraints:** `0 <= talks.length <= 10000`. Do not change the caller's array.
- **Example:**

  ```text
  Input:  chooseTalks([[2, 3], [1, 3], [3, 4]])
  Output: [[2, 3], [3, 4]]
  Input:  chooseTalks([[1, 4], [3, 5], [0, 6], [5, 7], [3, 9], [5, 9], [6, 10], [8, 11], [8, 12], [2, 14], [12, 16]])
  Output: [[1, 4], [5, 7], [8, 11], [12, 16]]
  ```

- **Explanation:** In the first input both `[2,3]` and `[1,3]` end at 3 and the earlier one in the list wins; then `[3,4]` fits.
- **Hints:**
  - **Hint 1:** Which talk leaves the most room for the others?
  - **Hint 2:** Sort a copy by end time. JavaScript's `sort` keeps equal items in their original order.
  - **Hint 3:** lastEnd = -Infinity; for each talk in sorted order: if start >= lastEnd, push it and set lastEnd = end.
- **Starter code:**

  ```js
  function chooseTalks(talks) {
    // TODO: return the chosen talks, earliest finish first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Fewest Talks to Cancel

- **Difficulty:** Basic
- **Concepts:** complement of activity selection
- **Problem description:** A festival has too many talks and some overlap (touching at one moment is fine). Write `fewestCancellations(talks)` that returns the smallest number of talks to cancel so that the rest do not overlap. The fewest cancellations is the same as the most talks kept.
- **Input:** `talks`, an array of `[start, end]` with `start < end`.
- **Output:** The number of talks to cancel.
- **Constraints:** `0 <= talks.length <= 10000`.
- **Example:**

  ```text
  Input:  fewestCancellations([[1, 2], [2, 3], [3, 4], [1, 3]])
  Output: 1
  Input:  fewestCancellations([[1, 2], [1, 2], [1, 2]])
  Output: 2
  ```

- **Explanation:** In the first example keep `[1,2]`, `[2,3]`, `[3,4]` and cancel `[1,3]`. In the second only one identical talk can stay.
- **Hints:**
  - **Hint 1:** Count how many talks you can keep.
  - **Hint 2:** Keep the talk that ends earliest, then the next one that starts in time.
  - **Hint 3:** Sort a copy by end time, count the kept talks with a `lastEnd` scan, and return `talks.length - kept`.
- **Starter code:**

  ```js
  function fewestCancellations(talks) {
    // TODO: return talks.length minus the most talks that can be kept
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Arrows for Balloons

- **Difficulty:** Basic
- **Concepts:** interval stabbing, sort by end
- **Problem description:** Balloons float along a line, and each balloon covers the horizontal range `[xStart, xEnd]`. An arrow shot straight up at position `x` bursts every balloon with `xStart <= x <= xEnd` (both ends count). Write `fewestArrows(balloons)` that returns the fewest arrows needed to burst them all.
- **Input:** `balloons`, an array of `[xStart, xEnd]` with `xStart <= xEnd`.
- **Output:** The fewest arrows.
- **Constraints:** `0 <= balloons.length <= 10000`.
- **Example:**

  ```text
  Input:  fewestArrows([[10, 16], [2, 8], [1, 6], [7, 12]])
  Output: 2
  Input:  fewestArrows([[1, 2], [2, 3]])
  Output: 1
  ```

- **Explanation:** One arrow at 6 bursts `[1,6]` and `[2,8]`; one at 12 bursts `[7,12]` and `[10,16]`. In the second example an arrow at 2 touches both.
- **Hints:**
  - **Hint 1:** Where should the first arrow go to catch the balloon that ends first?
  - **Hint 2:** At the **end** of that balloon: it cannot go further right without missing it.
  - **Hint 3:** Sort a copy by end; arrowX = -Infinity; for each balloon: if its start > arrowX, count an arrow and set arrowX to its end.
- **Starter code:**

  ```js
  function fewestArrows(balloons) {
    // TODO: shoot at the end of the earliest-ending balloon not yet burst
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Fewest Jumps to the End

- **Difficulty:** Basic
- **Concepts:** jump game, level-by-level reach
- **Problem description:** `jumps[i]` is the longest hop from square `i`; you start at square 0 and the last square is always reachable. Write `fewestJumps(jumps)` that returns the fewest hops to reach the last square. Think in levels: all squares reachable with one hop, then with two, and so on.
- **Input:** `jumps`, a non-empty array of whole numbers 0 or more, with the last square reachable.
- **Output:** The fewest hops.
- **Constraints:** `1 <= jumps.length <= 10000`.
- **Example:**

  ```text
  Input:  fewestJumps([2, 3, 1, 1, 4])
  Output: 2
  Input:  fewestJumps([0])
  Output: 0
  ```

- **Explanation:** Hop from 0 to square 1, then from square 1 (reach 4) to the last square.
- **Hints:**
  - **Hint 1:** With `h` hops you reach every square up to some boundary.
  - **Hint 2:** Track `levelEnd` (the boundary of the current hop count) and `furthest` (the best reach seen).
  - **Hint 3:** For index 0 to length - 2: furthest = max(furthest, index + jumps[index]); if index equals levelEnd, hops += 1 and levelEnd = furthest.
- **Starter code:**

  ```js
  function fewestJumps(jumps) {
    // TODO: return the fewest hops, extending the reach one level at a time
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Where to Start the Circuit

- **Difficulty:** Basic
- **Concepts:** gas station, brute force versus one pass
- **Problem description:** Gas stations form a circle. Station `i` gives `gas[i]` litres and the leg to the next station costs `cost[i]`. You begin with an empty tank at your chosen station. Write `circuitStart(gas, cost)` that returns the smallest station index from which one full lap is possible, or `-1` if there is none (also `-1` when there are no stations). First try every start (brute force), then find the one-pass idea: if a start fails at station `i`, none of the stations between it and `i` can work either.
- **Input:** `gas` and `cost`, arrays of whole numbers 0 or more, same length.
- **Output:** A station index or `-1`.
- **Constraints:** `0 <= gas.length <= 10000`.
- **Example:**

  ```text
  Input:  circuitStart([1, 2, 3, 4, 5], [3, 4, 5, 1, 2])
  Output: 3
  Input:  circuitStart([2, 3, 4], [3, 4, 3])
  Output: -1
  Input:  circuitStart([0, 0], [0, 0])
  Output: 0
  ```

- **Explanation:** Starting at station 3 the tank goes 3, 4 (after the next gas), and so on; every start before 3 runs dry. In the last example every start works and the smallest is 0.
- **Hints:**
  - **Hint 1:** The brute force simulates a lap from every start.
  - **Hint 2:** Keep a running `tank` and a candidate `start`; when the tank goes negative, move the candidate past the failure and empty the tank.
  - **Hint 3:** Also keep `total`; at the end return the candidate if total >= 0, else -1.
- **Starter code:**

  ```js
  function circuitStart(gas, cost) {
    // TODO: return the smallest station that completes a lap, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Partition Labels

- **Difficulty:** Basic
- **Concepts:** last-seen table, greedy cut
- **Problem description:** Cut a string of lowercase letters into as many pieces as possible so that **each letter appears in at most one piece**. Write `partitionLabels(text)` that returns the sizes of the pieces in order.
- **Input:** `text`, a string of lowercase letters.
- **Output:** An array of piece sizes.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  partitionLabels('ababcbacadefegdehijhklij')
  Output: [9, 7, 8]
  Input:  partitionLabels('eccbbbbdec')
  Output: [10]
  ```

- **Explanation:** In the first text, `a` last appears at index 8, so the first piece reaches at least 8, and the letters inside it stretch it no further than index 8: size 9.
- **Hints:**
  - **Hint 1:** For each letter, where is its last position?
  - **Hint 2:** The current piece must reach at least the last position of every letter it contains.
  - **Hint 3:** Build `lastSeen`; walk with `pieceEnd = max(pieceEnd, lastSeen[letter])`; when the index equals `pieceEnd`, record the size and start a new piece.
- **Starter code:**

  ```js
  function partitionLabels(text) {
    // TODO: return the sizes of the pieces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Fractional Fill

- **Difficulty:** Basic
- **Concepts:** sort by ratio, partial items
- **Problem description:** A sack holds at most `capacity` kilograms. Each item is `[value, weight]`, and you may take any **fraction** of an item (half the weight gives half the value). Write `fractionalFill(items, capacity)` that returns the largest total value. Take the items with the best value per kilogram first.
- **Input:** `items`, an array of `[value, weight]` with weight above 0; `capacity`, a number 0 or more.
- **Output:** The largest total value (a number).
- **Constraints:** `0 <= items.length <= 1000`. Do not change the caller's array.
- **Example:**

  ```text
  Input:  fractionalFill([[60, 10], [100, 20], [120, 30]], 50)
  Output: 240
  Input:  fractionalFill([[10, 5]], 2)
  Output: 4
  ```

- **Explanation:** The ratios are 6, 5 and 4. Take the first two whole (160, weight 30) and 20 of the 30 kg of the last: `120 * 20 / 30 = 80`.
- **Hints:**
  - **Hint 1:** Which item gives the most value for each kilogram?
  - **Hint 2:** Sort by `value / weight`, largest first.
  - **Hint 3:** For each item: if its weight fits in `remaining`, take it whole; otherwise add `value * remaining / weight` and stop.
- **Starter code:**

  ```js
  function fractionalFill(items, capacity) {
    // TODO: take items by best ratio, splitting the last one if needed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Split the Team Between Offices

- **Difficulty:** Basic
- **Concepts:** exchange argument, sort by difference
- **Problem description:** A company sends `n` people (`n` is even) to two offices, exactly half to office A and half to office B. `costs[i]` is `[costA, costB]` for person `i`. Write `cheapestOfficePlan(costs)` that returns the smallest total cost. Think of sending everyone to B first, then paying the difference `costA - costB` to move half of them to A: move those with the smallest difference.
- **Input:** `costs`, an array of `[costA, costB]` pairs, even length.
- **Output:** The smallest total cost.
- **Constraints:** `0 <= costs.length <= 10000`; costs are whole numbers 0 or more.
- **Example:**

  ```text
  Input:  cheapestOfficePlan([[10, 20], [30, 200], [400, 50], [30, 20]])
  Output: 110
  Input:  cheapestOfficePlan([[1, 1], [2, 2]])
  Output: 3
  ```

- **Explanation:** Sorted by `costA - costB`: `[30,200]` (-170), `[10,20]` (-10), `[30,20]` (10), `[400,50]` (350). The first two go to A (`30 + 10`), the others to B (`20 + 50`): 110.
- **Hints:**
  - **Hint 1:** How much extra does person `i` cost at A compared with B?
  - **Hint 2:** If person X has a smaller difference than person Y, swapping them never lowers the total.
  - **Hint 3:** Sort a copy by `costA - costB`; the first half pay `costA`, the second half pay `costB`.
- **Starter code:**

  ```js
  function cheapestOfficePlan(costs) {
    // TODO: send the people with the smallest costA - costB to office A
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Connect Sticks Cheapest

- **Difficulty:** Basic
- **Concepts:** Huffman-style merging, two lightest first
- **Problem description:** Joining two sticks of lengths `a` and `b` costs `a + b` and gives one stick of length `a + b`. Write `cheapestStickMerge(lengths)` that returns the smallest total cost of joining all sticks into one. Always join the two shortest sticks.
- **Input:** `lengths`, an array of whole numbers 1 or more.
- **Output:** The smallest total cost (0 for zero or one stick).
- **Constraints:** `0 <= lengths.length <= 1000`. Do not change the caller's array.
- **Example:**

  ```text
  Input:  cheapestStickMerge([2, 4, 3])
  Output: 14
  Input:  cheapestStickMerge([1, 8, 3, 5])
  Output: 30
  ```

- **Explanation:** For `[2, 4, 3]`: join 2 and 3 (cost 5), then 4 and 5 (cost 9): 14.
- **Hints:**
  - **Hint 1:** A stick is counted again in every join it takes part in.
  - **Hint 2:** Keep the sticks sorted; after a join, put the new stick back in its sorted place.
  - **Hint 3:** While more than one stick remains: take the first two, add their sum to `cost`, insert the sum before the first stick that is not smaller.
- **Starter code:**

  ```js
  function cheapestStickMerge(lengths) {
    // TODO: repeatedly join the two shortest sticks and add up the costs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Smallest Maximum Lateness

- **Difficulty:** Basic
- **Concepts:** earliest deadline first, scheduling
- **Problem description:** One machine runs jobs one after another from time 0 with no pauses. Job `[duration, deadline]` finishes at some time; its **lateness** is `max(0, finish - deadline)`. Write `smallestMaxLateness(jobs)` that returns the smallest possible value of the **largest** lateness over all jobs, by choosing the order.
- **Input:** `jobs`, an array of `[duration, deadline]`, whole numbers.
- **Output:** The smallest possible maximum lateness (0 if all can be on time).
- **Constraints:** `0 <= jobs.length <= 10000`.
- **Example:**

  ```text
  Input:  smallestMaxLateness([[3, 6], [2, 8], [1, 9], [4, 9], [3, 14], [2, 15]])
  Output: 1
  Input:  smallestMaxLateness([[5, 3]])
  Output: 2
  ```

- **Explanation:** In deadline order the finish times are 3, 5, 6, 10, 13, 15; only the job with deadline 9 and duration 4 is late, by `10 - 9 = 1`.
- **Hints:**
  - **Hint 1:** If a job with a later deadline runs before one with an earlier deadline, what happens when you swap them?
  - **Hint 2:** Run the jobs in order of deadline.
  - **Hint 3:** Sort a copy by deadline; clock = 0; for each job: clock += duration; worst = max(worst, clock - deadline); start worst at 0.
- **Starter code:**

  ```js
  function smallestMaxLateness(jobs) {
    // TODO: run jobs by earliest deadline and track the worst lateness
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Best Single Swap

- **Difficulty:** Intermediate
- **Concepts:** last-occurrence table, leftmost improvement
- **Problem description:** You may swap two digits of a non-negative whole number **at most once**. Write `bestSingleSwap(number)` that returns the largest number you can get. Think: which position should receive a bigger digit (the leftmost one that can improve), and which bigger digit should it receive (the biggest one, taken from its last occurrence)?
- **Input:** `number`, a whole number from 0 to 999999999.
- **Output:** The largest number after at most one swap.
- **Constraints:** Compare as numbers; the result may not have leading zeros (swaps of this kind never create them).
- **Example:**

  ```text
  Input:  bestSingleSwap(2736)
  Output: 7236
  Input:  bestSingleSwap(9973)
  Output: 9973
  ```

- **Explanation:** In `2736` the first digit 2 can be improved. The biggest digit to its right is 7, so swap 2 and 7. In `9973` the digits are already in non-increasing order, so no swap helps.
- **Hints:**
  - **Hint 1:** The leftmost digit that has a larger digit somewhere to its right is the one to improve.
  - **Hint 2:** Record the last index of each digit 0 to 9 first.
  - **Hint 3:** For each position, try digits from 9 down to one more than the current digit; if that digit's last index is to the right, swap and stop.
- **Starter code:**

  ```js
  function bestSingleSwap(number) {
    // TODO: swap the leftmost improvable digit with the last occurrence of the biggest larger digit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Maximum Chunks to Sort

- **Difficulty:** Intermediate
- **Concepts:** running maximum, cut condition
- **Problem description:** `values` is a permutation of `0, 1, ..., n - 1` (each appears once). Cut it into the largest number of consecutive chunks so that sorting each chunk separately and joining them gives the fully sorted array. Write `maxSortedChunks(values)`.
- **Input:** `values`, a permutation of `0` to `n - 1`.
- **Output:** The largest number of chunks.
- **Constraints:** `0 <= values.length <= 10000`.
- **Example:**

  ```text
  Input:  maxSortedChunks([1, 0, 2, 3, 4])
  Output: 4
  Input:  maxSortedChunks([4, 3, 2, 1, 0])
  Output: 1
  ```

- **Explanation:** In the first array the chunks are `[1, 0]`, `[2]`, `[3]`, `[4]`. In the second, the 4 at the front must travel to the end, so nothing can be cut.
- **Hints:**
  - **Hint 1:** After the first `i + 1` items, which values must they contain to be cut off here?
  - **Hint 2:** They must be exactly `0 .. i`. Then the largest of them equals `i`.
  - **Hint 3:** Track `biggest = max(biggest, values[i])`; when `biggest === i`, count a chunk.
- **Starter code:**

  ```js
  function maxSortedChunks(values) {
    // TODO: count the cut points where the running maximum equals the index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Remove k Digits

- **Difficulty:** Intermediate
- **Concepts:** greedy with a stack, removing a larger digit before a smaller one
- **Problem description:** Given a string of digits, remove exactly `k` digits so the remaining number is as small as possible. Write `smallestAfterRemoving(digits, k)` that returns it as a string without leading zeros (return `'0'` if nothing is left). When a digit is bigger than the one right after it, deleting it makes the number smaller.
- **Input:** `digits`, a string of `'0'` to `'9'`; `k`, a whole number with `0 <= k <= digits.length`.
- **Output:** A string.
- **Constraints:** `0 <= digits.length <= 10000`.
- **Example:**

  ```text
  Input:  smallestAfterRemoving('1432219', 3)
  Output: '1219'
  Input:  smallestAfterRemoving('10200', 1)
  Output: '200'
  Input:  smallestAfterRemoving('10', 2)
  Output: '0'
  ```

- **Explanation:** In `1432219` remove 4, 3 and 2 (each is larger than its next digit), leaving 1219. In `10200` removing the 1 gives `0200`, which is `200` without the leading zero.
- **Hints:**
  - **Hint 1:** The leftmost digit that is bigger than its right neighbour is the best one to delete.
  - **Hint 2:** Keep kept digits in an array used as a stack; before pushing a digit, pop larger digits while you still may delete.
  - **Hint 3:** After the loop, drop `k` more digits from the end, then strip leading zeros; empty means `'0'`.
- **Starter code:**

  ```js
  function smallestAfterRemoving(digits, k) {
    // TODO: use a stack to delete k digits, then clean up leading zeros
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Fair Rewards

- **Difficulty:** Intermediate
- **Concepts:** two passes, local neighbour rules
- **Problem description:** Children stand in a line with a rating each. Every child gets at least one reward, and a child with a **higher rating than a neighbour** must get more rewards than that neighbour. Write `minimumRewards(ratings)` that returns the fewest rewards in total.
- **Input:** `ratings`, an array of numbers.
- **Output:** The smallest total number of rewards.
- **Constraints:** `0 <= ratings.length <= 10000`.
- **Example:**

  ```text
  Input:  minimumRewards([1, 0, 2])
  Output: 5
  Input:  minimumRewards([1, 2, 2])
  Output: 4
  ```

- **Explanation:** `[1, 0, 2]` gets `2, 1, 2`. In `[1, 2, 2]` the last two are equal, so rewards `1, 2, 1` work: equal ratings do not force more.
- **Hints:**
  - **Hint 1:** First satisfy only the left neighbour, then only the right neighbour.
  - **Hint 2:** Start everyone at 1. Left to right: if a child beats the previous one, give one more than the previous.
  - **Hint 3:** Then right to left: if a child beats the next one, rewards = max(current, next + 1). Add everything.
- **Starter code:**

  ```js
  function minimumRewards(ratings) {
    // TODO: fix the left-neighbour rule, then the right-neighbour rule, then add up
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Job Sequencing With Deadlines

- **Difficulty:** Intermediate
- **Concepts:** highest profit first, latest free slot
- **Problem description:** Each job takes exactly one time unit and has `[deadline, profit]`. Time units are numbered 1, 2, 3, ...; a job with deadline `d` must run in unit `d` or earlier, and each unit holds one job. Write `maxDeadlineProfit(jobs)` that returns the largest total profit. Consider jobs by profit, highest first, and put each in the **latest** free unit before its deadline, which keeps the early units open.
- **Input:** `jobs`, an array of `[deadline, profit]`, deadlines 1 or more, profits 0 or more.
- **Output:** The largest total profit.
- **Constraints:** `0 <= jobs.length <= 1000`.
- **Example:**

  ```text
  Input:  maxDeadlineProfit([[2, 100], [1, 19], [2, 27], [1, 25], [3, 15]])
  Output: 142
  Input:  maxDeadlineProfit([[1, 5], [1, 9]])
  Output: 9
  ```

- **Explanation:** Profit 100 goes into unit 2, 27 into unit 1, then 25 and 19 find no free unit by deadline 1, and 15 takes unit 3: `100 + 27 + 15 = 142`.
- **Hints:**
  - **Hint 1:** A job with a late deadline is flexible; one with an early deadline is not.
  - **Hint 2:** Keep an array `slots` of booleans, indexed by time unit.
  - **Hint 3:** Sort by profit descending; for each job, scan units from `min(deadline, n)` down to 1; take the first free one and add the profit.
- **Starter code:**

  ```js
  function maxDeadlineProfit(jobs) {
    // TODO: place jobs by profit into the latest free slot before their deadline
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Huffman Encoded Length

- **Difficulty:** Intermediate
- **Concepts:** Huffman merging, frequency counting
- **Problem description:** Huffman coding gives each letter a bit code: frequent letters get short codes, and no code starts another. The total number of bits for a text equals the sum of all merge costs when you repeatedly merge the two smallest letter counts. Write `huffmanBitLength(text)` that returns the total bits of the Huffman-coded text. If the text has one distinct letter, each letter takes 1 bit.
- **Input:** `text`, a string.
- **Output:** The total number of bits.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  huffmanBitLength('aabbbc')
  Output: 9
  Input:  huffmanBitLength('aaaa')
  Output: 4
  ```

- **Explanation:** The counts are a:2, b:3, c:1. Merge 1 + 2 = 3 (cost 3), then 3 + 3 = 6 (cost 6): total 9. Codes: b gets 1 bit, a and c get 2 bits each, so `3*1 + 2*2 + 1*2 = 9`.
- **Hints:**
  - **Hint 1:** First count each letter.
  - **Hint 2:** Then merge like Problem 29 with the counts as the "stick lengths".
  - **Hint 3:** Handle empty text (0) and one distinct letter (`text.length`) before merging.
- **Starter code:**

  ```js
  function huffmanBitLength(text) {
    // TODO: count letters, then merge the two smallest counts until one is left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Valid Brackets With Wildcards

- **Difficulty:** Intermediate
- **Concepts:** range of possibilities, early failure
- **Problem description:** A string contains `'('`, `')'` and `'*'`. Each `'*'` can be treated as `'('`, `')'` or an empty string. Write `balancedWithWildcards(text)` that returns `true` if some choice for the stars makes the brackets balanced (every `)` has an earlier unmatched `(`, and none remain open at the end). Keep two numbers: the **fewest** and the **most** open brackets still possible.
- **Input:** `text`, a string of `'('`, `')'` and `'*'`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  balancedWithWildcards('(*))')
  Output: true
  Input:  balancedWithWildcards('(((*)')
  Output: false
  ```

- **Explanation:** In `(*))` treat the star as `(`: the string becomes `(())`, which is balanced. In `(((*)` at best one `)` and one star close two of three opens, leaving one open.
- **Hints:**
  - **Hint 1:** A star adds uncertainty: it could raise or lower the count of open brackets.
  - **Hint 2:** `low` is the fewest opens possible so far, `high` the most. Keep `low` at 0 or more.
  - **Hint 3:** `(`: both +1. `)`: both -1. `*`: low -1, high +1. If `high` goes below 0 return false; set `low = max(low, 0)`. Answer is `low === 0`.
- **Starter code:**

  ```js
  function balancedWithWildcards(text) {
    // TODO: track the lowest and highest possible number of open brackets
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Rebuild the Queue

- **Difficulty:** Intermediate
- **Concepts:** sort then insert by position
- **Problem description:** A queue was scrambled. Each person is `[height, inFront]`, where `inFront` is how many people **in front of them** are at least as tall. Write `rebuildQueue(people)` that returns the original queue as an array of the same pairs. Place the tallest people first: later, shorter people never change how many taller people stand in front of the earlier ones.
- **Input:** `people`, an array of `[height, inFront]` for a valid queue.
- **Output:** The reconstructed queue.
- **Constraints:** `0 <= people.length <= 2000`. Do not change the caller's array.
- **Example:**

  ```text
  Input:  rebuildQueue([[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]])
  Output: [[5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]]
  Input:  rebuildQueue([[3, 0]])
  Output: [[3, 0]]
  ```

- **Explanation:** The tall people `[7,0]` and `[7,1]` form the start of the building order. The shorter `[6,1]` goes to position 1, and so on.
- **Hints:**
  - **Hint 1:** Whom does a short person count? Only people at least as tall.
  - **Hint 2:** Sort by height descending and, for equal heights, by `inFront` ascending.
  - **Hint 3:** For each person in that order, insert into the result at index `inFront` using `splice(index, 0, person)`.
- **Starter code:**

  ```js
  function rebuildQueue(people) {
    // TODO: sort tallest first, then insert each person at index inFront
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Longest Wiggle

- **Difficulty:** Intermediate
- **Concepts:** counting turning points, subsequence
- **Problem description:** A **wiggle** sequence has differences between neighbouring items that strictly alternate between positive and negative. Write `wiggleLength(numbers)` that returns the length of the longest wiggle **subsequence** (items kept in order, others deleted). Keep one item from each climb or fall: only the turning points matter.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** The length of the longest wiggle subsequence.
- **Constraints:** `0 <= numbers.length <= 10000`; one item counts as a wiggle, an empty array has length 0.
- **Example:**

  ```text
  Input:  wiggleLength([1, 7, 4, 9, 2, 5])
  Output: 6
  Input:  wiggleLength([1, 17, 5, 10, 13, 15, 10, 5, 16, 8])
  Output: 7
  ```

- **Explanation:** The first array already wiggles: +6, -3, +5, -7, +3. In the second, the climb `5, 10, 13, 15` counts once and the fall `15, 10, 5` once.
- **Hints:**
  - **Hint 1:** A long climb is worth the same as a single step up.
  - **Hint 2:** Remember the direction of the last counted step.
  - **Hint 3:** Start with length 1 and `previousDiff = 0`. For each neighbour difference: if it is positive after a non-positive one (or negative after a non-negative one), add 1 and store it.
- **Starter code:**

  ```js
  function wiggleLength(numbers) {
    // TODO: count the direction changes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Increasing Triplet Exists

- **Difficulty:** Intermediate
- **Concepts:** two smallest-so-far values, one pass
- **Problem description:** Write `hasIncreasingTriplet(numbers)` that returns `true` when there are three positions `i < j < k` with `numbers[i] < numbers[j] < numbers[k]` (not necessarily neighbours). Do it in one pass with two variables: the smallest value seen, and the smallest value that has a smaller value before it.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  hasIncreasingTriplet([2, 1, 5, 0, 4, 6])
  Output: true
  Input:  hasIncreasingTriplet([5, 4, 3, 2, 1])
  Output: false
  ```

- **Explanation:** `1, 4, 6` (or `2, 5, 6`) is an increasing triplet. A strictly falling list has none.
- **Hints:**
  - **Hint 1:** If you hold the best pair "small then bigger", any number above the pair's top completes a triplet.
  - **Hint 2:** Keep `first` (smallest so far) and `second` (smallest top of a rising pair), both starting at `Infinity`.
  - **Hint 3:** For each number: if it is `<= first`, it becomes `first`; else if `<= second`, it becomes `second`; else return `true`.
- **Starter code:**

  ```js
  function hasIncreasingTriplet(numbers) {
    // TODO: keep first and second and look for a number above both
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Cover the Time Span

- **Difficulty:** Medium
- **Concepts:** interval cover, furthest end among usable clips
- **Problem description:** A recording must cover the whole time span from 0 to `span`. You have clips `[start, end]`; clips may overlap and may be cut anywhere, so a clip covers every moment from `start` to `end`. Write `fewestClipsToCover(clips, span)` that returns the fewest clips whose union covers `[0, span]`, or `-1` if that is impossible. A span of 0 needs no clips.
- **Input:** `clips`, an array of `[start, end]` with `0 <= start < end`; `span`, a whole number 0 or more.
- **Output:** The fewest clips, or `-1`.
- **Constraints:** `0 <= clips.length <= 10000`.
- **Example:**

  ```text
  Input:  fewestClipsToCover([[0, 2], [4, 6], [8, 10], [1, 9], [1, 5], [5, 9]], 10)
  Output: 3
  Input:  fewestClipsToCover([[0, 1], [1, 2]], 5)
  Output: -1
  ```

- **Explanation:** Use `[0,2]`, then `[1,9]` (starts inside what is covered, reaches furthest), then `[8,10]`.
- **Hints:**
  - **Hint 1:** Covered so far is `[0, currentEnd]`. Which clips could extend it?
  - **Hint 2:** Only clips that start at or before `currentEnd`. Among them, pick the one that ends the furthest.
  - **Hint 3:** Sort by start. While `currentEnd < span`: scan clips with `start <= currentEnd` to find `farthest`; if `farthest` did not exceed `currentEnd` return -1; count a clip and set `currentEnd = farthest`.
- **Starter code:**

  ```js
  function fewestClipsToCover(clips, span) {
    // TODO: repeatedly extend the covered range with the furthest-reaching usable clip
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Weighted Talks: Greedy Fails

- **Difficulty:** Medium
- **Concepts:** counterexample, brute force, activity selection with weights
- **Problem description:** Now every talk has a weight (its importance): `[start, end, weight]`. The goal changes to the largest **total weight** of non-overlapping talks (touching is allowed). The old rule "earliest end first" ignores weights. Write `weightedGreedyVsBest(talks)` that returns an object `{ greedy, best }`: `greedy` is the total weight chosen by the earliest-end rule, and `best` is the true largest total weight, found by trying every choice with recursion (take a talk or skip it).
- **Input:** `talks`, an array of `[start, end, weight]` with `start < end`.
- **Output:** An object with the numbers `greedy` and `best`.
- **Constraints:** `0 <= talks.length <= 15`.
- **Example:**

  ```text
  Input:  weightedGreedyVsBest([[1, 10, 100], [1, 3, 1], [4, 6, 1]])
  Output: { greedy: 2, best: 100 }
  Input:  weightedGreedyVsBest([[1, 2, 5], [2, 3, 5]])
  Output: { greedy: 10, best: 10 }
  ```

- **Explanation:** Earliest end takes the two small talks (weight 2) and then cannot fit the big one, which alone weighs 100. In the second example the rule happens to be right.
- **Hints:**
  - **Hint 1:** First write the greedy total by the lesson's scan, adding weights.
  - **Hint 2:** For the best total, sort by start and recurse on `(index, lastEnd)`.
  - **Hint 3:** best(index, lastEnd): if no talks remain return 0; result = best(index + 1, lastEnd) (skip); if the talk starts at or after lastEnd, also try weight + best(index + 1, its end); return the larger.
- **Starter code:**

  ```js
  function weightedGreedyVsBest(talks) {
    // TODO: return { greedy, best } using the earliest-end rule and a recursive check
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Ratio Greedy Fails for Packing

- **Difficulty:** Medium
- **Concepts:** counterexample, 0/1 packing, brute force
- **Problem description:** In Problem 27 items could be split, and best value per kilogram was optimal. Now items are **whole or nothing**. Write `knapsackGreedyVsBest(items, capacity)` returning `{ greedy, best }`. `greedy` sorts by value per weight (largest first) and takes each item that still fits whole. `best` is the largest total value over all subsets that fit, found by recursion.
- **Input:** `items`, an array of `[value, weight]` with weight above 0; `capacity`, a whole number 0 or more.
- **Output:** An object with the numbers `greedy` and `best`.
- **Constraints:** `0 <= items.length <= 15`.
- **Example:**

  ```text
  Input:  knapsackGreedyVsBest([[60, 10], [100, 20], [120, 30]], 50)
  Output: { greedy: 160, best: 220 }
  Input:  knapsackGreedyVsBest([[10, 5]], 5)
  Output: { greedy: 10, best: 10 }
  ```

- **Explanation:** Greedy takes the items of weight 10 and 20 (value 160); the last one (weight 30) no longer fits in the 20 kg left. The better choice is the items of weight 20 and 30 for 220.
- **Hints:**
  - **Hint 1:** Why did splitting items make ratio-greedy safe?
  - **Hint 2:** With whole items, a leftover gap can stay empty and wasted.
  - **Hint 3:** best(index, room): if no items remain return 0; result = best(index + 1, room) (skip); if weight <= room also try value + best(index + 1, room - weight); return the larger.
- **Starter code:**

  ```js
  function knapsackGreedyVsBest(items, capacity) {
    // TODO: return { greedy, best } for the ratio rule and the exhaustive answer
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Most Courses Before Deadlines

- **Difficulty:** Medium
- **Concepts:** earliest deadline, replace the longest choice
- **Problem description:** Each course is `[duration, lastDay]`. You take courses one after another starting on day 0, a course must be finished by its `lastDay`, and you take each course at most once. Write `mostCourses(courses)` that returns the largest number of courses you can finish. Go through courses by deadline; add each one, and if the total time passes its deadline, drop the **longest** course taken so far (possibly the new one).
- **Input:** `courses`, an array of `[duration, lastDay]`, whole numbers 1 or more.
- **Output:** The most courses that can be taken.
- **Constraints:** `0 <= courses.length <= 1000`.
- **Example:**

  ```text
  Input:  mostCourses([[100, 200], [200, 1300], [1000, 1250], [2000, 3200]])
  Output: 3
  Input:  mostCourses([[3, 2], [4, 3]])
  Output: 0
  ```

- **Explanation:** In the first example the best choice is the courses of 100, 1000 and 200 days. Adding the 2000-day course breaks its deadline, so the longest taken one (the 2000) is dropped again.
- **Hints:**
  - **Hint 1:** Courses with early deadlines must come early, so go in deadline order.
  - **Hint 2:** If the schedule is too long, remove one course. Which removal frees the most time?
  - **Hint 3:** Keep a list of taken durations and their `total`. After adding a course, if `total > lastDay`, find the largest duration in the list, remove it and subtract it.
- **Starter code:**

  ```js
  function mostCourses(courses) {
    // TODO: take courses by deadline, dropping the longest one when time runs out
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Unique Frequencies by Deletion

- **Difficulty:** Medium
- **Concepts:** counting, lower duplicates as little as possible
- **Problem description:** Delete the fewest characters from a string so that no two different letters appear the same number of times (a letter deleted completely counts as 0 and may repeat). Write `deletionsForUniqueCounts(text)`.
- **Input:** `text`, a string of lowercase letters.
- **Output:** The fewest deletions.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  deletionsForUniqueCounts('aaabbbcc')
  Output: 2
  Input:  deletionsForUniqueCounts('aab')
  Output: 0
  ```

- **Explanation:** The counts are 3, 3, 2. Lower the second 3 to 2 (one deletion), which collides with the 2; lower that one to 1 (one more deletion). Total 2.
- **Hints:**
  - **Hint 1:** Count the letters, then look only at the counts.
  - **Hint 2:** Handle the biggest count first; each next count must be lower than the previous allowed count.
  - **Hint 3:** Sort counts descending; cap = Infinity; for each count: use = min(count, cap); deletions += count - use; cap = max(use - 1, 0).
- **Starter code:**

  ```js
  function deletionsForUniqueCounts(text) {
    // TODO: count letters, then lower clashing counts by the least possible
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Smallest Distinct Subsequence

- **Difficulty:** Medium
- **Concepts:** last-seen table, stack, dictionary order
- **Problem description:** Among all strings that contain each distinct letter of `text` exactly once and keep the letters in the order they appear in `text` (a subsequence), return the one that comes first in dictionary order. Write `smallestDistinctSubsequence(text)`.
- **Input:** `text`, a string of lowercase letters.
- **Output:** The dictionary-smallest such string.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  smallestDistinctSubsequence('bcabc')
  Output: 'abc'
  Input:  smallestDistinctSubsequence('cbacdcbc')
  Output: 'acdb'
  ```

- **Explanation:** In `cbacdcbc` the result `acdb` is the smallest arrangement in which every letter is kept once and in original order.
- **Hints:**
  - **Hint 1:** A bigger letter just before a smaller one is a candidate for removal, but only if it appears again later.
  - **Hint 2:** Store each letter's last index first. Keep a stack and an "already kept" flag per letter.
  - **Hint 3:** For each letter not yet kept: while the stack top is bigger and its last index is after the current index, pop it and unmark it; then push the letter and mark it.
- **Starter code:**

  ```js
  function smallestDistinctSubsequence(text) {
    // TODO: build the answer with a stack, popping bigger letters that appear again later
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Largest Non-Decreasing Number

- **Difficulty:** Medium
- **Concepts:** lower a digit, fill with nines
- **Problem description:** A number is **non-decreasing** if its digits never go down from left to right (`1334` yes, `332` no). Write `largestNonDecreasing(limit)` that returns the largest non-decreasing number that is at most `limit`.
- **Input:** `limit`, a whole number from 0 to 999999999.
- **Output:** The largest non-decreasing number at most `limit`.
- **Constraints:** Return the number itself if it already qualifies.
- **Example:**

  ```text
  Input:  largestNonDecreasing(332)
  Output: 299
  Input:  largestNonDecreasing(1234)
  Output: 1234
  ```

- **Explanation:** In `332` the digit 3 is followed by a smaller one. Lower the first 3 to 2 and fill what follows with 9s: `299`.
- **Hints:**
  - **Hint 1:** Find a place where a digit is bigger than the next one.
  - **Hint 2:** Lowering that digit by one and making everything after it 9 gives the biggest repair.
  - **Hint 3:** Scan from right to left; whenever `digits[i - 1] > digits[i]`, decrease `digits[i - 1]` and remember `marker = i`. Finally set every digit from `marker` on to 9.
- **Starter code:**

  ```js
  function largestNonDecreasing(limit) {
    // TODO: lower the digit before each drop, then fill the tail with nines
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Hands of Consecutive Cards

- **Difficulty:** Medium
- **Concepts:** smallest value starts a group, counting
- **Problem description:** You hold cards with whole-number values. Can you split all cards into groups of exactly `groupSize` cards whose values are consecutive (such as 4, 5, 6)? Write `canFormHands(cards, groupSize)`. The smallest remaining card can only be the **lowest** card of its group, so it must start a group.
- **Input:** `cards`, an array of whole numbers; `groupSize`, a whole number 1 or more.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= cards.length <= 10000`. An empty hand is `true`.
- **Example:**

  ```text
  Input:  canFormHands([1, 2, 3, 6, 2, 3, 4, 7, 8], 3)
  Output: true
  Input:  canFormHands([1, 2, 3, 4, 5], 4)
  Output: false
  ```

- **Explanation:** The groups are `1,2,3`, `2,3,4` and `6,7,8`. Five cards cannot be split into groups of four.
- **Hints:**
  - **Hint 1:** If the card count is not a multiple of `groupSize`, the answer is `false`.
  - **Hint 2:** Count each value in a `Map`, and go through the distinct values in ascending order.
  - **Hint 3:** For a value with count `c > 0`, every value from `v` to `v + groupSize - 1` needs at least `c` cards; subtract `c` from each, or return false.
- **Starter code:**

  ```js
  function canFormHands(cards, groupSize) {
    // TODO: start a group at the smallest card that remains
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Check the Exchange by Brute Force

- **Difficulty:** Medium
- **Concepts:** verifying an exchange argument, permutations by recursion
- **Problem description:** Problem 14 claims that "shortest job first" gives the smallest total waiting time. Check it. Write `compareOrders(durations)` that returns the array `[greedyTotal, bestTotal]`: `greedyTotal` is the total waiting time with jobs sorted by duration, and `bestTotal` is the smallest total over **every** possible order, found by recursion that places each unused job next in turn. If the claim is true, the two numbers are always equal.
- **Input:** `durations`, an array of whole numbers 1 or more.
- **Output:** An array of two numbers `[greedyTotal, bestTotal]`.
- **Constraints:** `0 <= durations.length <= 8`.
- **Example:**

  ```text
  Input:  compareOrders([3, 1, 2])
  Output: [4, 4]
  Input:  compareOrders([4])
  Output: [0, 0]
  ```

- **Explanation:** Of the six orders of `[3, 1, 2]`, the totals are 4, 5, 5, 7, 7 and 8. The best, 4, is the sorted order.
- **Hints:**
  - **Hint 1:** The waiting time of a job is the sum of the durations placed before it.
  - **Hint 2:** Track which jobs are used, the current clock and the total so far.
  - **Hint 3:** place(clock, total, used): if every job is used, return total; otherwise try each unused job: next = place(clock + duration, total + clock, with that job used), keep the smallest.
- **Starter code:**

  ```js
  function compareOrders(durations) {
    // TODO: return [shortest-first total, smallest total over every order]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Stress Test a Greedy Rule

- **Difficulty:** Medium
- **Concepts:** counterexample search, functions as arguments
- **Problem description:** Write `firstCounterexample(rule, best, inputs)` that tests a greedy `rule` against a trusted slow `best` function. Both take **one argument** (an input) and return a number. Go through `inputs` in order and return the first input for which `rule(input)` and `best(input)` differ, or `null` if they agree everywhere. This is the stress test of the lesson, packaged as a reusable tool.
- **Input:** `rule` and `best`, functions; `inputs`, an array of test inputs of any kind.
- **Output:** The first disagreeing input, or `null`.
- **Constraints:** `0 <= inputs.length <= 1000`. Compare results with `!==`.
- **Example:**

  ```text
  Input:  firstCounterexample(n => n * 2, n => n + n, [1, 2, 3])
  Output: null
  Input:  firstCounterexample(n => n * n, n => n * 2, [0, 1, 2, 3])
  Output: 1
  ```

- **Explanation:** Doubling two ways always agrees. Squaring and doubling agree at 0 and 2 but differ at 1 (1 versus 2), so 1 is returned.
- **Hints:**
  - **Hint 1:** Functions can be passed as arguments and called like any other function.
  - **Hint 2:** Loop through the inputs and compare the two answers.
  - **Hint 3:** for each input: if rule(input) !== best(input), return input. After the loop return null.
- **Starter code:**

  ```js
  function firstCounterexample(rule, best, inputs) {
    // TODO: return the first input where rule and best disagree, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I attempted every problem before reading its solution.
- [ ] I can say the greedy rule and the reason it is safe for the interval, reach, scheduling and merging problems.
- [ ] I can build a counterexample against a wrong rule (Problems 08, 15, 42, 43).
- [ ] I can write activity selection, jump game and gas station from memory.
- [ ] I can compare a greedy function with a brute force on small inputs (Problems 49 and 50).

## Solutions and Explanations

### Solution 01: Pick the Best k Prizes

```js
const assert = require('node:assert/strict');

function bestKTotal(values, k) {
  const largestFirst = [...values].sort((a, b) => b - a);
  let total = 0;
  for (let index = 0; index < k && index < largestFirst.length; index += 1) {
    total += largestFirst[index];
  }
  return total;
}

assert.equal(bestKTotal([4, 9, 1, 7], 2), 16);
assert.equal(bestKTotal([5, 3], 5), 8);
assert.equal(bestKTotal([], 3), 0);
const original = [1, 2, 3];
assert.equal(bestKTotal(original, 0), 0); // additional test
assert.deepEqual(original, [1, 2, 3]);
console.log('Solution 01: all tests passed');
```

**Approach:** Every prize counts independently, so the best `k` prizes are the `k` largest. Taking the largest one first can never hurt: any other choice of `k` prizes can swap a smaller prize for a larger unused one without lowering the total. We sort a copy and add the first `k`.

**Dry run:** `[4, 9, 1, 7]`, `k = 2`, sorted `[9, 7, 4, 1]`.

| index | value | total |
|---|---|---|
| start | | 0 |
| 0 | 9 | 9 |
| 1 | 7 | 16 |
| 2 | stop, `index < k` is false | 16 |

**Time complexity:** O(n log n), `n` the number of prizes (the sort).

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** `k = 0` or an empty array gives 0; `k` above the length takes all.

**Additional test:** `bestKTotal([1, 2, 3], 0)` is `0`, and the original array is unchanged.

### Solution 02: Nearest Stop First

```js
const assert = require('node:assert/strict');

function nearestStopRoute(positions, start) {
  const visited = positions.map(() => false);
  const route = [];
  let current = start;
  for (let step = 0; step < positions.length; step += 1) {
    let bestIndex = -1;
    for (let index = 0; index < positions.length; index += 1) {
      if (visited[index]) {
        continue;
      }
      if (bestIndex === -1) {
        bestIndex = index;
        continue;
      }
      const distance = Math.abs(positions[index] - current);
      const bestDistance = Math.abs(positions[bestIndex] - current);
      if (distance < bestDistance || (distance === bestDistance && positions[index] < positions[bestIndex])) {
        bestIndex = index;
      }
    }
    visited[bestIndex] = true;
    current = positions[bestIndex];
    route.push(current);
  }
  return route;
}

assert.deepEqual(nearestStopRoute([2, 9, 4, 12], 5), [4, 2, 9, 12]);
assert.deepEqual(nearestStopRoute([1, 5], 3), [1, 5]);
assert.deepEqual(nearestStopRoute([], 3), []);
assert.deepEqual(nearestStopRoute([10, 0, 7], 8), [7, 10, 0]); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** Each step scans every unvisited stop, keeps the nearest (smaller position on a tie), marks it visited and moves there. The choice depends only on the current position.

**Dry run:** `[2, 9, 4, 12]`, start 5.

| step | current | distances of unvisited | chosen |
|---|---|---|---|
| 0 | 5 | 2:3, 9:4, 4:1, 12:7 | 4 |
| 1 | 4 | 2:2, 9:5, 12:8 | 2 |
| 2 | 2 | 9:7, 12:10 | 9 |
| 3 | 9 | 12:3 | 12 |

**Time complexity:** O(n²), `n` stops: `n` rounds, each scanning `n` stops.

**Space complexity:** O(n) auxiliary for `visited` and the route.

**Edge cases:** No stops gives an empty route. Nearest-first is not always the shortest overall walk, only the rule asked for.

**Additional test:** `nearestStopRoute([10, 0, 7], 8)` is `[7, 10, 0]`.

### Solution 03: Lemonade Stand Change

```js
const assert = require('node:assert/strict');

function canMakeChange(bills) {
  let fives = 0;
  let tens = 0;
  for (let index = 0; index < bills.length; index += 1) {
    const bill = bills[index];
    if (bill === 5) {
      fives += 1;
    } else if (bill === 10) {
      if (fives === 0) {
        return false;
      }
      fives -= 1;
      tens += 1;
    } else if (tens > 0 && fives > 0) {
      tens -= 1; // 15 back as 10 + 5, which keeps the flexible 5s
      fives -= 1;
    } else if (fives >= 3) {
      fives -= 3;
    } else {
      return false;
    }
  }
  return true;
}

assert.equal(canMakeChange([5, 5, 5, 10, 20]), true);
assert.equal(canMakeChange([5, 5, 10, 10, 20]), false);
assert.equal(canMakeChange([]), true);
assert.equal(canMakeChange([5, 5, 5, 20, 10]), false); // additional test: the 20 used up the 5s
console.log('Solution 03: all tests passed');
```

**Approach:** Change for 10 must be a 5. Change for 20 is 15: either `10 + 5` or `5 + 5 + 5`. A 10 can only help with 20s, but 5s help with both, so spend the 10 first. This is the greedy choice: keep the more useful bills.

**Dry run:** `[5, 5, 10, 10, 20]`.

| bill | action | fives | tens |
|---|---|---|---|
| 5 | keep | 1 | 0 |
| 5 | keep | 2 | 0 |
| 10 | give a 5 | 1 | 1 |
| 10 | give a 5 | 0 | 2 |
| 20 | needs 15: no five | return `false` | |

**Time complexity:** O(n), `n` customers.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty queue is `true`. A first customer paying 10 or 20 fails.

**Additional test:** `canMakeChange([5, 5, 5, 20, 10])` is `false`: the 20 takes three 5s and the 10 has no 5 left.

### Solution 04: Collect Every Rise

```js
const assert = require('node:assert/strict');

function totalOfRises(prices) {
  let total = 0;
  for (let index = 1; index < prices.length; index += 1) {
    const gain = prices[index] - prices[index - 1];
    if (gain > 0) {
      total += gain;
    }
  }
  return total;
}

assert.equal(totalOfRises([7, 1, 5, 3, 6, 4]), 7);
assert.equal(totalOfRises([5, 4, 3]), 0);
assert.equal(totalOfRises([3]), 0);
assert.equal(totalOfRises([1, 2, 3, 4]), 3); // additional test: one long climb
console.log('Solution 04: all tests passed');
```

**Approach:** A climb from 1 to 6 earns `6 - 1`, which equals the sum of the daily rises along the way. Selling and buying again on the same day costs nothing, so we can cut a climb into days. Falls earn nothing and are skipped.

**Dry run:** `[7, 1, 5, 3, 6, 4]`.

| index | gain | total |
|---|---|---|
| 1 | -6 | 0 |
| 2 | 4 | 4 |
| 3 | -2 | 4 |
| 4 | 3 | 7 |
| 5 | -2 | 7 |

**Time complexity:** O(n), `n` days.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two days gives 0; steadily falling prices give 0.

**Additional test:** `totalOfRises([1, 2, 3, 4])` is `3`.

### Solution 05: Split Into Balanced Pieces

```js
const assert = require('node:assert/strict');

function countBalancedPieces(text) {
  let balance = 0;
  let pieces = 0;
  for (let index = 0; index < text.length; index += 1) {
    if (text[index] === 'R') {
      balance += 1;
    } else {
      balance -= 1;
    }
    if (balance === 0) {
      pieces += 1; // the text since the last cut is balanced, so cut here
    }
  }
  return pieces;
}

assert.equal(countBalancedPieces('RLRRLLRLRL'), 4);
assert.equal(countBalancedPieces('LLLLRRRR'), 1);
assert.equal(countBalancedPieces(''), 0);
assert.equal(countBalancedPieces('LR'), 1); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** The balance goes up for `R` and down for `L`. Each time it returns to 0, everything since the previous cut is balanced. Cutting at the first such spot is safe: the remainder is balanced too, and waiting can only make pieces bigger, never more numerous.

**Dry run:** `'RLRRLLRLRL'`.

| index | char | balance | pieces |
|---|---|---|---|
| 0 | R | 1 | 0 |
| 1 | L | 0 | 1 |
| 2-3 | R R | 2 | 1 |
| 4-5 | L L | 0 | 2 |
| 6-7 | R L | 0 | 3 |
| 8-9 | R L | 0 | 4 |

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty text has 0 pieces; one big balanced block gives 1.

**Additional test:** `countBalancedPieces('LR')` is `1`.

### Solution 06: Plant Flowers in Gaps

```js
const assert = require('node:assert/strict');

function canPlantFlowers(bed, count) {
  const spots = [...bed];
  let planted = 0;
  for (let index = 0; index < spots.length; index += 1) {
    const leftEmpty = index === 0 || spots[index - 1] === 0;
    const rightEmpty = index === spots.length - 1 || spots[index + 1] === 0;
    if (spots[index] === 0 && leftEmpty && rightEmpty) {
      spots[index] = 1;
      planted += 1;
    }
  }
  return planted >= count;
}

assert.equal(canPlantFlowers([1, 0, 0, 0, 1], 1), true);
assert.equal(canPlantFlowers([1, 0, 0, 0, 1], 2), false);
assert.equal(canPlantFlowers([0, 0, 0], 2), true);
assert.equal(canPlantFlowers([], 0), true); // additional test
const bed = [0, 0];
canPlantFlowers(bed, 1);
assert.deepEqual(bed, [0, 0]);
console.log('Solution 06: all tests passed');
```

**Approach:** Planting at the first safe spot from the left leaves the most room to the right: moving a flower later in a gap never makes room for an extra one. We plant on a copy so later spots see the new flowers, and compare the number planted with `count`.

**Dry run:** `[0, 0, 0]`.

| index | left empty | right empty | action | planted |
|---|---|---|---|---|
| 0 | yes (edge) | yes | plant | 1 |
| 1 | no (spot 0 is 1) | yes | skip | 1 |
| 2 | yes (spot 1 is 0) | yes (edge) | plant | 2 |

**Time complexity:** O(n), `n` the bed length.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** Empty bed with `count = 0` is `true`; end spots count a missing neighbour as empty.

**Additional test:** `canPlantFlowers([], 0)` is `true`; the caller's array is unchanged.

### Solution 07: Talks Sorted by End Time

```js
const assert = require('node:assert/strict');

function countSortedTalks(talks) {
  let lastEnd = -Infinity;
  let count = 0;
  for (let index = 0; index < talks.length; index += 1) {
    if (talks[index][0] >= lastEnd) {
      count += 1;
      lastEnd = talks[index][1];
    }
  }
  return count;
}

assert.equal(countSortedTalks([[1, 3], [2, 4], [3, 6], [5, 8]]), 2);
assert.equal(countSortedTalks([[0, 1], [1, 2], [2, 3]]), 3);
assert.equal(countSortedTalks([]), 0);
assert.equal(countSortedTalks([[0, 9]]), 1); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** The talk that ends first leaves the most time for the rest, so it is always safe to choose it (exchange argument in the lesson). Because the list is sorted by end time, a single scan with `lastEnd` finds all choices.

**Dry run:** `[[1,3],[2,4],[3,6],[5,8]]`.

| talk | start >= lastEnd | action | lastEnd | count |
|---|---|---|---|---|
| `[1,3]` | 1 >= -Infinity | take | 3 | 1 |
| `[2,4]` | 2 >= 3 no | skip | 3 | 1 |
| `[3,6]` | 3 >= 3 yes | take | 6 | 2 |
| `[5,8]` | 5 >= 6 no | skip | 6 | 2 |

**Time complexity:** O(n), `n` talks (one scan).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No talks gives 0; touching talks are both taken because of `>=`.

**Additional test:** `countSortedTalks([[0, 9]])` is `1`.

### Solution 08: Greedy Triangle Walk

```js
const assert = require('node:assert/strict');

function greedyTriangleTotal(rows) {
  let position = 0;
  let total = rows[0][0];
  for (let row = 1; row < rows.length; row += 1) {
    if (rows[row][position + 1] > rows[row][position]) {
      position += 1;
    }
    total += rows[row][position];
  }
  return total;
}

assert.equal(greedyTriangleTotal([[1], [3, 2], [1, 1, 50]]), 5);
assert.equal(greedyTriangleTotal([[5]]), 5);
assert.equal(greedyTriangleTotal([[2], [4, 3]]), 6);
assert.equal(greedyTriangleTotal([[1], [2, 3], [1, 1, 100]]), 104); // additional test: greedy happens to win
console.log('Solution 08: all tests passed');
```

**Approach:** The walker looks only at the two numbers directly ahead. Taking the larger one looks best now, but it may lead to a corner where only small numbers remain. The example shows a total of 5 although 53 is possible, which makes this a counterexample: local choices were not safe here, because stepping onto 3 closed the door to the 50.

**Dry run:** `[[1], [3, 2], [1, 1, 50]]`.

| row | position before | compare | position after | total |
|---|---|---|---|---|
| 0 | 0 | start | 0 | 1 |
| 1 | 0 | 3 vs 2 | 0 | 4 |
| 2 | 0 | 1 vs 1 (not larger) | 0 | 5 |

**Time complexity:** O(r), `r` the number of rows.

**Space complexity:** O(1) auxiliary.

**Edge cases:** One row returns its only number. On a tie the position stays.

**Additional test:** `[[1], [2, 3], [1, 1, 100]]` gives `104`: greedy can be right on one input and wrong on another.

### Solution 09: Tank Never Negative

```js
const assert = require('node:assert/strict');

function canFinishFromStart(gas, cost) {
  let tank = 0;
  for (let index = 0; index < gas.length; index += 1) {
    tank += gas[index] - cost[index];
    if (tank < 0) {
      return false;
    }
  }
  return true;
}

assert.equal(canFinishFromStart([3, 1, 1], [1, 2, 2]), true);
assert.equal(canFinishFromStart([1, 2, 3], [3, 2, 2]), false);
assert.equal(canFinishFromStart([], []), true);
assert.equal(canFinishFromStart([0, 5], [0, 5]), true); // additional test: exactly zero is fine
console.log('Solution 09: all tests passed');
```

**Approach:** The tank after each leg is the running sum of `gas - cost`. The lap works from station 0 exactly when that running sum never falls below zero. This simulation is the building block for the full gas station problem (Problem 25).

**Dry run:** `gas = [1, 2, 3]`, `cost = [3, 2, 2]`.

| index | gas - cost | tank | verdict |
|---|---|---|---|
| 0 | -2 | -2 | negative: return `false` |

**Time complexity:** O(n), `n` stations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty input is `true`; a tank of exactly 0 is allowed.

**Additional test:** `canFinishFromStart([0, 5], [0, 5])` is `true`.

### Solution 10: Furthest Reach So Far

```js
const assert = require('node:assert/strict');

function reachTable(jumps) {
  const table = [];
  let best = 0;
  for (let index = 0; index < jumps.length; index += 1) {
    best = Math.max(best, index + jumps[index]);
    table.push(best);
  }
  return table;
}

assert.deepEqual(reachTable([2, 3, 1, 1, 4]), [2, 4, 4, 4, 8]);
assert.deepEqual(reachTable([0, 1]), [0, 2]);
assert.deepEqual(reachTable([]), []);
assert.deepEqual(reachTable([5, 0, 0]), [5, 5, 5]); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** A running maximum summarises the past in one number: no earlier square matters except through the furthest it reaches. That is the only memory the jump game needs.

**Dry run:** `[2, 3, 1, 1, 4]`.

| index | index + jumps[index] | best | table |
|---|---|---|---|
| 0 | 2 | 2 | 2 |
| 1 | 4 | 4 | 2, 4 |
| 2 | 3 | 4 | 2, 4, 4 |
| 3 | 4 | 4 | 2, 4, 4, 4 |
| 4 | 8 | 8 | 2, 4, 4, 4, 8 |

**Time complexity:** O(n), `n` squares.

**Space complexity:** O(n) auxiliary for the table, O(1) beyond the output.

**Edge cases:** Empty input gives an empty table.

**Additional test:** `reachTable([5, 0, 0])` is `[5, 5, 5]`.

### Solution 11: First Square You Cannot Reach

```js
const assert = require('node:assert/strict');

function firstUnreachable(jumps) {
  let furthest = 0;
  for (let index = 0; index < jumps.length; index += 1) {
    if (index > furthest) {
      return index;
    }
    furthest = Math.max(furthest, index + jumps[index]);
  }
  return -1;
}

assert.equal(firstUnreachable([2, 3, 1, 1, 4]), -1);
assert.equal(firstUnreachable([1, 0, 1, 1]), 2);
assert.equal(firstUnreachable([]), -1);
assert.equal(firstUnreachable([0, 5]), 1); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** `furthest` is the furthest square that any square we can stand on can reach. Reaching square `index` needs `index <= furthest`. The first index that breaks this is the first square we can never stand on, and every later square is unreachable too.

**Dry run:** `[1, 0, 1, 1]`.

| index | index > furthest? | index + jumps[index] | furthest |
|---|---|---|---|
| 0 | no | 1 | 1 |
| 1 | no | 1 | 1 |
| 2 | yes (2 > 1) | not computed | return 2 |

**Time complexity:** O(n), `n` squares.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty input gives `-1`; a zero at the start blocks square 1.

**Additional test:** `firstUnreachable([0, 5])` is `1`.

### Solution 12: Fix the Jump Check

```js
const assert = require('node:assert/strict');

function canReachEndFixed(jumps) {
  let furthest = 0;
  for (let index = 0; index < jumps.length; index += 1) {
    if (index > furthest) {
      return false;
    }
    furthest = Math.max(furthest, index + jumps[index]);
  }
  return true;
}

assert.equal(canReachEndFixed([3, 0, 0, 0]), true);
assert.equal(canReachEndFixed([1, 0, 1]), false);
assert.equal(canReachEndFixed([]), true);
assert.equal(canReachEndFixed([2, 3, 1, 1, 4]), true); // additional test
console.log('Solution 12: all tests passed');
```

**Approach:** The bug is the assignment `furthest = index + jumps[index]`. A later square with a small jump overwrites the larger reach of an earlier square, so reach can go down. Reach is a record of the best so far, so it must only grow: `Math.max`.

**Dry run:** `[3, 0, 0, 0]` with the fixed code (the buggy line would drop to 1 at index 1).

| index | index + jumps[index] | furthest (fixed) | furthest (buggy) |
|---|---|---|---|
| 0 | 3 | 3 | 3 |
| 1 | 1 | 3 | 1 |
| 2 | 2 | 3 | index 2 > 1: returns `false` (wrong) |
| 3 | 3 | 3 | not reached by the buggy code |

**Time complexity:** O(n), `n` squares.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty row is `true`; a single wall of 0 stops the walk only if nothing earlier reaches past it.

**Additional test:** `[2, 3, 1, 1, 4]` is `true`.

### Solution 13: Enough Gas in Total

```js
const assert = require('node:assert/strict');

function enoughGasOverall(gas, cost) {
  let surplus = 0;
  for (let index = 0; index < gas.length; index += 1) {
    surplus += gas[index] - cost[index];
  }
  return surplus >= 0;
}

assert.equal(enoughGasOverall([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), true);
assert.equal(enoughGasOverall([2, 3, 4], [3, 4, 3]), false);
assert.equal(enoughGasOverall([], []), true);
assert.equal(enoughGasOverall([5, 0], [0, 5]), true); // additional test: total fine, still needs the right start
console.log('Solution 13: all tests passed');
```

**Approach:** One lap burns every leg once and gathers every station once, so the order of stations does not change the total. If gas is below cost, no start can work. The converse needs more: with enough total, a start exists (Problem 25 finds it).

**Dry run:** `gas = [2, 3, 4]`, `cost = [3, 4, 3]`.

| index | gas - cost | surplus |
|---|---|---|
| 0 | -1 | -1 |
| 1 | -1 | -2 |
| 2 | 1 | -1 |

The final surplus is -1, so the answer is `false`.

**Time complexity:** O(n), `n` stations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty road has surplus 0, so `true`; equal totals are enough.

**Additional test:** `enoughGasOverall([5, 0], [0, 5])` is `true`.

### Solution 14: Shortest Job First Waiting

```js
const assert = require('node:assert/strict');

function totalWaitingTime(durations) {
  const shortestFirst = [...durations].sort((a, b) => a - b);
  let clock = 0;
  let total = 0;
  for (let index = 0; index < shortestFirst.length; index += 1) {
    total += clock; // this job waits until the clock reaches its start
    clock += shortestFirst[index];
  }
  return total;
}

assert.equal(totalWaitingTime([3, 1, 2]), 4);
assert.equal(totalWaitingTime([5]), 0);
assert.equal(totalWaitingTime([]), 0);
assert.equal(totalWaitingTime([5, 5, 5]), 15); // additional test
console.log('Solution 14: all tests passed');
```

**Approach:** Exchange argument. If a long job `L` runs right before a short job `S`, then `S` waits `L` minutes extra and `L` is not delayed by `S`. Swapping them makes `S` wait less by `L` and `L` wait more by `S`, and `S < L`, so the total drops. Repeating the swap sorts the jobs in ascending order.

**Dry run:** `[3, 1, 2]`, sorted `[1, 2, 3]`.

| job | clock before | total after | clock after |
|---|---|---|---|
| 1 | 0 | 0 | 1 |
| 2 | 1 | 1 | 3 |
| 3 | 3 | 4 | 6 |

**Time complexity:** O(n log n), `n` jobs.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** One job waits 0. Equal jobs can go in any order.

**Additional test:** `totalWaitingTime([5, 5, 5])` is `15` (0 + 5 + 10).

### Solution 15: Three Rules for Talks

```js
const assert = require('node:assert/strict');

function countByRule(talks, rule) {
  const ordered = [...talks];
  if (rule === 'shortest') {
    ordered.sort((a, b) => (a[1] - a[0]) - (b[1] - b[0]));
  } else if (rule === 'start') {
    ordered.sort((a, b) => a[0] - b[0]);
  } else {
    ordered.sort((a, b) => a[1] - b[1]);
  }
  const taken = [];
  for (let index = 0; index < ordered.length; index += 1) {
    const talk = ordered[index];
    let fits = true;
    for (let other = 0; other < taken.length; other += 1) {
      if (talk[0] < taken[other][1] && taken[other][0] < talk[1]) {
        fits = false;
      }
    }
    if (fits) {
      taken.push(talk);
    }
  }
  return taken.length;
}

assert.equal(countByRule([[1, 5], [4, 7], [6, 10]], 'shortest'), 1);
assert.equal(countByRule([[0, 10], [1, 2], [3, 4]], 'start'), 1);
assert.equal(countByRule([[0, 10], [1, 2], [3, 4]], 'end'), 2);
assert.equal(countByRule([], 'end'), 0);
assert.equal(countByRule([[1, 5], [4, 7], [6, 10]], 'end'), 2); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** The three rules share one loop; only the sort key differs. Overlap means each talk starts before the other ends. Running all three on the same inputs gives a first counterexample for two rules: only earliest end never lost here, and the lesson's exchange argument shows it never loses.

**Dry run:** `[[0, 10], [1, 2], [3, 4]]`, rule `'end'`, sorted `[1,2]`, `[3,4]`, `[0,10]`.

| talk | overlaps a taken talk? | taken |
|---|---|---|
| `[1,2]` | none taken | 1 |
| `[3,4]` | 3 < 2? no | 2 |
| `[0,10]` | 0 < 4 and 3 < 10: yes | 2 |

**Time complexity:** O(n²), `n` talks (the overlap check scans the taken talks; sorting adds O(n log n)).

**Space complexity:** O(n) auxiliary.

**Edge cases:** Empty input gives 0. Touching talks do not overlap (strict `<`).

**Additional test:** the first input under `'end'` gives `2`.

### Solution 16: Biggest Number After One Digit Change

```js
const assert = require('node:assert/strict');

function biggestAfterChange(number) {
  const digits = String(number);
  for (let index = 0; index < digits.length; index += 1) {
    if (digits[index] !== '9') {
      return Number(digits.slice(0, index) + '9' + digits.slice(index + 1));
    }
  }
  return number;
}

assert.equal(biggestAfterChange(1234), 9234);
assert.equal(biggestAfterChange(9993), 9999);
assert.equal(biggestAfterChange(0), 9);
assert.equal(biggestAfterChange(999), 999); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** A digit further left is worth ten times more than its right neighbour, so improving the leftmost improvable digit beats any change further right. The best replacement is always 9, and a digit that is already 9 cannot improve, so we skip those.

**Dry run:** `9993`.

| index | digit | action |
|---|---|---|
| 0 | 9 | skip |
| 1 | 9 | skip |
| 2 | 9 | skip |
| 3 | 3 | replace by 9: `9999` |

**Time complexity:** O(d), `d` the number of digits.

**Space complexity:** O(d) auxiliary for the digit string.

**Edge cases:** `0` becomes 9; a number of all 9s is unchanged.

**Additional test:** `biggestAfterChange(999)` is `999`.

### Solution 17: Largest Odd Prefix

```js
const assert = require('node:assert/strict');

function largestOddPrefix(digits) {
  let end = digits.length;
  while (end > 0 && Number(digits[end - 1]) % 2 === 0) {
    end -= 1;
  }
  return digits.slice(0, end);
}

assert.equal(largestOddPrefix('3542'), '35');
assert.equal(largestOddPrefix('4206'), '');
assert.equal(largestOddPrefix(''), '');
assert.equal(largestOddPrefix('35427'), '35427'); // additional test
console.log('Solution 17: all tests passed');
```

**Approach:** A prefix is odd only if its last character is an odd digit, and a longer prefix is a larger number. So we start with the whole string and cut off even digits from the right until an odd digit ends it. The first prefix that works is the longest, hence the largest.

**Dry run:** `'3542'`.

| end | last character | even? | action |
|---|---|---|---|
| 4 | `'2'` | yes | end = 3 |
| 3 | `'4'` | yes | end = 2 |
| 2 | `'5'` | no | stop, return `'35'` |

**Time complexity:** O(n), `n` the string length.

**Space complexity:** O(n) auxiliary for the returned slice.

**Edge cases:** All-even or empty strings return `''`; leading zeros stay as given.

**Additional test:** `largestOddPrefix('35427')` is `'35427'`.

### Solution 18: Raise to Strictly Increasing

```js
const assert = require('node:assert/strict');

function raisesNeeded(numbers) {
  let previous = -Infinity;
  let moves = 0;
  for (let index = 0; index < numbers.length; index += 1) {
    let value = numbers[index];
    if (value <= previous) {
      moves += previous + 1 - value;
      value = previous + 1;
    }
    previous = value;
  }
  return moves;
}

assert.equal(raisesNeeded([1, 1, 1]), 3);
assert.equal(raisesNeeded([1, 5, 2, 4, 1]), 14);
assert.equal(raisesNeeded([]), 0);
assert.equal(raisesNeeded([1, 2, 3]), 0); // additional test
console.log('Solution 18: all tests passed');
```

**Approach:** Each number must beat the one before it. Raising it to exactly `previous + 1` is the smallest fix, and a smaller value leaves the most room for the numbers after it, so no later number ever pays extra because of this choice.

**Dry run:** `[1, 5, 2, 4, 1]`.

| index | value | previous | moves added | moves | new previous |
|---|---|---|---|---|---|
| 0 | 1 | -Infinity | 0 | 0 | 1 |
| 1 | 5 | 1 | 0 | 0 | 5 |
| 2 | 2 | 5 | 4 | 4 | 6 |
| 3 | 4 | 6 | 3 | 7 | 7 |
| 4 | 1 | 7 | 7 | 14 | 8 |

**Time complexity:** O(n), `n` numbers.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Already increasing arrays cost 0; an empty array costs 0.

**Additional test:** `raisesNeeded([1, 2, 3])` is `0`.

### Solution 19: Free Third Item

```js
const assert = require('node:assert/strict');

function totalWithFreeThird(prices) {
  const mostExpensiveFirst = [...prices].sort((a, b) => b - a);
  let total = 0;
  for (let index = 0; index < mostExpensiveFirst.length; index += 1) {
    if (index % 3 !== 2) {
      total += mostExpensiveFirst[index];
    }
  }
  return total;
}

assert.equal(totalWithFreeThird([6, 5, 4, 3, 2, 1]), 16);
assert.equal(totalWithFreeThird([10, 10]), 20);
assert.equal(totalWithFreeThird([]), 0);
assert.equal(totalWithFreeThird([1, 2, 3, 4]), 8); // additional test: the leftover item is paid
console.log('Solution 19: all tests passed');
```

**Approach:** The free item of a group is its cheapest, so each group saves its minimum. To save as much as possible, make each group's minimum as large as possible: group the three most expensive together, then the next three, and so on. In sorted order, every third item (index 2, 5, 8, ...) is free.

**Dry run:** `[1, 2, 3, 4]`, sorted `[4, 3, 2, 1]`.

| index | price | index % 3 | action | total |
|---|---|---|---|---|
| 0 | 4 | 0 | pay | 4 |
| 1 | 3 | 1 | pay | 7 |
| 2 | 2 | 2 | free | 7 |
| 3 | 1 | 0 | pay | 8 |

**Time complexity:** O(n log n), `n` items.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Fewer than three items get no discount; leftovers are always paid.

**Additional test:** `totalWithFreeThird([1, 2, 3, 4])` is `8`.

### Solution 20: Best Total After k Negations

```js
const assert = require('node:assert/strict');

function bestTotalAfterNegations(numbers, k) {
  const values = [...numbers];
  for (let flip = 0; flip < k; flip += 1) {
    let smallest = 0;
    for (let index = 1; index < values.length; index += 1) {
      if (values[index] < values[smallest]) {
        smallest = index;
      }
    }
    values[smallest] = -values[smallest];
  }
  let total = 0;
  for (let index = 0; index < values.length; index += 1) {
    total += values[index];
  }
  return total;
}

assert.equal(bestTotalAfterNegations([4, 2, 3], 1), 5);
assert.equal(bestTotalAfterNegations([2, -3, -1, 5, -4], 2), 13);
assert.equal(bestTotalAfterNegations([5], 0), 5);
assert.equal(bestTotalAfterNegations([3, -1, 0, 2], 3), 6); // additional test: a zero absorbs flips
console.log('Solution 20: all tests passed');
```

**Approach:** Flipping the smallest value changes the sum by `-2 * value`, which is the largest gain available (a big gain for a very negative value, the smallest loss for the smallest positive value). Each flip is chosen greedily and never revisited. Once the smallest value is 0 or a small positive number, extra flips just toggle it back and forth.

**Dry run:** `[2, -3, -1, 5, -4]`, `k = 2`.

| flip | smallest | array after | 
|---|---|---|
| 1 | -4 | `[2, -3, -1, 5, 4]` |
| 2 | -3 | `[2, 3, -1, 5, 4]` |

The sum is `2 + 3 - 1 + 5 + 4 = 13`.

**Time complexity:** O(n * k): each of `k` flips scans `n` numbers.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** `k = 0` returns the plain sum; with all numbers positive and odd `k`, the smallest ends negative.

**Additional test:** `bestTotalAfterNegations([3, -1, 0, 2], 3)` is `6`.

### Solution 21: Which Talks Get a Slot

```js
const assert = require('node:assert/strict');

function chooseTalks(talks) {
  const byEnd = [...talks].sort((a, b) => a[1] - b[1]);
  const chosen = [];
  let lastEnd = -Infinity;
  for (let index = 0; index < byEnd.length; index += 1) {
    if (byEnd[index][0] >= lastEnd) {
      chosen.push(byEnd[index]);
      lastEnd = byEnd[index][1];
    }
  }
  return chosen;
}

assert.deepEqual(chooseTalks([[2, 3], [1, 3], [3, 4]]), [[2, 3], [3, 4]]);
assert.deepEqual(
  chooseTalks([[1, 4], [3, 5], [0, 6], [5, 7], [3, 9], [5, 9], [6, 10], [8, 11], [8, 12], [2, 14], [12, 16]]),
  [[1, 4], [5, 7], [8, 11], [12, 16]]
);
assert.deepEqual(chooseTalks([]), []);
assert.deepEqual(chooseTalks([[0, 5], [0, 5]]), [[0, 5]]); // additional test: identical talks
console.log('Solution 21: all tests passed');
```

**Approach:** Exchange argument: in any best schedule, replace its first talk by the talk that ends first; it ends no later, so nothing after it is disturbed. Repeat for each position. The scan keeps `lastEnd` and takes a talk whenever it starts in time.

**Dry run:** `[[2, 3], [1, 3], [3, 4]]`, already in end order (the sort is stable).

| talk | start >= lastEnd | action | lastEnd |
|---|---|---|---|
| `[2,3]` | 2 >= -Infinity | take | 3 |
| `[1,3]` | 1 >= 3 no | skip | 3 |
| `[3,4]` | 3 >= 3 yes | take | 4 |

**Time complexity:** O(n log n), `n` talks.

**Space complexity:** O(n) auxiliary for the sorted copy (plus the output).

**Edge cases:** No talks gives `[]`. Identical talks keep only one.

**Additional test:** `[[0, 5], [0, 5]]` gives `[[0, 5]]`.

### Solution 22: Fewest Talks to Cancel

```js
const assert = require('node:assert/strict');

function fewestCancellations(talks) {
  const byEnd = [...talks].sort((a, b) => a[1] - b[1]);
  let kept = 0;
  let lastEnd = -Infinity;
  for (let index = 0; index < byEnd.length; index += 1) {
    if (byEnd[index][0] >= lastEnd) {
      kept += 1;
      lastEnd = byEnd[index][1];
    }
  }
  return talks.length - kept;
}

assert.equal(fewestCancellations([[1, 2], [2, 3], [3, 4], [1, 3]]), 1);
assert.equal(fewestCancellations([[1, 2], [1, 2], [1, 2]]), 2);
assert.equal(fewestCancellations([]), 0);
assert.equal(fewestCancellations([[1, 10], [2, 3], [4, 5]]), 1); // additional test: one long talk
console.log('Solution 22: all tests passed');
```

**Approach:** Cancelling the fewest talks means keeping the most, which is activity selection. Sort by end time, keep every talk that starts at or after the last kept end, and subtract the kept count from the total.

**Dry run:** `[[1,2],[2,3],[1,3],[3,4]]` (sorted by end).

| talk | start >= lastEnd | kept | lastEnd |
|---|---|---|---|
| `[1,2]` | yes | 1 | 2 |
| `[2,3]` | 2 >= 2 yes | 2 | 3 |
| `[1,3]` | 1 >= 3 no | 2 | 3 |
| `[3,4]` | 3 >= 3 yes | 3 | 4 |

The answer is `4 - 3 = 1`.

**Time complexity:** O(n log n), `n` talks.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** No overlap means 0 cancellations; an empty list is 0.

**Additional test:** `[[1, 10], [2, 3], [4, 5]]` gives `1`.

### Solution 23: Arrows for Balloons

```js
const assert = require('node:assert/strict');

function fewestArrows(balloons) {
  const byEnd = [...balloons].sort((a, b) => a[1] - b[1]);
  let arrows = 0;
  let arrowX = -Infinity;
  for (let index = 0; index < byEnd.length; index += 1) {
    if (byEnd[index][0] > arrowX) {
      arrows += 1;
      arrowX = byEnd[index][1];
    }
  }
  return arrows;
}

assert.equal(fewestArrows([[10, 16], [2, 8], [1, 6], [7, 12]]), 2);
assert.equal(fewestArrows([[1, 2], [2, 3]]), 1);
assert.equal(fewestArrows([]), 0);
assert.equal(fewestArrows([[1, 2], [3, 4], [5, 6]]), 3); // additional test: no balloons share a point
console.log('Solution 23: all tests passed');
```

**Approach:** The balloon that ends first must be hit by some arrow at or before its end. Shooting exactly at its end is best: it is as far right as allowed and so catches the most other balloons. Then skip every balloon that starts at or before that arrow, and repeat with the next one. Note the comparison is `>` here because touching balloons share a point and count as hit.

**Dry run:** sorted by end: `[1,6]`, `[2,8]`, `[7,12]`, `[10,16]`.

| balloon | start > arrowX | arrows | arrowX |
|---|---|---|---|
| `[1,6]` | yes | 1 | 6 |
| `[2,8]` | 2 > 6 no, burst | 1 | 6 |
| `[7,12]` | 7 > 6 yes | 2 | 12 |
| `[10,16]` | 10 > 12 no, burst | 2 | 12 |

**Time complexity:** O(n log n), `n` balloons.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Empty input needs 0 arrows; identical balloons need one.

**Additional test:** three disjoint balloons need 3 arrows.

### Solution 24: Fewest Jumps to the End

```js
const assert = require('node:assert/strict');

function fewestJumps(jumps) {
  let hops = 0;
  let levelEnd = 0;
  let furthest = 0;
  for (let index = 0; index < jumps.length - 1; index += 1) {
    furthest = Math.max(furthest, index + jumps[index]);
    if (index === levelEnd) {
      hops += 1; // we must hop again to go past this level
      levelEnd = furthest;
    }
  }
  return hops;
}

assert.equal(fewestJumps([2, 3, 1, 1, 4]), 2);
assert.equal(fewestJumps([0]), 0);
assert.equal(fewestJumps([1, 2, 3]), 2);
assert.equal(fewestJumps([5, 1, 1, 1, 1]), 1); // additional test: one long hop
console.log('Solution 24: all tests passed');
```

**Approach:** Squares reachable with `h` hops form a prefix of the row, ending at `levelEnd`. While scanning that prefix we find the furthest reach, which becomes the end of the next level. Reaching the end of the current level forces one more hop, and choosing the furthest reach is safe because it covers every square any other choice could.

**Dry run:** `[2, 3, 1, 1, 4]`.

| index | furthest | index === levelEnd? | hops | levelEnd |
|---|---|---|---|---|
| 0 | 2 | yes | 1 | 2 |
| 1 | 4 | no | 1 | 2 |
| 2 | 4 | yes | 2 | 4 |
| 3 | 4 | no | 2 | 4 |

**Time complexity:** O(n), `n` squares.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single square needs 0 hops (the loop does not run); the loop stops before the last index so no extra hop is counted.

**Additional test:** `[5, 1, 1, 1, 1]` gives `1`.

### Solution 25: Where to Start the Circuit

The slow idea first: try each start and simulate a lap.

```js
const assert = require('node:assert/strict');

function circuitStart(gas, cost) {
  const count = gas.length;
  for (let start = 0; start < count; start += 1) {
    let tank = 0;
    let ok = true;
    for (let step = 0; step < count; step += 1) {
      const station = (start + step) % count;
      tank += gas[station] - cost[station];
      if (tank < 0) {
        ok = false;
        break;
      }
    }
    if (ok) {
      return start;
    }
  }
  return -1;
}

assert.equal(circuitStart([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3);
assert.equal(circuitStart([2, 3, 4], [3, 4, 3]), -1);
assert.equal(circuitStart([0, 0], [0, 0]), 0);
assert.equal(circuitStart([], []), -1);
assert.equal(circuitStart([5], [4]), 0); // additional test
console.log('Solution 25: all tests passed (brute force)');
```

**Approach:** For every start, add `gas - cost` along the circle (using `% count` to wrap) and fail if the tank goes negative.

**Dry run:** `[2, 3, 4]` / `[3, 4, 3]`.

| start | tank after each leg | result |
|---|---|---|
| 0 | -1 | fail |
| 1 | -1 | fail |
| 2 | 1, 0, -1 (stations 2, 0, 1) | fail |

**Time complexity:** O(n²), `n` stations.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No stations returns `-1`; one station works when `gas >= cost`.

**Additional test:** `circuitStart([5], [4])` is `0`.

#### Improved approach: one pass with a restart

If the tank goes negative at station `i`, every station from the candidate to `i` fails: each of those arrives with a tank of at least 0, so it would also be negative at `i`. The next candidate is `i + 1`. A separate `total` tells whether any start exists.

```js
const assert = require('node:assert/strict');

function circuitStart(gas, cost) {
  if (gas.length === 0) {
    return -1;
  }
  let total = 0;
  let tank = 0;
  let start = 0;
  for (let index = 0; index < gas.length; index += 1) {
    const change = gas[index] - cost[index];
    total += change;
    tank += change;
    if (tank < 0) {
      start = index + 1;
      tank = 0;
    }
  }
  return total >= 0 ? start : -1;
}

assert.equal(circuitStart([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3);
assert.equal(circuitStart([2, 3, 4], [3, 4, 3]), -1);
assert.equal(circuitStart([0, 0], [0, 0]), 0);
assert.equal(circuitStart([], []), -1);
assert.equal(circuitStart([5], [4]), 0);
console.log('Solution 25: all tests passed (one pass)');
```

| index | change | total | tank | start |
|---|---|---|---|---|
| 0 | -2 | -2 | reset to 0 | 1 |
| 1 | -2 | -4 | reset to 0 | 2 |
| 2 | -2 | -6 | reset to 0 | 3 |
| 3 | 3 | -3 | 3 | 3 |
| 4 | 3 | 0 | 6 | 3 |

(First example.) **Trade-offs:** O(n) time and O(1) space instead of O(n²). The restart rule also makes the returned start the smallest valid one, because every earlier index lies inside a failed range.

### Solution 26: Partition Labels

```js
const assert = require('node:assert/strict');

function partitionLabels(text) {
  const lastSeen = {};
  for (let index = 0; index < text.length; index += 1) {
    lastSeen[text[index]] = index;
  }
  const sizes = [];
  let pieceStart = 0;
  let pieceEnd = 0;
  for (let index = 0; index < text.length; index += 1) {
    pieceEnd = Math.max(pieceEnd, lastSeen[text[index]]);
    if (index === pieceEnd) {
      sizes.push(index - pieceStart + 1);
      pieceStart = index + 1;
    }
  }
  return sizes;
}

assert.deepEqual(partitionLabels('ababcbacadefegdehijhklij'), [9, 7, 8]);
assert.deepEqual(partitionLabels('eccbbbbdec'), [10]);
assert.deepEqual(partitionLabels(''), []);
assert.deepEqual(partitionLabels('abc'), [1, 1, 1]); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** The first pass records each letter's last index. The second pass extends `pieceEnd` to the furthest last index of any letter seen in the piece. When the walker reaches `pieceEnd`, no letter in the piece occurs later, so the piece can be cut there, and cutting as early as possible gives the most pieces.

**Dry run:** `'ababcc'`, last indexes `a:2, b:3, c:5`.

| index | letter | pieceEnd | cut? | sizes |
|---|---|---|---|---|
| 0 | a | 2 | no | |
| 1 | b | 3 | no | |
| 2 | a | 3 | no | |
| 3 | b | 3 | yes, size 4 | 4 |
| 4 | c | 5 | no | 4 |
| 5 | c | 5 | yes, size 2 | 4, 2 |

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(1) auxiliary (at most 26 letters in the table).

**Edge cases:** Empty text gives `[]`; all different letters give pieces of size 1.

**Additional test:** `'abc'` gives `[1, 1, 1]`.

### Solution 27: Fractional Fill

```js
const assert = require('node:assert/strict');

function fractionalFill(items, capacity) {
  const byRatio = [...items].sort((a, b) => b[0] / b[1] - a[0] / a[1]);
  let remaining = capacity;
  let total = 0;
  for (let index = 0; index < byRatio.length; index += 1) {
    const value = byRatio[index][0];
    const weight = byRatio[index][1];
    if (weight <= remaining) {
      total += value;
      remaining -= weight;
    } else {
      total += value * remaining / weight;
      break;
    }
  }
  return total;
}

assert.equal(fractionalFill([[60, 10], [100, 20], [120, 30]], 50), 240);
assert.equal(fractionalFill([[10, 5]], 2), 4);
assert.equal(fractionalFill([], 5), 0);
assert.equal(fractionalFill([[10, 2], [3, 3]], 4), 12); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** Because items can be split, every kilogram should hold the best value per kilogram still available. Exchange argument: if a sack held a kilogram of a worse item while a better item still had unused weight, swapping them would raise the value. So sort by ratio and fill; the first item that does not fit whole is taken partly, and the sack is full.

**Dry run:** ratios 6, 5, 4; capacity 50.

| item | weight | remaining before | action | total |
|---|---|---|---|---|
| `[60,10]` | 10 | 50 | whole | 60 |
| `[100,20]` | 20 | 40 | whole | 160 |
| `[120,30]` | 30 | 20 | 20/30 of it: 80 | 240 |

**Time complexity:** O(n log n), `n` items.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Capacity 0 gives 0; if all items fit whole, the loop ends without a fraction.

**Additional test:** `[[10, 2], [3, 3]]` with capacity 4 gives `12`: the first item (ratio 5) is taken whole, then 2 of the 3 kg of the second: `3 * 2 / 3 = 2`.

### Solution 28: Split the Team Between Offices

```js
const assert = require('node:assert/strict');

function cheapestOfficePlan(costs) {
  const byDifference = [...costs].sort((a, b) => (a[0] - a[1]) - (b[0] - b[1]));
  const half = byDifference.length / 2;
  let total = 0;
  for (let index = 0; index < byDifference.length; index += 1) {
    if (index < half) {
      total += byDifference[index][0];
    } else {
      total += byDifference[index][1];
    }
  }
  return total;
}

assert.equal(cheapestOfficePlan([[10, 20], [30, 200], [400, 50], [30, 20]]), 110);
assert.equal(cheapestOfficePlan([[1, 1], [2, 2]]), 3);
assert.equal(cheapestOfficePlan([]), 0);
assert.equal(cheapestOfficePlan([[5, 1], [5, 1]]), 6); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** If person X goes to A and person Y to B while `X`'s difference `costA - costB` is larger than `Y`'s, swapping them changes the total by `(diffY - diffX)`, which is negative, so the swap helps. So in a best plan everyone at A has a difference no larger than everyone at B. Sorting by difference and sending the first half to A achieves exactly that.

**Dry run:** sorted by difference.

| person | difference | office | pays | total |
|---|---|---|---|---|
| `[30,200]` | -170 | A | 30 | 30 |
| `[10,20]` | -10 | A | 10 | 40 |
| `[30,20]` | 10 | B | 20 | 60 |
| `[400,50]` | 350 | B | 50 | 110 |

**Time complexity:** O(n log n), `n` people.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** An empty list costs 0; equal differences can go either way.

**Additional test:** `[[5, 1], [5, 1]]` gives `6`: one person must go to A (5) and one to B (1).

### Solution 29: Connect Sticks Cheapest

```js
const assert = require('node:assert/strict');

function cheapestStickMerge(lengths) {
  const pile = [...lengths].sort((a, b) => a - b);
  let cost = 0;
  while (pile.length > 1) {
    const joined = pile.shift() + pile.shift();
    cost += joined;
    let spot = 0;
    while (spot < pile.length && pile[spot] < joined) {
      spot += 1;
    }
    pile.splice(spot, 0, joined);
  }
  return cost;
}

assert.equal(cheapestStickMerge([2, 4, 3]), 14);
assert.equal(cheapestStickMerge([1, 8, 3, 5]), 30);
assert.equal(cheapestStickMerge([]), 0);
assert.equal(cheapestStickMerge([7]), 0);
assert.equal(cheapestStickMerge([5, 1, 1, 5]), 21); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** Every join cost is counted again for each later join that includes the new stick, so a stick's length is paid once per join it is part of. The longest sticks should be in the fewest joins, so they join last. Exchange argument: the two shortest sticks can be placed deepest in the join tree without raising the total. The sorted pile keeps the two shortest at the front.

**Dry run:** `[1, 8, 3, 5]`, sorted `[1, 3, 5, 8]`.

| step | joined | cost | pile after |
|---|---|---|---|
| 1 | 1 + 3 = 4 | 4 | 4, 5, 8 |
| 2 | 4 + 5 = 9 | 13 | 8, 9 |
| 3 | 8 + 9 = 17 | 30 | 17 |

**Time complexity:** O(n²) in the worst case with `n` sticks (each insertion scans the pile); a heap, from the heaps topic, brings it to O(n log n).

**Space complexity:** O(n) auxiliary for the pile.

**Edge cases:** Zero or one stick costs 0.

**Additional test:** `[5, 1, 1, 5]` gives `21`, the example from the lesson (a left-to-right order would cost 25).

### Solution 30: Smallest Maximum Lateness

```js
const assert = require('node:assert/strict');

function smallestMaxLateness(jobs) {
  const byDeadline = [...jobs].sort((a, b) => a[1] - b[1]);
  let clock = 0;
  let worst = 0;
  for (let index = 0; index < byDeadline.length; index += 1) {
    clock += byDeadline[index][0];
    worst = Math.max(worst, clock - byDeadline[index][1]);
  }
  return worst;
}

assert.equal(smallestMaxLateness([[3, 6], [2, 8], [1, 9], [4, 9], [3, 14], [2, 15]]), 1);
assert.equal(smallestMaxLateness([[5, 3]]), 2);
assert.equal(smallestMaxLateness([]), 0);
assert.equal(smallestMaxLateness([[1, 10], [1, 10]]), 0); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** Exchange argument: if job `P` has a later deadline than job `Q` but runs right before it, swapping them makes `Q` finish earlier and `P` finish at the time `Q` used to finish; since `P`'s deadline is later than `Q`'s, the worst lateness cannot grow. Repeating the swap sorts the jobs by deadline. `worst` starts at 0 because lateness is never negative.

**Dry run:** jobs sorted by deadline.

| job | clock after | clock - deadline | worst |
|---|---|---|---|
| `[3,6]` | 3 | -3 | 0 |
| `[2,8]` | 5 | -3 | 0 |
| `[1,9]` | 6 | -3 | 0 |
| `[4,9]` | 10 | 1 | 1 |
| `[3,14]` | 13 | -1 | 1 |
| `[2,15]` | 15 | 0 | 1 |

**Time complexity:** O(n log n), `n` jobs.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** No jobs gives 0; every job on time gives 0.

**Additional test:** `[[1, 10], [1, 10]]` gives `0`.

### Solution 31: Best Single Swap

```js
const assert = require('node:assert/strict');

function bestSingleSwap(number) {
  const digits = String(number).split('');
  const lastIndex = [];
  for (let index = 0; index < digits.length; index += 1) {
    lastIndex[Number(digits[index])] = index;
  }
  for (let index = 0; index < digits.length; index += 1) {
    for (let bigger = 9; bigger > Number(digits[index]); bigger -= 1) {
      if (lastIndex[bigger] !== undefined && lastIndex[bigger] > index) {
        const other = lastIndex[bigger];
        const keep = digits[index];
        digits[index] = digits[other];
        digits[other] = keep;
        return Number(digits.join(''));
      }
    }
  }
  return number;
}

assert.equal(bestSingleSwap(2736), 7236);
assert.equal(bestSingleSwap(9973), 9973);
assert.equal(bestSingleSwap(98368), 98863);
assert.equal(bestSingleSwap(5), 5); // additional test
console.log('Solution 31: all tests passed');
```

**Approach:** A digit further left is worth more, so we improve the leftmost position that has any larger digit to its right, and give it the largest such digit. If that digit occurs several times, using its **last** occurrence pushes the small digit as far right as possible, where it costs least. The table `lastIndex` makes each lookup O(1).

**Dry run:** `2736`, last indexes `2:0, 7:1, 3:2, 6:3`.

| index | digit | bigger tried | last index of bigger | action |
|---|---|---|---|---|
| 0 | 2 | 9, 8 | none | next |
| 0 | 2 | 7 | 1 (> 0) | swap positions 0 and 1 |

Result `7236`.

**Time complexity:** O(d), `d` digits (at most 9 tries per digit).

**Space complexity:** O(d) auxiliary for the digit array.

**Edge cases:** Non-increasing digits return the number unchanged; a single digit stays.

**Additional test:** `bestSingleSwap(5)` is `5`.

### Solution 32: Maximum Chunks to Sort

```js
const assert = require('node:assert/strict');

function maxSortedChunks(values) {
  let biggest = -1;
  let chunks = 0;
  for (let index = 0; index < values.length; index += 1) {
    biggest = Math.max(biggest, values[index]);
    if (biggest === index) {
      chunks += 1;
    }
  }
  return chunks;
}

assert.equal(maxSortedChunks([1, 0, 2, 3, 4]), 4);
assert.equal(maxSortedChunks([4, 3, 2, 1, 0]), 1);
assert.equal(maxSortedChunks([]), 0);
assert.equal(maxSortedChunks([0, 1, 2]), 3); // additional test
console.log('Solution 32: all tests passed');
```

**Approach:** The first `index + 1` items form a finished chunk exactly when they are the values `0..index` in some order. Since the values are a permutation, that happens exactly when the largest of them is `index`. Cutting at every such point gives the most chunks, and a cut never blocks a later cut.

**Dry run:** `[1, 0, 2, 3, 4]`.

| index | value | biggest | biggest === index | chunks |
|---|---|---|---|---|
| 0 | 1 | 1 | no | 0 |
| 1 | 0 | 1 | yes | 1 |
| 2 | 2 | 2 | yes | 2 |
| 3 | 3 | 3 | yes | 3 |
| 4 | 4 | 4 | yes | 4 |

**Time complexity:** O(n), `n` values.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty input gives 0; an already sorted array gives `n` chunks; a reversed array gives 1.

**Additional test:** `[0, 1, 2]` gives `3`.

### Solution 33: Remove k Digits

```js
const assert = require('node:assert/strict');

function smallestAfterRemoving(digits, k) {
  const stack = [];
  let removalsLeft = k;
  for (let index = 0; index < digits.length; index += 1) {
    const digit = digits[index];
    while (removalsLeft > 0 && stack.length > 0 && stack[stack.length - 1] > digit) {
      stack.pop();
      removalsLeft -= 1;
    }
    stack.push(digit);
  }
  while (removalsLeft > 0) {
    stack.pop(); // the digits are non-decreasing now, so the last ones are the biggest
    removalsLeft -= 1;
  }
  let start = 0;
  while (start < stack.length - 1 && stack[start] === '0') {
    start += 1;
  }
  const result = stack.slice(start).join('');
  return result === '' ? '0' : result;
}

assert.equal(smallestAfterRemoving('1432219', 3), '1219');
assert.equal(smallestAfterRemoving('10200', 1), '200');
assert.equal(smallestAfterRemoving('10', 2), '0');
assert.equal(smallestAfterRemoving('12345', 2), '123'); // additional test: increasing digits
console.log('Solution 33: all tests passed');
```

**Approach:** Comparing two numbers of equal length starts at the left, so the first place where a digit is larger than the next decides. Deleting that larger digit lowers the number the most. The stack keeps the kept digits; a new digit pops any larger digit before it, while deletions remain. Digits are strings here, and `>` on single digit characters compares them correctly. If deletions remain at the end, the digits are non-decreasing, so remove from the right.

**Dry run:** `'1432219'`, `k = 3`.

| digit | stack after | removals left |
|---|---|---|
| 1 | 1 | 3 |
| 4 | 1 4 | 3 |
| 3 | 1 3 (popped 4) | 2 |
| 2 | 1 2 (popped 3) | 1 |
| 2 | 1 2 2 | 1 |
| 1 | 1 2 1 (popped 2) | 0 |
| 9 | 1 2 1 9 | 0 |

**Time complexity:** O(n), `n` digits (each digit is pushed and popped at most once).

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Removing everything gives `'0'`; leading zeros are stripped, but one `'0'` stays.

**Additional test:** `smallestAfterRemoving('12345', 2)` is `'123'`.

### Solution 34: Fair Rewards

```js
const assert = require('node:assert/strict');

function minimumRewards(ratings) {
  const rewards = ratings.map(() => 1);
  for (let index = 1; index < ratings.length; index += 1) {
    if (ratings[index] > ratings[index - 1]) {
      rewards[index] = rewards[index - 1] + 1;
    }
  }
  for (let index = ratings.length - 2; index >= 0; index -= 1) {
    if (ratings[index] > ratings[index + 1]) {
      rewards[index] = Math.max(rewards[index], rewards[index + 1] + 1);
    }
  }
  let total = 0;
  for (let index = 0; index < rewards.length; index += 1) {
    total += rewards[index];
  }
  return total;
}

assert.equal(minimumRewards([1, 0, 2]), 5);
assert.equal(minimumRewards([1, 2, 2]), 4);
assert.equal(minimumRewards([]), 0);
assert.equal(minimumRewards([1, 3, 4, 5, 2]), 11); // additional test: a long climb then a fall
console.log('Solution 34: all tests passed');
```

**Approach:** The two rules (left neighbour, right neighbour) interact, so we satisfy them one at a time, each time giving the smallest number that works. Left to right gives each child just enough to beat a lower left neighbour. Right to left raises a child only if still needed, using `Math.max` so the left-pass promise is not broken. Neither pass gives more than needed.

**Dry run:** `[1, 0, 2]`.

| step | rewards |
|---|---|
| start | 1, 1, 1 |
| left pass, index 2 (2 > 0) | 1, 1, 2 |
| right pass, index 1 (0 > 2? no) | 1, 1, 2 |
| right pass, index 0 (1 > 0) | 2, 1, 2 |

The total is 5.

**Time complexity:** O(n), `n` children (three passes).

**Space complexity:** O(n) auxiliary for `rewards`.

**Edge cases:** No children gives 0; equal neighbours do not need more rewards.

**Additional test:** `minimumRewards([1, 3, 4, 5, 2])` gives `11` (rewards `1, 2, 3, 4, 1`).

### Solution 35: Job Sequencing With Deadlines

```js
const assert = require('node:assert/strict');

function maxDeadlineProfit(jobs) {
  const byProfit = [...jobs].sort((a, b) => b[1] - a[1]);
  const taken = [];
  for (let slot = 0; slot <= byProfit.length; slot += 1) {
    taken.push(false); // slot 0 is unused; slots 1..n are time units
  }
  let total = 0;
  for (let index = 0; index < byProfit.length; index += 1) {
    const deadline = byProfit[index][0];
    const profit = byProfit[index][1];
    for (let slot = Math.min(deadline, byProfit.length); slot >= 1; slot -= 1) {
      if (!taken[slot]) {
        taken[slot] = true;
        total += profit;
        break;
      }
    }
  }
  return total;
}

assert.equal(maxDeadlineProfit([[2, 100], [1, 19], [2, 27], [1, 25], [3, 15]]), 142);
assert.equal(maxDeadlineProfit([[1, 5], [1, 9]]), 9);
assert.equal(maxDeadlineProfit([]), 0);
assert.equal(maxDeadlineProfit([[5, 4], [5, 3]]), 7); // additional test: late deadlines fit easily
console.log('Solution 35: all tests passed');
```

**Approach:** A job with high profit should never be dropped in favour of a lower one that blocks it (exchange argument), so we consider jobs by profit. Inside the schedule, putting a job in the **latest** free unit before its deadline leaves earlier units free for jobs with tighter deadlines. There are never more than `n` useful units, so deadlines are capped at `n`.

**Dry run:** sorted by profit: 100 (d 2), 27 (d 2), 25 (d 1), 19 (d 1), 15 (d 3).

| job | try slots | placed in | total |
|---|---|---|---|
| 100 | 2 | 2 | 100 |
| 27 | 2 (taken), 1 | 1 | 127 |
| 25 | 1 (taken) | none | 127 |
| 19 | 1 (taken) | none | 127 |
| 15 | 3 | 3 | 142 |

**Time complexity:** O(n²) worst case, `n` jobs (a sort plus a slot scan per job).

**Space complexity:** O(n) auxiliary.

**Edge cases:** No jobs gives 0; jobs with the same early deadline compete for one slot.

**Additional test:** `[[5, 4], [5, 3]]` gives `7`.

### Solution 36: Huffman Encoded Length

```js
const assert = require('node:assert/strict');

function huffmanBitLength(text) {
  const counts = {};
  for (let index = 0; index < text.length; index += 1) {
    counts[text[index]] = (counts[text[index]] || 0) + 1;
  }
  const pile = Object.values(counts).sort((a, b) => a - b);
  if (text.length === 0) {
    return 0;
  }
  if (pile.length === 1) {
    return text.length;
  }
  let bits = 0;
  while (pile.length > 1) {
    const merged = pile.shift() + pile.shift();
    bits += merged;
    let spot = 0;
    while (spot < pile.length && pile[spot] < merged) {
      spot += 1;
    }
    pile.splice(spot, 0, merged);
  }
  return bits;
}

assert.equal(huffmanBitLength('aabbbc'), 9);
assert.equal(huffmanBitLength('aaaa'), 4);
assert.equal(huffmanBitLength(''), 0);
assert.equal(huffmanBitLength('abcd'), 8); // additional test: equal counts need 2 bits each
console.log('Solution 36: all tests passed');
```

**Approach:** Each merge adds one bit to the code of every letter inside the merged group, so a merge adds `count` of that group to the total bits. Merging the two smallest groups first keeps big groups out of many merges, which gives the shortest total. This is the same loop as Problem 29, fed with letter counts.

**Dry run:** `'aabbbc'`, counts sorted `[1, 2, 3]`.

| step | merged | bits | pile after |
|---|---|---|---|
| 1 | 1 + 2 = 3 | 3 | 3, 3 |
| 2 | 3 + 3 = 6 | 9 | 6 |

**Time complexity:** O(n + d²), `n` the text length and `d` the number of distinct letters (insertion into a sorted pile).

**Space complexity:** O(d) auxiliary.

**Edge cases:** Empty text is 0 bits; a one-letter text uses 1 bit per letter by the problem's rule.

**Additional test:** `'abcd'` gives `8`.

### Solution 37: Valid Brackets With Wildcards

```js
const assert = require('node:assert/strict');

function balancedWithWildcards(text) {
  let low = 0;
  let high = 0;
  for (let index = 0; index < text.length; index += 1) {
    const symbol = text[index];
    if (symbol === '(') {
      low += 1;
      high += 1;
    } else if (symbol === ')') {
      low -= 1;
      high -= 1;
    } else {
      low -= 1;
      high += 1;
    }
    if (high < 0) {
      return false; // even with every star as '(', a ')' has nothing to close
    }
    low = Math.max(low, 0);
  }
  return low === 0;
}

assert.equal(balancedWithWildcards('(*))'), true);
assert.equal(balancedWithWildcards('(((*)'), false);
assert.equal(balancedWithWildcards(''), true);
assert.equal(balancedWithWildcards('*)('), false); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** After each character, the number of open brackets can be any value between `low` and `high`: the fewest (stars as `)`) and the most (stars as `(`). A `)` with `high < 0` can never be matched. A negative `low` is not a real state (a star would simply be empty), so it is raised to 0. At the end, 0 open brackets must be possible, so `low` must be 0. No choice is remembered, only the range.

**Dry run:** `'(*))'`.

| char | low | high |
|---|---|---|
| `(` | 1 | 1 |
| `*` | 0 | 2 |
| `)` | -1 raised to 0 | 1 |
| `)` | -1 raised to 0 | 0 |

`low` is 0 at the end, so `true`.

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty text is `true`; a leading `)` fails unless a star comes before it.

**Additional test:** `'*)('` is `false`: the final `(` is never closed.

### Solution 38: Rebuild the Queue

```js
const assert = require('node:assert/strict');

function rebuildQueue(people) {
  const order = [...people].sort((a, b) => b[0] - a[0] || a[1] - b[1]);
  const queue = [];
  for (let index = 0; index < order.length; index += 1) {
    queue.splice(order[index][1], 0, order[index]);
  }
  return queue;
}

assert.deepEqual(
  rebuildQueue([[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]),
  [[5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]]
);
assert.deepEqual(rebuildQueue([[3, 0]]), [[3, 0]]);
assert.deepEqual(rebuildQueue([]), []);
assert.deepEqual(rebuildQueue([[2, 1], [2, 0]]), [[2, 0], [2, 1]]); // additional test: equal heights
console.log('Solution 38: all tests passed');
```

**Approach:** A person only counts people at least as tall. When we place people from tallest to shortest, everyone already in the queue is at least as tall as the newcomer, so the newcomer's `inFront` number is exactly its index. Later, shorter people are inserted without changing the counts of the taller ones, because shorter people are not counted by taller ones.

**Dry run:** sorted order `[7,0] [7,1] [6,1] [5,0] [5,2] [4,4]`.

| person | insert at | queue after |
|---|---|---|
| `[7,0]` | 0 | 7,0 |
| `[7,1]` | 1 | 7,0 / 7,1 |
| `[6,1]` | 1 | 7,0 / 6,1 / 7,1 |
| `[5,0]` | 0 | 5,0 / 7,0 / 6,1 / 7,1 |
| `[5,2]` | 2 | 5,0 / 7,0 / 5,2 / 6,1 / 7,1 |
| `[4,4]` | 4 | 5,0 / 7,0 / 5,2 / 6,1 / 4,4 / 7,1 |

**Time complexity:** O(n²), `n` people (each `splice` shifts items).

**Space complexity:** O(n) auxiliary.

**Edge cases:** Empty input gives `[]`; equal heights are ordered by `inFront`.

**Additional test:** `[[2, 1], [2, 0]]` gives `[[2, 0], [2, 1]]`.

### Solution 39: Longest Wiggle

```js
const assert = require('node:assert/strict');

function wiggleLength(numbers) {
  if (numbers.length === 0) {
    return 0;
  }
  let length = 1;
  let previousDiff = 0;
  for (let index = 1; index < numbers.length; index += 1) {
    const diff = numbers[index] - numbers[index - 1];
    if ((diff > 0 && previousDiff <= 0) || (diff < 0 && previousDiff >= 0)) {
      length += 1;
      previousDiff = diff;
    }
  }
  return length;
}

assert.equal(wiggleLength([1, 7, 4, 9, 2, 5]), 6);
assert.equal(wiggleLength([1, 17, 5, 10, 13, 15, 10, 5, 16, 8]), 7);
assert.equal(wiggleLength([3, 3, 3]), 1);
assert.equal(wiggleLength([]), 0);
assert.equal(wiggleLength([1, 2, 3, 4]), 2); // additional test: one climb
console.log('Solution 39: all tests passed');
```

**Approach:** Within a long climb we only need its two ends, so one step per direction change is kept. A step in the same direction as the last counted step extends the current climb or fall and adds nothing. A step in the opposite direction (or the first non-zero step) starts a new segment. Equal neighbours (difference 0) never count. `previousDiff` is updated only when a step is counted.

**Dry run:** `[1, 17, 5, 10, 13, 15, 10, 5, 16, 8]`.

| step to | diff | counted? | length |
|---|---|---|---|
| 17 | 16 | yes (first) | 2 |
| 5 | -12 | yes | 3 |
| 10 | 5 | yes | 4 |
| 13, 15 | 3, 2 | no (same direction) | 4 |
| 10 | -5 | yes | 5 |
| 5 | -5 | no | 5 |
| 16 | 11 | yes | 6 |
| 8 | -8 | yes | 7 |

**Time complexity:** O(n), `n` numbers.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty is 0; all equal is 1; two different numbers give 2.

**Additional test:** `[1, 2, 3, 4]` gives `2`.

### Solution 40: Increasing Triplet Exists

```js
const assert = require('node:assert/strict');

function hasIncreasingTriplet(numbers) {
  let first = Infinity;
  let second = Infinity;
  for (let index = 0; index < numbers.length; index += 1) {
    const value = numbers[index];
    if (value <= first) {
      first = value;
    } else if (value <= second) {
      second = value;
    } else {
      return true;
    }
  }
  return false;
}

assert.equal(hasIncreasingTriplet([2, 1, 5, 0, 4, 6]), true);
assert.equal(hasIncreasingTriplet([5, 4, 3, 2, 1]), false);
assert.equal(hasIncreasingTriplet([]), false);
assert.equal(hasIncreasingTriplet([1, 1, 1, 1]), false); // additional test: equal values never count
console.log('Solution 40: all tests passed');
```

**Approach:** `first` is the smallest value so far, and `second` is the smallest value that has a smaller value somewhere before it, so `first`/`second` stand for the best rising pair. A value above `second` completes a triplet. Lowering `first` later, even to a value that sits after `second`, does not break the claim "a rising pair with top `second` existed", because `second` was set while an earlier, smaller value was `first`.

**Dry run:** `[2, 1, 5, 0, 4, 6]`.

| value | first | second | result |
|---|---|---|---|
| 2 | 2 | Infinity | |
| 1 | 1 | Infinity | |
| 5 | 1 | 5 | |
| 0 | 0 | 5 | |
| 4 | 0 | 4 | |
| 6 | 0 | 4 | 6 > 4: return `true` |

**Time complexity:** O(n), `n` numbers.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty or short arrays are `false`; equal values do not form a strict triplet.

**Additional test:** `[1, 1, 1, 1]` is `false`.

### Solution 41: Cover the Time Span

```js
const assert = require('node:assert/strict');

function fewestClipsToCover(clips, span) {
  const byStart = [...clips].sort((a, b) => a[0] - b[0]);
  let currentEnd = 0;
  let count = 0;
  let next = 0;
  while (currentEnd < span) {
    let farthest = currentEnd;
    while (next < byStart.length && byStart[next][0] <= currentEnd) {
      farthest = Math.max(farthest, byStart[next][1]);
      next += 1;
    }
    if (farthest === currentEnd) {
      return -1;
    }
    count += 1;
    currentEnd = farthest;
  }
  return count;
}

assert.equal(fewestClipsToCover([[0, 2], [4, 6], [8, 10], [1, 9], [1, 5], [5, 9]], 10), 3);
assert.equal(fewestClipsToCover([[0, 1], [1, 2]], 5), -1);
assert.equal(fewestClipsToCover([], 0), 0);
assert.equal(fewestClipsToCover([[0, 5]], 3), 1); // additional test: one clip is enough
console.log('Solution 41: all tests passed');
```

**Approach:** The covered part is always `[0, currentEnd]`. A clip helps only if it starts at or before `currentEnd`, and among those, the one that ends furthest leaves the most future options (exchange argument: any other usable clip ends no further). `next` moves forward only, so each clip is looked at once.

**Dry run:** sorted by start: `[0,2], [1,9], [1,5], [4,6], [5,9], [8,10]`, span 10.

| round | usable clips scanned | farthest | count | currentEnd |
|---|---|---|---|---|
| 1 | `[0,2]` | 2 | 1 | 2 |
| 2 | `[1,9]`, `[1,5]` | 9 | 2 | 9 |
| 3 | `[4,6]`, `[5,9]`, `[8,10]` | 10 | 3 | 10 |

**Time complexity:** O(n log n), `n` clips (sort plus one scan).

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** A span of 0 returns 0; a gap (no clip starts at or before `currentEnd`) returns `-1`.

**Additional test:** `[[0, 5]]` with span 3 gives `1`.

### Solution 42: Weighted Talks: Greedy Fails

```js
const assert = require('node:assert/strict');

function weightedGreedyVsBest(talks) {
  const byEnd = [...talks].sort((a, b) => a[1] - b[1]);
  let greedy = 0;
  let lastEnd = -Infinity;
  for (let index = 0; index < byEnd.length; index += 1) {
    if (byEnd[index][0] >= lastEnd) {
      greedy += byEnd[index][2];
      lastEnd = byEnd[index][1];
    }
  }

  const byStart = [...talks].sort((a, b) => a[0] - b[0]);
  function bestFrom(index, endOfLast) {
    if (index === byStart.length) {
      return 0;
    }
    let best = bestFrom(index + 1, endOfLast); // skip this talk
    const talk = byStart[index];
    if (talk[0] >= endOfLast) {
      best = Math.max(best, talk[2] + bestFrom(index + 1, talk[1])); // take it
    }
    return best;
  }
  return { greedy, best: bestFrom(0, -Infinity) };
}

assert.deepEqual(weightedGreedyVsBest([[1, 10, 100], [1, 3, 1], [4, 6, 1]]), { greedy: 2, best: 100 });
assert.deepEqual(weightedGreedyVsBest([[1, 2, 5], [2, 3, 5]]), { greedy: 10, best: 10 });
assert.deepEqual(weightedGreedyVsBest([]), { greedy: 0, best: 0 });
assert.deepEqual(weightedGreedyVsBest([[0, 4, 3], [0, 2, 1], [2, 4, 1]]), { greedy: 2, best: 3 }); // additional test
console.log('Solution 42: all tests passed');
```

**Approach:** With weights, the exchange argument breaks: replacing a talk by an earlier-ending one keeps the **count** but not the **weight**. The greedy total is computed by the old scan with weights added. The true best tries both options for each talk (skip, or take if it starts after the last taken talk ends). That is exhaustive, so it is right but exponential, which is why `n <= 15`.

**Dry run:** first example.

| method | choices | total |
|---|---|---|
| greedy (by end) | `[1,3]` take (1), `[4,6]` take (1), `[1,10]` overlaps | 2 |
| recursion, take `[1,10]` | nothing else fits | 100 |
| recursion, skip it | `[1,3]` then `[4,6]` | 2 |

`best` is the larger: 100.

**Time complexity:** O(2^n) for the recursion, `n` talks.

**Space complexity:** O(n) auxiliary for the recursion depth and sorted copies.

**Edge cases:** No talks gives zeros; when the rule is right, both numbers match (second example).

**Additional test:** `[[0, 4, 3], [0, 2, 1], [2, 4, 1]]` gives `{ greedy: 2, best: 3 }`.

### Solution 43: Ratio Greedy Fails for Packing

```js
const assert = require('node:assert/strict');

function knapsackGreedyVsBest(items, capacity) {
  const byRatio = [...items].sort((a, b) => b[0] / b[1] - a[0] / a[1]);
  let room = capacity;
  let greedy = 0;
  for (let index = 0; index < byRatio.length; index += 1) {
    if (byRatio[index][1] <= room) {
      greedy += byRatio[index][0];
      room -= byRatio[index][1];
    }
  }

  function bestFrom(index, roomLeft) {
    if (index === items.length) {
      return 0;
    }
    let best = bestFrom(index + 1, roomLeft);
    if (items[index][1] <= roomLeft) {
      best = Math.max(best, items[index][0] + bestFrom(index + 1, roomLeft - items[index][1]));
    }
    return best;
  }
  return { greedy, best: bestFrom(0, capacity) };
}

assert.deepEqual(knapsackGreedyVsBest([[60, 10], [100, 20], [120, 30]], 50), { greedy: 160, best: 220 });
assert.deepEqual(knapsackGreedyVsBest([[10, 5]], 5), { greedy: 10, best: 10 });
assert.deepEqual(knapsackGreedyVsBest([], 5), { greedy: 0, best: 0 });
assert.deepEqual(knapsackGreedyVsBest([[3, 2], [3, 2], [5, 4]], 4), { greedy: 6, best: 6 }); // additional test
console.log('Solution 43: all tests passed');
```

**Approach:** Ratio-first is safe when items can be split, because every kilogram holds the best available value. When items are whole, the last kilograms may be left empty (20 kg here) because the next item no longer fits. The exhaustive recursion tries every subset (skip or take). The counterexample is the pair `{ greedy: 160, best: 220 }`.

**Dry run:** first example, ratios 6, 5, 4.

| item | weight | room before | greedy action | greedy total |
|---|---|---|---|---|
| `[60,10]` | 10 | 50 | take | 60 |
| `[100,20]` | 20 | 40 | take | 160 |
| `[120,30]` | 30 | 20 | does not fit | 160 |

The best subset is the items of weight 20 and 30: 220.

**Time complexity:** O(2^n) for the recursion, `n` items.

**Space complexity:** O(n) auxiliary.

**Edge cases:** No items gives zeros; agreement on some inputs proves nothing (additional test).

**Additional test:** `[[3, 2], [3, 2], [5, 4]]` with capacity 4 gives `{ greedy: 6, best: 6 }`.

### Solution 44: Most Courses Before Deadlines

```js
const assert = require('node:assert/strict');

function mostCourses(courses) {
  const byLastDay = [...courses].sort((a, b) => a[1] - b[1]);
  const taken = [];
  let total = 0;
  for (let index = 0; index < byLastDay.length; index += 1) {
    taken.push(byLastDay[index][0]);
    total += byLastDay[index][0];
    if (total > byLastDay[index][1]) {
      let longest = 0;
      for (let spot = 1; spot < taken.length; spot += 1) {
        if (taken[spot] > taken[longest]) {
          longest = spot;
        }
      }
      total -= taken[longest];
      taken.splice(longest, 1);
    }
  }
  return taken.length;
}

assert.equal(mostCourses([[100, 200], [200, 1300], [1000, 1250], [2000, 3200]]), 3);
assert.equal(mostCourses([[3, 2], [4, 3]]), 0);
assert.equal(mostCourses([]), 0);
assert.equal(mostCourses([[5, 5], [2, 6], [3, 8]]), 2); // additional test
console.log('Solution 44: all tests passed');
```

**Approach:** Deadline order is the right order for any chosen set (Problem 30's exchange). Taking a course tentatively and then dropping the longest one if the schedule overruns keeps the number of courses as large as possible and the total time as small as possible, which leaves the most room for later courses. Here an earlier choice is replaced, but the count never drops below what is already optimal for the courses seen so far.

**Dry run:** sorted by last day: `[100,200]`, `[1000,1250]`, `[200,1300]`, `[2000,3200]`.

| course | total after adding | over the deadline? | dropped | count |
|---|---|---|---|---|
| 100 | 100 | no | | 1 |
| 1000 | 1100 | no (<= 1250) | | 2 |
| 200 | 1300 | no (<= 1300) | | 3 |
| 2000 | 3300 | yes (> 3200) | 2000 | 3 |

**Time complexity:** O(n²), `n` courses (the longest-search is a scan); a max-heap brings it to O(n log n).

**Space complexity:** O(n) auxiliary.

**Edge cases:** A course longer than its own deadline is added and dropped at once; empty input gives 0.

**Additional test:** `[[5, 5], [2, 6], [3, 8]]` gives `2`.

### Solution 45: Unique Frequencies by Deletion

```js
const assert = require('node:assert/strict');

function deletionsForUniqueCounts(text) {
  const counts = {};
  for (let index = 0; index < text.length; index += 1) {
    counts[text[index]] = (counts[text[index]] || 0) + 1;
  }
  const biggestFirst = Object.values(counts).sort((a, b) => b - a);
  let cap = Infinity;
  let deletions = 0;
  for (let index = 0; index < biggestFirst.length; index += 1) {
    const use = Math.min(biggestFirst[index], cap);
    deletions += biggestFirst[index] - use;
    cap = Math.max(use - 1, 0);
  }
  return deletions;
}

assert.equal(deletionsForUniqueCounts('aaabbbcc'), 2);
assert.equal(deletionsForUniqueCounts('aab'), 0);
assert.equal(deletionsForUniqueCounts('ceabaacb'), 2);
assert.equal(deletionsForUniqueCounts(''), 0);
assert.equal(deletionsForUniqueCounts('aabb'), 1); // additional test
console.log('Solution 45: all tests passed');
```

**Approach:** Handle counts from largest to smallest. Each count may stay as it is if it is lower than the previous allowed count (`cap`), otherwise it is cut down to `cap`, the highest free value; cutting further wastes deletions. After a count uses value `u`, the next may use at most `u - 1`, but never below 0 (several fully deleted letters may all be 0).

**Dry run:** `'aaabbbcc'`, counts `3, 3, 2`.

| count | cap before | use | deletions | cap after |
|---|---|---|---|---|
| 3 | Infinity | 3 | 0 | 2 |
| 3 | 2 | 2 | 1 | 1 |
| 2 | 1 | 1 | 2 | 0 |

**Time complexity:** O(n + d log d), `n` the text length and `d` the number of distinct letters.

**Space complexity:** O(d) auxiliary.

**Edge cases:** Empty text gives 0; counts already distinct need no deletion.

**Additional test:** `'aabb'` (counts 2, 2) gives `1`.

### Solution 46: Smallest Distinct Subsequence

```js
const assert = require('node:assert/strict');

function smallestDistinctSubsequence(text) {
  const lastIndex = {};
  for (let index = 0; index < text.length; index += 1) {
    lastIndex[text[index]] = index;
  }
  const stack = [];
  const kept = {};
  for (let index = 0; index < text.length; index += 1) {
    const letter = text[index];
    if (kept[letter]) {
      continue;
    }
    while (stack.length > 0 && stack[stack.length - 1] > letter && lastIndex[stack[stack.length - 1]] > index) {
      kept[stack.pop()] = false; // it will come again later, so it can be dropped for now
    }
    stack.push(letter);
    kept[letter] = true;
  }
  return stack.join('');
}

assert.equal(smallestDistinctSubsequence('bcabc'), 'abc');
assert.equal(smallestDistinctSubsequence('cbacdcbc'), 'acdb');
assert.equal(smallestDistinctSubsequence(''), '');
assert.equal(smallestDistinctSubsequence('aaa'), 'a'); // additional test
console.log('Solution 46: all tests passed');
```

**Approach:** Dictionary order cares about the earliest position, so a smaller letter should come as early as possible. When a smaller letter arrives, any bigger letter on the stack can be removed if it appears again later (so we do not lose it). If it never appears again, it must stay. Combining the last-seen table (from Partition Labels) with a stack gives O(n).

**Dry run:** `'bcabc'`, last indexes `b:3, c:4, a:2`.

| index | letter | action | stack |
|---|---|---|---|
| 0 | b | push | b |
| 1 | c | push | b c |
| 2 | a | pop c (last 4 > 2), pop b (last 3 > 2), push | a |
| 3 | b | push | a b |
| 4 | c | push | a b c |

**Time complexity:** O(n), `n` the text length (each letter is pushed and popped at most once).

**Space complexity:** O(1) auxiliary for 26 letters, O(n) total with the stack.

**Edge cases:** Empty text gives `''`; one repeated letter gives that letter.

**Additional test:** `'aaa'` gives `'a'`.

### Solution 47: Largest Non-Decreasing Number

```js
const assert = require('node:assert/strict');

function largestNonDecreasing(limit) {
  const digits = String(limit).split('').map(Number);
  let marker = digits.length;
  for (let index = digits.length - 1; index >= 1; index -= 1) {
    if (digits[index - 1] > digits[index]) {
      digits[index - 1] -= 1;
      marker = index;
    }
  }
  for (let index = marker; index < digits.length; index += 1) {
    digits[index] = 9;
  }
  return Number(digits.join(''));
}

assert.equal(largestNonDecreasing(332), 299);
assert.equal(largestNonDecreasing(1234), 1234);
assert.equal(largestNonDecreasing(10), 9);
assert.equal(largestNonDecreasing(0), 0);
assert.equal(largestNonDecreasing(120), 119); // additional test
console.log('Solution 47: all tests passed');
```

**Approach:** If a digit is bigger than the one after it, the number is too big at that spot. Lowering that digit by one makes the number smaller than the limit, and then every digit after it can be 9, the largest possible. Going right to left finds the leftmost such drop last, so the lowered digits chain correctly (`332` lowers the second 3 and then the first).

**Dry run:** `332` (digits 3, 3, 2).

| index | compare | action | digits | marker |
|---|---|---|---|---|
| 2 | 3 > 2 | lower digit 1 | 3, 2, 2 | 2 |
| 1 | 3 > 2 | lower digit 0 | 2, 2, 2 | 1 |
| fill | from index 1 | set to 9 | 2, 9, 9 | |

**Time complexity:** O(d), `d` the number of digits.

**Space complexity:** O(d) auxiliary for the digit array.

**Edge cases:** Already non-decreasing numbers are unchanged; `10` becomes `09`, which is 9.

**Additional test:** `largestNonDecreasing(120)` is `119`.

### Solution 48: Hands of Consecutive Cards

```js
const assert = require('node:assert/strict');

function canFormHands(cards, groupSize) {
  if (cards.length % groupSize !== 0) {
    return false;
  }
  const counts = new Map();
  for (let index = 0; index < cards.length; index += 1) {
    counts.set(cards[index], (counts.get(cards[index]) || 0) + 1);
  }
  const values = [...counts.keys()].sort((a, b) => a - b);
  for (let index = 0; index < values.length; index += 1) {
    const start = values[index];
    const groups = counts.get(start);
    if (groups > 0) {
      for (let offset = 0; offset < groupSize; offset += 1) {
        const have = counts.get(start + offset) || 0;
        if (have < groups) {
          return false;
        }
        counts.set(start + offset, have - groups);
      }
    }
  }
  return true;
}

assert.equal(canFormHands([1, 2, 3, 6, 2, 3, 4, 7, 8], 3), true);
assert.equal(canFormHands([1, 2, 3, 4, 5], 4), false);
assert.equal(canFormHands([], 3), true);
assert.equal(canFormHands([1, 2, 4, 5], 2), true); // additional test: two separate pairs
assert.equal(canFormHands([1, 3], 2), false);
console.log('Solution 48: all tests passed');
```

**Approach:** The smallest card left cannot be inside a group as anything but its lowest card, because nothing smaller remains to be below it. So every copy of the smallest value starts a group and needs the next `groupSize - 1` values. Taking `groups` copies at once handles duplicates. If any required value is short, no split exists.

**Dry run:** counts `1:1, 2:2, 3:2, 4:1, 6:1, 7:1, 8:1`, group size 3.

| start value | groups | values reduced | result |
|---|---|---|---|
| 1 | 1 | 1, 2, 3 (counts now 2:1, 3:1) | ok |
| 2 | 1 | 2, 3, 4 (counts now 3:0, 4:0) | ok |
| 3, 4 | 0 | skipped | ok |
| 6 | 1 | 6, 7, 8 | ok |

The result is `true`.

**Time complexity:** O(n log n + n * g) with `n` cards and `g` the group size (sorting the distinct values, then at most `n / g` groups of `g` lookups, so O(n)) after sorting.

**Space complexity:** O(d) auxiliary for the `Map` and sorted keys, `d` distinct values.

**Edge cases:** A count that is not a multiple of the group size fails at once; gaps in values fail on lookup.

**Additional test:** `[1, 2, 4, 5]` with group size 2 gives `true`, and `[1, 3]` gives `false`.

### Solution 49: Check the Exchange by Brute Force

```js
const assert = require('node:assert/strict');

function compareOrders(durations) {
  const shortestFirst = [...durations].sort((a, b) => a - b);
  let clock = 0;
  let greedyTotal = 0;
  for (let index = 0; index < shortestFirst.length; index += 1) {
    greedyTotal += clock;
    clock += shortestFirst[index];
  }

  const used = durations.map(() => false);
  function place(timeNow, totalSoFar, placed) {
    if (placed === durations.length) {
      return totalSoFar;
    }
    let best = Infinity;
    for (let index = 0; index < durations.length; index += 1) {
      if (!used[index]) {
        used[index] = true;
        best = Math.min(best, place(timeNow + durations[index], totalSoFar + timeNow, placed + 1));
        used[index] = false;
      }
    }
    return best;
  }
  return [greedyTotal, place(0, 0, 0)];
}

assert.deepEqual(compareOrders([3, 1, 2]), [4, 4]);
assert.deepEqual(compareOrders([4]), [0, 0]);
assert.deepEqual(compareOrders([]), [0, 0]);
assert.deepEqual(compareOrders([5, 2, 9, 1]), [12, 12]); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** The greedy total uses the sorted order. The brute force chooses, for each position in turn, any unused job (choose, explore, un-choose), tracking the clock and the total waiting. At the end it returns the smallest total over all `n!` orders. Equal numbers on many inputs support the exchange argument of Problem 14 (they do not replace the proof, but a mismatch would disprove it).

**Dry run:** `[3, 1, 2]`, all six orders.

| order | waits | total |
|---|---|---|
| 1, 2, 3 | 0, 1, 3 | 4 |
| 1, 3, 2 | 0, 1, 4 | 5 |
| 2, 1, 3 | 0, 2, 3 | 5 |
| 2, 3, 1 | 0, 2, 5 | 7 |
| 3, 1, 2 | 0, 3, 4 | 7 |
| 3, 2, 1 | 0, 3, 5 | 8 |

The smallest is 4, equal to the greedy total.

**Time complexity:** O(n! * n) for the recursion, `n` jobs (about O(n log n) for the greedy part).

**Space complexity:** O(n) auxiliary for `used` and the recursion depth.

**Edge cases:** Empty and single-job inputs give `[0, 0]`.

**Additional test:** `[5, 2, 9, 1]` gives `[12, 12]`.

### Solution 50: Stress Test a Greedy Rule

```js
const assert = require('node:assert/strict');

function firstCounterexample(rule, best, inputs) {
  for (let index = 0; index < inputs.length; index += 1) {
    if (rule(inputs[index]) !== best(inputs[index])) {
      return inputs[index];
    }
  }
  return null;
}

assert.equal(firstCounterexample(n => n * 2, n => n + n, [1, 2, 3]), null);
assert.equal(firstCounterexample(n => n * n, n => n * 2, [0, 1, 2, 3]), 1);
assert.equal(firstCounterexample(n => n, n => n + 1, []), null);

// Additional test: the shelf from the lesson. Largest-first is the rule, trying every subset is the check.
function shelfGreedy(setup) {
  const largestFirst = [...setup.items].sort((a, b) => b - a);
  let used = 0;
  for (let index = 0; index < largestFirst.length; index += 1) {
    if (used + largestFirst[index] <= setup.capacity) {
      used += largestFirst[index];
    }
  }
  return used;
}

function shelfBest(setup, index = 0, capacity = setup.capacity) {
  if (index === setup.items.length) {
    return 0;
  }
  let best = shelfBest(setup, index + 1, capacity);
  if (setup.items[index] <= capacity) {
    best = Math.max(best, setup.items[index] + shelfBest(setup, index + 1, capacity - setup.items[index]));
  }
  return best;
}

const setups = [{ items: [4, 3, 2], capacity: 9 }, { items: [6, 5, 5], capacity: 10 }, { items: [1], capacity: 1 }];
assert.deepEqual(firstCounterexample(shelfGreedy, (setup) => shelfBest(setup), setups), { items: [6, 5, 5], capacity: 10 });
console.log('Solution 50: all tests passed');
```

**Approach:** The function walks through the inputs and returns at the first mismatch. It does not care what the inputs are, only that `rule` and `best` accept them, so one tool tests any greedy rule. The additional test reuses the shelf from the lesson and finds exactly the counterexample `[6, 5, 5]`; the two earlier setups agree.

**Dry run:** `firstCounterexample(n => n * n, n => n * 2, [0, 1, 2, 3])`.

| input | rule | best | equal? |
|---|---|---|---|
| 0 | 0 | 0 | yes |
| 1 | 1 | 2 | no: return 1 |

**Time complexity:** O(k * (cost of rule + cost of best)) for `k` inputs; the brute-force checker is usually the expensive one.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No inputs gives `null`; a `null` result only means "no counterexample among these inputs", not a proof.

**Additional test:** the shelf setups above return `{ items: [6, 5, 5], capacity: 10 }`.


