# Sliding Window

> **Phase 7 · Topic 3 of 16 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Two Pointers](../../07-problem-solving-patterns/02-two-pointers/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Open a weather app and look at the "7-day average". Each morning the app does not add up seven numbers from scratch. It drops the oldest day, adds today and adjusts the total. A bank that flags "more than three failed logins in any five minutes", a streaming service that reports "the busiest ten minutes of the match", and a word processor that finds "the longest part of this text with no repeated word" all ask about a **stretch of neighbours** that moves along the data. Only the two ends of the stretch change at each step, so only the two ends need any work.

Programs use this idea everywhere:

- **Smoothing and averages:** moving averages of sensor readings, prices or visitor counts.
- **Burst detection:** the most requests in any 60 seconds, which is the heart of rate limiters and alerts.
- **Text questions:** the longest substring with no repeated letter, the shortest part of a log that mentions every keyword, places where an anagram hides.
- **Budgets and quotas:** the longest run of days within a budget, or the fewest consecutive orders that reach a quota.
- **Streams and DNA:** counting fixed-length segments that appear twice in a long sequence.

In data structures and algorithms (DSA), the sliding window is one of the most common interview patterns. It turns "try every stretch", which needs a loop inside a loop, into one walk across the data.

This topic is mostly about **recognition**: noticing the words that say "window", and the words that say "this is not a window problem". The previous topic, two pointers, is the closest neighbour, so we say exactly where the border between them lies.

## B. Prerequisites

You should already be comfortable with these ideas. Each item links to the lesson that taught it.

- Reading array elements by index, using `length`, and writing loops: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Loops](../../01-javascript-fundamentals/07-loops/lesson.md).
- Writing functions with parameters and return values: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md).
- Reading a string one character at a time with `text[index]`: [Strings and Character Processing](../../03-javascript-for-dsa/04-strings-and-character-processing/lesson.md).
- Keeping counts in a `Map` (`get`, `set`, `delete`, `has`, `size`): [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md) and [Frequency Counters](../../03-javascript-for-dsa/07-frequency-counters/lesson.md).
- Counting work with Big O, and comparing a brute-force idea with an improved one: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md) and [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md).
- Tracing code by hand in a table: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).
- Two index variables that move with a reason, and the question "is it safe to discard this?": [Two Pointers](../../07-problem-solving-patterns/02-two-pointers/lesson.md).

## C. Explanation from zero

### C.1 The problem with starting over

A shop owner writes down ten days of sales: `4, 2, 7, 1, 3, 8, 2, 6, 5, 9`. She wants her **best three-day stretch**: the three neighbouring days with the largest total.

One way is to add up every stretch separately: `4 + 2 + 7 = 13`, then `2 + 7 + 1 = 10`, then `7 + 1 + 3 = 11`. But the second sum adds `2` and `7` again, although the first sum already knew them. For a stretch of 10,000 days inside a million days, that waste is billions of additions.

Notice what really changed from the first stretch to the second: **one day left** (the `4`) and **one day arrived** (the `1`). The new total is `13 - 4 + 1 = 10`. That is two operations, however long the stretch is.

Think of a train window. As the train moves, new scenery enters at one edge and old scenery leaves at the other. You do not redraw the picture; you only notice what changed. A **sliding window** is a frame over part of the data, with a short summary of what is inside, updated for each item that enters and each item that leaves.

### C.2 What a window is

Two index variables, `left` and `right`, mark the edges. Both are **inclusive**: the window holds `items[left]` up to `items[right]`.

- Its **size** is `right - left + 1`. The `+ 1` is the fence-post rule: indexes 3 to 5 hold three items.
- The number of windows of size `k` in `n` items is `n - k + 1`.
- A window is **contiguous**: its items are neighbours in a row, with no gaps.

Some words you will meet. A **subarray** is a contiguous part of an array, and a **substring** is a contiguous part of a string: `[2, 3]` is a subarray of `[1, 2, 3, 4]`, and `[1, 3]` is not. A **subsequence** keeps the order but may skip items (`'ace'` inside `'abcde'`), and a **subset** may pick any items. A window describes only subarrays and substrings. A **fixed-size window** has a given size `k`; a **variable-size window** grows and shrinks, and the rule of the problem decides its size.

### C.3 Fixed-size windows: add one, drop one

When `k` is given, build the first window from scratch once. For each step to the right, add the item that enters and subtract the item that leaves. When the right edge is at `right`, the window starts at `right - k + 1`, so the item that just left sits at `right - k`.

Typical tasks: the largest total of `k` neighbours, the average of every `k` readings, the vowels in each block of `k` letters, the different values in each block of `k`.

### C.4 Variable-size windows: expand and shrink

When the size is not given, the edges move on their own. Picture a **caterpillar**: the front legs reach forward (the right edge **expands**), and the back legs catch up when the body gets too long (the left edge **shrinks**). There are two flavours.

**Longest window that obeys a rule.** For each new right edge, expand by one. While the window breaks the rule, shrink from the left. The window is now valid, so record its size.

**Shortest window that reaches a goal.** For each new right edge, expand by one. While the window meets the goal, record its size, then shrink from the left to see whether a smaller window still meets it.

There is a `while` loop inside a `for` loop, so is this O(n²)? No. The right edge moves `n` times in total. The left edge only moves **forward** and cannot pass the end, so it moves at most `n` times in total. Every index **enters** once and **leaves** at most once: at most `2n` moves. Count pointer moves across the whole run, not loops on the page.

### C.5 The window state

The summary of the window is its **state**:

| The rule talks about | State to keep |
|---|---|
| a total (at most a budget, at least a target) | one number: the running sum |
| how many items are "bad" (zeros, flips) | one number: the count of bad items |
| repeats, or "at most `k` kinds" | a `Map` of counts, and its `size` |
| "contains every needed letter" | a `Map` of counts plus a counter of letters still missing |

A usable state needs two things. It must update in **O(1)** when one item enters or leaves. And leaving must be the exact **mirror** of entering: a sum goes `+` then `-`, a count goes up then down.

A state that cannot be undone cheaply is a warning sign. "The largest value in the window" cannot: when the largest value leaves, you do not know the next largest. That needs a different structure, taught later in the monotonic stacks and queues topic.

### C.6 Why shrinking is safe

Two pointers needed a reason for every move, and so does a window. Take the rule "total at most a budget" with numbers that are **zero or more**.

Suppose `[left, right]` is over budget. Every window that starts at `left` and ends at `right` or later is this window plus extra non-negative items, so its total is the same or larger: also over budget. And windows ending before `right` were examined earlier. So `left` can never start a valid window again, and dropping it loses nothing.

Before every shrink, finish the sentence: *"`left` can be dropped because every window that starts here and ends at `right` or later is also invalid, since ..."*. For the shortest flavour it mirrors: once `[left, right]` meets the goal, longer windows from `left` only get longer, so `left` has given its best answer.

Both arguments need the rule to move in **one direction** as the window grows: a total only goes up when you add non-negative numbers. Such a one-way property is called **monotonic**. If the rule is not monotonic, shrinking is not safe. The **invariant** (a sentence that stays true after each step) is: *after processing `right`, `[left, right]` is the longest valid window ending at `right`.*

### C.7 How to recognise a sliding window

Look for these signals:

| Signal in the problem | Likely shape |
|---|---|
| "subarray", "substring", "consecutive", "contiguous", "in a row", "run", "stretch" | a window of some kind |
| "any `k` consecutive", "every block of size `k`" | fixed-size window |
| "longest ... such that", "maximum length ..." with a total at most a limit | variable, longest |
| "shortest", "smallest", "minimum length ..." that reaches a total or contains something | variable, shortest |
| "no repeated characters", "at most `k` different values", "contains all of these letters" | window with a frequency `Map` |
| "at most `k` zeros", "after at most `k` flips or replacements" | window that counts rule-breakers |
| "count the subarrays where ..." with a monotonic rule | window that counts (add the size each step) |
| "exactly `k` ..." | count "at most `k`" minus "at most `k - 1`" |

Now the equally important list: **when a sliding window does NOT apply.**

- **Negative numbers with a sum rule.** Adding an item can then lower the total and removing one can raise it, so moving an edge no longer pushes the total one way and no start can be discarded safely. Use prefix sums with a hash map (the next topic).
- **The items need not be neighbours.** Subsequences, subsets and "pick any two" are not windows.
- **The rule is not monotonic.** "Longest stretch whose total is exactly zero" or "divisible by 7" goes up and down as the window grows. (With non-negative numbers, "exactly a target" does work, because the total only goes up.)
- **You need the maximum or minimum inside the window.** It cannot be mirrored in O(1): use a monotonic deque (later topic).
- **The question is about pairs in sorted data.** That is two pointers.
- **The question is "have I seen this value before?"** That is a hash set.

**The border with two pointers.** Both patterns move two indexes.

| | Two pointers | Sliding window |
|---|---|---|
| The indexes mean | two candidate **elements** (a pair, palindrome ends, reader and writer) | the two **edges** of a stretch |
| You keep | only positions, maybe a best so far | a **state** summarising everything between the edges |
| A move is safe because | sorted or symmetric order discards one element | a monotonic rule discards a whole start position |
| Typical question | pair with a sum, merge, partition, palindrome | longest, shortest or count of stretches |

A quick test: *do I care about what lies between the two indexes?* If yes, it is a window.

When you meet a new problem, ask these questions in order:

```text
1. Must the answer be one unbroken stretch (subarray or substring)?      no  -> not a window
2. Is the size k given?                                                   yes -> fixed window
3. "Longest ... while a rule holds", and the rule only gets harder
   as the window grows?                                                   yes -> variable, longest
4. "Shortest ... that reaches a goal", and the goal only gets easier
   as the window grows?                                                   yes -> variable, shortest
5. Does the rule use a sum, and can any number be negative?               yes -> prefix sums, not a window
6. Do I need the maximum or minimum inside the window?                    yes -> monotonic deque (later topic)
7. Can I update the state in O(1) for one item entering and one leaving?  no  -> rethink
```

### C.8 Brute force versus the window

Here `n` is the number of items and `k` the window size. For lowercase text a `Map` holds at most 26 keys, so its space is O(1); in general it is O(d), where `d` is the number of different values in the window.

| Task | Brute-force idea | Time | Window idea | Time |
|---|---|---|---|---|
| Largest total of `k` neighbours | add every window from scratch | O(n · k) | add one, drop one | O(n) |
| Longest run with total at most a budget | try every start and end | O(n²) | expand and shrink | O(n) |
| Longest substring with no repeats | every start, extend with a `Set` until a repeat | O(n²) | window plus count `Map` | O(n) |
| Shortest run reaching a target | try every start and end | O(n²) | expand, record, shrink | O(n) |
| Shortest substring with all needed letters | check every substring | O(n² · m) | window plus counts | O(n + m) |

## D. Syntax and rules

The sliding window uses no new JavaScript. It is `for` and `while` loops, indexing, and sometimes a `Map`, arranged in a few repeatable templates.

### Template 1: fixed-size window

```js
let windowSum = 0;
for (let index = 0; index < windowSize; index += 1) {
  windowSum += items[index]; // build the first window once
}
let best = windowSum;

for (let right = windowSize; right < items.length; right += 1) {
  windowSum += items[right]; // the item entering on the right
  windowSum -= items[right - windowSize]; // the item leaving on the left
  best = Math.max(best, windowSum);
}
```

Piece by piece: the first loop fills the first window (indexes `0` to `windowSize - 1`). The second loop starts at index `windowSize`, which is the first item outside that window. When the right edge reaches `right`, the window covers `right - windowSize + 1` to `right`, so the item that fell off is at `right - windowSize`.

### Template 2: variable window, longest

```js
let left = 0;
let longest = 0;

for (let right = 0; right < items.length; right += 1) {
  // 1. let items[right] enter the state
  while (windowBreaksTheRule()) {
    // 2. let items[left] leave the state
    left += 1;
  }
  // 3. the window is valid here (possibly empty), so record it
  longest = Math.max(longest, right - left + 1);
}
```

### Template 3: variable window, shortest

```js
let left = 0;
let shortest = Infinity;

for (let right = 0; right < items.length; right += 1) {
  // let items[right] enter the state
  while (windowMeetsTheGoal()) {
    shortest = Math.min(shortest, right - left + 1); // record while it is valid
    // let items[left] leave the state
    left += 1;
  }
}
// shortest is still Infinity when no window ever met the goal
```

### Template 4: a frequency `Map` as the state

```js
const counts = new Map();

// enter: a missing key reads as undefined, so start from 0
counts.set(incoming, (counts.get(incoming) || 0) + 1);

// leave: decrement, and delete the key when its count reaches 0
const remaining = counts.get(leaving) - 1;
if (remaining === 0) {
  counts.delete(leaving);
} else {
  counts.set(leaving, remaining);
}
// counts.size is now the number of different items inside the window
```

### Template 5: counting windows

```js
let total = 0;
for (let right = 0; right < items.length; right += 1) {
  // let items[right] enter, then shrink while the rule is broken
  total += right - left + 1; // every valid window that ends at right
}
```

Why `right - left + 1`: if `[left, right]` is valid and the rule only gets easier as the window shrinks, then `[left + 1, right]`, `[left + 2, right]`, down to `[right, right]` are valid too. That is one valid window for each start from `left` to `right`. For "exactly `k`" counts, compute `atMost(k) - atMost(k - 1)`: the windows with at most `k` that are not already counted with at most `k - 1` are those with exactly `k`.

### Rules of the pattern, with reasons

1. **Say what `left`, `right` and the state mean, in a comment.** Future you will need it.
2. **The right edge moves once per outer pass, and the left edge only moves forward.** That is what keeps the total work O(n).
3. **Entering and leaving mirror each other.** Write the "enter" lines first, then the "leave" lines as their exact opposite.
4. **Shrink with `while`, not `if`.** One new item can force several old items out.
5. **Record at the right moment.** Longest: after the shrinking loop (the window is valid then). Shortest: inside the shrinking loop (valid only while the goal holds).
6. **Size is `right - left + 1`, and an empty window has size 0** (`left` is then `right + 1`).
7. **Guard the fixed window.** If `windowSize` is 0, negative or longer than the data, return early with what the problem says (often `null` or `0`).
8. **Maps:** a missing key reads as `undefined`, so use `|| 0` when counting up. If you read `counts.size` as "different items", delete a key when its count reaches 0, or the size never goes down.
9. **Check the precondition.** The rule must be monotonic, and for sum rules the numbers must be non-negative.
10. **State complexity honestly.** Time is O(n), because every index enters once and leaves at most once. Auxiliary space is O(1) for a numeric state and O(d) for a `Map` with `d` different keys.

## E. Code examples

### Example 1: The largest total of `k` neighbours (fixed window)

**The problem in words.** Given a list of numbers and a window size, return the largest total of any block of that many neighbouring numbers, or `null` if no block of that size exists.

**The plan.**

```text
if windowSize is 0, negative or longer than the list: return null
windowSum = total of the first windowSize numbers; best = windowSum
for each right from windowSize to the last index:
    add numbers[right], subtract numbers[right - windowSize]
    best = the larger of best and windowSum
return best
```

**The code and its verified output.**

```js
function maxSumOfWindow(numbers, windowSize) {
  if (windowSize <= 0 || windowSize > numbers.length) {
    return null;
  }
  let windowSum = 0;
  for (let index = 0; index < windowSize; index += 1) {
    windowSum += numbers[index];
  }
  let best = windowSum;
  for (let right = windowSize; right < numbers.length; right += 1) {
    windowSum += numbers[right];
    windowSum -= numbers[right - windowSize];
    if (windowSum > best) {
      best = windowSum;
    }
  }
  return best;
}

console.log(maxSumOfWindow([2, 1, 5, 1, 3, 2], 3));
console.log(maxSumOfWindow([4, -2, -3, 6], 2));
console.log(maxSumOfWindow([5], 1));
console.log(maxSumOfWindow([1, 2], 3));
```

```output
9
3
5
null
```

**Line by line.**

1. The `if` at the top returns `null` when no block of that size exists.
2. The first `for` loop adds the first window from scratch. It is the only time a whole window is added.
3. In the second loop, `windowSum += numbers[right]` adds the entering item and `windowSum -= numbers[right - windowSize]` subtracts the leaving item.
4. `best` keeps the largest total seen.
5. The four calls test a normal list, negative numbers (allowed for fixed windows), a window as large as the list, and a window that is too big.

### Example 2: The longest run within a budget (variable window, longest)

**The problem in words.** A phone plan lets you spend at most `budget` data units. You know the daily use for each day, all zero or more. Find the length of the longest run of **consecutive days** whose total use stays within the budget.

**The plan.**

```text
left = 0, runTotal = 0, longest = 0
for each right from 0 to the last index:
    add dailyCosts[right] to runTotal                (expand)
    while runTotal is over the budget:
        subtract dailyCosts[left]; left moves forward  (shrink)
    longest = the larger of longest and the window size
return longest
```

**The code and its verified output.**

```js
function longestRunWithinBudget(dailyCosts, budget) {
  let left = 0;
  let runTotal = 0;
  let longest = 0;

  for (let right = 0; right < dailyCosts.length; right += 1) {
    runTotal += dailyCosts[right];
    while (runTotal > budget) {
      runTotal -= dailyCosts[left];
      left += 1;
    }
    const size = right - left + 1;
    if (size > longest) {
      longest = size;
    }
  }
  return longest;
}

console.log(longestRunWithinBudget([3, 1, 2, 7, 4, 2, 1, 1, 5], 8));
console.log(longestRunWithinBudget([9, 9], 5));
console.log(longestRunWithinBudget([], 5));
console.log(longestRunWithinBudget([0, 0, 0], 0));
```

```output
4
0
0
3
```

**Line by line.**

1. `left`, `runTotal` and `longest` are the left edge, the state and the answer.
2. `runTotal += dailyCosts[right]` expands the window.
3. `while (runTotal > budget)` shrinks until the rule holds. It is a `while` because one expensive day may force several cheap days out. Each removal undoes its effect on the state before `left` moves.
4. The window is valid here, so `size` is measured. A day that is over budget on its own is removed again at once, which leaves size 0.
5. The calls test a normal list (the best run is `4, 2, 1, 1`), a day that is too expensive on its own, an empty list and days that cost nothing.

### Example 3: The shortest run that reaches a target (variable window, shortest)

**The problem in words.** All numbers are positive. Find the length of the **shortest** run of neighbours whose total is at least `target` (a positive number). Return 0 if no run reaches it.

**The plan.**

```text
left = 0, runTotal = 0, shortest = Infinity
for each right:
    add numbers[right]
    while runTotal >= target:
        shortest = the smaller of shortest and the window size
        subtract numbers[left]; left moves forward
return 0 if shortest is still Infinity, otherwise shortest
```

**The code and its verified output.**

```js
function shortestRunReaching(numbers, target) {
  let left = 0;
  let runTotal = 0;
  let shortest = Infinity;

  for (let right = 0; right < numbers.length; right += 1) {
    runTotal += numbers[right];
    while (runTotal >= target) {
      shortest = Math.min(shortest, right - left + 1);
      runTotal -= numbers[left];
      left += 1;
    }
  }
  return shortest === Infinity ? 0 : shortest;
}

console.log(shortestRunReaching([2, 3, 1, 2, 4, 3], 7));
console.log(shortestRunReaching([1, 1, 1], 10));
console.log(shortestRunReaching([8], 7));
```

```output
2
0
1
```

**Line by line.**

1. `shortest` starts at `Infinity`, which is larger than any real window, so the first valid window replaces it.
2. `while (runTotal >= target)` runs while the goal is met. We record **inside** it, because the window is valid only while the loop runs.
3. After recording, the oldest item leaves. If the goal still holds, the loop records the smaller window too.
4. `Infinity` at the end means no window reached the target, so the function returns 0.
5. The calls test a normal list (the best run is `4, 3`), an unreachable target and a single item that reaches the target.

### Example 4: The longest substring with no repeated letter (frequency `Map`)

**The problem in words.** Return the length of the longest substring of `text` in which no character appears twice.

**The plan.**

```text
counts = empty Map, left = 0, longest = 0
for each right:
    add text[right] to counts
    while the count of text[right] is more than 1:   (the new letter is a repeat)
        take text[left] out of counts; left moves forward
    longest = the larger of longest and the window size
return longest
```

**The code and its verified output.**

```js
function longestUniqueSubstring(text) {
  const counts = new Map();
  let left = 0;
  let longest = 0;

  for (let right = 0; right < text.length; right += 1) {
    const incoming = text[right];
    counts.set(incoming, (counts.get(incoming) || 0) + 1);

    while (counts.get(incoming) > 1) {
      const leaving = text[left];
      counts.set(leaving, counts.get(leaving) - 1);
      left += 1;
    }
    longest = Math.max(longest, right - left + 1);
  }
  return longest;
}

console.log(longestUniqueSubstring('abcabcbb'));
console.log(longestUniqueSubstring('pwwkew'));
console.log(longestUniqueSubstring('bbbbb'));
console.log(longestUniqueSubstring(''));
```

```output
3
3
1
0
```

**Line by line.**

1. `counts` is the state: how many times each character appears in the window.
2. Entering: `(counts.get(incoming) || 0) + 1` starts a never-seen character at 0 before adding 1.
3. `while (counts.get(incoming) > 1)` means the new character is a repeat, so the rule is broken. Only the new character can be the repeat, because the window was valid before it came in.
4. Leaving mirrors entering (`- 1`) and repeats until the earlier copy of the repeat is gone.
5. The window is valid now, so `longest` is updated. The calls test two normal strings, one repeated letter and the empty string.

### Example 5: Counting the work

**The problem in words.** The lesson claims that the window saves a lot of work. Let us count instead of trusting. We have 1,000 numbers and windows of size 100.

**The code and its verified output.**

```js
const length = 1000;
const windowSize = 100;

// Brute force adds up every window from scratch.
const bruteForceOperations = (length - windowSize + 1) * windowSize;
// The window builds the first window once, then does one addition and one subtraction per step.
const windowOperations = windowSize + 2 * (length - windowSize);

console.log('brute force operations:', bruteForceOperations);
console.log('window operations:', windowOperations);
console.log('about', Math.floor(bruteForceOperations / windowOperations), 'times fewer');
```

```output
brute force operations: 90100
window operations: 1900
about 47 times fewer
```

**Reading the result.** There are `1000 - 100 + 1 = 901` windows. Brute force adds 100 numbers for each, which is 90,100 operations. The window version does 100 operations for the first window and then 2 per step for the remaining 900 steps, which is 1,900. Growing the window size from 100 to 500 would make the brute-force count roughly 5 times larger, while the window count would barely change: the window cost does not depend on `k` once the first window is built.

## F. Manual dry runs

A **dry run** means executing the code by hand with a table, one row per step.

### Dry run 1: Fixed window

Input: `maxSumOfWindow([2, 1, 5, 1, 3, 2], 3)`.

| Step | right | enters | leaves | windowSum | window | best |
|---|---|---|---|---|---|---|
| first window | | | | 8 | 2, 1, 5 | 8 |
| 1 | 3 | 1 | 2 (index 0) | 8 + 1 - 2 = 7 | 1, 5, 1 | 8 |
| 2 | 4 | 3 | 1 (index 1) | 7 + 3 - 1 = 9 | 5, 1, 3 | 9 |
| 3 | 5 | 2 | 5 (index 2) | 9 + 2 - 5 = 6 | 1, 3, 2 | 9 |

The function returns 9. Three steps for six numbers, each with exactly one addition and one subtraction.

### Dry run 2: Longest run within a budget

Input: `longestRunWithinBudget([3, 1, 2, 7, 4, 2, 1, 1, 5], 8)`.

| right | enters | total after entering | shrinking | left after | total after shrinking | size | longest |
|---|---|---|---|---|---|---|---|
| 0 | 3 | 3 | none | 0 | 3 | 1 | 1 |
| 1 | 1 | 4 | none | 0 | 4 | 2 | 2 |
| 2 | 2 | 6 | none | 0 | 6 | 3 | 3 |
| 3 | 7 | 13 | remove 3, 1, 2 | 3 | 7 | 1 | 3 |
| 4 | 4 | 11 | remove 7 | 4 | 4 | 1 | 3 |
| 5 | 2 | 6 | none | 4 | 6 | 2 | 3 |
| 6 | 1 | 7 | none | 4 | 7 | 3 | 3 |
| 7 | 1 | 8 | none | 4 | 8 | 4 | 4 |
| 8 | 5 | 13 | remove 4, 2 | 6 | 7 | 3 | 4 |

The function returns 4 (the days `4, 2, 1, 1`). Row 3 shows why the shrink is a `while`: one new item removed three old ones. `right` moved 9 times and `left` 6 times in total.

### Dry run 3: Longest substring without repeats

Input: `'pwwkew'`. The column `counts` shows the non-zero counts after the shrinking.

| right | char | shrinking | left after | window | counts | longest |
|---|---|---|---|---|---|---|
| 0 | p | none | 0 | p | p1 | 1 |
| 1 | w | none | 0 | pw | p1 w1 | 2 |
| 2 | w | w is now 2, so remove p, then remove w | 2 | w | w1 | 2 |
| 3 | k | none | 2 | wk | w1 k1 | 2 |
| 4 | e | none | 2 | wke | w1 k1 e1 | 3 |
| 5 | w | w is now 2, so remove w | 3 | kew | k1 e1 w1 | 3 |

The answer is 3. At right = 2 the second `w` had to push out the first `w` and everything before it.

## G. Common mistakes

### Mistake 1: Using a variable window when numbers can be negative

**What you will see.** A shorter answer than the true one, with no error message.

```js
function longestRunWithinBudget(numbers, budget) {
  let left = 0;
  let runTotal = 0;
  let longest = 0;
  for (let right = 0; right < numbers.length; right += 1) {
    runTotal += numbers[right];
    while (runTotal > budget) {
      runTotal -= numbers[left];
      left += 1;
    }
    longest = Math.max(longest, right - left + 1);
  }
  return longest;
}

// The whole list adds up to 5 - 4 + 1 = 2, so all 3 items fit a budget of 2.
console.log(longestRunWithinBudget([5, -4, 1], 2));
```

```output
2
```

**Why it happens.** The `5` was over budget on its own, so the window threw it away. But the next number, `-4`, would have brought the total back down. With negative numbers a longer window can be cheaper than a shorter one, so the discard argument from section C.6 fails.

**How to fix it.** Do not use this pattern. Try every start with a running total (O(n²)), or use prefix sums with a hash map (the next topic).

### Mistake 2: Measuring the window size without the `+ 1`

**What you will see.** An answer that is always one too small.

```js
function longestRunWrongSize(dailyCosts, budget) {
  let left = 0;
  let runTotal = 0;
  let longest = 0;
  for (let right = 0; right < dailyCosts.length; right += 1) {
    runTotal += dailyCosts[right];
    while (runTotal > budget) {
      runTotal -= dailyCosts[left];
      left += 1;
    }
    const size = right - left; // wrong: misses the item at index left
    if (size > longest) {
      longest = size;
    }
  }
  return longest;
}

console.log(longestRunWrongSize([3, 1, 2, 7, 4, 2, 1, 1, 5], 8));
```

```output
3
```

**Why it happens.** The edges are inclusive. Indexes 4 to 7 hold four items, but `7 - 4` is 3. Subtracting two positions counts the gaps between items, not the items.

**How to fix it.** Always write `right - left + 1`. Test with a window of size 1: `right === left` must give 1.

### Mistake 3: Shrinking with `if` instead of `while`

**What you will see.** A window that is too long or a record that misses shorter windows.

```js
function shortestRunWithIf(numbers, target) {
  let left = 0;
  let runTotal = 0;
  let shortest = Infinity;
  for (let right = 0; right < numbers.length; right += 1) {
    runTotal += numbers[right];
    if (runTotal >= target) {
      // wrong: removes only one item per step
      shortest = Math.min(shortest, right - left + 1);
      runTotal -= numbers[left];
      left += 1;
    }
  }
  return shortest === Infinity ? 0 : shortest;
}

console.log(shortestRunWithIf([2, 3, 1, 2, 4, 3], 7));
```

```output
4
```

**Why it happens.** After removing one item the window may still meet the goal, and a shorter valid window may exist. With `if` the code moves on to the next `right` without ever recording it. (The correct answer is 2, from `4, 3`.)

**How to fix it.** Use `while`. A new item can make several old items unnecessary, and the loop must keep going until the rule is settled.

### Mistake 4: Counting up a `Map` key that does not exist yet

**What you will see.** The value `NaN` ("not a number") in the counts.

```js
const counts = new Map();
counts.set('a', counts.get('a') + 1); // wrong: the key 'a' is not there yet
console.log(counts);
```

```output
Map(1) { 'a' => NaN }
```

**Why it happens.** `counts.get('a')` returns `undefined` for a missing key, and `undefined + 1` is `NaN`. Every later comparison with `NaN` is false, so rules such as `counts.get(x) > 1` silently stop working.

**How to fix it.** Start from zero when the key is missing: `(counts.get(key) || 0) + 1`.

### Mistake 5: Recording the best before the window is valid

**What you will see.** An answer that is too big, even for inputs where nothing fits.

```js
function longestRecordEarly(dailyCosts, budget) {
  let left = 0;
  let runTotal = 0;
  let longest = 0;
  for (let right = 0; right < dailyCosts.length; right += 1) {
    runTotal += dailyCosts[right];
    longest = Math.max(longest, right - left + 1); // wrong: the window may be over budget
    while (runTotal > budget) {
      runTotal -= dailyCosts[left];
      left += 1;
    }
  }
  return longest;
}

console.log(longestRecordEarly([3, 1, 2, 7, 4, 2, 1, 1, 5], 8));
console.log(longestRecordEarly([9, 9], 5));
```

```output
5
1
```

**Why it happens.** Right after expanding, the window may still break the rule. Measuring it then counts an invalid window. The correct answers are 4 and 0.

**How to fix it.** For the longest flavour, measure **after** the shrinking loop. For the shortest flavour, measure **inside** the loop that runs while the goal holds.

### Mistake 6: Leaving zero counts in the `Map` when you use `size`

**What you will see.** The program never finishes.

```text
// "longest part with at most 2 different letters"
while (counts.size > 2) {
  counts.set(text[left], counts.get(text[left]) - 1); // count becomes 0, but the key stays
  left += 1;
}
```

**Why it happens.** A key with count 0 is still a key, so `counts.size` never goes down. The loop keeps moving `left` past the end of the text, reading `undefined`, and never stops.

**How to fix it.** When the count reaches 0, remove the key: `counts.delete(text[left])` (Template 4). Alternatively keep a separate `distinct` counter.

## H. Guided exercises

### Guided exercise 1: Predict the window totals

For `[4, 1, 3, 6, 2, 5]` and a window of size 3, write down the total of every window with "add one, drop one", and say where the best window starts.

<details><summary>Check your answer</summary>

The first window `4, 1, 3` totals 8. Then `8 + 6 - 4 = 10`, then `10 + 2 - 1 = 11`, then `11 + 5 - 3 = 13`. There are `6 - 3 + 1 = 4` windows. The best total is 13, from `6, 2, 5`, which starts at index 3.

</details>

### Guided exercise 2: Fill in the window that counts zeros

This function should return the length of the longest run in a list of `0` and `1` that contains **at most one zero**. Fill in the three blanks marked `___`.

```text
function longestOnesWithOneZero(bits) {
  let left = 0;
  let zeros = 0;
  let longest = 0;
  for (let right = 0; right < bits.length; right += 1) {
    if (bits[right] === 0) {
      ___;
    }
    while (zeros > 1) {
      if (bits[left] === 0) {
        ___;
      }
      left += 1;
    }
    longest = ___;
  }
  return longest;
}
```

<details><summary>Check your answer</summary>

The blanks are `zeros += 1` (a zero enters), `zeros -= 1` (a zero leaves, the exact mirror) and `Math.max(longest, right - left + 1)`. For `[1, 1, 0, 1, 1, 0, 1]` the answer is 5 (the run `1, 1, 0, 1, 1`); for `[0, 0]` it is 1; for an empty list it is 0.

</details>

### Guided exercise 3: Does a sliding window fit?

For each statement, answer "sliding window" (which kind) or "something else" (what).

1. "Find the largest total of any 7 consecutive days."
2. "Find the longest stretch of consecutive items whose total is at most 10, where items can be negative."
3. "Find the longest substring with at most two different letters."
4. "Given a sorted list, find two numbers that add up to a target."
5. "Report the largest value inside every block of 3 consecutive numbers."
6. "Choose any items, not necessarily neighbours, with total at most 10, and maximise how many you choose."

<details><summary>Check your answer</summary>

1. Sliding window, fixed size 7.
2. Something else: negative numbers leave no safe discard, so use prefix sums (the next topic).
3. Sliding window, variable, longest, with a frequency `Map` (invalid when the `Map` has three keys).
4. Something else: two pointers. The indexes mean two candidate elements and what lies between them does not matter.
5. Fixed windows, but the state is a maximum, which cannot be mirrored in O(1). For 3 numbers just compare them; for large blocks use the monotonic deque (later topic).
6. Something else: the items need not be neighbours. Sorting and taking the smallest first is the idea.

</details>

### Guided exercise 4: Count the pointer moves

For `longestRunWithinBudget` (Example 2), how many times does `left += 1` run in total for `[1, 2, 3, 4]` with budget 100? And for `[9, 9, 9, 9]` with budget 5?

<details><summary>Check your answer</summary>

For `[1, 2, 3, 4]` the total never exceeds the budget, so `left` never moves (0 moves; `right` moves 4 times). For `[9, 9, 9, 9]` every item is removed straight after it enters, so `left` moves 4 times. In every case `left` moves at most `n` times in total, because it only moves forward and cannot pass the end. With the `n` moves of `right`, the whole run costs at most `2n` moves: O(n), although a `while` sits inside a `for`.

</details>

## I. Practice problems

Now it is your turn. The file [problems.md](./problems.md) holds 50 problems that move from listing and summing windows to classic interview questions, followed by full solutions with dry runs and complexity notes. From problem 21 on, the solutions show the brute-force idea first and then an `#### Improved approach` with a sliding window.

Suggested pacing:

1. Attempt problems 1 to 10 directly after this lesson. Write each dry run on paper before you code.
2. Re-read section G (common mistakes), then attempt 11 to 20.
3. For 21 to 30, write the brute-force version first, then improve it.
4. For 31 to 40, name the shape (fixed or variable, longest or shortest, which state) before you write any code.
5. Treat 41 to 50 as interview practice: for every shrink, say out loud why it is safe.
6. Do not open a solution until you have attempted the problem. Compare your approach with the written one afterwards.

## J. Mastery checklist

- [ ] I can explain why a window update is "add the entering item, drop the leaving item" and why it costs O(1).
- [ ] I can write the fixed-size template from memory, including the first window and the index of the leaving item.
- [ ] I can write the longest-window and shortest-window templates and say where each records its answer.
- [ ] I can explain why a `while` inside a `for` is still O(n) for a sliding window.
- [ ] I can name at least four signals in a statement that point to a sliding window.
- [ ] I can name at least four situations where a sliding window does not apply, including negative numbers with a sum rule.
- [ ] I can keep a frequency `Map` as the window state and keep its `size` correct by deleting keys whose count reaches 0.
- [ ] I can explain how a sliding window differs from two pointers using "do I care about what lies between the indexes?".
- [ ] I can trace a window algorithm by hand with a table, one row per step.
- [ ] I can state the time and auxiliary space of a window solution, and say what `n`, `k` and the number of different keys mean.

## K. Revision

### Recap

A sliding window answers questions about contiguous stretches by keeping two edges and a small state that summarises what lies between them. A fixed-size window adds the entering item and drops the leaving item. A variable-size window expands the right edge and shrinks the left edge, recording the longest valid window after shrinking, or the shortest valid window while shrinking. It works because the rule is monotonic, so a start position that has failed can never succeed later, and every index enters once and leaves at most once: O(n). With negative numbers, items that need not be neighbours, or a state that cannot be undone in O(1), another pattern fits better.

### Rules to remember

- A window is contiguous, and its size is `right - left + 1`.
- Fixed window: build the first window once, then add `items[right]` and drop `items[right - k]`.
- Variable window: `right` expands once per pass, `left` only moves forward, and shrinking uses `while`.
- Longest: record after shrinking. Shortest: record while shrinking.
- Entering and leaving mirror each other and cost O(1).
- Sum rules need non-negative numbers. Maximum or minimum inside the window needs a deque (later topic).
- Delete a `Map` key when its count reaches 0 if you read `size`.
- Counting valid windows: add `right - left + 1` at each step. "Exactly `k`" is "at most `k`" minus "at most `k - 1`".
- Time is O(n). Auxiliary space is O(1) for a number state and O(d) for a `Map` with `d` different keys.

### Self-test

1. Why does a fixed-size window update cost O(1) however large the window is?

<details><summary>Answer</summary>

Between two neighbouring windows only two items change: one enters and one leaves. The new total is the old total plus the entering item minus the leaving item: two operations, whatever the window size.

</details>

2. In a variable window for "longest run with total at most a budget", where do you record the size, and why there?

<details><summary>Answer</summary>

After the shrinking loop. Right after the new item enters, the window may be over budget and invalid. Only after shrinking until the rule holds is it a valid candidate.

</details>

3. A `for` loop with a `while` inside looks like O(n²). Why is the sliding window O(n)?

<details><summary>Answer</summary>

`right` moves `n` times in total, and `left` only moves forward and cannot pass the end, so it moves at most `n` times in total. Every index enters once and leaves at most once: at most `2n` moves.

</details>

4. Why does a sliding window fail for "longest run with total at most 10" when numbers can be negative?

<details><summary>Answer</summary>

With negative numbers, adding an item can lower the total and removing one can raise it. Discarding the left item is no longer safe, because a later negative number could have brought the total back within the limit. The one-direction (monotonic) behaviour that justifies shrinking is gone.

</details>

5. What is the difference between the indexes of a two-pointer solution and the edges of a sliding window?

<details><summary>Answer</summary>

In two pointers the indexes stand for two candidate elements (a pair, palindrome ends, a reader and a writer) and moves discard single elements because of sorted or symmetric order. In a sliding window the indexes are the edges of a stretch and a state summarises everything between them. If the answer depends on what lies between the indexes, it is a window.

</details>

**Previous:** [Two Pointers](../02-two-pointers/lesson.md) · **Next:** [Prefix Sums](../04-prefix-sums/lesson.md)
