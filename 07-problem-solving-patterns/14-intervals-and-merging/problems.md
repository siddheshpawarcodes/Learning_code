# Intervals and Merging: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Dynamic Programming: Tabulation (Bottom-Up)](../13-dp-tabulation/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Represent intervals as `[start, end]` pairs and choose a closed or half-open convention before coding.
- Test overlap, covering and intersection of two intervals.
- Sort by start and merge overlapping intervals in one pass, then find gaps and total covered length.
- Insert an interval into a sorted list and intersect two sorted lists with two pointers.
- Count simultaneous intervals with a sweep line, and assign rooms with a heap of end times.
- Solve minimum-removal and minimum-pin problems greedily by sorting by end.
- Use difference arrays and event maps for calendar-style questions, and build small calendar classes.
- Compare a pairwise brute force with the sorted approach and state honest complexity.

## The concept in brief

An interval is a stretch `[start, end]` of a line: a meeting, a stay, a range of pages. Questions about many intervals are slow when every pair is compared (O(n²)). **Sorting by start** makes neighbours the only candidates, so one left-to-right pass answers merge, gap, insert and coverage questions in O(n log n) overall.

| Shape | Core move |
|---|---|
| Merge, gaps, total length | sort by start, extend the last block with `Math.max` |
| Insert | copy before, absorb overlapping, copy after |
| Intersect two lists | one pointer per list, drop the one that ends first |
| How many at once | sweep line of +1/-1 events, or a heap of end times |
| Fewest removals / pins | sort by end, keep what finishes first |
| Bookings per day | difference array |

## Syntax and important rules

```text
closed:     overlap when a.start <= b.end  and  b.start <= a.end    (touching counts)
half-open:  overlap when a.start <  b.end  and  b.start <  a.end    (touching is fine)
```

1. Every problem says which convention it uses. Closed is the default for whole-number days; half-open for clock times (meeting rooms).
2. Sort a copy: `intervals.slice().sort((a, b) => a[0] - b[0])`. Never change the caller's list.
3. Extend a block with `Math.max(last[1], end)`; start new blocks with a fresh `[start, end]` array.
4. Sweep ties: process an end before a start at the same time when touching is not an overlap.
5. Inputs are valid (`start <= end`) unless a problem says otherwise. Complexity: `n` is the number of intervals.
6. Solutions needing a heap define a small `MinHeap` class inside their own block.

## Worked examples

### Worked Example 1: Is the Hall Free?

**Task.** A hall has bookings (half-open, clock hours). Given a request `[start, end]`, return `true` when it clashes with none.

**By hand.** Bookings `[[9, 11], [13, 15]]`, request `[11, 13]`: it begins exactly when the first ends and ends exactly when the second begins, so it is free. Request `[10, 12]` clashes with `[9, 11]`.

**Pseudocode.**

```text
for each booking: if request.start < booking.end and booking.start < request.end: return false
return true
```

```js
function hallIsFree(bookings, request) {
  for (let i = 0; i < bookings.length; i += 1) {
    if (request[0] < bookings[i][1] && bookings[i][0] < request[1]) {
      return false;
    }
  }
  return true;
}

console.log(hallIsFree([[9, 11], [13, 15]], [11, 13]));
console.log(hallIsFree([[9, 11], [13, 15]], [10, 12]));
```

```output
true
false
```

### Worked Example 2: Earliest Meeting Slot

**Task.** Given busy blocks that are already merged and sorted (half-open) and a meeting length, return the earliest start time at or after `dayStart` for a meeting of that length that ends by `dayEnd`, or `-1`.

**By hand.** Blocks `[[9, 10], [11, 14]]`, day `[8, 18]`, length 2. Free: `[8,9]` (length 1, too short), `[10,11]` (1, too short), `[14,18]` (4, fits). Answer 14.

**Pseudocode.**

```text
cursor = dayStart
for each block: if block.start - cursor >= length: return cursor
                cursor = max(cursor, block.end)
if dayEnd - cursor >= length: return cursor, else -1
```

```js
function earliestSlot(blocks, dayStart, dayEnd, length) {
  let cursor = dayStart;
  for (let i = 0; i < blocks.length; i += 1) {
    if (blocks[i][0] - cursor >= length) {
      return cursor;
    }
    cursor = Math.max(cursor, blocks[i][1]);
  }
  return dayEnd - cursor >= length ? cursor : -1;
}

console.log(earliestSlot([[9, 10], [11, 14]], 8, 18, 2));
console.log(earliestSlot([[9, 10], [11, 14]], 8, 18, 5));
```

```output
14
-1
```

## How to use this file

1. Draw the intervals on a number line, then write the convention (closed or half-open) before any code.
2. Try each problem before opening hints; use Hint 1, then 2, then 3 (idea only).
3. Problems 1-20 are basics, 21-30 combine ideas, 31-40 need a chosen approach, 41-50 are interview-style.
4. Check your answer against the solution's assertions and dry run, then read the trade-offs.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 01 | Days in a Trip | Beginner | closed length is end - start + 1 |
| 02 | Do Two Bookings Clash | Beginner | half-open overlap test |
| 03 | Is One Booking Inside Another | Beginner | covering test |
| 04 | Overlap Window of Two Bookings | Beginner | intersection of two intervals |
| 05 | Order Bookings by Start | Beginner | sort a copy by start then end |
| 06 | Earliest Start, Latest End | Beginner | bounding span of a list |
| 07 | First Clashing Pair | Beginner | sorted neighbours reveal clashes |
| 08 | Join Two Clashing Bookings | Beginner | merge two intervals |
| 09 | Convert Closed Days to Half-Open | Beginner | convention conversion |
| 10 | Bookings Holding a Moment | Beginner | point inside intervals |
| 11 | Fix the Missing Sort | Beginner | debug: merge needs sorted input |
| 12 | Fix the Shrinking End | Beginner | debug: max, not assignment |
| 13 | Merge Sorted Bookings | Beginner | merge pass on sorted input |
| 14 | Count the Merged Blocks | Beginner | count blocks after merging |
| 15 | Trace the Merge Steps | Beginner | predict and log each decision |
| 16 | Normalize Reversed Bookings | Beginner | clean input before merging |
| 17 | Merge Single-Moment Bookings | Beginner | zero-length intervals |
| 18 | Start and Length to Intervals | Beginner | change representation |
| 19 | Count Clashing Pairs by Brute Force | Beginner | O(n²) baseline |
| 20 | Compress Numbers into Ranges | Beginner | runs become intervals |
| 21 | Merge Overlapping Bookings | Basic | sort then merge |
| 22 | Total Booked Time | Basic | length of the union |
| 23 | Insert a New Booking | Basic | insert into sorted disjoint list |
| 24 | Free Slots Inside Working Hours | Basic | gaps clipped to a day |
| 25 | Overlaps of Two Schedules | Basic | two-list intersection |
| 26 | Most Bookings at One Moment | Basic | sweep line |
| 27 | Remove Covered Bookings | Basic | sort start asc, end desc |
| 28 | Days With Double Bookings | Basic | difference array |
| 29 | Calendar Without Double Bookings | Basic | class that scans a list |
| 30 | Is the Whole Range Covered | Basic | merge then check coverage |
| 31 | Common Free Time for Two Calendars | Intermediate | gaps then intersect |
| 32 | Neighbours Each Booking Has | Intermediate | counting with sorted starts and ends |
| 33 | Merge Blocks and Keep Totals | Intermediate | merge carrying a weight |
| 34 | Fewest Pins Through Every Range | Intermediate | greedy by end, return the pins |
| 35 | Fewest Removals for a Clash-Free Schedule | Intermediate | greedy by end, return kept |
| 36 | Calendar Allowing Double Bookings Only | Intermediate | online overlap tracking |
| 37 | Cut a Hole in the Schedule | Intermediate | subtract an interval |
| 38 | Merge Adjacent Day Ranges | Intermediate | integer ranges that touch |
| 39 | Report the Missing Ranges | Intermediate | gaps between numbers |
| 40 | Rooms Needed With a Cleaning Gap | Intermediate | sweep with buffered ends |
| 41 | Team Free Time | Medium | flatten many lists, merge, gaps |
| 42 | Assign Meetings to Rooms | Medium | heap of end times |
| 43 | Peak Load of Overlapping Jobs | Medium | weighted sweep line |
| 44 | Highest Overlap After Each Booking | Medium | running maximum online |
| 45 | Tightest Booking for Each Time | Medium | offline queries with a heap |
| 46 | Fewest Taps to Water the Garden | Medium | covering a range |
| 47 | Track Number Blocks as They Arrive | Medium | online disjoint intervals |
| 48 | Best Two Events That Do Not Clash | Medium | sort plus prefix maximum |
| 49 | Attend the Most Daily Events | Medium | greedy with a heap of end days |
| 50 | Build a Schedule Toolkit | Medium | a class combining the pattern |

## Problems

### Problem 01: Days in a Trip

- **Difficulty:** Beginner
- **Concepts:** closed interval, inclusive count
- **Problem description:** A trip is stored as `[firstDay, lastDay]`, and both days are spent away (closed interval). Return how many days the trip lasts.
- **Input:** `trip`, an array `[firstDay, lastDay]` of whole numbers.
- **Output:** a whole number of days.
- **Constraints:** `firstDay <= lastDay`.
- **Example:**

  ```text
  Input:  tripDays([3, 5])
  Output: 3
  Input:  tripDays([4, 4])
  Output: 1
  ```

- **Explanation:** Days 3, 4 and 5 are three days; a one-day trip has the same first and last day.
- **Hints:**
  - **Hint 1:** Count the days on your fingers for `[3, 5]`.
  - **Hint 2:** `lastDay - firstDay` misses one end.
  - **Hint 3:** Result = end minus start, plus one, because both ends count.
- **Starter code:**

  ```js
  function tripDays(trip) {
    // TODO: return the number of days, counting both ends
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Do Two Bookings Clash

- **Difficulty:** Beginner
- **Concepts:** half-open overlap test
- **Problem description:** Two room bookings use clock hours and are half-open: a booking `[9, 10]` is over at 10. Return `true` when the two bookings share any time.
- **Input:** `first` and `second`, arrays `[start, end]`.
- **Output:** a boolean.
- **Constraints:** `start < end` in both.
- **Example:**

  ```text
  Input:  bookingsClash([9, 10], [10, 11])
  Output: false
  Input:  bookingsClash([9, 11], [10, 12])
  Output: true
  ```

- **Explanation:** The first pair only touches at 10, which is not shared time. The second shares 10 to 11.
- **Hints:**
  - **Hint 1:** When is one booking completely before the other?
  - **Hint 2:** They clash when each starts before the other ends.
  - **Hint 3:** `first.start < second.end` and `second.start < first.end`.
- **Starter code:**

  ```js
  function bookingsClash(first, second) {
    // TODO: return true when the bookings share time (half-open)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Is One Booking Inside Another

- **Difficulty:** Beginner
- **Concepts:** covering, closed intervals
- **Problem description:** Return `true` when `outer` covers `inner` completely: every point of `inner` lies in `outer`. Intervals are closed, and an interval covers an identical one.
- **Input:** `outer`, `inner`, arrays `[start, end]`.
- **Output:** a boolean.
- **Constraints:** `start <= end` in both.
- **Example:**

  ```text
  Input:  covers([1, 10], [3, 4])
  Output: true
  Input:  covers([1, 5], [3, 8])
  Output: false
  ```

- **Explanation:** `[3, 4]` sits inside `[1, 10]`; `[3, 8]` pokes out past 5.
- **Hints:**
  - **Hint 1:** Overlapping is not the same as covering.
  - **Hint 2:** Compare the two starts and the two ends separately.
  - **Hint 3:** `outer.start <= inner.start` and `inner.end <= outer.end`.
- **Starter code:**

  ```js
  function covers(outer, inner) {
    // TODO: return true when outer contains all of inner
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Overlap Window of Two Bookings

- **Difficulty:** Beginner
- **Concepts:** intersection of two closed intervals
- **Problem description:** Return the shared part of two closed intervals as `[start, end]`, or `null` when they share nothing. A single shared point such as `[3, 3]` counts.
- **Input:** `first`, `second`, arrays `[start, end]`.
- **Output:** an array `[start, end]` or `null`.
- **Constraints:** `start <= end` in both.
- **Example:**

  ```text
  Input:  overlapOf([1, 5], [3, 8])
  Output: [3, 5]
  Input:  overlapOf([1, 2], [3, 4])
  Output: null
  ```

- **Explanation:** The later start is 3 and the earlier end is 5. For the second pair the later start (3) is past the earlier end (2).
- **Hints:**
  - **Hint 1:** The shared part starts as late as possible and ends as early as possible.
  - **Hint 2:** Use `Math.max` for starts and `Math.min` for ends.
  - **Hint 3:** If `low > high` there is no overlap; otherwise return `[low, high]`.
- **Starter code:**

  ```js
  function overlapOf(first, second) {
    // TODO: return the shared [start, end] or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Order Bookings by Start

- **Difficulty:** Beginner
- **Concepts:** comparator, sorting a copy, tie-break
- **Problem description:** Return a new list of bookings ordered by start; bookings with equal starts go by shorter end first. The caller's list must stay unchanged.
- **Input:** `bookings`, an array of `[start, end]`.
- **Output:** a new sorted array.
- **Constraints:** `0 <= bookings.length <= 1000`.
- **Example:**

  ```text
  Input:  orderByStart([[3, 4], [1, 9], [1, 2]])
  Output: [[1, 2], [1, 9], [3, 4]]
  Input:  orderByStart([])
  Output: []
  ```

- **Explanation:** Both `[1, ...]` bookings come first; `[1, 2]` ends earlier than `[1, 9]`.
- **Hints:**
  - **Hint 1:** `sort` changes the array it is called on.
  - **Hint 2:** Copy with `slice()` first; the comparator subtracts numbers.
  - **Hint 3:** `a[0] - b[0]`, and when that is `0` fall back to `a[1] - b[1]` (using `||`).
- **Starter code:**

  ```js
  function orderByStart(bookings) {
    // TODO: return a sorted copy; do not change bookings
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Earliest Start, Latest End

- **Difficulty:** Beginner
- **Concepts:** bounding span, accumulators
- **Problem description:** Return the smallest interval that contains every booking, as `[earliestStart, latestEnd]`. For an empty list return `null`. The bookings are not sorted.
- **Input:** `bookings`, an array of `[start, end]`.
- **Output:** `[earliestStart, latestEnd]` or `null`.
- **Constraints:** `0 <= bookings.length <= 1000`.
- **Example:**

  ```text
  Input:  spanOf([[5, 6], [1, 4], [2, 9]])
  Output: [1, 9]
  Input:  spanOf([])
  Output: null
  ```

- **Explanation:** The smallest start is 1 and the largest end is 9 (from the booking that is not last).
- **Hints:**
  - **Hint 1:** The latest end is not always on the last booking.
  - **Hint 2:** Track two running values, one minimum and one maximum.
  - **Hint 3:** Start both from the first booking, then update with each booking.
- **Starter code:**

  ```js
  function spanOf(bookings) {
    // TODO: return [earliestStart, latestEnd] or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: First Clashing Pair

- **Difficulty:** Beginner
- **Concepts:** sort by start, neighbour check, half-open
- **Problem description:** After ordering the bookings by start (half-open times), return the first pair of neighbouring bookings that clash, as `[earlier, later]`, or `null` if none clash. If any two bookings clash, some neighbouring pair clashes.
- **Input:** `bookings`, an array of `[start, end]`.
- **Output:** `[booking, booking]` or `null`.
- **Constraints:** `0 <= bookings.length <= 1000`; do not change the input.
- **Example:**

  ```text
  Input:  firstClash([[9, 11], [1, 3], [10, 12]])
  Output: [[9, 11], [10, 12]]
  Input:  firstClash([[1, 2], [2, 3]])
  Output: null
  ```

- **Explanation:** Sorted: `[1,3] [9,11] [10,12]`. `[9,11]` and `[10,12]` clash because 10 < 11.
- **Hints:**
  - **Hint 1:** Sort a copy by start first.
  - **Hint 2:** Compare each booking with the one before it.
  - **Hint 3:** Clash when `current.start < previous.end`.
- **Starter code:**

  ```js
  function firstClash(bookings) {
    // TODO: return the first clashing neighbouring pair or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Join Two Clashing Bookings

- **Difficulty:** Beginner
- **Concepts:** merge two intervals, closed
- **Problem description:** Given two closed intervals in any order, return a list: one merged block if they overlap (touching counts), otherwise both intervals ordered by start.
- **Input:** `first`, `second`, arrays `[start, end]`.
- **Output:** an array of one or two intervals.
- **Constraints:** `start <= end` in both.
- **Example:**

  ```text
  Input:  joinIfOverlap([1, 5], [3, 8])
  Output: [[1, 8]]
  Input:  joinIfOverlap([5, 6], [1, 2])
  Output: [[1, 2], [5, 6]]
  ```

- **Explanation:** The first pair overlaps from 3 to 5, so the union is `[1, 8]`. The second pair is apart, returned in start order.
- **Hints:**
  - **Hint 1:** Decide which interval starts first.
  - **Hint 2:** They overlap when the later start is at most the earlier one's end.
  - **Hint 3:** Merged block = `[smaller start, larger end]`.
- **Starter code:**

  ```js
  function joinIfOverlap(first, second) {
    // TODO: return [[merged]] or both intervals in start order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Convert Closed Days to Half-Open

- **Difficulty:** Beginner
- **Concepts:** conventions, representation
- **Problem description:** Hotel stays are closed day ranges (`[3, 5]` means days 3, 4 and 5). Convert every stay to the half-open form that covers the same days (`[3, 6]`), returning a new list.
- **Input:** `stays`, an array of `[firstDay, lastDay]`.
- **Output:** a new array of `[firstDay, lastDay + 1]`.
- **Constraints:** whole numbers, `firstDay <= lastDay`; the input stays unchanged.
- **Example:**

  ```text
  Input:  toHalfOpen([[3, 5], [7, 7]])
  Output: [[3, 6], [7, 8]]
  Input:  toHalfOpen([])
  Output: []
  ```

- **Explanation:** The half-open end is the first day after the stay.
- **Hints:**
  - **Hint 1:** In half-open form the end day is not included.
  - **Hint 2:** Build a new pair for each stay; do not edit the old one.
  - **Hint 3:** New pair = `[stay[0], stay[1] + 1]`.
- **Starter code:**

  ```js
  function toHalfOpen(stays) {
    // TODO: return a new list of half-open intervals
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Bookings Holding a Moment

- **Difficulty:** Beginner
- **Concepts:** point inside closed intervals
- **Problem description:** Return how many closed bookings contain the given moment (the ends belong to the booking).
- **Input:** `bookings`, an array of `[start, end]`; `moment`, a number.
- **Output:** a whole number.
- **Constraints:** `0 <= bookings.length <= 1000`.
- **Example:**

  ```text
  Input:  countHolding([[1, 5], [3, 8], [9, 10]], 4)
  Output: 2
  Input:  countHolding([[1, 5], [5, 8]], 5)
  Output: 2
  ```

- **Explanation:** At 4, the first two bookings are active. At 5 two bookings touch there and both include it.
- **Hints:**
  - **Hint 1:** A moment is inside when it is not before the start and not after the end.
  - **Hint 2:** Use a counter and one loop.
  - **Hint 3:** Add 1 when `start <= moment` and `moment <= end`.
- **Starter code:**

  ```js
  function countHolding(bookings, moment) {
    // TODO: count the bookings that contain the moment
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Missing Sort

- **Difficulty:** Beginner
- **Concepts:** debugging, sort before merge
- **Problem description:** This function should merge overlapping closed intervals, but it returns too many blocks when the input is not sorted. Fix it without changing the caller's list.
- **Input:** `intervals`, an array of `[start, end]`, in any order.
- **Output:** the merged blocks, sorted by start.
- **Constraints:** `0 <= intervals.length <= 1000`.
- **Example:**

  ```text
  Input:  mergeFixed([[8, 10], [1, 3], [2, 6]])
  Output: [[1, 6], [8, 10]]
  Input:  mergeFixed([[5, 6]])
  Output: [[5, 6]]
  ```

- **Explanation:** Unsorted, `[1, 3]` is compared with `[8, 10]` and never meets `[2, 6]` correctly.
- **Hints:**
  - **Hint 1:** Run the buggy code by hand on the first example.
  - **Hint 2:** The merge only checks the last block, which needs sorted starts.
  - **Hint 3:** Create a sorted copy and loop over that instead of `intervals`.
- **Starter code:**

  ```js
  function mergeFixed(intervals) {
    const merged = [];
    for (let i = 0; i < intervals.length; i += 1) {
      const last = merged[merged.length - 1];
      if (last !== undefined && intervals[i][0] <= last[1]) {
        last[1] = Math.max(last[1], intervals[i][1]);
      } else {
        merged.push([intervals[i][0], intervals[i][1]]);
      }
    }
    // TODO: fix the bug above (the input order is the problem)
    return merged;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Shrinking End

- **Difficulty:** Beginner
- **Concepts:** debugging, `Math.max`
- **Problem description:** This merge handles sorted input, but a block gets shorter when a small interval sits inside a long one. Fix the bug.
- **Input:** `sortedIntervals`, an array of `[start, end]` sorted by start.
- **Output:** merged blocks (closed rule).
- **Constraints:** `0 <= sortedIntervals.length <= 1000`.
- **Example:**

  ```text
  Input:  mergeKeepEnd([[1, 10], [2, 4], [12, 13]])
  Output: [[1, 10], [12, 13]]
  Input:  mergeKeepEnd([[1, 2], [2, 3]])
  Output: [[1, 3]]
  ```

- **Explanation:** `[2, 4]` is inside `[1, 10]`, so the block must stay `[1, 10]`.
- **Hints:**
  - **Hint 1:** Trace the first example and watch the block's end.
  - **Hint 2:** The end is assigned the newest end.
  - **Hint 3:** The new end is the larger of the old end and the new end.
- **Starter code:**

  ```js
  function mergeKeepEnd(sortedIntervals) {
    const merged = [];
    for (let i = 0; i < sortedIntervals.length; i += 1) {
      const last = merged[merged.length - 1];
      if (last !== undefined && sortedIntervals[i][0] <= last[1]) {
        last[1] = sortedIntervals[i][1]; // TODO: this line is wrong
      } else {
        merged.push([sortedIntervals[i][0], sortedIntervals[i][1]]);
      }
    }
    return merged;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Merge Sorted Bookings

- **Difficulty:** Beginner
- **Concepts:** single pass merge, closed
- **Problem description:** The bookings are already sorted by start, so no sorting is needed. Return the merged blocks (touching bookings merge).
- **Input:** `sortedBookings`, an array of `[start, end]` sorted by start.
- **Output:** a new array of merged blocks.
- **Constraints:** `0 <= sortedBookings.length <= 10000`; do not change the input intervals.
- **Example:**

  ```text
  Input:  mergeSortedBookings([[1, 3], [2, 5], [5, 6], [9, 10]])
  Output: [[1, 6], [9, 10]]
  Input:  mergeSortedBookings([])
  Output: []
  ```

- **Explanation:** `[1,3]`, `[2,5]` and `[5,6]` chain together; `[9,10]` starts after 6.
- **Hints:**
  - **Hint 1:** Hold a "current block" and look at one interval at a time.
  - **Hint 2:** If the next start is at most the block's end, stretch it; else finish it.
  - **Hint 3:** Push copies (`[start, end]`) so the input intervals are never edited.
- **Starter code:**

  ```js
  function mergeSortedBookings(sortedBookings) {
    // TODO: one pass, no sorting
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Count the Merged Blocks

- **Difficulty:** Beginner
- **Concepts:** merge without building the result
- **Problem description:** Return how many blocks the merged schedule has (closed rule), without constructing the blocks. Track only the current block's end and a counter.
- **Input:** `intervals`, an array of `[start, end]`, any order.
- **Output:** a whole number.
- **Constraints:** `0 <= intervals.length <= 10000`.
- **Example:**

  ```text
  Input:  countBlocks([[1, 3], [2, 6], [8, 10], [15, 18]])
  Output: 3
  Input:  countBlocks([])
  Output: 0
  ```

- **Explanation:** `[1,3]` and `[2,6]` merge; `[8,10]` and `[15,18]` stand alone.
- **Hints:**
  - **Hint 1:** A new block begins exactly when a gap appears.
  - **Hint 2:** Sort a copy, then compare each start with the furthest end so far.
  - **Hint 3:** Count 1 for the first interval; add 1 whenever `start > currentEnd`, and keep `currentEnd = max(currentEnd, end)`.
- **Starter code:**

  ```js
  function countBlocks(intervals) {
    // TODO: return the number of merged blocks
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Trace the Merge Steps

- **Difficulty:** Beginner
- **Concepts:** predict then implement, dry run as data
- **Problem description:** For sorted closed intervals, return one text line per interval describing what the merge does with it: `new [s,e]` when it starts a block, or `join, end E` when it overlaps the open block (E is the block's end after the step).
- **Input:** `sortedIntervals`, an array of `[start, end]` sorted by start.
- **Output:** an array of strings.
- **Constraints:** `0 <= sortedIntervals.length <= 100`.
- **Example:**

  ```text
  Input:  traceMerge([[1, 3], [2, 6], [8, 10]])
  Output: ["new [1,3]", "join, end 6", "new [8,10]"]
  Input:  traceMerge([[1, 10], [2, 4]])
  Output: ["new [1,10]", "join, end 10"]
  ```

- **Explanation:** In the second example the block keeps its end 10 because `[2,4]` is inside it.
- **Hints:**
  - **Hint 1:** Predict the lines by hand before you code.
  - **Hint 2:** Keep the open block's start and end in two variables.
  - **Hint 3:** On overlap update the end with `Math.max` and log it; otherwise replace the block and log `new`.
- **Starter code:**

  ```js
  function traceMerge(sortedIntervals) {
    // TODO: return the list of step descriptions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Normalize Reversed Bookings

- **Difficulty:** Beginner
- **Concepts:** cleaning input, merge
- **Problem description:** A booking form sometimes saved start and end in the wrong order (`[5, 2]` means the stretch from 2 to 5). Fix every reversed pair, then merge (closed) and return the blocks.
- **Input:** `bookings`, an array of two numbers in either order.
- **Output:** merged blocks `[low, high]` sorted by start.
- **Constraints:** `0 <= bookings.length <= 1000`; do not change the input.
- **Example:**

  ```text
  Input:  normalizeAndMerge([[5, 2], [1, 3], [8, 9]])
  Output: [[1, 5], [8, 9]]
  Input:  normalizeAndMerge([[4, 4]])
  Output: [[4, 4]]
  ```

- **Explanation:** `[5, 2]` becomes `[2, 5]`, which overlaps `[1, 3]`.
- **Hints:**
  - **Hint 1:** Do the cleaning in a first pass, the merging in a second.
  - **Hint 2:** `Math.min` and `Math.max` of the two numbers give the real start and end.
  - **Hint 3:** Build cleaned pairs, sort by start, then run the usual merge.
- **Starter code:**

  ```js
  function normalizeAndMerge(bookings) {
    // TODO: fix reversed pairs, then merge
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Merge Single-Moment Bookings

- **Difficulty:** Beginner
- **Concepts:** mixed representation, zero-length intervals
- **Problem description:** A list contains either plain numbers (a single moment) or `[start, end]` pairs. A moment `n` is the interval `[n, n]`. Merge everything (closed rule) and return the blocks.
- **Input:** `items`, an array whose entries are numbers or two-number arrays.
- **Output:** merged blocks sorted by start.
- **Constraints:** `0 <= items.length <= 1000`.
- **Example:**

  ```text
  Input:  mergeWithMoments([3, [1, 2], [3, 5], 8])
  Output: [[1, 2], [3, 5], [8, 8]]
  Input:  mergeWithMoments([2, 2, 3])
  Output: [[2, 2], [3, 3]]
  ```

- **Explanation:** The moment 3 touches `[3, 5]`; the moment 8 stands alone as `[8, 8]`.
- **Hints:**
  - **Hint 1:** First turn every item into a pair.
  - **Hint 2:** `Array.isArray(item)` tells the two kinds apart.
  - **Hint 3:** Convert, sort by start, then merge as usual.
- **Starter code:**

  ```js
  function mergeWithMoments(items) {
    // TODO: convert moments to [n, n], then merge
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Start and Length to Intervals

- **Difficulty:** Beginner
- **Concepts:** change representation, half-open clash
- **Problem description:** Bookings are stored as `[start, length]`. A booking occupies the half-open interval `[start, start + length)`. Return `true` when any two bookings share time.
- **Input:** `bookings`, an array of `[start, length]`.
- **Output:** a boolean.
- **Constraints:** `length >= 1`; `0 <= bookings.length <= 1000`.
- **Example:**

  ```text
  Input:  anyClash([[9, 2], [10, 1]])
  Output: true
  Input:  anyClash([[9, 1], [10, 1]])
  Output: false
  ```

- **Explanation:** `[9, 2]` is 9 to 11, which holds the whole of 10 to 11. `[9, 1]` ends at 10 as the next begins.
- **Hints:**
  - **Hint 1:** Convert each pair into `[start, end]` first.
  - **Hint 2:** Sort by start and compare neighbours.
  - **Hint 3:** A clash is `next.start < previous.end`; the previous end is `start + length`.
- **Starter code:**

  ```js
  function anyClash(bookings) {
    // TODO: convert, sort, check neighbours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Count Clashing Pairs by Brute Force

- **Difficulty:** Beginner
- **Concepts:** pairwise baseline, nested loops, half-open
- **Problem description:** Return how many pairs of bookings clash (half-open). Use two nested loops over all pairs `i < j`; this is the slow baseline that later problems improve.
- **Input:** `bookings`, an array of `[start, end]`.
- **Output:** a whole number.
- **Constraints:** `0 <= bookings.length <= 500`.
- **Example:**

  ```text
  Input:  countClashingPairs([[1, 4], [2, 5], [6, 7], [3, 8]])
  Output: 4
  Input:  countClashingPairs([])
  Output: 0
  ```

- **Explanation:** Clashing pairs: (1-4, 2-5), (1-4, 3-8), (2-5, 3-8), (6-7, 3-8).
- **Hints:**
  - **Hint 1:** Each pair must be counted once.
  - **Hint 2:** Let `j` start at `i + 1`.
  - **Hint 3:** For each pair add 1 when `a.start < b.end` and `b.start < a.end`.
- **Starter code:**

  ```js
  function countClashingPairs(bookings) {
    // TODO: check every pair once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Compress Numbers into Ranges

- **Difficulty:** Beginner
- **Concepts:** runs become closed intervals
- **Problem description:** Given sorted distinct whole numbers, return the closed ranges of consecutive values (each next number is the previous plus 1).
- **Input:** `numbers`, a strictly increasing array of whole numbers.
- **Output:** an array of `[first, last]` runs.
- **Constraints:** `0 <= numbers.length <= 10000`.
- **Example:**

  ```text
  Input:  compressRuns([1, 2, 3, 7, 9, 10])
  Output: [[1, 3], [7, 7], [9, 10]]
  Input:  compressRuns([])
  Output: []
  ```

- **Explanation:** `1,2,3` is one run; `7` alone; `9,10` another run.
- **Hints:**
  - **Hint 1:** A run breaks when the difference to the previous number is not 1.
  - **Hint 2:** Remember where the current run started.
  - **Hint 3:** On a break push `[runStart, previous]` and begin a new run; push the last run after the loop.
- **Starter code:**

  ```js
  function compressRuns(numbers) {
    // TODO: return the runs of consecutive numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Merge Overlapping Bookings

- **Difficulty:** Basic
- **Concepts:** sort by start, merge, closed
- **Problem description:** Merge every group of overlapping closed bookings into one block and return the blocks sorted by start. Touching bookings merge. Do not change the input.
- **Input:** `bookings`, an array of `[start, end]`, any order.
- **Output:** an array of merged blocks.
- **Constraints:** `0 <= bookings.length <= 10000`.
- **Example:**

  ```text
  Input:  mergeBookings([[1, 3], [2, 6], [8, 10], [15, 18]])
  Output: [[1, 6], [8, 10], [15, 18]]
  Input:  mergeBookings([[1, 4], [4, 5]])
  Output: [[1, 5]]
  ```

- **Explanation:** `[1,3]` and `[2,6]` overlap; `[1,4]` and `[4,5]` touch, which counts under the closed rule.
- **Hints:**
  - **Hint 1:** What order makes only the last block matter?
  - **Hint 2:** Sort a copy by start, then keep a result list.
  - **Hint 3:** If `start <= last.end` stretch with `Math.max`; else push a new `[start, end]`.
- **Starter code:**

  ```js
  function mergeBookings(bookings) {
    // TODO: sort a copy, then merge in one pass
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Total Booked Time

- **Difficulty:** Basic
- **Concepts:** length of a union, half-open
- **Problem description:** Several half-open bookings may overlap. Return the total length of time covered by at least one booking, counting overlapping time once.
- **Input:** `bookings`, an array of `[start, end]`, any order.
- **Output:** a number.
- **Constraints:** `0 <= bookings.length <= 10000`.
- **Example:**

  ```text
  Input:  totalBooked([[1, 3], [2, 6], [8, 10]])
  Output: 7
  Input:  totalBooked([[1, 2], [2, 3]])
  Output: 2
  ```

- **Explanation:** `[1,3]` and `[2,6]` cover 1 to 6 (5 units); `[8,10]` adds 2.
- **Hints:**
  - **Hint 1:** Adding every length double-counts overlaps.
  - **Hint 2:** Merge first, then add up the block lengths.
  - **Hint 3:** Or keep `coveredUntil` and add only the new part, `end - max(start, coveredUntil)`, when it is positive.
- **Starter code:**

  ```js
  function totalBooked(bookings) {
    // TODO: return the total length of the union
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Insert a New Booking

- **Difficulty:** Basic
- **Concepts:** insert into a sorted disjoint list
- **Problem description:** `blocks` is sorted by start and has no overlaps. Insert `newcomer`, merging anything it overlaps (closed rule), and return the new list in one pass without sorting.
- **Input:** `blocks`, sorted disjoint `[start, end]` pairs; `newcomer`, one `[start, end]`.
- **Output:** the new sorted disjoint list.
- **Constraints:** `0 <= blocks.length <= 10000`.
- **Example:**

  ```text
  Input:  insertBooking([[1, 3], [6, 9]], [2, 5])
  Output: [[1, 5], [6, 9]]
  Input:  insertBooking([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8])
  Output: [[1, 2], [3, 10], [12, 16]]
  ```

- **Explanation:** In the second example the newcomer reaches `[3,5]`, `[6,7]` and `[8,10]`; all merge into `[3, 10]`.
- **Hints:**
  - **Hint 1:** Three groups: before, overlapping, after.
  - **Hint 2:** Blocks ending before `newcomer.start` are copied as they are.
  - **Hint 3:** While `block.start <= newcomer.end`, widen the newcomer with min and max; push it; copy the rest.
- **Starter code:**

  ```js
  function insertBooking(blocks, newcomer) {
    // TODO: copy before, absorb overlapping, copy after
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Free Slots Inside Working Hours

- **Difficulty:** Basic
- **Concepts:** gaps, clipping to a day
- **Problem description:** Bookings are half-open and may overlap or fall partly outside the working day `[dayStart, dayEnd]`. Return the free slots inside the day, sorted, each with positive length.
- **Input:** `bookings`, any order; `dayStart`, `dayEnd`, numbers with `dayStart < dayEnd`.
- **Output:** an array of `[start, end]` free slots.
- **Constraints:** `0 <= bookings.length <= 10000`.
- **Example:**

  ```text
  Input:  freeSlots([[9, 10], [12, 13], [9, 11]], 8, 18)
  Output: [[8, 9], [11, 12], [13, 18]]
  Input:  freeSlots([[20, 22]], 8, 18)
  Output: [[8, 18]]
  ```

- **Explanation:** Busy time inside the day is 9 to 11 and 12 to 13. A booking after the day changes nothing.
- **Hints:**
  - **Hint 1:** Sweep a `cursor` from the day start to the first busy time that is not yet passed.
  - **Hint 2:** A gap exists whenever a booking starts after the cursor; then move the cursor to the furthest end.
  - **Hint 3:** Clip each gap to `dayEnd`, stop once the cursor reaches it, and add a trailing gap if the cursor is before `dayEnd`.
- **Starter code:**

  ```js
  function freeSlots(bookings, dayStart, dayEnd) {
    // TODO: return the free slots inside the day
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Overlaps of Two Schedules

- **Difficulty:** Basic
- **Concepts:** two-list intersection, two pointers
- **Problem description:** Two people have sorted lists of busy closed intervals; inside one list intervals never overlap. Return every interval where both are busy, in order.
- **Input:** `first`, `second`: sorted disjoint lists of `[start, end]`.
- **Output:** a list of shared intervals.
- **Constraints:** `0 <= first.length, second.length <= 10000`.
- **Example:**

  ```text
  Input:  commonBusy([[1, 3], [5, 8]], [[2, 6], [7, 9]])
  Output: [[2, 3], [5, 6], [7, 8]]
  Input:  commonBusy([], [[1, 2]])
  Output: []
  ```

- **Explanation:** `[1,3]` meets `[2,6]` at 2 to 3, `[5,8]` meets `[2,6]` at 5 to 6 and `[7,9]` at 7 to 8.
- **Hints:**
  - **Hint 1:** Use one pointer per list.
  - **Hint 2:** The shared part is `[max of starts, min of ends]` when that is valid.
  - **Hint 3:** Move the pointer of the interval that ends first.
- **Starter code:**

  ```js
  function commonBusy(first, second) {
    // TODO: two pointers over the two lists
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Most Bookings at One Moment

- **Difficulty:** Basic
- **Concepts:** sweep line, sorted starts and ends
- **Problem description:** Half-open bookings may overlap. Return the largest number of bookings that are active at the same moment. A booking ending at time `t` is no longer active at `t`.
- **Input:** `bookings`, an array of `[start, end]`.
- **Output:** a whole number.
- **Constraints:** `0 <= bookings.length <= 10000`.
- **Example:**

  ```text
  Input:  peakCount([[1, 4], [2, 5], [4, 6], [3, 7]])
  Output: 3
  Input:  peakCount([[1, 2], [2, 3]])
  Output: 1
  ```

- **Explanation:** At time 3, three bookings are active; the first ends at 4 as the third starts.
- **Hints:**
  - **Hint 1:** Try counting at every start time first (nested loops).
  - **Hint 2:** Sort all starts and all ends separately.
  - **Hint 3:** Walk through the starts; before adding a start, retire every end that is `<=` it.
- **Starter code:**

  ```js
  function peakCount(bookings) {
    // TODO: the largest number of simultaneously active bookings
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Remove Covered Bookings

- **Difficulty:** Basic
- **Concepts:** covering, sort start ascending and end descending
- **Problem description:** A booking is covered when another booking contains it completely (closed intervals). Return how many bookings remain after removing every covered one. Of identical bookings, one stays.
- **Input:** `bookings`, an array of `[start, end]`.
- **Output:** a whole number.
- **Constraints:** `0 <= bookings.length <= 10000`.
- **Example:**

  ```text
  Input:  countUncovered([[1, 4], [3, 6], [2, 8]])
  Output: 2
  Input:  countUncovered([[1, 2], [1, 2]])
  Output: 1
  ```

- **Explanation:** `[3,6]` sits inside `[2,8]`. `[1,4]` starts earlier than every other, so nothing covers it.
- **Hints:**
  - **Hint 1:** After sorting by start, a covering booking comes earlier.
  - **Hint 2:** For equal starts put the longer booking first.
  - **Hint 3:** Track the furthest end so far; a booking whose end is at most that is covered.
- **Starter code:**

  ```js
  function countUncovered(bookings) {
    // TODO: count bookings not covered by another
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Days With Double Bookings

- **Difficulty:** Basic
- **Concepts:** difference array
- **Problem description:** A guesthouse has days `1` to `dayCount`. Each stay `[firstDay, lastDay]` (closed) uses a room on those days. Return how many days have two or more stays.
- **Input:** `dayCount`, a whole number; `stays`, an array of `[firstDay, lastDay]` inside `1..dayCount`.
- **Output:** a whole number of days.
- **Constraints:** `1 <= dayCount <= 100000`.
- **Example:**

  ```text
  Input:  doubleBookedDays(6, [[1, 3], [2, 5], [5, 6]])
  Output: 3
  Input:  doubleBookedDays(4, [])
  Output: 0
  ```

- **Explanation:** Stays per day: 1, 2, 2, 1, 2, 1. Days 2, 3 and 5 have two.
- **Hints:**
  - **Hint 1:** Adding +1 to every day of every stay is slow when stays are long.
  - **Hint 2:** Mark only the start and the day after the end, then keep a running total.
  - **Hint 3:** `diff[first] += 1`, `diff[last + 1] -= 1`; the running sum over days is the stays per day.
- **Starter code:**

  ```js
  function doubleBookedDays(dayCount, stays) {
    // TODO: difference array, then count days with 2 or more
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Calendar Without Double Bookings

- **Difficulty:** Basic
- **Concepts:** class design, online booking, half-open
- **Problem description:** Write a class `Calendar` with a method `book(start, end)`. It accepts a half-open booking only when it does not overlap any accepted booking, returning `true` and remembering it; otherwise it returns `false` and stores nothing.
- **Input:** calls to `book(start, end)` with `start < end`.
- **Output:** `true` or `false` per call.
- **Constraints:** at most 1000 calls.
- **Example:**

  ```text
  Input:  book(10, 20), book(15, 25), book(20, 30)
  Output: true, false, true
  Input:  book(5, 6), book(5, 6)
  Output: true, false
  ```

- **Explanation:** `(15, 25)` overlaps `(10, 20)`. `(20, 30)` begins when the first ends.
- **Hints:**
  - **Hint 1:** Keep a list of accepted bookings in the constructor.
  - **Hint 2:** Compare the new booking with each accepted one.
  - **Hint 3:** Clash if `start < other.end` and `other.start < end`; push only if none clash.
- **Starter code:**

  ```js
  class Calendar {
    constructor() {
      // TODO: store accepted bookings
    }

    book(start, end) {
      // TODO: return true and store, or return false
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Is the Whole Range Covered

- **Difficulty:** Basic
- **Concepts:** coverage, cursor
- **Problem description:** Half-open intervals may overlap or arrive in any order. Return `true` when every point of `[low, high)` lies in at least one interval.
- **Input:** `intervals`, an array of `[start, end]`; `low`, `high`, numbers with `low < high`.
- **Output:** a boolean.
- **Constraints:** `0 <= intervals.length <= 10000`.
- **Example:**

  ```text
  Input:  coversRange([[0, 3], [2, 5], [5, 9]], 1, 8)
  Output: true
  Input:  coversRange([[1, 3], [4, 6]], 1, 6)
  Output: false
  ```

- **Explanation:** The first list leaves no gap between 1 and 8. The second misses the stretch 3 to 4.
- **Hints:**
  - **Hint 1:** Walk from `low` and track how far the covered stretch reaches.
  - **Hint 2:** After sorting by start, an interval starting beyond the reach leaves a gap.
  - **Hint 3:** `reach = low`; if `start > reach` return false; else `reach = max(reach, end)`; success when `reach >= high`.
- **Starter code:**

  ```js
  function coversRange(intervals, low, high) {
    // TODO: return true when [low, high) is fully covered
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Common Free Time for Two Calendars

- **Difficulty:** Intermediate
- **Concepts:** gaps, then intersection
- **Problem description:** Two people have busy half-open bookings (unsorted, possibly overlapping) inside the working day `[dayStart, dayEnd]`. Return the slots of positive length when both are free, in order.
- **Input:** `firstBusy`, `secondBusy`: arrays of `[start, end]`; `dayStart`, `dayEnd`.
- **Output:** a sorted array of shared free slots.
- **Constraints:** `dayStart < dayEnd`; at most 1000 bookings each.
- **Example:**

  ```text
  Input:  commonFree([[9, 10], [12, 13]], [[9, 11], [14, 15]], 8, 18)
  Output: [[8, 9], [11, 12], [13, 14], [15, 18]]
  Input:  commonFree([], [], 8, 10)
  Output: [[8, 10]]
  ```

- **Explanation:** Person one is free `[8,9] [10,12] [13,18]`; person two `[8,9] [11,14] [15,18]`. Their shared parts are the answer.
- **Hints:**
  - **Hint 1:** You already know how to find free slots and how to intersect two lists.
  - **Hint 2:** Compute each person's free slots first.
  - **Hint 3:** Intersect the two free lists with two pointers, keeping only overlaps with `low < high`.
- **Starter code:**

  ```js
  function commonFree(firstBusy, secondBusy, dayStart, dayEnd) {
    // TODO: free slots of each person, then their intersection
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Neighbours Each Booking Has

- **Difficulty:** Intermediate
- **Concepts:** counting with sorted starts and ends, binary search
- **Problem description:** For every booking (half-open), count how many other bookings overlap it. Return the counts in the input order.
- **Input:** `bookings`, an array of `[start, end]`.
- **Output:** an array of counts, one per booking.
- **Constraints:** `0 <= bookings.length <= 100000`; aim for O(n log n).
- **Example:**

  ```text
  Input:  overlapCounts([[1, 4], [2, 5], [6, 7]])
  Output: [1, 1, 0]
  Input:  overlapCounts([[1, 10], [2, 3], [4, 5]])
  Output: [2, 1, 1]
  ```

- **Explanation:** `[1,10]` overlaps both small bookings. `[2,3]` and `[4,5]` each overlap only the long one.
- **Hints:**
  - **Hint 1:** A booking does not overlap another that ended before it began or starts after it ends.
  - **Hint 2:** Count the bookings starting before my end, minus those ending at or before my start.
  - **Hint 3:** Sort the starts and the ends; binary search each count; subtract 1 for the booking itself.
- **Starter code:**

  ```js
  function overlapCounts(bookings) {
    // TODO: sorted starts and ends, binary search for each booking
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Merge Blocks and Keep Totals

- **Difficulty:** Intermediate
- **Concepts:** merge carrying extra data
- **Problem description:** Each event is `[start, end, guests]`. Merge overlapping events (closed rule, touching merges) into blocks `[start, end, totalGuests]`, where `totalGuests` is the sum of the guests of all events in the block.
- **Input:** `events`, an array of `[start, end, guests]`, any order.
- **Output:** merged blocks sorted by start.
- **Constraints:** `0 <= events.length <= 10000`; `guests >= 0`.
- **Example:**

  ```text
  Input:  mergeWithTotals([[1, 3, 10], [2, 6, 5], [8, 9, 7]])
  Output: [[1, 6, 15], [8, 9, 7]]
  Input:  mergeWithTotals([])
  Output: []
  ```

- **Explanation:** The first two events merge and their guests add to 15.
- **Hints:**
  - **Hint 1:** The merge decision uses only start and end.
  - **Hint 2:** The block needs a third field that grows.
  - **Hint 3:** On overlap: end = max, total += guests; otherwise push `[start, end, guests]`.
- **Starter code:**

  ```js
  function mergeWithTotals(events) {
    // TODO: merge and add up the guests
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Fewest Pins Through Every Range

- **Difficulty:** Intermediate
- **Concepts:** greedy by end (link to Greedy Algorithms), stabbing points
- **Problem description:** Place the fewest pins on a number line so that every closed range contains at least one pin. Return the pin positions in increasing order. This is the greedy idea of the greedy topic, now asked for the positions.
- **Input:** `ranges`, an array of `[start, end]`.
- **Output:** a sorted array of pin positions.
- **Constraints:** `0 <= ranges.length <= 10000`.
- **Example:**

  ```text
  Input:  pinPositions([[1, 6], [2, 8], [7, 12], [10, 16]])
  Output: [6, 12]
  Input:  pinPositions([[1, 2], [3, 4]])
  Output: [2, 4]
  ```

- **Explanation:** A pin at 6 hits `[1,6]` and `[2,8]`; a pin at 12 hits `[7,12]` and `[10,16]`.
- **Hints:**
  - **Hint 1:** Where is the safest place for a pin inside the range that ends first?
  - **Hint 2:** At its end: it hits the most later ranges.
  - **Hint 3:** Sort by end; pin at the end of the first range not yet hit; skip every range whose start is at most that pin.
- **Starter code:**

  ```js
  function pinPositions(ranges) {
    // TODO: sort by end, pin at ends of unhit ranges
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Fewest Removals for a Clash-Free Schedule

- **Difficulty:** Intermediate
- **Concepts:** greedy by end, keep the maximum set
- **Problem description:** Choose the largest set of half-open bookings with no clashes (touching is fine), meaning the fewest removals. Return the kept bookings ordered by start. When ends tie, prefer the earlier start.
- **Input:** `bookings`, an array of `[start, end]`.
- **Output:** the kept bookings sorted by start.
- **Constraints:** `0 <= bookings.length <= 10000`.
- **Example:**

  ```text
  Input:  keepMost([[1, 2], [2, 3], [3, 4], [1, 3]])
  Output: [[1, 2], [2, 3], [3, 4]]
  Input:  keepMost([[1, 2], [1, 2], [1, 2]])
  Output: [[1, 2]]
  ```

- **Explanation:** Removing `[1,3]` removes the only clashes. Three identical bookings clash with each other, so one stays.
- **Hints:**
  - **Hint 1:** Which booking leaves the most room for the rest?
  - **Hint 2:** The one that ends first.
  - **Hint 3:** Sort by end (then start); keep a booking when `start >= lastKeptEnd`, and update `lastKeptEnd`.
- **Starter code:**

  ```js
  function keepMost(bookings) {
    // TODO: return the kept bookings
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Calendar Allowing Double Bookings Only

- **Difficulty:** Intermediate
- **Concepts:** online overlap tracking, class
- **Problem description:** Write a class `TwoBookCalendar` with `book(start, end)` for half-open bookings. A booking is accepted when it does not create a triple booking (no moment covered by three bookings). Return `true` and store it, or `false` and store nothing.
- **Input:** calls to `book(start, end)`, `start < end`.
- **Output:** `true` or `false` per call.
- **Constraints:** at most 1000 calls.
- **Example:**

  ```text
  Input:  book(10,20) book(50,60) book(10,40) book(5,15) book(5,10) book(25,55)
  Output: true, true, true, false, true, true
  Input:  book(1,2) book(1,2) book(1,2)
  Output: true, true, false
  ```

- **Explanation:** After the first three bookings, 10 to 20 is double-booked, so `(5,15)` would make it triple.
- **Hints:**
  - **Hint 1:** Remember which stretches are already double-booked.
  - **Hint 2:** A new booking is refused if it clashes with any double-booked stretch.
  - **Hint 3:** If accepted, add its overlap with every earlier booking to the doubles list, then store it.
- **Starter code:**

  ```js
  class TwoBookCalendar {
    constructor() {
      // TODO: remember all bookings and the double-booked stretches
    }

    book(start, end) {
      // TODO: return true or false
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Cut a Hole in the Schedule

- **Difficulty:** Intermediate
- **Concepts:** subtracting an interval
- **Problem description:** `blocks` is a sorted list of disjoint half-open blocks. Remove the half-open `hole` `[a, b)` from every block and return the remaining pieces in order. A block may be split in two.
- **Input:** `blocks`, sorted disjoint `[start, end]`; `hole`, one `[start, end]`.
- **Output:** the remaining pieces.
- **Constraints:** `0 <= blocks.length <= 10000`.
- **Example:**

  ```text
  Input:  cutOut([[0, 5], [7, 10]], [3, 8])
  Output: [[0, 3], [8, 10]]
  Input:  cutOut([[0, 10]], [2, 4])
  Output: [[0, 2], [4, 10]]
  ```

- **Explanation:** The hole removes the end of the first block and the start of the second. In the second example it splits the block.
- **Hints:**
  - **Hint 1:** Treat every block on its own.
  - **Hint 2:** A block that ends before the hole or starts after it is kept whole.
  - **Hint 3:** Otherwise keep `[block.start, a]` if `block.start < a` and `[b, block.end]` if `block.end > b`.
- **Starter code:**

  ```js
  function cutOut(blocks, hole) {
    // TODO: return the pieces left after removing the hole
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Merge Adjacent Day Ranges

- **Difficulty:** Intermediate
- **Concepts:** integer ranges that touch
- **Problem description:** Leave requests are closed ranges of whole days. Merge ranges that overlap **or are adjacent** (one ends on day 4 and the next starts on day 5), and return the blocks sorted by start.
- **Input:** `ranges`, an array of `[firstDay, lastDay]`, any order.
- **Output:** merged blocks.
- **Constraints:** whole numbers; `0 <= ranges.length <= 10000`.
- **Example:**

  ```text
  Input:  mergeDayRanges([[1, 2], [3, 4], [6, 6]])
  Output: [[1, 4], [6, 6]]
  Input:  mergeDayRanges([[5, 5], [1, 2]])
  Output: [[1, 2], [5, 5]]
  ```

- **Explanation:** Days 1-2 and 3-4 follow each other without a free day, so they merge. Day 5 is separated from day 2 by days 3 and 4.
- **Hints:**
  - **Hint 1:** For whole days, the day after day 4 is day 5.
  - **Hint 2:** Adjacent counts as touching.
  - **Hint 3:** Merge when `start <= last.end + 1`.
- **Starter code:**

  ```js
  function mergeDayRanges(ranges) {
    // TODO: merge overlapping or adjacent day ranges
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Report the Missing Ranges

- **Difficulty:** Intermediate
- **Concepts:** gaps between numbers
- **Problem description:** `numbers` is sorted, distinct and lies inside `[low, high]`. Return the closed ranges of whole numbers inside `[low, high]` that are **missing** from it, in order.
- **Input:** `numbers`, sorted distinct whole numbers; `low`, `high`.
- **Output:** an array of `[first, last]` missing ranges.
- **Constraints:** `low <= high`; every number satisfies `low <= n <= high`.
- **Example:**

  ```text
  Input:  missingRanges([0, 1, 3, 50, 75], 0, 99)
  Output: [[2, 2], [4, 49], [51, 74], [76, 99]]
  Input:  missingRanges([], 1, 1)
  Output: [[1, 1]]
  ```

- **Explanation:** Between 1 and 3 only 2 is missing. After 75 the numbers 76 to 99 are missing.
- **Hints:**
  - **Hint 1:** Keep track of the next number you expect to see.
  - **Hint 2:** A number larger than the expected one leaves a gap before it.
  - **Hint 3:** On a gap push `[expected, n - 1]`; set `expected = n + 1`; after the loop add `[expected, high]` if `expected <= high`.
- **Starter code:**

  ```js
  function missingRanges(numbers, low, high) {
    // TODO: return the missing ranges
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Rooms Needed With a Cleaning Gap

- **Difficulty:** Intermediate
- **Concepts:** sweep line with adjusted ends
- **Problem description:** Meetings are half-open. After a meeting ends the room needs `gap` time units of cleaning before the next meeting can start in it. Return the fewest rooms needed.
- **Input:** `meetings`, an array of `[start, end]`; `gap`, a number `>= 0`.
- **Output:** a whole number of rooms.
- **Constraints:** `0 <= meetings.length <= 10000`.
- **Example:**

  ```text
  Input:  roomsWithCleaning([[0, 10], [11, 20]], 0)
  Output: 1
  Input:  roomsWithCleaning([[0, 10], [11, 20]], 2)
  Output: 2
  ```

- **Explanation:** With a gap of 2 the first room is busy until 12, which is after the second meeting starts at 11.
- **Hints:**
  - **Hint 1:** What is the room really busy for?
  - **Hint 2:** The busy interval is `[start, end + gap)`.
  - **Hint 3:** Run the usual sweep (ends before starts at equal times) on the adjusted intervals.
- **Starter code:**

  ```js
  function roomsWithCleaning(meetings, gap) {
    // TODO: sweep over [start, end + gap) intervals
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Team Free Time

- **Difficulty:** Medium
- **Concepts:** flatten many lists, merge, gaps
- **Problem description:** Each employee has a busy list of half-open `[start, end]` bookings (any order, may overlap). Return the stretches of positive length, strictly between the earliest start and the latest end of all bookings, when **everyone** is free.
- **Input:** `schedules`, an array of busy lists, one per employee.
- **Output:** a sorted array of `[start, end]` free stretches.
- **Constraints:** at most 100 employees with 100 bookings each.
- **Example:**

  ```text
  Input:  teamFreeTime([[[1, 3], [6, 7]], [[2, 4]], [[2, 5], [9, 12]]])
  Output: [[5, 6], [7, 9]]
  Input:  teamFreeTime([[[1, 2]], []])
  Output: []
  ```

- **Explanation:** Everyone's busy time merges into `[1,5] [6,7] [9,12]`; the holes between are 5 to 6 and 7 to 9.
- **Hints:**
  - **Hint 1:** Whose schedule a booking belongs to does not matter.
  - **Hint 2:** Put all bookings into one list, then merge.
  - **Hint 3:** The answer is the space between consecutive merged blocks.
- **Starter code:**

  ```js
  function teamFreeTime(schedules) {
    // TODO: flatten, merge, then list the gaps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Assign Meetings to Rooms

- **Difficulty:** Medium
- **Concepts:** heap of end times
- **Problem description:** Half-open meetings need rooms. Process meetings in order of start (ties by input position). A meeting takes the room that has been free the longest (smallest end time `<=` its start, ties by smaller room number); if no room is free, open a new room numbered 0, 1, 2 and so on. Return each meeting's room number in the input order.
- **Input:** `meetings`, an array of `[start, end]`.
- **Output:** an array of room numbers, one per meeting.
- **Constraints:** `0 <= meetings.length <= 10000`; use a min-heap keyed by end time.
- **Example:**

  ```text
  Input:  assignRooms([[0, 30], [5, 10], [15, 20]])
  Output: [0, 1, 1]
  Input:  assignRooms([[5, 10], [0, 30], [15, 20]])
  Output: [1, 0, 1]
  ```

- **Explanation:** At time 15 the room of the `(5,10)` meeting is free (10 <= 15) and the other is busy until 30.
- **Hints:**
  - **Hint 1:** Which busy room could free up first?
  - **Hint 2:** Keep `[endTime, roomNumber]` pairs in a min-heap.
  - **Hint 3:** Sort meeting indexes by start; if `heap.peek()[0] <= start` pop it and reuse its room; otherwise open a new room; push `[end, room]`.
- **Starter code:**

  ```js
  function assignRooms(meetings) {
    // TODO: sort indexes by start, use a min-heap of [end, room]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Peak Load of Overlapping Jobs

- **Difficulty:** Medium
- **Concepts:** weighted sweep line
- **Problem description:** A server runs jobs `[start, end, load]` (half-open). Return the highest total load on the server at any moment. A job ending at time `t` is gone at `t`.
- **Input:** `jobs`, an array of `[start, end, load]`.
- **Output:** a number.
- **Constraints:** `load >= 0`; `0 <= jobs.length <= 10000`.
- **Example:**

  ```text
  Input:  peakLoad([[1, 4, 2], [2, 5, 3], [4, 6, 1]])
  Output: 5
  Input:  peakLoad([[1, 2, 5], [2, 3, 4]])
  Output: 5
  ```

- **Explanation:** Between 2 and 4 the first two jobs run together (2 + 3). In the second example the jobs only touch.
- **Hints:**
  - **Hint 1:** Instead of +1 and -1, events carry the load.
  - **Hint 2:** A start adds the load; an end subtracts it.
  - **Hint 3:** Sort by time; at equal times the negative event goes first.
- **Starter code:**

  ```js
  function peakLoad(jobs) {
    // TODO: weighted events, sorted, running total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Highest Overlap After Each Booking

- **Difficulty:** Medium
- **Concepts:** online maximum, event map
- **Problem description:** Write a class `OverlapTracker` with `book(start, end)` (half-open). Every booking is accepted. After adding it, return the largest number of bookings that overlap at any single moment so far.
- **Input:** calls to `book(start, end)`.
- **Output:** a whole number per call.
- **Constraints:** at most 400 calls.
- **Example:**

  ```text
  Input:  book(10,20) book(50,60) book(10,40) book(5,15) book(5,10) book(25,55)
  Output: 1, 1, 2, 3, 3, 3
  Input:  book(1,2) book(2,3)
  Output: 1, 1
  ```

- **Explanation:** After `(5,15)`, the stretch 10 to 15 holds three bookings.
- **Hints:**
  - **Hint 1:** Store the change in overlap at each time point.
  - **Hint 2:** A `Map` from time to net change works; a start adds 1 and an end subtracts 1.
  - **Hint 3:** After each update, sort the times and sweep, tracking the running maximum.
- **Starter code:**

  ```js
  class OverlapTracker {
    constructor() {
      // TODO: remember the net change at each time point
    }

    book(start, end) {
      // TODO: update, then return the highest overlap so far
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Tightest Booking for Each Time

- **Difficulty:** Medium
- **Concepts:** offline queries, heap, sort both lists
- **Problem description:** For each query time, find the size of the smallest closed interval that contains it, where an interval `[l, r]` has size `r - l + 1`. Return `-1` when no interval contains the time. Answers go in query order.
- **Input:** `intervals`, an array of `[l, r]`; `queries`, an array of times.
- **Output:** an array of sizes.
- **Constraints:** up to 10000 of each; whole numbers.
- **Example:**

  ```text
  Input:  tightestFor([[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5])
  Output: [3, 3, 1, 4]
  Input:  tightestFor([], [7])
  Output: [-1]
  ```

- **Explanation:** At time 4, the one-day interval `[4,4]` is the tightest. At 5 only `[3,6]` (size 4) holds it.
- **Hints:**
  - **Hint 1:** Answering queries in sorted order lets you add each interval only once.
  - **Hint 2:** Keep candidates in a min-heap by size.
  - **Hint 3:** For each query in increasing time: push intervals with `l <= time`; pop tops whose `r < time`; answer the top's size or `-1`.
- **Starter code:**

  ```js
  function tightestFor(intervals, queries) {
    // TODO: sort intervals by start, queries by time, heap by size
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Fewest Taps to Water the Garden

- **Difficulty:** Medium
- **Concepts:** covering a range, intervals from centres
- **Problem description:** A garden spans the line from 0 to `n`. There is a tap at every whole position `i` in `0..n`; tap `i` waters the closed stretch `[i - ranges[i], i + ranges[i]]`. Return the fewest taps that water the entire garden, or `-1` if impossible.
- **Input:** `n`, a whole number; `ranges`, an array of `n + 1` non-negative numbers.
- **Output:** a whole number, or `-1`.
- **Constraints:** `0 <= n <= 10000`.
- **Example:**

  ```text
  Input:  fewestTaps(5, [3, 4, 1, 1, 0, 0])
  Output: 1
  Input:  fewestTaps(3, [0, 0, 0, 0])
  Output: -1
  ```

- **Explanation:** Tap 1 waters `[-3, 5]`, which covers the garden alone. With radius 0 everywhere, nothing covers a stretch.
- **Hints:**
  - **Hint 1:** Turn every tap into an interval.
  - **Hint 2:** For each left end keep the furthest right end that starts there.
  - **Hint 3:** Walk from 0: inside the current reach find the furthest right end; when the reach is used up, spend a tap and move to it; if you cannot move, answer `-1`.
- **Starter code:**

  ```js
  function fewestTaps(n, ranges) {
    // TODO: build furthest-reach per left end, then jump greedily
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Track Number Blocks as They Arrive

- **Difficulty:** Medium
- **Concepts:** online disjoint intervals
- **Problem description:** Write a class `NumberBlocks` with `addNumber(n)` and `getBlocks()`. Numbers arrive one at a time. `getBlocks()` returns the sorted, disjoint closed blocks `[first, last]` of consecutive whole numbers seen so far. Adding a number twice changes nothing.
- **Input:** calls to `addNumber(n)` with whole numbers `n >= 0`, and `getBlocks()`.
- **Output:** `getBlocks()` returns an array of blocks.
- **Constraints:** at most 3000 calls.
- **Example:**

  ```text
  Input:  addNumber 1, 3, 7, 2, 6, then getBlocks()
  Output: [[1, 3], [6, 7]]
  Input:  addNumber 5, 5, then getBlocks()
  Output: [[5, 5]]
  ```

- **Explanation:** Adding 2 joins `[1,1]` and `[3,3]`; adding 6 joins `[7,7]`.
- **Hints:**
  - **Hint 1:** A new number can start a block, extend one, or glue two together.
  - **Hint 2:** Find the first block that ends at `n - 1` or later.
  - **Hint 3:** If it starts at `n + 1` or earlier, widen it to include `n` and merge with the next block if they now touch; otherwise insert `[n, n]` before it.
- **Starter code:**

  ```js
  class NumberBlocks {
    constructor() {
      // TODO: keep a sorted list of blocks
    }

    addNumber(n) {
      // TODO: start, extend or glue blocks
    }

    getBlocks() {
      // TODO: return a copy of the blocks
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Best Two Events That Do Not Clash

- **Difficulty:** Medium
- **Concepts:** sort by end, prefix maximum, binary search
- **Problem description:** Each event is `[start, end, value]` with closed days. You may attend at most two events, and two events must not overlap (the second must start after the first ends). Return the largest total value.
- **Input:** `events`, an array of `[start, end, value]`.
- **Output:** a number.
- **Constraints:** `1 <= events.length <= 10000`; `value >= 0`.
- **Example:**

  ```text
  Input:  bestTwoValue([[1, 3, 2], [4, 5, 2], [2, 4, 3]])
  Output: 4
  Input:  bestTwoValue([[1, 3, 2], [4, 5, 2], [1, 5, 5]])
  Output: 5
  ```

- **Explanation:** In the first example, `[1,3]` and `[4,5]` can be combined (2 + 2); `[2,4]` clashes with both. In the second, the single event worth 5 beats any pair.
- **Hints:**
  - **Hint 1:** For each event, what is the best partner that finished earlier?
  - **Hint 2:** Sort by end and keep a prefix maximum of values.
  - **Hint 3:** Binary search for how many events end before this start, read the prefix maximum, and take the best of single and pair totals.
- **Starter code:**

  ```js
  function bestTwoValue(events) {
    // TODO: sort by end, prefix max, binary search a partner
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Attend the Most Daily Events

- **Difficulty:** Medium
- **Concepts:** greedy with a heap of end days
- **Problem description:** Each event `[startDay, endDay]` (closed) can be attended on any one day within it. You attend at most one event per day. Return the largest number of events you can attend.
- **Input:** `events`, an array of `[startDay, endDay]`.
- **Output:** a whole number.
- **Constraints:** `0 <= events.length <= 10000`; days are whole numbers up to 100000.
- **Example:**

  ```text
  Input:  maxEventsAttended([[1, 2], [2, 3], [3, 4]])
  Output: 3
  Input:  maxEventsAttended([[1, 2], [2, 2], [3, 3], [3, 4], [3, 4]])
  Output: 4
  ```

- **Explanation:** In the second example, days 1, 2, 3 and 4 each host one event; the last event has no free day left.
- **Hints:**
  - **Hint 1:** On each day, which available event is the most urgent?
  - **Hint 2:** The one whose last day comes soonest.
  - **Hint 3:** Sort by start; each day push the end days of events that have started, drop expired ones, then pop the smallest end day and attend it.
- **Starter code:**

  ```js
  function maxEventsAttended(events) {
    // TODO: day by day, heap of end days
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Build a Schedule Toolkit

- **Difficulty:** Medium
- **Concepts:** combining merge, total length, gaps and clash checks in one class
- **Problem description:** Write a class `Schedule` for half-open bookings. `add(start, end)` stores a booking (overlaps allowed). `busyBlocks()` returns the merged blocks. `totalBusy()` returns the total busy length. `freeBetween(from, to)` returns the free slots inside `[from, to]`. `canFit(start, end)` returns `true` when a booking would not clash with any stored one.
- **Input:** method calls as described.
- **Output:** as described per method.
- **Constraints:** at most 1000 bookings.
- **Example:**

  ```text
  Input:  add(9,11) add(10,12) add(14,15), then busyBlocks()
  Output: [[9, 12], [14, 15]]
  Input:  freeBetween(8, 16), canFit(12, 14), canFit(11, 13)
  Output: [[8, 9], [12, 14], [15, 16]], true, false
  ```

- **Explanation:** The first two bookings merge into 9 to 12. The slot 12 to 14 is free, and `(11, 13)` clashes with `(10, 12)`.
- **Hints:**
  - **Hint 1:** Store the raw bookings; compute the merged view when asked.
  - **Hint 2:** Write `busyBlocks()` first; the other two summaries use it.
  - **Hint 3:** `totalBusy` sums block lengths; `freeBetween` walks a cursor over the blocks; `canFit` checks each stored booking.
- **Starter code:**

  ```js
  class Schedule {
    constructor() {
      // TODO: store the raw bookings
    }

    add(start, end) {
      // TODO
    }

    busyBlocks() {
      // TODO: merged blocks
    }

    totalBusy() {
      // TODO
    }

    freeBetween(from, to) {
      // TODO
    }

    canFit(start, end) {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I wrote the closed or half-open rule before every solution.
- [ ] I can merge, find gaps, insert and intersect without looking at the lesson.
- [ ] I can explain when to sort by start and when by end.
- [ ] I can count simultaneous intervals with a sweep line and a heap.
- [ ] I compared at least three solutions with their brute-force versions.
- [ ] I can state the time and space of every solution and name `n`.

## Solutions and Explanations

### Solution 01: Days in a Trip

```js
const assert = require('node:assert/strict');

function tripDays(trip) {
  return trip[1] - trip[0] + 1;
}

assert.equal(tripDays([3, 5]), 3);
assert.equal(tripDays([4, 4]), 1);
assert.equal(tripDays([1, 31]), 31); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** In a closed interval both ends are days spent away, so the count of whole numbers from `a` to `b` is `b - a + 1`. The plain difference counts the gaps between days, not the days.

**Dry run:**

| Step | trip | trip[1] - trip[0] | result |
|---|---|---|---|
| call `tripDays([3, 5])` | [3, 5] | 2 | 2 + 1 = 3 |
| call `tripDays([4, 4])` | [4, 4] | 0 | 0 + 1 = 1 |

**Time complexity:** O(1). One subtraction and one addition.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A single-day trip returns 1.

**Additional test:** `tripDays([1, 31])` returns `31`.

### Solution 02: Do Two Bookings Clash

```js
const assert = require('node:assert/strict');

function bookingsClash(first, second) {
  return first[0] < second[1] && second[0] < first[1];
}

assert.equal(bookingsClash([9, 10], [10, 11]), false);
assert.equal(bookingsClash([9, 11], [10, 12]), true);
assert.equal(bookingsClash([1, 10], [3, 4]), true); // additional test: one inside the other
assert.equal(bookingsClash([5, 6], [1, 2]), false);
console.log('Solution 02: all tests passed');
```

**Approach:** Two half-open bookings are apart exactly when one ends at or before the other starts. Negating that gives "each starts before the other ends", which also handles one booking sitting inside the other.

**Dry run:**

| Step | first | second | first[0] < second[1] | second[0] < first[1] | result |
|---|---|---|---|---|---|
| touching | [9,10] | [10,11] | 9 < 11 true | 10 < 10 false | false |
| crossing | [9,11] | [10,12] | 9 < 12 true | 10 < 11 true | true |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Touching bookings do not clash; order of the arguments does not matter.

**Additional test:** `bookingsClash([1, 10], [3, 4])` returns `true`.

### Solution 03: Is One Booking Inside Another

```js
const assert = require('node:assert/strict');

function covers(outer, inner) {
  return outer[0] <= inner[0] && inner[1] <= outer[1];
}

assert.equal(covers([1, 10], [3, 4]), true);
assert.equal(covers([1, 5], [3, 8]), false);
assert.equal(covers([1, 5], [1, 5]), true); // additional test: identical
assert.equal(covers([3, 4], [1, 10]), false);
console.log('Solution 03: all tests passed');
```

**Approach:** `inner` is inside when it starts no earlier and ends no later than `outer`. Overlapping only needs one of the comparisons to cross; covering needs both to hold.

**Dry run:**

| Step | outer | inner | outer[0] <= inner[0] | inner[1] <= outer[1] | result |
|---|---|---|---|---|---|
| inside | [1,10] | [3,4] | 1 <= 3 true | 4 <= 10 true | true |
| pokes out | [1,5] | [3,8] | 1 <= 3 true | 8 <= 5 false | false |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Identical intervals cover each other; a longer inner interval never fits.

**Additional test:** `covers([1, 5], [1, 5])` returns `true`.

### Solution 04: Overlap Window of Two Bookings

```js
const assert = require('node:assert/strict');

function overlapOf(first, second) {
  const low = Math.max(first[0], second[0]);
  const high = Math.min(first[1], second[1]);
  if (low > high) {
    return null;
  }
  return [low, high];
}

assert.deepEqual(overlapOf([1, 5], [3, 8]), [3, 5]);
assert.equal(overlapOf([1, 2], [3, 4]), null);
assert.deepEqual(overlapOf([1, 3], [3, 6]), [3, 3]); // additional test: one shared point
assert.deepEqual(overlapOf([1, 10], [3, 4]), [3, 4]);
console.log('Solution 04: all tests passed');
```

**Approach:** The shared part cannot begin before either interval starts, so it begins at the later start; it cannot last past either end, so it ends at the earlier end. If that start is past that end, nothing is shared.

**Dry run:**

| Step | first | second | low | high | result |
|---|---|---|---|---|---|
| overlap | [1,5] | [3,8] | max(1,3)=3 | min(5,8)=5 | [3,5] |
| apart | [1,2] | [3,4] | max(1,3)=3 | min(2,4)=2 | 3 > 2, null |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary (the returned pair is the answer).

**Edge cases:** Touching closed intervals give a one-point overlap `[3, 3]`.

**Additional test:** `overlapOf([1, 3], [3, 6])` returns `[3, 3]`.

### Solution 05: Order Bookings by Start

```js
const assert = require('node:assert/strict');

function orderByStart(bookings) {
  return bookings.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
}

const input = [[3, 4], [1, 9], [1, 2]];
assert.deepEqual(orderByStart(input), [[1, 2], [1, 9], [3, 4]]);
assert.deepEqual(input[0], [3, 4]); // input unchanged
assert.deepEqual(orderByStart([]), []);
assert.deepEqual(orderByStart([[10, 11], [9, 20]]), [[9, 20], [10, 11]]); // additional test: 9 before 10 as numbers
console.log('Solution 05: all tests passed');
```

**Approach:** Copy first so the caller's array keeps its order, then sort with a numeric comparator. `a[0] - b[0]` is `0` for equal starts, which is falsy, so `||` falls through to the end comparison.

**Dry run:**

| Step | compared pair | start difference | end difference | decision |
|---|---|---|---|---|
| 1 | [1,9] vs [3,4] | -2 | not used | [1,9] first |
| 2 | [1,2] vs [1,9] | 0 | -7 | [1,2] first |

**Time complexity:** O(n log n) for the sort.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** An empty list returns an empty list; numbers compare numerically, not as text.

**Additional test:** `orderByStart([[10, 11], [9, 20]])` returns `[[9, 20], [10, 11]]`.

### Solution 06: Earliest Start, Latest End

```js
const assert = require('node:assert/strict');

function spanOf(bookings) {
  if (bookings.length === 0) {
    return null;
  }
  let earliest = bookings[0][0];
  let latest = bookings[0][1];
  for (let i = 1; i < bookings.length; i += 1) {
    earliest = Math.min(earliest, bookings[i][0]);
    latest = Math.max(latest, bookings[i][1]);
  }
  return [earliest, latest];
}

assert.deepEqual(spanOf([[5, 6], [1, 4], [2, 9]]), [1, 9]);
assert.equal(spanOf([]), null);
assert.deepEqual(spanOf([[4, 7]]), [4, 7]); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** Keep the smallest start and largest end seen so far, starting from the first booking. One pass is enough because the bookings are unsorted but the answer only needs two extremes.

**Dry run:**

| Step | booking | earliest | latest |
|---|---|---|---|
| start | [5,6] | 5 | 6 |
| i = 1 | [1,4] | 1 | 6 |
| i = 2 | [2,9] | 1 | 9 |

**Time complexity:** O(n), n = number of bookings.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty input returns `null`; a single booking returns itself.

**Additional test:** `spanOf([[4, 7]])` returns `[4, 7]`.

### Solution 07: First Clashing Pair

```js
const assert = require('node:assert/strict');

function firstClash(bookings) {
  const sorted = bookings.slice().sort((a, b) => a[0] - b[0]);
  for (let i = 1; i < sorted.length; i += 1) {
    if (sorted[i][0] < sorted[i - 1][1]) {
      return [sorted[i - 1], sorted[i]];
    }
  }
  return null;
}

assert.deepEqual(firstClash([[9, 11], [1, 3], [10, 12]]), [[9, 11], [10, 12]]);
assert.equal(firstClash([[1, 2], [2, 3]]), null);
assert.equal(firstClash([]), null);
assert.deepEqual(firstClash([[1, 10], [2, 3], [4, 5]]), [[1, 10], [2, 3]]); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** After sorting by start, if any two bookings clash then the one right after the earlier of them also clashes (it starts no later than the other). So only neighbours need checking.

**Dry run:**

| Step | i | previous | current | current.start < previous.end | action |
|---|---|---|---|---|---|
| sorted | | | | | [1,3] [9,11] [10,12] |
| 1 | 1 | [1,3] | [9,11] | 9 < 3 false | continue |
| 2 | 2 | [9,11] | [10,12] | 10 < 11 true | return pair |

**Time complexity:** O(n log n) for the sort, O(n) for the scan.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Empty or single list returns `null`; touching bookings do not clash.

**Additional test:** `firstClash([[1, 10], [2, 3], [4, 5]])` returns `[[1, 10], [2, 3]]`.

### Solution 08: Join Two Clashing Bookings

```js
const assert = require('node:assert/strict');

function joinIfOverlap(first, second) {
  const early = first[0] <= second[0] ? first : second;
  const late = early === first ? second : first;
  if (late[0] <= early[1]) {
    return [[early[0], Math.max(early[1], late[1])]];
  }
  return [[early[0], early[1]], [late[0], late[1]]];
}

assert.deepEqual(joinIfOverlap([1, 5], [3, 8]), [[1, 8]]);
assert.deepEqual(joinIfOverlap([5, 6], [1, 2]), [[1, 2], [5, 6]]);
assert.deepEqual(joinIfOverlap([1, 10], [2, 4]), [[1, 10]]); // additional test: inside
assert.deepEqual(joinIfOverlap([1, 3], [3, 4]), [[1, 4]]);
console.log('Solution 08: all tests passed');
```

**Approach:** Name the interval that starts first `early`. They overlap when `late` starts at or before `early` ends. The merged end is the larger end, because `late` may sit entirely inside `early`.

**Dry run (call joinIfOverlap([1, 10], [2, 4])):**

| Step | early | late | late[0] <= early[1] | result |
|---|---|---|---|---|
| choose order | [1,10] | [2,4] | 2 <= 10 true | merge |
| merged end | | | max(10, 4) = 10 | [[1,10]] |

**Time complexity:** O(1).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Touching intervals merge under the closed rule; equal starts pick `first` as early, which is harmless.

**Additional test:** `joinIfOverlap([1, 10], [2, 4])` returns `[[1, 10]]`.

### Solution 09: Convert Closed Days to Half-Open

```js
const assert = require('node:assert/strict');

function toHalfOpen(stays) {
  const converted = [];
  for (let i = 0; i < stays.length; i += 1) {
    converted.push([stays[i][0], stays[i][1] + 1]);
  }
  return converted;
}

const stays = [[3, 5], [7, 7]];
assert.deepEqual(toHalfOpen(stays), [[3, 6], [7, 8]]);
assert.deepEqual(stays, [[3, 5], [7, 7]]); // input unchanged
assert.deepEqual(toHalfOpen([]), []);
assert.deepEqual(toHalfOpen([[0, 0]]), [[0, 1]]); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** The closed range holds days `first` to `last`. The half-open range that holds the same days must end on the first day not included, which is `last + 1`. Each new pair is a fresh array, so the input is untouched.

**Dry run:**

| Step | stay | new pair pushed |
|---|---|---|
| i = 0 | [3,5] | [3,6] |
| i = 1 | [7,7] | [7,8] |

**Time complexity:** O(n), n = number of stays.

**Space complexity:** O(n) for the returned list.

**Edge cases:** Empty list; a one-day stay `[7, 7]` becomes length 1 (`[7, 8]`).

**Additional test:** `toHalfOpen([[0, 0]])` returns `[[0, 1]]`.

### Solution 10: Bookings Holding a Moment

```js
const assert = require('node:assert/strict');

function countHolding(bookings, moment) {
  let count = 0;
  for (let i = 0; i < bookings.length; i += 1) {
    if (bookings[i][0] <= moment && moment <= bookings[i][1]) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countHolding([[1, 5], [3, 8], [9, 10]], 4), 2);
assert.equal(countHolding([[1, 5], [5, 8]], 5), 2);
assert.equal(countHolding([], 3), 0);
assert.equal(countHolding([[1, 2]], 3), 0); // additional test: after the booking
console.log('Solution 10: all tests passed');
```

**Approach:** A closed interval contains the moment when the start is not after it and the end is not before it. Count the bookings that satisfy both.

**Dry run (moment 4):**

| Step | booking | start <= 4 | 4 <= end | count |
|---|---|---|---|---|
| [1,5] | | true | true | 1 |
| [3,8] | | true | true | 2 |
| [9,10] | | false | true | 2 |

**Time complexity:** O(n), n = number of bookings.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A moment equal to an end or a start is included; empty list gives 0.

**Additional test:** `countHolding([[1, 2]], 3)` returns `0`.

### Solution 11: Fix the Missing Sort

```js
const assert = require('node:assert/strict');

function mergeFixed(intervals) {
  const sorted = intervals.slice().sort((a, b) => a[0] - b[0]);
  const merged = [];
  for (let i = 0; i < sorted.length; i += 1) {
    const last = merged[merged.length - 1];
    if (last !== undefined && sorted[i][0] <= last[1]) {
      last[1] = Math.max(last[1], sorted[i][1]);
    } else {
      merged.push([sorted[i][0], sorted[i][1]]);
    }
  }
  return merged;
}

const input = [[8, 10], [1, 3], [2, 6]];
assert.deepEqual(mergeFixed(input), [[1, 6], [8, 10]]);
assert.deepEqual(input[0], [8, 10]);
assert.deepEqual(mergeFixed([[5, 6]]), [[5, 6]]);
assert.deepEqual(mergeFixed([[6, 7], [1, 2], [2, 6]]), [[1, 7]]); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** The merge only looks at the last block, which is valid only when starts arrive in order. The fix is a sorted copy; everything else stays the same.

**Dry run (sorted copy `[1,3] [2,6] [8,10]`):**

| Step | interval | last block | action | merged after |
|---|---|---|---|---|
| 1 | [1,3] | none | new | [1,3] |
| 2 | [2,6] | [1,3] | 2 <= 3, end = 6 | [1,6] |
| 3 | [8,10] | [1,6] | 8 > 6, new | [1,6] [8,10] |

**Time complexity:** O(n log n), n = number of intervals.

**Space complexity:** O(n) auxiliary.

**Edge cases:** Empty list returns `[]`; the input is left in its original order.

**Additional test:** `mergeFixed([[6, 7], [1, 2], [2, 6]])` returns `[[1, 7]]`.

### Solution 12: Fix the Shrinking End

```js
const assert = require('node:assert/strict');

function mergeKeepEnd(sortedIntervals) {
  const merged = [];
  for (let i = 0; i < sortedIntervals.length; i += 1) {
    const last = merged[merged.length - 1];
    if (last !== undefined && sortedIntervals[i][0] <= last[1]) {
      last[1] = Math.max(last[1], sortedIntervals[i][1]);
    } else {
      merged.push([sortedIntervals[i][0], sortedIntervals[i][1]]);
    }
  }
  return merged;
}

assert.deepEqual(mergeKeepEnd([[1, 10], [2, 4], [12, 13]]), [[1, 10], [12, 13]]);
assert.deepEqual(mergeKeepEnd([[1, 2], [2, 3]]), [[1, 3]]);
assert.deepEqual(mergeKeepEnd([]), []);
assert.deepEqual(mergeKeepEnd([[1, 9], [2, 3], [4, 5]]), [[1, 9]]); // additional test: two inner intervals
console.log('Solution 12: all tests passed');
```

**Approach:** Assigning the newest end shrinks the block whenever the new interval sits inside it. `Math.max` keeps the furthest reach seen so far, which is the only number that decides whether the next interval overlaps.

**Dry run:**

| Step | interval | last block | buggy end | fixed end |
|---|---|---|---|---|
| 1 | [1,10] | none | new [1,10] | new [1,10] |
| 2 | [2,4] | [1,10] | 4 (shrunk) | max(10,4) = 10 |
| 3 | [12,13] | [1,10] / [1,4] | new | new |

**Time complexity:** O(n), n = number of intervals (input is sorted).

**Space complexity:** O(n) auxiliary for the result.

**Edge cases:** Several inner intervals in a row keep the block intact; an empty list returns `[]`.

**Additional test:** `mergeKeepEnd([[1, 9], [2, 3], [4, 5]])` returns `[[1, 9]]`.

### Solution 13: Merge Sorted Bookings

```js
const assert = require('node:assert/strict');

function mergeSortedBookings(sortedBookings) {
  const merged = [];
  for (let i = 0; i < sortedBookings.length; i += 1) {
    const start = sortedBookings[i][0];
    const end = sortedBookings[i][1];
    const last = merged[merged.length - 1];
    if (last !== undefined && start <= last[1]) {
      last[1] = Math.max(last[1], end);
    } else {
      merged.push([start, end]);
    }
  }
  return merged;
}

const input = [[1, 3], [2, 5], [5, 6], [9, 10]];
assert.deepEqual(mergeSortedBookings(input), [[1, 6], [9, 10]]);
assert.deepEqual(input[1], [2, 5]); // input untouched
assert.deepEqual(mergeSortedBookings([]), []);
assert.deepEqual(mergeSortedBookings([[1, 1], [1, 1]]), [[1, 1]]); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** With sorted starts the last block holds all the information needed. Pushing a fresh `[start, end]` means later `last[1] = ...` edits the copy, not the caller's interval.

**Dry run:**

| Step | interval | last block | action | merged after |
|---|---|---|---|---|
| 1 | [1,3] | none | new | [1,3] |
| 2 | [2,5] | [1,3] | end = 5 | [1,5] |
| 3 | [5,6] | [1,5] | 5 <= 5, end = 6 | [1,6] |
| 4 | [9,10] | [1,6] | new | [1,6] [9,10] |

**Time complexity:** O(n), n = number of bookings.

**Space complexity:** O(n) auxiliary for the result.

**Edge cases:** Empty list; identical intervals merge into one.

**Additional test:** `mergeSortedBookings([[1, 1], [1, 1]])` returns `[[1, 1]]`.

### Solution 14: Count the Merged Blocks

```js
const assert = require('node:assert/strict');

function countBlocks(intervals) {
  if (intervals.length === 0) {
    return 0;
  }
  const sorted = intervals.slice().sort((a, b) => a[0] - b[0]);
  let blocks = 1;
  let currentEnd = sorted[0][1];
  for (let i = 1; i < sorted.length; i += 1) {
    if (sorted[i][0] > currentEnd) {
      blocks += 1;
      currentEnd = sorted[i][1];
    } else {
      currentEnd = Math.max(currentEnd, sorted[i][1]);
    }
  }
  return blocks;
}

assert.equal(countBlocks([[1, 3], [2, 6], [8, 10], [15, 18]]), 3);
assert.equal(countBlocks([]), 0);
assert.equal(countBlocks([[1, 4], [4, 5]]), 1);
assert.equal(countBlocks([[5, 6], [1, 2], [3, 4]]), 3); // additional test: unsorted, all apart
console.log('Solution 14: all tests passed');
```

**Approach:** A new block begins exactly when an interval starts after the furthest end so far. So the answer needs only a counter and the current end, not the blocks themselves.

**Dry run:**

| Step | interval | currentEnd before | start > end? | blocks after | currentEnd after |
|---|---|---|---|---|---|
| start | [1,3] | | | 1 | 3 |
| 1 | [2,6] | 3 | 2 > 3 no | 1 | 6 |
| 2 | [8,10] | 6 | yes | 2 | 10 |
| 3 | [15,18] | 10 | yes | 3 | 18 |

**Time complexity:** O(n log n) for the sort.

**Space complexity:** O(n) auxiliary for the sorted copy (the counting itself uses O(1)).

**Edge cases:** Empty list is 0; touching intervals merge, so `[[1,4],[4,5]]` is one block.

**Additional test:** `countBlocks([[5, 6], [1, 2], [3, 4]])` returns `3`.

### Solution 15: Trace the Merge Steps

```js
const assert = require('node:assert/strict');

function traceMerge(sortedIntervals) {
  const lines = [];
  let blockEnd = 0;
  for (let i = 0; i < sortedIntervals.length; i += 1) {
    const start = sortedIntervals[i][0];
    const end = sortedIntervals[i][1];
    if (i > 0 && start <= blockEnd) {
      blockEnd = Math.max(blockEnd, end);
      lines.push('join, end ' + blockEnd);
    } else {
      blockEnd = end;
      lines.push('new [' + start + ',' + end + ']');
    }
  }
  return lines;
}

assert.deepEqual(traceMerge([[1, 3], [2, 6], [8, 10]]), ['new [1,3]', 'join, end 6', 'new [8,10]']);
assert.deepEqual(traceMerge([[1, 10], [2, 4]]), ['new [1,10]', 'join, end 10']);
assert.deepEqual(traceMerge([]), []);
assert.deepEqual(traceMerge([[1, 2], [2, 3], [3, 4]]), ['new [1,2]', 'join, end 3', 'join, end 4']); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** The merge only needs the open block's end. Each interval either overlaps it (update the end with `Math.max`, log `join`) or starts a new block (replace the end, log `new`). The first interval always opens a block, which `i > 0` guarantees.

**Dry run:**

| Step | interval | blockEnd before | start <= blockEnd? | line added |
|---|---|---|---|---|
| 0 | [1,3] | - | first one | new [1,3] |
| 1 | [2,6] | 3 | yes | join, end 6 |
| 2 | [8,10] | 6 | no | new [8,10] |

**Time complexity:** O(n), n = number of intervals.

**Space complexity:** O(n) for the lines.

**Edge cases:** Empty list returns `[]`; touching intervals join.

**Additional test:** `traceMerge([[1, 2], [2, 3], [3, 4]])` returns `['new [1,2]', 'join, end 3', 'join, end 4']`.

### Solution 16: Normalize Reversed Bookings

```js
const assert = require('node:assert/strict');

function normalizeAndMerge(bookings) {
  const cleaned = [];
  for (let i = 0; i < bookings.length; i += 1) {
    cleaned.push([Math.min(bookings[i][0], bookings[i][1]), Math.max(bookings[i][0], bookings[i][1])]);
  }
  cleaned.sort((a, b) => a[0] - b[0]);
  const merged = [];
  for (let i = 0; i < cleaned.length; i += 1) {
    const last = merged[merged.length - 1];
    if (last !== undefined && cleaned[i][0] <= last[1]) {
      last[1] = Math.max(last[1], cleaned[i][1]);
    } else {
      merged.push(cleaned[i]);
    }
  }
  return merged;
}

assert.deepEqual(normalizeAndMerge([[5, 2], [1, 3], [8, 9]]), [[1, 5], [8, 9]]);
assert.deepEqual(normalizeAndMerge([[4, 4]]), [[4, 4]]);
assert.deepEqual(normalizeAndMerge([]), []);
assert.deepEqual(normalizeAndMerge([[9, 7], [6, 7]]), [[6, 9]]); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** Clean first, merge second. Taking the minimum and maximum of each pair gives the true start and end whichever order was typed. The cleaned pairs are new arrays, so editing them while merging cannot damage the input.

**Dry run:**

| Step | pair | cleaned | merged after |
|---|---|---|---|
| clean | [5,2], [1,3], [8,9] | [2,5], [1,3], [8,9] | |
| sort | | [1,3], [2,5], [8,9] | |
| 1 | [1,3] | | [1,3] |
| 2 | [2,5] | | [1,5] |
| 3 | [8,9] | | [1,5] [8,9] |

**Time complexity:** O(n log n).

**Space complexity:** O(n) auxiliary.

**Edge cases:** A pair with equal numbers stays; empty list returns `[]`.

**Additional test:** `normalizeAndMerge([[9, 7], [6, 7]])` returns `[[6, 9]]`.

### Solution 17: Merge Single-Moment Bookings

```js
const assert = require('node:assert/strict');

function mergeWithMoments(items) {
  const pairs = [];
  for (let i = 0; i < items.length; i += 1) {
    if (Array.isArray(items[i])) {
      pairs.push([items[i][0], items[i][1]]);
    } else {
      pairs.push([items[i], items[i]]);
    }
  }
  pairs.sort((a, b) => a[0] - b[0]);
  const merged = [];
  for (let i = 0; i < pairs.length; i += 1) {
    const last = merged[merged.length - 1];
    if (last !== undefined && pairs[i][0] <= last[1]) {
      last[1] = Math.max(last[1], pairs[i][1]);
    } else {
      merged.push(pairs[i]);
    }
  }
  return merged;
}

assert.deepEqual(mergeWithMoments([3, [1, 2], [3, 5], 8]), [[1, 2], [3, 5], [8, 8]]);
assert.deepEqual(mergeWithMoments([2, 2, 3]), [[2, 2], [3, 3]]);
assert.deepEqual(mergeWithMoments([]), []);
assert.deepEqual(mergeWithMoments([5]), [[5, 5]]); // additional test
console.log('Solution 17: all tests passed');
```

**Approach:** A moment is just an interval whose start equals its end, so converting everything to pairs lets the ordinary merge run. Zero-length intervals merge when another touches them (closed rule).

**Dry run:**

| Step | pairs after conversion and sort | action | merged after |
|---|---|---|---|
| 1 | [1,2] | new | [1,2] |
| 2 | [3,3] | 3 > 2, new | [1,2] [3,3] |
| 3 | [3,5] | 3 <= 3, end = 5 | [1,2] [3,5] |
| 4 | [8,8] | 8 > 5, new | [1,2] [3,5] [8,8] |

**Time complexity:** O(n log n).

**Space complexity:** O(n) auxiliary.

**Edge cases:** Duplicate moments collapse, but 2 and 3 stay apart (the line is continuous, so there is a gap between them); a lone moment becomes `[n, n]`.

**Additional test:** `mergeWithMoments([5])` returns `[[5, 5]]`.

### Solution 18: Start and Length to Intervals

```js
const assert = require('node:assert/strict');

function anyClash(bookings) {
  const intervals = [];
  for (let i = 0; i < bookings.length; i += 1) {
    intervals.push([bookings[i][0], bookings[i][0] + bookings[i][1]]);
  }
  intervals.sort((a, b) => a[0] - b[0]);
  for (let i = 1; i < intervals.length; i += 1) {
    if (intervals[i][0] < intervals[i - 1][1]) {
      return true;
    }
  }
  return false;
}

assert.equal(anyClash([[9, 2], [10, 1]]), true);
assert.equal(anyClash([[9, 1], [10, 1]]), false);
assert.equal(anyClash([]), false);
assert.equal(anyClash([[1, 10], [3, 1], [20, 2]]), true); // additional test: inner booking
console.log('Solution 18: all tests passed');
```

**Approach:** Convert to `[start, start + length)`, sort by start, and compare neighbours. If any pair clashes, a neighbouring pair does (Problem 07).

**Dry run (`[[9,2],[10,1]]`):**

| Step | intervals | check | result |
|---|---|---|---|
| convert | [9,11], [10,11] | | |
| i = 1 | previous [9,11], current [10,11] | 10 < 11 true | return true |

**Time complexity:** O(n log n).

**Space complexity:** O(n) auxiliary.

**Edge cases:** Empty or single list is `false`; back-to-back bookings are fine.

**Additional test:** `anyClash([[1, 10], [3, 1], [20, 2]])` returns `true`.

### Solution 19: Count Clashing Pairs by Brute Force

```js
const assert = require('node:assert/strict');

function countClashingPairs(bookings) {
  let pairs = 0;
  for (let i = 0; i < bookings.length; i += 1) {
    for (let j = i + 1; j < bookings.length; j += 1) {
      if (bookings[i][0] < bookings[j][1] && bookings[j][0] < bookings[i][1]) {
        pairs += 1;
      }
    }
  }
  return pairs;
}

assert.equal(countClashingPairs([[1, 4], [2, 5], [6, 7], [3, 8]]), 4);
assert.equal(countClashingPairs([]), 0);
assert.equal(countClashingPairs([[1, 2], [2, 3]]), 0);
assert.equal(countClashingPairs([[1, 9], [2, 8], [3, 7]]), 3); // additional test: all nested
console.log('Solution 19: all tests passed');
```

**Approach:** Check every unordered pair once with the half-open clash test. It is simple and correct, but the work grows with n squared, which is why sorting-based solutions matter.

**Dry run (first booking `[1,4]` as `i`):**

| Step | i | j | bookings[j] | clash? | pairs |
|---|---|---|---|---|---|
| 1 | [1,4] | 1 | [2,5] | yes | 1 |
| 2 | [1,4] | 2 | [6,7] | no | 1 |
| 3 | [1,4] | 3 | [3,8] | yes | 2 |

(The other starts add 2 more: [2,5] with [3,8], and [6,7] with [3,8].)

**Time complexity:** O(n²) pair checks, n = number of bookings.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Touching bookings do not count; fewer than two bookings gives 0.

**Additional test:** `countClashingPairs([[1, 9], [2, 8], [3, 7]])` returns `3`.

### Solution 20: Compress Numbers into Ranges

```js
const assert = require('node:assert/strict');

function compressRuns(numbers) {
  const runs = [];
  if (numbers.length === 0) {
    return runs;
  }
  let runStart = numbers[0];
  for (let i = 1; i < numbers.length; i += 1) {
    if (numbers[i] !== numbers[i - 1] + 1) {
      runs.push([runStart, numbers[i - 1]]);
      runStart = numbers[i];
    }
  }
  runs.push([runStart, numbers[numbers.length - 1]]);
  return runs;
}

assert.deepEqual(compressRuns([1, 2, 3, 7, 9, 10]), [[1, 3], [7, 7], [9, 10]]);
assert.deepEqual(compressRuns([]), []);
assert.deepEqual(compressRuns([5]), [[5, 5]]);
assert.deepEqual(compressRuns([-2, -1, 0, 4]), [[-2, 0], [4, 4]]); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** A run ends whenever the next number is not exactly one more than the previous. At a break, close the run with the previous number and open a new one. The last run is closed after the loop.

**Dry run:**

| i | number | previous + 1 | break? | runs after | runStart |
|---|---|---|---|---|---|
| start | 1 | | | | 1 |
| 1 | 2 | 2 | no | | 1 |
| 2 | 3 | 3 | no | | 1 |
| 3 | 7 | 4 | yes | [1,3] | 7 |
| 4 | 9 | 8 | yes | [1,3] [7,7] | 9 |
| 5 | 10 | 10 | no | | 9 |

After the loop `[9, 10]` is pushed.

**Time complexity:** O(n), n = number of values.

**Space complexity:** O(r) auxiliary for r runs (the output).

**Edge cases:** Empty input; a single number; negatives work.

**Additional test:** `compressRuns([-2, -1, 0, 4])` returns `[[-2, 0], [4, 4]]`.

### Solution 21: Merge Overlapping Bookings

```js
const assert = require('node:assert/strict');

function mergeBookings(bookings) {
  const sorted = bookings.slice().sort((a, b) => a[0] - b[0]);
  const merged = [];
  for (let i = 0; i < sorted.length; i += 1) {
    const last = merged[merged.length - 1];
    if (last !== undefined && sorted[i][0] <= last[1]) {
      last[1] = Math.max(last[1], sorted[i][1]);
    } else {
      merged.push([sorted[i][0], sorted[i][1]]);
    }
  }
  return merged;
}

assert.deepEqual(mergeBookings([[1, 3], [2, 6], [8, 10], [15, 18]]), [[1, 6], [8, 10], [15, 18]]);
assert.deepEqual(mergeBookings([[1, 4], [4, 5]]), [[1, 5]]);
assert.deepEqual(mergeBookings([]), []);
assert.deepEqual(mergeBookings([[9, 10], [1, 20], [3, 4]]), [[1, 20]]); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** Sorting by start means anything that overlaps the open block begins at or before that block's end. Each interval either stretches the block (end = larger end) or begins a new one.

**Dry run:**

| Step | interval | last block | action | merged after |
|---|---|---|---|---|
| 1 | [1,3] | none | new | [1,3] |
| 2 | [2,6] | [1,3] | end = 6 | [1,6] |
| 3 | [8,10] | [1,6] | new | [1,6] [8,10] |
| 4 | [15,18] | [8,10] | new | [1,6] [8,10] [15,18] |

**Time complexity:** O(n log n), n = number of bookings.

**Space complexity:** O(n) auxiliary.

**Edge cases:** Empty list; one interval swallowing the rest; touching intervals merge.

**Additional test:** `mergeBookings([[9, 10], [1, 20], [3, 4]])` returns `[[1, 20]]`.

### Solution 22: Total Booked Time

```js
const assert = require('node:assert/strict');

function totalBooked(bookings) {
  const sorted = bookings.slice().sort((a, b) => a[0] - b[0]);
  let total = 0;
  let coveredUntil = -Infinity;
  for (let i = 0; i < sorted.length; i += 1) {
    const newStart = Math.max(sorted[i][0], coveredUntil);
    if (sorted[i][1] > newStart) {
      total += sorted[i][1] - newStart;
      coveredUntil = sorted[i][1];
    }
  }
  return total;
}

assert.equal(totalBooked([[1, 3], [2, 6], [8, 10]]), 7);
assert.equal(totalBooked([[1, 2], [2, 3]]), 2);
assert.equal(totalBooked([]), 0);
assert.equal(totalBooked([[1, 10], [2, 4]]), 9); // additional test: inner booking adds nothing
console.log('Solution 22: all tests passed');
```

**Approach:** Keep `coveredUntil`, the furthest point already counted. Each booking adds only the part beyond it, `end - max(start, coveredUntil)`, when that part is positive. Overlaps are therefore counted once.

**Dry run:**

| Step | interval | newStart | added | total | coveredUntil |
|---|---|---|---|---|---|
| 1 | [1,3] | 1 | 2 | 2 | 3 |
| 2 | [2,6] | 3 | 3 | 5 | 6 |
| 3 | [8,10] | 8 | 2 | 7 | 10 |

**Time complexity:** O(n log n).

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Empty list returns 0; an interval inside the covered part adds nothing.

**Additional test:** `totalBooked([[1, 10], [2, 4]])` returns `9`.

### Solution 23: Insert a New Booking

```js
const assert = require('node:assert/strict');

function insertBooking(blocks, newcomer) {
  const result = [];
  let start = newcomer[0];
  let end = newcomer[1];
  let i = 0;
  while (i < blocks.length && blocks[i][1] < start) {
    result.push(blocks[i]);
    i += 1;
  }
  while (i < blocks.length && blocks[i][0] <= end) {
    start = Math.min(start, blocks[i][0]);
    end = Math.max(end, blocks[i][1]);
    i += 1;
  }
  result.push([start, end]);
  while (i < blocks.length) {
    result.push(blocks[i]);
    i += 1;
  }
  return result;
}

assert.deepEqual(insertBooking([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]]);
assert.deepEqual(insertBooking([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]), [[1, 2], [3, 10], [12, 16]]);
assert.deepEqual(insertBooking([], [5, 7]), [[5, 7]]);
assert.deepEqual(insertBooking([[3, 4]], [1, 2]), [[1, 2], [3, 4]]); // additional test: goes first
console.log('Solution 23: all tests passed');
```

**Approach:** The list is sorted and disjoint, so blocks fall into three consecutive groups relative to the newcomer: ending before it, overlapping it, starting after it. Copy the first group, fold the second into the newcomer, then copy the third.

**Dry run (insert `[4,8]`):**

| Step | block | group | newcomer after | result after |
|---|---|---|---|---|
| 1 | [1,2] | ends before 4 | [4,8] | [1,2] |
| 2 | [3,5] | 3 <= 8 overlaps | [3,8] | [1,2] |
| 3 | [6,7] | overlaps | [3,8] | [1,2] |
| 4 | [8,10] | 8 <= 8 overlaps | [3,10] | [1,2] |
| 5 | [12,16] | 12 > 10, after | pushed [3,10] | [1,2] [3,10] [12,16] |

**Time complexity:** O(n), n = number of blocks, one pass.

**Space complexity:** O(n) for the result.

**Edge cases:** Empty list; newcomer before everything or after everything; touching blocks are absorbed.

**Additional test:** `insertBooking([[3, 4]], [1, 2])` returns `[[1, 2], [3, 4]]`.

### Solution 24: Free Slots Inside Working Hours

```js
const assert = require('node:assert/strict');

function freeSlots(bookings, dayStart, dayEnd) {
  const sorted = bookings.slice().sort((a, b) => a[0] - b[0]);
  const slots = [];
  let cursor = dayStart;
  for (let i = 0; i < sorted.length && cursor < dayEnd; i += 1) {
    if (sorted[i][0] > cursor) {
      slots.push([cursor, Math.min(sorted[i][0], dayEnd)]);
    }
    cursor = Math.max(cursor, sorted[i][1]);
  }
  if (cursor < dayEnd) {
    slots.push([cursor, dayEnd]);
  }
  return slots;
}

assert.deepEqual(freeSlots([[9, 10], [12, 13], [9, 11]], 8, 18), [[8, 9], [11, 12], [13, 18]]);
assert.deepEqual(freeSlots([[20, 22]], 8, 18), [[8, 18]]);
assert.deepEqual(freeSlots([], 8, 18), [[8, 18]]);
assert.deepEqual(freeSlots([[6, 9], [17, 19]], 8, 18), [[9, 17]]); // additional test: partly outside
console.log('Solution 24: all tests passed');
```

**Approach:** The `cursor` is the first moment not yet known to be busy. A booking that starts after it leaves a free slot, clipped to the day. Then the cursor jumps to the furthest end seen. After the loop any time left before `dayEnd` is free.

**Dry run (`[[9,10],[12,13],[9,11]]`, day 8 to 18):**

| Step | booking (sorted) | cursor before | gap recorded | cursor after |
|---|---|---|---|---|
| 1 | [9,10] | 8 | [8,9] | 10 |
| 2 | [9,11] | 10 | none (9 <= 10) | 11 |
| 3 | [12,13] | 11 | [11,12] | 13 |
| end | | 13 | [13,18] | |

**Time complexity:** O(n log n).

**Space complexity:** O(n) auxiliary.

**Edge cases:** Bookings entirely before or after the day change nothing; a booking covering the whole day returns `[]`.

**Additional test:** `freeSlots([[6, 9], [17, 19]], 8, 18)` returns `[[9, 17]]`.

### Solution 25: Overlaps of Two Schedules

```js
const assert = require('node:assert/strict');

function commonBusy(first, second) {
  const shared = [];
  let i = 0;
  let j = 0;
  while (i < first.length && j < second.length) {
    const low = Math.max(first[i][0], second[j][0]);
    const high = Math.min(first[i][1], second[j][1]);
    if (low <= high) {
      shared.push([low, high]);
    }
    if (first[i][1] < second[j][1]) {
      i += 1;
    } else {
      j += 1;
    }
  }
  return shared;
}

assert.deepEqual(commonBusy([[1, 3], [5, 8]], [[2, 6], [7, 9]]), [[2, 3], [5, 6], [7, 8]]);
assert.deepEqual(commonBusy([], [[1, 2]]), []);
assert.deepEqual(commonBusy([[1, 10]], [[2, 3], [5, 6]]), [[2, 3], [5, 6]]); // additional test: one long interval
console.log('Solution 25: all tests passed');
```

**Approach:** Compare the current interval of each list. Their shared part is `[later start, earlier end]` if valid. The interval that ends first cannot overlap any later interval of the other list, so its pointer advances.

**Dry run:**

| Step | i | j | low | high | recorded | pointer moved |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | max(1,2)=2 | min(3,6)=3 | [2,3] | i |
| 2 | 1 | 0 | max(5,2)=5 | min(8,6)=6 | [5,6] | j |
| 3 | 1 | 1 | max(5,7)=7 | min(8,9)=8 | [7,8] | i |

**Time complexity:** O(n + m), lists of lengths n and m.

**Space complexity:** O(1) auxiliary besides the answer.

**Edge cases:** Either list empty; one long interval overlapping many short ones keeps its pointer.

**Additional test:** `commonBusy([[1, 10]], [[2, 3], [5, 6]])` returns `[[2, 3], [5, 6]]`.

### Solution 26: Most Bookings at One Moment

```js
const assert = require('node:assert/strict');

function peakCount(bookings) {
  let peak = 0;
  for (let i = 0; i < bookings.length; i += 1) {
    let active = 0;
    for (let j = 0; j < bookings.length; j += 1) {
      if (bookings[j][0] <= bookings[i][0] && bookings[i][0] < bookings[j][1]) {
        active += 1;
      }
    }
    peak = Math.max(peak, active);
  }
  return peak;
}

assert.equal(peakCount([[1, 4], [2, 5], [4, 6], [3, 7]]), 3);
assert.equal(peakCount([[1, 2], [2, 3]]), 1);
assert.equal(peakCount([]), 0);
console.log('Solution 26: all tests passed');
```

**Approach:** The busiest moment always occurs at some start time, so count how many bookings are active at each start. Simple, but it checks n bookings for each of n starts.

**Dry run:**

| Step | start tested | active bookings | peak |
|---|---|---|---|
| 1 | 1 | [1,4] | 1 |
| 2 | 2 | [1,4] [2,5] | 2 |
| 3 | 4 | [2,5] [4,6] [3,7] | 3 |
| 4 | 3 | [1,4] [2,5] [3,7] | 3 |

**Time complexity:** O(n²), n = number of bookings.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty list is 0; back-to-back bookings do not count together.

**Additional test:** `peakCount([[1, 9], [2, 8], [3, 7]])` is `3`, checked in the improved version.

#### Improved approach: sorted starts and ends

```js
const assert = require('node:assert/strict');

function peakCount(bookings) {
  const starts = bookings.map((b) => b[0]).sort((a, b) => a - b);
  const ends = bookings.map((b) => b[1]).sort((a, b) => a - b);
  let active = 0;
  let peak = 0;
  let endIndex = 0;
  for (let s = 0; s < starts.length; s += 1) {
    while (endIndex < ends.length && ends[endIndex] <= starts[s]) {
      active -= 1;
      endIndex += 1;
    }
    active += 1;
    peak = Math.max(peak, active);
  }
  return peak;
}

assert.equal(peakCount([[1, 4], [2, 5], [4, 6], [3, 7]]), 3);
assert.equal(peakCount([[1, 2], [2, 3]]), 1);
assert.equal(peakCount([]), 0);
assert.equal(peakCount([[1, 9], [2, 8], [3, 7]]), 3);
console.log('Solution 26 (improved): all tests passed');
```

**Trade-offs:** O(n log n) time for the two sorts and one merge-like pass, O(n) space for the two lists. Before each start, every booking that has already ended (`end <= start`) is retired, so `active` is the number alive at that start.

### Solution 27: Remove Covered Bookings

```js
const assert = require('node:assert/strict');

function countUncovered(bookings) {
  const sorted = bookings.slice().sort((a, b) => a[0] - b[0] || b[1] - a[1]);
  let remaining = 0;
  let furthestEnd = -Infinity;
  for (let i = 0; i < sorted.length; i += 1) {
    if (sorted[i][1] > furthestEnd) {
      remaining += 1;
      furthestEnd = sorted[i][1];
    }
  }
  return remaining;
}

assert.equal(countUncovered([[1, 4], [3, 6], [2, 8]]), 2);
assert.equal(countUncovered([[1, 2], [1, 2]]), 1);
assert.equal(countUncovered([]), 0);
assert.equal(countUncovered([[1, 10], [1, 3], [5, 6]]), 1); // additional test: same start, longer first
console.log('Solution 27: all tests passed');
```

**Approach:** Sort by start ascending and, for equal starts, by end descending, so a covering booking always comes earlier. Any booking whose end does not pass the furthest end seen is covered by an earlier one.

**Dry run (sorted `[1,4] [2,8] [3,6]`):**

| Step | booking | furthestEnd before | covered? | remaining |
|---|---|---|---|---|
| 1 | [1,4] | -Infinity | no | 1 |
| 2 | [2,8] | 4 | no (8 > 4) | 2 |
| 3 | [3,6] | 8 | yes (6 <= 8) | 2 |

**Time complexity:** O(n log n).

**Space complexity:** O(n) auxiliary.

**Edge cases:** Duplicates keep one; with equal starts the longer one is seen first so the shorter is covered.

**Additional test:** `countUncovered([[1, 10], [1, 3], [5, 6]])` returns `1`.

### Solution 28: Days With Double Bookings

```js
const assert = require('node:assert/strict');

function doubleBookedDays(dayCount, stays) {
  const diff = new Array(dayCount + 2).fill(0);
  for (let i = 0; i < stays.length; i += 1) {
    diff[stays[i][0]] += 1;
    diff[stays[i][1] + 1] -= 1;
  }
  let staysToday = 0;
  let crowdedDays = 0;
  for (let day = 1; day <= dayCount; day += 1) {
    staysToday += diff[day];
    if (staysToday >= 2) {
      crowdedDays += 1;
    }
  }
  return crowdedDays;
}

assert.equal(doubleBookedDays(6, [[1, 3], [2, 5], [5, 6]]), 3);
assert.equal(doubleBookedDays(4, []), 0);
assert.equal(doubleBookedDays(5, [[1, 5], [1, 5], [3, 3]]), 5); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** Put +1 where a stay begins and -1 on the day after it ends. A running total over the days is then the number of stays that day (this is the difference array from the prefix-sums topic). The array has two spare slots so `lastDay + 1` never falls off the end.

**Dry run (days 1 to 6):**

| Day | diff[day] | staysToday | crowded days so far |
|---|---|---|---|
| 1 | +1 | 1 | 0 |
| 2 | +1 | 2 | 1 |
| 3 | 0 | 2 | 2 |
| 4 | -1 | 1 | 2 |
| 5 | +1 | 2 | 3 |
| 6 | -1 | 1 | 3 |

(Day 4 holds the -1 of the first stay; day 6 holds the -1 of the second; the third stay's +1 lands on day 5.)

**Time complexity:** O(d + s), d = day count, s = number of stays.

**Space complexity:** O(d) for the difference array.

**Edge cases:** No stays gives 0; a stay ending on `dayCount` writes to index `dayCount + 1`, which exists.

**Additional test:** `doubleBookedDays(5, [[1, 5], [1, 5], [3, 3]])` returns `5`.

### Solution 29: Calendar Without Double Bookings

```js
const assert = require('node:assert/strict');

class Calendar {
  constructor() {
    this.accepted = [];
  }

  book(start, end) {
    for (let i = 0; i < this.accepted.length; i += 1) {
      if (start < this.accepted[i][1] && this.accepted[i][0] < end) {
        return false;
      }
    }
    this.accepted.push([start, end]);
    return true;
  }
}

const calendar = new Calendar();
assert.equal(calendar.book(10, 20), true);
assert.equal(calendar.book(15, 25), false);
assert.equal(calendar.book(20, 30), true);
const other = new Calendar();
assert.equal(other.book(5, 6), true);
assert.equal(other.book(5, 6), false); // additional test: exact duplicate
console.log('Solution 29: all tests passed');
```

**Approach:** Keep the accepted bookings in a list. For each request, check every accepted booking with the half-open clash test; store the request only when none clash. A rejected request leaves no trace.

**Dry run:**

| Call | accepted before | clash with | result | accepted after |
|---|---|---|---|---|
| book(10,20) | none | none | true | (10,20) |
| book(15,25) | (10,20) | 15 < 20 and 10 < 25 | false | (10,20) |
| book(20,30) | (10,20) | 20 < 20 false | true | (10,20) (20,30) |

**Time complexity:** O(k) per call, k = bookings accepted so far, so O(n²) for n calls.

**Space complexity:** O(k) total for the stored bookings.

**Edge cases:** Back-to-back bookings are accepted; an exact duplicate is rejected.

**Additional test:** booking `(5, 6)` twice returns `true` then `false`.

### Solution 30: Is the Whole Range Covered

```js
const assert = require('node:assert/strict');

function coversRange(intervals, low, high) {
  const sorted = intervals.slice().sort((a, b) => a[0] - b[0]);
  let reach = low;
  for (let i = 0; i < sorted.length; i += 1) {
    if (sorted[i][0] > reach) {
      return false;
    }
    reach = Math.max(reach, sorted[i][1]);
    if (reach >= high) {
      return true;
    }
  }
  return false;
}

assert.equal(coversRange([[0, 3], [2, 5], [5, 9]], 1, 8), true);
assert.equal(coversRange([[1, 3], [4, 6]], 1, 6), false);
assert.equal(coversRange([], 1, 2), false);
assert.equal(coversRange([[5, 9], [0, 6]], 2, 9), true); // additional test: unsorted input
console.log('Solution 30: all tests passed');
```

**Approach:** `reach` is how far the covered stretch from `low` extends. In start order, an interval starting beyond `reach` leaves a hole, so the answer is `false`. Otherwise extend the reach. Success as soon as the reach arrives at `high`.

**Dry run (`[[1,3],[4,6]]`, 1 to 6):**

| Step | interval | reach before | start > reach? | reach after |
|---|---|---|---|---|
| 1 | [1,3] | 1 | no | 3 |
| 2 | [4,6] | 3 | yes | return false |

**Time complexity:** O(n log n).

**Space complexity:** O(n) auxiliary.

**Edge cases:** No intervals gives `false`; intervals before `low` are harmless because they only keep `reach` at `low`.

**Additional test:** `coversRange([[5, 9], [0, 6]], 2, 9)` returns `true`.

### Solution 31: Common Free Time for Two Calendars

```js
const assert = require('node:assert/strict');

function freeSlots(busy, dayStart, dayEnd) {
  const sorted = busy.slice().sort((a, b) => a[0] - b[0]);
  const slots = [];
  let cursor = dayStart;
  for (let i = 0; i < sorted.length && cursor < dayEnd; i += 1) {
    if (sorted[i][0] > cursor) {
      slots.push([cursor, Math.min(sorted[i][0], dayEnd)]);
    }
    cursor = Math.max(cursor, sorted[i][1]);
  }
  if (cursor < dayEnd) {
    slots.push([cursor, dayEnd]);
  }
  return slots;
}

function commonFree(firstBusy, secondBusy, dayStart, dayEnd) {
  const first = freeSlots(firstBusy, dayStart, dayEnd);
  const second = freeSlots(secondBusy, dayStart, dayEnd);
  const shared = [];
  let i = 0;
  let j = 0;
  while (i < first.length && j < second.length) {
    const low = Math.max(first[i][0], second[j][0]);
    const high = Math.min(first[i][1], second[j][1]);
    if (low < high) {
      shared.push([low, high]);
    }
    if (first[i][1] < second[j][1]) {
      i += 1;
    } else {
      j += 1;
    }
  }
  return shared;
}

assert.deepEqual(commonFree([[9, 10], [12, 13]], [[9, 11], [14, 15]], 8, 18), [[8, 9], [11, 12], [13, 14], [15, 18]]);
assert.deepEqual(commonFree([], [], 8, 10), [[8, 10]]);
assert.deepEqual(commonFree([[8, 18]], [], 8, 18), []); // additional test: one person is never free
console.log('Solution 31: all tests passed');
```

**Approach:** Common free time is where two free lists overlap. Find each person's free slots (Problem 24), then intersect two sorted disjoint lists (Problem 25), keeping only overlaps of positive length because the slots are half-open.

**Dry run (intersection step):**

| Step | first slot | second slot | low, high | recorded |
|---|---|---|---|---|
| 1 | [8,9] | [8,9] | 8, 9 | [8,9] |
| 2 | [8,9] | [11,14] | 11, 9 | none |
| 3 | [10,12] | [11,14] | 11, 12 | [11,12] |
| 4 | [13,18] | [11,14] | 13, 14 | [13,14] |
| 5 | [13,18] | [15,18] | 15, 18 | [15,18] |

**Time complexity:** O(n log n + m log m) for sorting the two busy lists, O(n + m) for the intersection.

**Space complexity:** O(n + m) auxiliary.

**Edge cases:** A fully booked person leaves no shared time; two empty calendars share the whole day.

**Additional test:** `commonFree([[8, 18]], [], 8, 18)` returns `[]`.

### Solution 32: Neighbours Each Booking Has

```js
const assert = require('node:assert/strict');

// Counts the values in a sorted array that are < x (or <= x when inclusive is true).
function countBefore(sorted, x, inclusive) {
  let low = 0;
  let high = sorted.length;
  while (low < high) {
    const mid = Math.floor((low + high) / 2);
    const goesLeft = inclusive ? sorted[mid] <= x : sorted[mid] < x;
    if (goesLeft) {
      low = mid + 1;
    } else {
      high = mid;
    }
  }
  return low;
}

function overlapCounts(bookings) {
  const starts = bookings.map((b) => b[0]).sort((a, b) => a - b);
  const ends = bookings.map((b) => b[1]).sort((a, b) => a - b);
  return bookings.map((b) => {
    const startedBeforeMyEnd = countBefore(starts, b[1], false);
    const endedByMyStart = countBefore(ends, b[0], true);
    return startedBeforeMyEnd - endedByMyStart - 1; // minus the booking itself
  });
}

function overlapCountsSlow(bookings) {
  return bookings.map((a, i) => {
    let count = 0;
    bookings.forEach((b, j) => {
      if (i !== j && a[0] < b[1] && b[0] < a[1]) {
        count += 1;
      }
    });
    return count;
  });
}

assert.deepEqual(overlapCounts([[1, 4], [2, 5], [6, 7]]), [1, 1, 0]);
assert.deepEqual(overlapCounts([[1, 10], [2, 3], [4, 5]]), [2, 1, 1]);
assert.deepEqual(overlapCounts([]), []);
const sample = [[3, 9], [1, 4], [4, 6], [8, 12], [5, 7], [2, 3]]; // additional test against the slow version
assert.deepEqual(overlapCounts(sample), overlapCountsSlow(sample));
console.log('Solution 32: all tests passed');
```

**Approach:** Every booking that starts before my end is either overlapping me, ended by my start, or is me. Bookings that ended by my start are a subset of those that started before my end, so overlaps = (started before my end) - (ended by my start) - 1. Binary search on the sorted starts and ends counts each in O(log n).

**Dry run (`[[1,10],[2,3],[4,5]]`, starts 1 2 4, ends 3 5 10):**

| Booking | starts < end | ends <= start | minus itself | count |
|---|---|---|---|---|
| [1,10] | 3 | 0 | 1 | 2 |
| [2,3] | 2 | 0 | 1 | 1 |
| [4,5] | 3 | 1 (the 3) | 1 | 1 |

**Time complexity:** O(n log n): two sorts and 2n binary searches.

**Space complexity:** O(n) auxiliary.

**Edge cases:** Touching bookings are not neighbours (half-open); empty input returns `[]`.

**Additional test:** a six-booking sample is compared with the O(n²) version in the code above.

### Solution 33: Merge Blocks and Keep Totals

```js
const assert = require('node:assert/strict');

function mergeWithTotals(events) {
  const sorted = events.slice().sort((a, b) => a[0] - b[0]);
  const blocks = [];
  for (let i = 0; i < sorted.length; i += 1) {
    const last = blocks[blocks.length - 1];
    if (last !== undefined && sorted[i][0] <= last[1]) {
      last[1] = Math.max(last[1], sorted[i][1]);
      last[2] += sorted[i][2];
    } else {
      blocks.push([sorted[i][0], sorted[i][1], sorted[i][2]]);
    }
  }
  return blocks;
}

assert.deepEqual(mergeWithTotals([[1, 3, 10], [2, 6, 5], [8, 9, 7]]), [[1, 6, 15], [8, 9, 7]]);
assert.deepEqual(mergeWithTotals([]), []);
assert.deepEqual(mergeWithTotals([[1, 2, 4], [2, 3, 5], [3, 4, 6]]), [[1, 4, 15]]); // additional test: chain
console.log('Solution 33: all tests passed');
```

**Approach:** The merge decision depends only on start and end. The block just carries a third number that adds up for every event absorbed. Copy the event into a new array so the caller's data is safe.

**Dry run:**

| Step | event | last block | action | blocks after |
|---|---|---|---|---|
| 1 | [1,3,10] | none | new | [1,3,10] |
| 2 | [2,6,5] | [1,3,10] | end 6, total 15 | [1,6,15] |
| 3 | [8,9,7] | [1,6,15] | new | [1,6,15] [8,9,7] |

**Time complexity:** O(n log n).

**Space complexity:** O(n) auxiliary.

**Edge cases:** Empty input; zero-guest events still merge by time.

**Additional test:** `mergeWithTotals([[1, 2, 4], [2, 3, 5], [3, 4, 6]])` returns `[[1, 4, 15]]`.

### Solution 34: Fewest Pins Through Every Range

```js
const assert = require('node:assert/strict');

function pinPositions(ranges) {
  const sorted = ranges.slice().sort((a, b) => a[1] - b[1]);
  const pins = [];
  for (let i = 0; i < sorted.length; i += 1) {
    const lastPin = pins[pins.length - 1];
    if (lastPin === undefined || sorted[i][0] > lastPin) {
      pins.push(sorted[i][1]);
    }
  }
  return pins;
}

assert.deepEqual(pinPositions([[1, 6], [2, 8], [7, 12], [10, 16]]), [6, 12]);
assert.deepEqual(pinPositions([[1, 2], [3, 4]]), [2, 4]);
assert.deepEqual(pinPositions([]), []);
assert.deepEqual(pinPositions([[1, 5], [5, 9], [4, 5]]), [5]); // additional test: all contain 5
console.log('Solution 34: all tests passed');
```

**Approach:** The range that ends first must contain some pin, and its end is the best spot: any pin inside it but earlier hits no more of the later ranges. Sorting by end, pin the end of the first unhit range; later ranges that start at or before that pin are already hit. This is the same exchange argument as in the greedy topic.

**Dry run (sorted by end: `[1,6] [2,8] [7,12] [10,16]`):**

| Step | range | last pin | hit? | pins after |
|---|---|---|---|---|
| 1 | [1,6] | none | no, pin 6 | 6 |
| 2 | [2,8] | 6 | 2 <= 6 hit | 6 |
| 3 | [7,12] | 6 | 7 > 6, pin 12 | 6 12 |
| 4 | [10,16] | 12 | 10 <= 12 hit | 6 12 |

**Time complexity:** O(n log n), n = number of ranges.

**Space complexity:** O(n) auxiliary (sorted copy and pins).

**Edge cases:** Touching closed ranges share their common point, so one pin serves both; empty input gives `[]`.

**Additional test:** `pinPositions([[1, 5], [5, 9], [4, 5]])` returns `[5]`.

### Solution 35: Fewest Removals for a Clash-Free Schedule

```js
const assert = require('node:assert/strict');

function keepMost(bookings) {
  const sorted = bookings.slice().sort((a, b) => a[1] - b[1] || a[0] - b[0]);
  const kept = [];
  let lastEnd = -Infinity;
  for (let i = 0; i < sorted.length; i += 1) {
    if (sorted[i][0] >= lastEnd) {
      kept.push(sorted[i]);
      lastEnd = sorted[i][1];
    }
  }
  return kept.sort((a, b) => a[0] - b[0]);
}

assert.deepEqual(keepMost([[1, 2], [2, 3], [3, 4], [1, 3]]), [[1, 2], [2, 3], [3, 4]]);
assert.deepEqual(keepMost([[1, 2], [1, 2], [1, 2]]), [[1, 2]]);
assert.deepEqual(keepMost([]), []);
assert.deepEqual(keepMost([[0, 10], [1, 2], [3, 4]]), [[1, 2], [3, 4]]); // additional test: long booking dropped
console.log('Solution 35: all tests passed');
```

**Approach:** Keep the booking that finishes earliest, then every later booking that starts at or after the last kept end. Finishing early leaves the most room, which is why sorting by end beats sorting by start (the long `[0,10]` would block both short ones).

**Dry run (sorted by end: `[1,2] [2,3] [1,3] [3,4]`):**

| Step | booking | lastEnd | action | kept |
|---|---|---|---|---|
| 1 | [1,2] | -Infinity | keep | [1,2] |
| 2 | [2,3] | 2 | 2 >= 2 keep | [1,2] [2,3] |
| 3 | [1,3] | 3 | 1 < 3 drop | same |
| 4 | [3,4] | 3 | keep | [1,2] [2,3] [3,4] |

**Time complexity:** O(n log n).

**Space complexity:** O(n) auxiliary.

**Edge cases:** Identical bookings keep one; the answer for the number of removals is `bookings.length - kept.length`.

**Additional test:** `keepMost([[0, 10], [1, 2], [3, 4]])` returns `[[1, 2], [3, 4]]`.

### Solution 36: Calendar Allowing Double Bookings Only

```js
const assert = require('node:assert/strict');

class TwoBookCalendar {
  constructor() {
    this.bookings = [];
    this.doubles = [];
  }

  book(start, end) {
    for (let i = 0; i < this.doubles.length; i += 1) {
      if (start < this.doubles[i][1] && this.doubles[i][0] < end) {
        return false;
      }
    }
    for (let i = 0; i < this.bookings.length; i += 1) {
      const low = Math.max(start, this.bookings[i][0]);
      const high = Math.min(end, this.bookings[i][1]);
      if (low < high) {
        this.doubles.push([low, high]);
      }
    }
    this.bookings.push([start, end]);
    return true;
  }
}

const calendar = new TwoBookCalendar();
const results = [[10, 20], [50, 60], [10, 40], [5, 15], [5, 10], [25, 55]].map((b) => calendar.book(b[0], b[1]));
assert.deepEqual(results, [true, true, true, false, true, true]);
const other = new TwoBookCalendar();
assert.deepEqual([other.book(1, 2), other.book(1, 2), other.book(1, 2)], [true, true, false]);
assert.equal(other.book(2, 3), true); // additional test: touching is fine
console.log('Solution 36: all tests passed');
```

**Approach:** A third booking only happens where a booking meets a stretch that is already double-booked. So store the double-booked stretches. A new booking is refused when it touches one; otherwise its overlaps with earlier bookings become new double stretches.

**Dry run:**

| Call | clashes a double? | new doubles added | result |
|---|---|---|---|
| (10,20) | none yet | none | true |
| (50,60) | no | none | true |
| (10,40) | no | [10,20] | true |
| (5,15) | overlaps [10,20] | none | false |
| (5,10) | no (10 < 10 false) | none | true |
| (25,55) | no | [25,40], [50,55] | true |

**Time complexity:** O(k) per call, k = stored items, O(n²) for n calls.

**Space complexity:** O(n) for stored bookings and doubles (doubles may grow up to O(n²) worst case, a limit of this simple design).

**Edge cases:** A rejected booking changes nothing; touching bookings never form a double.

**Additional test:** after three `(1, 2)` calls, `book(2, 3)` returns `true`.

### Solution 37: Cut a Hole in the Schedule

```js
const assert = require('node:assert/strict');

function cutOut(blocks, hole) {
  const pieces = [];
  for (let i = 0; i < blocks.length; i += 1) {
    const start = blocks[i][0];
    const end = blocks[i][1];
    if (end <= hole[0] || start >= hole[1]) {
      pieces.push([start, end]);
    } else {
      if (start < hole[0]) {
        pieces.push([start, hole[0]]);
      }
      if (end > hole[1]) {
        pieces.push([hole[1], end]);
      }
    }
  }
  return pieces;
}

assert.deepEqual(cutOut([[0, 5], [7, 10]], [3, 8]), [[0, 3], [8, 10]]);
assert.deepEqual(cutOut([[0, 10]], [2, 4]), [[0, 2], [4, 10]]);
assert.deepEqual(cutOut([[0, 5]], [10, 20]), [[0, 5]]);
assert.deepEqual(cutOut([[2, 4]], [0, 10]), []); // additional test: hole swallows the block
console.log('Solution 37: all tests passed');
```

**Approach:** A block untouched by the hole (it ends before the hole starts or starts after the hole ends) is copied. A touched block keeps its left piece if it starts before the hole and its right piece if it ends after the hole.

**Dry run (`[[0,5],[7,10]]`, hole `[3,8]`):**

| Step | block | touched? | left piece | right piece | pieces after |
|---|---|---|---|---|---|
| 1 | [0,5] | yes | [0,3] | none (5 > 8 false) | [0,3] |
| 2 | [7,10] | yes | none (7 < 3 false) | [8,10] | [0,3] [8,10] |

**Time complexity:** O(n), n = number of blocks.

**Space complexity:** O(n) for the pieces.

**Edge cases:** A hole outside all blocks changes nothing; a hole inside one block splits it; a block inside the hole disappears.

**Additional test:** `cutOut([[2, 4]], [0, 10])` returns `[]`.

### Solution 38: Merge Adjacent Day Ranges

```js
const assert = require('node:assert/strict');

function mergeDayRanges(ranges) {
  const sorted = ranges.slice().sort((a, b) => a[0] - b[0]);
  const merged = [];
  for (let i = 0; i < sorted.length; i += 1) {
    const last = merged[merged.length - 1];
    if (last !== undefined && sorted[i][0] <= last[1] + 1) {
      last[1] = Math.max(last[1], sorted[i][1]);
    } else {
      merged.push([sorted[i][0], sorted[i][1]]);
    }
  }
  return merged;
}

assert.deepEqual(mergeDayRanges([[1, 2], [3, 4], [6, 6]]), [[1, 4], [6, 6]]);
assert.deepEqual(mergeDayRanges([[5, 5], [1, 2]]), [[1, 2], [5, 5]]);
assert.deepEqual(mergeDayRanges([]), []);
assert.deepEqual(mergeDayRanges([[1, 1], [2, 2], [3, 3]]), [[1, 3]]); // additional test: single days
console.log('Solution 38: all tests passed');
```

**Approach:** For whole days, a range starting on the day right after another ends leaves no free day between them. So the merge test becomes `start <= last.end + 1`. Everything else is the normal merge.

**Dry run:**

| Step | range | last block | start <= end + 1? | merged after |
|---|---|---|---|---|
| 1 | [1,2] | none | n/a | [1,2] |
| 2 | [3,4] | [1,2] | 3 <= 3 yes | [1,4] |
| 3 | [6,6] | [1,4] | 6 <= 5 no | [1,4] [6,6] |

**Time complexity:** O(n log n).

**Space complexity:** O(n) auxiliary.

**Edge cases:** Empty input; ranges two days apart stay separate.

**Additional test:** `mergeDayRanges([[1, 1], [2, 2], [3, 3]])` returns `[[1, 3]]`.

### Solution 39: Report the Missing Ranges

```js
const assert = require('node:assert/strict');

function missingRanges(numbers, low, high) {
  const missing = [];
  let expected = low;
  for (let i = 0; i < numbers.length; i += 1) {
    if (numbers[i] > expected) {
      missing.push([expected, numbers[i] - 1]);
    }
    expected = numbers[i] + 1;
  }
  if (expected <= high) {
    missing.push([expected, high]);
  }
  return missing;
}

assert.deepEqual(missingRanges([0, 1, 3, 50, 75], 0, 99), [[2, 2], [4, 49], [51, 74], [76, 99]]);
assert.deepEqual(missingRanges([], 1, 1), [[1, 1]]);
assert.deepEqual(missingRanges([1, 2, 3], 1, 3), []);
assert.deepEqual(missingRanges([5], 1, 9), [[1, 4], [6, 9]]); // additional test
console.log('Solution 39: all tests passed');
```

**Approach:** `expected` is the smallest number not yet accounted for. A number larger than `expected` means everything from `expected` to just before it is missing. After each number, expect the next one. A final check covers the tail up to `high`.

**Dry run:**

| Step | number | expected before | gap recorded | expected after |
|---|---|---|---|---|
| 1 | 0 | 0 | none | 1 |
| 2 | 1 | 1 | none | 2 |
| 3 | 3 | 2 | [2,2] | 4 |
| 4 | 50 | 4 | [4,49] | 51 |
| 5 | 75 | 51 | [51,74] | 76 |
| end | | 76 | [76,99] | |

**Time complexity:** O(n), n = count of numbers.

**Space complexity:** O(g) auxiliary for g missing ranges (the output).

**Edge cases:** Empty list; the list already covering the whole range gives `[]`; a missing head or tail is reported.

**Additional test:** `missingRanges([5], 1, 9)` returns `[[1, 4], [6, 9]]`.

### Solution 40: Rooms Needed With a Cleaning Gap

```js
const assert = require('node:assert/strict');

function roomsWithCleaning(meetings, gap) {
  const events = [];
  for (let i = 0; i < meetings.length; i += 1) {
    events.push([meetings[i][0], 1]);
    events.push([meetings[i][1] + gap, -1]);
  }
  events.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  let busy = 0;
  let peak = 0;
  for (let i = 0; i < events.length; i += 1) {
    busy += events[i][1];
    peak = Math.max(peak, busy);
  }
  return peak;
}

assert.equal(roomsWithCleaning([[0, 10], [11, 20]], 0), 1);
assert.equal(roomsWithCleaning([[0, 10], [11, 20]], 2), 2);
assert.equal(roomsWithCleaning([], 5), 0);
assert.equal(roomsWithCleaning([[0, 5], [8, 10]], 3), 1); // additional test: gap exactly fits
console.log('Solution 40: all tests passed');
```

**Approach:** A room being cleaned is as unusable as one in a meeting, so each meeting occupies `[start, end + gap)`. Then it is the ordinary sweep: +1 at starts, -1 at adjusted ends, with ends before starts at equal times.

**Dry run (`[[0,10],[11,20]]`, gap 2):**

| Event | time | delta | busy after | peak |
|---|---|---|---|---|
| start 1 | 0 | +1 | 1 | 1 |
| start 2 | 11 | +1 | 2 | 2 |
| end 1 | 12 | -1 | 1 | 2 |
| end 2 | 22 | -1 | 0 | 2 |

**Time complexity:** O(n log n).

**Space complexity:** O(n) for the events.

**Edge cases:** Gap 0 reduces to the plain problem; an empty list is 0.

**Additional test:** `roomsWithCleaning([[0, 5], [8, 10]], 3)` returns `1` (the first room is free exactly at 8).

### Solution 41: Team Free Time

```js
const assert = require('node:assert/strict');

function teamFreeTime(schedules) {
  const all = [];
  for (let i = 0; i < schedules.length; i += 1) {
    for (let j = 0; j < schedules[i].length; j += 1) {
      all.push(schedules[i][j]);
    }
  }
  all.sort((a, b) => a[0] - b[0]);
  const free = [];
  let reach = null;
  for (let i = 0; i < all.length; i += 1) {
    if (reach === null) {
      reach = all[i][1];
    } else if (all[i][0] > reach) {
      free.push([reach, all[i][0]]);
      reach = all[i][1];
    } else {
      reach = Math.max(reach, all[i][1]);
    }
  }
  return free;
}

assert.deepEqual(teamFreeTime([[[1, 3], [6, 7]], [[2, 4]], [[2, 5], [9, 12]]]), [[5, 6], [7, 9]]);
assert.deepEqual(teamFreeTime([[[1, 2]], []]), []);
assert.deepEqual(teamFreeTime([]), []);
assert.deepEqual(teamFreeTime([[[1, 2]], [[2, 3]], [[5, 6]]]), [[3, 5]]); // additional test: touching is no gap
console.log('Solution 41: all tests passed');
```

**Approach:** The owner of a booking does not matter, so flatten everything and sort by start. Track `reach`, the furthest busy end so far. A booking starting after `reach` means everybody is free from `reach` until it starts. The stretch before the first start and after the last end is not reported.

**Dry run (sorted `[1,3] [2,4] [2,5] [6,7] [9,12]`):**

| Step | booking | reach before | action | free so far |
|---|---|---|---|---|
| 1 | [1,3] | none | reach = 3 | none |
| 2 | [2,4] | 3 | overlap, reach = 4 | none |
| 3 | [2,5] | 4 | overlap, reach = 5 | none |
| 4 | [6,7] | 5 | gap [5,6], reach = 7 | [5,6] |
| 5 | [9,12] | 7 | gap [7,9], reach = 12 | [5,6] [7,9] |

**Time complexity:** O(N log N), N = total number of bookings.

**Space complexity:** O(N) auxiliary for the flat list.

**Edge cases:** No bookings gives `[]`; touching bookings leave no gap.

**Additional test:** `teamFreeTime([[[1, 2]], [[2, 3]], [[5, 6]]])` returns `[[3, 5]]`.

### Solution 42: Assign Meetings to Rooms

```js
const assert = require('node:assert/strict');

class MinHeap {
  constructor(isBefore) {
    this.items = [];
    this.isBefore = isBefore;
  }

  size() {
    return this.items.length;
  }

  peek() {
    return this.items[0];
  }

  swap(i, j) {
    const temp = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = temp;
  }

  push(value) {
    this.items.push(value);
    let child = this.items.length - 1;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (!this.isBefore(this.items[child], this.items[parent])) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  pop() {
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      let parent = 0;
      while (true) {
        let best = parent;
        const left = 2 * parent + 1;
        const right = left + 1;
        if (left < this.items.length && this.isBefore(this.items[left], this.items[best])) {
          best = left;
        }
        if (right < this.items.length && this.isBefore(this.items[right], this.items[best])) {
          best = right;
        }
        if (best === parent) {
          break;
        }
        this.swap(parent, best);
        parent = best;
      }
    }
    return top;
  }
}

function assignRooms(meetings) {
  const order = [];
  for (let i = 0; i < meetings.length; i += 1) {
    order.push(i);
  }
  order.sort((a, b) => meetings[a][0] - meetings[b][0] || a - b);
  const busyRooms = new MinHeap((a, b) => a[0] < b[0] || (a[0] === b[0] && a[1] < b[1]));
  const roomOf = new Array(meetings.length);
  let roomCount = 0;
  for (let k = 0; k < order.length; k += 1) {
    const index = order[k];
    const start = meetings[index][0];
    let room;
    if (busyRooms.size() > 0 && busyRooms.peek()[0] <= start) {
      room = busyRooms.pop()[1];
    } else {
      room = roomCount;
      roomCount += 1;
    }
    roomOf[index] = room;
    busyRooms.push([meetings[index][1], room]);
  }
  return roomOf;
}

assert.deepEqual(assignRooms([[0, 30], [5, 10], [15, 20]]), [0, 1, 1]);
assert.deepEqual(assignRooms([[5, 10], [0, 30], [15, 20]]), [1, 0, 1]);
assert.deepEqual(assignRooms([]), []);
assert.deepEqual(assignRooms([[1, 2], [2, 3], [3, 4]]), [0, 0, 0]); // additional test: one room reused
console.log('Solution 42: all tests passed');
```

**Approach:** Handle meetings in start order. The heap holds `[endTime, room]` for rooms in use, so its top is the room that frees up first. If that end is at most the new start, reuse the room; otherwise every room is busy and a new one opens. The number of rooms ever opened equals the peak overlap.

**Dry run (`[[0,30],[5,10],[15,20]]`):**

| Step | meeting | heap top | decision | heap after |
|---|---|---|---|---|
| 1 | [0,30] | empty | new room 0 | (30,0) |
| 2 | [5,10] | (30,0) | 30 <= 5 no, new room 1 | (10,1) (30,0) |
| 3 | [15,20] | (10,1) | 10 <= 15, reuse room 1 | (20,1) (30,0) |

**Time complexity:** O(n log n): sorting plus n heap pushes and pops.

**Space complexity:** O(n) auxiliary for the order array, heap and answer.

**Edge cases:** Empty input; back-to-back meetings reuse a room; equal ends are ordered by room number.

**Additional test:** `assignRooms([[1, 2], [2, 3], [3, 4]])` returns `[0, 0, 0]`.

### Solution 43: Peak Load of Overlapping Jobs

```js
const assert = require('node:assert/strict');

function peakLoad(jobs) {
  const events = [];
  for (let i = 0; i < jobs.length; i += 1) {
    events.push([jobs[i][0], jobs[i][2]]);
    events.push([jobs[i][1], -jobs[i][2]]);
  }
  events.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  let load = 0;
  let peak = 0;
  for (let i = 0; i < events.length; i += 1) {
    load += events[i][1];
    peak = Math.max(peak, load);
  }
  return peak;
}

assert.equal(peakLoad([[1, 4, 2], [2, 5, 3], [4, 6, 1]]), 5);
assert.equal(peakLoad([[1, 2, 5], [2, 3, 4]]), 5);
assert.equal(peakLoad([]), 0);
assert.equal(peakLoad([[1, 10, 1], [2, 9, 2], [3, 8, 4]]), 7); // additional test: nested jobs
console.log('Solution 43: all tests passed');
```

**Approach:** Same sweep as counting overlaps, with each event carrying the job's load: add it at the start, subtract it at the end. At equal times the negative event sorts first, which matches half-open intervals. The peak of the running total is the answer.

**Dry run (`[[1,4,2],[2,5,3],[4,6,1]]`):**

| Event | time | delta | load after | peak |
|---|---|---|---|---|
| 1 | 1 | +2 | 2 | 2 |
| 2 | 2 | +3 | 5 | 5 |
| 3 | 4 | -2 | 3 | 5 |
| 4 | 4 | +1 | 4 | 5 |
| 5 | 5 | -3 | 1 | 5 |
| 6 | 6 | -1 | 0 | 5 |

**Time complexity:** O(n log n).

**Space complexity:** O(n) for the events.

**Edge cases:** No jobs gives 0; touching jobs never add up together.

**Additional test:** `peakLoad([[1, 10, 1], [2, 9, 2], [3, 8, 4]])` returns `7`.

### Solution 44: Highest Overlap After Each Booking

```js
const assert = require('node:assert/strict');

class OverlapTracker {
  constructor() {
    this.changes = new Map();
  }

  book(start, end) {
    this.changes.set(start, (this.changes.get(start) || 0) + 1);
    this.changes.set(end, (this.changes.get(end) || 0) - 1);
    const times = [...this.changes.keys()].sort((a, b) => a - b);
    let running = 0;
    let highest = 0;
    for (let i = 0; i < times.length; i += 1) {
      running += this.changes.get(times[i]);
      highest = Math.max(highest, running);
    }
    return highest;
  }
}

const tracker = new OverlapTracker();
const results = [[10, 20], [50, 60], [10, 40], [5, 15], [5, 10], [25, 55]].map((b) => tracker.book(b[0], b[1]));
assert.deepEqual(results, [1, 1, 2, 3, 3, 3]);
const other = new OverlapTracker();
assert.equal(other.book(1, 2), 1);
assert.equal(other.book(2, 3), 1); // additional test: touching adds nothing
console.log('Solution 44: all tests passed');
```

**Approach:** Keep the net change in overlap at every time point in a `Map`. Because one time point may hold both an end and a start, the changes are combined, so the order of tied events no longer matters. After each booking, sweep the sorted time points and keep the maximum running total.

**Dry run (first four calls):**

| Call | net changes by time after the call | running totals in time order | returned |
|---|---|---|---|
| (10,20) | 10:+1, 20:-1 | 1, 0 | 1 |
| (50,60) | + 50:+1, 60:-1 | 1, 0, 1, 0 | 1 |
| (10,40) | 10:+2, 20:-1, 40:-1, 50:+1, 60:-1 | 2, 1, 0, 1, 0 | 2 |
| (5,15) | + 5:+1, 15:-1 | 1, 3, 2, 1, 0, 1, 0 | 3 |

**Time complexity:** O(k log k) per call, k = distinct time points, so O(n² log n) for n calls.

**Space complexity:** O(n) for the map and the key list.

**Edge cases:** The first call returns 1; touching bookings combine to a zero change.

**Additional test:** `book(1, 2)` then `book(2, 3)` returns `1`, `1`.

### Solution 45: Tightest Booking for Each Time

```js
const assert = require('node:assert/strict');

class MinHeap {
  constructor(isBefore) {
    this.items = [];
    this.isBefore = isBefore;
  }

  size() {
    return this.items.length;
  }

  peek() {
    return this.items[0];
  }

  swap(i, j) {
    const temp = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = temp;
  }

  push(value) {
    this.items.push(value);
    let child = this.items.length - 1;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (!this.isBefore(this.items[child], this.items[parent])) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  pop() {
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      let parent = 0;
      while (true) {
        let best = parent;
        const left = 2 * parent + 1;
        const right = left + 1;
        if (left < this.items.length && this.isBefore(this.items[left], this.items[best])) {
          best = left;
        }
        if (right < this.items.length && this.isBefore(this.items[right], this.items[best])) {
          best = right;
        }
        if (best === parent) {
          break;
        }
        this.swap(parent, best);
        parent = best;
      }
    }
    return top;
  }
}

function tightestFor(intervals, queries) {
  const sortedIntervals = intervals.slice().sort((a, b) => a[0] - b[0]);
  const queryOrder = [];
  for (let i = 0; i < queries.length; i += 1) {
    queryOrder.push(i);
  }
  queryOrder.sort((a, b) => queries[a] - queries[b]);
  const heap = new MinHeap((a, b) => a[0] < b[0]); // [size, right end]
  const answers = new Array(queries.length).fill(-1);
  let next = 0;
  for (let k = 0; k < queryOrder.length; k += 1) {
    const time = queries[queryOrder[k]];
    while (next < sortedIntervals.length && sortedIntervals[next][0] <= time) {
      heap.push([sortedIntervals[next][1] - sortedIntervals[next][0] + 1, sortedIntervals[next][1]]);
      next += 1;
    }
    while (heap.size() > 0 && heap.peek()[1] < time) {
      heap.pop();
    }
    if (heap.size() > 0) {
      answers[queryOrder[k]] = heap.peek()[0];
    }
  }
  return answers;
}

assert.deepEqual(tightestFor([[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5]), [3, 3, 1, 4]);
assert.deepEqual(tightestFor([], [7]), [-1]);
assert.deepEqual(tightestFor([[2, 3]], [5, 1, 2]), [-1, -1, 2]); // additional test: unsorted queries
console.log('Solution 45: all tests passed');
```

**Approach:** Answer the queries in increasing time so each interval enters the heap once, when its start is reached. The heap orders candidates by size. Candidates that ended before the query time can never help a later (larger) query either, so they are popped for good. The top is the smallest interval that contains the time.

**Dry run (queries 2, 3, 4, 5):**

| Query | pushed (size, end) | popped | heap top | answer |
|---|---|---|---|---|
| 2 | (4,4) from [1,4], (3,4) from [2,4] | none | (3,4) | 3 |
| 3 | (4,6) from [3,6] | none | (3,4) | 3 |
| 4 | (1,4) from [4,4] | none | (1,4) | 1 |
| 5 | none | (1,4), (3,4), (4,4) have end < 5 | (4,6) | 4 |

**Time complexity:** O((n + q) log (n + q)): two sorts plus heap operations.

**Space complexity:** O(n + q) auxiliary.

**Edge cases:** No interval contains the time gives `-1`; queries are answered back in their original order.

**Additional test:** `tightestFor([[2, 3]], [5, 1, 2])` returns `[-1, -1, 2]`.

### Solution 46: Fewest Taps to Water the Garden

```js
const assert = require('node:assert/strict');

function fewestTaps(n, ranges) {
  const furthestFrom = new Array(n + 1).fill(0);
  for (let i = 0; i <= n; i += 1) {
    const left = Math.max(0, i - ranges[i]);
    const right = Math.min(n, i + ranges[i]);
    furthestFrom[left] = Math.max(furthestFrom[left], right);
  }
  let taps = 0;
  let currentEnd = 0;
  let furthest = 0;
  for (let i = 0; i <= n && currentEnd < n; i += 1) {
    furthest = Math.max(furthest, furthestFrom[i]);
    if (i === currentEnd) {
      if (furthest <= currentEnd) {
        return -1;
      }
      taps += 1;
      currentEnd = furthest;
    }
  }
  return taps;
}

assert.equal(fewestTaps(5, [3, 4, 1, 1, 0, 0]), 1);
assert.equal(fewestTaps(3, [0, 0, 0, 0]), -1);
assert.equal(fewestTaps(7, [1, 2, 1, 0, 2, 1, 0, 1]), 3);
assert.equal(fewestTaps(0, [0]), 0); // additional test: nothing to water
console.log('Solution 46: all tests passed');
```

**Approach:** Turn every tap into an interval, and record for each left end the furthest right end starting there. Then cover the line greedily like jumping: while still inside the current reach, track the furthest any interval starting inside it can go. When position `currentEnd` is reached, one more tap is needed and the reach jumps to that furthest point; if it does not move, the garden cannot be covered.

**Dry run (`n = 7`, ranges `[1,2,1,0,2,1,0,1]`):** `furthestFrom` becomes `[3,3,6,3,6,0,7,0]`.

| i | furthest after update | i === currentEnd? | taps | currentEnd |
|---|---|---|---|---|
| 0 | 3 | yes | 1 | 3 |
| 1 | 3 | no | 1 | 3 |
| 2 | 6 | no | 1 | 3 |
| 3 | 6 | yes | 2 | 6 |
| 4-5 | 6 | no | 2 | 6 |
| 6 | 7 | yes | 3 | 7 |

The loop stops because `currentEnd` reached 7, and the answer is 3 taps.

**Time complexity:** O(n).

**Space complexity:** O(n) for `furthestFrom`.

**Edge cases:** `n = 0` needs no taps; a gap that no tap spans gives `-1`.

**Additional test:** `fewestTaps(0, [0])` returns `0`.

### Solution 47: Track Number Blocks as They Arrive

```js
const assert = require('node:assert/strict');

class NumberBlocks {
  constructor() {
    this.blocks = [];
  }

  addNumber(n) {
    const blocks = this.blocks;
    let i = 0;
    while (i < blocks.length && blocks[i][1] < n - 1) {
      i += 1;
    }
    if (i < blocks.length && blocks[i][0] <= n + 1) {
      blocks[i][0] = Math.min(blocks[i][0], n);
      blocks[i][1] = Math.max(blocks[i][1], n);
      if (i + 1 < blocks.length && blocks[i + 1][0] <= blocks[i][1] + 1) {
        blocks[i][1] = Math.max(blocks[i][1], blocks[i + 1][1]);
        blocks.splice(i + 1, 1);
      }
    } else {
      blocks.splice(i, 0, [n, n]);
    }
  }

  getBlocks() {
    return this.blocks.map((block) => [block[0], block[1]]);
  }
}

const tracker = new NumberBlocks();
[1, 3, 7, 2, 6].forEach((n) => tracker.addNumber(n));
assert.deepEqual(tracker.getBlocks(), [[1, 3], [6, 7]]);
const other = new NumberBlocks();
other.addNumber(5);
other.addNumber(5);
assert.deepEqual(other.getBlocks(), [[5, 5]]);
other.addNumber(3);
assert.deepEqual(other.getBlocks(), [[3, 3], [5, 5]]); // additional test: insert before
console.log('Solution 47: all tests passed');
```

**Approach:** Skip blocks that end at least two before `n` (not even adjacent). The first block left either touches or contains `n` (it starts at `n + 1` or earlier), so widen it, and glue the next block if they now touch. Otherwise `n` stands alone and is inserted before that block.

**Dry run (add 1, 3, 7, 2, 6):**

| Add | blocks after |
|---|---|
| 1 | [1,1] |
| 3 | [1,1] [3,3] |
| 7 | [1,1] [3,3] [7,7] |
| 2 | widen [1,1] to [1,2], touches [3,3], glue: [1,3] [7,7] |
| 6 | widen [7,7] to [6,7]: [1,3] [6,7] |

**Time complexity:** O(k) per `addNumber`, k = number of blocks (a balanced tree would give O(log k), beyond this topic).

**Space complexity:** O(k) for the blocks.

**Edge cases:** Duplicates change nothing; numbers arriving in descending order each insert before the first block.

**Additional test:** after adding 5 twice and then 3, the blocks are `[[3, 3], [5, 5]]`.

### Solution 48: Best Two Events That Do Not Clash

```js
const assert = require('node:assert/strict');

function bestTwoValue(events) {
  const sorted = events.slice().sort((a, b) => a[1] - b[1]);
  const bestUpTo = []; // bestUpTo[i] = best single value among sorted[0..i]
  let best = 0;
  for (let i = 0; i < sorted.length; i += 1) {
    best = Math.max(best, sorted[i][2]);
    bestUpTo.push(best);
  }
  let answer = 0;
  for (let i = 0; i < sorted.length; i += 1) {
    let low = 0;
    let high = sorted.length;
    while (low < high) {
      const mid = Math.floor((low + high) / 2);
      if (sorted[mid][1] < sorted[i][0]) {
        low = mid + 1;
      } else {
        high = mid;
      }
    }
    const partner = low > 0 ? bestUpTo[low - 1] : 0;
    answer = Math.max(answer, sorted[i][2] + partner);
  }
  return answer;
}

assert.equal(bestTwoValue([[1, 3, 2], [4, 5, 2], [2, 4, 3]]), 4);
assert.equal(bestTwoValue([[1, 3, 2], [4, 5, 2], [1, 5, 5]]), 5);
assert.equal(bestTwoValue([[1, 5, 3], [1, 5, 1], [6, 6, 5]]), 8);
assert.equal(bestTwoValue([[1, 1, 7]]), 7); // additional test: a single event
console.log('Solution 48: all tests passed');
```

**Approach:** Sorted by end, the events that finish before a given start form a prefix. A binary search finds the length of that prefix, and a prefix maximum gives the best value among them. For each event, the best total using it is its value plus that partner value (0 if none), and the answer is the largest of these.

**Dry run (sorted by end: `[1,3,2] [2,4,3] [4,5,2]`, prefix max `2 3 3`):**

| Event | events ending before its start | partner value | total |
|---|---|---|---|
| [1,3,2] | 0 | 0 | 2 |
| [2,4,3] | 0 (end 3 < 2 false) | 0 | 3 |
| [4,5,2] | 1 (end 3 < 4) | 2 | 4 |

**Time complexity:** O(n log n): the sort plus n binary searches.

**Space complexity:** O(n) auxiliary.

**Edge cases:** One event only; values that make a single event beat any pair.

**Additional test:** `bestTwoValue([[1, 1, 7]])` returns `7`.

### Solution 49: Attend the Most Daily Events

```js
const assert = require('node:assert/strict');

class MinHeap {
  constructor(isBefore) {
    this.items = [];
    this.isBefore = isBefore;
  }

  size() {
    return this.items.length;
  }

  peek() {
    return this.items[0];
  }

  swap(i, j) {
    const temp = this.items[i];
    this.items[i] = this.items[j];
    this.items[j] = temp;
  }

  push(value) {
    this.items.push(value);
    let child = this.items.length - 1;
    while (child > 0) {
      const parent = Math.floor((child - 1) / 2);
      if (!this.isBefore(this.items[child], this.items[parent])) {
        break;
      }
      this.swap(child, parent);
      child = parent;
    }
  }

  pop() {
    const top = this.items[0];
    const last = this.items.pop();
    if (this.items.length > 0) {
      this.items[0] = last;
      let parent = 0;
      while (true) {
        let best = parent;
        const left = 2 * parent + 1;
        const right = left + 1;
        if (left < this.items.length && this.isBefore(this.items[left], this.items[best])) {
          best = left;
        }
        if (right < this.items.length && this.isBefore(this.items[right], this.items[best])) {
          best = right;
        }
        if (best === parent) {
          break;
        }
        this.swap(parent, best);
        parent = best;
      }
    }
    return top;
  }
}

function maxEventsAttended(events) {
  const sorted = events.slice().sort((a, b) => a[0] - b[0]);
  const endDays = new MinHeap((a, b) => a < b);
  let next = 0;
  let day = 0;
  let attended = 0;
  while (next < sorted.length || endDays.size() > 0) {
    if (endDays.size() === 0) {
      day = sorted[next][0]; // nothing available: jump to the next start
    }
    while (next < sorted.length && sorted[next][0] <= day) {
      endDays.push(sorted[next][1]);
      next += 1;
    }
    while (endDays.size() > 0 && endDays.peek() < day) {
      endDays.pop();
    }
    if (endDays.size() > 0) {
      endDays.pop();
      attended += 1;
      day += 1;
    }
  }
  return attended;
}

assert.equal(maxEventsAttended([[1, 2], [2, 3], [3, 4]]), 3);
assert.equal(maxEventsAttended([[1, 2], [2, 2], [3, 3], [3, 4], [3, 4]]), 4);
assert.equal(maxEventsAttended([]), 0);
assert.equal(maxEventsAttended([[1, 1], [1, 1], [1, 1]]), 1); // additional test: one day only
console.log('Solution 49: all tests passed');
```

**Approach:** On any day the best event to attend is the available one whose last day comes soonest, because the others can wait longer. The heap holds the end days of started events. Each day, add newly started events, discard expired ones, and attend the top. When the heap is empty, jump straight to the next start day.

**Dry run (`[[1,2],[2,2],[3,3],[3,4],[3,4]]`):**

| Day | heap before attending (end days) | attended | total |
|---|---|---|---|
| 1 | 2 | end 2 | 1 |
| 2 | 2 (from [2,2]) | end 2 | 2 |
| 3 | 3, 4, 4 | end 3 | 3 |
| 4 | 4, 4 | end 4 | 4 |
| 5 | 4 expired and discarded | none | 4 |

**Time complexity:** O(n log n): each event is pushed and popped once, and the day counter only moves when something is attended or jumps.

**Space complexity:** O(n) for the heap.

**Edge cases:** No events; many events on the same day; gaps between events are skipped by the jump.

**Additional test:** `maxEventsAttended([[1, 1], [1, 1], [1, 1]])` returns `1`.

### Solution 50: Build a Schedule Toolkit

```js
const assert = require('node:assert/strict');

class Schedule {
  constructor() {
    this.bookings = [];
  }

  add(start, end) {
    this.bookings.push([start, end]);
  }

  busyBlocks() {
    const sorted = this.bookings.slice().sort((a, b) => a[0] - b[0]);
    const blocks = [];
    for (let i = 0; i < sorted.length; i += 1) {
      const last = blocks[blocks.length - 1];
      if (last !== undefined && sorted[i][0] <= last[1]) {
        last[1] = Math.max(last[1], sorted[i][1]);
      } else {
        blocks.push([sorted[i][0], sorted[i][1]]);
      }
    }
    return blocks;
  }

  totalBusy() {
    let total = 0;
    const blocks = this.busyBlocks();
    for (let i = 0; i < blocks.length; i += 1) {
      total += blocks[i][1] - blocks[i][0];
    }
    return total;
  }

  freeBetween(from, to) {
    const blocks = this.busyBlocks();
    const slots = [];
    let cursor = from;
    for (let i = 0; i < blocks.length && cursor < to; i += 1) {
      if (blocks[i][0] > cursor) {
        slots.push([cursor, Math.min(blocks[i][0], to)]);
      }
      cursor = Math.max(cursor, blocks[i][1]);
    }
    if (cursor < to) {
      slots.push([cursor, to]);
    }
    return slots;
  }

  canFit(start, end) {
    for (let i = 0; i < this.bookings.length; i += 1) {
      if (start < this.bookings[i][1] && this.bookings[i][0] < end) {
        return false;
      }
    }
    return true;
  }
}

const schedule = new Schedule();
schedule.add(9, 11);
schedule.add(10, 12);
schedule.add(14, 15);
assert.deepEqual(schedule.busyBlocks(), [[9, 12], [14, 15]]);
assert.equal(schedule.totalBusy(), 4);
assert.deepEqual(schedule.freeBetween(8, 16), [[8, 9], [12, 14], [15, 16]]);
assert.equal(schedule.canFit(12, 14), true);
assert.equal(schedule.canFit(11, 13), false);
assert.deepEqual(new Schedule().freeBetween(1, 2), [[1, 2]]); // additional test: empty schedule
console.log('Solution 50: all tests passed');
```

**Approach:** Store raw bookings and compute views on demand. `busyBlocks` is sort-and-merge; `totalBusy` and `freeBetween` reuse it (lengths of blocks, and a cursor walking the gaps). `canFit` checks the half-open clash against each stored booking, which does not need the merged view.

**Dry run (`busyBlocks` after the three adds):**

| Step | booking (sorted) | last block | action | blocks after |
|---|---|---|---|---|
| 1 | [9,11] | none | new | [9,11] |
| 2 | [10,12] | [9,11] | 10 <= 11, end = 12 | [9,12] |
| 3 | [14,15] | [9,12] | 14 > 12, new | [9,12] [14,15] |

**Time complexity:** `add` O(1); `busyBlocks`, `totalBusy` and `freeBetween` O(n log n); `canFit` O(n), n = stored bookings.

**Space complexity:** O(n) for stored bookings; each view uses O(n) auxiliary.

**Edge cases:** Empty schedule; overlapping bookings counted once in `totalBusy`; `canFit` accepts a booking that starts exactly when another ends.

**Additional test:** an empty `Schedule` returns `[[1, 2]]` from `freeBetween(1, 2)`.
