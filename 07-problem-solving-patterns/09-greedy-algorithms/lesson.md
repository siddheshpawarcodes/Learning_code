# Greedy Algorithms

> **Phase 7 · Topic 9 of 16 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Divide and Conquer](../../07-problem-solving-patterns/08-divide-and-conquer/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

A cashier handing back change, a calendar app squeezing in as many meetings as possible, a delivery van deciding where to refuel, a file compressor shrinking a photo: each one makes a series of decisions, and each decision can be made by asking one small question, "what looks best right now?" An algorithm that answers that question at every step, never goes back, and still ends with the best overall result is called **greedy**.

Greedy ideas appear all over real programs and in DSA:

- **Scheduling:** choose the most talks for one room, order jobs so the average wait is smallest, meet deadlines.
- **Compression:** Huffman coding gives short codes to frequent letters by repeatedly merging the two lightest items.
- **Reachability:** can a game character hop across a row of tiles, can a car finish a circular route?
- **Cutting text and data into pieces:** split a log into the most independent chunks.
- **Interview questions:** jump game, gas station, partition labels and many more are standard.

Greedy code is usually short, fast (often one sort plus one pass) and needs little memory. The difficulty is not the code. The difficulty is knowing **when the shortcut is allowed**. Greedy sometimes gives a wrong answer without any error message. This topic teaches both the recipes and the habit of testing a greedy rule before you trust it.

## B. Prerequisites

You should already be comfortable with these ideas. Each item links to the lesson that taught it.

- Arrays, indexes, `length` and loops: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Loops](../../01-javascript-fundamentals/07-loops/lesson.md).
- Functions with parameters and return values: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md).
- Sorting with a comparator, for example `sort((a, b) => a - b)`: [Sorting Basics](../../03-javascript-for-dsa/03-sorting-basics/lesson.md) and [Sorting as a Problem-Solving Tool](../../06-searching-and-sorting/08-sorting-based-problem-solving/lesson.md).
- Copying an array before changing it: [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Big O for time and extra space: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).
- Comparing a brute-force idea with a faster one: [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md).
- Recursion that tries every choice (we use it to check greedy answers): [Recursion and Backtracking](../../07-problem-solving-patterns/07-recursion-and-backtracking/lesson.md).
- Tracing code by hand in a table: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).

## C. Explanation from zero

### C.1 The hungry hiker

A hiker stands at a junction with a bag of snacks and no map. At every junction she takes the path that climbs the least. She never looks ahead and never walks back. That is a **greedy strategy**: at each step, pick the option that looks best by a simple rule, commit to it, and move on.

Compare this with two other ways of working:

- **Brute force** tries every possible sequence of choices and keeps the best. It is always right but can be far too slow.
- **Greedy** tries one sequence, the one the rule suggests. It is fast, but it is only right when the rule is **safe**.

So there are two questions for every greedy idea: *what is the rule?* and *why can it never hurt?*

### C.2 The two ingredients

A greedy algorithm has two ingredients:

1. **The greedy choice**: the rule that picks the next option, such as "the talk that ends first".
2. **Safety**: a reason why, after taking that option, an optimal answer still exists. In other words, the choice did not close any door that the best answer needs.

Once a choice is made it is **never undone**. This is the difference from backtracking (try, undo, try again) and from dynamic programming (later topic: remember many partial answers). Greedy keeps one running answer and a small amount of state, such as "when does my last talk end?".

Most greedy solutions have one of these shapes:

| Shape | What happens | Examples in this topic |
|---|---|---|
| Sort, then scan | Order the items by a clever key, then take items that still fit | activity selection, deadlines, Huffman merging |
| One pass with a running summary | Keep the best "reach", balance or tank so far | jump game, gas station, buying on every rise |
| Last-seen table, then cut | Record where something ends, then cut as early as is safe | partition labels |

### C.3 The exchange argument: a proof in plain words

How can we be sure a rule is safe? The standard tool is the **exchange argument**. Take any best answer. Show that you can swap one of its choices for the greedy choice without making it worse. Repeat the swap, and you turn the best answer into the greedy answer. So the greedy answer is also best.

Here is the argument for activity selection. We want the most talks in one room, and no two talks may overlap. Suppose the best schedule starts with some talk `X`, while the greedy rule picks talk `G`, which ends no later than `X`. Replace `X` by `G`. Because `G` ends no later, everything that came after `X` still fits after `G`. The schedule has the same number of talks, so it is still best, and now it begins with the greedy choice. Repeat for the second talk, the third and so on.

Second example, task order. Two jobs wait in a queue, a long one and a short one. If the long job goes first, the short job waits for the long time. If the short job goes first, the long job waits only for the short time. The swap lowers the total waiting. So "shortest job first" is safe when we want the smallest total waiting time.

When you cannot find a swap that never hurts, be suspicious. That is often a sign that the rule is wrong.

### C.4 When greedy fails

A rule that works on many inputs is not necessarily a correct rule. A **counterexample** is one small input where the rule gives a worse answer than the best possible. One counterexample is enough to throw a rule away.

Fill a shelf of capacity 10 as full as possible with items of sizes `6`, `5` and `5`. The rule "largest item first" takes 6, then cannot fit another 5 (6 + 5 is 11), and stops at 6. The best is `5 + 5 = 10`. The largest item blocked a better combination, and because greedy never undoes a choice, it cannot repair that.

Another trap: going downhill by always choosing the smaller next step can walk into a dead end that a longer route would have avoided. The warning signs are:

- Choices that **block each other in a way the rule cannot see** (the 6 blocked two 5s).
- Items with **two competing qualities**, such as value and weight, where one number hides the other.
- A choice whose cost shows up only **later**.

A good habit is the **stress test**: write the greedy rule, write a slow brute force that tries every option and so can be trusted, run both on many small inputs and look for a difference. Problems 49 and 50 practise exactly that.

### C.5 Families of greedy problems

**Intervals (activity selection).** Given talks with start and end times, choose the most talks with no overlap. Sort by **end time**, keep `lastEnd`, take a talk when its start is at least `lastEnd`. Sorting by start time or by length does not work (section E, Example 1). Related: how many to cancel so none overlap, and how few arrows burst all balloons.

**Reach (jump game).** Each square tells how far you may jump. Can you reach the last square? Do not try every jump. Keep one number, `furthest`, the furthest square reachable so far. If you stand on a square beyond `furthest`, you were never able to get here.

**Circular route (gas station).** Stations hold some gas and the road to the next costs some gas. From which station can you finish one lap? Two facts do the work: if the total gas is at least the total cost, a valid start exists; and if a start fails at station `i`, then every station between that start and `i` fails too, so the next candidate is `i + 1`.

**Merging (Huffman style).** To combine piles into one pile, where each merge costs the sum of the two piles, always merge the two lightest. Heavy piles are merged late and so are counted in few sums. For weights `5, 1, 1, 5`: merge `1 + 1 = 2` (cost 2), then `2 + 5 = 7` (cost 7), then `5 + 7 = 12` (cost 12), total 21. Merging left to right costs `6 + 7 + 12 = 25`. Huffman coding builds a code tree the same way, so frequent letters stay near the root and get short codes. A **heap** finds the two lightest items quickly, but for small inputs, sorting again or inserting into a sorted array also works.

**Scheduling.** Many one-machine questions are solved by choosing an order: shortest job first for the least total waiting, earliest deadline first for the least lateness, highest profit first when jobs have deadlines. The skill is deciding which key to sort by.

**Partitioning (partition labels).** Cut a string so that no letter appears in two pieces, with as many pieces as possible. Record each letter's last position. Walk along; the current piece must reach at least the last position of every letter seen in it. When the walker arrives at the piece's farthest end, cut. For `ababcbacadefegdehijhklij` the pieces have sizes 9, 7 and 8.

### C.6 A checklist for a new problem

1. Say the goal in one sentence (most, fewest, smallest total, yes or no).
2. Propose a greedy rule. Often it is a sort key plus a scan.
3. Try to build a counterexample for that rule with 3 or 4 items.
4. If none appears, sketch the exchange argument.
5. Confirm with a brute force on small inputs when you can.
6. Write the code, then state the cost: usually O(n log n) for the sort plus O(n) for the scan.

## D. Syntax and rules

There is no new syntax. Greedy solutions use loops, `sort` with a comparator, a few variables and occasionally a `Map`, an object or a small helper.

```text
Template 1: sort, then scan            Template 2: one pass, running summary
sort a COPY of items by the key        summary = starting value
state = starting value                 for each item:
chosen = nothing                          if the summary says "stuck": return the failure
for item in sorted order:                 update summary using item
    if item fits with state:           return the success answer
        take it; update state
return chosen
```

Rules, with reasons:

1. **Copy before sorting.** `[...items].sort(...)` changes the copy only. `sort` rearranges the original array, and callers rarely expect their input to change ([References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md)).
2. **Write the comparator so it returns a number.** `(a, b) => a[1] - b[1]` orders pairs by their second value. Never return a boolean.
3. **Say what the key means in a comment.** "Sorted by end time" is the whole idea of activity selection.
4. **Decide the touching rule.** If one talk ends at 5 and another starts at 5, may both be chosen? The statement decides. Use `>=` when touching is allowed and `>` when it is not.
5. **Never undo.** If you feel the need to undo a choice, you are no longer greedy. Ask whether the rule is wrong, or whether the problem needs backtracking or dynamic programming.
6. **Test the failure side.** Include an input where a tempting but wrong rule would fail.
7. **State the cost.** Sorting dominates: O(n log n) time for `n` items. The scan is O(n). Extra space is O(1) for a pure scan and O(n) for the sorted copy.
8. **Guard empty input.** With no items, return the empty answer (0, an empty array, `true`) as the statement says.

## E. Code examples

### Example 1: The most talks in one room (activity selection)

**Problem.** A hall hosts talks given as `[start, end]` pairs. Choose the most talks so that none overlap. A talk may start exactly when another ends.

**Plan.**

```text
make a copy sorted by end time
lastEnd = minus infinity; count = 0
for each talk in that order:
    if talk starts at or after lastEnd: take it; lastEnd = its end; count + 1
return count
```

```js
function mostTalks(talks) {
  const byEnd = [...talks].sort((a, b) => a[1] - b[1]);
  let lastEnd = -Infinity;
  let count = 0;
  for (let index = 0; index < byEnd.length; index += 1) {
    const talk = byEnd[index];
    if (talk[0] >= lastEnd) {
      count += 1;
      lastEnd = talk[1];
    }
  }
  return count;
}

console.log(mostTalks([[1, 4], [3, 5], [0, 6], [5, 7], [3, 9], [6, 10]]));
console.log(mostTalks([[1, 5], [4, 7], [6, 10]]));
console.log(mostTalks([]));
```

```output
2
2
0
```

**Line by line.**

1. `[...talks].sort(...)` copies the array so the caller's order stays untouched, then sorts the copy by the second number of each pair, the end time.
2. `lastEnd = -Infinity` means "nothing chosen yet", so the first talk always fits.
3. `talk[0] >= lastEnd` asks whether this talk starts after the previous chosen talk is over.
4. Taking a talk sets `lastEnd` to its end. Because the list is sorted by end time, the earliest possible `lastEnd` is always kept.
5. The second call is the "trap": the short middle talk `[4, 7]` would block both neighbours if we chose it first, but earliest finish takes `[1, 5]` and `[6, 10]`.

Cost: O(n log n) time for the sort, O(n) extra space for the copy, with `n` talks.

### Example 2: Can we reach the last square? (jump game)

**Problem.** `jumps[i]` is the longest hop allowed from square `i`. Starting at square 0, can we reach the last square?

**Plan.** Keep `furthest`, the furthest index reachable so far. Visit squares left to right. A square beyond `furthest` is unreachable, and so is everything after it.

```js
function canReachEnd(jumps) {
  let furthest = 0;
  for (let index = 0; index < jumps.length; index += 1) {
    if (index > furthest) {
      return false;
    }
    furthest = Math.max(furthest, index + jumps[index]);
  }
  return true;
}

console.log(canReachEnd([2, 3, 1, 1, 4]));
console.log(canReachEnd([3, 2, 1, 0, 4]));
console.log(canReachEnd([0]));
```

```output
true
false
true
```

**Line by line.**

1. `furthest = 0`: at the start we can only stand on square 0.
2. `if (index > furthest)`: we are looking at a square we could never have stepped on, so we stop with `false`.
3. `index + jumps[index]` is the furthest square a hop from here reaches. `Math.max` keeps the better of the old and new reach. This is the only information about the past we need, which is why the algorithm is greedy.
4. Falling out of the loop means every square was reachable, including the last one.

For `[3, 2, 1, 0, 4]` every square up to index 3 can reach at most index 3, and the `0` there is a wall, so square 4 fails. Cost: O(n) time, O(1) extra space.

### Example 3: Where do we start the lap? (gas station)

**Problem.** Station `i` gives `gas[i]` litres and the road to the next station costs `cost[i]`. The stations form a circle. Return the index to start from to finish one lap with an empty tank at the start, or `-1` if no start works.

**Plan.** Track `total` (gas minus cost over everything) and `tank` (for the current candidate start). When `tank` drops below 0, no station from the candidate to here can be a start, so the next candidate is `index + 1` with an empty tank. At the end the answer is the candidate when `total >= 0`.

```js
function circuitStart(gas, cost) {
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

console.log(circuitStart([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]));
console.log(circuitStart([2, 3, 4], [3, 4, 3]));
```

```output
3
-1
```

**Line by line.**

1. `change` is the net gas gained at one station: positive means a surplus, negative a deficit.
2. `total` ignores the candidate; it checks whether one lap is possible at all. If everything adds up below zero, no start works.
3. `tank` belongs to the current candidate. A negative tank means the candidate ran dry before station `index + 1`.
4. After a failure, `start = index + 1` and `tank = 0` restart the test. Why can we skip the stations in between? Any station `s` between the old start and the failure point arrives with a tank of at least 0 (otherwise the old start would have failed earlier), so starting at `s` with an empty tank is never better and also fails at `index`.
5. `total >= 0` guarantees that the last candidate can wrap around, because the part before it was all deficit.

Cost: O(n) time, O(1) extra space.

### Example 4: A rule that looks right and is wrong

**Problem.** Fill a shelf of capacity `capacity` as full as possible with items that cannot be split. Compare the greedy rule "largest item that fits, first" with an exhaustive check.

**Plan.** The exhaustive check is recursion: for each item, either skip it or take it, and keep the better result. This is brute force, slow for large inputs but easy to trust on small ones.

```js
function greedyFill(items, capacity) {
  const largestFirst = [...items].sort((a, b) => b - a);
  let used = 0;
  for (let index = 0; index < largestFirst.length; index += 1) {
    if (used + largestFirst[index] <= capacity) {
      used += largestFirst[index];
    }
  }
  return used;
}

function bestFill(items, capacity, index = 0) {
  if (index === items.length) {
    return 0;
  }
  let best = bestFill(items, capacity, index + 1);
  if (items[index] <= capacity) {
    const withItem = items[index] + bestFill(items, capacity - items[index], index + 1);
    best = Math.max(best, withItem);
  }
  return best;
}

console.log(greedyFill([6, 5, 5], 10), bestFill([6, 5, 5], 10));
console.log(greedyFill([4, 3, 2], 9), bestFill([4, 3, 2], 9));
```

```output
6 10
9 9
```

**Line by line.**

1. `greedyFill` sorts largest first and takes every item that still fits. It never revisits a taken item.
2. `bestFill` is recursion with a default parameter `index = 0`. The base case, no items left, adds 0. It first computes the best result when skipping the item, then, if the item fits, the best result when taking it.
3. On `[6, 5, 5]` greedy gets 6 and brute force gets 10: a counterexample, so the rule is not correct for this problem.
4. On `[4, 3, 2]` both give 9, and that is the lesson: **agreeing on some inputs proves nothing**. Only a proof, or a counterexample hunt over many inputs, tells you.

## F. Manual dry runs

### Dry run 1: Activity selection

Talks sorted by end time: `[1,4]`, `[3,5]`, `[0,6]`, `[5,7]`, `[3,9]`, `[6,10]`. Start with `lastEnd = -Infinity` and `count = 0`.

| talk | `talk[0] >= lastEnd`? | action | `lastEnd` | `count` |
|---|---|---|---|---|
| `[1,4]` | 1 >= -Infinity, yes | take | 4 | 1 |
| `[3,5]` | 3 >= 4, no | skip | 4 | 1 |
| `[0,6]` | 0 >= 4, no | skip | 4 | 1 |
| `[5,7]` | 5 >= 4, yes | take | 7 | 2 |
| `[3,9]` | 3 >= 7, no | skip | 7 | 2 |
| `[6,10]` | 6 >= 7, no | skip | 7 | 2 |

Answer 2.

### Dry run 2: Gas station

`gas = [1, 2, 3, 4, 5]`, `cost = [3, 4, 5, 1, 2]`, so the `change` values are `-2, -2, -2, 3, 3`.

| index | change | total | tank before reset | start | tank after |
|---|---|---|---|---|---|
| 0 | -2 | -2 | -2 (below 0) | 1 | 0 |
| 1 | -2 | -4 | -2 (below 0) | 2 | 0 |
| 2 | -2 | -6 | -2 (below 0) | 3 | 0 |
| 3 | 3 | -3 | 3 | 3 | 3 |
| 4 | 3 | 0 | 6 | 3 | 6 |

`total` is 0, which is at least 0, so the answer is `start = 3`.

### Dry run 3: Jump game that fails

`jumps = [3, 2, 1, 0, 4]`, `furthest` starts at 0.

| index | `index > furthest`? | `index + jumps[index]` | `furthest` after |
|---|---|---|---|
| 0 | no | 3 | 3 |
| 1 | no | 3 | 3 |
| 2 | no | 3 | 3 |
| 3 | no | 3 | 3 |
| 4 | yes (4 > 3) | not reached | return `false` |

## G. Common mistakes

### Mistake 1: Sorting by the wrong key

**What you will see.** A wrong, smaller answer with no error.

```js
function mostTalksByLength(talks) {
  const byLength = [...talks].sort((a, b) => (a[1] - a[0]) - (b[1] - b[0]));
  const chosen = [];
  for (let index = 0; index < byLength.length; index += 1) {
    const talk = byLength[index];
    let free = true;
    for (let other = 0; other < chosen.length; other += 1) {
      if (talk[0] < chosen[other][1] && chosen[other][0] < talk[1]) {
        free = false;
      }
    }
    if (free) {
      chosen.push(talk);
    }
  }
  return chosen.length;
}

console.log(mostTalksByLength([[1, 5], [4, 7], [6, 10]]));
```

```output
1
```

**Why it happens.** The shortest talk `[4, 7]` overlaps both others, so choosing it first blocks two talks to gain one. Earliest finish found 2 (Example 1).

**How to fix it.** Sort by end time, and test any new rule against a small counterexample before trusting it.

### Mistake 2: Mutating the caller's array with `sort`

**What you will see.** The list the caller passed in comes back in a different order, and later code that relied on the original order misbehaves.

```js
function sortedByEndBad(talks) {
  return talks.sort((a, b) => a[1] - b[1]);
}

const schedule = [[6, 10], [1, 5]];
sortedByEndBad(schedule);
console.log(schedule[0]);
```

```output
[ 1, 5 ]
```

**Why it happens.** `sort` rearranges the array it is called on. The function sorted the caller's `schedule` itself, so its first item is now the talk that ends earliest.

**How to fix it.** Sort a copy: `[...talks].sort(...)`.

### Mistake 3: A comparator that returns a boolean

**What you will see.** The array looks unsorted, with no error.

```js
const talks = [[6, 10], [1, 5], [3, 7]];
talks.sort((a, b) => a[1] > b[1]);
console.log(JSON.stringify(talks));
```

```output
[[6,10],[1,5],[3,7]]
```

**Why it happens.** A comparator must return a negative number, zero or a positive number. `true` and `false` become 1 and 0, and the sort never sees a negative answer, so it leaves the order alone.

**How to fix it.** Return a number: `(a, b) => a[1] - b[1]`.

### Mistake 4: Forgetting the total check in the gas station

**What you will see.** An index is returned for a route that cannot be completed.

```js
function circuitStartBad(gas, cost) {
  let tank = 0;
  let start = 0;
  for (let index = 0; index < gas.length; index += 1) {
    tank += gas[index] - cost[index];
    if (tank < 0) {
      start = index + 1;
      tank = 0;
    }
  }
  return start;
}

console.log(circuitStartBad([2, 3, 4], [3, 4, 3]));
```

```output
2
```

**Why it happens.** Station 2 has a surplus of 1, but the stations before it burned 2 litres in total, so no start finishes the lap. Without `total`, the code reports the last candidate anyway.

**How to fix it.** Keep `total` and return `-1` when it is below 0 (Example 3).

### Mistake 5: Using `>` when touching talks are allowed

**What you will see.** Too few talks are chosen.

```js
function mostTalksStrict(talks) {
  const byEnd = [...talks].sort((a, b) => a[1] - b[1]);
  let lastEnd = -Infinity;
  let count = 0;
  for (let index = 0; index < byEnd.length; index += 1) {
    if (byEnd[index][0] > lastEnd) {
      count += 1;
      lastEnd = byEnd[index][1];
    }
  }
  return count;
}

console.log(mostTalksStrict([[1, 3], [3, 5]]));
```

```output
1
```

**Why it happens.** The talk `[3, 5]` starts at exactly the moment `[1, 3]` ends. If that is allowed, the check must be `>=`.

**How to fix it.** Read the statement for the touching rule and use `>=` (touching allowed) or `>` (not allowed) on purpose.

### Mistake 6: Always taking the full jump

**What you will see.** `false` for a row that can be crossed.

```js
function canReachEndWalking(jumps) {
  let position = 0;
  while (position < jumps.length - 1) {
    if (jumps[position] === 0) {
      return false;
    }
    position += jumps[position];
  }
  return true;
}

console.log(canReachEndWalking([2, 2, 0, 1]));
```

```output
false
```

**Why it happens.** The numbers are the **longest** hop allowed, not the required hop. From square 0 we can land on square 1 and then hop to square 3. Taking the longest hop each time lands on the `0` and gets stuck.

**How to fix it.** Track the furthest reach and let every square up to it be a possible standing place (Example 2).

## H. Guided exercises

### Guided exercise 1: Predict the selection

Talks are `[0, 3]`, `[2, 4]`, `[3, 6]` and `[5, 8]`, and touching is allowed. Which does earliest finish choose?

<details><summary>Check your answer</summary>

Sorted by end time the list is already `[0,3]`, `[2,4]`, `[3,6]`, `[5,8]`. Take `[0,3]` (`lastEnd` becomes 3). `[2,4]` starts at 2, which is less than 3: skip. `[3,6]` starts at 3, which is at least 3: take (`lastEnd` becomes 6). `[5,8]` starts at 5, less than 6: skip. Two talks: `[0,3]` and `[3,6]`.

</details>

### Guided exercise 2: Break a rule

The rule "choose the talk that starts first, then the next one that fits" is proposed for activity selection. Find a counterexample with three talks.

<details><summary>Check your answer</summary>

Take `[0, 10]`, `[1, 2]` and `[3, 4]`. The rule starts with `[0, 10]`, which overlaps both others, so it chooses 1 talk. The best choice is `[1, 2]` and `[3, 4]`: 2 talks. The long early talk blocked two short ones.

</details>

### Guided exercise 3: Cheapest merging

Merge piles of weight `3, 4, 5, 9` into one pile, always merging the two lightest. Each merge costs the sum of the two piles. What is the total cost?

<details><summary>Check your answer</summary>

Merge `3 + 4 = 7` (cost 7), leaving `5, 7, 9`. Merge `5 + 7 = 12` (cost 12), leaving `9, 12`. Merge `9 + 12 = 21` (cost 21). The total is `7 + 12 + 21 = 40`.

</details>

### Guided exercise 4: Is a lap possible?

Gas is `[3, 1, 1]` and the costs are `[1, 2, 2]`. What are the `change` values, is the lap possible, and which start does the scan return?

<details><summary>Check your answer</summary>

The changes are `3 - 1 = 2`, `1 - 2 = -1` and `1 - 2 = -1`. The total is 0, so a lap is possible. The tank goes 2, 1, 0 and never drops below 0, so the start stays at 0. The answer is 0.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems that move from direct use of a greedy choice to classic interview questions, then to problems about when greedy fails, followed by full solutions with dry runs and complexity notes.

Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson. Before coding each one, say the greedy rule aloud.
2. Re-read section G (common mistakes), then attempt 11 to 20.
3. For 21 to 30, build a small counterexample against one wrong rule before you code the right one.
4. For 31 to 40, write down the exchange argument in a sentence or two.
5. Treat 41 to 50 as interview practice, and run your own brute force on small inputs to check your answers.
6. Do not open a solution until you have attempted the problem.

## J. Mastery checklist

- [ ] I can explain the greedy choice and why a safe choice never closes the door on a best answer.
- [ ] I can write the exchange argument for earliest-finish activity selection in my own words.
- [ ] I can give a counterexample that shows "largest item first" is wrong for filling a shelf.
- [ ] I can write activity selection from memory, including the `>=` or `>` decision for touching talks.
- [ ] I can solve the jump game with one `furthest` variable and explain why a square beyond it is unreachable.
- [ ] I can solve the gas station problem in one pass and explain why a failed start rules out all stations before the failure.
- [ ] I can compute a Huffman-style merge cost by hand and say why the two lightest piles are merged first.
- [ ] I can find the cut points of partition labels with a last-seen table.
- [ ] I can pick a sort key for a scheduling question (shortest job, earliest deadline, highest profit).
- [ ] I can compare a greedy rule with a brute force on small inputs and read the difference.

## K. Revision

### Recap

A greedy algorithm builds an answer by taking the option that looks best by a simple rule, never undoing it. It is correct only when the rule is safe, which an exchange argument shows: any best answer can be changed to use the greedy choice without getting worse. Typical shapes are sort then scan (activity selection, deadlines, merging) and a single pass with a running summary (jump game, gas station, partition labels). Tempting rules can fail, such as largest item first when filling a shelf, so every new rule deserves a counterexample hunt and a small brute-force comparison. The cost is usually O(n log n) for sorting and O(n) for scanning.

### Rules to remember

- Say the greedy rule, then say why it is safe (exchange argument) or find a counterexample.
- Never undo a choice. Needing to undo means the rule or the pattern is wrong.
- Activity selection: sort by end time, take a talk when it starts at or after `lastEnd`.
- Jump game: keep the furthest reach; a square beyond it is unreachable.
- Gas station: total gas at least total cost means a start exists; a failure at `i` moves the candidate to `i + 1`.
- Merging: always combine the two lightest items; scheduling: pick the sort key that makes every swap harmless.
- Copy before sorting, return numbers from comparators, and decide the touching rule on purpose.
- Agreement on a few inputs proves nothing; test greedy against brute force on many small inputs.

### Self-test

1. What are the two ingredients of every greedy algorithm?

<details><summary>Answer</summary>

The greedy choice (the rule that picks the next option) and the reason it is safe (after taking it, a best answer still exists). Without the second ingredient the code is only a guess.

</details>

2. In an exchange argument for activity selection, why can the first talk of a best schedule be replaced by the talk that finishes first?

<details><summary>Answer</summary>

The earliest-finishing talk ends no later than any other talk, so everything that fit after the replaced talk still fits after it. The count of talks does not change, so the schedule is still best.

</details>

3. Give a counterexample to "choose the shortest talk first".

<details><summary>Answer</summary>

Talks `[1, 5]`, `[4, 7]` and `[6, 10]`. The shortest is `[4, 7]`, which overlaps both others, so the rule picks 1 talk. Earliest finish picks `[1, 5]` and `[6, 10]`: 2 talks.

</details>

4. In the gas station scan, why is the next candidate `index + 1` after the tank goes negative at `index`?

<details><summary>Answer</summary>

Every station between the failed start and `index` was reached with a tank of at least 0, so starting there with an empty tank is never better and also runs dry by `index`. The failure station itself cannot be the start either, since it has a deficit, so the next candidate is `index + 1`.

</details>

5. Why is merging the two lightest piles first the cheapest order for Huffman-style merging?

<details><summary>Answer</summary>

Each pile is counted once in every merge it takes part in. Merging light piles early means the heavy ones join late and appear in few sums. Swapping a heavy pile into an early merge and a light one into a late merge would only raise the total.

</details>

**Previous:** [Divide and Conquer](../08-divide-and-conquer/lesson.md) · **Next:** [Breadth-First Search (BFS)](../10-breadth-first-search/lesson.md)
