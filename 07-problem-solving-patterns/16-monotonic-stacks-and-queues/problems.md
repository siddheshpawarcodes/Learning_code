# Monotonic Stacks and Queues (Introduction): 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 4**
> **Prerequisites:** [Matrix Traversal](../../07-problem-solving-patterns/15-matrix-traversal/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Answer next greater, next smaller, previous greater and previous smaller questions with one pass of a stack of indexes.
- Choose strict or non-strict comparison for equal items, and the default answer for items that are never popped.
- Count pushes and pops to explain why the walk is O(n).
- Handle circular arrays by walking `2n` positions.
- Use the two boundaries of a popped item for histograms, trapped water and the contribution technique.
- Keep a monotonic deque of indexes (with a `head` index) for window maximums and minimums.
- Use greedy stacks that delete items, and recognise which of these tools a question needs.

## The concept in brief

A **monotonic stack** holds the indexes of items whose question ("who is my next bigger neighbour?") is still open. Its values only go one way. A new item pops every item it answers, then joins the stack. A **monotonic deque** does the same at the back, and also drops expired indexes at the front.

| Question | Pop while the top is... | Answer goes to |
|---|---|---|
| Next greater to the right | smaller than the new item | the popped item |
| Next smaller to the right | greater than the new item | the popped item |
| Previous greater to the left | smaller or equal to the new item | the new item (the top that remains) |
| Previous smaller to the left | greater or equal to the new item | the new item |
| Window maximum | smaller or equal (back); expired (front) | the front, once the window is full |

## Syntax and important rules

```text
for index from 0 to n-1:
    while stack not empty and items[index] beats items[top]:
        pop the top   (this is where "answers the popped item" happens)
    (here, if the question is about the new item, read the top)
    push index
```

1. Store **indexes**; read values through them.
2. Decide strict or non-strict comparison before coding; test with equal items.
3. Fill the answer array with the default first. Never-popped items keep it.
4. Check `stack.length > 0` before reading the top.
5. A sentinel step (height `0`, value `-Infinity`) flushes the stack at the end.
6. Circular: walk `2n` positions, push only while `step < n`.
7. Deque: pop the back by value, expire the front by index, and keep a `head` number instead of `shift()`.
8. Time O(n) for `n` items (each index is pushed once and popped once). Auxiliary space O(n), or O(k) for a window deque.

## Worked examples

### Worked Example 1: Distance Back to a Taller Item

**Restate.** For each item, return how many positions back the nearest **strictly bigger** item is, or `0` if there is none. For `[4, 2, 3, 6, 1, 5]`: item 3 (index 2) has the 4 two places back, so `2`. The whole answer is `[0, 1, 2, 0, 1, 2]`.

**Thinking.** This is a **previous greater** question, so the answer belongs to the new item. Pop every top that is smaller or equal, then the top that remains is the nearest bigger item on the left.

```text
stack = []
for each index: pop while items[top] <= items[index]
    distance = (stack empty) ? 0 : index - top
    push index
```

```js
function distanceBackToTaller(values) {
  const distance = [];
  const stack = []; // indexes; values fall from bottom to top
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[stack[stack.length - 1]] <= values[index]) {
      stack.pop();
    }
    distance.push(stack.length === 0 ? 0 : index - stack[stack.length - 1]);
    stack.push(index);
  }
  return distance;
}

console.log(distanceBackToTaller([4, 2, 3, 6, 1, 5]).join(' '));
console.log(distanceBackToTaller([]).length);
```

```output
0 1 2 0 1 2
0
```

**Why.** At index 2 (value 3) the 2 is popped, the 4 stays, so the distance is `2 - 0 = 2`. At index 3 (value 6) everything is popped, so `0`. Time O(n), auxiliary space O(n).

### Worked Example 2: Smallest of Every Window

**Restate.** Return the minimum of each block of `k` neighbours. For `[4, 2, 12, 3, 1, 5]` and `k = 3` the answer is `[2, 2, 1, 1]`.

**Thinking.** The same deque as the lesson, with the comparison flipped: pop back items that are **greater or equal**, so values rise from front to back and the front is the minimum.

```js
function windowMinimums(values, k) {
  const result = [];
  const deque = [];
  let head = 0;
  for (let right = 0; right < values.length; right += 1) {
    while (deque.length > head && values[deque[deque.length - 1]] >= values[right]) {
      deque.pop();
    }
    deque.push(right);
    if (deque[head] <= right - k) {
      head += 1;
    }
    if (right >= k - 1) {
      result.push(values[deque[head]]);
    }
  }
  return result;
}

console.log(windowMinimums([4, 2, 12, 3, 1, 5], 3).join(' '));
console.log(windowMinimums([7], 1).join(' '));
```

```output
2 2 1 1
7
```

**Why.** At `right = 4` the value 1 removes 3 and 12 from the back; the front 2 (index 1) has just expired, so 1 is alone. Time O(n), auxiliary space O(k).

## How to use this file

1. Read the statement and the `Example` block, then say aloud what the stack will hold.
2. Open the hints one at a time. Hint 3 gives the idea, never the finished code.
3. Dry run on paper: one row per item, with the stack after each step.
4. Write your code in a separate file, run it on the examples, and tick the practice boxes.
5. Compare with the solution. Problems 11 to 13 give you buggy code to fix.

Difficulty bands: 1 to 20 are **Beginner**, 21 to 30 **Basic**, 31 to 40 **Intermediate**, 41 to 50 **Medium**. Unless stated, "bigger" means strictly bigger and the answer for "none" is `-1`. A stack is a plain array used with `push` and `pop`.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Next Bigger by Brute Force | Beginner | The two-loop baseline |
| 2 | Stack Snapshots | Beginner | Watching the index stack change |
| 3 | Next Bigger Value | Beginner | Next greater with a stack of indexes |
| 4 | Pops Caused by Each Item | Beginner | Counting pops per arrival |
| 5 | Waiting for a Warmer Day | Beginner | Distances from indexes |
| 6 | Next Smaller Value | Beginner | Flipping the comparison |
| 7 | Previous Smaller Value | Beginner | The answer belongs to the new item |
| 8 | Previous Bigger Value | Beginner | Previous greater, mirror of 7 |
| 9 | Pushes and Pops Total | Beginner | Seeing the O(n) bound |
| 10 | Sunset Rooftops | Beginner | Reading the final stack as the answer |
| 11 | Fix the Equal-Value Slip | Beginner | Debugging `>=` against `>` |
| 12 | Fix the Value Stack | Beginner | Debugging values stored instead of indexes |
| 13 | Fix the Missing Default | Beginner | Debugging unset answers |
| 14 | Price Streak Lengths | Beginner | Stock span with a stack |
| 15 | Next Bigger on a Ring | Beginner | Circular walk of `2n` positions |
| 16 | Nearest Smaller on Both Sides | Beginner | Both neighbours in one pass |
| 17 | Deepest the Stack Gets | Beginner | Space as the maximum stack size |
| 18 | Items Still Waiting at the End | Beginner | What stays on the stack |
| 19 | Look Up the Next Bigger | Beginner | A stack plus a `Map` for queries |
| 20 | Brute Force Against Stack Steps | Beginner | Counting operations of both versions |
| 21 | Days Until a Price Drop | Basic | Next smaller as distance |
| 22 | Widths Where Each Item Is the Smallest | Basic | Both boundaries become a width |
| 23 | Wrap-Around Waiting Days | Basic | Circular distances |
| 24 | Area With This Bar as the Height | Basic | Brute-force rectangle for one bar |
| 25 | Water Above One Bar | Basic | Left and right walls for one bar |
| 26 | Brute Force Window Maximums | Basic | The O(nk) baseline |
| 27 | Trace the Deque | Basic | Reading the live deque |
| 28 | Live Price Streak | Basic | A stack inside a class |
| 29 | Shop Discounts From the Next Cheaper Item | Basic | Next smaller-or-equal |
| 30 | Next Top Scorer | Basic | A stack over objects |
| 31 | Largest Rectangle in a Skyline | Intermediate | Histogram with a sentinel |
| 32 | Sum of Smallest in Every Stretch | Intermediate | The contribution technique |
| 33 | Strongest Reading in Each Window | Intermediate | Window maximum with a deque |
| 34 | Basins Filled Layer by Layer | Intermediate | Trapped water with a stack |
| 35 | Keep the Biggest After Removing k | Intermediate | A greedy stack with a budget |
| 36 | Smallest Pick of k Numbers | Intermediate | A greedy stack with a length floor |
| 37 | Next More Frequent Item | Intermediate | Comparing counts, not values |
| 38 | Hop Pointers Instead of a Stack | Intermediate | Reusing answers instead of a stack |
| 39 | Next Bigger in a Chain | Intermediate | A stack over a linked list |
| 40 | People You Can See Ahead | Intermediate | Counting pops plus one |
| 41 | Sum of Stretch Ranges | Medium | Contribution for maximum and minimum |
| 42 | Longest Calm Stretch | Medium | Two deques inside a variable window |
| 43 | Widest Climb Between Two Days | Medium | A stack of candidates, scanned from the right |
| 44 | Dip After the Peak Pattern | Medium | A stack that remembers a popped value |
| 45 | Stretch Above a Threshold | Medium | Widths against a threshold |
| 46 | Best Jumps With a Window of Reach | Medium | Window maximum feeding a table |
| 47 | Shortest Stretch Reaching a Target | Medium | Prefix sums with a deque |
| 48 | Convoys on a One-Lane Road | Medium | Sorting, then a stack of arrival times |
| 49 | Design a Rolling Max Tracker | Medium | A streaming deque in a class |
| 50 | Best Stretch Through a Checkpoint | Medium | Boundaries that must contain a position |

## Problems

### Problem 01: Next Bigger by Brute Force

- **Difficulty:** Beginner
- **Concepts:** nested loops, scanning ahead, the baseline to beat
- **Problem description:** For each item, find the first item to its right that is strictly bigger. Write `nextBiggerSlow(values)` with two loops, so you have a baseline to compare later stack versions with.
- **Input:** `values`, an array of numbers.
- **Output:** An array of the same length: the next bigger value for each item, or `-1`.
- **Constraints:** `0 <= values.length <= 1000`.
- **Example:**

  ```text
  Input:  nextBiggerSlow([4, 2, 7, 3, 5])
  Output: [7, 7, -1, 5, -1]
  Input:  nextBiggerSlow([3, 2, 1])
  Output: [-1, -1, -1]
  ```

- **Explanation:** The 4 meets a 7 first (skipping the 2). The 7 has nothing bigger to its right. The 5 is last, so `-1`.
- **Hints:**
  - **Hint 1:** Do it by hand for the first item: look right, one item at a time, until something is bigger.
  - **Hint 2:** An outer loop picks the item; an inner loop starts at the next index.
  - **Hint 3:** Start the answer at `-1`; scan `ahead` from `index + 1`; at the first bigger item store it and stop scanning.
- **Starter code:**

  ```js
  function nextBiggerSlow(values) {
    // TODO: for every index, scan to the right for the first bigger value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Stack Snapshots

- **Difficulty:** Beginner
- **Concepts:** stack of indexes, pop while smaller, copying a stack
- **Problem description:** Run the "next greater" stack rule: for each index, pop every stacked index whose value is smaller than the new value, then push the new index. After each push, record a **copy** of the stack. Write `stackSnapshots(values)`.
- **Input:** `values`, an array of numbers.
- **Output:** An array of snapshots, each an array of indexes (bottom first).
- **Constraints:** `0 <= values.length <= 1000`.
- **Example:**

  ```text
  Input:  stackSnapshots([4, 2, 7, 3])
  Output: [[0], [0, 1], [2], [2, 3]]
  Input:  stackSnapshots([1, 2, 3])
  Output: [[0], [1], [2]]
  ```

- **Explanation:** The 7 at index 2 pops both index 1 and index 0, so only `[2]` remains before it joins. In the second example every new value is bigger and pops the only item.
- **Hints:**
  - **Hint 1:** Why would storing the stack itself in the answer be a bug? (Think about what happens to later pushes.)
  - **Hint 2:** `stack.slice()` gives an independent copy.
  - **Hint 3:** For each index: while the stack is not empty and `values[index]` is bigger than the value at the top index, pop; push `index`; add `stack.slice()` to the answer.
- **Starter code:**

  ```js
  function stackSnapshots(values) {
    // TODO: pop smaller tops, push the index, record a copy of the stack
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Next Bigger Value

- **Difficulty:** Beginner
- **Concepts:** monotonic stack, pop and answer, default `-1`
- **Problem description:** Solve Problem 01's task in one pass with a stack of indexes. When a new value is bigger than the value at the top index, that top item has found its answer. Write `nextBigger(values)`.
- **Input:** `values`, an array of numbers.
- **Output:** The next strictly bigger value to the right of each item, or `-1`.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  nextBigger([1, 3, 2, 4])
  Output: [3, 4, 4, -1]
  Input:  nextBigger([5, 5])
  Output: [-1, -1]
  ```

- **Explanation:** The 3 pops the 1. The 4 pops the 2 and then the 3. The 5s are equal, not bigger.
- **Hints:**
  - **Hint 1:** Which items are still "waiting" when a new value arrives?
  - **Hint 2:** Fill the answer with `-1` first. Pop with `while`, not `if`.
  - **Hint 3:** For each index: while the stack is not empty and `values[index]` is greater than `values[top]`, set `answer[popped] = values[index]`; then push `index`.
- **Starter code:**

  ```js
  function nextBigger(values) {
    // TODO: one pass with a stack of indexes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Pops Caused by Each Item

- **Difficulty:** Beginner
- **Concepts:** how many items one arrival answers, the `while` loop
- **Problem description:** Using the next-greater rule (pop while the top is smaller than the new value), return how many pops each arrival causes. Write `popsPerItem(values)`.
- **Input:** `values`, an array of numbers.
- **Output:** An array: the number of pops caused by each index.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  popsPerItem([4, 2, 7, 3, 5])
  Output: [0, 0, 2, 0, 1]
  Input:  popsPerItem([1, 2, 3])
  Output: [0, 1, 1]
  ```

- **Explanation:** The 7 pops the 2 and the 4. The 5 pops the 3 but stops at the 7.
- **Hints:**
  - **Hint 1:** Count inside the `while` body.
  - **Hint 2:** Use a counter that restarts at 0 for each arrival.
  - **Hint 3:** For each index: `pops = 0`; while the top is smaller, pop and add 1; store `pops` in the answer; push the index.
- **Starter code:**

  ```js
  function popsPerItem(values) {
    // TODO: count the pops caused by each arrival
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Waiting for a Warmer Day

- **Difficulty:** Beginner
- **Concepts:** stack of indexes, distance `index - popped`
- **Problem description:** For each day, how many days until a warmer day? Write `waitForWarmer(temps)`. Use `0` if there is no warmer day.
- **Input:** `temps`, an array of daily temperatures.
- **Output:** An array of waiting days.
- **Constraints:** `0 <= temps.length <= 100000`.
- **Example:**

  ```text
  Input:  waitForWarmer([20, 21, 19, 23, 22, 25])
  Output: [1, 2, 1, 2, 1, 0]
  Input:  waitForWarmer([60, 50, 40])
  Output: [0, 0, 0]
  ```

- **Explanation:** Day 1 (21) waits until day 3 (23): 2 days. The last day never finds a warmer one.
- **Hints:**
  - **Hint 1:** This is Problem 03, but the answer is a distance.
  - **Hint 2:** That is why the stack holds indexes: the distance is the arrival index minus the popped index.
  - **Hint 3:** While the top day is cooler than today, pop it and set `wait[popped] = today - popped`. Push today.
- **Starter code:**

  ```js
  function waitForWarmer(temps) {
    // TODO: stack of day indexes; distance on every pop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Next Smaller Value

- **Difficulty:** Beginner
- **Concepts:** flipping the comparison, rising stack
- **Problem description:** For each item, find the first item to its right that is strictly **smaller**. Write `nextSmaller(values)`.
- **Input:** `values`, an array of numbers.
- **Output:** The next smaller value for each item, or `-1`.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  nextSmaller([4, 2, 7, 3, 5])
  Output: [2, -1, 3, -1, -1]
  Input:  nextSmaller([1, 2, 3])
  Output: [-1, -1, -1]
  ```

- **Explanation:** The 4 meets the 2. The 7 meets the 3. Nothing is smaller than 1 later.
- **Hints:**
  - **Hint 1:** Which comparison changes compared with Problem 03?
  - **Hint 2:** Pop while the new value is smaller than the top's value.
  - **Hint 3:** Same loop as Problem 03, but the condition is `values[index] < values[top]`.
- **Starter code:**

  ```js
  function nextSmaller(values) {
    // TODO: same shape as nextBigger, comparison flipped
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Previous Smaller Value

- **Difficulty:** Beginner
- **Concepts:** the answer belongs to the arriving item, strict comparison
- **Problem description:** For each item, find the nearest item to its **left** that is strictly smaller. Write `previousSmaller(values)`.
- **Input:** `values`, an array of numbers.
- **Output:** The previous smaller value for each item, or `-1`.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  previousSmaller([4, 2, 7, 3, 5])
  Output: [-1, -1, 2, 2, 3]
  Input:  previousSmaller([3, 3, 3])
  Output: [-1, -1, -1]
  ```

- **Explanation:** The 7 has the 2 nearest on its left that is smaller. Equal values are not smaller.
- **Hints:**
  - **Hint 1:** Now the question is about the new item, not about the popped ones.
  - **Hint 2:** Pop while the top is **not smaller** than the new value. What is left on top is the answer.
  - **Hint 3:** For each index: pop while `values[top] >= values[index]`; answer is the value at the top, or `-1` if the stack is empty; push `index`.
- **Starter code:**

  ```js
  function previousSmaller(values) {
    // TODO: pop the not-smaller tops, then read the top
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Previous Bigger Value

- **Difficulty:** Beginner
- **Concepts:** previous greater, mirror of Problem 07
- **Problem description:** For each item, find the nearest item to its left that is strictly bigger. Write `previousBigger(values)`.
- **Input:** `values`, an array of numbers.
- **Output:** The previous bigger value for each item, or `-1`.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  previousBigger([4, 2, 7, 3, 5])
  Output: [-1, 4, -1, 7, 7]
  Input:  previousBigger([1, 2, 3])
  Output: [-1, -1, -1]
  ```

- **Explanation:** The 2 has the 4 on its left. The 7 has nothing bigger on its left. The 3 and the 5 both see the 7.
- **Hints:**
  - **Hint 1:** Which pops does Problem 07 do? Which ones should this one do?
  - **Hint 2:** Pop while the top is smaller than or equal to the new value.
  - **Hint 3:** For each index: pop while `values[top] <= values[index]`; the answer is the top's value or `-1`; push `index`.
- **Starter code:**

  ```js
  function previousBigger(values) {
    // TODO: pop the not-bigger tops, then read the top
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Pushes and Pops Total

- **Difficulty:** Beginner
- **Concepts:** counting operations, the O(n) argument
- **Problem description:** Run the next-greater stack rule (pop while the top is smaller than the new value) over `values` and return `[pushes, pops]`, the totals for the whole run. Write `pushAndPopTotals(values)`. The result shows that the work is at most about `2n`.
- **Input:** `values`, an array of numbers.
- **Output:** A two-item array `[pushes, pops]`.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  pushAndPopTotals([4, 2, 7, 3, 5])
  Output: [5, 3]
  Input:  pushAndPopTotals([3, 2, 1])
  Output: [3, 0]
  ```

- **Explanation:** Every item is pushed once (5 pushes). The 7 pops two items and the 5 pops one: 3 pops. Nothing is popped in a falling list.
- **Hints:**
  - **Hint 1:** Two counters, updated beside the `push` and `pop` calls.
  - **Hint 2:** Pushes always equal the number of items.
  - **Hint 3:** Add 1 to `pops` inside the `while`, and 1 to `pushes` after it.
- **Starter code:**

  ```js
  function pushAndPopTotals(values) {
    // TODO: run the stack rule and count the pushes and pops
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Sunset Rooftops

- **Difficulty:** Beginner
- **Concepts:** reading the final stack, strictly taller than everything to the right
- **Problem description:** Buildings stand in a row and the sun sets on the right. A building sees the sunset if it is **strictly taller** than every building to its right (the last building always sees it). Write `sunsetRooftops(heights)` returning the indexes of those buildings, left to right.
- **Input:** `heights`, an array of positive numbers.
- **Output:** An array of indexes.
- **Constraints:** `1 <= heights.length <= 100000`.
- **Example:**

  ```text
  Input:  sunsetRooftops([4, 2, 3, 1])
  Output: [0, 2, 3]
  Input:  sunsetRooftops([3, 3])
  Output: [1]
  ```

- **Explanation:** The 4 beats everything after it; the 2 is hidden by the 3; the 3 beats the 1; the last always sees. The first 3 is not strictly taller than the second.
- **Hints:**
  - **Hint 1:** A building stops seeing the sunset the moment a building at least as tall appears on its right.
  - **Hint 2:** Pop while the top is smaller than or equal to the new building. What survives to the end?
  - **Hint 3:** Process left to right with that pop rule and push every index. The stack, bottom to top, is the answer.
- **Starter code:**

  ```js
  function sunsetRooftops(heights) {
    // TODO: pop buildings that are hidden, return the stack at the end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Equal-Value Slip

- **Difficulty:** Beginner
- **Concepts:** strict versus non-strict comparison, debugging
- **Problem description:** `nextStrictlyBigger` should return, for each item, the first value to its right that is **strictly** bigger, or `-1`. It gives wrong answers when equal values appear. Find the slip and fix it.
- **Input:** `values`, an array of numbers.
- **Output:** The next strictly bigger value for each item, or `-1`.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  nextStrictlyBigger([2, 2, 3])
  Output: [3, 3, -1]
  Input:  nextStrictlyBigger([4, 4])
  Output: [-1, -1]
  ```

- **Explanation:** Both 2s wait for the 3. The buggy code lets the second 2 answer the first, giving `[2, 3, -1]`.
- **Hints:**
  - **Hint 1:** Run the buggy code by hand on `[2, 2, 3]` and watch index 1 arrive.
  - **Hint 2:** Look at the comparison in the `while`.
  - **Hint 3:** An equal value is not bigger, so the pop condition must be a strict "greater than".
- **Starter code:**

  ```js
  function nextStrictlyBigger(values) {
    const answer = new Array(values.length).fill(-1);
    const stack = [];
    for (let index = 0; index < values.length; index += 1) {
      // TODO: one character of this condition is wrong
      while (stack.length > 0 && values[index] >= values[stack[stack.length - 1]]) {
        answer[stack.pop()] = values[index];
      }
      stack.push(index);
    }
    return answer;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Value Stack

- **Difficulty:** Beginner
- **Concepts:** indexes versus values, debugging
- **Problem description:** `distanceToWarmer` should return, for each day, the number of days until a warmer day (`0` if none). The author pushed temperatures onto the stack instead of day numbers, so the distances are wrong. Fix it.
- **Input:** `temps`, an array of numbers.
- **Output:** An array of waiting days.
- **Constraints:** `0 <= temps.length <= 100000`.
- **Example:**

  ```text
  Input:  distanceToWarmer([30, 40, 35, 50])
  Output: [1, 2, 1, 0]
  Input:  distanceToWarmer([9])
  Output: [0]
  ```

- **Explanation:** Day 1 (40) waits until day 3 (50): 2 days.
- **Hints:**
  - **Hint 1:** What does `day - waitingDay` need `waitingDay` to be?
  - **Hint 2:** Two lines change: what is pushed, and how the top's temperature is read.
  - **Hint 3:** Push `day`. Compare `temps[day]` with `temps[` the top index `]`.
- **Starter code:**

  ```js
  function distanceToWarmer(temps) {
    const wait = new Array(temps.length).fill(0);
    const stack = [];
    for (let day = 0; day < temps.length; day += 1) {
      while (stack.length > 0 && temps[day] > stack[stack.length - 1]) {
        const waitingDay = stack.pop();
        wait[waitingDay] = day - waitingDay;
      }
      stack.push(temps[day]); // TODO: wrong thing pushed (and read above)
    }
    return wait;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Fix the Missing Default

- **Difficulty:** Beginner
- **Concepts:** default answers for never-popped items
- **Problem description:** `nextBiggerWithDefault` should give `-1` when no bigger value exists, but it returns `undefined` for those items. Fix it so the unresolved items get `-1`.
- **Input:** `values`, an array of numbers.
- **Output:** The next strictly bigger value for each item, or `-1`.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  nextBiggerWithDefault([3, 1, 2])
  Output: [-1, 2, -1]
  Input:  nextBiggerWithDefault([1, 5])
  Output: [5, -1]
  ```

- **Explanation:** The 3 and the 2 are never popped, so nothing ever writes their answers.
- **Hints:**
  - **Hint 1:** Which items never get an answer written?
  - **Hint 2:** Look at how `answer` is created.
  - **Hint 3:** Create the array already filled with the default, before the loop.
- **Starter code:**

  ```js
  function nextBiggerWithDefault(values) {
    const answer = new Array(values.length); // TODO: unresolved items stay undefined
    const stack = [];
    for (let index = 0; index < values.length; index += 1) {
      while (stack.length > 0 && values[index] > values[stack[stack.length - 1]]) {
        answer[stack.pop()] = values[index];
      }
      stack.push(index);
    }
    return answer;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Price Streak Lengths

- **Difficulty:** Beginner
- **Concepts:** stock span, previous greater by index
- **Problem description:** For each day, the **streak** is the number of consecutive days ending today (today included) whose price was less than or equal to today's. Write `priceStreaks(prices)`.
- **Input:** `prices`, an array of positive numbers.
- **Output:** An array of streak lengths.
- **Constraints:** `0 <= prices.length <= 100000`.
- **Example:**

  ```text
  Input:  priceStreaks([100, 80, 60, 70, 60, 75, 85])
  Output: [1, 1, 1, 2, 1, 4, 6]
  Input:  priceStreaks([5, 5, 5])
  Output: [1, 2, 3]
  ```

- **Explanation:** The 75 reaches back over 60, 70, 60 and itself (the 80 is bigger), so 4. The 85 reaches back to just after the 100: 6.
- **Hints:**
  - **Hint 1:** The streak stops at the nearest earlier price that is strictly bigger.
  - **Hint 2:** Pop while the top price is less than or equal to today's price.
  - **Hint 3:** After popping, the streak is `day - top` if the stack has a top, otherwise `day + 1`.
- **Starter code:**

  ```js
  function priceStreaks(prices) {
    // TODO: stack of day indexes; streak = distance back to the nearest bigger price
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Next Bigger on a Ring

- **Difficulty:** Beginner
- **Concepts:** circular array, `2n` positions, `%`
- **Problem description:** The items sit on a ring: after the last item comes the first again. For each item, find the first strictly bigger value met when walking forward around the ring (at most once around). Write `nextBiggerRing(values)`.
- **Input:** `values`, an array of numbers.
- **Output:** The next bigger value for each item, or `-1`.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  nextBiggerRing([4, 1, 3])
  Output: [-1, 3, 4]
  Input:  nextBiggerRing([1, 2, 1])
  Output: [2, -1, 2]
  ```

- **Explanation:** The last 1 wraps around past the first 1 and meets the 2.
- **Hints:**
  - **Hint 1:** What does the walk look like if you write the array twice?
  - **Hint 2:** Loop `step` from 0 to `2n - 1` and use `step % n` as the position.
  - **Hint 3:** Pop and answer in both laps; push the position only while `step < n`.
- **Starter code:**

  ```js
  function nextBiggerRing(values) {
    // TODO: walk 2n steps, push only during the first n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Nearest Smaller on Both Sides

- **Difficulty:** Beginner
- **Concepts:** both neighbours in one pass, positions instead of values
- **Problem description:** For each item, return the index of the nearest smaller item on the left and on the right, as a pair `[leftIndex, rightIndex]`, using `-1` when there is none. Write `nearestSmallerBoth(values)`.
- **Input:** `values`, an array of **different** numbers.
- **Output:** An array of pairs.
- **Constraints:** `0 <= values.length <= 100000`; no two values are equal.
- **Example:**

  ```text
  Input:  nearestSmallerBoth([4, 2, 7, 3, 5])
  Output: [[-1, 1], [-1, -1], [1, 3], [1, -1], [3, -1]]
  Input:  nearestSmallerBoth([9])
  Output: [[-1, -1]]
  ```

- **Explanation:** The 7 (index 2) has the 2 on its left (index 1) and the 3 on its right (index 3).
- **Hints:**
  - **Hint 1:** When an item is popped, who just arrived? When an item arrives, who is on top?
  - **Hint 2:** The arriving item is the popped item's right neighbour. The top that remains is the arriving item's left neighbour.
  - **Hint 3:** Start every pair as `[-1, -1]`. Pop while the new value is smaller than the top: set that popped pair's right to the new index. Then set the new pair's left to the top index (if any) and push.
- **Starter code:**

  ```js
  function nearestSmallerBoth(values) {
    // TODO: one stack gives both sides
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Deepest the Stack Gets

- **Difficulty:** Beginner
- **Concepts:** auxiliary space, maximum stack size
- **Problem description:** Run the next-greater rule (pop while the top is smaller than the new value, then push) and return the largest number of indexes the stack ever holds. Write `maxStackDepth(values)`. This is the extra memory the algorithm needs.
- **Input:** `values`, an array of numbers.
- **Output:** The maximum stack size (`0` for an empty array).
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  maxStackDepth([5, 4, 3, 2])
  Output: 4
  Input:  maxStackDepth([1, 2, 3, 4])
  Output: 1
  ```

- **Explanation:** A falling list never pops, so the stack grows to 4. A rising list pops every time, so it never holds more than 1.
- **Hints:**
  - **Hint 1:** When is the stack largest, right after a pop or right after a push?
  - **Hint 2:** Check the size after each push.
  - **Hint 3:** Keep `deepest`; after pushing, set `deepest` to the larger of itself and `stack.length`.
- **Starter code:**

  ```js
  function maxStackDepth(values) {
    // TODO: run the stack rule and track the largest size
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Items Still Waiting at the End

- **Difficulty:** Beginner
- **Concepts:** what stays on the stack
- **Problem description:** Return the indexes of the items that never find a strictly bigger value to their right, in increasing index order. Write `stillWaiting(values)`.
- **Input:** `values`, an array of numbers.
- **Output:** An array of indexes.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  stillWaiting([4, 2, 7, 3, 5])
  Output: [2, 4]
  Input:  stillWaiting([3, 3, 3])
  Output: [0, 1, 2]
  ```

- **Explanation:** The 7 and the last 5 have nothing bigger after them. Equal values do not answer each other.
- **Hints:**
  - **Hint 1:** Which items does an answered question remove?
  - **Hint 2:** Run the next-greater rule and look at the stack at the end.
  - **Hint 3:** Pop while the new value is strictly bigger than the top; push; at the end return the stack.
- **Starter code:**

  ```js
  function stillWaiting(values) {
    // TODO: return what is left on the stack
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Look Up the Next Bigger

- **Difficulty:** Beginner
- **Concepts:** stack plus `Map`, answering queries
- **Problem description:** `source` lists different numbers. `queries` lists some of those numbers. For each query, return the next strictly bigger value to its right **in `source`**, or `-1`. Write `nextBiggerLookup(queries, source)`.
- **Input:** `queries`, an array of numbers that all appear in `source`; `source`, an array of different numbers.
- **Output:** An array of answers, one per query.
- **Constraints:** `0 <= queries.length <= source.length <= 100000`; values in `source` are different.
- **Example:**

  ```text
  Input:  nextBiggerLookup([4, 1, 2], [1, 3, 4, 2])
  Output: [-1, 3, -1]
  Input:  nextBiggerLookup([2, 4], [1, 2, 3, 4])
  Output: [3, -1]
  ```

- **Explanation:** In `[1, 3, 4, 2]` the 4 and the 2 have nothing bigger after them; the 1 meets the 3.
- **Hints:**
  - **Hint 1:** Answer every item of `source` once, then look the queries up.
  - **Hint 2:** A `Map` from value to its answer makes each query O(1).
  - **Hint 3:** Run the next-greater stack over `source`, storing `map.set(value, answer)` on each pop; items left over map to `-1`. Then map each query to `map.get(query)`.
- **Starter code:**

  ```js
  function nextBiggerLookup(queries, source) {
    // TODO: build a Map of answers with a stack, then answer the queries
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Brute Force Against Stack Steps

- **Difficulty:** Beginner
- **Concepts:** counting operations, comparing two versions
- **Problem description:** Count the work of both methods and return `[bruteSteps, stackSteps]`. **Brute steps:** for each item, count every item examined while scanning right until a strictly bigger one is found (the bigger one counts too). **Stack steps:** the number of pushes plus pops of the next-greater rule. Write `countSteps(values)`.
- **Input:** `values`, an array of numbers.
- **Output:** A two-item array `[bruteSteps, stackSteps]`.
- **Constraints:** `0 <= values.length <= 2000`.
- **Example:**

  ```text
  Input:  countSteps([5, 4, 3, 2, 1])
  Output: [10, 5]
  Input:  countSteps([1, 2, 3])
  Output: [2, 5]
  ```

- **Explanation:** In the falling list the brute force scans 4 + 3 + 2 + 1 + 0 items, the stack only pushes 5 times. In the rising list the brute force stops at once, and the stack does 3 pushes and 2 pops. The stack is not always cheaper on tiny inputs.
- **Hints:**
  - **Hint 1:** Count the brute force exactly as defined: one step per item examined.
  - **Hint 2:** Count each `push` and each `pop` as one stack step.
  - **Hint 3:** Brute: inner loop adds 1 per `ahead` examined, and stops after the examined item is bigger. Stack: add 1 per push and 1 per pop.
- **Starter code:**

  ```js
  function countSteps(values) {
    // TODO: return [bruteSteps, stackSteps]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Days Until a Price Drop

- **Difficulty:** Basic
- **Concepts:** next smaller as a distance
- **Problem description:** For each day, how many days until the price is strictly **lower** than today's? Use `0` when it never drops. Write `daysUntilDrop(prices)`.
- **Input:** `prices`, an array of numbers.
- **Output:** An array of waiting days.
- **Constraints:** `0 <= prices.length <= 100000`.
- **Example:**

  ```text
  Input:  daysUntilDrop([5, 3, 4, 2, 6])
  Output: [1, 2, 1, 0, 0]
  Input:  daysUntilDrop([1, 2, 3])
  Output: [0, 0, 0]
  ```

- **Explanation:** The 4 (day 2) is followed by the 2 on day 3: one day. The 3 (day 1) must wait for the 2: two days.
- **Hints:**
  - **Hint 1:** Combine Problem 05 (distances) with Problem 06 (smaller).
  - **Hint 2:** The stack holds days whose price has not dropped yet.
  - **Hint 3:** Pop while today's price is smaller than the price at the top day; set `wait[popped] = today - popped`; push today.
- **Starter code:**

  ```js
  function daysUntilDrop(prices) {
    // TODO: stack of day indexes, popping when the price falls
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Widths Where Each Item Is the Smallest

- **Difficulty:** Basic
- **Concepts:** previous smaller and next smaller together, width formula
- **Problem description:** For each item, find the longest stretch of neighbouring items that contains it and in which it is the smallest (other items in the stretch may be equal to it). Return the length of that stretch. Write `minimumWidths(values)`.
- **Input:** `values`, an array of numbers.
- **Output:** An array of stretch lengths.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  minimumWidths([3, 1, 2, 4])
  Output: [1, 4, 2, 1]
  Input:  minimumWidths([2, 2])
  Output: [2, 2]
  ```

- **Explanation:** The 1 is the smallest of the whole row. The 2 can extend right over the 4 but not left over the 1. Equal values may share a stretch.
- **Hints:**
  - **Hint 1:** The stretch ends where a **strictly smaller** item stands, on each side.
  - **Hint 2:** Find the previous strictly smaller index (or `-1`) and the next strictly smaller index (or `n`).
  - **Hint 3:** Two passes with a stack, one left to right and one right to left, popping tops that are greater than or equal to the current value. Width is `right - left - 1`.
- **Starter code:**

  ```js
  function minimumWidths(values) {
    // TODO: previous strictly smaller index, next strictly smaller index, width
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Wrap-Around Waiting Days

- **Difficulty:** Basic
- **Concepts:** circular distances
- **Problem description:** Temperatures are recorded on a ring of days (after the last day comes the first again). For each day, how many days forward, wrapping around, until a strictly warmer day? Use `0` if there is none. Write `daysOnRing(temps)`.
- **Input:** `temps`, an array of numbers.
- **Output:** An array of waiting days.
- **Constraints:** `0 <= temps.length <= 100000`.
- **Example:**

  ```text
  Input:  daysOnRing([30, 20, 25])
  Output: [0, 1, 1]
  Input:  daysOnRing([1, 2, 1])
  Output: [1, 0, 2]
  ```

- **Explanation:** The last day (25) wraps to day 0 (30), one day later. The last 1 passes day 0 (1) and reaches day 1 (2): two days.
- **Hints:**
  - **Hint 1:** In Problem 15 the answer was a value. What is the distance when you walk past the end?
  - **Hint 2:** The walk index `step` keeps counting beyond `n - 1`.
  - **Hint 3:** Walk `step` from 0 to `2n - 1`, position `step % n`; on a pop, store `step - poppedPosition`. Push only while `step < n`.
- **Starter code:**

  ```js
  function daysOnRing(temps) {
    // TODO: walk 2n steps; distance is step minus the popped position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Area With This Bar as the Height

- **Difficulty:** Basic
- **Concepts:** histogram, widest rectangle for one bar
- **Problem description:** In a histogram of bars with width 1, the widest rectangle of height `heights[index]` that includes bar `index` can extend left and right over bars at least that tall. Return its area. Write `areaWithBar(heights, index)` using plain loops; it is the building block of the stack solution later.
- **Input:** `heights`, an array of non-negative numbers; `index`, a valid position.
- **Output:** The area (height times width).
- **Constraints:** `1 <= heights.length <= 1000`; `0 <= index < heights.length`.
- **Example:**

  ```text
  Input:  areaWithBar([2, 1, 5, 6, 2, 3], 2)
  Output: 10
  Input:  areaWithBar([2, 1, 5, 6, 2, 3], 1)
  Output: 6
  ```

- **Explanation:** Around the 5 the rectangle covers the 5 and the 6: width 2, area 10. The 1 spans all six bars.
- **Hints:**
  - **Hint 1:** Walk left from `index` while the next bar is at least as tall.
  - **Hint 2:** Do the same to the right.
  - **Hint 3:** `width = right - left + 1` for the last bars reached, and `area = heights[index] * width`.
- **Starter code:**

  ```js
  function areaWithBar(heights, index) {
    // TODO: expand left and right over bars at least as tall, then multiply
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Water Above One Bar

- **Difficulty:** Basic
- **Concepts:** left wall, right wall, water level
- **Problem description:** Bars of width 1 stand in a row and rain falls on them. The water above bar `index` rises to the lower of the tallest bar on its left and the tallest bar on its right (the bar itself counts on both sides). Return the depth of water above that bar. Write `waterAboveBar(heights, index)` with loops.
- **Input:** `heights`, an array of non-negative numbers; `index`, a valid position.
- **Output:** The water depth above the bar (`0` if none).
- **Constraints:** `1 <= heights.length <= 1000`; `0 <= index < heights.length`.
- **Example:**

  ```text
  Input:  waterAboveBar([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 5)
  Output: 2
  Input:  waterAboveBar([3, 0, 3], 1)
  Output: 3
  ```

- **Explanation:** Bar 5 has a left wall of 2 and a right wall of 3. The water level is 2 and the bar is 0 tall.
- **Hints:**
  - **Hint 1:** Find the tallest bar from the left end up to `index`.
  - **Hint 2:** Find the tallest bar from `index` to the right end.
  - **Hint 3:** Depth is `Math.min(leftWall, rightWall) - heights[index]`; it cannot be negative because the bar is part of both searches.
- **Starter code:**

  ```js
  function waterAboveBar(heights, index) {
    // TODO: tallest bar on each side, then the lower one minus this bar
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Brute Force Window Maximums

- **Difficulty:** Basic
- **Concepts:** fixed window, the O(nk) baseline
- **Problem description:** Return the largest value in every block of `k` neighbours, from left to right, using a loop inside a loop. Write `windowMaxSlow(values, k)`. A plain running total cannot do this, which is why a deque appears later.
- **Input:** `values`, an array of numbers; `k`, the window size.
- **Output:** An array of `n - k + 1` maximums.
- **Constraints:** `1 <= k <= values.length <= 1000`.
- **Example:**

  ```text
  Input:  windowMaxSlow([1, 3, 2, 5, 4], 2)
  Output: [3, 3, 5, 5]
  Input:  windowMaxSlow([1, 3, 2, 5, 4], 5)
  Output: [5]
  ```

- **Explanation:** The windows are `1,3`, `3,2`, `2,5`, `5,4`. With `k = 5` there is one window.
- **Hints:**
  - **Hint 1:** How many windows are there?
  - **Hint 2:** For each start, look at the `k` items beginning there.
  - **Hint 3:** Loop `start` up to `values.length - k`; set `biggest` to `values[start]`, then compare the next `k - 1` items.
- **Starter code:**

  ```js
  function windowMaxSlow(values, k) {
    // TODO: for each start, scan the k items and keep the biggest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Trace the Deque

- **Difficulty:** Basic
- **Concepts:** monotonic deque, head index, expiry
- **Problem description:** Run the window-maximum deque: pop back items whose value is less than or equal to the new value, push the index, then advance `head` if the front index has left the window (`front <= right - k`). After each step return the live indexes (from `head` to the end). Write `dequeTrace(values, k)`.
- **Input:** `values`, an array of numbers; `k`, the window size.
- **Output:** An array with one array of live indexes per step.
- **Constraints:** `1 <= k <= values.length <= 1000`.
- **Example:**

  ```text
  Input:  dequeTrace([5, 4, 2, 1, 3, 0], 3)
  Output: [[0], [0, 1], [0, 1, 2], [1, 2, 3], [4], [4, 5]]
  Input:  dequeTrace([1, 2, 3], 2)
  Output: [[0], [1], [2]]
  ```

- **Explanation:** At `right = 3` index 0 expires. At `right = 4` the 3 removes the indexes 3 and 2 from the back and index 1 expires from the front.
- **Hints:**
  - **Hint 1:** The deque is an array plus a number `head`.
  - **Hint 2:** The back loop must not go below `head`: use `deque.length > head`.
  - **Hint 3:** After pushing and expiring, record `deque.slice(head)`.
- **Starter code:**

  ```js
  function dequeTrace(values, k) {
    // TODO: build the deque and record deque.slice(head) after each step
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Live Price Streak

- **Difficulty:** Basic
- **Concepts:** a stack inside a class, merging counts
- **Problem description:** Prices arrive one at a time. Write a class `PriceStreak` with a method `next(price)` that returns the streak of today's price: the number of consecutive days ending today (today included) with a price less than or equal to today's. Store compact entries `{ price, streak }` so popped entries are merged into the new one.
- **Input:** `next(price)`, a positive number, called once per day.
- **Output:** The streak length.
- **Constraints:** At most 100000 calls.
- **Example:**

  ```text
  Input:  next(100), next(80), next(60), next(70), next(60), next(75), next(85)
  Output: 1, 1, 1, 2, 1, 4, 6
  Input:  next(5), next(5)
  Output: 1, 2
  ```

- **Explanation:** The 75 absorbs the entries for 60 (streak 1) and 70 (streak 2), plus itself: 4.
- **Hints:**
  - **Hint 1:** Why is a stack of whole day indexes awkward when the days arrive one at a time?
  - **Hint 2:** Each entry remembers how many days it covers.
  - **Hint 3:** `streak = 1`; while the top entry's price is at most `price`, pop it and add its streak; push `{ price, streak }`; return `streak`.
- **Starter code:**

  ```js
  class PriceStreak {
    constructor() {
      this.stack = [];
    }

    next(price) {
      // TODO: merge the entries this price absorbs, push the new one, return the streak
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Shop Discounts From the Next Cheaper Item

- **Difficulty:** Basic
- **Concepts:** next smaller-or-equal, in-place accumulation
- **Problem description:** In a shop, buying item `i` gives a discount equal to the price of the first item to its right whose price is **less than or equal to** `prices[i]`. If there is none, no discount. Write `finalPrices(prices)` returning what is paid for each item. Do not change the input array.
- **Input:** `prices`, an array of positive numbers.
- **Output:** An array of final prices.
- **Constraints:** `0 <= prices.length <= 100000`.
- **Example:**

  ```text
  Input:  finalPrices([8, 4, 6, 2, 3])
  Output: [4, 2, 4, 2, 3]
  Input:  finalPrices([1, 2, 3, 4, 5])
  Output: [1, 2, 3, 4, 5]
  ```

- **Explanation:** The 8 gets the 4 as discount, the 4 gets the 2, the 6 gets the 2. The 2 and 3 have nothing cheaper-or-equal ahead.
- **Hints:**
  - **Hint 1:** This is a next-smaller search where equal counts.
  - **Hint 2:** Copy the prices first with `slice()`, then subtract on each pop.
  - **Hint 3:** Pop while `prices[top] >= prices[index]`, and reduce the popped item's copy by `prices[index]`.
- **Starter code:**

  ```js
  function finalPrices(prices) {
    // TODO: copy the array, subtract the discount of each popped item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Next Top Scorer

- **Difficulty:** Basic
- **Concepts:** a stack over objects, comparing a property
- **Problem description:** Players stand in a line, each as an object `{ name, score }`. For each player, return the name of the first player to their right with a strictly higher score, or the text `'nobody'`. Write `nextTopScorer(players)`.
- **Input:** `players`, an array of objects with a string `name` and a number `score`.
- **Output:** An array of names (or `'nobody'`), one per player.
- **Constraints:** `0 <= players.length <= 100000`.
- **Example:**

  ```text
  Input:  nextTopScorer([{name:'Ana',score:5},{name:'Ben',score:3},{name:'Cy',score:8},{name:'Di',score:6}])
  Output: ['Cy', 'Cy', 'nobody', 'nobody']
  Input:  nextTopScorer([{name:'Zed',score:1}])
  Output: ['nobody']
  ```

- **Explanation:** Ana and Ben both meet Cy (8). Cy and Di have no higher score after them.
- **Hints:**
  - **Hint 1:** The same stack rule; only the value to compare changes.
  - **Hint 2:** Compare `players[index].score` with the score at the top index.
  - **Hint 3:** Fill the answer with `'nobody'`; on a pop set `answer[popped] = players[index].name`.
- **Starter code:**

  ```js
  function nextTopScorer(players) {
    // TODO: stack of indexes, compare scores, store names
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Largest Rectangle in a Skyline

- **Difficulty:** Intermediate
- **Concepts:** histogram, rising stack, sentinel
- **Problem description:** A skyline is a row of bars of width 1 with the given heights. Return the area of the largest rectangle that fits entirely inside the bars. Write `largestSkylineArea(heights)` with one pass of a stack, as in the lesson, but written from your own understanding.
- **Input:** `heights`, an array of non-negative whole numbers.
- **Output:** The largest area (`0` for an empty array).
- **Constraints:** `0 <= heights.length <= 100000`.
- **Example:**

  ```text
  Input:  largestSkylineArea([2, 1, 5, 6, 2, 3])
  Output: 10
  Input:  largestSkylineArea([6, 2, 5, 4, 5, 1, 6])
  Output: 12
  ```

- **Explanation:** In the first row the bars 5 and 6 give a rectangle 5 tall and 2 wide. In the second row the bars `5, 4, 5` give a rectangle 4 tall and 3 wide.
- **Hints:**
  - **Hint 1:** For each bar, the widest rectangle of its height stops at the first shorter bar on each side.
  - **Hint 2:** Keep a stack of indexes with non-falling heights; add a final bar of height 0.
  - **Hint 3:** When a shorter bar arrives, pop; the width is `arrivingIndex - newTop - 1` (use `-1` for an empty stack); the area is the popped height times the width.
- **Starter code:**

  ```js
  function largestSkylineArea(heights) {
    // TODO: stack of indexes, sentinel of height 0, area on every pop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Sum of Smallest in Every Stretch

- **Difficulty:** Intermediate
- **Concepts:** contribution technique, previous smaller, next smaller-or-equal
- **Problem description:** Take every stretch of neighbouring items (every subarray), find its smallest value, and add all those smallest values together. Write `sumOfSmallest(values)` without visiting every stretch.
- **Input:** `values`, an array of non-negative whole numbers.
- **Output:** The total.
- **Constraints:** `0 <= values.length <= 100000`; the total fits in a JavaScript safe integer for the tests.
- **Example:**

  ```text
  Input:  sumOfSmallest([3, 1, 2, 4])
  Output: 17
  Input:  sumOfSmallest([2, 2])
  Output: 6
  ```

- **Explanation:** The stretches of `[3, 1, 2, 4]` have minimums 3, 1, 2, 4, 1, 1, 2, 1, 1, 1: total 17. For `[2, 2]`: 2, 2 and 2.
- **Hints:**
  - **Hint 1:** Ask of each item: in how many stretches is it the smallest?
  - **Hint 2:** If the previous smaller item is `a` places back and the next smaller item is `b` places ahead, there are `a * b` such stretches. With equal values, one side must treat "equal" as smaller.
  - **Hint 3:** Rising stack; pop while the top is **greater than or equal** to the arriving value (a sentinel of `-Infinity` flushes at the end). For each popped `middle`, with `leftEdge` the new top (or `-1`): add `value * (middle - leftEdge) * (arrivingIndex - middle)`.
- **Starter code:**

  ```js
  function sumOfSmallest(values) {
    // TODO: for each popped item add value * left span * right span
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Strongest Reading in Each Window

- **Difficulty:** Intermediate
- **Concepts:** monotonic deque, index expiry, `head` index
- **Problem description:** A sensor sends readings. Return the largest reading in every block of `k` neighbouring readings, left to right, in O(n) time using a deque of indexes. Write `strongestPerWindow(values, k)`.
- **Input:** `values`, an array of numbers; `k`, the window size.
- **Output:** An array of `n - k + 1` maximums.
- **Constraints:** `1 <= k <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  strongestPerWindow([1, 3, -1, -3, 5, 3, 6, 7], 3)
  Output: [3, 3, 5, 5, 6, 7]
  Input:  strongestPerWindow([4, 1, 2, 0], 2)
  Output: [4, 2, 2]
  ```

- **Explanation:** In `[4, 1, 2, 0]` the first window `4, 1` has maximum 4. When the window is `1, 2` the 4 has expired.
- **Hints:**
  - **Hint 1:** Which items could still become the maximum of a later window?
  - **Hint 2:** A smaller item behind a bigger newcomer can be dropped from the back. An item too old is dropped from the front.
  - **Hint 3:** Pop the back while `values[back] <= values[right]`; push `right`; if `deque[head] <= right - k` do `head += 1`; once `right >= k - 1` store `values[deque[head]]`.
- **Starter code:**

  ```js
  function strongestPerWindow(values, k) {
    // TODO: deque of indexes plus a head number; no shift()
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Basins Filled Layer by Layer

- **Difficulty:** Intermediate
- **Concepts:** trapped water with a stack, horizontal layers
- **Problem description:** Bars of width 1 and the given heights stand in a row, and rain fills the gaps between them. Return the total amount of water that stays. Solve it with a stack of falling bar indexes that fills one horizontal layer at each pop. Write `basinWater(heights)`.
- **Input:** `heights`, an array of non-negative whole numbers.
- **Output:** Total water held.
- **Constraints:** `0 <= heights.length <= 100000`.
- **Example:**

  ```text
  Input:  basinWater([3, 0, 2, 0, 4])
  Output: 7
  Input:  basinWater([1, 2, 3])
  Output: 0
  ```

- **Explanation:** Water above the middle bars: 3 + 1 + 3 = 7. A rising staircase holds nothing.
- **Hints:**
  - **Hint 1:** A taller bar arriving closes a basin on its right side.
  - **Hint 2:** Pop a floor bar; the new top is the left wall, the arriving bar is the right wall.
  - **Hint 3:** While the arriving bar is taller than the top: pop `floor`; if the stack is now empty, stop; else add `(min(leftWall, arriving) - floor) * (arrivingIndex - leftIndex - 1)`.
- **Starter code:**

  ```js
  function basinWater(heights) {
    // TODO: on each pop, add one layer of water between two walls
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Keep the Biggest After Removing k

- **Difficulty:** Intermediate
- **Concepts:** greedy stack, deletion budget
- **Problem description:** A number is given as a string of digits. Delete exactly `k` digits so that the digits that remain, in their original order, form the **largest** possible number. Write `biggestAfterRemoving(digits, k)`. Return a string.
- **Input:** `digits`, a string of digits without a leading zero (unless it is `'0'`); `k`, a whole number.
- **Output:** The largest remaining number as a string, of length `digits.length - k`.
- **Constraints:** `1 <= digits.length <= 100000`; `0 <= k < digits.length`.
- **Example:**

  ```text
  Input:  biggestAfterRemoving('1924', 2)
  Output: '94'
  Input:  biggestAfterRemoving('4321', 2)
  Output: '43'
  ```

- **Explanation:** Dropping the 1 and the 2 leaves `94`. In `4321` no digit has a bigger one after it, so the end digits go.
- **Hints:**
  - **Hint 1:** Compare with the lesson's "smallest" version: which comparison flips?
  - **Hint 2:** A smaller digit sitting in front of a bigger digit is worth deleting.
  - **Hint 3:** Pop while the budget allows and the last kept digit is **smaller** than the new digit. After the scan, drop leftover removals from the end.
- **Starter code:**

  ```js
  function biggestAfterRemoving(digits, k) {
    // TODO: stack of kept digits; pop smaller digits while the budget lasts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Smallest Pick of k Numbers

- **Difficulty:** Intermediate
- **Concepts:** greedy stack with a length floor
- **Problem description:** Choose `k` numbers from `values` keeping their order (they need not be neighbours) so the chosen list is the smallest when compared like words: first position first, then second, and so on. Write `smallestPickOfK(values, k)`.
- **Input:** `values`, an array of numbers; `k`, a whole number.
- **Output:** The chosen array of length `k`.
- **Constraints:** `1 <= k <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  smallestPickOfK([3, 5, 2, 6], 2)
  Output: [2, 6]
  Input:  smallestPickOfK([2, 4, 3, 3, 5, 4, 9, 6], 4)
  Output: [2, 3, 3, 4]
  ```

- **Explanation:** In the first example, `[2, 6]` beats `[3, 5]` because 2 is smaller than 3 in the first place.
- **Hints:**
  - **Hint 1:** This is "remove digits" with a different budget: you may remove only as long as enough items remain to fill `k`.
  - **Hint 2:** After popping, the stack plus the items still to come must be able to reach `k`.
  - **Hint 3:** For each index: while the top is bigger than the new value and `stack.length - 1 + (n - index) >= k`, pop. Then push only if `stack.length < k`.
- **Starter code:**

  ```js
  function smallestPickOfK(values, k) {
    // TODO: stack that never grows past k and never pops below what is still needed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Next More Frequent Item

- **Difficulty:** Intermediate
- **Concepts:** stack with a derived key, frequency `Map`
- **Problem description:** Count how often each value appears in the whole array. For each position, find the first value to its right whose total count is **strictly greater** than the count of the current value. Return that value, or `-1`. Write `nextMoreFrequent(values)`.
- **Input:** `values`, an array of numbers.
- **Output:** An array of values (or `-1`).
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  nextMoreFrequent([1, 1, 2, 3, 2, 1])
  Output: [-1, -1, 1, 2, 1, -1]
  Input:  nextMoreFrequent([1, 2, 2])
  Output: [2, -1, -1]
  ```

- **Explanation:** The counts are 1: three times, 2: twice, 3: once. The first 2 (count 2) meets a 1 (count 3) at the end. The 3 (count 1) meets the second 2 (count 2).
- **Hints:**
  - **Hint 1:** Compare counts instead of values.
  - **Hint 2:** Build the count `Map` first, with a normal loop.
  - **Hint 3:** Run the next-greater stack on the key `counts.get(values[index])`; on a pop store `values[index]`.
- **Starter code:**

  ```js
  function nextMoreFrequent(values) {
    // TODO: count with a Map, then next-greater by count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Hop Pointers Instead of a Stack

- **Difficulty:** Intermediate
- **Concepts:** reusing answers, right-to-left scan, no extra stack
- **Problem description:** Solve "days until a warmer day" without a stack: scan the days from right to left, and when day `d` needs a warmer day, start at `d + 1` and **hop** forward using the answers already computed for later days. Write `warmerByHopping(temps)` and return the waiting days (`0` if none).
- **Input:** `temps`, an array of numbers.
- **Output:** An array of waiting days.
- **Constraints:** `0 <= temps.length <= 100000`.
- **Example:**

  ```text
  Input:  warmerByHopping([20, 21, 19, 23, 22, 25])
  Output: [1, 2, 1, 2, 1, 0]
  Input:  warmerByHopping([60, 50, 40])
  Output: [0, 0, 0]
  ```

- **Explanation:** For the 21 (day 1): day 2 (19) is not warmer; day 2's own answer is 1, so hop to day 3 (23), which is warmer. Wait = 2.
- **Hints:**
  - **Hint 1:** If day `next` is not warmer than today, what does `wait[next]` tell you about where to look?
  - **Hint 2:** A `wait[next]` of 0 means nothing later is warmer than `next`, so nothing is warmer than today either.
  - **Hint 3:** `next = day + 1`; while `next < n` and `temps[next] <= temps[day]`: if `wait[next] === 0` set `next = n`, else `next += wait[next]`. If `next < n`, `wait[day] = next - day`.
- **Starter code:**

  ```js
  function warmerByHopping(temps) {
    // TODO: scan right to left, hop with the answers already known
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Next Bigger in a Chain

- **Difficulty:** Intermediate
- **Concepts:** a stack over a linked list, indexes assigned while walking
- **Problem description:** A singly linked list holds numbers. For each node, return the value of the first node after it that is strictly bigger, or `-1`. Write `nextBiggerInChain(head)`, which walks the list once. You cannot index a list, so give each node an index as you meet it.
- **Input:** `head`, the first `ListNode` (`{ value, next }`) or `null`.
- **Output:** An array of answers in list order.
- **Constraints:** `0 <= length <= 100000`.
- **Example:**

  ```text
  Input:  2 -> 1 -> 5
  Output: [5, 5, -1]
  Input:  7 -> 7
  Output: [-1, -1]
  ```

- **Explanation:** The 2 and the 1 both meet the 5. Equal values are not bigger.
- **Hints:**
  - **Hint 1:** Keep an array of the values met so far; a node's index is that array's length when you meet it.
  - **Hint 2:** The stack holds those indexes.
  - **Hint 3:** For each node: push `-1` to the answer, then pop while the node's value is bigger than the top value, filling those answers; push the node's index.
- **Starter code:**

  ```js
  class ListNode {
    constructor(value, next = null) {
      this.value = value;
      this.next = next;
    }
  }

  function nextBiggerInChain(head) {
    // TODO: walk the list once, stack of indexes, answers in list order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: People You Can See Ahead

- **Difficulty:** Intermediate
- **Concepts:** counting pops plus one, scanning from the right
- **Problem description:** People stand in a row facing right, all of **different** heights. Person `i` can see person `j` (to the right) if everybody standing between them is shorter than **both** `i` and `j`. Return how many people each person can see. Write `visibleAhead(heights)`.
- **Input:** `heights`, an array of different positive numbers.
- **Output:** An array of counts.
- **Constraints:** `0 <= heights.length <= 100000`.
- **Example:**

  ```text
  Input:  visibleAhead([10, 6, 8, 5, 11, 9])
  Output: [3, 1, 2, 1, 1, 0]
  Input:  visibleAhead([1, 2, 3])
  Output: [1, 1, 0]
  ```

- **Explanation:** The person of height 10 sees 6, 8 and 11 (the 5 is hidden behind the 8; nobody beyond the 11 is visible). The 8 sees 5 and 11.
- **Hints:**
  - **Hint 1:** Scan from the right; the stack holds people to the right whom nobody closer has hidden.
  - **Hint 2:** Everybody shorter than the new person that is popped is seen. The first taller person left on the stack is seen too.
  - **Hint 3:** From right to left: `count = 0`; while the top is shorter than the current person, pop and add 1; if the stack is not empty add 1; store `count`; push the current index.
- **Starter code:**

  ```js
  function visibleAhead(heights) {
    // TODO: right to left, count pops, plus one for the first taller person
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Sum of Stretch Ranges

- **Difficulty:** Medium
- **Concepts:** contribution technique for both the maximum and the minimum
- **Problem description:** The **range** of a stretch of neighbouring items is its biggest value minus its smallest value. Return the sum of the ranges of all stretches (all subarrays). Write `sumOfRanges(values)` without visiting every stretch. Hint: it is "sum of maximums" minus "sum of minimums".
- **Input:** `values`, an array of whole numbers.
- **Output:** The total of all ranges.
- **Constraints:** `0 <= values.length <= 100000`; the answer fits in a JavaScript safe integer for the tests.
- **Example:**

  ```text
  Input:  sumOfRanges([1, 2, 3])
  Output: 4
  Input:  sumOfRanges([1, 3, 3])
  Output: 4
  ```

- **Explanation:** For `[1, 2, 3]` the stretches `[1,2]`, `[2,3]` have range 1 each and `[1,2,3]` has range 2. For `[1, 3, 3]`: `[1,3]` gives 2 and `[1,3,3]` gives 2.
- **Hints:**
  - **Hint 1:** Each item contributes `value * left * right` as a minimum in some stretches and as a maximum in others.
  - **Hint 2:** The sum of maximums is the negative of the sum of minimums of the negated values (`0 - value`).
  - **Hint 3:** Write the sum-of-minimums stack (pop on `>=`, `-Infinity` sentinel) once as a helper, call it on `values` and on the negated list, and return `0 - minimumsOfNegated - minimums`.
- **Starter code:**

  ```js
  function sumOfRanges(values) {
    // TODO: sum of maximums minus sum of minimums, with one helper for minimums
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Longest Calm Stretch

- **Difficulty:** Medium
- **Concepts:** two monotonic deques inside a variable window
- **Problem description:** Find the length of the longest stretch of neighbouring readings where the biggest reading minus the smallest reading is at most `limit`. Write `longestCalmStretch(values, limit)`. A plain total cannot track the maximum and minimum of a changing window, so keep one deque for each.
- **Input:** `values`, an array of numbers; `limit`, a number that is 0 or more.
- **Output:** The length of the longest calm stretch (`0` for an empty array).
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  longestCalmStretch([8, 2, 4, 7], 4)
  Output: 2
  Input:  longestCalmStretch([4, 2, 2, 2, 4, 4, 2, 2], 0)
  Output: 3
  ```

- **Explanation:** In `[8, 2, 4, 7]` the pair `4, 7` has range 3, but `2, 4, 7` has range 5. With `limit = 0` the longest run of equal values is the three 2s.
- **Hints:**
  - **Hint 1:** Use the variable window: grow `right`, shrink `left` while the stretch is not calm.
  - **Hint 2:** A decreasing deque of indexes gives the window maximum at its front, an increasing one gives the minimum.
  - **Hint 3:** After adding `right` to both deques, while `max - min > limit`: `left += 1` and advance either deque's `head` when its front index is below `left`. Then update `longest`.
- **Starter code:**

  ```js
  function longestCalmStretch(values, limit) {
    // TODO: variable window with a max deque and a min deque
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Widest Climb Between Two Days

- **Difficulty:** Medium
- **Concepts:** a stack of candidates, scanning from the right
- **Problem description:** Find two days `i < j` with `prices[i] <= prices[j]` that are as far apart as possible, and return `j - i` (`0` if no such pair exists). Write `widestClimb(prices)` in O(n).
- **Input:** `prices`, an array of numbers.
- **Output:** The largest `j - i`.
- **Constraints:** `0 <= prices.length <= 100000`.
- **Example:**

  ```text
  Input:  widestClimb([6, 0, 8, 2, 1, 5])
  Output: 4
  Input:  widestClimb([5, 4, 3])
  Output: 0
  ```

- **Explanation:** Day 1 (price 0) and day 5 (price 5) are 4 days apart. In a falling list no later price is at least an earlier one.
- **Hints:**
  - **Hint 1:** Which days could ever be the best starting day `i`? A day that is not lower than an earlier day is never a better start.
  - **Hint 2:** Build a stack of start candidates whose prices strictly fall as you move right.
  - **Hint 3:** Then scan `j` from the last day down to 0: while the top candidate's price is at most `prices[j]`, record `j - top` and pop it (a smaller `j` can only be closer).
- **Starter code:**

  ```js
  function widestClimb(prices) {
    // TODO: stack of falling start candidates, then scan j from the right
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Dip After the Peak Pattern

- **Difficulty:** Medium
- **Concepts:** a stack that remembers the last popped value
- **Problem description:** Return `true` if there are three positions `i < j < k` with `values[i] < values[k] < values[j]`: a low value, then a high value, then a value in between (the "dip after the peak"). Write `hasPeakDipPattern(values)` in O(n).
- **Input:** `values`, an array of numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  hasPeakDipPattern([3, 1, 4, 2])
  Output: true
  Input:  hasPeakDipPattern([1, 2, 3, 4])
  Output: false
  ```

- **Explanation:** In `[3, 1, 4, 2]` take 1, 4, 2: 1 < 2 < 4. In a rising list there is no dip.
- **Hints:**
  - **Hint 1:** Scan from the right. Think of the last two values of the pattern as "a big value with a smaller value after it".
  - **Hint 2:** Keep a falling stack of candidates for the high value, and remember `third`, the largest value popped so far (it has a bigger value before it).
  - **Hint 3:** Right to left: if `values[i] < third`, return `true`. Otherwise pop every stacked value smaller than `values[i]`, keeping the largest of them as `third`, and push `values[i]`.
- **Starter code:**

  ```js
  function hasPeakDipPattern(values) {
    // TODO: scan from the right with a stack and a "third" value
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Stretch Above a Threshold

- **Difficulty:** Medium
- **Concepts:** histogram widths against a threshold
- **Problem description:** Find the **largest** length `L` for which some stretch of `L` neighbouring items has every item strictly greater than `threshold / L`. Return `L`, or `-1` if no stretch works. Write `stretchAboveThreshold(values, threshold)`. Think of it as: smallest item in the stretch times the stretch length must beat the threshold.
- **Input:** `values`, an array of positive whole numbers; `threshold`, a positive whole number.
- **Output:** The largest valid length, or `-1`.
- **Constraints:** `1 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  stretchAboveThreshold([1, 3, 4, 3, 1], 6)
  Output: 3
  Input:  stretchAboveThreshold([1, 2], 10)
  Output: -1
  ```

- **Explanation:** The stretch `3, 4, 3` has length 3 and every item is above `6 / 3 = 2`. No longer stretch works: the whole row has a 1, and `1 * 5` is not above 6.
- **Hints:**
  - **Hint 1:** "Every item above `threshold / L`" means `smallest * L > threshold`.
  - **Hint 2:** For each item as the smallest, the widest stretch has the width found in Problem 22 or Problem 31.
  - **Hint 3:** Use the histogram stack. On each pop, if `height * width > threshold`, keep the widest `width` seen. Return it, or `-1` if none.
- **Starter code:**

  ```js
  function stretchAboveThreshold(values, threshold) {
    // TODO: histogram stack; record widths whose height * width beats the threshold
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Best Jumps With a Window of Reach

- **Difficulty:** Medium
- **Concepts:** window maximum feeding a table of best scores
- **Problem description:** You stand on index 0 of `scores`. Each jump moves forward by 1 to `k` places. Your total is the sum of the scores of every index you stand on, including the first and the last. Return the best total for a route from index 0 to the last index. Write `bestJumpScore(scores, k)` in O(n).
- **Input:** `scores`, an array of whole numbers (may be negative); `k`, the longest jump.
- **Output:** The best total.
- **Constraints:** `1 <= scores.length <= 100000`; `1 <= k <= scores.length`.
- **Example:**

  ```text
  Input:  bestJumpScore([1, -1, -2, 4, -7, 3], 2)
  Output: 7
  Input:  bestJumpScore([10, -5, -2, 4, 0, 3], 3)
  Output: 17
  ```

- **Explanation:** The first example's best route is indexes 0, 1, 3, 5: `1 - 1 + 4 + 3 = 7`. In the second, jump 0, 3, 5: `10 + 4 + 3 = 17`.
- **Hints:**
  - **Hint 1:** Let `best[i]` be the best total of a route ending at `i`. Which earlier positions can reach `i`?
  - **Hint 2:** `best[i] = scores[i] + the largest best[j]` for `j` from `i - k` to `i - 1`: a window maximum over `best`.
  - **Hint 3:** Keep a deque of indexes whose `best` values fall from front to back. For each `i`: drop the front if it is below `i - k`; use the front; pop the back while its `best` is at most `best[i]`; push `i`.
- **Starter code:**

  ```js
  function bestJumpScore(scores, k) {
    // TODO: best[i] = scores[i] + window maximum of best, using a deque
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Shortest Stretch Reaching a Target

- **Difficulty:** Medium
- **Concepts:** prefix sums with a monotonic deque, negative numbers
- **Problem description:** Find the length of the shortest non-empty stretch of neighbouring items whose total is **at least** `target`. Items may be negative, so an ordinary variable window does not work. Return `-1` if no stretch reaches the target. Write `shortestStretchAtLeast(values, target)`.
- **Input:** `values`, an array of whole numbers; `target`, a positive whole number.
- **Output:** The shortest length, or `-1`.
- **Constraints:** `1 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  shortestStretchAtLeast([2, -1, 2], 3)
  Output: 3
  Input:  shortestStretchAtLeast([84, -37, 32, 40, 95], 167)
  Output: 3
  ```

- **Explanation:** In the first example only the whole row totals 3. In the second, `32, 40, 95` totals 167.
- **Hints:**
  - **Hint 1:** A stretch total is `prefix[end] - prefix[start]`, with `prefix[0] = 0`.
  - **Hint 2:** Keep a deque of start positions whose prefix values rise. A start whose prefix is not lower than a later one is useless.
  - **Hint 3:** For each `end`: while `prefix[end] - prefix[front] >= target`, record `end - front` and drop the front (a later end only makes it longer). Then pop the back while its prefix is at least `prefix[end]`, and push `end`.
- **Starter code:**

  ```js
  function shortestStretchAtLeast(values, target) {
    // TODO: prefix sums and a deque of start positions with rising prefix values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Convoys on a One-Lane Road

- **Difficulty:** Medium
- **Concepts:** sorting, then a stack of arrival times
- **Problem description:** Cars drive toward a town at position `target` on a one-lane road. A car cannot pass the car ahead; if it catches up it slows down and drives right behind it (they form a **convoy**). Car `i` starts at `positions[i]` with a constant `speeds[i]`. Count how many convoys arrive at the town (a convoy is one or more cars arriving together). Write `countConvoys(target, positions, speeds)`.
- **Input:** `target`, a number; `positions`, different starting positions below `target`; `speeds`, positive speeds of the same length.
- **Output:** The number of convoys.
- **Constraints:** `0 <= positions.length <= 100000`. Sorting is allowed.
- **Example:**

  ```text
  Input:  countConvoys(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3])
  Output: 3
  Input:  countConvoys(100, [0, 2, 4], [4, 2, 1])
  Output: 1
  ```

- **Explanation:** In the first example the cars from 10 and 8 arrive together, the cars from 5 and 3 together, and the car from 0 alone: 3. In the second all three merge behind the car at 4.
- **Hints:**
  - **Hint 1:** Start with the car closest to the town. Its arrival time, if it were alone, is `(target - position) / speed`.
  - **Hint 2:** A car behind with an arrival time not larger than the one ahead catches up and joins it.
  - **Hint 3:** Sort the cars by position, from the closest to the town. Keep a stack of convoy arrival times; push a car's time only if it is **larger** than the top; the stack size is the answer.
- **Starter code:**

  ```js
  function countConvoys(target, positions, speeds) {
    // TODO: sort by position (closest first), keep a stack of rising arrival times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Design a Rolling Max Tracker

- **Difficulty:** Medium
- **Concepts:** a streaming deque in a class
- **Problem description:** Write a class `RollingMax` whose constructor takes `k`, the number of latest values to consider. Its method `add(value)` records a new value and returns the maximum of the last `k` values added (fewer than `k` while the stream is still short). Each call must take O(1) amortised time.
- **Input:** `new RollingMax(k)`; `add(value)` with a number.
- **Output:** `add` returns the current maximum.
- **Constraints:** `1 <= k <= 100000`; at most 100000 calls.
- **Example:**

  ```text
  Input:  k = 3, add(1), add(3), add(2), add(0), add(1), add(5)
  Output: 1, 3, 3, 3, 2, 5
  Input:  k = 1, add(4), add(2)
  Output: 4, 2
  ```

- **Explanation:** After the fifth call the last three values are `2, 0, 1`, so the maximum is 2. With `k = 1` the answer is always the latest value.
- **Hints:**
  - **Hint 1:** The deque from Problem 33 must now live inside the object, and its indexes must survive between calls.
  - **Hint 2:** Count the values added so far; the new value's index is that count.
  - **Hint 3:** Keep `deque` entries `{ index, value }` and a `head` number. In `add`: pop the back while its value is at most the new one, push the new entry, advance `head` if the front's index is `<= index - k`, and return the front's value.
- **Starter code:**

  ```js
  class RollingMax {
    constructor(k) {
      this.k = k;
      this.count = 0;
      this.deque = [];
      this.head = 0;
    }

    add(value) {
      // TODO: pop the back, push the entry, expire the front, return the front value
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Best Stretch Through a Checkpoint

- **Difficulty:** Medium
- **Concepts:** previous and next smaller boundaries that must contain a position
- **Problem description:** The **score** of a stretch of neighbouring items is its smallest value times its length. Among all stretches that contain the index `checkpoint`, return the best score. Write `bestScoreThrough(values, checkpoint)`.
- **Input:** `values`, an array of positive whole numbers; `checkpoint`, a valid index.
- **Output:** The best score.
- **Constraints:** `1 <= values.length <= 100000`; `0 <= checkpoint < values.length`.
- **Example:**

  ```text
  Input:  bestScoreThrough([1, 4, 3, 7, 4, 5], 3)
  Output: 15
  Input:  bestScoreThrough([5, 5, 4, 5, 4, 1, 1, 1], 0)
  Output: 20
  ```

- **Explanation:** In the first example the stretch from index 1 to 5 has smallest value 3 and length 5: 15, and it contains index 3. In the second, indexes 0 to 4 have smallest 4 and length 5: 20.
- **Hints:**
  - **Hint 1:** Whichever item is the smallest in the best stretch, that stretch can be widened up to its strictly smaller neighbours without lowering the score.
  - **Hint 2:** So for each item, compute the previous and next strictly smaller indexes (as in Problem 22).
  - **Hint 3:** An item counts only if `left < checkpoint < right`; then its score is `value * (right - left - 1)`. Return the best.
- **Starter code:**

  ```js
  function bestScoreThrough(values, checkpoint) {
    // TODO: boundaries for each item, keep those whose stretch contains the checkpoint
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I can write next greater, next smaller and previous smaller with a stack of indexes without looking.
- [ ] I can say, for equal items, whether my loop pops on `>` or `>=` and why.
- [ ] I can trace a monotonic stack by hand and count its pushes and pops.
- [ ] I can solve a circular question by walking `2n` positions and pushing only in the first lap.
- [ ] I can find the largest rectangle in a histogram and add up stretch minimums with the contribution idea.
- [ ] I can write a window maximum with a deque, expiring the front by index.
- [ ] I can explain why each solution is O(n) although it has a loop inside a loop.
- [ ] I can pick between a stack, a deque, a plain window and a greedy stack from the wording of a question.

## Solutions and Explanations

### Solution 01: Next Bigger by Brute Force

```js
const assert = require('node:assert/strict');

function nextBiggerSlow(values) {
  const answer = [];
  for (let index = 0; index < values.length; index += 1) {
    let found = -1;
    for (let ahead = index + 1; ahead < values.length; ahead += 1) {
      if (values[ahead] > values[index]) {
        found = values[ahead];
        break;
      }
    }
    answer.push(found);
  }
  return answer;
}

assert.deepEqual(nextBiggerSlow([4, 2, 7, 3, 5]), [7, 7, -1, 5, -1]);
assert.deepEqual(nextBiggerSlow([3, 2, 1]), [-1, -1, -1]);
assert.deepEqual(nextBiggerSlow([]), []);
assert.deepEqual(nextBiggerSlow([2, 2, 3]), [3, 3, -1]); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** For each item, start with `-1` and scan to the right. The first strictly bigger value ends the scan with `break`. This is clear but slow on falling lists, which is what the stack versions fix.

**Dry run:** `[4, 2, 7, 3, 5]`.

| index | value | items scanned | answer |
|---|---|---|---|
| 0 | 4 | 2, 7 | 7 |
| 1 | 2 | 7 | 7 |
| 2 | 7 | 3, 5 | -1 |
| 3 | 3 | 5 | 5 |
| 4 | 5 | none | -1 |

**Time complexity:** O(n²) in the worst case, where `n` is the number of items (a falling list scans to the end every time).

**Space complexity:** O(1) auxiliary; the answer array is output.

**Edge cases:** An empty array gives `[]`. Equal values are not bigger.

**Additional test:** `nextBiggerSlow([2, 2, 3])` is `[3, 3, -1]` (also asserted above).

### Solution 02: Stack Snapshots

```js
const assert = require('node:assert/strict');

function stackSnapshots(values) {
  const snapshots = [];
  const stack = [];
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[index] > values[stack[stack.length - 1]]) {
      stack.pop();
    }
    stack.push(index);
    snapshots.push(stack.slice()); // a copy, so later pushes do not change it
  }
  return snapshots;
}

assert.deepEqual(stackSnapshots([4, 2, 7, 3]), [[0], [0, 1], [2], [2, 3]]);
assert.deepEqual(stackSnapshots([1, 2, 3]), [[0], [1], [2]]);
assert.deepEqual(stackSnapshots([]), []);
assert.deepEqual(stackSnapshots([3, 2, 1]), [[0], [0, 1], [0, 1, 2]]); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** The rule is the next-greater loop. `stack.slice()` copies the array at that moment. Without the copy every snapshot would be the same array and show only the final stack.

**Dry run:** `[4, 2, 7, 3]`.

| index | value | pops | stack after push |
|---|---|---|---|
| 0 | 4 | none | [0] |
| 1 | 2 | none (2 is not bigger than 4) | [0, 1] |
| 2 | 7 | 1, then 0 | [2] |
| 3 | 3 | none | [2, 3] |

**Time complexity:** O(n²) in the worst case, because each copy can hold up to `n` indexes (the stack work alone is O(n)).

**Space complexity:** O(n²) for the output in the worst case; O(n) auxiliary for the stack.

**Edge cases:** Empty input gives `[]`. A falling list never pops, so the stack grows.

**Additional test:** `stackSnapshots([3, 2, 1])` grows by one index each step (also asserted above).

### Solution 03: Next Bigger Value

```js
const assert = require('node:assert/strict');

function nextBigger(values) {
  const answer = new Array(values.length).fill(-1);
  const stack = []; // indexes of items still waiting for a bigger value
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[index] > values[stack[stack.length - 1]]) {
      answer[stack.pop()] = values[index];
    }
    stack.push(index);
  }
  return answer;
}

assert.deepEqual(nextBigger([1, 3, 2, 4]), [3, 4, 4, -1]);
assert.deepEqual(nextBigger([5, 5]), [-1, -1]);
assert.deepEqual(nextBigger([]), []);
assert.deepEqual(nextBigger([4, 2, 7, 3, 5]), [7, 7, -1, 5, -1]); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** Items on the stack are the ones still waiting. Their values never rise from bottom to top, so a new value only needs to look at the top. Each pop is an answered question. Items never popped keep `-1`.

**Dry run:** `[1, 3, 2, 4]`.

| index | value | pops (item gets answer) | stack after |
|---|---|---|---|
| 0 | 1 | none | [0] |
| 1 | 3 | 0 gets 3 | [1] |
| 2 | 2 | none | [1, 2] |
| 3 | 4 | 2 gets 4, 1 gets 4 | [3] |

**Time complexity:** O(n), where `n` is the number of items: each index is pushed once and popped at most once.

**Space complexity:** O(n) auxiliary for the stack in the worst case; the answer is output.

**Edge cases:** Empty array, equal values (no pop on equal), a falling list (nothing popped).

**Additional test:** `nextBigger([4, 2, 7, 3, 5])` equals the answer from the brute-force problem (also asserted above).

### Solution 04: Pops Caused by Each Item

```js
const assert = require('node:assert/strict');

function popsPerItem(values) {
  const counts = [];
  const stack = [];
  for (let index = 0; index < values.length; index += 1) {
    let pops = 0;
    while (stack.length > 0 && values[index] > values[stack[stack.length - 1]]) {
      stack.pop();
      pops += 1;
    }
    counts.push(pops);
    stack.push(index);
  }
  return counts;
}

assert.deepEqual(popsPerItem([4, 2, 7, 3, 5]), [0, 0, 2, 0, 1]);
assert.deepEqual(popsPerItem([1, 2, 3]), [0, 1, 1]);
assert.deepEqual(popsPerItem([]), []);
assert.deepEqual(popsPerItem([5, 4, 3]), [0, 0, 0]); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** The counter `pops` is reset for each arrival and increased inside the `while`. One arrival can pop many items, but the total over all arrivals is at most `n`.

**Dry run:** `[4, 2, 7, 3, 5]`.

| index | value | stack before | pops | stack after |
|---|---|---|---|---|
| 0 | 4 | [] | 0 | [0] |
| 1 | 2 | [0] | 0 | [0, 1] |
| 2 | 7 | [0, 1] | 2 | [2] |
| 3 | 3 | [2] | 0 | [2, 3] |
| 4 | 5 | [2, 3] | 1 | [2, 4] |

**Time complexity:** O(n) for `n` items (each index is popped at most once).

**Space complexity:** O(n) auxiliary for the stack; the counts are output.

**Edge cases:** Empty input; a falling list gives all zeros; equal values do not pop.

**Additional test:** `popsPerItem([5, 4, 3])` is `[0, 0, 0]` (also asserted above).

### Solution 05: Waiting for a Warmer Day

```js
const assert = require('node:assert/strict');

function waitForWarmer(temps) {
  const wait = new Array(temps.length).fill(0);
  const stack = []; // indexes of days still waiting for a warmer day
  for (let day = 0; day < temps.length; day += 1) {
    while (stack.length > 0 && temps[day] > temps[stack[stack.length - 1]]) {
      const waitingDay = stack.pop();
      wait[waitingDay] = day - waitingDay;
    }
    stack.push(day);
  }
  return wait;
}

assert.deepEqual(waitForWarmer([20, 21, 19, 23, 22, 25]), [1, 2, 1, 2, 1, 0]);
assert.deepEqual(waitForWarmer([60, 50, 40]), [0, 0, 0]);
assert.deepEqual(waitForWarmer([]), []);
assert.deepEqual(waitForWarmer([5, 5, 6]), [2, 1, 0]); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** The stack holds day indexes. When today is warmer than the day on top, that day's wait is `today - thatDay`, which is only possible because the index was stored.

**Dry run:** `[20, 21, 19, 23, 22, 25]`.

| day | temp | pops (day: wait) | stack after |
|---|---|---|---|
| 0 | 20 | none | [0] |
| 1 | 21 | 0: 1 | [1] |
| 2 | 19 | none | [1, 2] |
| 3 | 23 | 2: 1, 1: 2 | [3] |
| 4 | 22 | none | [3, 4] |
| 5 | 25 | 4: 1, 3: 2 | [5] |

**Time complexity:** O(n), where `n` is the number of days.

**Space complexity:** O(n) auxiliary for the stack in the worst case.

**Edge cases:** Equal temperatures are not warmer; the last day is always 0; an empty list returns `[]`.

**Additional test:** `waitForWarmer([5, 5, 6])` is `[2, 1, 0]` (also asserted above).

### Solution 06: Next Smaller Value

```js
const assert = require('node:assert/strict');

function nextSmaller(values) {
  const answer = new Array(values.length).fill(-1);
  const stack = []; // indexes of items waiting for a smaller value; values never fall along it
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[index] < values[stack[stack.length - 1]]) {
      answer[stack.pop()] = values[index];
    }
    stack.push(index);
  }
  return answer;
}

assert.deepEqual(nextSmaller([4, 2, 7, 3, 5]), [2, -1, 3, -1, -1]);
assert.deepEqual(nextSmaller([1, 2, 3]), [-1, -1, -1]);
assert.deepEqual(nextSmaller([]), []);
assert.deepEqual(nextSmaller([3, 3, 1]), [1, 1, -1]); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** Identical to Problem 03 with the comparison flipped. The stack now rises from bottom to top, because an item stays only while no smaller value has arrived.

**Dry run:** `[4, 2, 7, 3, 5]`.

| index | value | pops (item gets answer) | stack after |
|---|---|---|---|
| 0 | 4 | none | [0] |
| 1 | 2 | 0 gets 2 | [1] |
| 2 | 7 | none | [1, 2] |
| 3 | 3 | 2 gets 3 | [1, 3] |
| 4 | 5 | none | [1, 3, 4] |

**Time complexity:** O(n) for `n` items.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** A rising list keeps everything on the stack; equal values are not smaller.

**Additional test:** `nextSmaller([3, 3, 1])` is `[1, 1, -1]` (also asserted above): the 1 answers both 3s.

### Solution 07: Previous Smaller Value

```js
const assert = require('node:assert/strict');

function previousSmaller(values) {
  const answer = [];
  const stack = []; // indexes with strictly rising values
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[stack[stack.length - 1]] >= values[index]) {
      stack.pop();
    }
    answer.push(stack.length === 0 ? -1 : values[stack[stack.length - 1]]);
    stack.push(index);
  }
  return answer;
}

assert.deepEqual(previousSmaller([4, 2, 7, 3, 5]), [-1, -1, 2, 2, 3]);
assert.deepEqual(previousSmaller([3, 3, 3]), [-1, -1, -1]);
assert.deepEqual(previousSmaller([]), []);
assert.deepEqual(previousSmaller([1, 2, 3]), [-1, 1, 2]); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** Here the answer belongs to the **new** item. Pop every top that is not smaller (they can never be the nearest smaller neighbour of this item or of any later item that this item would hide). The top that remains is the nearest smaller item to the left.

**Dry run:** `[4, 2, 7, 3, 5]`.

| index | value | pops | top after pops | answer |
|---|---|---|---|---|
| 0 | 4 | none | empty | -1 |
| 1 | 2 | 0 (4 >= 2) | empty | -1 |
| 2 | 7 | none | 1 (value 2) | 2 |
| 3 | 3 | 2 (7 >= 3) | 1 (value 2) | 2 |
| 4 | 5 | none | 3 (value 3) | 3 |

**Time complexity:** O(n) for `n` items.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Equal values are popped, so they are never "smaller". The first item always gets `-1`.

**Additional test:** `previousSmaller([1, 2, 3])` is `[-1, 1, 2]` (also asserted above).

### Solution 08: Previous Bigger Value

```js
const assert = require('node:assert/strict');

function previousBigger(values) {
  const answer = [];
  const stack = []; // indexes with strictly falling values
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[stack[stack.length - 1]] <= values[index]) {
      stack.pop();
    }
    answer.push(stack.length === 0 ? -1 : values[stack[stack.length - 1]]);
    stack.push(index);
  }
  return answer;
}

assert.deepEqual(previousBigger([4, 2, 7, 3, 5]), [-1, 4, -1, 7, 7]);
assert.deepEqual(previousBigger([1, 2, 3]), [-1, -1, -1]);
assert.deepEqual(previousBigger([]), []);
assert.deepEqual(previousBigger([3, 3, 1]), [-1, -1, 3]); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** The mirror of Problem 07: pop tops that are smaller than or equal to the new value; the top that remains is the nearest strictly bigger item on the left.

**Dry run:** `[4, 2, 7, 3, 5]`.

| index | value | pops | top after pops | answer |
|---|---|---|---|---|
| 0 | 4 | none | empty | -1 |
| 1 | 2 | none | 0 (value 4) | 4 |
| 2 | 7 | 1, 0 | empty | -1 |
| 3 | 3 | none | 2 (value 7) | 7 |
| 4 | 5 | 3 | 2 (value 7) | 7 |

**Time complexity:** O(n) for `n` items.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Equal values are popped, so they never count as bigger.

**Additional test:** `previousBigger([3, 3, 1])` is `[-1, -1, 3]` (also asserted above).

### Solution 09: Pushes and Pops Total

```js
const assert = require('node:assert/strict');

function pushAndPopTotals(values) {
  let pushes = 0;
  let pops = 0;
  const stack = [];
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[index] > values[stack[stack.length - 1]]) {
      stack.pop();
      pops += 1;
    }
    stack.push(index);
    pushes += 1;
  }
  return [pushes, pops];
}

assert.deepEqual(pushAndPopTotals([4, 2, 7, 3, 5]), [5, 3]);
assert.deepEqual(pushAndPopTotals([3, 2, 1]), [3, 0]);
assert.deepEqual(pushAndPopTotals([]), [0, 0]);
assert.deepEqual(pushAndPopTotals([1, 2, 3]), [3, 2]); // additional test
const [pushes, pops] = pushAndPopTotals([9, 1, 8, 2, 7, 3, 6, 4, 5, 10]);
assert.ok(pushes === 10 && pops <= pushes);
console.log('Solution 09: all tests passed');
```

**Approach:** Two counters beside the two stack operations. Pushes equal `n`. Pops can never exceed pushes, because only a pushed item can be popped, and each is popped at most once. So the total is at most `2n`.

**Dry run:** `[4, 2, 7, 3, 5]`.

| index | value | pops this step | pushes so far | pops so far |
|---|---|---|---|---|
| 0 | 4 | 0 | 1 | 0 |
| 1 | 2 | 0 | 2 | 0 |
| 2 | 7 | 2 | 3 | 2 |
| 3 | 3 | 0 | 4 | 2 |
| 4 | 5 | 1 | 5 | 3 |

**Time complexity:** O(n) for `n` items.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty input gives `[0, 0]`; a rising list pops `n - 1` items.

**Additional test:** `pushAndPopTotals([1, 2, 3])` is `[3, 2]` (also asserted above), and a longer mixed list keeps `pops <= pushes`.

### Solution 10: Sunset Rooftops

```js
const assert = require('node:assert/strict');

function sunsetRooftops(heights) {
  const stack = []; // indexes of buildings not yet hidden by a taller-or-equal one on their right
  for (let index = 0; index < heights.length; index += 1) {
    while (stack.length > 0 && heights[stack[stack.length - 1]] <= heights[index]) {
      stack.pop(); // hidden by this building
    }
    stack.push(index);
  }
  return stack;
}

assert.deepEqual(sunsetRooftops([4, 2, 3, 1]), [0, 2, 3]);
assert.deepEqual(sunsetRooftops([3, 3]), [1]);
assert.deepEqual(sunsetRooftops([7]), [0]);
assert.deepEqual(sunsetRooftops([1, 2, 3, 4]), [3]); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** A building is hidden as soon as a building at least as tall appears to its right. Popping those leaves only buildings that nobody has hidden, so the final stack is the answer. Its heights fall from bottom to top.

**Dry run:** `[4, 2, 3, 1]`.

| index | height | pops | stack after |
|---|---|---|---|
| 0 | 4 | none | [0] |
| 1 | 2 | none | [0, 1] |
| 2 | 3 | 1 (2 <= 3) | [0, 2] |
| 3 | 1 | none | [0, 2, 3] |

**Time complexity:** O(n) for `n` buildings.

**Space complexity:** O(n) auxiliary in the worst case (a falling list); the stack is also the output.

**Edge cases:** Equal heights hide the earlier one, so `[3, 3]` gives `[1]`. A single building sees the sunset.

**Additional test:** `sunsetRooftops([1, 2, 3, 4])` is `[3]` (also asserted above).

### Solution 11: Fix the Equal-Value Slip

```js
const assert = require('node:assert/strict');

function nextStrictlyBigger(values) {
  const answer = new Array(values.length).fill(-1);
  const stack = [];
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[index] > values[stack[stack.length - 1]]) {
      answer[stack.pop()] = values[index];
    }
    stack.push(index);
  }
  return answer;
}

assert.deepEqual(nextStrictlyBigger([2, 2, 3]), [3, 3, -1]);
assert.deepEqual(nextStrictlyBigger([4, 4]), [-1, -1]);
assert.deepEqual(nextStrictlyBigger([]), []);
assert.deepEqual(nextStrictlyBigger([1, 1, 1, 2]), [2, 2, 2, -1]); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** The bug is `>=`. With `>=`, an equal value pops the top and counts as its "bigger" neighbour. Changing it to `>` keeps equal items on the stack until a truly bigger value arrives.

**Dry run:** `[2, 2, 3]` with the fixed code.

| index | value | pops | stack after |
|---|---|---|---|
| 0 | 2 | none | [0] |
| 1 | 2 | none (2 is not greater than 2) | [0, 1] |
| 2 | 3 | 1 gets 3, 0 gets 3 | [2] |

**Time complexity:** O(n) for `n` items.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty array; all-equal array gives all `-1`.

**Additional test:** `nextStrictlyBigger([1, 1, 1, 2])` is `[2, 2, 2, -1]` (also asserted above).

### Solution 12: Fix the Value Stack

```js
const assert = require('node:assert/strict');

function distanceToWarmer(temps) {
  const wait = new Array(temps.length).fill(0);
  const stack = []; // day indexes, not temperatures
  for (let day = 0; day < temps.length; day += 1) {
    while (stack.length > 0 && temps[day] > temps[stack[stack.length - 1]]) {
      const waitingDay = stack.pop();
      wait[waitingDay] = day - waitingDay;
    }
    stack.push(day);
  }
  return wait;
}

assert.deepEqual(distanceToWarmer([30, 40, 35, 50]), [1, 2, 1, 0]);
assert.deepEqual(distanceToWarmer([9]), [0]);
assert.deepEqual(distanceToWarmer([]), []);
assert.deepEqual(distanceToWarmer([3, 2, 1, 4]), [3, 2, 1, 0]); // additional test
console.log('Solution 12: all tests passed');
```

**Approach:** The buggy code pushed `temps[day]`, so `stack.pop()` returned a temperature, not a day, and `day - waitingDay` meant nothing. The fix pushes `day` and reads the top temperature through the index.

**Dry run:** `[30, 40, 35, 50]`.

| day | temp | pops (day: wait) | stack after |
|---|---|---|---|
| 0 | 30 | none | [0] |
| 1 | 40 | 0: 1 | [1] |
| 2 | 35 | none | [1, 2] |
| 3 | 50 | 2: 1, 1: 2 | [3] |

**Time complexity:** O(n) for `n` days.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty list; a single day gives `[0]`.

**Additional test:** `distanceToWarmer([3, 2, 1, 4])` is `[3, 2, 1, 0]` (also asserted above).

### Solution 13: Fix the Missing Default

```js
const assert = require('node:assert/strict');

function nextBiggerWithDefault(values) {
  const answer = new Array(values.length).fill(-1); // default for items never popped
  const stack = [];
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[index] > values[stack[stack.length - 1]]) {
      answer[stack.pop()] = values[index];
    }
    stack.push(index);
  }
  return answer;
}

assert.deepEqual(nextBiggerWithDefault([3, 1, 2]), [-1, 2, -1]);
assert.deepEqual(nextBiggerWithDefault([1, 5]), [5, -1]);
assert.deepEqual(nextBiggerWithDefault([]), []);
assert.deepEqual(nextBiggerWithDefault([9, 8, 7]), [-1, -1, -1]); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** Only a pop writes an answer. Items that stay on the stack are never written, so `new Array(n)` leaves `undefined` there. `.fill(-1)` sets the default for everything before the loop.

**Dry run:** `[3, 1, 2]`.

| index | value | pops (item gets answer) | answer array | stack |
|---|---|---|---|---|
| start | | | [-1, -1, -1] | [] |
| 0 | 3 | none | [-1, -1, -1] | [0] |
| 1 | 1 | none | [-1, -1, -1] | [0, 1] |
| 2 | 2 | 1 gets 2 | [-1, 2, -1] | [0, 2] |

**Time complexity:** O(n) for `n` items.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty array; a falling list stays all `-1`.

**Additional test:** `nextBiggerWithDefault([9, 8, 7])` is `[-1, -1, -1]` (also asserted above).

### Solution 14: Price Streak Lengths

```js
const assert = require('node:assert/strict');

function priceStreaks(prices) {
  const streaks = [];
  const stack = []; // indexes of prices that are strictly bigger than everything pushed after them
  for (let day = 0; day < prices.length; day += 1) {
    while (stack.length > 0 && prices[stack[stack.length - 1]] <= prices[day]) {
      stack.pop();
    }
    const blocker = stack.length === 0 ? -1 : stack[stack.length - 1];
    streaks.push(day - blocker);
    stack.push(day);
  }
  return streaks;
}

assert.deepEqual(priceStreaks([100, 80, 60, 70, 60, 75, 85]), [1, 1, 1, 2, 1, 4, 6]);
assert.deepEqual(priceStreaks([5, 5, 5]), [1, 2, 3]);
assert.deepEqual(priceStreaks([]), []);
assert.deepEqual(priceStreaks([9, 8, 7]), [1, 1, 1]); // additional test
console.log('Solution 14: all tests passed');
```

**Approach:** The streak stops at the nearest earlier price that is strictly bigger, the "blocker". After popping every price less than or equal to today's, the top is the blocker (or none, meaning index `-1`). The streak is `day - blocker`, which also equals `day + 1` when there is no blocker.

**Dry run:** `[100, 80, 60, 70, 60, 75, 85]`.

| day | price | blocker | streak | stack after |
|---|---|---|---|---|
| 0 | 100 | none (-1) | 1 | [0] |
| 2 | 60 | 1 | 1 | [0, 1, 2] |
| 3 | 70 | 1 (pops 2) | 2 | [0, 1, 3] |
| 5 | 75 | 1 (pops 4, 3) | 4 | [0, 1, 5] |
| 6 | 85 | 0 (pops 5, 1) | 6 | [0, 6] |

(Days 1 and 4 give streak 1 and have no pops.)

**Time complexity:** O(n) for `n` days.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Equal prices extend the streak (`<=`). A falling list gives all ones.

**Additional test:** `priceStreaks([9, 8, 7])` is `[1, 1, 1]` (also asserted above).

### Solution 15: Next Bigger on a Ring

```js
const assert = require('node:assert/strict');

function nextBiggerRing(values) {
  const size = values.length;
  const answer = new Array(size).fill(-1);
  const stack = [];
  for (let step = 0; step < 2 * size; step += 1) {
    const position = step % size;
    while (stack.length > 0 && values[position] > values[stack[stack.length - 1]]) {
      answer[stack.pop()] = values[position];
    }
    if (step < size) {
      stack.push(position); // only the first lap adds waiting items
    }
  }
  return answer;
}

assert.deepEqual(nextBiggerRing([4, 1, 3]), [-1, 3, 4]);
assert.deepEqual(nextBiggerRing([1, 2, 1]), [2, -1, 2]);
assert.deepEqual(nextBiggerRing([]), []);
assert.deepEqual(nextBiggerRing([5, 5]), [-1, -1]); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** Walking the indexes twice lets every item "see" everything on the ring. Lap two only answers the items still waiting, so we push only when `step < size`. An item still unanswered after the second lap has no bigger value anywhere.

**Dry run:** `[1, 2, 1]`.

| step | position | pops (item gets answer) | stack after |
|---|---|---|---|
| 0 | 0 | none | [0] |
| 1 | 1 | 0 gets 2 | [1] |
| 2 | 2 | none | [1, 2] |
| 3 | 0 (value 1) | none | [1, 2] |
| 4 | 1 (value 2) | 2 gets 2 | [1] |
| 5 | 2 (value 1) | none | [1] |

**Time complexity:** O(n) for `n` items (at most `2n` steps and `n` pushes).

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty array (the loop runs 0 times, so the `% 0` never happens); the maximum has no answer; equal values do not answer each other.

**Additional test:** `nextBiggerRing([5, 5])` is `[-1, -1]` (also asserted above).

### Solution 16: Nearest Smaller on Both Sides

```js
const assert = require('node:assert/strict');

function nearestSmallerBoth(values) {
  const pairs = values.map(() => [-1, -1]);
  const stack = []; // indexes with rising values
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[index] < values[stack[stack.length - 1]]) {
      pairs[stack.pop()][1] = index; // the arriving item is the right neighbour
    }
    if (stack.length > 0) {
      pairs[index][0] = stack[stack.length - 1]; // the top is the left neighbour
    }
    stack.push(index);
  }
  return pairs;
}

assert.deepEqual(nearestSmallerBoth([4, 2, 7, 3, 5]), [[-1, 1], [-1, -1], [1, 3], [1, -1], [3, -1]]);
assert.deepEqual(nearestSmallerBoth([9]), [[-1, -1]]);
assert.deepEqual(nearestSmallerBoth([]), []);
assert.deepEqual(nearestSmallerBoth([1, 2, 3]), [[-1, -1], [0, -1], [1, -1]]); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** With different values, a rising stack answers both questions. The arriving item pops every bigger top: for those, it is the next smaller item (right side). Once the pops stop, the top is smaller than the arriving item and is the nearest one to its left.

**Dry run:** `[4, 2, 7, 3, 5]`; `pairs` shown after each step.

| index | value | pops (pair right set) | left of new item | stack after |
|---|---|---|---|---|
| 0 | 4 | none | none | [0] |
| 1 | 2 | 0 gets right 1 | none | [1] |
| 2 | 7 | none | 1 | [1, 2] |
| 3 | 3 | 2 gets right 3 | 1 | [1, 3] |
| 4 | 5 | none | 3 | [1, 3, 4] |

**Time complexity:** O(n) for `n` items.

**Space complexity:** O(n) auxiliary for the stack; the pairs are output.

**Edge cases:** One item and the empty array; a rising list has no right neighbours.

**Additional test:** `nearestSmallerBoth([1, 2, 3])` is `[[-1, -1], [0, -1], [1, -1]]` (also asserted above).

### Solution 17: Deepest the Stack Gets

```js
const assert = require('node:assert/strict');

function maxStackDepth(values) {
  const stack = [];
  let deepest = 0;
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[index] > values[stack[stack.length - 1]]) {
      stack.pop();
    }
    stack.push(index);
    deepest = Math.max(deepest, stack.length);
  }
  return deepest;
}

assert.equal(maxStackDepth([5, 4, 3, 2]), 4);
assert.equal(maxStackDepth([1, 2, 3, 4]), 1);
assert.equal(maxStackDepth([]), 0);
assert.equal(maxStackDepth([4, 2, 7, 3, 5]), 2); // additional test
console.log('Solution 17: all tests passed');
```

**Approach:** The stack is largest right after a push, so we compare its length with the record after each push. A falling list is the worst case: nothing is popped and the depth is `n`.

**Dry run:** `[4, 2, 7, 3, 5]`.

| index | value | stack after push | deepest |
|---|---|---|---|
| 0 | 4 | [0] | 1 |
| 1 | 2 | [0, 1] | 2 |
| 2 | 7 | [2] | 2 |
| 3 | 3 | [2, 3] | 2 |
| 4 | 5 | [2, 4] | 2 |

**Time complexity:** O(n) for `n` items.

**Space complexity:** O(n) auxiliary in the worst case; that is exactly what this function measures.

**Edge cases:** Empty array returns 0; equal values are not popped, so `[3, 3, 3]` has depth 3.

**Additional test:** `maxStackDepth([4, 2, 7, 3, 5])` is 2 (also asserted above).

### Solution 18: Items Still Waiting at the End

```js
const assert = require('node:assert/strict');

function stillWaiting(values) {
  const stack = [];
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[index] > values[stack[stack.length - 1]]) {
      stack.pop(); // answered, so no longer waiting
    }
    stack.push(index);
  }
  return stack;
}

assert.deepEqual(stillWaiting([4, 2, 7, 3, 5]), [2, 4]);
assert.deepEqual(stillWaiting([3, 3, 3]), [0, 1, 2]);
assert.deepEqual(stillWaiting([]), []);
assert.deepEqual(stillWaiting([1, 2, 3]), [2]); // additional test
console.log('Solution 18: all tests passed');
```

**Approach:** An item leaves the stack only when a strictly bigger value arrives. Whatever remains at the end never found one. The stack is already in increasing index order because indexes are pushed in order.

**Dry run:** `[4, 2, 7, 3, 5]`.

| index | value | pops | stack after |
|---|---|---|---|
| 0 | 4 | none | [0] |
| 1 | 2 | none | [0, 1] |
| 2 | 7 | 1, 0 | [2] |
| 3 | 3 | none | [2, 3] |
| 4 | 5 | 3 | [2, 4] |

**Time complexity:** O(n) for `n` items.

**Space complexity:** O(n) auxiliary; the stack is also the output.

**Edge cases:** Empty array; all-equal array leaves everything waiting; the last item always remains.

**Additional test:** `stillWaiting([1, 2, 3])` is `[2]` (also asserted above).

### Solution 19: Look Up the Next Bigger

```js
const assert = require('node:assert/strict');

function nextBiggerLookup(queries, source) {
  const answers = new Map();
  const stack = []; // indexes into source
  for (let index = 0; index < source.length; index += 1) {
    while (stack.length > 0 && source[index] > source[stack[stack.length - 1]]) {
      answers.set(source[stack.pop()], source[index]);
    }
    stack.push(index);
  }
  while (stack.length > 0) {
    answers.set(source[stack.pop()], -1);
  }
  const result = [];
  for (let position = 0; position < queries.length; position += 1) {
    result.push(answers.get(queries[position]));
  }
  return result;
}

assert.deepEqual(nextBiggerLookup([4, 1, 2], [1, 3, 4, 2]), [-1, 3, -1]);
assert.deepEqual(nextBiggerLookup([2, 4], [1, 2, 3, 4]), [3, -1]);
assert.deepEqual(nextBiggerLookup([], [5, 6]), []);
assert.deepEqual(nextBiggerLookup([7], [7]), [-1]); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** Source values are different, so a value can be a `Map` key. One stack pass records each answered value's answer; values left on the stack get `-1`. Each query is then one lookup, so queries cost O(1) each.

**Dry run:** `source = [1, 3, 4, 2]`.

| index | value | pops (map entry) | stack after |
|---|---|---|---|
| 0 | 1 | none | [0] |
| 1 | 3 | 1 -> 3 | [1] |
| 2 | 4 | 3 -> 4 | [2] |
| 3 | 2 | none | [2, 3] |
| end | | 2 -> -1, 4 -> -1 | [] |

**Time complexity:** O(n + q), where `n` is the length of `source` and `q` the number of queries.

**Space complexity:** O(n) auxiliary for the stack and the `Map`.

**Edge cases:** No queries; a source with one item.

**Additional test:** `nextBiggerLookup([7], [7])` is `[-1]` (also asserted above).

### Solution 20: Brute Force Against Stack Steps

```js
const assert = require('node:assert/strict');

function countSteps(values) {
  let bruteSteps = 0;
  for (let index = 0; index < values.length; index += 1) {
    for (let ahead = index + 1; ahead < values.length; ahead += 1) {
      bruteSteps += 1; // one item examined
      if (values[ahead] > values[index]) {
        break;
      }
    }
  }
  let stackSteps = 0;
  const stack = [];
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[index] > values[stack[stack.length - 1]]) {
      stack.pop();
      stackSteps += 1;
    }
    stack.push(index);
    stackSteps += 1;
  }
  return [bruteSteps, stackSteps];
}

assert.deepEqual(countSteps([5, 4, 3, 2, 1]), [10, 5]);
assert.deepEqual(countSteps([1, 2, 3]), [2, 5]);
assert.deepEqual(countSteps([]), [0, 0]);
assert.deepEqual(countSteps([4, 2, 7, 3, 5]), [6, 8]); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** Two counters, one per method. The brute force adds 1 for each examined item and stops at the first bigger one. The stack adds 1 per push and 1 per pop. Brute force grows like `n²` on falling lists; the stack never exceeds `2n`.

**Dry run:** `[5, 4, 3, 2, 1]`.

| method | work | steps |
|---|---|---|
| brute, index 0 | examines 4, 3, 2, 1 | 4 |
| brute, indexes 1 to 4 | examines 3, 2, 1, 0 items | 6 |
| stack | 5 pushes, 0 pops | 5 |
| result | | [10, 5] |

**Time complexity:** O(n²) because the brute-force counter runs the brute-force scan; the stack part alone is O(n). Here `n` is the number of items.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty array gives `[0, 0]`. On very small inputs the stack's constant factor can be larger, as `[1, 2, 3]` shows.

**Additional test:** `countSteps([4, 2, 7, 3, 5])` is `[6, 8]` (also asserted above): the brute force examines 2 + 1 + 2 + 1 + 0 items and the stack does 5 pushes and 3 pops.

### Solution 21: Days Until a Price Drop

```js
const assert = require('node:assert/strict');

function daysUntilDrop(prices) {
  const wait = new Array(prices.length).fill(0);
  const stack = []; // days whose price has not dropped yet; prices never fall along it
  for (let day = 0; day < prices.length; day += 1) {
    while (stack.length > 0 && prices[day] < prices[stack[stack.length - 1]]) {
      const waitingDay = stack.pop();
      wait[waitingDay] = day - waitingDay;
    }
    stack.push(day);
  }
  return wait;
}

assert.deepEqual(daysUntilDrop([5, 3, 4, 2, 6]), [1, 2, 1, 0, 0]);
assert.deepEqual(daysUntilDrop([1, 2, 3]), [0, 0, 0]);
assert.deepEqual(daysUntilDrop([]), []);
assert.deepEqual(daysUntilDrop([4, 4, 3]), [2, 1, 0]); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** The next-smaller loop with distances stored on each pop. A day stays on the stack while no lower price has arrived, so its prices never fall from bottom to top.

**Dry run:** `[5, 3, 4, 2, 6]`.

| day | price | pops (day: wait) | stack after |
|---|---|---|---|
| 0 | 5 | none | [0] |
| 1 | 3 | 0: 1 | [1] |
| 2 | 4 | none | [1, 2] |
| 3 | 2 | 2: 1, 1: 2 | [3] |
| 4 | 6 | none | [3, 4] |

**Time complexity:** O(n) for `n` days.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty list; equal prices are not a drop.

**Additional test:** `daysUntilDrop([4, 4, 3])` is `[2, 1, 0]` (also asserted above).

### Solution 22: Widths Where Each Item Is the Smallest

```js
const assert = require('node:assert/strict');

function minimumWidths(values) {
  const size = values.length;
  const left = new Array(size).fill(-1); // previous strictly smaller index
  const right = new Array(size).fill(size); // next strictly smaller index
  const leftStack = [];
  for (let index = 0; index < size; index += 1) {
    while (leftStack.length > 0 && values[leftStack[leftStack.length - 1]] >= values[index]) {
      leftStack.pop();
    }
    if (leftStack.length > 0) {
      left[index] = leftStack[leftStack.length - 1];
    }
    leftStack.push(index);
  }
  const rightStack = [];
  for (let index = size - 1; index >= 0; index -= 1) {
    while (rightStack.length > 0 && values[rightStack[rightStack.length - 1]] >= values[index]) {
      rightStack.pop();
    }
    if (rightStack.length > 0) {
      right[index] = rightStack[rightStack.length - 1];
    }
    rightStack.push(index);
  }
  return values.map((value, index) => right[index] - left[index] - 1);
}

assert.deepEqual(minimumWidths([3, 1, 2, 4]), [1, 4, 2, 1]);
assert.deepEqual(minimumWidths([2, 2]), [2, 2]);
assert.deepEqual(minimumWidths([]), []);
assert.deepEqual(minimumWidths([5, 4, 3]), [1, 2, 3]); // additional test
console.log('Solution 22: all tests passed');
```

**Approach:** The stretch around an item ends at the nearest strictly smaller item on each side (or at the array's end). One pass from the left finds the left boundaries, one pass from the right finds the right boundaries. The width counts the items strictly between the two boundaries: `right - left - 1`.

**Dry run:** `[3, 1, 2, 4]`.

| index | value | left | right | width |
|---|---|---|---|---|
| 0 | 3 | -1 | 1 | 1 |
| 1 | 1 | -1 | 4 | 4 |
| 2 | 2 | 1 | 4 | 2 |
| 3 | 4 | 2 | 4 | 1 |

(Boundary `4` means "past the end".)

**Time complexity:** O(n) for `n` items: two stack passes.

**Space complexity:** O(n) auxiliary for the two boundary arrays and the stacks.

**Edge cases:** Equal values pop each other, so both sides see them as part of the stretch. Empty input gives `[]`.

**Additional test:** `minimumWidths([5, 4, 3])` is `[1, 2, 3]` (also asserted above).

### Solution 23: Wrap-Around Waiting Days

```js
const assert = require('node:assert/strict');

function daysOnRing(temps) {
  const size = temps.length;
  const wait = new Array(size).fill(0);
  const stack = [];
  for (let step = 0; step < 2 * size; step += 1) {
    const position = step % size;
    while (stack.length > 0 && temps[position] > temps[stack[stack.length - 1]]) {
      const waitingDay = stack.pop();
      wait[waitingDay] = step - waitingDay; // step may be past the end: that is the wrap
    }
    if (step < size) {
      stack.push(position);
    }
  }
  return wait;
}

assert.deepEqual(daysOnRing([30, 20, 25]), [0, 1, 1]);
assert.deepEqual(daysOnRing([1, 2, 1]), [1, 0, 2]);
assert.deepEqual(daysOnRing([]), []);
assert.deepEqual(daysOnRing([7, 7, 7]), [0, 0, 0]); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** The ring walk of Problem 15, but the answer is the distance `step - waitingDay`. During the second lap `step` is at least `n`, and the difference is the number of days forward across the wrap.

**Dry run:** `[30, 20, 25]`.

| step | position | pops (day: wait) | stack after |
|---|---|---|---|
| 0 | 0 | none | [0] |
| 1 | 1 | none | [0, 1] |
| 2 | 2 | 1: 2 - 1 = 1 | [0, 2] |
| 3 | 0 (value 30) | 2: 3 - 2 = 1 | [0] |
| 4 and 5 | 1, 2 | none | [0] |

Day 0 (30) is never answered, so it keeps 0.

**Time complexity:** O(n) for `n` days.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty list (the loop does not run); the warmest day gets 0; equal temperatures never answer each other.

**Additional test:** `daysOnRing([7, 7, 7])` is `[0, 0, 0]` (also asserted above).

### Solution 24: Area With This Bar as the Height

```js
const assert = require('node:assert/strict');

function areaWithBar(heights, index) {
  const height = heights[index];
  let left = index;
  while (left > 0 && heights[left - 1] >= height) {
    left -= 1;
  }
  let right = index;
  while (right < heights.length - 1 && heights[right + 1] >= height) {
    right += 1;
  }
  return height * (right - left + 1);
}

assert.equal(areaWithBar([2, 1, 5, 6, 2, 3], 2), 10);
assert.equal(areaWithBar([2, 1, 5, 6, 2, 3], 1), 6);
assert.equal(areaWithBar([4], 0), 4);
assert.equal(areaWithBar([3, 3, 3], 0), 9); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** Expand the rectangle one bar at a time to the left and to the right while the neighbour is at least as tall. The stack solution finds the same two stopping points for every bar at once.

**Dry run:** `heights = [2, 1, 5, 6, 2, 3]`, `index = 2` (height 5).

| step | left | right | reason |
|---|---|---|---|
| start | 2 | 2 | the bar itself |
| look left | 2 | 2 | `heights[1] = 1 < 5`, stop |
| look right | 2 | 3 | `heights[3] = 6 >= 5` |
| look right again | 2 | 3 | `heights[4] = 2 < 5`, stop |
| area | | | `5 * (3 - 2 + 1) = 10` |

**Time complexity:** O(n) for one bar, where `n` is the number of bars (O(n²) for all bars).

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single bar; equal neighbours are included; a bar of height 0 has area 0.

**Additional test:** `areaWithBar([3, 3, 3], 0)` is 9 (also asserted above).

### Solution 25: Water Above One Bar

```js
const assert = require('node:assert/strict');

function waterAboveBar(heights, index) {
  let leftWall = heights[index];
  for (let position = 0; position < index; position += 1) {
    leftWall = Math.max(leftWall, heights[position]);
  }
  let rightWall = heights[index];
  for (let position = index + 1; position < heights.length; position += 1) {
    rightWall = Math.max(rightWall, heights[position]);
  }
  return Math.min(leftWall, rightWall) - heights[index];
}

const land = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1];
assert.equal(waterAboveBar(land, 5), 2);
assert.equal(waterAboveBar([3, 0, 3], 1), 3);
assert.equal(waterAboveBar(land, 3), 0);
assert.equal(waterAboveBar([5], 0), 0); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** Water above a bar rises to the lower wall. Each wall is the tallest bar on that side, and the bar itself is included in both searches, so the result is never negative.

**Dry run:** `land`, `index = 5` (height 0).

| step | value |
|---|---|
| leftWall (max of indexes 0 to 5) | 2 |
| rightWall (max of indexes 5 to 11) | 3 |
| `Math.min(2, 3) - 0` | 2 |

**Time complexity:** O(n) for one bar, where `n` is the number of bars.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The tallest bar has 0 water above it; the first and last bars always have 0; one bar.

**Additional test:** `waterAboveBar([5], 0)` is 0 (also asserted above).

### Solution 26: Brute Force Window Maximums

```js
const assert = require('node:assert/strict');

function windowMaxSlow(values, k) {
  const result = [];
  for (let start = 0; start <= values.length - k; start += 1) {
    let biggest = values[start];
    for (let offset = 1; offset < k; offset += 1) {
      if (values[start + offset] > biggest) {
        biggest = values[start + offset];
      }
    }
    result.push(biggest);
  }
  return result;
}

assert.deepEqual(windowMaxSlow([1, 3, 2, 5, 4], 2), [3, 3, 5, 5]);
assert.deepEqual(windowMaxSlow([1, 3, 2, 5, 4], 5), [5]);
assert.deepEqual(windowMaxSlow([7], 1), [7]);
assert.deepEqual(windowMaxSlow([4, 3, 2], 1), [4, 3, 2]); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** There are `n - k + 1` windows. For each start, the inner loop reads all `k` items and keeps the biggest. Nothing from the previous window is reused.

**Dry run:** `[1, 3, 2, 5, 4]`, `k = 2`.

| start | items | biggest |
|---|---|---|
| 0 | 1, 3 | 3 |
| 1 | 3, 2 | 3 |
| 2 | 2, 5 | 5 |
| 3 | 5, 4 | 5 |

**Time complexity:** O((n - k + 1) * k), which is O(n * k) in general, where `n` is the number of items.

**Space complexity:** O(1) auxiliary; the result is output.

**Edge cases:** `k = 1` returns the array; `k = n` gives one value.

**Additional test:** `windowMaxSlow([4, 3, 2], 1)` is `[4, 3, 2]` (also asserted above).

### Solution 27: Trace the Deque

```js
const assert = require('node:assert/strict');

function dequeTrace(values, k) {
  const trace = [];
  const deque = [];
  let head = 0;
  for (let right = 0; right < values.length; right += 1) {
    while (deque.length > head && values[deque[deque.length - 1]] <= values[right]) {
      deque.pop();
    }
    deque.push(right);
    if (deque[head] <= right - k) {
      head += 1;
    }
    trace.push(deque.slice(head));
  }
  return trace;
}

assert.deepEqual(dequeTrace([5, 4, 2, 1, 3, 0], 3), [[0], [0, 1], [0, 1, 2], [1, 2, 3], [4], [4, 5]]);
assert.deepEqual(dequeTrace([1, 2, 3], 2), [[0], [1], [2]]);
assert.deepEqual(dequeTrace([], 2), []);
assert.deepEqual(dequeTrace([9, 1], 1), [[0], [1]]); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** The deque is an array whose live part starts at `head`. The back loop removes items no bigger than the newcomer; the front check moves `head` past an expired index. `slice(head)` copies the live part for the trace.

**Dry run:** `[5, 4, 2, 1, 3, 0]`, `k = 3`.

| right | back pops | front expires | live deque |
|---|---|---|---|
| 2 | none | no | [0, 1, 2] |
| 3 | none | index 0 | [1, 2, 3] |
| 4 | 3, 2 | index 1 | [4] |
| 5 | none | no | [4, 5] |

**Time complexity:** O(n) for the deque work, where `n` is the number of items (the copies in the trace add O(n * k) for the output).

**Space complexity:** O(n) for the deque array in the worst case; the trace is output.

**Edge cases:** Empty input; with `k = 1` every step leaves only the newcomer.

**Additional test:** `dequeTrace([9, 1], 1)` is `[[0], [1]]` (also asserted above).

### Solution 28: Live Price Streak

```js
const assert = require('node:assert/strict');

class PriceStreak {
  constructor() {
    this.stack = []; // entries { price, streak }; prices strictly fall from bottom to top
  }

  next(price) {
    let streak = 1;
    while (this.stack.length > 0 && this.stack[this.stack.length - 1].price <= price) {
      streak += this.stack.pop().streak;
    }
    this.stack.push({ price, streak });
    return streak;
  }
}

const tracker = new PriceStreak();
const streaks = [100, 80, 60, 70, 60, 75, 85].map((price) => tracker.next(price));
assert.deepEqual(streaks, [1, 1, 1, 2, 1, 4, 6]);
const equal = new PriceStreak();
assert.deepEqual([equal.next(5), equal.next(5)], [1, 2]);
const single = new PriceStreak();
assert.equal(single.next(42), 1);
const falling = new PriceStreak();
assert.deepEqual([9, 8, 7].map((price) => falling.next(price)), [1, 1, 1]); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** Each stack entry stands for a block of days and remembers how many. When a new price absorbs an entry, it also absorbs that entry's whole block, so no day is visited twice. The remaining top is the first strictly bigger price.

**Dry run:** the sequence `100, 80, 60, 70, 60, 75, 85`.

| price | entries absorbed | streak | stack after (price:streak) |
|---|---|---|---|
| 100 | none | 1 | 100:1 |
| 60 | none | 1 | 100:1, 80:1, 60:1 |
| 70 | 60:1 | 2 | 100:1, 80:1, 70:2 |
| 60 | none | 1 | 100:1, 80:1, 70:2, 60:1 |
| 75 | 60:1, 70:2 | 4 | 100:1, 80:1, 75:4 |
| 85 | 75:4, 80:1 | 6 | 100:1, 85:6 |

(80 and the first 60 sit between; each had streak 1 with nothing absorbed.)

**Time complexity:** Amortised O(1) per call, O(n) for `n` calls: each entry is pushed once and popped once.

**Space complexity:** O(n) in the worst case (a falling price list keeps every entry).

**Edge cases:** First call returns 1; equal prices extend the streak.

**Additional test:** Prices `9, 8, 7` give `[1, 1, 1]` (also asserted above).

### Solution 29: Shop Discounts From the Next Cheaper Item

```js
const assert = require('node:assert/strict');

function finalPrices(prices) {
  const paid = prices.slice(); // the input stays unchanged
  const stack = []; // indexes still waiting for a cheaper-or-equal price
  for (let index = 0; index < prices.length; index += 1) {
    while (stack.length > 0 && prices[stack[stack.length - 1]] >= prices[index]) {
      paid[stack.pop()] -= prices[index];
    }
    stack.push(index);
  }
  return paid;
}

const original = [8, 4, 6, 2, 3];
assert.deepEqual(finalPrices(original), [4, 2, 4, 2, 3]);
assert.deepEqual(original, [8, 4, 6, 2, 3]);
assert.deepEqual(finalPrices([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5]);
assert.deepEqual(finalPrices([]), []);
assert.deepEqual(finalPrices([5, 5]), [0, 5]); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** The next price that is cheaper than or equal to `prices[top]` is any arriving price `p` with `prices[top] >= p`, so we pop on `>=`. The discount is that price. We subtract it from a copy of the prices.

**Dry run:** `[8, 4, 6, 2, 3]`.

| index | price | pops (item pays) | stack after |
|---|---|---|---|
| 0 | 8 | none | [0] |
| 1 | 4 | 0 pays 8 - 4 = 4 | [1] |
| 2 | 6 | none | [1, 2] |
| 3 | 2 | 2 pays 4, 1 pays 2 | [3] |
| 4 | 3 | none | [3, 4] |

**Time complexity:** O(n) for `n` items.

**Space complexity:** O(n) auxiliary for the stack and the copy; the copy is the output.

**Edge cases:** Equal prices give a full discount to the earlier one; items with no cheaper item pay in full.

**Additional test:** `finalPrices([5, 5])` is `[0, 5]` (also asserted above).

### Solution 30: Next Top Scorer

```js
const assert = require('node:assert/strict');

function nextTopScorer(players) {
  const answer = new Array(players.length).fill('nobody');
  const stack = [];
  for (let index = 0; index < players.length; index += 1) {
    while (stack.length > 0 && players[index].score > players[stack[stack.length - 1]].score) {
      answer[stack.pop()] = players[index].name;
    }
    stack.push(index);
  }
  return answer;
}

const line = [
  { name: 'Ana', score: 5 },
  { name: 'Ben', score: 3 },
  { name: 'Cy', score: 8 },
  { name: 'Di', score: 6 },
];
assert.deepEqual(nextTopScorer(line), ['Cy', 'Cy', 'nobody', 'nobody']);
assert.deepEqual(nextTopScorer([{ name: 'Zed', score: 1 }]), ['nobody']);
assert.deepEqual(nextTopScorer([]), []);
assert.deepEqual(nextTopScorer([{ name: 'A', score: 2 }, { name: 'B', score: 2 }]), ['nobody', 'nobody']); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** The next-greater loop reads a property instead of the item itself. The default answer is the text `'nobody'`, and a pop writes the arriving player's name.

**Dry run:** the four players above.

| index | player | pops (who gets whose name) | stack after |
|---|---|---|---|
| 0 | Ana 5 | none | [0] |
| 1 | Ben 3 | none | [0, 1] |
| 2 | Cy 8 | Ben gets Cy, Ana gets Cy | [2] |
| 3 | Di 6 | none | [2, 3] |

**Time complexity:** O(n) for `n` players.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty line; equal scores do not count as higher.

**Additional test:** Two players with equal scores both get `'nobody'` (also asserted above).

### Solution 31: Largest Rectangle in a Skyline

```js
const assert = require('node:assert/strict');

function largestSkylineArea(heights) {
  const stack = []; // indexes of bars whose heights never fall along the stack
  let best = 0;
  for (let index = 0; index <= heights.length; index += 1) {
    const current = index === heights.length ? 0 : heights[index]; // sentinel flushes the stack
    while (stack.length > 0 && current < heights[stack[stack.length - 1]]) {
      const height = heights[stack.pop()];
      const leftEdge = stack.length === 0 ? -1 : stack[stack.length - 1];
      best = Math.max(best, height * (index - leftEdge - 1));
    }
    stack.push(index);
  }
  return best;
}

assert.equal(largestSkylineArea([2, 1, 5, 6, 2, 3]), 10);
assert.equal(largestSkylineArea([6, 2, 5, 4, 5, 1, 6]), 12);
assert.equal(largestSkylineArea([]), 0);
assert.equal(largestSkylineArea([2, 1, 2]), 3); // additional test
console.log('Solution 31: all tests passed');
```

**Approach:** A bar's best rectangle stops at the nearest shorter bar on each side. When a shorter bar arrives it is the right stop for every taller bar it pops; the bar exposed beneath is the left stop. The width is the count of bars strictly between. The extra step with height 0 pops everything that is left.

**Dry run:** `[2, 1, 2]` (the last step is the sentinel).

| index | current | pops: height x width | best | stack after |
|---|---|---|---|---|
| 0 | 2 | none | 0 | [0] |
| 1 | 1 | bar 0: 2 x 1 | 2 | [1] |
| 2 | 2 | none | 2 | [1, 2] |
| 3 | 0 | bar 2: 2 x 1; bar 1: 1 x 3 | 3 | [3] |

**Time complexity:** O(n) for `n` bars.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty array gives 0; equal heights are fine because equal bars stay on the stack and the earlier one reaches further left when popped later; a zero-height bar splits the row.

**Additional test:** `largestSkylineArea([2, 1, 2])` is 3 (also asserted above): the whole row at height 1.

### Solution 32: Sum of Smallest in Every Stretch

```js
const assert = require('node:assert/strict');

function sumOfSmallest(values) {
  const stack = []; // indexes with strictly rising values
  let total = 0;
  for (let index = 0; index <= values.length; index += 1) {
    const current = index === values.length ? -Infinity : values[index];
    while (stack.length > 0 && current <= values[stack[stack.length - 1]]) {
      const middle = stack.pop();
      const leftEdge = stack.length === 0 ? -1 : stack[stack.length - 1];
      total += values[middle] * (middle - leftEdge) * (index - middle);
    }
    stack.push(index);
  }
  return total;
}

assert.equal(sumOfSmallest([3, 1, 2, 4]), 17);
assert.equal(sumOfSmallest([2, 2]), 6);
assert.equal(sumOfSmallest([]), 0);
assert.equal(sumOfSmallest([5]), 5); // additional test
console.log('Solution 32: all tests passed');
```

**Approach:** An item is the smallest of `left * right` stretches, where `left` counts the starts available (back to the previous strictly smaller item) and `right` counts the ends available (up to the next smaller-or-equal item). Popping on `<=` makes the arriving item the "next smaller or equal" for the popped one, and the item beneath is strictly smaller, so equal values never claim the same stretch twice.

**Dry run:** `[3, 1, 2, 4]`.

| index | pops: value x left x right | total after | stack after |
|---|---|---|---|
| 0 (3) | none | 0 | [0] |
| 1 (1) | item 0: 3 x 1 x 1 = 3 | 3 | [1] |
| 2 (2) | none | 3 | [1, 2] |
| 3 (4) | none | 3 | [1, 2, 3] |
| 4 (sentinel) | item 3: 4 x 1 x 1 = 4; item 2: 2 x 1 x 2 = 4; item 1: 1 x 2 x 3 = 6 | 17 | [4] |

**Time complexity:** O(n) for `n` items.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty array gives 0; equal values (`[2, 2]` gives 6, not 8 or 4); a single item gives itself.

**Additional test:** `sumOfSmallest([5])` is 5 (also asserted above).

### Solution 33: Strongest Reading in Each Window

```js
const assert = require('node:assert/strict');

function strongestPerWindow(values, k) {
  const result = [];
  const deque = []; // indexes; values fall from front to back
  let head = 0;
  for (let right = 0; right < values.length; right += 1) {
    while (deque.length > head && values[deque[deque.length - 1]] <= values[right]) {
      deque.pop();
    }
    deque.push(right);
    if (deque[head] <= right - k) {
      head += 1;
    }
    if (right >= k - 1) {
      result.push(values[deque[head]]);
    }
  }
  return result;
}

assert.deepEqual(strongestPerWindow([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7]);
assert.deepEqual(strongestPerWindow([4, 1, 2, 0], 2), [4, 2, 2]);
assert.deepEqual(strongestPerWindow([5], 1), [5]);
assert.deepEqual(strongestPerWindow([2, 2, 2], 2), [2, 2]); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** The deque keeps the indexes that could still be a window maximum. A newcomer removes smaller or equal items from the back because it is at least as big and will stay longer. The front is the biggest live item, and it is removed by index when it falls out of the window. A `head` number avoids `shift()`.

**Dry run:** `[4, 1, 2, 0]`, `k = 2`.

| right | value | back pops | front expires | live deque | output |
|---|---|---|---|---|---|
| 0 | 4 | none | no | [0] | none yet |
| 1 | 1 | none | no | [0, 1] | 4 |
| 2 | 2 | 1 | index 0 | [2] | 2 |
| 3 | 0 | none | no | [2, 3] | 2 |

**Time complexity:** O(n) for `n` values: each index is pushed once and removed once.

**Space complexity:** O(n) for the deque array as written (the live part never exceeds `k`).

**Edge cases:** `k = 1` returns the input; `k = n` returns one value; equal values replace each other, which is safe because the newer one expires later.

**Additional test:** `strongestPerWindow([2, 2, 2], 2)` is `[2, 2]` (also asserted above).

### Solution 34: Basins Filled Layer by Layer

```js
const assert = require('node:assert/strict');

function basinWater(heights) {
  const stack = []; // indexes of bars whose heights never rise along the stack
  let total = 0;
  for (let index = 0; index < heights.length; index += 1) {
    while (stack.length > 0 && heights[index] > heights[stack[stack.length - 1]]) {
      const floor = heights[stack.pop()];
      if (stack.length === 0) {
        break; // no left wall, nothing is held
      }
      const leftWall = stack[stack.length - 1];
      const depth = Math.min(heights[leftWall], heights[index]) - floor;
      total += depth * (index - leftWall - 1);
    }
    stack.push(index);
  }
  return total;
}

assert.equal(basinWater([3, 0, 2, 0, 4]), 7);
assert.equal(basinWater([1, 2, 3]), 0);
assert.equal(basinWater([]), 0);
assert.equal(basinWater([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6); // additional test
console.log('Solution 34: all tests passed');
```

**Approach:** Popped bars are floors. When a taller bar arrives, the bar beneath the floor is the left wall and the arriving bar is the right wall. The layer between them has depth `min(walls) - floor` and width `index - leftWall - 1`. If the stack is empty after popping the floor, there is no left wall and no water.

**Dry run:** `[2, 0, 3, 1, 2]`.

| index | height | layers filled | total | stack after |
|---|---|---|---|---|
| 0 | 2 | none | 0 | [0] |
| 1 | 0 | none | 0 | [0, 1] |
| 2 | 3 | floor 0, walls 2 and 3: 2 x 1 = 2; floor 2 has no left wall | 2 | [2] |
| 3 | 1 | none | 2 | [2, 3] |
| 4 | 2 | floor 1, walls 3 and 2: 1 x 1 = 1 | 3 | [2, 4] |

**Time complexity:** O(n) for `n` bars.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty array and rising or falling staircases give 0; equal-height bars are not popped, so a flat floor is filled in one layer when the right wall arrives.

**Additional test:** The classic 12-bar landscape gives 6 (also asserted above).

### Solution 35: Keep the Biggest After Removing k

```js
const assert = require('node:assert/strict');

function biggestAfterRemoving(digits, k) {
  const kept = [];
  let removalsLeft = k;
  for (let index = 0; index < digits.length; index += 1) {
    const digit = digits[index];
    while (removalsLeft > 0 && kept.length > 0 && kept[kept.length - 1] < digit) {
      kept.pop();
      removalsLeft -= 1;
    }
    kept.push(digit);
  }
  while (removalsLeft > 0) {
    kept.pop(); // the stack never rises, so the end holds the smallest digits
    removalsLeft -= 1;
  }
  return kept.join('');
}

assert.equal(biggestAfterRemoving('1924', 2), '94');
assert.equal(biggestAfterRemoving('4321', 2), '43');
assert.equal(biggestAfterRemoving('1192', 1), '192');
assert.equal(biggestAfterRemoving('7', 0), '7'); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** The mirror of the lesson's greedy stack. A smaller digit standing in front of a bigger one is worth deleting, because an earlier position counts more. So pop while the last kept digit is smaller than the new one, spending the budget. Leftover deletions come off the end.

**Dry run:** `'1924'`, `k = 2`.

| digit | pops | removalsLeft | kept after |
|---|---|---|---|
| 1 | none | 2 | 1 |
| 9 | 1 | 1 | 9 |
| 2 | none (2 is not bigger than 9) | 1 | 9 2 |
| 4 | 2 | 0 | 9 4 |

**Time complexity:** O(n) for `n` digits.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** `k = 0` returns the input; a falling number loses digits from the end; equal digits are not popped.

**Additional test:** `biggestAfterRemoving('7', 0)` is `'7'` (also asserted above).

### Solution 36: Smallest Pick of k Numbers

```js
const assert = require('node:assert/strict');

function smallestPickOfK(values, k) {
  const picked = [];
  for (let index = 0; index < values.length; index += 1) {
    const itemsAfter = values.length - index; // this item and everything after it
    while (
      picked.length > 0 &&
      picked[picked.length - 1] > values[index] &&
      picked.length - 1 + itemsAfter >= k
    ) {
      picked.pop();
    }
    if (picked.length < k) {
      picked.push(values[index]);
    }
  }
  return picked;
}

assert.deepEqual(smallestPickOfK([3, 5, 2, 6], 2), [2, 6]);
assert.deepEqual(smallestPickOfK([2, 4, 3, 3, 5, 4, 9, 6], 4), [2, 3, 3, 4]);
assert.deepEqual(smallestPickOfK([1, 2, 3], 3), [1, 2, 3]);
assert.deepEqual(smallestPickOfK([9, 1], 1), [1]); // additional test
console.log('Solution 36: all tests passed');
```

**Approach:** A smaller item should replace a bigger one in front of it, but only if enough items remain to still fill `k` places. After popping the top, the stack holds `picked.length - 1` items and `itemsAfter` items are still available (including the current one), so we pop only when `picked.length - 1 + itemsAfter >= k`. The stack never grows past `k`.

**Dry run:** `[3, 5, 2, 6]`, `k = 2`.

| index | value | pops | picked after |
|---|---|---|---|
| 0 | 3 | none | [3] |
| 1 | 5 | none (3 is not bigger) | [3, 5] |
| 2 | 2 | 5 (1 + 2 >= 2), then 3 (0 + 2 >= 2) | [2] |
| 3 | 6 | none | [2, 6] |

**Time complexity:** O(n) for `n` items.

**Space complexity:** O(k) auxiliary for the stack.

**Edge cases:** `k = n` keeps everything; equal values are not popped.

**Additional test:** `smallestPickOfK([9, 1], 1)` is `[1]` (also asserted above).

### Solution 37: Next More Frequent Item

```js
const assert = require('node:assert/strict');

function nextMoreFrequent(values) {
  const counts = new Map();
  for (let index = 0; index < values.length; index += 1) {
    counts.set(values[index], (counts.get(values[index]) || 0) + 1);
  }
  const answer = new Array(values.length).fill(-1);
  const stack = [];
  for (let index = 0; index < values.length; index += 1) {
    while (
      stack.length > 0 &&
      counts.get(values[index]) > counts.get(values[stack[stack.length - 1]])
    ) {
      answer[stack.pop()] = values[index];
    }
    stack.push(index);
  }
  return answer;
}

assert.deepEqual(nextMoreFrequent([1, 1, 2, 3, 2, 1]), [-1, -1, 1, 2, 1, -1]);
assert.deepEqual(nextMoreFrequent([1, 2, 2]), [2, -1, -1]);
assert.deepEqual(nextMoreFrequent([]), []);
assert.deepEqual(nextMoreFrequent([4, 4]), [-1, -1]); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** First count every value with a `Map`. Then run the next-greater loop, but compare counts instead of values. The stack's counts never rise from bottom to top, so a new item only compares itself with the top.

**Dry run:** `[1, 1, 2, 3, 2, 1]`, counts 1: 3, 2: 2, 3: 1.

| index | value (count) | pops (item gets value) | stack after |
|---|---|---|---|
| 0 | 1 (3) | none | [0] |
| 1 | 1 (3) | none | [0, 1] |
| 2 | 2 (2) | none | [0, 1, 2] |
| 3 | 3 (1) | none | [0, 1, 2, 3] |
| 4 | 2 (2) | 3 gets 2 | [0, 1, 2, 4] |
| 5 | 1 (3) | 4 gets 1, 2 gets 1 | [0, 1, 5] |

**Time complexity:** O(n) for `n` items (Map operations are O(1) on average).

**Space complexity:** O(n) auxiliary for the `Map` and the stack.

**Edge cases:** Empty array; equal counts do not answer each other, so `[4, 4]` gives `[-1, -1]`.

**Additional test:** `nextMoreFrequent([4, 4])` is `[-1, -1]` (also asserted above).

### Solution 38: Hop Pointers Instead of a Stack

```js
const assert = require('node:assert/strict');

function warmerByHopping(temps) {
  const size = temps.length;
  const wait = new Array(size).fill(0);
  for (let day = size - 2; day >= 0; day -= 1) {
    let next = day + 1;
    while (next < size && temps[next] <= temps[day]) {
      if (wait[next] === 0) {
        next = size; // nothing after `next` is warmer than it, so nothing is warmer than today
      } else {
        next += wait[next]; // hop straight to the next day warmer than `next`
      }
    }
    if (next < size) {
      wait[day] = next - day;
    }
  }
  return wait;
}

assert.deepEqual(warmerByHopping([20, 21, 19, 23, 22, 25]), [1, 2, 1, 2, 1, 0]);
assert.deepEqual(warmerByHopping([60, 50, 40]), [0, 0, 0]);
assert.deepEqual(warmerByHopping([]), []);
assert.deepEqual(warmerByHopping([73, 74, 75, 71, 69, 72, 76, 73]), [1, 1, 4, 2, 1, 1, 0, 0]); // additional test
console.log('Solution 38: all tests passed');
```

**Approach:** If day `next` is not warmer than today, then every day it skips (days warmer than none of them) cannot be warmer than `next`, so it cannot be warmer than today either. `wait[next]` tells exactly where the next day warmer than `next` is, so we hop there. The chain of hops is the same set of days a stack would hold.

**Dry run:** `[20, 21, 19, 23, 22, 25]`, scanning right to left.

| day | temp | hops | wait |
|---|---|---|---|
| 4 | 22 | day 5 (25) is warmer | 1 |
| 3 | 23 | day 4 not warmer, hop by 1 to day 5 (25) | 2 |
| 2 | 19 | day 3 (23) is warmer | 1 |
| 1 | 21 | day 2 not warmer, hop by 1 to day 3 (23) | 2 |
| 0 | 20 | day 1 (21) is warmer | 1 |

**Time complexity:** O(n) amortised for `n` days: the days a hop skips are never visited again by earlier days, as with stack pops.

**Space complexity:** O(1) auxiliary besides the output array.

**Edge cases:** Empty list (the loop does not run); a falling list sets `next = size` and leaves zeros; the last day is always 0.

**Additional test:** The eight-day classic list gives `[1, 1, 4, 2, 1, 1, 0, 0]` (also asserted above).

### Solution 39: Next Bigger in a Chain

```js
const assert = require('node:assert/strict');

class ListNode {
  constructor(value, next = null) {
    this.value = value;
    this.next = next;
  }
}

function nextBiggerInChain(head) {
  const values = []; // values met so far, by index
  const answer = [];
  const stack = [];
  let node = head;
  while (node !== null) {
    const index = values.length;
    values.push(node.value);
    answer.push(-1);
    while (stack.length > 0 && node.value > values[stack[stack.length - 1]]) {
      answer[stack.pop()] = node.value;
    }
    stack.push(index);
    node = node.next;
  }
  return answer;
}

function buildChain(numbers) {
  let head = null;
  for (let index = numbers.length - 1; index >= 0; index -= 1) {
    head = new ListNode(numbers[index], head);
  }
  return head;
}

assert.deepEqual(nextBiggerInChain(buildChain([2, 1, 5])), [5, 5, -1]);
assert.deepEqual(nextBiggerInChain(buildChain([7, 7])), [-1, -1]);
assert.deepEqual(nextBiggerInChain(null), []);
assert.deepEqual(nextBiggerInChain(buildChain([1, 7, 5, 1, 9, 2, 5, 1])), [7, 9, 9, 9, -1, 5, -1, -1]); // additional test
console.log('Solution 39: all tests passed');
```

**Approach:** A list has no random access, so each node gets an index (the count of nodes seen so far) and its value is saved in an array. The next-greater loop then runs on indexes as usual while we walk with `node = node.next`.

**Dry run:** the list `2 -> 1 -> 5`.

| node | index | pops (answer set) | stack after | answer |
|---|---|---|---|---|
| 2 | 0 | none | [0] | [-1] |
| 1 | 1 | none | [0, 1] | [-1, -1] |
| 5 | 2 | 1 gets 5, 0 gets 5 | [2] | [5, 5, -1] |

**Time complexity:** O(n) for `n` nodes.

**Space complexity:** O(n) auxiliary for the values, the stack and the answer.

**Edge cases:** An empty list (`null`) returns `[]`; equal values do not answer each other.

**Additional test:** `1, 7, 5, 1, 9, 2, 5, 1` gives `[7, 9, 9, 9, -1, 5, -1, -1]` (also asserted above).

### Solution 40: People You Can See Ahead

```js
const assert = require('node:assert/strict');

function visibleAhead(heights) {
  const seen = new Array(heights.length).fill(0);
  const stack = []; // indexes of people to the right not yet hidden; heights rise toward the bottom
  for (let index = heights.length - 1; index >= 0; index -= 1) {
    let count = 0;
    while (stack.length > 0 && heights[stack[stack.length - 1]] < heights[index]) {
      stack.pop(); // shorter than me, so I see them, and they now hide behind me for earlier people
      count += 1;
    }
    if (stack.length > 0) {
      count += 1; // the first taller person is also visible
    }
    seen[index] = count;
    stack.push(index);
  }
  return seen;
}

assert.deepEqual(visibleAhead([10, 6, 8, 5, 11, 9]), [3, 1, 2, 1, 1, 0]);
assert.deepEqual(visibleAhead([1, 2, 3]), [1, 1, 0]);
assert.deepEqual(visibleAhead([]), []);
assert.deepEqual(visibleAhead([5, 4, 3, 2, 1]), [1, 1, 1, 1, 0]); // additional test
console.log('Solution 40: all tests passed');
```

**Approach:** Walking from the right, the stack holds the people a new person might still see, with heights rising toward the bottom. Everybody shorter than the new person is visible and is popped: for anyone further left they would be hidden behind the new person. The person left on top is taller and visible, but nobody beyond them is.

**Dry run:** `[10, 6, 8, 5, 11, 9]`, scanning from index 5 down to 0.

| index | height | popped (seen) | taller one left? | count | stack after (indexes) |
|---|---|---|---|---|---|
| 5 | 9 | none | no | 0 | [5] |
| 4 | 11 | 9 | no | 1 | [4] |
| 3 | 5 | none | yes (11) | 1 | [4, 3] |
| 2 | 8 | 5 | yes (11) | 2 | [4, 2] |
| 1 | 6 | none | yes (8) | 1 | [4, 2, 1] |
| 0 | 10 | 6, 8 | yes (11) | 3 | [4, 0] |

**Time complexity:** O(n) for `n` people.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Empty row; the last person sees nobody; a falling row means everyone sees only the next person.

**Additional test:** `visibleAhead([5, 4, 3, 2, 1])` is `[1, 1, 1, 1, 0]` (also asserted above).

### Solution 41: Sum of Stretch Ranges

```js
const assert = require('node:assert/strict');

function sumOfMinimums(values) {
  const stack = []; // indexes with strictly rising values
  let total = 0;
  for (let index = 0; index <= values.length; index += 1) {
    const current = index === values.length ? -Infinity : values[index];
    while (stack.length > 0 && current <= values[stack[stack.length - 1]]) {
      const middle = stack.pop();
      const leftEdge = stack.length === 0 ? -1 : stack[stack.length - 1];
      total += values[middle] * (middle - leftEdge) * (index - middle);
    }
    stack.push(index);
  }
  return total;
}

function sumOfRanges(values) {
  const negated = values.map((value) => 0 - value); // maximums of values are minimums of negated
  return 0 - sumOfMinimums(negated) - sumOfMinimums(values);
}

assert.equal(sumOfRanges([1, 2, 3]), 4);
assert.equal(sumOfRanges([1, 3, 3]), 4);
assert.equal(sumOfRanges([]), 0);
assert.equal(sumOfRanges([4, 4]), 0); // additional test
console.log('Solution 41: all tests passed');
```

**Approach:** The sum of ranges is the sum of maximums minus the sum of minimums. The contribution stack gives the sum of minimums. Negating every value turns maximums into minimums, so the same helper gives the sum of maximums (as a negative number), and we flip its sign.

**Dry run:** `[1, 2, 3]`; contributions are `value x starts x ends`.

| item | as a minimum | as a maximum |
|---|---|---|
| 1 | 1 x 1 x 3 = 3 | 1 x 1 x 1 = 1 |
| 2 | 2 x 1 x 2 = 4 | 2 x 2 x 1 = 4 |
| 3 | 3 x 1 x 1 = 3 | 3 x 3 x 1 = 9 |
| total | 10 | 14 |

The answer is `14 - 10 = 4`.

**Time complexity:** O(n) for `n` items: two stack passes.

**Space complexity:** O(n) auxiliary for the stack and the negated copy.

**Edge cases:** Empty array gives 0 (written as `0 - 0 - 0`, which avoids `-0`); equal values give a range of 0.

**Additional test:** `sumOfRanges([4, 4])` is 0 (also asserted above).

### Solution 42: Longest Calm Stretch

```js
const assert = require('node:assert/strict');

function longestCalmStretch(values, limit) {
  const maxDeque = []; // indexes; values fall from front to back
  const minDeque = []; // indexes; values rise from front to back
  let maxHead = 0;
  let minHead = 0;
  let left = 0;
  let longest = 0;
  for (let right = 0; right < values.length; right += 1) {
    while (maxDeque.length > maxHead && values[maxDeque[maxDeque.length - 1]] <= values[right]) {
      maxDeque.pop();
    }
    maxDeque.push(right);
    while (minDeque.length > minHead && values[minDeque[minDeque.length - 1]] >= values[right]) {
      minDeque.pop();
    }
    minDeque.push(right);
    while (values[maxDeque[maxHead]] - values[minDeque[minHead]] > limit) {
      left += 1;
      if (maxDeque[maxHead] < left) {
        maxHead += 1;
      }
      if (minDeque[minHead] < left) {
        minHead += 1;
      }
    }
    longest = Math.max(longest, right - left + 1);
  }
  return longest;
}

assert.equal(longestCalmStretch([8, 2, 4, 7], 4), 2);
assert.equal(longestCalmStretch([10, 1, 2, 4, 7, 2], 5), 4);
assert.equal(longestCalmStretch([4, 2, 2, 2, 4, 4, 2, 2], 0), 3);
assert.equal(longestCalmStretch([], 3), 0); // additional test
console.log('Solution 42: all tests passed');
```

**Approach:** A variable window: `right` grows, `left` moves forward while the stretch is not calm. The maximum of the window is at the front of one deque and the minimum at the front of the other. When `left` moves past a deque's front index, that front expires.

**Dry run:** `[8, 2, 4, 7]`, `limit = 4`.

| right | live max deque | live min deque | max - min | left after | longest |
|---|---|---|---|---|---|
| 0 | [0] | [0] | 0 | 0 | 1 |
| 1 | [0, 1] | [1] | 8 - 2 = 6, shrink | 1 | 1 |
| 2 | [2] | [1, 2] | 4 - 2 = 2 | 1 | 2 |
| 3 | [3] | [1, 2, 3], then front 1 expires: [2, 3] | 7 - 2 = 5, shrink; then 7 - 4 = 3 | 2 | 2 |

(In row 1 the max deque becomes `[1]` once `left` passes index 0.)

**Time complexity:** O(n) for `n` values: each index enters and leaves each deque at most once, and `left` only moves forward.

**Space complexity:** O(n) auxiliary for the two deque arrays as written.

**Edge cases:** Empty array gives 0; `limit = 0` finds the longest run of equal values; a single item always counts as length 1.

**Additional test:** An empty array with any limit returns 0 (also asserted above).

### Solution 43: Widest Climb Between Two Days

```js
const assert = require('node:assert/strict');

function widestClimb(prices) {
  const starts = []; // candidate start days; prices strictly fall along the stack
  for (let day = 0; day < prices.length; day += 1) {
    if (starts.length === 0 || prices[day] < prices[starts[starts.length - 1]]) {
      starts.push(day);
    }
  }
  let widest = 0;
  for (let end = prices.length - 1; end >= 0; end -= 1) {
    while (starts.length > 0 && prices[starts[starts.length - 1]] <= prices[end]) {
      widest = Math.max(widest, end - starts[starts.length - 1]);
      starts.pop(); // any smaller end would be closer to this start
    }
  }
  return widest;
}

assert.equal(widestClimb([6, 0, 8, 2, 1, 5]), 4);
assert.equal(widestClimb([5, 4, 3]), 0);
assert.equal(widestClimb([]), 0);
assert.equal(widestClimb([9, 8, 1, 0, 1, 9, 4, 0, 4, 1]), 7); // additional test
console.log('Solution 43: all tests passed');
```

**Approach:** A day that is not lower than an earlier day can never be the best start, because the earlier day reaches at least as far. So the useful starts form a stack with strictly falling prices. Scanning the end day from the right, the first start whose price is at most the end price gives the widest gap for that start, and later (closer) ends cannot beat it, so it is popped.

**Dry run:** `[6, 0, 8, 2, 1, 5]`; the starts stack is `[0, 1]` (prices 6 and 0).

| end | price | top start | `prices[top] <= prices[end]`? | widest | starts after |
|---|---|---|---|---|---|
| 5 | 5 | 1 (0) | yes, width 4 | 4 | [0] |
| 5 | 5 | 0 (6) | no | 4 | [0] |
| 4 | 1 | 0 (6) | no | 4 | [0] |
| 3 | 2 | 0 (6) | no | 4 | [0] |
| 2 | 8 | 0 (6) | yes, width 2 | 4 | [] |

**Time complexity:** O(n) for `n` days: each start is pushed once and popped once.

**Space complexity:** O(n) auxiliary for the starts stack.

**Edge cases:** A falling list gives 0; equal prices count (`<=`); one day gives 0.

**Additional test:** `[9, 8, 1, 0, 1, 9, 4, 0, 4, 1]` gives 7, from day 2 to day 9 (also asserted above).

### Solution 44: Dip After the Peak Pattern

```js
const assert = require('node:assert/strict');

function hasPeakDipPattern(values) {
  const stack = []; // candidates for the high value, falling from bottom to top
  let third = -Infinity; // the largest value that has a bigger value before it
  for (let index = values.length - 1; index >= 0; index -= 1) {
    if (values[index] < third) {
      return true; // values[index] is the low value; third sits between it and a bigger one
    }
    while (stack.length > 0 && stack[stack.length - 1] < values[index]) {
      third = Math.max(third, stack.pop());
    }
    stack.push(values[index]);
  }
  return false;
}

assert.equal(hasPeakDipPattern([3, 1, 4, 2]), true);
assert.equal(hasPeakDipPattern([1, 2, 3, 4]), false);
assert.equal(hasPeakDipPattern([-1, 3, 2, 0]), true);
assert.equal(hasPeakDipPattern([]), false);
assert.equal(hasPeakDipPattern([2, 2, 2]), false); // additional test
console.log('Solution 44: all tests passed');
```

**Approach:** Going from the right, a value popped by a bigger value that stands to its left was "a smaller value with a bigger one before it": that is the middle of the pattern, so `third` records the largest such value. If an earlier (further left) value is below `third`, we have low < middle < high. Using the strict `<` means equal values never form the pattern.

**Dry run:** `[3, 1, 4, 2]`, from right to left.

| index | value | compare with `third` | pops | third after | stack after |
|---|---|---|---|---|---|
| 3 | 2 | not below -Infinity | none | -Infinity | [2] |
| 2 | 4 | not below | 2 | 2 | [4] |
| 1 | 1 | 1 < 2, found | | | return true |

**Time complexity:** O(n) for `n` values.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** Fewer than 3 values never match; equal values do not match; sorted lists give false.

**Additional test:** `[2, 2, 2]` gives false (also asserted above).

### Solution 45: Stretch Above a Threshold

```js
const assert = require('node:assert/strict');

function stretchAboveThreshold(values, threshold) {
  const stack = []; // indexes of bars whose heights never fall along the stack
  let widest = -1;
  for (let index = 0; index <= values.length; index += 1) {
    const current = index === values.length ? 0 : values[index];
    while (stack.length > 0 && current < values[stack[stack.length - 1]]) {
      const height = values[stack.pop()];
      const leftEdge = stack.length === 0 ? -1 : stack[stack.length - 1];
      const width = index - leftEdge - 1;
      if (height * width > threshold) {
        widest = Math.max(widest, width);
      }
    }
    stack.push(index);
  }
  return widest;
}

assert.equal(stretchAboveThreshold([1, 3, 4, 3, 1], 6), 3);
assert.equal(stretchAboveThreshold([1, 2], 10), -1);
assert.equal(stretchAboveThreshold([6, 5, 6, 5, 8], 7), 5);
assert.equal(stretchAboveThreshold([4], 3), 1); // additional test
console.log('Solution 45: all tests passed');
```

**Approach:** "Every item above `threshold / L`" is the same as `smallest * L > threshold`. For a popped bar, the widest stretch in which it is the smallest has the width from the histogram stack. If `height * width` beats the threshold, that width is valid, and any valid shorter stretch around the same smallest item is covered by this wider one. We keep the widest valid width.

**Dry run:** `[1, 3, 4, 3, 1]`, `threshold = 6` (the last step is the sentinel).

| index | pops: height x width | beats 6? | widest | stack after |
|---|---|---|---|---|
| 3 (3) | bar 2: 4 x 1 = 4 | no | -1 | [0, 1, 3] |
| 4 (1) | bar 3: 3 x 2 = 6; bar 1: 3 x 3 = 9 | no; yes | 3 | [0, 4] |
| 5 (0) | bar 4: 1 x 4 = 4; bar 0: 1 x 5 = 5 | no; no | 3 | [5] |

**Time complexity:** O(n) for `n` values.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** No valid stretch returns `-1`; one item works when it is above the threshold itself.

**Additional test:** `stretchAboveThreshold([4], 3)` is 1 (also asserted above).

### Solution 46: Best Jumps With a Window of Reach

```js
const assert = require('node:assert/strict');

function bestJumpScore(scores, k) {
  const best = new Array(scores.length).fill(0); // best[i]: best total of a route ending at i
  best[0] = scores[0];
  const deque = [0]; // indexes; best values fall from front to back
  let head = 0;
  for (let index = 1; index < scores.length; index += 1) {
    while (deque[head] < index - k) {
      head += 1; // too far back to jump from
    }
    best[index] = scores[index] + best[deque[head]];
    while (deque.length > head && best[deque[deque.length - 1]] <= best[index]) {
      deque.pop();
    }
    deque.push(index);
  }
  return best[scores.length - 1];
}

assert.equal(bestJumpScore([1, -1, -2, 4, -7, 3], 2), 7);
assert.equal(bestJumpScore([10, -5, -2, 4, 0, 3], 3), 17);
assert.equal(bestJumpScore([1, -5, -20, 4, -1, 3, -6, -3], 2), 0);
assert.equal(bestJumpScore([5], 1), 5); // additional test
console.log('Solution 46: all tests passed');
```

**Approach:** The best route into `index` comes from the best of the `k` positions before it. That is a window maximum over `best`, kept in a deque of indexes whose `best` values fall. The front is always a valid jump origin after expired indexes are skipped. The last pushed index is always inside the window, so the front never runs out.

**Dry run:** `[1, -1, -2, 4, -7, 3]`, `k = 2`.

| index | front used | best[index] | live deque after |
|---|---|---|---|
| 0 | | 1 | [0] |
| 1 | 0 | -1 + 1 = 0 | [0, 1] |
| 2 | 0 | -2 + 1 = -1 | [0, 1, 2] |
| 3 | 1 (0 expired) | 4 + 0 = 4 | [3] |
| 4 | 3 | -7 + 4 = -3 | [3, 4] |
| 5 | 3 | 3 + 4 = 7 | [5] |

**Time complexity:** O(n) for `n` positions: each index enters and leaves the deque once.

**Space complexity:** O(n) auxiliary for `best` and the deque.

**Edge cases:** A single position returns its own score; negative scores are handled because the deque compares totals, not scores.

**Additional test:** `bestJumpScore([5], 1)` is 5 (also asserted above).

### Solution 47: Shortest Stretch Reaching a Target

```js
const assert = require('node:assert/strict');

function shortestStretchAtLeast(values, target) {
  const prefix = [0];
  for (let index = 0; index < values.length; index += 1) {
    prefix.push(prefix[index] + values[index]);
  }
  const deque = []; // start positions; prefix values rise from front to back
  let head = 0;
  let shortest = Infinity;
  for (let end = 0; end < prefix.length; end += 1) {
    while (deque.length > head && prefix[end] - prefix[deque[head]] >= target) {
      shortest = Math.min(shortest, end - deque[head]);
      head += 1; // a later end would only make this start's stretch longer
    }
    while (deque.length > head && prefix[deque[deque.length - 1]] >= prefix[end]) {
      deque.pop(); // a later start with a lower-or-equal prefix beats these
    }
    deque.push(end);
  }
  return shortest === Infinity ? -1 : shortest;
}

assert.equal(shortestStretchAtLeast([2, -1, 2], 3), 3);
assert.equal(shortestStretchAtLeast([84, -37, 32, 40, 95], 167), 3);
assert.equal(shortestStretchAtLeast([1, 2], 4), -1);
assert.equal(shortestStretchAtLeast([1], 1), 1); // additional test
console.log('Solution 47: all tests passed');
```

**Approach:** A stretch total is `prefix[end] - prefix[start]`. Starts whose prefix is not lower than a later start's prefix are useless (the later one gives a bigger total and a shorter stretch), so the deque keeps rising prefix values. The front is the best start; while it reaches the target we record the length and drop it, because later ends only lengthen it. This works with negative numbers because it never assumes the prefix rises.

**Dry run:** `[2, -1, 2]`, `target = 3`; `prefix = [0, 2, 1, 3]`.

| end | prefix | front reaches target? | back pops | live deque after |
|---|---|---|---|---|
| 0 | 0 | no start yet | none | [0] |
| 1 | 2 | 2 - 0 = 2, no | none | [0, 1] |
| 2 | 1 | 1 - 0 = 1, no | 1 (prefix 2 >= 1) | [0, 2] |
| 3 | 3 | 3 - 0 = 3, yes: length 3; then 3 - 1 = 2, no | none | [2, 3] |

**Time complexity:** O(n) for `n` values.

**Space complexity:** O(n) auxiliary for the prefix array and deque.

**Edge cases:** No stretch reaches the target gives `-1`; a single item can be enough; negative items are handled.

**Additional test:** `shortestStretchAtLeast([1], 1)` is 1 (also asserted above).

### Solution 48: Convoys on a One-Lane Road

```js
const assert = require('node:assert/strict');

function countConvoys(target, positions, speeds) {
  const cars = [];
  for (let index = 0; index < positions.length; index += 1) {
    cars.push({ position: positions[index], time: (target - positions[index]) / speeds[index] });
  }
  cars.sort((first, second) => second.position - first.position); // closest to the town first
  const convoyTimes = []; // arrival times of convoy leaders; strictly rising
  for (let index = 0; index < cars.length; index += 1) {
    if (convoyTimes.length === 0 || cars[index].time > convoyTimes[convoyTimes.length - 1]) {
      convoyTimes.push(cars[index].time); // too slow to catch the convoy ahead: a new convoy
    }
  }
  return convoyTimes.length;
}

assert.equal(countConvoys(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]), 3);
assert.equal(countConvoys(100, [0, 2, 4], [4, 2, 1]), 1);
assert.equal(countConvoys(10, [], []), 0);
assert.equal(countConvoys(10, [3], [3]), 1); // additional test
console.log('Solution 48: all tests passed');
```

**Approach:** Alone, a car would arrive at `(target - position) / speed`. Going from the car closest to the town backwards, a car whose time is no larger than the convoy ahead catches it and merges. A car with a larger time cannot catch it and leads a new convoy. The leaders' times rise, so the stack is monotonic and its size is the answer.

**Dry run:** `target = 12`, cars sorted from the town.

| position | alone time | compare with top | stack after |
|---|---|---|---|
| 10 | 1 | empty, push | [1] |
| 8 | 1 | 1 <= 1, merges | [1] |
| 5 | 7 | 7 > 1, push | [1, 7] |
| 3 | 3 | 3 <= 7, merges | [1, 7] |
| 0 | 12 | 12 > 7, push | [1, 7, 12] |

**Time complexity:** O(n log n) for `n` cars, because of the sort; the stack pass is O(n).

**Space complexity:** O(n) auxiliary for the car objects and the stack.

**Edge cases:** No cars gives 0; equal arrival times merge; decimals are exact enough in the tests.

**Additional test:** One car gives 1 convoy (also asserted above).

### Solution 49: Design a Rolling Max Tracker

```js
const assert = require('node:assert/strict');

class RollingMax {
  constructor(k) {
    this.k = k;
    this.count = 0; // how many values have been added
    this.deque = []; // entries { index, value }; values fall from front to back
    this.head = 0;
  }

  add(value) {
    const index = this.count;
    this.count += 1;
    while (this.deque.length > this.head && this.deque[this.deque.length - 1].value <= value) {
      this.deque.pop();
    }
    this.deque.push({ index, value });
    if (this.deque[this.head].index <= index - this.k) {
      this.head += 1;
    }
    return this.deque[this.head].value;
  }
}

const tracker = new RollingMax(3);
assert.deepEqual([1, 3, 2, 0, 1, 5].map((value) => tracker.add(value)), [1, 3, 3, 3, 2, 5]);
const single = new RollingMax(1);
assert.deepEqual([4, 2].map((value) => single.add(value)), [4, 2]);
const wide = new RollingMax(10);
assert.deepEqual([3, 1, 2].map((value) => wide.add(value)), [3, 3, 3]);
const equal = new RollingMax(2);
assert.deepEqual([7, 7, 7].map((value) => equal.add(value)), [7, 7, 7]); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** The same deque as the window maximum, but its state lives in the object: the number of values added gives each new value an index, and the deque entries carry both index and value. The newest entry is always inside the window, so the front exists after expiry.

**Dry run:** `k = 3`.

| call | back pops | front expires | live deque (values) | returns |
|---|---|---|---|---|
| add(1) | none | no | 1 | 1 |
| add(3) | 1 | no | 3 | 3 |
| add(2) | none | no | 3, 2 | 3 |
| add(0) | none | no (front index 1 is above `3 - 3 = 0`) | 3, 2, 0 | 3 |
| add(1) | 0 | the 3 (index 1 <= 4 - 3) | 2, 1 | 2 |
| add(5) | 1, 2 | no | 5 | 5 |

**Time complexity:** Amortised O(1) per call, since each entry is pushed and popped once.

**Space complexity:** O(n) in this version, because popped-from-the-front entries stay in the array behind `head`; the live part never exceeds `k`. Compacting the array now and then would bound it by O(k).

**Edge cases:** Fewer than `k` values so far (the window is partial); equal values replace each other; `k = 1` returns the latest value.

**Additional test:** Equal values `7, 7, 7` with `k = 2` return `[7, 7, 7]` (also asserted above).

### Solution 50: Best Stretch Through a Checkpoint

```js
const assert = require('node:assert/strict');

function bestScoreThrough(values, checkpoint) {
  const size = values.length;
  const left = new Array(size).fill(-1); // previous strictly smaller index
  const right = new Array(size).fill(size); // next strictly smaller index
  const leftStack = [];
  for (let index = 0; index < size; index += 1) {
    while (leftStack.length > 0 && values[leftStack[leftStack.length - 1]] >= values[index]) {
      leftStack.pop();
    }
    if (leftStack.length > 0) {
      left[index] = leftStack[leftStack.length - 1];
    }
    leftStack.push(index);
  }
  const rightStack = [];
  for (let index = size - 1; index >= 0; index -= 1) {
    while (rightStack.length > 0 && values[rightStack[rightStack.length - 1]] >= values[index]) {
      rightStack.pop();
    }
    if (rightStack.length > 0) {
      right[index] = rightStack[rightStack.length - 1];
    }
    rightStack.push(index);
  }
  let best = 0;
  for (let index = 0; index < size; index += 1) {
    if (left[index] < checkpoint && checkpoint < right[index]) {
      best = Math.max(best, values[index] * (right[index] - left[index] - 1));
    }
  }
  return best;
}

assert.equal(bestScoreThrough([1, 4, 3, 7, 4, 5], 3), 15);
assert.equal(bestScoreThrough([5, 5, 4, 5, 4, 1, 1, 1], 0), 20);
assert.equal(bestScoreThrough([7], 0), 7);
assert.equal(bestScoreThrough([2, 9, 9], 0), 6); // additional test
console.log('Solution 50: all tests passed');
```

**Approach:** In the best stretch, take its smallest item. Widening the stretch up to that item's strictly smaller neighbours keeps the same minimum and increases the length, so the score does not drop, and the widened stretch still contains the checkpoint. So it is enough to test, for each item, whether its widest stretch (from the stack boundaries) contains the checkpoint, and take the best `value * width`.

**Dry run:** `[1, 4, 3, 7, 4, 5]`, `checkpoint = 3`.

| index | value | left | right | contains 3? | score |
|---|---|---|---|---|---|
| 0 | 1 | -1 | 6 | yes | 1 x 6 = 6 |
| 1 | 4 | 0 | 2 | no | |
| 2 | 3 | 0 | 6 | yes | 3 x 5 = 15 |
| 3 | 7 | 2 | 4 | yes | 7 x 1 = 7 |
| 4 | 4 | 2 | 6 | yes | 4 x 3 = 12 |
| 5 | 5 | 4 | 6 | no | |

The best is 15.

**Time complexity:** O(n) for `n` values: two stack passes and one loop.

**Space complexity:** O(n) auxiliary for the boundary arrays and stacks.

**Edge cases:** One item; a checkpoint at either end; equal values pop each other, so each gets the full width on both sides.

**Additional test:** `bestScoreThrough([2, 9, 9], 0)` is 6 (also asserted above): the stretch of all three items with minimum 2.
