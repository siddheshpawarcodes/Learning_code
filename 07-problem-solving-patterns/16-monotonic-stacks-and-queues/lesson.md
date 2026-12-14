# Monotonic Stacks and Queues (Introduction)

> **Phase 7 · Topic 16 of 16 · Level 4 · Estimated time: 11 hours**
> **Prerequisites:** [Matrix Traversal](../../07-problem-solving-patterns/15-matrix-traversal/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Imagine standing in a queue at a ticket counter, looking ahead. The question "who is the first person in front of me who is taller than I am?" sounds like it needs a long look down the whole line for each person. A **monotonic stack** answers it for everybody in one pass, because it remembers only the people whose question is still open.

Questions of this shape appear all over real programs:

- **Weather and finance:** "how many days until it is warmer?", "for how many days in a row was this stock price at or below today's price?" (the stock span).
- **Graphics and layout:** the biggest rectangle that fits under a bar chart, or how much rain a landscape of walls can hold.
- **Text editing:** deleting `k` digits so the number that remains is as small as possible.
- **Streams and dashboards:** the highest reading in each moving 5-minute window, which a plain sliding window cannot give you.
- **Analytics:** the total of the smallest value of every stretch of a list, found without looking at every stretch.

Each one is a loop inside a loop if done directly, and each becomes a single walk with a stack or a queue that keeps its items in sorted order. In interviews this is one of the most recognisable patterns, and it is built from two structures you already know.

## B. Prerequisites

- Arrays, loops and functions: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md), [Loops](../../01-javascript-fundamentals/07-loops/lesson.md), [Functions](../../01-javascript-fundamentals/09-functions/lesson.md).
- Stacks, with `push`, `pop` and reading the top: [Stacks](../../05-data-structures/04-stacks/lesson.md).
- Queues and deques, and why `shift()` is slow so a head index is used: [Queues and Deques](../../05-data-structures/05-queues-and-deques/lesson.md).
- Reading a string one character at a time: [Strings and Character Processing](../../03-javascript-for-dsa/04-strings-and-character-processing/lesson.md).
- Counting work with Big O: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md) and [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md).
- Tracing code in a table: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).
- The fixed window and the "maximum inside the window needs something better" remark: [Sliding Window](../../07-problem-solving-patterns/03-sliding-window/lesson.md).

## C. Explanation from zero

### C.1 The question this pattern answers

Take the temperatures of seven days: `30, 32, 31, 28, 29, 35, 33`. For each day we want **the number of days until a warmer one** (0 if there never is). Day 0 (30) waits one day for the 32. Day 1 (32) waits four days for the 35.

The direct way looks ahead from every day until it finds a warmer one:

```js
function daysUntilWarmerSlow(temps) {
  const wait = [];
  for (let day = 0; day < temps.length; day += 1) {
    let ahead = day + 1;
    while (ahead < temps.length && temps[ahead] <= temps[day]) {
      ahead += 1;
    }
    wait.push(ahead < temps.length ? ahead - day : 0);
  }
  return wait;
}
```

For a steadily falling list such as `9, 8, 7, 6, 5`, every day scans to the end: about `n * n / 2` steps, so O(n²) where `n` is the number of days. For a million days that is hundreds of billions of steps.

The waste is that day 2 (31) and day 4 (29) both end up looking at the 35. If we visit days from left to right and keep a list of the days **still waiting for an answer**, then when a day arrives that is warmer than some waiting days, it answers all of them at once, and they leave the list.

### C.2 The waiting list is a stack, and it is sorted

Picture a row of hikers on a mountain path, each wanting to find the first higher summit ahead. When we walk to a new summit, every hiker who is lower than it has found their answer. Which hikers are those? Look at the waiting list: a day only stays on it because nothing warmer has arrived since. So every waiting day is at least as warm as the one after it. **The waiting list never rises from its start to its end.** A new day therefore only has to compare itself with the **last** waiting day (the top of a stack). If the top is cooler, it is answered and removed, and we look at the next one down. We stop at the first day that is not cooler, because everything below it is warmer still.

A stack whose items stay in one order, always rising or always falling, is called a **monotonic stack** ("monotonic" means "only goes one way"). There are four flavours:

| Looking for | Compare the new item with the top | Stack, from bottom to top | Result goes to |
|---|---|---|---|
| Next greater to the right | pop while top is **smaller** than the new item | falling (decreasing) | the popped item |
| Next smaller to the right | pop while top is **greater** than the new item | rising (increasing) | the popped item |
| Previous greater to the left | pop while top is **smaller or equal** | falling | the new item (what is left on top) |
| Previous smaller to the left | pop while top is **greater or equal** | rising | the new item |

The first two give the answer to the item being **removed**: it has just met its next bigger or smaller neighbour. The last two give the answer to the item being **added**: after the pops, the top is its nearest bigger or smaller neighbour on the left. The stack of the table's first row is called "decreasing" because the values fall; do not let the name "next greater" confuse you.

### C.3 Store indexes, not values

The stack holds **indexes** (positions), not values. From an index we can read the value (`temps[index]`) and also compute a distance (`day - waitingDay`). From a value alone we can only do the first. When a problem asks only for the next greater value, storing indexes still works, and it is a good habit.

### C.4 Why it is O(n)

The loop inside a loop is not O(n²). Each index is pushed **once** and popped **at most once**. The `while` loop's total number of pops across the whole run is at most `n`, however they are spread over the iterations. Total work is at most `2n` stack operations: O(n) time, and O(n) auxiliary space for the stack in the worst case (a falling list never pops until the end). This is the same argument as the sliding window: count the total moves, not the moves per step.

### C.5 Circular arrays

On a **circular** array the last item is followed by the first again. The trick: walk the indexes **twice**, `0` to `2n - 1`, using `index % n` as the position. During the first lap push positions; during the second lap only pop (answer) and do not push. Any item that has not found a bigger neighbour after a full circle never will.

### C.6 Histograms: both neighbours at once

A **histogram** is a row of bars of width 1 and given heights. What is the area of the biggest rectangle that fits inside it? For one bar of height `h`, the widest rectangle of that height stretches left and right until it meets a bar **shorter** than `h`. So for each bar we need the **previous smaller** bar and the **next smaller** bar. A rising stack finds both in one pass: when a bar is popped, the bar that pops it is its next smaller bar, and the bar now exposed beneath it on the stack is its previous smaller bar. The width is the number of bars strictly between them.

The same two boundaries power the **contribution technique**. To add up "the minimum of every stretch of a list" you do not visit the stretches. You ask of each item: "in how many stretches am I the minimum?" If the previous smaller item is `left` positions back and the next smaller is `right` positions ahead, the item is the minimum of exactly `left * right` stretches (choose a start among `left` places and an end among `right` places), so it contributes `value * left * right`. When equal values exist, one side must treat "equal" as smaller and the other must not, or a stretch is counted twice.

**Trapped rain water** with a stack fills the basins layer by layer. Keep a stack of falling walls. When a taller wall arrives, pop a floor; the new top is the left wall and the new arrival is the right wall. The water layer above that floor has depth `min(left wall, right wall) - floor` and width `right index - left index - 1`.

### C.7 The deque version: windows that need a maximum

A fixed window of size `k` is cheap for totals, but the **maximum inside the window** cannot be undone: when the leading item leaves, what is the new maximum? A **monotonic deque** (double-ended queue) answers it. It stores the **indexes** of items that could still become the maximum, with their values falling from front to back.

- **Back:** when a new item arrives, every item at the back that is not bigger can **never** be the maximum again, because the newcomer is at least as big and will stay in the window longer. Pop them from the back, then push the new index.
- **Front:** the front is the biggest item of the window. If its index has slid out of the window (`index <= right - k`), remove it from the front.
- **Answer:** once the first window is complete, the front's value is the window maximum.

Both ends are used, which is why a stack is not enough. Every index enters once and leaves once, so the whole walk is O(n). In JavaScript we keep the deque as an array plus a `head` number, as in the queues topic, instead of calling `shift()`, which is O(n) on large arrays. For the window **minimum**, flip the comparison.

### C.8 Greedy stacks: remove k digits

To make the number left after deleting `k` digits as small as possible, scan left to right. When the next digit is **smaller** than the last kept digit, deleting that bigger last digit gives a smaller number, because an earlier position matters more than a later one. So pop it, spending one deletion. This is a rising stack with a budget of `k` pops. After the scan, any deletions left over come off the end, which holds the biggest digits.

### C.9 Which one do I need?

- "Next / previous bigger or smaller", "how long until", "span", "nearest": a **monotonic stack**.
- "Biggest rectangle", "sum over all stretches of their min or max": a stack giving **both boundaries**.
- "Maximum or minimum of every window of size `k`": a monotonic **deque**.
- "Delete items to make the sequence as small or large as possible": a **greedy stack**.
- A total over a window: a plain sliding window is enough.

## D. Syntax and rules

No new JavaScript appears, only arrays used as stacks and deques.

```text
Next greater (answer goes to the popped item)       Previous smaller (answer goes to the new item)
stack = []                                          stack = []
for index from 0 to n-1:                            for index from 0 to n-1:
  while stack not empty and                           while stack not empty and
        items[index] > items[top]:                          items[top] >= items[index]:
    answer[pop] = (something about index)               pop
  push index                                          answer[index] = top or "none"
                                                      push index
```

1. **Store indexes.** Read the value with `items[stack[stack.length - 1]]`.
2. **Decide the comparison before you code.** Strict (`>`) or not (`>=`) decides what happens with equal items. Test with a list of equal values.
3. **Say what the stack means** in a comment: "indexes of days still waiting; temperatures never rise along it".
4. **Initialise answers** for items that are never popped (`-1`, `0` or `null`, as the problem says).
5. **Check the stack is non-empty** before reading the top.
6. **Sentinels:** to flush the stack at the end (histograms), process one extra step with a value that pops everything: `0` for heights, `-Infinity` for a "pop while greater or equal" rule.
7. **Deque:** pop the back by value comparison, pop the front by **index expiry** (`front <= right - k`), and output only once `right >= k - 1`.
8. **Complexity:** time O(n), where `n` is the number of items, because each index is pushed once and popped once. Auxiliary space O(n) for the stack or deque (O(k) for a window deque).

## E. Code examples

### Example 1: Days until a warmer day

**Problem.** For each day, return the number of days until a warmer one, or 0.

**Plan.**

```text
wait = list of zeros; stack = empty
for each day, left to right:
    while the stack is not empty and today is warmer than the stack's top day:
        pop that day and set wait[that day] = today - that day
    push today
```

**Code.**

```js
function daysUntilWarmer(temps) {
  const wait = new Array(temps.length).fill(0);
  const stack = []; // indexes of days still waiting; temperatures never rise along it
  for (let day = 0; day < temps.length; day += 1) {
    while (stack.length > 0 && temps[day] > temps[stack[stack.length - 1]]) {
      const waitingDay = stack.pop();
      wait[waitingDay] = day - waitingDay;
    }
    stack.push(day);
  }
  return wait;
}

console.log(daysUntilWarmer([30, 32, 31, 28, 29, 35, 33]).join(' '));
```

```output
1 4 3 1 1 0 0
```

**Line by line.**

1. `new Array(temps.length).fill(0)` makes a list of zeros: the answer for days that never find a warmer day.
2. `const stack = []` is the waiting list, holding indexes.
3. The `for` loop visits each day once, from left to right.
4. `while (... temps[day] > temps[stack[stack.length - 1]])` asks: is today warmer than the day on top? The `stack.length > 0` check comes first so we never read the top of an empty stack.
5. `stack.pop()` removes that waiting day, because its question has just been answered.
6. `wait[waitingDay] = day - waitingDay` stores the distance, which is why we kept indexes.
7. `stack.push(day)` puts today on the waiting list. Everything below it is at least as warm, so the stack still never rises.
8. Days still on the stack at the end keep their `0`.

### Example 2: Largest rectangle in a histogram

**Problem.** Given bar heights, return the largest rectangle area.

**Plan.** Keep a stack of indexes with non-falling heights. When a shorter bar arrives, pop the taller bar: its width runs from the new top of the stack (previous smaller) to the arriving bar (next smaller). Add a final height-0 bar to flush the stack.

**Code.**

```js
function largestRectangle(heights) {
  const stack = []; // indexes of bars whose heights never fall along the stack
  let best = 0;
  for (let index = 0; index <= heights.length; index += 1) {
    const current = index === heights.length ? 0 : heights[index]; // sentinel at the end
    while (stack.length > 0 && current < heights[stack[stack.length - 1]]) {
      const height = heights[stack.pop()];
      const leftEdge = stack.length === 0 ? -1 : stack[stack.length - 1];
      best = Math.max(best, height * (index - leftEdge - 1));
    }
    stack.push(index);
  }
  return best;
}

console.log(largestRectangle([2, 1, 5, 6, 2, 3]));
```

```output
10
```

**Line by line.**

1. The loop runs to `index <= heights.length`, one step past the last bar.
2. `current` is the real height, or `0` for that extra step, which is shorter than every bar and so empties the stack.
3. The `while` pops every bar taller than the arriving one: each has found its next smaller bar at `index`.
4. `height` is the popped bar's height; `leftEdge` is the previous smaller bar (the exposed top), or `-1` if none.
5. The rectangle covers the bars strictly between `leftEdge` and `index`: `index - leftEdge - 1` of them.
6. `best` keeps the biggest area seen.
7. `stack.push(index)` stores the arriving bar, whose own question is open.

### Example 3: Maximum of every window of size k

**Problem.** Return the maximum of each block of `k` neighbours.

**Plan.** Keep a deque of indexes with falling values. For each `right`: pop smaller-or-equal items from the back, push `right`, drop the front if it expired, and record the front once the first window is full.

**Code.**

```js
function windowMaximums(values, k) {
  const result = [];
  const deque = []; // indexes; their values fall from front to back
  let head = 0; // the front of the deque is deque[head]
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

console.log(windowMaximums([5, 4, 2, 1, 3, 0], 3).join(' '));
```

```output
5 4 3 3
```

**Line by line.**

1. `deque` holds indexes whose values fall from front to back; `head` marks the front, so nothing is ever shifted.
2. The `while` removes back items no bigger than the newcomer: they can never be a maximum again. `deque.length > head` keeps us inside the live part.
3. `deque.push(right)` adds the newcomer at the back.
4. `deque[head] <= right - k` is true when the front item sits just outside the window, so `head += 1` removes it.
5. `right >= k - 1` waits until the first full window exists.
6. `values[deque[head]]` is the window maximum, because the front is always the biggest live item.

### Example 4: Remove k digits for the smallest number

**Problem.** Given a number as a string of digits and `k`, delete exactly `k` digits so the remaining number is the smallest possible. Return it without leading zeros (`'0'` if nothing is left).

**Plan.** Scan the digits. While deletions remain and the last kept digit is bigger than the new digit, pop it. Push the new digit. At the end remove leftovers from the back, then strip leading zeros.

**Code.**

```js
function smallestAfterRemoving(digits, k) {
  const kept = [];
  let removalsLeft = k;
  for (let index = 0; index < digits.length; index += 1) {
    const digit = digits[index];
    while (removalsLeft > 0 && kept.length > 0 && kept[kept.length - 1] > digit) {
      kept.pop();
      removalsLeft -= 1;
    }
    kept.push(digit);
  }
  while (removalsLeft > 0) {
    kept.pop();
    removalsLeft -= 1;
  }
  let start = 0;
  while (start < kept.length - 1 && kept[start] === '0') {
    start += 1;
  }
  const result = kept.slice(start).join('');
  return result === '' ? '0' : result;
}

console.log(smallestAfterRemoving('1432219', 3));
```

```output
1219
```

**Line by line.**

1. `kept` is the stack of surviving digits; `removalsLeft` is the budget.
2. The first `while` pops a bigger digit standing in front of a smaller one, spending one deletion. Comparing single-character strings with `>` compares digits correctly, since all have length 1.
3. `kept.push(digit)` keeps the digit for now.
4. The second `while` spends leftover deletions from the end, where the stack (rising) holds its biggest digits.
5. The third `while` skips leading zeros but stops before the last digit, so `'000'` leaves `'0'`.
6. `slice(start).join('')` turns the surviving digits back into a string; an empty result becomes `'0'`.

The file [examples.js](./examples.js) also holds the circular version, the sum of minimums and the stack form of trapped water.

## F. Manual dry runs

### Dry run 1: Days until a warmer day

Input `[30, 32, 31, 28, 29, 35, 33]`. The stack column lists indexes.

| day | temp | pops (day: wait) | stack after |
|---|---|---|---|
| 0 | 30 | none | [0] |
| 1 | 32 | 0: 1 | [1] |
| 2 | 31 | none | [1, 2] |
| 3 | 28 | none | [1, 2, 3] |
| 4 | 29 | 3: 1 | [1, 2, 4] |
| 5 | 35 | 4: 1, 2: 3, 1: 4 | [5] |
| 6 | 33 | none | [5, 6] |

Days 5 and 6 stay on the stack, so they keep 0. The result is `[1, 4, 3, 1, 1, 0, 0]`. There were 7 pushes and 5 pops, never more than `n` of either.

### Dry run 2: Largest rectangle

Input `[2, 1, 5, 6, 2, 3]`; the step at `index = 6` is the sentinel.

| index | height | pops: height x width | best | stack after |
|---|---|---|---|---|
| 0 | 2 | none | 0 | [0] |
| 1 | 1 | bar 0: 2 x 1 = 2 | 2 | [1] |
| 2 | 5 | none | 2 | [1, 2] |
| 3 | 6 | none | 2 | [1, 2, 3] |
| 4 | 2 | bar 3: 6 x 1 = 6; bar 2: 5 x 2 = 10 | 10 | [1, 4] |
| 5 | 3 | none | 10 | [1, 4, 5] |
| 6 | 0 | bar 5: 3 x 1; bar 4: 2 x 4 = 8; bar 1: 1 x 6 = 6 | 10 | [6] |

The best rectangle, 10, is the bars of heights 5 and 6 cut at height 5. When bar 2 was popped at index 4, the exposed top was index 1, so the width was `4 - 1 - 1 = 2`.

### Dry run 3: Window maximum with a deque

Input `[5, 4, 2, 1, 3, 0]`, `k = 3`. The deque column shows the live indexes from `head`.

| right | value | back pops | expired front | live deque | output |
|---|---|---|---|---|---|
| 0 | 5 | none | no | [0] | none yet |
| 1 | 4 | none | no | [0, 1] | none yet |
| 2 | 2 | none | no | [0, 1, 2] | 5 |
| 3 | 1 | none | index 0 (`0 <= 3 - 3`) | [1, 2, 3] | 4 |
| 4 | 3 | 3, 2 (values 1 and 2) | index 1 (`1 <= 4 - 3`) | [4] | 3 |
| 5 | 0 | none | no | [4, 5] | 3 |

The output is `[5, 4, 3, 3]`. At `right = 4` the 3 removed two smaller items from the back, and then the front expired, so the 3 became the only live index.

## G. Common mistakes

### Mistake 1: Pushing values instead of indexes

**What you will see.** The distance answers are impossible to compute, or are wrong by a large amount.

```js
function brokenWait(temps) {
  const wait = new Array(temps.length).fill(0);
  const stack = [];
  for (let day = 0; day < temps.length; day += 1) {
    while (stack.length > 0 && temps[day] > stack[stack.length - 1]) {
      stack.pop(); // which day was that? We no longer know.
    }
    stack.push(temps[day]);
  }
  return wait;
}
```

**Why.** A value does not say where it came from. **Fix:** push `day`, and read the value as `temps[stack[stack.length - 1]]`.

### Mistake 2: The wrong comparison for equal items

**What you will see.** For `[5, 5, 5]` a next-greater function answers that each 5 has a greater neighbour (using `>=`), or a stretch is counted twice in a sum.

**Why.** `>=` pops an equal item, as if it were bigger. **Fix:** decide first. "Next strictly greater" pops on `>`. For the contribution technique, make one side strict and the other not.

### Mistake 3: Forgetting the items left on the stack

**What you will see.** `undefined` or `0` in places where the problem wants `-1`, or a histogram that ignores its last bars.

**Why.** Items that are never popped never get an answer, because only a pop assigns one. **Fix:** fill the answer array with the default first, and for histograms add the sentinel step so the stack is emptied.

### Mistake 4: Never expiring the front of the deque

**What you will see.** A window maximum that reports a number which has already left the window.

**Why.** Popping from the back keeps values in order but says nothing about age. **Fix:** after pushing, compare the front **index** with `right - k` and advance `head`. Compare indexes, not values: equal values can sit at different positions.

### Mistake 5: Using `shift()` for the deque front

**What you will see.** Correct answers that become slow on huge inputs.

**Why.** `shift()` moves every remaining item, so the "O(n)" solution becomes O(n²) in the worst case. **Fix:** keep a `head` number and read `deque[head]`.

### Mistake 6: Choosing the wrong direction of monotonic order

**What you will see.** The program answers a different question, for example the next smaller item when the next greater was asked.

**Why.** The stack order must match the question: a falling stack for "next greater", a rising stack for "next smaller". **Fix:** say it aloud: "I pop the items my new item **answers**." For "next greater" the new item answers smaller ones.

### Mistake 7: Pushing during the second lap of a circle

**What you will see.** Duplicate or wrong answers on circular arrays.

**Why.** Pushing again in lap two makes each position wait twice, and later positions then answer copies of themselves. **Fix:** in lap two only pop; push only when `step < n`.

## H. Guided exercises

### Guided exercise 1: Trace the stack

For `[2, 7, 4, 3, 5]` and the rule "next greater value to the right", write the stack of indexes after each item and the final answer (`-1` for none).

<details><summary>Check your answer</summary>

Index 0 (2): stack [0]. Index 1 (7): pops 0 (answer 7), stack [1]. Index 2 (4): stack [1, 2]. Index 3 (3): stack [1, 2, 3]. Index 4 (5): pops 3 (answer 5) and 2 (answer 5); 5 is not greater than 7, so stack [1, 4]. The answer is `[7, -1, 5, 5, -1]`.

</details>

### Guided exercise 2: Fill in the blanks

This should return, for each item, the index of the previous smaller item, or `-1`. Fill in the blanks.

```text
function previousSmallerIndex(values) {
  const result = [];
  const stack = [];
  for (let index = 0; index < values.length; index += 1) {
    while (stack.length > 0 && values[stack[stack.length - 1]] ___ values[index]) {
      stack.pop();
    }
    result.push(stack.length === 0 ? ___ : ___);
    stack.push(index);
  }
  return result;
}
```

<details><summary>Check your answer</summary>

The first blank is `>=`: pop everything that is not smaller than the new item. The other two are `-1` and `stack[stack.length - 1]`. After the pops, the top (if any) is the nearest item to the left that is strictly smaller.

</details>

### Guided exercise 3: Predict the deque

For `[3, 1, 4, 1, 5]` and `k = 2`, write the window maximums and say how many items the deque holds when `right = 4`.

<details><summary>Check your answer</summary>

The windows are `3,1`; `1,4`; `4,1`; `1,5`, so the maximums are `[3, 4, 4, 5]`. At `right = 4` the value 5 pops the 1 at index 3 and the 4 at index 2 from the back, and the front index 2 would have expired anyway, so the deque holds one index: 4.

</details>

### Guided exercise 4: Count the contributions

Using the contribution technique on `[2, 1, 3]` (previous smaller and next smaller, strict on both sides is safe here), find the sum of the minimum of every stretch.

<details><summary>Check your answer</summary>

Item 2 (index 0): no smaller to the left, so 1 choice of start; the next smaller is index 1, so 1 choice of end: contributes `2 * 1 * 1 = 2`. Item 1 (index 1): 2 starts, 2 ends: `1 * 2 * 2 = 4`. Item 3 (index 2): its previous smaller is index 1, so 1 start; no smaller ahead, 1 end: `3 * 1 * 1 = 3`. The total is 9. Check: `2 + 1 + 3 + 1 + 1 + 1 = 9`.

</details>

## I. Practice problems

Work through the [50 practice problems](./problems.md). Attempt 1 to 10 after the examples, and re-read section G before 11 to 20, which include three bug-fixing problems. Do 21 to 30 once you can trace a stack by hand, then try 31 to 40 (histogram, window maximum, contributions, greedy stacks). Keep 41 to 50 for last.

## J. Mastery checklist

- [ ] I can explain why each index is pushed once and popped at most once, so the whole walk is O(n).
- [ ] I can write "next greater to the right" with a stack of indexes from memory.
- [ ] I can change that code to next smaller, previous greater and previous smaller by changing the comparison and where the answer is stored.
- [ ] I can say what happens with equal items under `>` and under `>=`.
- [ ] I can solve a circular next-greater question by walking `2n` positions and pushing only in the first lap.
- [ ] I can find the largest rectangle in a histogram and explain which two bars bound each popped bar.
- [ ] I can use the previous-smaller and next-smaller distances to add up the minimum of every stretch.
- [ ] I can write a sliding window maximum with a deque and a `head` index, with both the back and the front rules.
- [ ] I can write the remove-k-digits greedy stack and handle leftover removals and leading zeros.
- [ ] I can choose between a monotonic stack, a monotonic deque, a plain window and a greedy stack from the wording of a question.

## K. Revision

### Recap

A monotonic stack keeps the indexes of items whose questions are still open, in an order that never reverses. Each new item pops the items it answers, so "next greater", "next smaller", spans and distances come out in one pass. The popped item and its two neighbours give the boundaries needed for histograms, trapped water and the contribution technique. A monotonic deque adds a front that expires, which gives the maximum or minimum of every fixed window. Each index is added once and removed once, so the work is O(n).

### Rules to remember

- Store indexes, not values, and read values through them.
- Pop the items the new item answers; the new item then joins the stack.
- Check `stack.length > 0` before reading the top.
- Decide strict versus non-strict comparison for equal items before coding.
- Items never popped get the default answer; flush with a sentinel when everything must be processed.
- Circular arrays: walk `2n` positions, push only in the first `n`.
- Deque: pop the back by value, expire the front by index, answer when `right >= k - 1`, use a `head` index instead of `shift()`.
- Time O(n) for `n` items, with auxiliary space O(n) (O(k) for a window deque).

### Self-test

1. Why is a stack loop with a `while` inside a `for` still O(n)?

<details><summary>Answer</summary>

Each index is pushed exactly once and popped at most once. The `while` loop can run many times in one step, but its total over the whole run is at most `n`. So the whole run does at most `2n` stack operations.

</details>

2. For "next greater to the right", should the stack from bottom to top rise or fall, and why?

<details><summary>Answer</summary>

It falls (does not rise). An item stays on the stack only because nothing greater has arrived since, so each stacked item is at least as big as the one above it. A new bigger item pops the smaller ones from the top and stops at the first one that is not smaller.

</details>

3. In a histogram, which two bars bound a popped bar, and what is the width of its rectangle?

<details><summary>Answer</summary>

The bar that causes the pop is its next smaller bar, and the bar exposed beneath it on the stack is its previous smaller bar (or the left end if the stack is empty, index `-1`). The width is `index - leftEdge - 1`, the number of bars strictly between them.

</details>

4. Why does the window deque need to expire its front by index, when the back is already handled by value?

<details><summary>Answer</summary>

Values at the back are removed only when a bigger item arrives. A big item at the front can sit there while smaller items arrive, and it eventually leaves the window. Only its index (`front <= right - k`) tells that it is too old.

</details>

5. In the sum of subarray minimums, why must equal values be treated differently on the left and on the right?

<details><summary>Answer</summary>

If two equal items both counted themselves as the minimum of a stretch that contains both, that stretch would be counted twice. Making one side strict (previous strictly smaller) and the other not strict (next smaller or equal) assigns each stretch to exactly one of the equal items.

</details>

**Previous:** [Matrix Traversal](../15-matrix-traversal/lesson.md) · **Next:** [Phase 7 checkpoint](../../assessments/phase-7-checkpoint.md)
