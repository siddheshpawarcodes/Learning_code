# Intervals and Merging

> **Phase 7 · Topic 14 of 16 · Level 3 · Estimated time: 10 hours**
> **Prerequisites:** [Dynamic Programming: Tabulation (Bottom-Up)](../../07-problem-solving-patterns/13-dp-tabulation/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Open any calendar app. You see blocks: a meeting from 9 to 10, a dentist visit from 9:30 to 10:30, lunch from 12 to 13. The app must tell you which blocks clash, where you are free, and whether a new booking fits. Each block is an **interval**: a stretch of a number line with a start and an end.

Intervals appear far beyond calendars:

- **Scheduling.** Meeting rooms, hotel stays, shuttle trips, machine jobs. "How many rooms do we need?" and "which bookings clash?" are interval questions.
- **Ranges of data.** Log files covering minutes 10 to 40, IP address ranges, version ranges (`1.2` to `1.9`), pages already downloaded in a file.
- **Painting and coverage.** Which parts of a fence are painted after many brush strokes? Which parts of a road are lit?
- **Computing.** Memory blocks that are free or used, time ranges in a database query, and text selections in an editor.

In DSA (data structures and algorithms), intervals are a small pattern with a big payoff. Nearly every problem begins with the same move, **sort by start**, and after that the work is a single left-to-right pass. This topic builds on sorting, greedy choices and prefix sums, so we will lean on them and say where they appear.

## B. Prerequisites

- Arrays of arrays (a list of `[start, end]` pairs), indexing, and `length`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md) and [Matrices and Two-Dimensional Arrays](../../03-javascript-for-dsa/08-matrices-and-2d-arrays/lesson.md).
- Sorting with a comparator, and the fact that `sort` changes the array it is called on: [Sorting Basics](../../03-javascript-for-dsa/03-sorting-basics/lesson.md) and [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Sorting as a way to make a problem easier: [Sorting as a Problem-Solving Tool](../../06-searching-and-sorting/08-sorting-based-problem-solving/lesson.md).
- One pointer per sorted list: [Two Pointers](../../07-problem-solving-patterns/02-two-pointers/lesson.md).
- Running totals and difference arrays: [Prefix Sums](../../07-problem-solving-patterns/04-prefix-sums/lesson.md).
- Always keep the choice that leaves the most room: [Greedy Algorithms](../../07-problem-solving-patterns/09-greedy-algorithms/lesson.md).
- A min-heap that gives the smallest value fast: [Heaps and Priority Queues](../../05-data-structures/09-heaps-and-priority-queues/lesson.md).
- Tracing code by hand in a table: [Pseudocode and Dry Runs](../../02-logic-building/01-pseudocode-and-dry-runs/lesson.md).

## C. Explanation from zero

### C.1 What an interval is

An **interval** is a pair `[start, end]` meaning "from `start` up to `end`". In JavaScript we store it as a two-item array, so `[9, 10]` is "from 9 to 10". A list of intervals is an array of those arrays: `[[9, 10], [12, 13]]`.

The numbers can be hours, days, seconds, positions in a file or anything you can put on a line. We assume `start <= end` unless a problem says otherwise.

### C.2 Do the ends belong to the interval? (the most important decision)

Take two meetings: `[9, 10]` and `[10, 11]`. They meet at the moment 10. Do they clash? It depends on the **convention** (the agreed rule), and you must pick one before writing any code.

- **Closed** interval: both ends belong to it. `[9, 10]` holds 9, 10 and everything between. Then the two meetings above **do** overlap, at the single moment 10. Natural for whole numbers such as days: a hotel stay "day 3 to day 5" occupies three days.
- **Half-open** interval: the start belongs, the end does not. `[9, 10)` holds 9 up to, but not including, 10. The two meetings do **not** overlap: one ends exactly when the next begins. Natural for clocks: a room is free again the moment a meeting ends.

The lesson and problems always state the rule. The overlap tests are:

```text
closed:     a and b overlap  when  a.start <= b.end   and  b.start <= a.end
half-open:  a and b overlap  when  a.start <  b.end   and  b.start <  a.end
```

Read the second test in plain English: "a starts before b ends, and b starts before a ends". If either is false, one interval lies completely before the other.

A last piece of vocabulary: two intervals **overlap** when they share at least one point, and one **covers** another when it contains it completely (`[1, 10]` covers `[3, 4]`). Overlap and covering are different, and several problems depend on the difference.

### C.3 The one move: sort by start

Imagine a pile of paper strips, each marking a stretch on a ruler. Unsorted, any strip may overlap any other, so you would compare every pair. Lay the strips down in order of their left edge and something useful happens:

> If a strip does not overlap the strip just before it (after merging), it cannot overlap anything earlier either.

Why? Everything earlier starts at or before it, and the merged block you are holding already reaches as far right as any of them. If the new strip begins beyond that reach, it begins beyond all of them. So one look backwards (at the **last block** only) is enough. Sorting costs O(n log n) and turns an O(n²) pair check into one pass.

### C.4 The shapes of interval problems

Almost every problem in this topic is one of these shapes:

| Shape | Question it answers | Core move |
|---|---|---|
| **Merge** | "Combine everything that overlaps" | sort by start, extend the last block or open a new one |
| **Gaps** | "Where is time free?" | merge, then look at the spaces between blocks |
| **Insert** | "Add one interval to a sorted, disjoint list" | copy the ones before, absorb the overlapping ones, copy the rest |
| **Intersect** | "Where do two schedules agree?" | one pointer per list, take the overlap, drop the one that ends first |
| **Sweep line** | "How many are active at once?" | turn each interval into +1 at start and -1 at end, sort the events, run a counter |
| **Heap of end times** | "Which room frees up first?" | keep the end times of busy rooms in a min-heap |
| **Greedy by end** | "Fewest removals / fewest points to hit all" | sort by end, keep what finishes earliest |
| **Difference array** | "How many bookings cover each day?" | +1 at start, -1 just after end, prefix sum |

**Analogy for a sweep line.** Stand at the door of a shop and write down +1 whenever someone enters and -1 whenever someone leaves, in order of time. The running total is the number of people inside right now, and the largest total is the busiest moment. You never need to compare two customers with each other.

### C.5 Words we will use

- **Disjoint:** no two intervals overlap. A merged list is always sorted and disjoint.
- **Block:** one interval of a merged result.
- **Gap (free slot):** the space between the end of one block and the start of the next.
- **Event:** a point on the timeline where something starts or ends, used by sweep lines.
- **Sweep line:** moving a vertical line from left to right across the timeline, updating state at each event.
- **Offline / online:** offline means all inputs are known first, so you may sort them; online means they arrive one at a time and you must update after each.

### C.6 Recognition table

| Signal in the statement | Likely tool |
|---|---|
| "merge overlapping", "union", "total covered time" | sort by start + merge |
| "free time", "gaps", "missing ranges" | merge + gaps |
| "insert into a sorted list of intervals" | insert template |
| "common availability", "overlap of two lists" | two-list intersection |
| "how many at the same time", "rooms needed", "peak" | sweep line or heap |
| "assign to the first free room" | heap of end times |
| "minimum removals / arrows / points" | greedy, sort by end |
| "add k to every position from l to r" | difference array |
| "book a new event if it fits" | scan a list (small) or a sorted structure |

**When it does not apply:** if the question is about points, not stretches (two pointers), about windows of fixed size (sliding window), or about choosing items with different weights where taking a clash can pay off, intervals may need dynamic programming instead. Segment trees, which answer range questions on changing data, are not covered here.

## D. Syntax and rules

There is no new syntax. We use arrays of two-item arrays, `sort` with a comparator, and index loops.

### Template 1: sort, then merge

```text
sorted = copy of intervals, sorted by start
merged = []
for each interval in sorted:
    last = final block of merged (or none)
    if last exists and interval.start <= last.end:   // closed rule
        last.end = max(last.end, interval.end)
    else:
        push a new block [interval.start, interval.end]
```

### Template 2: gaps from a merged list

```text
cursor = dayStart
for each block in merged:
    if block.start > cursor: record gap [cursor, block.start]
    cursor = max(cursor, block.end)
if cursor < dayEnd: record gap [cursor, dayEnd]
```

### Template 3: insert into a sorted, disjoint list

```text
copy blocks that end before newcomer.start
while block.start <= newcomer.end: absorb it (min of starts, max of ends)
push the newcomer
copy the remaining blocks
```

### Template 4: intersect two sorted, disjoint lists

```text
i = 0, j = 0
while both lists have items:
    low = max(starts), high = min(ends)
    if low <= high: record [low, high]
    advance the pointer whose interval ends first
```

### Template 5: sweep line

```text
events = for each interval: (start, +1) and (end, -1)
sort by time; at equal times put -1 before +1 (half-open rule)
running = 0, peak = 0
for each event: running += delta; peak = max(peak, running)
```

### Template 6: heap of end times (rooms)

```text
sort meetings by start
heap = end times of rooms in use
for each meeting:
    if heap is not empty and heap.min <= meeting.start: pop it   // that room is free again
    push meeting.end
answer = largest heap size seen (or the final size)
```

### Rules, with reasons

1. **Decide closed or half-open first.** It changes `<=` into `<` and changes answers on touching intervals.
2. **Sort a copy** (`intervals.slice().sort(...)`). `sort` mutates, and callers do not expect their list to be reordered.
3. **When merging, extend with `Math.max`.** A later interval may lie entirely inside the open block and end earlier than it.
4. **Merge and sweep sort by start; greedy removals sort by end.** Different goals need different orders (section G).
5. **Sort comparators subtract**: `(a, b) => a[0] - b[0]`. The default sort compares text and puts 10 before 9.
6. **Do not change the caller's interval arrays.** When you start a block with `[start, end]`, you make a fresh array, so extending it later is safe.
7. **State what `n` is** (number of intervals) in the complexity. Sorting dominates: O(n log n) time.

## E. Code examples

### Example 1: Merge overlapping meetings

**Problem.** Given meetings as `[start, end]` pairs in any order, return the smallest list of non-overlapping blocks covering the same time. Touching meetings merge (closed rule).

**Plan.** Sort a copy by start. Walk the list. If the next meeting starts at or before the end of the last block, stretch that block with `Math.max`. Otherwise open a new block.

```js
function mergeIntervals(intervals) {
  const sorted = intervals.slice().sort((a, b) => a[0] - b[0]);
  const merged = [];
  for (let i = 0; i < sorted.length; i += 1) {
    const start = sorted[i][0];
    const end = sorted[i][1];
    const last = merged[merged.length - 1];
    if (last !== undefined && start <= last[1]) {
      last[1] = Math.max(last[1], end);
    } else {
      merged.push([start, end]);
    }
  }
  return merged;
}

console.log(JSON.stringify(mergeIntervals([[8, 10], [1, 3], [2, 6], [15, 18], [6, 7]])));
```

```output
[[1,7],[8,10],[15,18]]
```

**Line by line.**

1. `intervals.slice().sort(...)` copies the list, then orders the copy by start.
2. `merged` collects the finished blocks.
3. `start` and `end` give the current interval readable names.
4. `last` is the final block, or `undefined` when `merged` is still empty.
5. `start <= last[1]` is the closed overlap test against the block we hold.
6. `Math.max(last[1], end)` stretches the block and never shrinks it.
7. The `else` branch pushes a brand-new array, so extending it later never touches the caller's data.

**Complexity.** Time O(n log n) for the sort plus O(n) for the pass. Auxiliary space O(n) for the copy and result (the result can hold all n blocks).

### Example 2: Overlaps of two schedules

**Problem.** Two people each have a sorted list of busy intervals with no overlaps inside a list. Return every interval where both are busy.

**Plan.** Keep one pointer per list. The overlap of two intervals is `[max of starts, min of ends]`, which exists only when that start is not past that end. Then move past whichever interval ends first, because it cannot overlap anything later in the other list.

```js
function intersectLists(first, second) {
  const common = [];
  let i = 0;
  let j = 0;
  while (i < first.length && j < second.length) {
    const low = Math.max(first[i][0], second[j][0]);
    const high = Math.min(first[i][1], second[j][1]);
    if (low <= high) {
      common.push([low, high]);
    }
    if (first[i][1] < second[j][1]) {
      i += 1;
    } else {
      j += 1;
    }
  }
  return common;
}

const alice = [[0, 2], [5, 10], [13, 23]];
const bob = [[1, 5], [8, 12], [15, 24]];
console.log(JSON.stringify(intersectLists(alice, bob)));
```

```output
[[1,2],[5,5],[8,10],[15,23]]
```

**Line by line.**

1. `i` and `j` are the two list positions.
2. The `while` stops when either list is used up: no more overlaps are possible.
3. `low` is the later start and `high` is the earlier end: the shared stretch.
4. `low <= high` keeps real overlaps (a single shared moment such as `[5, 5]` counts under the closed rule).
5. The interval that ends first is finished, so its pointer moves. Ties move `j`; the next round discards the other.

**Complexity.** O(n + m) time for lists of lengths n and m, O(1) auxiliary space besides the answer.

### Example 3: How many rooms? A sweep line

**Problem.** Meetings are half-open: one ending at 10 and one starting at 10 may share a room. Return the largest number of meetings happening at the same moment, which is the number of rooms needed.

**Plan.** Make an event `[time, +1]` for each start and `[time, -1]` for each end. Sort by time, with ends before starts at equal times. Keep a running counter and remember its peak.

```js
function mostAtOnce(intervals) {
  const events = [];
  for (let i = 0; i < intervals.length; i += 1) {
    events.push([intervals[i][0], 1]);
    events.push([intervals[i][1], -1]);
  }
  events.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  let running = 0;
  let peak = 0;
  for (let i = 0; i < events.length; i += 1) {
    running += events[i][1];
    peak = Math.max(peak, running);
  }
  return peak;
}

console.log(mostAtOnce([[0, 30], [5, 10], [15, 20]]));
console.log(mostAtOnce([[1, 5], [5, 9]]));
```

```output
2
1
```

**Line by line.**

1. Each interval adds two events: +1 when it starts, -1 when it ends.
2. `a[0] - b[0] || a[1] - b[1]` sorts by time first. When times are equal the first difference is `0`, which is falsy, so the second difference runs and puts `-1` before `+1`.
3. `running` is the number of meetings active right now.
4. `peak` records the highest value `running` ever reached.
5. The second call shows the tie rule: `[1, 5]` ends at the instant `[5, 9]` starts, so one room is enough.

**Complexity.** O(n log n) time (2n events sorted), O(n) space for the events.

### Example 4: Fewest removals so nothing overlaps

**Problem.** Return the fewest intervals to remove so the rest do not overlap (touching is fine).

**Plan.** This is the greedy idea from the greedy topic. Sort by **end**. Keep an interval when it starts at or after the end of the last kept one; otherwise remove it. Finishing earliest leaves the most room for the rest.

```js
function fewestRemovals(intervals) {
  const sorted = intervals.slice().sort((a, b) => a[1] - b[1]);
  let lastEnd = -Infinity;
  let removed = 0;
  for (let i = 0; i < sorted.length; i += 1) {
    if (sorted[i][0] >= lastEnd) {
      lastEnd = sorted[i][1];
    } else {
      removed += 1;
    }
  }
  return removed;
}

console.log(fewestRemovals([[1, 2], [2, 3], [3, 4], [1, 3]]));
```

```output
1
```

**Line by line.**

1. Sorting by `a[1] - b[1]` puts the earliest finishers first.
2. `lastEnd` starts at `-Infinity` so the first interval is always kept.
3. `sorted[i][0] >= lastEnd` is the half-open "does not clash" test.
4. A kept interval moves `lastEnd` forward; a clashing one adds to `removed`.

**Complexity.** O(n log n) time, O(n) auxiliary space for the copy.

## F. Manual dry runs

### Dry run 1: Merge

Input `[[8, 10], [1, 3], [2, 6], [15, 18], [6, 7]]`. After sorting by start: `[1,3] [2,6] [6,7] [8,10] [15,18]`.

| Step | interval | last block before | start <= last end? | action | merged after |
|---|---|---|---|---|---|
| 1 | [1,3] | none | n/a | new block | [1,3] |
| 2 | [2,6] | [1,3] | 2 <= 3 yes | end = max(3,6) = 6 | [1,6] |
| 3 | [6,7] | [1,6] | 6 <= 6 yes | end = max(6,7) = 7 | [1,7] |
| 4 | [8,10] | [1,7] | 8 <= 7 no | new block | [1,7] [8,10] |
| 5 | [15,18] | [8,10] | 15 <= 10 no | new block | [1,7] [8,10] [15,18] |

Step 3 shows why touching merges under the closed rule.

### Dry run 2: Sweep line

Input `[[0, 30], [5, 10], [15, 20]]`. Sorted events: `(0,+1) (5,+1) (10,-1) (15,+1) (20,-1) (30,-1)`.

| Event | running after | peak after |
|---|---|---|
| (0, +1) | 1 | 1 |
| (5, +1) | 2 | 2 |
| (10, -1) | 1 | 2 |
| (15, +1) | 2 | 2 |
| (20, -1) | 1 | 2 |
| (30, -1) | 0 | 2 |

The answer is 2: during `[5, 10)` the first two meetings are active together.

### Dry run 3: Intersection

Input `first = [[0,2],[5,10]]`, `second = [[1,5],[8,12]]`.

| Step | i | j | low | high | overlap? | pointer moved |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | max(0,1)=1 | min(2,5)=2 | [1,2] | i (2 < 5) |
| 2 | 1 | 0 | max(5,1)=5 | min(10,5)=5 | [5,5] | j (10 < 5 is false) |
| 3 | 1 | 1 | max(5,8)=8 | min(10,12)=10 | [8,10] | i (10 < 12) |
| end | 2 | 1 | | | | `i` is past the end, stop |

## G. Common mistakes

### Mistake 1: Merging without sorting

**What you will see:** `[[8, 10], [1, 3], [2, 6]]` returns three blocks instead of two.
**Why:** the "only look at the last block" argument needs sorted starts. Unsorted, `[8, 10]` is the last block when `[1, 3]` arrives, and they do not overlap, so a later `[2, 6]` that overlaps `[1, 3]` is never joined to it.
**Fix:** sort by start before the pass.

### Mistake 2: Replacing the end instead of taking the larger one

```js
// Wrong: [1, 10] followed by [2, 4] would shrink the block to [1, 4]
last[1] = end;
```

**What you will see:** blocks that become shorter than the input.
**Why:** a later interval can sit inside the block. **Fix:** `last[1] = Math.max(last[1], end)`.

### Mistake 3: Using the wrong touching rule

**What you will see:** `[1, 5]` and `[5, 9]` merge when the problem says they should not (or the opposite) and meeting-room counts are off by one.
**Why:** `<` versus `<=` encodes closed versus half-open. **Fix:** write the rule above the function, and test a touching pair on purpose.

### Mistake 4: Sorting, or changing, the caller's data

**What you will see:** the input array comes back reordered, or the input intervals' ends change after a merge.
**Why:** `sort` mutates, and pushing the original interval array into the result and then extending it edits the caller's array. **Fix:** `intervals.slice().sort(...)` and `merged.push([start, end])`.

### Mistake 5: Sorting by the wrong end

**What you will see:** removal counts are too large. Sorting by start and keeping the first interval can keep one very long interval that blocks many short ones.
**Why:** merging asks "where does the next interval start?", greedy selection asks "what leaves the most room?". **Fix:** merge, sweep and insert use start; selection and pin problems use end.

### Mistake 6: Wrong tie order in a sweep

**What you will see:** one room too many when a meeting ends exactly as another begins.
**Why:** if `+1` is processed before `-1` at the same time, the counter briefly counts both. **Fix:** sort ties with `-1` first for half-open meetings.

### Mistake 7: Off-by-one when counting length

**What you will see:** a trip `[3, 5]` reported as 2 days when the guest stays 3 days.
**Why:** `end - start` is the length of a half-open interval; a closed interval of whole days holds `end - start + 1` points. **Fix:** decide the rule first and test with a single-day interval such as `[4, 4]`.

## H. Guided exercises

### Guided exercise 1: Predict the merge

What does `mergeIntervals([[5, 6], [1, 4], [4, 5], [10, 12]])` return?

<details><summary>Check your answer</summary>

Sorted: `[1,4] [4,5] [5,6] [10,12]`. `[4,5]` starts at 4 which is `<= 4`, so the block becomes `[1,5]`. `[5,6]` starts at 5 `<= 5`, so `[1,6]`. `[10,12]` is a new block. Answer: `[[1,6],[10,12]]`.

</details>

### Guided exercise 2: Closed or half-open?

For `[1, 5]` and `[5, 9]`, say whether they overlap under each rule, and name a real situation for each.

<details><summary>Check your answer</summary>

Closed: yes, they share the point 5 (hotel days: day 5 is used by both guests). Half-open: no, `1 < 9` but `5 < 5` is false (meeting rooms: the first meeting ends as the second begins).

</details>

### Guided exercise 3: Fill in the gap code

Free time in a day `[0, 24]` with merged blocks `[[2, 4], [9, 12]]` is `[[0,2],[4,9],[12,24]]`. Which line of the gaps template records `[12, 24]`?

<details><summary>Check your answer</summary>

The last line: after the loop `cursor` is 12, and `cursor < dayEnd` (12 < 24), so `[cursor, dayEnd]` is recorded. Forgetting this line loses the trailing gap.

</details>

### Guided exercise 4: Which tool?

For each statement name the shape: (a) "total number of days with at least one booking", (b) "the most guests in the hotel on any night", (c) "fewest darts to burst all balloons laid along a wall".

<details><summary>Check your answer</summary>

(a) merge then add up block lengths (or a difference array). (b) sweep line or difference array. (c) greedy: sort by end and pin at the earliest end.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems that move from the basic overlap test to calendar classes, heaps of end times and offline queries. Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson. Always write the closed or half-open rule first.
2. Re-read section G, then attempt 11 to 20.
3. For 21 to 30, sketch the intervals on paper (a number line) before you code.
4. For 31 to 40, name the shape from the table in C.4 before you write anything.
5. Treat 41 to 50 as interview practice, and compare with a brute-force pair check when unsure.
6. Open a solution only after an honest attempt.

## J. Mastery checklist

- [ ] I can write the overlap test for closed and for half-open intervals from memory.
- [ ] I can explain why sorting by start lets the merge look only at the last block.
- [ ] I can write sort-then-merge and explain why it uses `Math.max` for the end.
- [ ] I can find the gaps between merged blocks, including the leading and trailing ones.
- [ ] I can insert an interval into a sorted, disjoint list in one pass.
- [ ] I can intersect two sorted interval lists with two pointers and say which pointer moves.
- [ ] I can count simultaneous intervals with a sweep line and explain the tie rule.
- [ ] I can say when to sort by start and when to sort by end.
- [ ] I can use a difference array to count bookings per day.
- [ ] I can state time and space for an interval solution and say what `n` is.

## K. Revision

### Recap

An interval is a `[start, end]` pair, and the first decision is whether the ends belong to it (closed) or not (half-open). Sorting by start lets a single pass merge overlaps by looking only at the last block. Gaps, insertion and two-list intersection are variations of the same left-to-right walk. A sweep line turns intervals into +1/-1 events to count what is active at once, a min-heap of end times assigns rooms, sorting by end solves greedy removal and pinning problems, and a difference array counts bookings per day.

### Rules to remember

- Choose closed or half-open before coding, and test a touching pair.
- Sort a copy by start to merge, insert, or sweep; sort by end for greedy selection.
- Extend a block with `Math.max`, never with a plain assignment.
- Sweep ties: ends before starts when touching does not overlap.
- Merged output is sorted and disjoint, so gaps are the spaces between blocks.
- Typical cost: O(n log n) time for the sort, O(n) for the pass.

### Self-test

1. Why is it enough to compare each interval with only the last merged block?

<details><summary>Answer</summary>

After sorting by start, every earlier interval starts no later than the current one, and the last block already reaches as far right as all of them. If the current interval starts beyond that reach, it starts beyond every earlier interval.

</details>

2. What does `merge` return for `[[1, 10], [2, 4]]`, and what bug appears if the end is assigned instead of maximised?

<details><summary>Answer</summary>

`[[1, 10]]`. Assigning gives `[[1, 4]]`, because the inner interval ends earlier than the block.

</details>

3. For meetings `[1, 5]` and `[5, 9]` in a room-count problem, how many rooms are needed, and which sweep tie rule gives that?

<details><summary>Answer</summary>

One room. Process the `-1` event at time 5 before the `+1` event at time 5.

</details>

4. Why does the greedy removal problem sort by end rather than by start?

<details><summary>Answer</summary>

Keeping the interval that finishes earliest leaves the most room for later ones. Sorting by start could keep one long interval that blocks many short ones.

</details>

5. A difference array has `+1` at the start day and `-1` at which index for a closed range `[l, r]`, and why?

<details><summary>Answer</summary>

At index `r + 1`, the first day after the range. The running total then drops back exactly when the booking is over, and the closed end day `r` is still counted.

</details>

**Previous:** [Dynamic Programming: Tabulation (Bottom-Up)](../13-dp-tabulation/lesson.md) · **Next:** [Matrix Traversal](../15-matrix-traversal/lesson.md)
