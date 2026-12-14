# Sorting as a Problem-Solving Tool: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 6** · **Level 3**
> **Prerequisites:** [Counting Sort and Other Non-Comparison Sorts](../07-counting-sort/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Turn "equal", "close", "rank" and "order of processing" questions into a sort followed by one pass.
- Sort a copy with a comparator, including descending order, multi-key ties, derived keys and custom rank tables.
- Sort positions (or value and position pairs) when the answer must be reported against the original list.
- Build canonical keys (sorted letters, sorted names with a separator) and group items with a `Map`.
- Handle ranks with ties, percentiles, medians, quartiles and meeting clashes by position or neighbour checks.
- Pair and assign items by sorted order, and explain why that order is optimal.
- Compare sorting with a `Set`, a `Map`, a single scan, counting sort and quickselect, and say which one fits given limits.
- State the **total** time and space of every solution, with the sort included.

## The concept in brief

Many problems become short once the data is in order. After sorting, equal values are neighbours, close values are neighbours, a position is a rank, and a good processing order is available for scheduling and pairing. A sorted key can also act as a canonical form, so that "the same contents in any order" becomes "the same key".

```text
sort a copy  ->  one pass over neighbours  (or a lookup by position, or a Map of sorted keys)
total cost = cost of the sort + cost of the pass = O(n log n) for n items
```

The skill is choosing the order and the key, justifying why the pass is enough, and stating the cost honestly, including the alternatives (a `Set` for plain duplicates is O(n), one scan finds a maximum in O(n), counting sort wins on small ranges).

## Syntax and important rules

```js
const sorted = items.slice().sort((a, b) => a - b);                    // numbers, copy first
const byTwoKeys = list.slice().sort((a, b) => b.score - a.score || a.name.localeCompare(b.name));
const positions = items.map((value, index) => index).sort((a, b) => items[a] - items[b] || a - b);
const key = word.split('').sort().join('');                            // canonical key
```

1. **Sort a copy** (`slice()`) unless the problem lets you change the input.
2. **Numbers need a comparator** (`(a, b) => a - b`). The default order is alphabetical.
3. **Decide what ties do** before you code, and break them on purpose.
4. **If the answer is a position, sort positions** or `[value, position]` pairs.
5. **A `Map` key must be a string or number.** Join list items with a separator that cannot appear in them.
6. **Complexity includes the sort.** `n` is the input length. Sorting is O(n log n) time. A sorted copy is O(n) auxiliary space, plus the engine's own working memory, which this course also counts as O(n).
7. **Name the alternative** (hash, scan, counting sort) in your head, even when you do not use it.
8. From Problem 21 on, try the brute-force idea first when it is the natural first thought.

## Worked examples

### Worked Example 1: Count the Distinct Scores

**Restate the task.** Scores arrive in no particular order. Count how many **different** scores there are.

**Inputs and outputs.** Input: `scores`, an array of numbers (possibly empty). Output: a whole number.

**Example by hand.** `[70, 90, 70, 85]` has three different scores: 70, 85 and 90.

**Thinking.** After sorting, equal scores form blocks: `[70, 70, 85, 90]`. Every time a score differs from the one before it, a new block (a new distinct score) begins. So the answer is 1 (for the first block) plus the number of places where neighbours differ. An empty list has 0.

**Pseudocode.**

```text
if no scores: return 0
sorted = sorted copy
distinct = 1
for each index from 1 to the end:
    if sorted[index] differs from sorted[index - 1]: distinct = distinct + 1
return distinct
```

**Code, with tests and verified output.**

```js
function countDistinctScores(scores) {
  if (scores.length === 0) {
    return 0;
  }
  const sorted = scores.slice().sort((a, b) => a - b);
  let distinct = 1;
  for (let index = 1; index < sorted.length; index += 1) {
    if (sorted[index] !== sorted[index - 1]) {
      distinct += 1;
    }
  }
  return distinct;
}

console.log(countDistinctScores([70, 90, 70, 85]));
console.log(countDistinctScores([5, 5, 5]));
console.log(countDistinctScores([]));
```

```output
3
1
0
```

**Why it works, by trace.** The sorted copy of `[70, 90, 70, 85]` is `[70, 70, 85, 90]`. Neighbours (70, 70) are equal, (70, 85) differ, (85, 90) differ. That is two changes plus the first block: 3. **Cost:** O(n log n) time (sort plus scan), O(n) auxiliary space. A `Set` would give `new Set(scores).size` in O(n) time on average, but it keeps no order.

### Worked Example 2: Dense Ranks

**Restate the task.** Rank the runners from fastest score to slowest. Equal scores share a rank, and the **next rank is not skipped** (scores 90, 85, 85, 70 get ranks 1, 2, 2, 3). Return each runner's rank in the original order.

**Inputs and outputs.** Input: `scores`, an array of numbers where a higher score is better. Output: an array of ranks, one per score.

**Example by hand.** `[70, 90, 70, 85, 60]`: sorted high first is `90, 85, 70, 70, 60`, which gives the ranks 1, 2, 3, 3, 4. In the original order that is `[3, 1, 3, 2, 4]`.

**Thinking.** Walk the sorted list high to low. Each time you meet a score you have not seen, it takes the next rank number. A `Map` from score to rank then answers every original position.

**Pseudocode.**

```text
sortedHighFirst = sorted copy, biggest first
rankOf = empty Map, nextRank = 1
for each score in sortedHighFirst:
    if rankOf has no entry for score: store nextRank for it, then nextRank = nextRank + 1
return, for each original score, its entry in rankOf
```

**Code, with tests and verified output.**

```js
function denseRanks(scores) {
  const sortedHighFirst = scores.slice().sort((a, b) => b - a);
  const rankOf = new Map();
  let nextRank = 1;
  for (const score of sortedHighFirst) {
    if (!rankOf.has(score)) {
      rankOf.set(score, nextRank);
      nextRank += 1;
    }
  }
  return scores.map((score) => rankOf.get(score));
}

console.log(denseRanks([70, 90, 70, 85, 60]).join(' '));
console.log(denseRanks([50, 50]).join(' '));
console.log(denseRanks([]).length);
```

```output
3 1 3 2 4
1 1
0
```

**Why it works, by trace.** Sorted high first: 90, 85, 70, 70, 60. The Map grows 90 -> 1, 85 -> 2, 70 -> 3, and the second 70 is skipped because it is already there, then 60 -> 4. **Cost:** O(n log n) time for the sort, O(n) for the Map pass, O(n) space.

## How to use this file

1. **Take the problems in order.** Each one adds a small idea to the ones before it.
2. **Read the statement twice.** Say what goes in, what must come out, and what happens for empty input.
3. **Name the order and the key** before you code: what do I sort by, and why do neighbours (or positions) answer the question?
4. **Try before you peek.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea (never the finished code).
5. **Dry-run on paper** with a tiny input: write the sorted list, then one row per neighbour check.
6. **Write the code in a separate file** and call it on the examples. Tick the practice boxes.
7. **Then read the solution.** Compare complexity notes. Many solutions show the straightforward way first, then an `Improved approach` with a **Trade-offs** note.

Difficulty bands: 1 to 20 are **Beginner** (1 to 10 are direct uses of one idea, 11 to 20 add variations and small reasoning steps), 21 to 30 are **Basic**, 31 to 40 are **Intermediate**, 41 to 50 are **Medium**. In the examples, `null` means "nothing found" and arrays are written like `[1, 2, 3]`.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Longest Silence | Beginner | the largest gap between neighbours of a sorted copy |
| 2 | Repeated IDs Report | Beginner | runs of equal neighbours, reporting each value once |
| 3 | Pair the Extremes | Beginner | pairing the smallest with the largest by position |
| 4 | Count Neighbouring Rooms | Beginner | counting sorted neighbours that differ by exactly 1 |
| 5 | How Many Items Fit the Budget | Beginner | taking the cheapest first until the money runs out |
| 6 | Anagrams Side by Side | Beginner | sorting words by a sorted-letters key, then by the word |
| 7 | Tally From Sorted Runs | Beginner | run lengths of equal neighbours as value and count pairs |
| 8 | Can She Attend Every Meeting | Beginner | clock-time text turned into minutes, sorted by start |
| 9 | Second-Price Auction | Beginner | top two of a sorted copy, with earlier bids winning ties |
| 10 | All the Closest Pairs | Beginner | keeping every neighbour pair that ties for the smallest gap |
| 11 | Free Hours Between Bookings | Beginner | filling the gaps between sorted distinct values |
| 12 | Zigzag Order | Beginner | sorting, then swapping neighbours to alternate up and down |
| 13 | Smallest Number Without a Leading Zero | Beginner | sorted digits with a fix for the first place |
| 14 | Smallest Total Pair Gap | Beginner | pairing neighbours of a sorted copy |
| 15 | Snake Draft Teams | Beginner | dealing a sorted list to two teams in a fair pattern |
| 16 | Nearest-Rank Percentile | Beginner | reading the value at a computed position |
| 17 | Mixed Bag Order | Beginner | a comparator that checks types first |
| 18 | Order the File Sizes | Beginner | converting text to bytes before comparing |
| 19 | Custom Priority Order | Beginner | a lookup table inside a comparator |
| 20 | Top Scores Including Ties | Beginner | a cutoff position that keeps everyone tied at the cutoff |
| 21 | Who Climbed the Most | Basic | ranks from two sorts compared per student |
| 22 | Medal Labels in Input Order | Basic | sorting positions and writing labels back |
| 23 | Group Words by Their Letters | Basic | a `Map` grouped by a sorted key, with ordered output |
| 24 | Same Team, Different Order | Basic | a separator-safe canonical key |
| 25 | Rooms Needed at Once | Basic | sorting starts and ends separately and sweeping both |
| 26 | Closest Two Times on the Clock | Basic | neighbour gaps plus the wrap-around gap |
| 27 | Where to Build the Shop | Basic | the median minimises total distance |
| 28 | Minimum Seat Moves | Basic | pairing like with like after sorting both lists |
| 29 | Cheapest Pairing of Prices and Counts | Basic | pairing big with small |
| 30 | Can All the Dolls Nest | Basic | sorting by one key and checking a chain on the other |
| 31 | Top k in Original Order | Intermediate | two sorts: by value, then by position |
| 32 | Largest Triangle Perimeter | Intermediate | descending sort and adjacent triples |
| 33 | Maximum Product of Three | Intermediate | candidates from both ends of the sorted list |
| 34 | Groups With a Small Spread | Intermediate | starting a new group when the spread is exceeded |
| 35 | Fairest Team of k | Intermediate | the smallest range among k sorted neighbours |
| 36 | Most Meetings in One Room | Intermediate | sorting by end time and choosing greedily |
| 37 | Cookies for Children | Intermediate | matching two sorted lists with two pointers |
| 38 | Fewest Bills to Pass Half | Intermediate | taking the largest first until a running total passes a target |
| 39 | Load the Truck | Intermediate | sorting by a ratio and taking greedily |
| 40 | Deal Cards in Runs | Intermediate | smallest-first greedy with a sorted list and a count `Map` |
| 41 | Reorder the Log Lines | Medium | a comparator with several rules and parsing |
| 42 | Closest Across Two Lists | Medium | sorting both lists, then a merge-style walk that advances the smaller side |
| 43 | Rank Teams by Votes | Medium | a comparator over arrays of vote counts |
| 44 | Comparator From Rules | Medium | building a comparator from a list of rules |
| 45 | Lazy Sorted Tracker | Medium | a class that re-sorts only when needed |
| 46 | Comparator Contract Checker | Medium | testing that a comparator is consistent |
| 47 | Pick the Sort for the Job | Medium | reading size, range and whole-number facts from the data, then applying ordered rules |
| 48 | Keep the Newest Record per Id | Medium | sorting by id and time, against a `Map` |
| 49 | Flag the Outliers | Medium | quartiles read from a sorted copy |
| 50 | Unique Seat Numbers | Medium | a sorted pass with a `lastUsed` marker that forces each value above the last |

## Problems

### Problem 01: Longest Silence

- **Difficulty:** Beginner
- **Concepts:** sorted copy, neighbour gaps, running maximum
- **Problem description:** A chat room records the minute at which each message was sent, in no particular order (two messages may share a minute). The **longest silence** is the largest number of minutes between two messages that follow each other in time. Write `longestSilence(minutes)` that returns it. With fewer than two messages there is no silence to measure, so return `0`.
- **Input:** `minutes`, an array of whole numbers (the minute of each message).
- **Output:** A whole number.
- **Constraints:** `0 <= minutes.length <= 100000`. Do not change the input array.
- **Example:**

  ```text
  Input:  longestSilence([30, 5, 12, 50])
  Output: 20
  Input:  longestSilence([10, 10, 10])
  Output: 0
  Input:  longestSilence([4])
  Output: 0
  ```

- **Explanation:** In time order the messages are at 5, 12, 30 and 50. The gaps between neighbours are 7, 18 and 20, and the largest is 20. Equal minutes give a gap of 0.
- **Hints:**
  - **Hint 1:** The list is in no order, so which two messages follow each other in time? Put them in order first.
  - **Hint 2:** After sorting a copy, the messages that follow each other are neighbours: positions `index - 1` and `index`.
  - **Hint 3:** Sort a copy smallest first. Keep a `longest` variable starting at 0. For each index from 1, compute `sorted[index] - sorted[index - 1]` and keep the larger value.
- **Starter code:**

  ```js
  function longestSilence(minutes) {
    // TODO: sort a copy, then find the largest gap between neighbours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Repeated IDs Report

- **Difficulty:** Beginner
- **Concepts:** equal neighbours, reporting a value once, sorted output
- **Problem description:** A support desk logs ticket IDs, and some tickets were logged more than once by mistake. Write `repeatedIds(ids)` that returns the IDs that occur **more than once**, each listed **once**, smallest first. An ID logged three times still appears once in the answer.
- **Input:** `ids`, an array of whole numbers.
- **Output:** A new array of the repeated IDs in increasing order.
- **Constraints:** `0 <= ids.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  repeatedIds([7, 3, 7, 1, 3, 7])
  Output: [3, 7]
  Input:  repeatedIds([4, 5, 6])
  Output: []
  Input:  repeatedIds([])
  Output: []
  ```

- **Explanation:** The sorted list is `1, 3, 3, 7, 7, 7`. IDs 3 and 7 have equal neighbours. The three 7s must produce only one entry.
- **Hints:**
  - **Hint 1:** In a sorted list, where do equal IDs sit?
  - **Hint 2:** A repeat shows up when an ID equals the one just before it. A third copy would show up again, so how will you avoid listing it twice?
  - **Hint 3:** Sort a copy. For each index from 1, if `sorted[index] === sorted[index - 1]` and the answer is empty or its last entry differs from `sorted[index]`, add `sorted[index]` to the answer.
- **Starter code:**

  ```js
  function repeatedIds(ids) {
    // TODO: sort a copy, then collect each value that equals its left neighbour, once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Pair the Extremes

- **Difficulty:** Beginner
- **Concepts:** sorted copy, pairing by position, an odd one out
- **Problem description:** A coach pairs players for practice: the weakest with the strongest, the second weakest with the second strongest, and so on inwards. Write `pairTheExtremes(skills)` that returns the pairs as `[weaker, stronger]`, starting with the weakest player's pair. If the number of players is odd, the player in the exact middle has no partner and is left out.
- **Input:** `skills`, an array of numbers (a higher number means a stronger player).
- **Output:** An array of two-number arrays.
- **Constraints:** `0 <= skills.length <= 10000`. Do not change the input.
- **Example:**

  ```text
  Input:  pairTheExtremes([5, 1, 9, 3])
  Output: [[1, 9], [3, 5]]
  Input:  pairTheExtremes([4, 8, 6])
  Output: [[4, 8]]
  Input:  pairTheExtremes([])
  Output: []
  ```

- **Explanation:** `[5, 1, 9, 3]` sorted is `[1, 3, 5, 9]`. The ends are 1 and 9, then 3 and 5. For `[4, 8, 6]`, sorted `[4, 6, 8]`, the pair is 4 and 8, and 6 is left out.
- **Hints:**
  - **Hint 1:** What does the list look like when you can see the weakest and strongest players at once?
  - **Hint 2:** Position `i` from the left pairs with position `i` from the right. When do the two positions meet?
  - **Hint 3:** Sort a copy. Start `left` at 0 and `right` at `length - 1`. While `left < right`, add `[sorted[left], sorted[right]]`, then move `left` up and `right` down.
- **Starter code:**

  ```js
  function pairTheExtremes(skills) {
    // TODO: sort a copy, then pair the two ends and move inwards
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Count Neighbouring Rooms

- **Difficulty:** Beginner
- **Concepts:** neighbours after sorting, a condition on the difference
- **Problem description:** A hotel lists its occupied room numbers in no particular order, all different. Two rooms are **neighbours** when their numbers differ by exactly 1 (rooms 12 and 13). Write `countNeighbouringRooms(rooms)` that returns the number of pairs of occupied neighbouring rooms.
- **Input:** `rooms`, an array of different whole numbers.
- **Output:** A whole number.
- **Constraints:** `0 <= rooms.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  countNeighbouringRooms([14, 12, 13, 20, 15])
  Output: 3
  Input:  countNeighbouringRooms([5, 9])
  Output: 0
  Input:  countNeighbouringRooms([])
  Output: 0
  ```

- **Explanation:** Sorted, the rooms are 12, 13, 14, 15, 20. The pairs (12, 13), (13, 14) and (14, 15) are neighbours. Room 20 has no neighbour.
- **Hints:**
  - **Hint 1:** If two rooms differ by exactly 1 and no number is repeated, can another occupied room sit between them in sorted order?
  - **Hint 2:** So the pairs you want are always side by side in the sorted list.
  - **Hint 3:** Sort a copy. Keep a counter. For each index from 1, if `sorted[index] - sorted[index - 1] === 1`, add 1 to the counter.
- **Starter code:**

  ```js
  function countNeighbouringRooms(rooms) {
    // TODO: sort a copy and count the side-by-side pairs that differ by exactly 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: How Many Items Fit the Budget

- **Difficulty:** Beginner
- **Concepts:** cheapest first, running total, early exit
- **Problem description:** You have a budget and a shop list of prices. You want to buy **as many items as possible**, at most one of each. Write `countAffordable(prices, budget)` that returns the largest number of items whose total price does not go above the budget.
- **Input:** `prices`, an array of positive numbers; `budget`, a number `>= 0`.
- **Output:** A whole number.
- **Constraints:** `0 <= prices.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  countAffordable([4, 1, 3, 2], 6)
  Output: 3
  Input:  countAffordable([5], 4)
  Output: 0
  Input:  countAffordable([], 10)
  Output: 0
  ```

- **Explanation:** Cheapest first, the prices are 1, 2, 3, 4. The first three cost `1 + 2 + 3 = 6`, exactly the budget. Adding the 4 would reach 10.
- **Hints:**
  - **Hint 1:** To buy many items, which ones should you pick first?
  - **Hint 2:** Any choice of `k` items costs at least as much as the `k` cheapest items, so the cheapest ones are never a worse choice.
  - **Hint 3:** Sort a copy smallest first. Walk through it keeping a running `spent` and a `count`. Stop at the first price that would push `spent` above the budget.
- **Starter code:**

  ```js
  function countAffordable(prices, budget) {
    // TODO: sort a copy, then buy the cheapest items while the money lasts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Anagrams Side by Side

- **Difficulty:** Beginner
- **Concepts:** derived sort key, two-rule comparator, `split`, `sort`, `join`
- **Problem description:** A word game wants words made of the same letters to appear next to each other. A word's **letter key** is its letters sorted and joined (`'listen'` has the key `'eilnst'`). Write `anagramsSideBySide(words)` that returns a new array ordered by letter key, A to Z. Words with the same key are ordered A to Z by the word itself.
- **Input:** `words`, an array of lowercase words (letters `a` to `z` only).
- **Output:** A new array with the same words in the new order.
- **Constraints:** `0 <= words.length <= 10000`. Do not change the input.
- **Example:**

  ```text
  Input:  anagramsSideBySide(['tac', 'dog', 'act', 'god', 'cat'])
  Output: ['act', 'cat', 'tac', 'dog', 'god']
  Input:  anagramsSideBySide(['b', 'a'])
  Output: ['a', 'b']
  Input:  anagramsSideBySide([])
  Output: []
  ```

- **Explanation:** `act`, `cat` and `tac` all have the key `'act'`. `dog` and `god` have the key `'dgo'`, and `'act'` comes before `'dgo'`. Inside each group the words are in alphabetical order.
- **Hints:**
  - **Hint 1:** What do all the anagrams of one word have in common once their letters are in order?
  - **Hint 2:** Write a small helper that returns the letter key. The comparator compares the keys first.
  - **Hint 3:** Sort a copy. For two words `a` and `b`, find both keys. If the keys differ, the order of the keys decides. If the keys are equal, the order of the words decides.
- **Starter code:**

  ```js
  function anagramsSideBySide(words) {
    // TODO: sort a copy by letter key, then by the word
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Tally From Sorted Runs

- **Difficulty:** Beginner
- **Concepts:** runs of equal neighbours, run length, value and count pairs
- **Problem description:** A shop logs the item number of everything it sells in a day. Write `tallyFromRuns(items)` that returns one `[value, count]` pair for every different item number, in increasing order of the value. Build the tally from a sorted copy: equal values form one unbroken **run**, and the length of each run is its count.
- **Input:** `items`, an array of whole numbers.
- **Output:** An array of `[value, count]` pairs.
- **Constraints:** `0 <= items.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  tallyFromRuns([4, 2, 4, 4, 2, 9])
  Output: [[2, 2], [4, 3], [9, 1]]
  Input:  tallyFromRuns([5])
  Output: [[5, 1]]
  Input:  tallyFromRuns([])
  Output: []
  ```

- **Explanation:** The sorted copy is `2, 2, 4, 4, 4, 9`. The runs have lengths 2, 3 and 1.
- **Hints:**
  - **Hint 1:** After sorting, each value sits in one block. How can you tell that a block has just ended?
  - **Hint 2:** Keep the value of the current run and its length. A run ends when the next value is different. What happens to the very last run?
  - **Hint 3:** Return `[]` for an empty list. Sort a copy, set `runValue` to the first item and `runLength` to 1. For each later item, add 1 to `runLength` when it equals `runValue`, otherwise save the pair and start a new run. Save the final pair after the loop.
- **Starter code:**

  ```js
  function tallyFromRuns(items) {
    // TODO: sort a copy, then measure the length of each run of equal values
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Can She Attend Every Meeting

- **Difficulty:** Beginner
- **Concepts:** clock text to minutes, sorting objects, previous end time
- **Problem description:** Mia's calendar stores each meeting as `{ start, end }` with clock text such as `'9:30'` or `'14:05'` (24-hour time, the hour has one or two digits). Write `canAttendAll(meetings)` that returns `true` when she can attend every meeting. A meeting that starts exactly when another ends is fine. Comparing the text directly gives wrong answers (as text, `'9:30'` is after `'10:15'`), so convert each time to minutes since midnight first.
- **Input:** `meetings`, an array of objects with text fields `start` and `end`. Each meeting ends after it starts.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= meetings.length <= 10000`. Do not change the input.
- **Example:**

  ```text
  Input:  canAttendAll([{ start: '9:30', end: '10:30' }, { start: '10:30', end: '11:00' }])
  Output: true
  Input:  canAttendAll([{ start: '13:00', end: '14:00' }, { start: '9:00', end: '10:00' }, { start: '9:45', end: '9:50' }])
  Output: false
  Input:  canAttendAll([])
  Output: true
  ```

- **Explanation:** In the second call, the meeting at 9:45 starts before the 9:00 meeting ends at 10:00.
- **Hints:**
  - **Hint 1:** What number would let you compare two clock times? Think about how many minutes have passed since midnight.
  - **Hint 2:** `'9:30'.split(':')` gives `['9', '30']`. Turn both parts into numbers.
  - **Hint 3:** Write `toMinutes(text)` as hours times 60 plus minutes. Build a new array of `{ start, end }` in minutes, sort it by start, and for each index from 1 return `false` if the start is before the previous end. Return `true` at the end.
- **Starter code:**

  ```js
  function toMinutes(clockText) {
    // TODO: return minutes since midnight, e.g. '9:30' -> 570
  }

  function canAttendAll(meetings) {
    // TODO: convert, sort by start, compare each meeting with the previous one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Second-Price Auction

- **Difficulty:** Beginner
- **Concepts:** sorting objects, top two, stable ties, fewer than two items
- **Problem description:** In a **second-price auction** the highest bidder wins, but pays the amount of the **second-highest bid**. If two bids tie for highest, the bidder who appears **earlier in the list** wins (and pays the tied amount). Write `secondPriceAuction(bids)` that returns `{ winner, price }`. With a single bid the winner pays `0`, and with no bids the answer is `null`.
- **Input:** `bids`, an array of `{ name, amount }` in order of arrival, with positive amounts.
- **Output:** An object `{ winner, price }`, or `null`.
- **Constraints:** `0 <= bids.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  secondPriceAuction([{ name: 'Ana', amount: 50 }, { name: 'Ben', amount: 80 }, { name: 'Cy', amount: 65 }])
  Output: { winner: 'Ben', price: 65 }
  Input:  secondPriceAuction([{ name: 'Ana', amount: 70 }, { name: 'Ben', amount: 70 }])
  Output: { winner: 'Ana', price: 70 }
  Input:  secondPriceAuction([{ name: 'Dee', amount: 40 }])
  Output: { winner: 'Dee', price: 0 }
  ```

- **Explanation:** Ben bid the most, and the next highest bid is Cy's 65. In the tie, Ana arrived first, so she wins and pays 70.
- **Hints:**
  - **Hint 1:** After sorting the bids from highest to lowest, where do the winner and the price sit?
  - **Hint 2:** `sort` keeps equal items in their original order. If the comparator looks only at the amount, who comes first in a tie?
  - **Hint 3:** Return `null` for no bids. Sort a copy with `b.amount - a.amount`. The winner is `sorted[0].name`. The price is `sorted[1].amount` when a second bid exists, otherwise `0`.
- **Starter code:**

  ```js
  function secondPriceAuction(bids) {
    // TODO: sort a copy by amount, highest first; read the winner and the price
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: All the Closest Pairs

- **Difficulty:** Beginner
- **Concepts:** neighbour gaps, best so far with ties, restarting a list
- **Problem description:** A lab records sensor readings, all different. Write `allClosestPairs(readings)` that returns **every** pair of readings whose gap is the smallest gap in the data. Write each pair as `[smaller, larger]` and list the pairs by increasing smaller value. With fewer than two readings there is no pair, so return `[]`.
- **Input:** `readings`, an array of different numbers.
- **Output:** An array of `[smaller, larger]` pairs.
- **Constraints:** `0 <= readings.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  allClosestPairs([8, 2, 5, 20])
  Output: [[2, 5], [5, 8]]
  Input:  allClosestPairs([6, 1, 3])
  Output: [[1, 3]]
  Input:  allClosestPairs([4])
  Output: []
  ```

- **Explanation:** Sorted, the first list is `2, 5, 8, 20` with neighbour gaps 3, 3 and 12. The smallest gap is 3, and two pairs have it. Because every reading is different, a non-neighbour pair always has a bigger gap than the neighbour pair inside it.
- **Hints:**
  - **Hint 1:** Which pairs can possibly have the smallest gap? After sorting, where are they?
  - **Hint 2:** Keep `bestGap` and a list of pairs. What should happen to the list when you find a smaller gap? What when you find an equal gap?
  - **Hint 3:** Sort a copy. Start `bestGap` at `Infinity` and `pairs` as empty. For each index from 1, compute the gap. If it is smaller than `bestGap`, save it and restart `pairs` with this pair. If it equals `bestGap`, add this pair.
- **Starter code:**

  ```js
  function allClosestPairs(readings) {
    // TODO: sort a copy, then keep every neighbour pair that ties for the smallest gap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Free Hours Between Bookings

- **Difficulty:** Beginner
- **Concepts:** neighbour gaps, listing the numbers inside a gap, repeated values
- **Problem description:** A studio is booked by the whole hour. Each booking is the hour number (0 to 23), and a few hours were booked twice by mistake. Write `freeHoursBetween(bookedHours)` that returns every hour that is **not booked** and lies **strictly between the earliest and the latest booked hour**, in increasing order.
- **Input:** `bookedHours`, an array of whole numbers from 0 to 23, possibly with repeats.
- **Output:** A new array of free hours.
- **Constraints:** `0 <= bookedHours.length <= 1000`. Do not change the input.
- **Example:**

  ```text
  Input:  freeHoursBetween([14, 9, 10, 14, 12])
  Output: [11, 13]
  Input:  freeHoursBetween([8, 12])
  Output: [9, 10, 11]
  Input:  freeHoursBetween([9, 10, 11])
  Output: []
  ```

- **Explanation:** Sorted, the bookings are `9, 10, 12, 14, 14`. Hour 11 hides between 10 and 12, and hour 13 between 12 and 14. The repeated 14 has a gap of 0 and hides nothing.
- **Hints:**
  - **Hint 1:** In a sorted list, where can a free hour hide?
  - **Hint 2:** Two neighbours with a difference bigger than 1 have free hours between them. Which numbers are those?
  - **Hint 3:** Sort a copy. For each index from 1, count `hour` from `sorted[index - 1] + 1` while `hour < sorted[index]`, and add each `hour` to the answer. When the neighbours are equal or consecutive the inner loop does not run.
- **Starter code:**

  ```js
  function freeHoursBetween(bookedHours) {
    // TODO: sort a copy, then list the hours hidden in each gap between neighbours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Zigzag Order

- **Difficulty:** Beginner
- **Concepts:** sorting then rearranging, swapping neighbours, checking a property
- **Problem description:** A list is a **zigzag** when it goes up, down, up, down: `a[0] <= a[1] >= a[2] <= a[3] >= a[4] ...`. Write `zigzagOrder(numbers)` that returns a new array holding the same numbers in a zigzag order. Any valid zigzag is accepted, and the examples show one.
- **Input:** `numbers`, an array of numbers (repeats allowed).
- **Output:** A new array with the same numbers, arranged as a zigzag.
- **Constraints:** `0 <= numbers.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  zigzagOrder([4, 1, 3, 2])
  Output: [1, 3, 2, 4]   (one valid answer)
  Input:  zigzagOrder([1, 2, 3, 4, 5])
  Output: [1, 3, 2, 5, 4]   (one valid answer)
  Input:  zigzagOrder([7])
  Output: [7]
  ```

- **Explanation:** In `[1, 3, 2, 4]`, 1 <= 3, then 3 >= 2, then 2 <= 4. Check your own answer against the rule before comparing it with the example.
- **Hints:**
  - **Hint 1:** In a sorted list every step goes up. Which steps would you have to turn into a step down?
  - **Hint 2:** The steps into positions 2, 4, 6, ... must go down. Swapping two neighbours turns an upward step into a downward one.
  - **Hint 3:** Sort a copy. Then, for `index` = 1, 3, 5, ... while `index + 1` is a valid position, swap the items at `index` and `index + 1`.
- **Starter code:**

  ```js
  function zigzagOrder(numbers) {
    // TODO: sort a copy, then swap the pairs of positions (1, 2), (3, 4), ...
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Smallest Number Without a Leading Zero

- **Difficulty:** Beginner
- **Concepts:** sorted digits, a special first place, digit text
- **Problem description:** You are given some digits and must write the **smallest number** that uses every digit exactly once and does not start with 0. The only exception is when every digit is 0: then the answer is `'0'`. Write `smallestNumber(digits)` that returns the number as **text**, because it may have more digits than a number can hold exactly.
- **Input:** `digits`, a non-empty array of whole numbers from 0 to 9.
- **Output:** A string of digits.
- **Constraints:** `1 <= digits.length <= 1000`. Do not change the input.
- **Example:**

  ```text
  Input:  smallestNumber([3, 0, 7, 0])
  Output: '3007'
  Input:  smallestNumber([5, 2, 9])
  Output: '259'
  Input:  smallestNumber([0, 0])
  Output: '0'
  ```

- **Explanation:** Sorted ascending the digits are `0, 0, 3, 7`, but `0037` starts with zeros. The smallest non-zero digit, 3, goes first, and the others follow in ascending order: `3007`.
- **Hints:**
  - **Hint 1:** Without the leading-zero rule, which order of digits gives the smallest number?
  - **Hint 2:** The first place needs the smallest digit that is not 0. After that, ascending order is still best.
  - **Hint 3:** Sort a copy. Find the first position holding a non-zero digit. If there is none, return `'0'`. Otherwise build the answer from that digit, then all the other digits in their sorted order.
- **Starter code:**

  ```js
  function smallestNumber(digits) {
    // TODO: sort a copy, move the first non-zero digit to the front, join as text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Smallest Total Pair Gap

- **Difficulty:** Beginner
- **Concepts:** pairing neighbours of a sorted copy, choosing the best pairing
- **Problem description:** A dance teacher pairs up all students so that everyone has exactly one partner. The **gap** of a pair is the difference between the two heights. Write `smallestTotalPairGap(heights)` that returns the **smallest possible sum of the gaps** over all ways to form the pairs. Problem 03 paired the two ends of the sorted list. Here the goal is different, so test which pairing wins.
- **Input:** `heights`, an array of numbers with an **even** length (possibly 0).
- **Output:** A number (the smallest total gap).
- **Constraints:** `0 <= heights.length <= 100000`, and the length is even. Do not change the input.
- **Example:**

  ```text
  Input:  smallestTotalPairGap([9, 3, 6, 4])
  Output: 4
  Input:  smallestTotalPairGap([5, 5])
  Output: 0
  Input:  smallestTotalPairGap([])
  Output: 0
  ```

- **Explanation:** For `3, 4, 6, 9` there are three pairings: (3,4)+(6,9) costs 1 + 3 = 4, (3,6)+(4,9) costs 3 + 5 = 8, and (3,9)+(4,6) costs 6 + 2 = 8. The smallest is 4.
- **Hints:**
  - **Hint 1:** Try all three pairings of four students by hand, as in the explanation. Who ends up together in the best one?
  - **Hint 2:** The best partner for a student is a student of nearly the same height. How can sorting put those students next to each other?
  - **Hint 3:** Sort a copy. Pair positions 0 and 1, then 2 and 3, and so on. Add `sorted[index + 1] - sorted[index]` for `index` = 0, 2, 4, ...
- **Starter code:**

  ```js
  function smallestTotalPairGap(heights) {
    // TODO: sort a copy, pair neighbours (0 and 1, 2 and 3, ...) and add the gaps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Snake Draft Teams

- **Difficulty:** Beginner
- **Concepts:** descending sort, assigning by position, remainder pattern
- **Problem description:** A coach splits players into two teams of nearly equal strength with a **snake draft**. Players are sorted strongest first and picked in the order Team A, Team B, Team B, Team A, Team A, Team B, Team B, Team A, and so on (the pattern A, B, B, A repeats every four picks). Write `snakeDraft(skills)` that returns `{ teamA, teamB }`. Each team is an array of skills in the order they were picked.
- **Input:** `skills`, an array of numbers (a higher number is a stronger player).
- **Output:** An object with two arrays.
- **Constraints:** `0 <= skills.length <= 10000`. Do not change the input.
- **Example:**

  ```text
  Input:  snakeDraft([5, 9, 1, 7, 3, 8])
  Output: { teamA: [9, 5, 3], teamB: [8, 7, 1] }
  Input:  snakeDraft([4])
  Output: { teamA: [4], teamB: [] }
  Input:  snakeDraft([])
  Output: { teamA: [], teamB: [] }
  ```

- **Explanation:** Strongest first: `9, 8, 7, 5, 3, 1`. Pick 0 (A) takes 9, picks 1 and 2 (B) take 8 and 7, picks 3 and 4 (A) take 5 and 3, and pick 5 (B) takes 1.
- **Hints:**
  - **Hint 1:** First put the players in the order they will be picked. What is the pick number of each player?
  - **Hint 2:** The pattern repeats every 4 picks. What does `pick % 4` give for picks 0, 1, 2, 3, 4?
  - **Hint 3:** Sort a copy biggest first. For each position `pick`, if `pick % 4` is 0 or 3 add the skill to `teamA`, otherwise to `teamB`.
- **Starter code:**

  ```js
  function snakeDraft(skills) {
    // TODO: sort a copy strongest first, then deal players using pick % 4
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Nearest-Rank Percentile

- **Difficulty:** Beginner
- **Concepts:** position from a sorted copy, `Math.ceil`, one-based rank versus zero-based index
- **Problem description:** The **p-th percentile** (nearest-rank method) of some numbers is found like this: sort them smallest first, compute `rank = ceil(p * n / 100)`, where `n` is how many numbers there are, and take the number at that **rank**. Ranks count from 1, so rank 1 is the smallest number. Write `percentile(values, p)` that returns it.
- **Input:** `values`, a non-empty array of numbers; `p`, a whole number from 1 to 100.
- **Output:** One of the numbers from `values`.
- **Constraints:** `1 <= values.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  percentile([15, 20, 35, 40, 50], 40)
  Output: 20
  Input:  percentile([50, 15, 40, 20, 35], 30)
  Output: 20
  Input:  percentile([7], 25)
  Output: 7
  ```

- **Explanation:** The sorted numbers are `15, 20, 35, 40, 50`, so `n = 5`. For `p = 40`: `ceil(40 * 5 / 100) = ceil(2) = 2`, and rank 2 holds 20. For `p = 30`: `ceil(1.5) = 2`, again 20.
- **Hints:**
  - **Hint 1:** Where does the p percent mark fall in a sorted list of `n` numbers?
  - **Hint 2:** The rank counts from 1, but array positions count from 0. Multiply `p * n` first and divide by 100 afterwards.
  - **Hint 3:** Sort a copy smallest first. Compute `rank` with `Math.ceil(p * n / 100)`. Return the item at position `rank - 1`.
- **Starter code:**

  ```js
  function percentile(values, p) {
    // TODO: sort a copy, compute the nearest rank, return the value at that rank
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Mixed Bag Order

- **Difficulty:** Beginner
- **Concepts:** `typeof` inside a comparator, one comparator for two kinds of value
- **Problem description:** A form lets people type either a number or a word in a "size" field, so one list holds both. Write `mixedBagOrder(items)` that returns a new array with **all the numbers first**, smallest first, followed by **all the texts**, in alphabetical order (use `localeCompare`). A comparator that subtracts a text from a number returns `NaN`, so each pair needs a rule that checks the kinds first.
- **Input:** `items`, an array whose entries are numbers or strings.
- **Output:** A new array with the same entries in the new order.
- **Constraints:** `0 <= items.length <= 10000`. No `NaN`, no other kinds of value. Do not change the input.
- **Example:**

  ```text
  Input:  mixedBagOrder(['pear', 10, 'apple', 2, 33])
  Output: [2, 10, 33, 'apple', 'pear']
  Input:  mixedBagOrder(['b', 'a'])
  Output: ['a', 'b']
  Input:  mixedBagOrder([])
  Output: []
  ```

- **Explanation:** The numbers 2, 10 and 33 come first in increasing order. The texts follow in alphabetical order.
- **Hints:**
  - **Hint 1:** For any two entries there are four cases: number and number, text and text, number and text, text and number. What should each one return?
  - **Hint 2:** `typeof value === 'number'` tells the kinds apart. When the kinds differ, the number goes first.
  - **Hint 3:** In the comparator, find whether `a` and `b` are numbers. Both numbers: `a - b`. Both texts: `a.localeCompare(b)`. Otherwise return `-1` if `a` is the number, and `1` if `b` is.
- **Starter code:**

  ```js
  function mixedBagOrder(items) {
    // TODO: sort a copy with a comparator that checks typeof first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Order the File Sizes

- **Difficulty:** Beginner
- **Concepts:** converting text to a number, a lookup of unit sizes, stable ties
- **Problem description:** A folder lists file sizes as text such as `'512B'`, `'1.5KB'`, `'2MB'` or `'1GB'`. One KB is 1024 B, one MB is 1024 KB and one GB is 1024 MB. Sorting the text itself is wrong (`'900KB'` would come after `'2MB'`). Write `orderFileSizes(sizes)` that returns a new array of the same texts from the smallest size to the largest. Sizes that are equal in bytes keep their original order.
- **Input:** `sizes`, an array of text: a number (maybe with a decimal point) directly followed by `B`, `KB`, `MB` or `GB`.
- **Output:** A new array with the same texts, smallest first.
- **Constraints:** `0 <= sizes.length <= 10000`. Do not change the input.
- **Example:**

  ```text
  Input:  orderFileSizes(['2MB', '900KB', '1.5KB', '1GB', '512B'])
  Output: ['512B', '1.5KB', '900KB', '2MB', '1GB']
  Input:  orderFileSizes(['1KB', '1024B'])
  Output: ['1KB', '1024B']
  Input:  orderFileSizes([])
  Output: []
  ```

- **Explanation:** In bytes the sizes are 512, 1536, 921600, 2097152 and 1073741824. `1KB` and `1024B` are both 1024 bytes, so they keep their order.
- **Hints:**
  - **Hint 1:** What single unit can you convert every size to, so that comparing becomes subtraction?
  - **Hint 2:** Look at the last two characters. If they are `KB`, `MB` or `GB`, the number sits in front of them. Otherwise the text ends in `B` alone.
  - **Hint 3:** Write `toBytes(text)` using a table of multipliers (1024, 1024 times 1024, ...). Sort a copy with a comparator that returns `toBytes(a) - toBytes(b)`. Equal results keep the original order.
- **Starter code:**

  ```js
  function toBytes(sizeText) {
    // TODO: return the size in bytes, e.g. '1.5KB' -> 1536
  }

  function orderFileSizes(sizes) {
    // TODO: sort a copy by toBytes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Custom Priority Order

- **Difficulty:** Beginner
- **Concepts:** a rank table inside a comparator, unknown labels, tie-break by id
- **Problem description:** A help desk labels tickets `'urgent'`, `'high'`, `'normal'` or `'low'`, and that is also the order of importance. A typo such as `'hgih'` counts as less important than `'low'`. Write `orderTickets(tickets)` that returns the **ids** of the tickets, most important first. Tickets with the same importance are ordered by id, smallest first. Labels are not in alphabetical order, so a lookup table must give each label a number.
- **Input:** `tickets`, an array of `{ id, priority }` with a whole number `id` and a text `priority`.
- **Output:** An array of ids.
- **Constraints:** `0 <= tickets.length <= 10000`; ids are all different. Do not change the input.
- **Example:**

  ```text
  Input:  orderTickets([{ id: 4, priority: 'low' }, { id: 2, priority: 'urgent' }, { id: 7, priority: 'hgih' }, { id: 1, priority: 'low' }, { id: 5, priority: 'high' }])
  Output: [2, 5, 1, 4, 7]
  Input:  orderTickets([{ id: 3, priority: 'normal' }])
  Output: [3]
  ```

- **Explanation:** Urgent (2) first, then high (5), then the two low tickets by id (1, 4), and the typo last (7).
- **Hints:**
  - **Hint 1:** A comparator wants numbers. How can `'urgent'` become 0, `'high'` 1 and so on?
  - **Hint 2:** A `Map` from label to number works. What number should a label that is not in the `Map` get so that it lands after `'low'`?
  - **Hint 3:** Write `rankOfLabel(label)`: the `Map` entry when present, otherwise the number of entries in the `Map`. Sort a copy by `rankOfLabel(a.priority) - rankOfLabel(b.priority)`, and when that is 0 by `a.id - b.id`. Then take the ids.
- **Starter code:**

  ```js
  function orderTickets(tickets) {
    // TODO: build the rank table, sort a copy by rank then id, return the ids
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Top Scores Including Ties

- **Difficulty:** Beginner
- **Concepts:** a cutoff value, keeping ties, stopping early, `n` larger than the list
- **Problem description:** A contest announces its "top n", but anyone **tied with the score in n-th place** is on the list too, so the list may be longer than `n`. Write `topScoresWithTies(scores, n)` that returns the scores on the list, highest first, repeats kept. If `n` is at least the number of scores, everybody is on the list.
- **Input:** `scores`, an array of numbers; `n`, a whole number `>= 1`.
- **Output:** A new array of scores, highest first.
- **Constraints:** `0 <= scores.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  topScoresWithTies([70, 90, 85, 85, 60, 85], 2)
  Output: [90, 85, 85, 85]
  Input:  topScoresWithTies([50, 40], 5)
  Output: [50, 40]
  Input:  topScoresWithTies([], 3)
  Output: []
  ```

- **Explanation:** Highest first the scores are `90, 85, 85, 85, 70, 60`. The score in 2nd place is 85, and all three 85s are tied with it, so four scores make the list.
- **Hints:**
  - **Hint 1:** After sorting, which single score decides who is in and who is out?
  - **Hint 2:** Everyone whose score is at least that cutoff is in. What do you do when `n` is bigger than the list?
  - **Hint 3:** Sort a copy highest first. If `n >= length`, return the whole sorted copy. Otherwise `cutoff = sorted[n - 1]`. Add scores to the answer from the front until you meet a score below the cutoff.
- **Starter code:**

  ```js
  function topScoresWithTies(scores, n) {
    // TODO: sort a copy highest first, find the cutoff score, keep everyone at or above it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Who Climbed the Most

- **Difficulty:** Basic
- **Concepts:** shared ranks from a sorted copy, two rankings, comparing per student
- **Problem description:** A class took two tests. Within one test the highest score has rank 1, students with equal scores share a rank, and the next rank is skipped (scores `90, 85, 85, 70` have ranks `1, 2, 2, 4`). A student's **climb** is `rank in test one - rank in test two`, so a positive number means moving up. Write `biggestClimber(students)` that returns the **name** of the student with the biggest climb. If several students tie, return the one listed first. With no students return `null`.
- **Input:** `students`, an array of `{ name, first, second }` with numeric scores.
- **Output:** A name, or `null`.
- **Constraints:** `0 <= students.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  biggestClimber([{ name: 'Ana', first: 60, second: 90 }, { name: 'Ben', first: 80, second: 70 }, { name: 'Cy', first: 70, second: 85 }, { name: 'Dee', first: 90, second: 60 }])
  Output: 'Ana'
  Input:  biggestClimber([{ name: 'A', first: 80, second: 80 }, { name: 'B', first: 80, second: 90 }, { name: 'C', first: 70, second: 70 }])
  Output: 'B'
  Input:  biggestClimber([])
  Output: null
  ```

- **Explanation:** In the first call the ranks in test one are Dee 1, Ben 2, Cy 3, Ana 4, and in test two Ana 1, Cy 2, Ben 3, Dee 4. Ana climbs `4 - 1 = 3`, the most. In the second call B and C both climb 0, A falls by 1, and B is listed first.
- **Hints:**
  - **Hint 1:** You need a rank for each score in each test. What did the lesson do to rank scores with ties?
  - **Hint 2:** Write one helper that turns a list of scores into a `Map` from score to rank (the place of the score's first appearance in the sorted list). Call it twice.
  - **Hint 3:** Build the two `Map`s from `students.map(...)`. Walk the students, compute `climb`, and replace the best only when the new climb is strictly bigger.
- **Starter code:**

  ```js
  function biggestClimber(students) {
    // TODO: rank the first scores, rank the second scores, find the biggest climb
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Medal Labels in Input Order

- **Difficulty:** Basic
- **Concepts:** sorting positions, writing results back by position, tie-break by position
- **Problem description:** Race times are listed in the order the runners started, and a lower time is faster. Write `medalLabels(times)` that returns an array of the same length in the same order: `'gold'` for the fastest runner, `'silver'` for the second fastest, `'bronze'` for the third, and `''` (an empty string) for everybody else. When two runners have the same time, the one **earlier in the list** gets the better medal.
- **Input:** `times`, an array of numbers (seconds).
- **Output:** An array of strings with the same length as `times`.
- **Constraints:** `0 <= times.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  medalLabels([12.5, 11.8, 13.0, 11.8, 12.0])
  Output: ['', 'gold', '', 'silver', 'bronze']
  Input:  medalLabels([9])
  Output: ['gold']
  Input:  medalLabels([])
  Output: []
  ```

- **Explanation:** Fastest first, the positions are 1 (11.8), 3 (11.8), 4 (12.0), 0 (12.5) and 2 (13.0). Positions 1 and 3 tie, and position 1 comes earlier, so it takes gold.
- **Hints:**
  - **Hint 1:** Sorting the times loses where each time came from. What should you sort instead?
  - **Hint 2:** Sort the positions `0, 1, 2, ...` by the time stored at each position. Which second rule settles a tie?
  - **Hint 3:** Make `positions`, sort it by `times[a] - times[b]`, then by `a - b`. Make `labels` the same length, filled with `''`. For the first three places (or fewer, if there are fewer runners) write the medal into `labels[positions[place]]`.
- **Starter code:**

  ```js
  function medalLabels(times) {
    // TODO: sort the positions by time, then write medals back into start order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Group Words by Their Letters

- **Difficulty:** Basic
- **Concepts:** `Map` of sorted-letter keys, case-blind key, sorting groups and their members
- **Problem description:** Words are **anagrams** when they use the same letters, ignoring capital letters (`'Listen'` and `'silent'`). Write `anagramGroups(words)` that returns the anagram groups that contain **at least two words**. Inside a group the words are in alphabetical order (`localeCompare`). The groups are ordered by size, the biggest group first, and groups of the same size by their first word.
- **Input:** `words`, an array of words made of letters only.
- **Output:** An array of arrays of words.
- **Constraints:** `0 <= words.length <= 10000`. No two words are equal when you ignore case. Do not change the input.
- **Example:**

  ```text
  Input:  anagramGroups(['Listen', 'cat', 'silent', 'Act', 'dog', 'enlist', 'tac'])
  Output: [['Act', 'cat', 'tac'], ['enlist', 'Listen', 'silent']]
  Input:  anagramGroups(['ab', 'ba', 'abc', 'cba', 'bca'])
  Output: [['abc', 'bca', 'cba'], ['ab', 'ba']]
  Input:  anagramGroups(['a', 'b'])
  Output: []
  ```

- **Explanation:** In the first call `dog` is alone and is dropped. The two remaining groups both have 3 words, and `'Act'` comes before `'enlist'`, so its group is first.
- **Hints:**
  - **Hint 1:** What single value is the same for every word in a group, once capital letters are ignored?
  - **Hint 2:** Group the words in a `Map` by that key. A `Map` remembers insertion order. After grouping, three things remain: drop small groups, sort inside groups, sort the groups.
  - **Hint 3:** Key: `word.toLowerCase().split('').sort().join('')`. Keep the lists with `length >= 2`. Sort each list with `localeCompare`. Sort the lists by `b.length - a.length`, then by the first words.
- **Starter code:**

  ```js
  function anagramGroups(words) {
    // TODO: group by a lower-case sorted-letter key, keep groups of 2 or more, order everything
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Same Team, Different Order

- **Difficulty:** Basic
- **Concepts:** canonical key, separator that cannot appear in the data, `Set` of keys
- **Problem description:** A tournament lists each team as an array of player names. Two entries are the **same team** when they hold the same players in any order. Write `countDistinctTeams(teams)` that returns how many different teams there are. Build one **key** per team from its sorted names, joined with a separator. Names may contain letters, digits, spaces and commas, but never the character `|`, so `'|'` is a safe separator.
- **Input:** `teams`, an array of arrays of names (text). Names inside one team are all different.
- **Output:** A whole number.
- **Constraints:** `0 <= teams.length <= 10000`. Do not change the input or the inner arrays.
- **Example:**

  ```text
  Input:  countDistinctTeams([['Ana', 'Ben'], ['Ben', 'Ana'], ['Cy', 'Dee']])
  Output: 2
  Input:  countDistinctTeams([['ab', 'c'], ['a', 'bc']])
  Output: 2
  Input:  countDistinctTeams([])
  Output: 0
  ```

- **Explanation:** In the first call the first two entries have the same two players. In the second call, joining the names with nothing would give `'abc'` for both teams, which is why a separator is needed.
- **Hints:**
  - **Hint 1:** What do two lists with the same names in different order have in common after sorting?
  - **Hint 2:** A `Set` compares texts by their contents, but not arrays. Turn each sorted list into one text. What goes wrong if you join with an empty string?
  - **Hint 3:** For each team, sort a copy of its names, join with `'|'`, and add the text to a `Set`. Return the size of the `Set`.
- **Starter code:**

  ```js
  function countDistinctTeams(teams) {
    // TODO: build a sorted, joined key per team and count the different keys
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Rooms Needed at Once

- **Difficulty:** Basic
- **Concepts:** sorting starts and ends separately, two markers, a reused room
- **Problem description:** A conference has meetings, each with a start and an end time. Every running meeting needs its own room, but a room can be reused by a meeting that starts **exactly when** or after another one ends. Write `roomsNeeded(meetings)` that returns the smallest number of rooms that lets all meetings take place. Try this plan: sort all the **starts** in one list and all the **ends** in another, and walk the starts.
- **Input:** `meetings`, an array of `[start, end]` pairs of whole numbers with `start < end`.
- **Output:** A whole number.
- **Constraints:** `0 <= meetings.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  roomsNeeded([[9, 11], [10, 12], [11, 13]])
  Output: 2
  Input:  roomsNeeded([[1, 2], [2, 3], [3, 4]])
  Output: 1
  Input:  roomsNeeded([])
  Output: 0
  ```

- **Explanation:** In the first call, meetings 1 and 2 overlap (10 to 11), so two rooms are needed. The third meeting starts at 11, when the first one ends, and reuses its room.
- **Hints:**
  - **Hint 1:** At any moment some meetings are running. What does the answer have to be at least as big as?
  - **Hint 2:** For a new start time, ask whether any meeting has already ended. You only need the earliest end that has not been used yet, not which meeting it belonged to.
  - **Hint 3:** Make a sorted list of starts and a sorted list of ends. Keep `rooms = 0` and `endIndex = 0`. For each start: if it is before `ends[endIndex]`, add a room; otherwise move `endIndex` forward (a room was freed).
- **Starter code:**

  ```js
  function roomsNeeded(meetings) {
    // TODO: sort starts and ends separately, then walk the starts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Closest Two Times on the Clock

- **Difficulty:** Basic
- **Concepts:** neighbour gaps, a wrap-around gap, the circle's seam
- **Problem description:** Alarm times are stored as minutes since midnight (0 to 1439) on a 24-hour clock that wraps around, so 23:50 (minute 1430) and 00:10 (minute 10) are only **20 minutes apart**. Write `closestClockGap(minutes)` that returns the smallest number of minutes between any two of the alarms, measured the short way round the clock. Two alarms at the same minute are 0 apart. With fewer than two alarms return `null`.
- **Input:** `minutes`, an array of whole numbers from 0 to 1439.
- **Output:** A whole number, or `null`.
- **Constraints:** `0 <= minutes.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  closestClockGap([1430, 10, 600])
  Output: 20
  Input:  closestClockGap([100, 400])
  Output: 300
  Input:  closestClockGap([5])
  Output: null
  ```

- **Explanation:** The first list sorts to `10, 600, 1430`. The neighbour gaps are 590 and 830, but the last alarm is followed by the first alarm of the next day: `10 + 1440 - 1430 = 20`.
- **Hints:**
  - **Hint 1:** Sorted neighbours cover every gap on a straight line. Which pair does a clock add?
  - **Hint 2:** After the last alarm of the day comes the first alarm of the next day, 1440 minutes later than its own time.
  - **Hint 3:** Return `null` for fewer than two alarms. Sort a copy and take the smallest neighbour gap. Then compare it with `sorted[0] + 1440 - sorted[last]` and return the smaller one.
- **Starter code:**

  ```js
  function closestClockGap(minutes) {
    // TODO: sort a copy, check the neighbour gaps and the wrap-around gap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Where to Build the Shop

- **Difficulty:** Basic
- **Concepts:** the median minimises total distance, summing absolute differences
- **Problem description:** Houses stand along a straight road at whole-number positions. A shop will be built at the position of one of the houses, and every house owner walks to it. Write `bestShopSpot(houses)` that returns `{ spot, totalDistance }`: a house position that makes the **total walking distance** (the sum of `|house - spot|`) as small as possible, and that total. If two spots give the same smallest total, return the **smaller** spot.
- **Input:** `houses`, a non-empty array of whole numbers.
- **Output:** An object with `spot` and `totalDistance`.
- **Constraints:** `1 <= houses.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  bestShopSpot([2, 10, 4, 7, 1])
  Output: { spot: 4, totalDistance: 14 }
  Input:  bestShopSpot([3, 9])
  Output: { spot: 3, totalDistance: 6 }
  Input:  bestShopSpot([5])
  Output: { spot: 5, totalDistance: 0 }
  ```

- **Explanation:** The sorted positions are `1, 2, 4, 7, 10`. At spot 4 the distances are 3, 2, 0, 3 and 6, a total of 14. For `[3, 9]` both spots give 6, so the smaller one is returned.
- **Hints:**
  - **Hint 1:** Imagine the shop one step to the right of the best spot. How many houses get a step closer, and how many a step farther?
  - **Hint 2:** The best spot has as many houses on its left as on its right. Which position in the sorted list is that? With an even count there are two such positions.
  - **Hint 3:** Sort a copy. Take the item at position `Math.floor((n - 1) / 2)` as the spot (the lower middle). Add up `Math.abs(house - spot)` over all houses.
- **Starter code:**

  ```js
  function bestShopSpot(houses) {
    // TODO: sort a copy, take the lower middle, add up the distances
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Minimum Seat Moves

- **Difficulty:** Basic
- **Concepts:** pairing like with like, sorting both lists, exchange argument
- **Problem description:** Seats stand on a line at the given positions, and students stand at the given positions (several may share a position). Every student must end up in a **different** seat, and moving one student one step left or right costs 1. Write `minimumSeatMoves(seats, students)` that returns the smallest possible total number of steps.
- **Input:** `seats` and `students`, two arrays of whole numbers with the same length.
- **Output:** A whole number.
- **Constraints:** `0 <= seats.length <= 100000`. Do not change the input arrays.
- **Example:**

  ```text
  Input:  minimumSeatMoves([3, 1, 5], [2, 7, 4])
  Output: 4
  Input:  minimumSeatMoves([4, 1, 5, 9], [1, 3, 2, 6])
  Output: 7
  Input:  minimumSeatMoves([], [])
  Output: 0
  ```

- **Explanation:** In the first call the seats sorted are `1, 3, 5` and the students sorted are `2, 4, 7`. Pairing them in that order costs `1 + 1 + 2 = 4`.
- **Hints:**
  - **Hint 1:** Take two students and two seats and draw the paths. If two paths cross, what happens if you swap the seats?
  - **Hint 2:** Paths should never cross, so the leftmost student takes the leftmost seat, the next student the next seat, and so on.
  - **Hint 3:** Sort a copy of each list. Add `Math.abs(sortedSeats[i] - sortedStudents[i])` for every position `i`.
- **Starter code:**

  ```js
  function minimumSeatMoves(seats, students) {
    // TODO: sort copies of both lists and add up the distances position by position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Cheapest Pairing of Prices and Counts

- **Difficulty:** Basic
- **Concepts:** sorting two lists in opposite directions, pairing big with small
- **Problem description:** A baker must buy `n` ingredients, and the amounts needed are known. There are also `n` price offers (price per unit), and each offer can be used for **exactly one** ingredient. The baker chooses which amount goes with which price. Write `cheapestTotal(prices, amounts)` that returns the smallest possible total cost, where an ingredient costs `price * amount`. Compare this with Problem 28, where like was paired with like.
- **Input:** `prices` and `amounts`, two arrays of non-negative numbers with the same length.
- **Output:** A number.
- **Constraints:** `0 <= prices.length <= 100000`. Do not change the input arrays.
- **Example:**

  ```text
  Input:  cheapestTotal([4, 1, 2], [3, 5, 1])
  Output: 15
  Input:  cheapestTotal([10], [3])
  Output: 30
  Input:  cheapestTotal([], [])
  Output: 0
  ```

- **Explanation:** Prices ascending are `1, 2, 4` and amounts descending are `5, 3, 1`. The total is `1 * 5 + 2 * 3 + 4 * 1 = 15`. Pairing in the given order would cost `4 * 3 + 1 * 5 + 2 * 1 = 19`.
- **Hints:**
  - **Hint 1:** Where would you like the biggest amount to be paired: with a cheap price or an expensive one?
  - **Hint 2:** Pair the biggest amount with the cheapest price, the next biggest with the next cheapest, and so on. Which direction should each list be sorted in?
  - **Hint 3:** Sort a copy of `prices` smallest first and a copy of `amounts` biggest first. Add `prices[i] * amounts[i]` for every position.
- **Starter code:**

  ```js
  function cheapestTotal(prices, amounts) {
    // TODO: sort prices ascending, amounts descending, add up the products
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Can All the Dolls Nest

- **Difficulty:** Basic
- **Concepts:** sort by one key, check a chain on both keys, strict comparison
- **Problem description:** A craft shop sells wooden dolls with a width and a height. One doll fits inside another only when **both** its width and its height are **strictly smaller**. Write `canAllNest(dolls)` that returns `true` when all the dolls can be stacked into a single chain, each doll inside the next bigger one, and `false` otherwise.
- **Input:** `dolls`, an array of `[width, height]` pairs of positive whole numbers.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= dolls.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  canAllNest([[4, 6], [1, 2], [3, 5], [2, 3]])
  Output: true
  Input:  canAllNest([[1, 5], [2, 3]])
  Output: false
  Input:  canAllNest([[2, 2], [2, 3]])
  Output: false
  ```

- **Explanation:** In the first call the widths in order are 1, 2, 3, 4 and the heights 2, 3, 5, 6, so each doll fits in the next. In the second call the doll of width 1 is taller than the doll of width 2. In the third call equal widths never nest.
- **Hints:**
  - **Hint 1:** If a chain of all the dolls exists, in what order must the widths appear?
  - **Hint 2:** After sorting by width, which pairs of dolls do you still need to check? What do equal widths do to a check that wants `<`?
  - **Hint 3:** Sort a copy by width. For each index from 1, return `false` unless both the width and the height are strictly bigger than those of the previous doll. Return `true` at the end.
- **Starter code:**

  ```js
  function canAllNest(dolls) {
    // TODO: sort a copy by width, then check each doll against the previous one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Top k in Original Order

- **Difficulty:** Intermediate
- **Concepts:** sorting positions, two sorts with different keys, restoring the original order
- **Problem description:** A game screen shows the `k` highest scores of the night, but they must be listed in the order the games were **played**, not from best to worst. A score that appears twice counts twice. When equal scores compete for the last place, the earlier game wins. Write `topKInOriginalOrder(scores, k)` that returns those scores in their original order. If `k` is at least the number of scores, return all of them.
- **Input:** `scores`, an array of whole numbers in the order played, and `k`, a whole number.
- **Output:** A new array with at most `k` scores.
- **Constraints:** `0 <= scores.length <= 100000`, `0 <= k`. Do not change the input.
- **Example:**

  ```text
  Input:  topKInOriginalOrder([5, 9, 6, 9, 1], 3)
  Output: [9, 6, 9]
  Input:  topKInOriginalOrder([7, 9, 7], 2)
  Output: [7, 9]
  Input:  topKInOriginalOrder([3, 1, 2], 5)
  Output: [3, 1, 2]
  ```

- **Explanation:** In the first call the three best games are at positions 1, 3 and 2 (scores 9, 9 and 6). Listed by position they read `9, 6, 9`. In the second call the 9 is the best and the two 7s compete for the second place. The earlier 7 wins, so the answer is `[7, 9]`, not `[9, 7]`.
- **Hints:**
  - **Hint 1:** The answer is decided by positions, so keep track of positions, not only values.
  - **Hint 2:** One sort chooses *which* games make the cut. A second sort on the chosen positions puts them back in play order.
  - **Hint 3:** Make a list of positions `0..n-1`. Sort it by score, biggest first, earlier position first on a tie. Keep the first `k` positions, sort those ascending, and read the scores through them.
- **Starter code:**

  ```js
  function topKInOriginalOrder(scores, k) {
    // TODO: sort positions by score, keep k of them, sort them again, map to scores
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Largest Triangle Perimeter

- **Difficulty:** Intermediate
- **Concepts:** descending sort, adjacent triples, why only neighbours need checking
- **Problem description:** A craftsperson wants to build a triangle from three sticks, using each stick whole. Three lengths make a real triangle only when the two shorter ones **together are strictly longer** than the longest one. Write `largestTrianglePerimeter(sticks)` that returns the largest perimeter of any triangle she can build, or `0` when no three sticks work.
- **Input:** `sticks`, an array of positive whole numbers (lengths).
- **Output:** A whole number: the biggest possible sum of three lengths that form a triangle, or `0`.
- **Constraints:** `0 <= sticks.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  largestTrianglePerimeter([2, 1, 2])
  Output: 5
  Input:  largestTrianglePerimeter([1, 2, 1, 10])
  Output: 0
  Input:  largestTrianglePerimeter([3, 2, 3, 4])
  Output: 10
  ```

- **Explanation:** In the third call the sticks 4, 3 and 3 work because `3 + 3 > 4`, giving `10`. In the second call the best-looking triple `10, 2, 1` fails (`2 + 1` is not above 10), and so does `2, 1, 1`.
- **Hints:**
  - **Hint 1:** Suppose you fix the longest stick of the triangle. Which two other sticks would give the biggest perimeter if they work?
  - **Hint 2:** The two longest sticks that are not longer than it. If that pair fails the test, can a shorter pair succeed?
  - **Hint 3:** Sort a copy biggest first. For each index `i` that has two sticks after it, test `sorted[i + 1] + sorted[i + 2] > sorted[i]`. The first index that passes gives the answer. If none does, return `0`.
- **Starter code:**

  ```js
  function largestTrianglePerimeter(sticks) {
    // TODO: sort a copy biggest first, then test each stick with the next two
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Maximum Product of Three

- **Difficulty:** Intermediate
- **Concepts:** both ends of a sorted list, negative numbers, comparing two candidates
- **Problem description:** A board game scores a move by multiplying three tiles. The tile values may be negative, and the player takes three tiles from three different positions. Write `maxProductOfThree(numbers)` that returns the largest product the player can score. Notice that two negative tiles multiply to a positive number.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A whole number.
- **Constraints:** `3 <= numbers.length <= 100000`, values between `-1000` and `1000`. Do not change the input.
- **Example:**

  ```text
  Input:  maxProductOfThree([1, 2, 3, 4])
  Output: 24
  Input:  maxProductOfThree([-10, -10, 1, 3, 2])
  Output: 300
  Input:  maxProductOfThree([-5, -4, -3])
  Output: -60
  ```

- **Explanation:** In the second call the three biggest numbers give only `1 * 2 * 3 = 6`, but the two very negative tiles and the biggest tile give `(-10) * (-10) * 3 = 300`. In the third call every choice is negative, and the only choice gives `-60`.
- **Hints:**
  - **Hint 1:** When is a product of three numbers large? Think about how many of the factors are negative.
  - **Hint 2:** In an ascending list the biggest values are at the right end and the most negative values are at the left end. Which three numbers could give the answer?
  - **Hint 3:** Sort a copy ascending. Candidate A is the product of the last three. Candidate B is the product of the first two and the last one. Return the larger.
- **Starter code:**

  ```js
  function maxProductOfThree(numbers) {
    // TODO: sort a copy, then compare the two candidate products
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Groups With a Small Spread

- **Difficulty:** Intermediate
- **Concepts:** greedy grouping on sorted data, starting a new group, spread (largest minus smallest)
- **Problem description:** A swim club puts people into lanes by age. The **spread** of a lane is its oldest age minus its youngest age, and no lane may have a spread above `maxSpread`. Write `groupsWithSmallSpread(ages, maxSpread)` that splits everyone into the **fewest** lanes and returns the lanes, each lane listed youngest first and the lanes ordered from the youngest lane to the oldest.
- **Input:** `ages`, an array of whole numbers, and `maxSpread`, a whole number `>= 0`.
- **Output:** An array of arrays.
- **Constraints:** `0 <= ages.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  groupsWithSmallSpread([8, 3, 1, 10, 4, 12], 3)
  Output: [[1, 3, 4], [8, 10], [12]]
  Input:  groupsWithSmallSpread([2, 2, 2], 0)
  Output: [[2, 2, 2]]
  Input:  groupsWithSmallSpread([], 5)
  Output: []
  ```

- **Explanation:** After sorting, `1, 3, 4` fit one lane (`4 - 1 = 3`). The age 8 is more than 3 above 1, so it opens a new lane, which takes 10 but not 12 (`12 - 8 = 4`).
- **Hints:**
  - **Hint 1:** The youngest person must be in some lane. How many other people can that lane hold at most?
  - **Hint 2:** Fill a lane as far as it can go before opening the next. Compare each age with the **first** age of its lane, not with the previous person.
  - **Hint 3:** Sort a copy. For each age: if there is no lane yet, or `age - firstAgeOfLastLane > maxSpread`, start a new lane with it. Otherwise add it to the last lane.
- **Starter code:**

  ```js
  function groupsWithSmallSpread(ages, maxSpread) {
    // TODO: sort a copy, then start a new group whenever the spread would be exceeded
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Fairest Team of k

- **Difficulty:** Intermediate
- **Concepts:** smallest range among `k` neighbours, windows over sorted data
- **Problem description:** A coach must pick exactly `k` players from a squad. A team is **fair** when the difference between its strongest and weakest skill is small. Write `fairestGap(skills, k)` that returns the smallest possible difference (strongest minus weakest) over all teams of `k` players. If the squad has fewer than `k` players, return `-1`.
- **Input:** `skills`, an array of whole numbers, and `k`, a whole number.
- **Output:** A whole number, or `-1`.
- **Constraints:** `1 <= k`, `0 <= skills.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  fairestGap([90, 4, 87, 100, 85, 2], 3)
  Output: 5
  Input:  fairestGap([5, 5, 5], 2)
  Output: 0
  Input:  fairestGap([1, 2], 3)
  Output: -1
  ```

- **Explanation:** Sorted, the skills are `2, 4, 85, 87, 90, 100`. The team `85, 87, 90` has the difference `90 - 85 = 5`, and no other three players come closer.
- **Hints:**
  - **Hint 1:** Imagine the best team's weakest player. Could a stronger team member who is not next in the sorted order ever help?
  - **Hint 2:** The best team always uses `k` players that sit side by side in the sorted list. How many such groups are there?
  - **Hint 3:** If `k` is more than the length, return `-1`. Sort a copy. For each start index with `k` items available, the gap is `sorted[start + k - 1] - sorted[start]`. Keep the smallest.
- **Starter code:**

  ```js
  function fairestGap(skills, k) {
    // TODO: return -1 if k is too big, else the smallest gap over k neighbours
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Most Meetings in One Room

- **Difficulty:** Intermediate
- **Concepts:** choosing the sort key, sorting by end time, greedy selection
- **Problem description:** One room is free all day, and many groups ask for it with a start and an end time. Two meetings may not overlap, but a meeting may start at the exact moment another one ends. Write `mostMeetings(meetings)` that returns the largest number of requests the room can hold. Compare what happens when you sort by start time with what happens when you sort by end time.
- **Input:** `meetings`, an array of `[start, end]` pairs with `start < end`.
- **Output:** A whole number.
- **Constraints:** `0 <= meetings.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  mostMeetings([[1, 3], [2, 4], [3, 5]])
  Output: 2
  Input:  mostMeetings([[1, 10], [2, 3], [4, 5]])
  Output: 2
  Input:  mostMeetings([])
  Output: 0
  ```

- **Explanation:** In the second call, taking the long meeting `[1, 10]` first blocks everything else and would give only 1. Taking `[2, 3]` and `[4, 5]` gives 2.
- **Hints:**
  - **Hint 1:** Which meeting leaves the room free for the longest time afterwards: the one that starts first, the shortest one, or the one that ends first?
  - **Hint 2:** Always take the meeting that finishes earliest among those that still fit. How does sorting make "the next one that finishes earliest" easy to find?
  - **Hint 3:** Sort a copy by end time. Keep `lastEnd` (start with `-Infinity`) and a counter. For each meeting, if `start >= lastEnd`, count it and set `lastEnd` to its end.
- **Starter code:**

  ```js
  function mostMeetings(meetings) {
    // TODO: sort a copy by end time, then take every meeting that starts at or after lastEnd
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Cookies for Children

- **Difficulty:** Intermediate
- **Concepts:** assigning by sorted order, two sorted lists, two pointers
- **Problem description:** A teacher has cookies of different sizes and children who each want a cookie of at least a certain size (their **greed**). A child gets at most one cookie, and a cookie goes to at most one child. A child is content when the cookie is at least as big as their greed. Write `contentChildren(greed, cookies)` that returns the largest number of children that can be made content.
- **Input:** `greed`, an array of positive whole numbers (one per child), and `cookies`, an array of positive whole numbers (cookie sizes).
- **Output:** A whole number.
- **Constraints:** Both arrays have length at most `100000`, and either may be empty. Do not change the inputs.
- **Example:**

  ```text
  Input:  contentChildren([1, 2, 3], [1, 1])
  Output: 1
  Input:  contentChildren([10, 9, 8, 7], [5, 6, 7, 8])
  Output: 2
  Input:  contentChildren([5], [])
  Output: 0
  ```

- **Explanation:** In the second call the cookies 5 and 6 are too small for everyone. Cookie 7 satisfies the child with greed 7, and cookie 8 satisfies greed 8.
- **Hints:**
  - **Hint 1:** Would you give a huge cookie to a child who is happy with a tiny one?
  - **Hint 2:** Go through the cookies from smallest to biggest, and always offer a cookie to the least greedy child who is still waiting. If it is too small for that child, it is too small for all the others.
  - **Hint 3:** Sort copies of both lists ascending. Keep `child = 0`. For each cookie, if `child` is still a valid index and `cookie >= greed[child]`, add 1 to `child`. The answer is `child`.
- **Starter code:**

  ```js
  function contentChildren(greed, cookies) {
    // TODO: sort copies of both lists, then walk the cookies with one pointer on the children
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Fewest Bills to Pass Half

- **Difficulty:** Intermediate
- **Concepts:** descending sort, running total, a target derived from the total
- **Problem description:** A club has a pile of unpaid bills and wants to settle **at least half** of the total amount owed, paying as few bills as possible. Write `fewestBillsForHalf(bills)` that returns the smallest number of bills whose sum is at least half of the sum of all bills. With no bills, nothing is owed, so the answer is `0`.
- **Input:** `bills`, an array of positive whole numbers.
- **Output:** A whole number.
- **Constraints:** `0 <= bills.length <= 100000`. Do not change the input. Compare `paid * 2` with the total instead of dividing, so that no fractions appear.
- **Example:**

  ```text
  Input:  fewestBillsForHalf([5, 1, 4, 2, 8])
  Output: 2
  Input:  fewestBillsForHalf([3, 3, 3, 3])
  Output: 2
  Input:  fewestBillsForHalf([])
  Output: 0
  ```

- **Explanation:** In the first call the total is 20, so half is 10. Paying the biggest bill gives 8, which is not enough. Adding the next biggest gives 13, which is enough. Two bills.
- **Hints:**
  - **Hint 1:** To reach a target with as few bills as possible, which bill should you pay first?
  - **Hint 2:** Pay the biggest bill, then the next biggest, and stop as soon as the paid amount reaches half. Compute the total first.
  - **Hint 3:** Add all bills to get `total`. Sort a copy biggest first. Keep `paid = 0` and `count = 0`. While `paid * 2 < total`, add `sorted[count]` to `paid` and add 1 to `count`. Return `count`.
- **Starter code:**

  ```js
  function fewestBillsForHalf(bills) {
    // TODO: add up the total, sort biggest first, pay bills until paid * 2 >= total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Load the Truck

- **Difficulty:** Intermediate
- **Concepts:** sorting by a ratio, greedy filling, taking a fraction of the last item
- **Problem description:** A truck can carry `capacity` kilograms. A farm offers bags of goods that can be **split**: each offer is `[value, weight]`, and taking half of the weight gives half of the value. Write `bestLoadValue(items, capacity)` that returns the largest total value the truck can carry. Order the offers by value per kilogram.
- **Input:** `items`, an array of `[value, weight]` pairs of positive whole numbers, and `capacity`, a whole number `>= 0`.
- **Output:** A number (it may have a fractional part, but the examples are exact).
- **Constraints:** `0 <= items.length <= 100000`. Do not change the input. Compute a partial item as `value * room / weight`.
- **Example:**

  ```text
  Input:  bestLoadValue([[60, 10], [100, 20], [120, 30]], 50)
  Output: 240
  Input:  bestLoadValue([[10, 5]], 3)
  Output: 6
  Input:  bestLoadValue([], 10)
  Output: 0
  ```

- **Explanation:** In the first call the ratios are 6, 5 and 4 per kilogram. The first two fit whole (`60 + 100`, 30 kg), and 20 kg remain for two thirds of the last offer: `120 * 20 / 30 = 80`. Total `240`.
- **Hints:**
  - **Hint 1:** Which offer gives the most value for every kilogram of space?
  - **Hint 2:** Fill the truck from the best ratio down. When an offer no longer fits whole, take the part that does.
  - **Hint 3:** Sort a copy by `value / weight`, biggest first. Keep `room = capacity` and `total = 0`. For each offer: if `weight <= room`, add its value and reduce `room`. Otherwise add `value * room / weight` and stop.
- **Starter code:**

  ```js
  function bestLoadValue(items, capacity) {
    // TODO: sort by value per kilogram, take whole offers while they fit, then a fraction
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Deal Cards in Runs

- **Difficulty:** Intermediate
- **Concepts:** smallest-first greedy, sorted list plus a count `Map`, sorting versus hashing
- **Problem description:** A card game deals a hand into **runs**: each run is `runLength` cards with consecutive numbers (for example 4, 5, 6 for length 3), and every card must be used exactly once. Write `canDealInRuns(cards, runLength)` that returns `true` when the whole hand can be split into such runs, and `false` otherwise. An empty hand can be dealt.
- **Input:** `cards`, an array of whole numbers (repeats allowed), and `runLength`, a whole number `>= 1`.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= cards.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  canDealInRuns([1, 2, 3, 6, 2, 3, 4, 7, 8], 3)
  Output: true
  Input:  canDealInRuns([1, 2, 3, 4, 5], 4)
  Output: false
  Input:  canDealInRuns([1, 3], 2)
  Output: false
  ```

- **Explanation:** In the first call the runs are `1, 2, 3`, `2, 3, 4` and `6, 7, 8`. In the second call five cards cannot be split into runs of four. In the third call there is no 2 to follow the 1.
- **Hints:**
  - **Hint 1:** Look at the smallest card still unused. Which run must it belong to?
  - **Hint 2:** Nothing smaller is left, so it must **start** a run. A `Map` of how many copies of each number remain tells you whether the next numbers are available.
  - **Hint 3:** If the number of cards is not a multiple of `runLength`, return `false`. Count the cards in a `Map`, and sort a copy. For each card in sorted order whose count is not 0: use one copy of each of `card`, `card + 1`, ... up to `runLength` cards, and return `false` if one is missing.
- **Starter code:**

  ```js
  function canDealInRuns(cards, runLength) {
    // TODO: count the cards, then start a run at each smallest remaining card
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Reorder the Log Lines

- **Difficulty:** Medium
- **Concepts:** parsing text, a comparator with several rules, keeping some items out of the sort
- **Problem description:** A server writes lines of the form `identifier content`. The identifier is the text before the first space, and the content is everything after it. A line is a **digit-log** when the first character of its content is a digit, and a **letter-log** otherwise. Write `reorderLogs(logs)` that returns a new array in which all letter-logs come first, sorted by content (compare the whole content text), with equal contents ordered by identifier. After them come the digit-logs, in their **original** order.
- **Input:** `logs`, an array of strings.
- **Output:** A new array with the same strings.
- **Constraints:** Every line has an identifier, one space and a non-empty content. Letter-log contents use lowercase letters and spaces only. `0 <= logs.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  reorderLogs(['dig1 8 1 5', 'let1 art can', 'dig2 3 6', 'let2 own kit', 'let3 art zero'])
  Output: ['let1 art can', 'let3 art zero', 'let2 own kit', 'dig1 8 1 5', 'dig2 3 6']
  Input:  reorderLogs(['b2 x y', 'a9 x y'])
  Output: ['a9 x y', 'b2 x y']
  Input:  reorderLogs([])
  Output: []
  ```

- **Explanation:** In the first call the letter-log contents are `art can`, `own kit` and `art zero`. Sorted, they read `art can`, `art zero`, `own kit`. The digit-logs follow without being sorted. In the second call the contents tie, so the identifiers `a9` and `b2` decide.
- **Hints:**
  - **Hint 1:** Which part of a line do you compare first, and which part only breaks ties?
  - **Hint 2:** Digit-logs keep their order, so never sort them. Put them in a separate list while you read the lines.
  - **Hint 3:** For each line, find the first space with `indexOf` and cut the line with `slice` into id and content. Send a digit-log to one list. Send a letter-log, together with its id and content, to another. Sort that second list by content, then id. Return its lines followed by the digit-logs.
- **Starter code:**

  ```js
  function reorderLogs(logs) {
    // TODO: split each line, keep digit-logs aside, sort letter-logs by content then id
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Closest Across Two Lists

- **Difficulty:** Medium
- **Concepts:** sorting both lists, merge-style walk with two pointers, brute force versus sorted
- **Problem description:** Two shops list their prices for similar goods, each list in no particular order. A shopper wants to pick one price from shop A and one from shop B that are as close as possible. Write `closestAcrossLists(pricesA, pricesB)` that returns the smallest absolute difference between a price of A and a price of B, or `null` when either list is empty. Problems 10 and 14 looked inside one list. Here the two values come from different lists.
- **Input:** `pricesA` and `pricesB`, arrays of whole numbers.
- **Output:** A whole number `>= 0`, or `null`.
- **Constraints:** Each list has at most `100000` values, so checking every pair (up to ten billion pairs) is too slow. Do not change the inputs.
- **Example:**

  ```text
  Input:  closestAcrossLists([1, 9, 15, 3], [20, 8, 12])
  Output: 1
  Input:  closestAcrossLists([5], [5])
  Output: 0
  Input:  closestAcrossLists([], [4])
  Output: null
  ```

- **Explanation:** In the first call 9 (shop A) and 8 (shop B) differ by 1, and no other pair is closer.
- **Hints:**
  - **Hint 1:** Inside one sorted list the closest pair is a neighbour pair. What would "neighbours" mean for two sorted lists?
  - **Hint 2:** Keep one pointer in each sorted list and compare the two values under the pointers. If the A value is smaller, could that A value get closer to any later (bigger) B value?
  - **Hint 3:** Sort copies of both lists. Start both pointers at 0 and `smallest = Infinity`. While both pointers are inside their lists: update `smallest` with the absolute difference, then move forward the pointer whose value is smaller. Return `smallest`.
- **Starter code:**

  ```js
  function closestAcrossLists(pricesA, pricesB) {
    // TODO: return null for an empty list, sort copies, then walk both with two pointers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Rank Teams by Votes

- **Difficulty:** Medium
- **Concepts:** a comparator over arrays of counts, tie-breaking through several levels, a `Map` of tallies
- **Problem description:** Voters rank the teams of a league. Each vote is a string listing the teams from best to worst, so `'MNO'` puts M first, N second and O third. Every vote lists the same teams, each a single uppercase letter. Rank the teams by their number of first places; teams tied on that are ranked by second places, then third places, and so on. Teams still tied are ordered alphabetically. Write `rankTeams(votes)` that returns the teams as one string, best first.
- **Input:** `votes`, an array of strings.
- **Output:** A string of the team letters, or `''` when there are no votes.
- **Constraints:** `0 <= votes.length <= 1000`. Every vote contains the same distinct letters, at most 26 of them. Do not change the input.
- **Example:**

  ```text
  Input:  rankTeams(['MNO', 'NMO', 'NOM'])
  Output: 'NMO'
  Input:  rankTeams(['PQ', 'QP'])
  Output: 'PQ'
  Input:  rankTeams(['Z'])
  Output: 'Z'
  ```

- **Explanation:** In the first call N has two first places, M has one, O has none, so the order is N, M, O. In the second call P and Q tie on every position, and `P` comes before `Q` alphabetically.
- **Hints:**
  - **Hint 1:** Which numbers describe how voters treated one team?
  - **Hint 2:** For each team keep an array whose entry `p` counts the votes that put it in position `p`. Comparing two teams means comparing these arrays from position 0 onwards.
  - **Hint 3:** Build a `Map` from team to counts by reading every vote. Sort the team letters with a comparator: for each position, at the first place where the two counts differ, the team with the bigger count comes first. If no position differs, compare the letters. Join the sorted letters.
- **Starter code:**

  ```js
  function rankTeams(votes) {
    // TODO: tally the positions of every team, then sort the teams with a multi-level comparator
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Comparator From Rules

- **Difficulty:** Medium
- **Concepts:** a function that returns a function, rules as data, multi-key comparison
- **Problem description:** Reports are sorted by different rules on different days, such as "oldest first, then name A to Z". Instead of writing a new comparator each time, write `makeComparator(rules)` that **returns** a comparator. `rules` is an array of `{ field, order }` objects, where `field` names a property and `order` is `'asc'` or `'desc'`. The returned function checks the rules in order. The first rule where the two items differ decides. It returns a negative number when `a` comes first, a positive number when `b` comes first, and `0` when no rule separates them. Values are numbers or strings, compared with `<` and `>`.
- **Input:** `rules`, an array of `{ field, order }` objects (possibly empty).
- **Output:** A function `(a, b) => number`.
- **Constraints:** Every item has every named field. An empty `rules` array must leave the order of a stable sort unchanged.
- **Example:**

  ```text
  people = [{ name: 'Cy', age: 30 }, { name: 'Ann', age: 25 }, { name: 'Bo', age: 30 }]
  Rules:  [{ field: 'age', order: 'desc' }, { field: 'name', order: 'asc' }]
  Sorted names: Bo, Cy, Ann
  Rules:  [{ field: 'name', order: 'asc' }]
  Sorted names: Ann, Bo, Cy
  Rules:  []
  Sorted names: Cy, Ann, Bo
  ```

- **Explanation:** In the first call Cy and Bo tie on age 30, so the name rule puts Bo first. Ann is younger, and the age rule is descending, so she comes last. With no rules everything ties and a stable sort keeps the original order.
- **Hints:**
  - **Hint 1:** What does one rule on its own return for two items?
  - **Hint 2:** The returned function loops over the rules. At the first rule where the values differ, it returns that rule's answer, reversed for `'desc'`. After the loop it returns `0`.
  - **Hint 3:** Pseudocode for one rule: read both values. If they are equal, go to the next rule. Otherwise the answer is `-1` when the left value is smaller and `1` otherwise. If the order is `'desc'`, flip the sign of the answer.
- **Starter code:**

  ```js
  function makeComparator(rules) {
    // TODO: return a function (a, b) => number that applies the rules in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Lazy Sorted Tracker

- **Difficulty:** Medium
- **Concepts:** a class, a "dirty" flag, sorting only when needed, counting real work
- **Problem description:** A dashboard receives many new numbers and now and then asks for the k-th smallest number or the median. Sorting after every new number wastes work when no question arrives in between. Write a class `LazySortedList` with: `add(value)`, which stores a number; `kthSmallest(k)`, which returns the k-th smallest (counting from 1), or `null` when `k` is not between 1 and the size; `median()`, which returns the value at index `Math.floor((size - 1) / 2)` of the sorted numbers, or `null` when empty; and a property `sortsDone` that counts how many times the stored numbers were really sorted. A question may sort only when numbers were added since the last sort.
- **Input:** Method calls as described.
- **Output:** The values above.
- **Constraints:** A question that returns `null` must not sort. Do not use a heap or a library.
- **Example:**

  ```text
  list.add(5); list.add(1); list.add(3);
  list.kthSmallest(2)   returns 3, and list.sortsDone is 1
  list.median()         returns 3, and list.sortsDone is still 1
  list.add(2);
  list.kthSmallest(1)   returns 1, and list.sortsDone is 2
  new list: list.median() returns null, and list.sortsDone is 0
  ```

- **Explanation:** The first question finds the numbers out of order and sorts them once. The median needs no new sort because nothing was added. After `add(2)` the order is broken again, so the next question sorts a second time.
- **Hints:**
  - **Hint 1:** When are the stored numbers already in order? What event breaks that?
  - **Hint 2:** Keep a flag such as `isSorted`. `add` sets it to `false`. A question that needs order sorts only if the flag is `false`, and then sets it to `true`.
  - **Hint 3:** Write a helper `ensureSorted()`: if the flag is false, sort the numbers, set the flag, and add 1 to `sortsDone`. In each question, return `null` first when the input is invalid, then call the helper, then read one position.
- **Starter code:**

  ```js
  class LazySortedList {
    constructor() {
      // TODO: the stored numbers, a flag for "in order", and sortsDone
    }

    add(value) {
      // TODO
    }

    kthSmallest(k) {
      // TODO
    }

    median() {
      // TODO
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Comparator Contract Checker

- **Difficulty:** Medium
- **Concepts:** the rules a comparator must obey, testing by exhaustive checking, `Math.sign`
- **Problem description:** `sort` trusts a comparator to follow three rules for any values `x`, `y`, `z`. **Reflexive:** `compare(x, x)` is `0`. **Antisymmetric:** `compare(x, y)` and `compare(y, x)` have opposite signs (or are both `0`). **Transitive:** if `compare(x, y) <= 0` and `compare(y, z) <= 0`, then `compare(x, z) <= 0`. A comparator that breaks a rule gives unpredictable orders. Write `findComparatorFlaw(compare, samples)` that tries every `x`, `y` and `z` taken from `samples` (the same sample may be used more than once) and returns the name of the first rule that fails, checking in the order above: `'reflexive'`, `'antisymmetric'` or `'transitive'`. Return `null` when no rule fails.
- **Input:** `compare`, a function of two values, and `samples`, an array of values.
- **Output:** A string or `null`.
- **Constraints:** `0 <= samples.length <= 30`. Do not call `sort`.
- **Example:**

  ```text
  compare = (a, b) => a - b                samples [3, 1, 2]  ->  null
  compare = (a, b) => (a < b ? -1 : 1)     samples [2, 5]     ->  'reflexive'
  compare = (a, b) => a > b                samples [1, 2]     ->  'antisymmetric'
  rock-paper-scissors: 0 for equal moves, -1 when a beats b, else 1
  (rock beats scissors, scissors beat paper, paper beats rock)
  samples ['rock', 'paper', 'scissors']                       ->  'transitive'
  ```

- **Explanation:** The second comparator says `compare(2, 2)` is `1`, never `0`. The third returns `false` (0) for `(1, 2)` and `true` (1) for `(2, 1)`, so the signs are not opposite. In the last case rock comes before scissors, scissors before paper, but paper beats rock.
- **Hints:**
  - **Hint 1:** Test one rule at a time. How many samples does each rule need to look at at once?
  - **Hint 2:** `Math.sign(value)` turns a number, `true` or `false` into `-1`, `0` or `1`, which makes "opposite signs" easy to test.
  - **Hint 3:** Loop over each `x`: if its sign against itself is not 0, return `'reflexive'`. Loop over each pair: if `sign(compare(x, y))` is not `-sign(compare(y, x))`, return `'antisymmetric'`. Loop over each triple: if `compare(x, y) <= 0` and `compare(y, z) <= 0` but `compare(x, z) > 0`, return `'transitive'`. Otherwise return `null`.
- **Starter code:**

  ```js
  function findComparatorFlaw(compare, samples) {
    // TODO: check the three rules in order with loops over the samples
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Pick the Sort for the Job

- **Difficulty:** Medium
- **Concepts:** choosing a tool from the data, one scan for facts, ordered decision rules
- **Problem description:** A helper must choose how to answer a request about a list of numbers. Write `pickSortingTool(values, task)` that returns one label, using the first rule that matches. **Rule 1:** the task `'largest'` (only the biggest or smallest value is wanted) gives `'scan'`. **Rule 2:** the task `'kth'` (one value by rank) gives `'quickselect'` when there are more than 1000 values, otherwise `'built-in sort'`. **For the task `'sorted'` (a full sorted copy):** with 20 values or fewer give `'insertion sort'`. Otherwise, if all values are whole numbers and their **range** (`largest - smallest + 1`) is at most twice the number of values, give `'counting sort'`. In every other case give `'built-in sort'`.
- **Input:** `values`, an array of numbers, and `task`, one of `'largest'`, `'kth'`, `'sorted'`.
- **Output:** One of the labels above.
- **Constraints:** `0 <= values.length <= 100000`. Read the facts you need with at most one pass over `values`. Do not sort.
- **Example:**

  ```text
  Input:  pickSortingTool([5, 3, 9], 'sorted')
  Output: 'insertion sort'
  Input:  pickSortingTool(ages, 'sorted')   (ages: 500 whole numbers from 0 to 99)
  Output: 'counting sort'
  Input:  pickSortingTool(prices, 'sorted') (prices: 500 values, some with decimals)
  Output: 'built-in sort'
  Input:  pickSortingTool(anything, 'largest')
  Output: 'scan'
  ```

- **Explanation:** Three values are a tiny input. The 500 ages have range 100, below `2 * 500`, so counting wins. Decimals rule counting sort out. For `'largest'` no list needs sorting at all.
- **Hints:**
  - **Hint 1:** Which of the three tasks need no facts about the data? Handle them first.
  - **Hint 2:** For `'sorted'` you need the smallest value, the biggest value and whether every value is a whole number. `Number.isInteger` answers the last one. One loop can track all three.
  - **Hint 3:** If the task is `'largest'` return `'scan'`. If it is `'kth'` compare the length with 1000. Otherwise, if the length is 20 or less return `'insertion sort'`. Scan for the smallest, the biggest and `allWhole`. Compute the range and test the counting-sort rule. Else `'built-in sort'`.
- **Starter code:**

  ```js
  function pickSortingTool(values, task) {
    // TODO: apply the rules in order; scan once for the facts only when the task is 'sorted'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Keep the Newest Record per Id

- **Difficulty:** Medium
- **Concepts:** sorting by id then time, reading the end of each run, stability, sorting versus a `Map`
- **Problem description:** A sensor network sends records `[id, time, reading]`, in no particular order, and several records can share one id. Write `newestPerId(records)` that returns, for every id, only its **newest** record (the one with the biggest `time`), ordered by id ascending. If two records of the same id have the same newest time, the one that comes **later in the input** is kept.
- **Input:** `records`, an array of `[id, time, reading]` arrays, with whole-number ids and times and a text reading.
- **Output:** A new array of records, one per id.
- **Constraints:** `0 <= records.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  newestPerId([[2, 5, 'b1'], [1, 3, 'a1'], [2, 9, 'b2'], [1, 3, 'a2']])
  Output: [[1, 3, 'a2'], [2, 9, 'b2']]
  Input:  newestPerId([[4, 1, 'x']])
  Output: [[4, 1, 'x']]
  Input:  newestPerId([])
  Output: []
  ```

- **Explanation:** For id 1 both records have time 3, so the later one in the input (`'a2'`) is kept. For id 2 the record with time 9 is newer than the one with time 5.
- **Hints:**
  - **Hint 1:** If records of the same id sit next to each other and are ordered by time, where is the newest one in each block?
  - **Hint 2:** `sort` is stable, so records that tie on both id and time keep their input order. Which end of a block then holds the winner?
  - **Hint 3:** Sort a copy by id, then time. Walk the list: keep the record at `index` when it is the last one, or when the next record has a different id. A second approach keeps a `Map` from id to the best record so far.
- **Starter code:**

  ```js
  function newestPerId(records) {
    // TODO: sort a copy by id then time, then keep the last record of each id
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Flag the Outliers

- **Difficulty:** Medium
- **Concepts:** median of a sorted slice, quartiles, fences, filtering in original order
- **Problem description:** A shop wants to spot unusual daily sales. Use this rule. Sort a copy and cut it into a lower half (the first `floor(n / 2)` values) and an upper half (the last `floor(n / 2)` values; with an odd `n` the middle value belongs to neither). `q1` is the median of the lower half, `q3` the median of the upper half (the median of an even-sized list is the mean of its two middle values). With `spread = q3 - q1`, a value is an **outlier** when it is below `q1 - 1.5 * spread` or above `q3 + 1.5 * spread`. Write `findOutliers(sales)` that returns the outliers in the order they appear in `sales`. With fewer than 4 values return `[]`.
- **Input:** `sales`, an array of numbers.
- **Output:** An array of numbers.
- **Constraints:** `0 <= sales.length <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  findOutliers([10, 12, 11, 13, 12, 95, 11, 10, 13])
  Output: [95]
  Input:  findOutliers([3, 3, 3, 3, 40, -30])
  Output: [40, -30]
  Input:  findOutliers([1, 2, 3])
  Output: []
  ```

- **Explanation:** In the first call the sorted list is `10, 10, 11, 11, 12, 12, 13, 13, 95`. The halves are `10, 10, 11, 11` and `12, 13, 13, 95`, so `q1 = 10.5` and `q3 = 13`. The spread is `2.5`, the high fence is `13 + 3.75 = 16.75`, and only 95 is above it.
- **Hints:**
  - **Hint 1:** You need the median of two slices of a sorted list. Write a helper for the median of a sorted list first.
  - **Hint 2:** `slice(0, half)` gives the lower half, and `slice(sorted.length - half)` gives the upper half. Why does that skip the middle value for an odd length?
  - **Hint 3:** Return `[]` for fewer than 4 values. Sort a copy, find `q1` and `q3` with the helper, compute the two fences, and filter the **original** list so that the order of the sales is kept.
- **Starter code:**

  ```js
  function findOutliers(sales) {
    // TODO: median helper, quartiles from a sorted copy, fences, then filter the original list
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Unique Seat Numbers

- **Difficulty:** Medium
- **Concepts:** a sorted pass with a running marker, greedy raising, why sorting replaces repeated lookups
- **Problem description:** A theatre printed tickets, and some show the same seat number. A ticket can be reprinted with a **higher** number (never lower), and each +1 costs one step. After reprinting, no two tickets may share a number. Write `minimumRaises(tickets)` that returns the smallest total number of steps.
- **Input:** `tickets`, an array of whole numbers.
- **Output:** A whole number: the total of all raises.
- **Constraints:** `0 <= tickets.length <= 100000`, `0 <= tickets[i] <= 100000`. Do not change the input.
- **Example:**

  ```text
  Input:  minimumRaises([3, 2, 1, 2, 1, 7])
  Output: 6
  Input:  minimumRaises([5, 5, 5])
  Output: 3
  Input:  minimumRaises([])
  Output: 0
  ```

- **Explanation:** In the second call the tickets become 5, 6 and 7, which costs `0 + 1 + 2 = 3`. In the first call sorted `1, 1, 2, 2, 3, 7` become `1, 2, 3, 4, 5, 7`, which costs `0 + 1 + 1 + 2 + 2 + 0 = 6`.
- **Hints:**
  - **Hint 1:** In what order should you give out numbers so that you never have to look back at earlier tickets, only at the last number given?
  - **Hint 2:** Go from the smallest ticket upwards. Each ticket needs a number above the last one given, and it is never lowered below its own value.
  - **Hint 3:** Sort a copy ascending. Keep `lastUsed = -Infinity` and `steps = 0`. For each ticket, the new number is the larger of the ticket and `lastUsed + 1`. Add the difference to `steps` and store the new number in `lastUsed`.
- **Starter code:**

  ```js
  function minimumRaises(tickets) {
    // TODO: sort a copy, then give each ticket the smallest number above lastUsed that is not below it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can sort a copy, scan neighbours, and give a correct answer for empty and one-item lists.
- [ ] I can say, in one sentence, why checking neighbours is enough for duplicates, closest pairs and meeting clashes.
- [ ] I can sort positions or value and position pairs when the answer must refer to the original list.
- [ ] I can build a sorted key (letters, or names joined by a separator) and group items in a `Map`.
- [ ] I can write ranks, percentiles, medians and quartiles from a sorted copy and say what my tie rule is.
- [ ] I can pair or assign items by sorted order and explain why that order is the best one.
- [ ] I can write a comparator with several rules, a derived key or a custom rank table, and compute expensive keys only once.
- [ ] I can compare a sorting solution with a `Set`, a `Map`, a single scan and counting sort, and state the total cost of each.
- [ ] I can choose a sort for given limits (size, value range, how sorted the data already is, whether ties must keep their order).
- [ ] I can dry-run a "sort, then scan" solution on paper and match it to the code.

## Solutions and Explanations

### Solution 01: Longest Silence

```js
const assert = require('node:assert/strict');

function longestSilence(minutes) {
  const sorted = minutes.slice().sort((a, b) => a - b);
  let longest = 0;
  for (let index = 1; index < sorted.length; index += 1) {
    const gap = sorted[index] - sorted[index - 1];
    if (gap > longest) {
      longest = gap;
    }
  }
  return longest;
}

assert.equal(longestSilence([30, 5, 12, 50]), 20);
assert.equal(longestSilence([10, 10, 10]), 0);
assert.equal(longestSilence([4]), 0);
assert.equal(longestSilence([]), 0);
const original = [9, 1, 5];
assert.equal(longestSilence(original), 4); // additional test: sorted 1, 5, 9 gives gaps 4 and 4
assert.deepEqual(original, [9, 1, 5]); // the input keeps its order
console.log('Solution 01: all tests passed');
```

**Approach:** Two messages that follow each other in time are neighbours once the minutes are sorted, so the largest silence is the largest neighbour gap. Sorting a copy leaves the caller's array untouched. The loop starts at index 1 so that every pass has a previous value.

**Dry run:** `minutes = [30, 5, 12, 50]`, sorted copy `[5, 12, 30, 50]`.

| index | sorted[index - 1] | sorted[index] | gap | longest after |
|---|---|---|---|---|
| start | | | | 0 |
| 1 | 5 | 12 | 7 | 7 |
| 2 | 12 | 30 | 18 | 18 |
| 3 | 30 | 50 | 20 | 20 |

**Time complexity:** O(n log n), where n is the number of messages: the sort costs O(n log n) and the scan O(n), so the sort sets the total.

**Space complexity:** O(n) auxiliary for the sorted copy (plus the sort's own working memory, also counted as O(n)). The output is a single number.

**Edge cases:** With 0 or 1 message the loop never runs and the answer is 0. Equal minutes give a gap of 0, so all-equal input returns 0.

**Additional test:** `longestSilence([9, 1, 5])` is `4` (also asserted above).

### Solution 02: Repeated IDs Report

```js
const assert = require('node:assert/strict');

function repeatedIds(ids) {
  const sorted = ids.slice().sort((a, b) => a - b);
  const repeated = [];
  for (let index = 1; index < sorted.length; index += 1) {
    const equalsLeft = sorted[index] === sorted[index - 1];
    const alreadyListed = repeated.length > 0 && repeated[repeated.length - 1] === sorted[index];
    if (equalsLeft && !alreadyListed) {
      repeated.push(sorted[index]);
    }
  }
  return repeated;
}

assert.deepEqual(repeatedIds([7, 3, 7, 1, 3, 7]), [3, 7]);
assert.deepEqual(repeatedIds([4, 5, 6]), []);
assert.deepEqual(repeatedIds([]), []);
assert.deepEqual(repeatedIds([2, 2, 2, 2]), [2]); // additional test: many copies, one entry
assert.deepEqual(repeatedIds([9]), []);
console.log('Solution 02: all tests passed');
```

**Approach:** After sorting, equal IDs form a block. An ID is repeated when it equals its left neighbour. A block of three copies would trigger that test twice, so the answer's last entry tells us whether the ID is already listed. Because the scan goes upwards, the answer comes out in increasing order for free.

**Dry run:** `ids = [7, 3, 7, 1, 3, 7]`, sorted copy `[1, 3, 3, 7, 7, 7]`.

| index | sorted[index - 1] | sorted[index] | equal? | already listed? | repeated after |
|---|---|---|---|---|---|
| 1 | 1 | 3 | no | | [] |
| 2 | 3 | 3 | yes | no | [3] |
| 3 | 3 | 7 | no | | [3] |
| 4 | 7 | 7 | yes | no (last is 3) | [3, 7] |
| 5 | 7 | 7 | yes | yes (last is 7) | [3, 7] |

**Time complexity:** O(n log n): O(n log n) for the sort plus O(n) for the scan.

**Space complexity:** O(n) auxiliary for the sorted copy, plus up to n / 2 entries in the output.

**Edge cases:** An empty list or a one-item list has no neighbours, so the answer is `[]`. A block of equal values is listed once.

**Additional test:** `repeatedIds([2, 2, 2, 2])` is `[2]` (also asserted above).

#### Improved approach: two Sets

```js
const assert = require('node:assert/strict');

function repeatedIdsWithSets(ids) {
  const seen = new Set();
  const repeated = new Set();
  for (const id of ids) {
    if (seen.has(id)) {
      repeated.add(id);
    }
    seen.add(id);
  }
  return [...repeated].sort((a, b) => a - b);
}

assert.deepEqual(repeatedIdsWithSets([7, 3, 7, 1, 3, 7]), [3, 7]);
assert.deepEqual(repeatedIdsWithSets([4, 5, 6]), []);
assert.deepEqual(repeatedIdsWithSets([2, 2, 2, 2]), [2]);
console.log('Solution 02 (Sets): all tests passed');
```

**Trade-offs:** The Set version finds repeats in O(n) on average and sorts only the repeated values, so it is O(n + r log r) where r is the number of repeated IDs. It needs O(n) extra memory for the Sets. The sorting version needs no hash structure, and it is the better choice when you would sort the data anyway.

### Solution 03: Pair the Extremes

```js
const assert = require('node:assert/strict');

function pairTheExtremes(skills) {
  const sorted = skills.slice().sort((a, b) => a - b);
  const pairs = [];
  let left = 0;
  let right = sorted.length - 1;
  while (left < right) {
    pairs.push([sorted[left], sorted[right]]);
    left += 1;
    right -= 1;
  }
  return pairs;
}

assert.deepEqual(pairTheExtremes([5, 1, 9, 3]), [[1, 9], [3, 5]]);
assert.deepEqual(pairTheExtremes([4, 8, 6]), [[4, 8]]);
assert.deepEqual(pairTheExtremes([]), []);
assert.deepEqual(pairTheExtremes([7]), []);
assert.deepEqual(pairTheExtremes([2, 2, 2, 2]), [[2, 2], [2, 2]]); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** Once the skills are sorted, the weakest player is at one end and the strongest at the other. Two position markers start at the ends and step inwards, adding one pair per step. When they meet (odd count) the middle player has no partner, and `left < right` stops the loop.

**Dry run:** `skills = [5, 1, 9, 3]`, sorted copy `[1, 3, 5, 9]`.

| Step | left | right | left < right? | pair added | pairs after |
|---|---|---|---|---|---|
| 1 | 0 | 3 | yes | [1, 9] | [[1, 9]] |
| 2 | 1 | 2 | yes | [3, 5] | [[1, 9], [3, 5]] |
| 3 | 2 | 1 | no, the loop stops | | [[1, 9], [3, 5]] |

**Time complexity:** O(n log n): the sort dominates the O(n) pairing loop.

**Space complexity:** O(n) auxiliary for the sorted copy, plus the output of about n / 2 pairs.

**Edge cases:** Empty and one-player lists return `[]`. For an odd count, the middle player is left out because `left` and `right` meet.

**Additional test:** `pairTheExtremes([2, 2, 2, 2])` is `[[2, 2], [2, 2]]` (also asserted above).

### Solution 04: Count Neighbouring Rooms

```js
const assert = require('node:assert/strict');

function countNeighbouringRooms(rooms) {
  const sorted = rooms.slice().sort((a, b) => a - b);
  let pairs = 0;
  for (let index = 1; index < sorted.length; index += 1) {
    if (sorted[index] - sorted[index - 1] === 1) {
      pairs += 1;
    }
  }
  return pairs;
}

assert.equal(countNeighbouringRooms([14, 12, 13, 20, 15]), 3);
assert.equal(countNeighbouringRooms([5, 9]), 0);
assert.equal(countNeighbouringRooms([]), 0);
assert.equal(countNeighbouringRooms([10, 11, 13, 14]), 2); // additional test: two separate pairs
console.log('Solution 04: all tests passed');
```

**Approach:** The room numbers are all different, so two rooms that differ by exactly 1 cannot have another occupied room between them in sorted order. They are therefore side by side, and counting the neighbour pairs with difference 1 counts every neighbouring-room pair exactly once.

**Dry run:** `rooms = [14, 12, 13, 20, 15]`, sorted copy `[12, 13, 14, 15, 20]`.

| index | sorted[index - 1] | sorted[index] | difference | pairs after |
|---|---|---|---|---|
| 1 | 12 | 13 | 1 | 1 |
| 2 | 13 | 14 | 1 | 2 |
| 3 | 14 | 15 | 1 | 3 |
| 4 | 15 | 20 | 5 | 3 |

**Time complexity:** O(n log n): sort plus an O(n) scan.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Empty and one-room inputs give 0. Rooms that are far apart never count. The problem promises distinct room numbers, so a difference of 0 never occurs.

**Additional test:** `countNeighbouringRooms([10, 11, 13, 14])` is `2` (also asserted above).

#### Improved approach: a Set

```js
const assert = require('node:assert/strict');

function countNeighbouringRoomsWithSet(rooms) {
  const occupied = new Set(rooms);
  let pairs = 0;
  for (const room of occupied) {
    if (occupied.has(room + 1)) {
      pairs += 1;
    }
  }
  return pairs;
}

assert.equal(countNeighbouringRoomsWithSet([14, 12, 13, 20, 15]), 3);
assert.equal(countNeighbouringRoomsWithSet([5, 9]), 0);
assert.equal(countNeighbouringRoomsWithSet([]), 0);
console.log('Solution 04 (Set): all tests passed');
```

**Trade-offs:** For each room the Set asks "is room + 1 occupied?", which is O(1) on average, so the total is O(n) time and O(n) space. The question is about exact differences, so a hash works well. If the problem asked for the **closest** rooms, which is a question about nearness, the Set could not answer it and sorting would be needed.

### Solution 05: How Many Items Fit the Budget

```js
const assert = require('node:assert/strict');

function countAffordable(prices, budget) {
  const sorted = prices.slice().sort((a, b) => a - b);
  let spent = 0;
  let count = 0;
  for (const price of sorted) {
    if (spent + price > budget) {
      break;
    }
    spent += price;
    count += 1;
  }
  return count;
}

assert.equal(countAffordable([4, 1, 3, 2], 6), 3);
assert.equal(countAffordable([5], 4), 0);
assert.equal(countAffordable([], 10), 0);
assert.equal(countAffordable([2, 2, 2], 6), 3); // additional test: spends exactly the budget
assert.equal(countAffordable([1, 1, 1], 0), 0);
console.log('Solution 05: all tests passed');
```

**Approach:** Any group of `k` items costs at least as much as the `k` cheapest items. So if some group of `k` items is affordable, the `k` cheapest are affordable too. Buying cheapest first therefore never loses a purchase. The loop stops at the first price that does not fit, because every later price is at least as large.

**Dry run:** `prices = [4, 1, 3, 2]`, `budget = 6`, sorted copy `[1, 2, 3, 4]`.

| Step | price | spent + price | fits? | spent after | count after |
|---|---|---|---|---|---|
| start | | | | 0 | 0 |
| 1 | 1 | 1 | yes | 1 | 1 |
| 2 | 2 | 3 | yes | 3 | 2 |
| 3 | 3 | 6 | yes | 6 | 3 |
| 4 | 4 | 10 | no, stop | 6 | 3 |

**Time complexity:** O(n log n): the sort dominates the O(n) loop.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** An empty list gives 0. A budget of 0 buys nothing because every price is positive. A total exactly equal to the budget is allowed, so the test uses `>` and not `>=`.

**Additional test:** `countAffordable([2, 2, 2], 6)` is `3` (also asserted above).

### Solution 06: Anagrams Side by Side

```js
const assert = require('node:assert/strict');

function letterKey(word) {
  return word.split('').sort().join('');
}

function anagramsSideBySide(words) {
  return words.slice().sort((a, b) => {
    const keyA = letterKey(a);
    const keyB = letterKey(b);
    if (keyA !== keyB) {
      return keyA.localeCompare(keyB);
    }
    return a.localeCompare(b);
  });
}

assert.deepEqual(anagramsSideBySide(['tac', 'dog', 'act', 'god', 'cat']), ['act', 'cat', 'tac', 'dog', 'god']);
assert.deepEqual(anagramsSideBySide(['b', 'a']), ['a', 'b']);
assert.deepEqual(anagramsSideBySide([]), []);
assert.deepEqual(anagramsSideBySide(['silent', 'listen', 'enlist', 'inlets']), ['enlist', 'inlets', 'listen', 'silent']); // additional test
const original = ['b', 'a'];
anagramsSideBySide(original);
assert.deepEqual(original, ['b', 'a']);
console.log('Solution 06: all tests passed');
```

**Approach:** Anagrams share one letter key, so ordering by the key puts them side by side. The comparator uses two rules: the keys first, and the words themselves only when the keys are equal. `slice()` sorts a copy.

**Dry run:** `words = ['tac', 'dog', 'act', 'god', 'cat']`.

| word | letter key | sort position (key, then word) |
|---|---|---|
| act | act | 1 |
| cat | act | 2 |
| tac | act | 3 |
| dog | dgo | 4 |
| god | dgo | 5 |

`'act'` is before `'dgo'`, and inside each key the words are alphabetical, so the result is `['act', 'cat', 'tac', 'dog', 'god']`.

**Time complexity:** O(n log n · L log L), where n is the number of words and L is the longest word: the sort makes about n log n comparisons, and each comparison builds two keys by sorting letters. Problem 40 shows how to build each key once.

**Space complexity:** O(n) auxiliary for the copy, plus O(L) for the keys of one comparison.

**Edge cases:** An empty list returns `[]`. Identical words have equal keys and equal words, so they stay together.

**Additional test:** `['silent', 'listen', 'enlist', 'inlets']` all share the key `'eilnst'`, so they come out alphabetical (also asserted above).

### Solution 07: Tally From Sorted Runs

```js
const assert = require('node:assert/strict');

function tallyFromRuns(items) {
  if (items.length === 0) {
    return [];
  }
  const sorted = items.slice().sort((a, b) => a - b);
  const tally = [];
  let runValue = sorted[0];
  let runLength = 1;
  for (let index = 1; index < sorted.length; index += 1) {
    if (sorted[index] === runValue) {
      runLength += 1;
    } else {
      tally.push([runValue, runLength]);
      runValue = sorted[index];
      runLength = 1;
    }
  }
  tally.push([runValue, runLength]); // the last run has no different neighbour after it
  return tally;
}

assert.deepEqual(tallyFromRuns([4, 2, 4, 4, 2, 9]), [[2, 2], [4, 3], [9, 1]]);
assert.deepEqual(tallyFromRuns([5]), [[5, 1]]);
assert.deepEqual(tallyFromRuns([]), []);
assert.deepEqual(tallyFromRuns([3, 3, 3]), [[3, 3]]); // additional test: one run only
console.log('Solution 07: all tests passed');
```

**Approach:** In a sorted copy every value forms one unbroken run, so one pass can measure each run. A run is saved when the next item differs. Nothing follows the final run, so it is saved after the loop.

**Dry run:** `items = [4, 2, 4, 4, 2, 9]`, sorted copy `[2, 2, 4, 4, 4, 9]`.

| index | sorted[index] | runValue after | runLength after | tally after |
|---|---|---|---|---|
| start | | 2 | 1 | [] |
| 1 | 2 | 2 | 2 | [] |
| 2 | 4 | 4 | 1 | [[2, 2]] |
| 3 | 4 | 4 | 2 | [[2, 2]] |
| 4 | 4 | 4 | 3 | [[2, 2]] |
| 5 | 9 | 9 | 1 | [[2, 2], [4, 3]] |
| after loop | | 9 | 1 | [[2, 2], [4, 3], [9, 1]] |

**Time complexity:** O(n log n), where n is the number of items: the sort dominates the O(n) pass.

**Space complexity:** O(n) auxiliary for the sorted copy, plus the output of at most n pairs.

**Edge cases:** The empty list is handled before reading `sorted[0]`. A list with one value gives one run.

**Additional test:** `tallyFromRuns([3, 3, 3])` is `[[3, 3]]` (also asserted above).

#### Improved approach: a Map

```js
const assert = require('node:assert/strict');

function tallyWithMap(items) {
  const counts = new Map();
  for (const item of items) {
    counts.set(item, (counts.get(item) || 0) + 1);
  }
  return [...counts].sort((a, b) => a[0] - b[0]);
}

assert.deepEqual(tallyWithMap([4, 2, 4, 4, 2, 9]), [[2, 2], [4, 3], [9, 1]]);
assert.deepEqual(tallyWithMap([5]), [[5, 1]]);
assert.deepEqual(tallyWithMap([]), []);
console.log('Solution 07 (Map): all tests passed');
```

**Trade-offs:** Counting in a Map costs O(n) on average, and only the `d` different values are sorted, so the total is O(n + d log d). It needs O(d) memory for the Map. When most values are different (d close to n) the two versions cost about the same, and the sorted-runs version needs no hash structure.

### Solution 08: Can She Attend Every Meeting

```js
const assert = require('node:assert/strict');

function toMinutes(clockText) {
  const parts = clockText.split(':');
  return Number(parts[0]) * 60 + Number(parts[1]);
}

function canAttendAll(meetings) {
  // map builds a NEW array, so sorting it leaves the caller's list alone
  const timed = meetings.map((meeting) => ({
    start: toMinutes(meeting.start),
    end: toMinutes(meeting.end),
  }));
  timed.sort((a, b) => a.start - b.start);
  for (let index = 1; index < timed.length; index += 1) {
    if (timed[index].start < timed[index - 1].end) {
      return false;
    }
  }
  return true;
}

assert.equal(toMinutes('9:30'), 570);
assert.equal(canAttendAll([{ start: '9:30', end: '10:30' }, { start: '10:30', end: '11:00' }]), true);
assert.equal(canAttendAll([{ start: '13:00', end: '14:00' }, { start: '9:00', end: '10:00' }, { start: '9:45', end: '9:50' }]), false);
assert.equal(canAttendAll([]), true);
assert.equal(canAttendAll([{ start: '9:00', end: '10:00' }, { start: '10:00', end: '11:00' }, { start: '10:30', end: '12:00' }]), false); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** Text times do not compare correctly (`'9:30'` is after `'10:15'` as text), so each time becomes minutes since midnight. After sorting by start, a meeting clashes with an earlier one only if it starts before the previous meeting ends (C.3 in the lesson). `<` lets touching meetings pass.

**Dry run:** second example, after conversion and sorting by start.

| index | previous meeting (minutes) | this meeting (minutes) | start < previous end? | result |
|---|---|---|---|---|
| 1 | 540 to 600 (9:00 to 10:00) | 585 to 590 (9:45 to 9:50) | 585 < 600 is true | return `false` |

The third meeting (780 to 840) is never reached.

**Time complexity:** O(n log n), where n is the number of meetings: O(n) to convert, O(n log n) to sort, O(n) to scan.

**Space complexity:** O(n) auxiliary for the converted copy.

**Edge cases:** No meetings, or one meeting, gives `true`. Touching meetings (end 10:30, start 10:30) are fine.

**Additional test:** The 10:30 meeting starts before the 10:00 to 11:00 meeting ends, so the answer is `false` (also asserted above).

### Solution 09: Second-Price Auction

```js
const assert = require('node:assert/strict');

function secondPriceAuction(bids) {
  if (bids.length === 0) {
    return null;
  }
  // sort is stable: equal amounts keep their arrival order, so the earlier bid stays first
  const sorted = bids.slice().sort((a, b) => b.amount - a.amount);
  const price = sorted.length > 1 ? sorted[1].amount : 0;
  return { winner: sorted[0].name, price };
}

assert.deepEqual(
  secondPriceAuction([{ name: 'Ana', amount: 50 }, { name: 'Ben', amount: 80 }, { name: 'Cy', amount: 65 }]),
  { winner: 'Ben', price: 65 }
);
assert.deepEqual(
  secondPriceAuction([{ name: 'Ana', amount: 70 }, { name: 'Ben', amount: 70 }]),
  { winner: 'Ana', price: 70 }
);
assert.deepEqual(secondPriceAuction([{ name: 'Dee', amount: 40 }]), { winner: 'Dee', price: 0 });
assert.equal(secondPriceAuction([]), null);
assert.deepEqual(
  secondPriceAuction([{ name: 'A', amount: 5 }, { name: 'B', amount: 9 }, { name: 'C', amount: 9 }]),
  { winner: 'B', price: 9 }
); // additional test: tie at the top, earlier bid wins
console.log('Solution 09: all tests passed');
```

**Approach:** Sort a copy with the highest amount first. The winner is the first bid and the price is the amount of the second one. Because `sort` is stable, bids with equal amounts stay in arrival order, so the earlier bid is first in a tie without any extra rule.

**Dry run:** `[{Ana 70}, {Ben 70}]`.

| Step | sorted copy | winner | price |
|---|---|---|---|
| comparator `70 - 70` | 0, a tie, so order is kept | | |
| after sort | [Ana 70, Ben 70] | | |
| `sorted[0].name` | | Ana | |
| `sorted.length > 1`, so `sorted[1].amount` | | Ana | 70 |

**Time complexity:** O(n log n), where n is the number of bids. A single scan keeping the best two bids would be O(n), and is the better choice when only the top two matter.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** No bids returns `null`. One bid has no second price, so it costs 0.

**Additional test:** A top tie between B and C: B wins at 9 (also asserted above).

### Solution 10: All the Closest Pairs

```js
const assert = require('node:assert/strict');

function allClosestPairs(readings) {
  const sorted = readings.slice().sort((a, b) => a - b);
  let bestGap = Infinity;
  let pairs = [];
  for (let index = 1; index < sorted.length; index += 1) {
    const gap = sorted[index] - sorted[index - 1];
    const pair = [sorted[index - 1], sorted[index]];
    if (gap < bestGap) {
      bestGap = gap;
      pairs = [pair]; // a strictly better gap makes the old list obsolete
    } else if (gap === bestGap) {
      pairs.push(pair);
    }
  }
  return pairs;
}

assert.deepEqual(allClosestPairs([8, 2, 5, 20]), [[2, 5], [5, 8]]);
assert.deepEqual(allClosestPairs([6, 1, 3]), [[1, 3]]);
assert.deepEqual(allClosestPairs([4]), []);
assert.deepEqual(allClosestPairs([]), []);
assert.deepEqual(allClosestPairs([1, 10, 11, 20, 22]), [[10, 11]]); // additional test: a later, smaller gap restarts the list
console.log('Solution 10: all tests passed');
```

**Approach:** Because all readings differ, a pair that is not side by side in sorted order has a larger gap than the neighbour pair inside it, so only neighbour pairs can tie for the smallest gap. The loop keeps the best gap so far: a smaller gap restarts the list, an equal gap adds to it.

**Dry run:** `readings = [8, 2, 5, 20]`, sorted copy `[2, 5, 8, 20]`.

| index | pair | gap | bestGap before | action | pairs after |
|---|---|---|---|---|---|
| 1 | [2, 5] | 3 | Infinity | smaller, restart | [[2, 5]] |
| 2 | [5, 8] | 3 | 3 | equal, add | [[2, 5], [5, 8]] |
| 3 | [8, 20] | 12 | 3 | bigger, ignore | [[2, 5], [5, 8]] |

**Time complexity:** O(n log n), where n is the number of readings: the sort dominates the O(n) scan.

**Space complexity:** O(n) auxiliary for the copy, plus the output (up to n - 1 pairs).

**Edge cases:** Fewer than two readings means the loop never runs, so `[]` comes back.

**Additional test:** `[1, 10, 11, 20, 22]` has gaps 9, 1, 9, 2. The gap 1 replaces the earlier list, giving `[[10, 11]]` (also asserted above).

### Solution 11: Free Hours Between Bookings

```js
const assert = require('node:assert/strict');

function freeHoursBetween(bookedHours) {
  const sorted = bookedHours.slice().sort((a, b) => a - b);
  const freeHours = [];
  for (let index = 1; index < sorted.length; index += 1) {
    // hours strictly between two neighbours; the loop is empty for equal or consecutive hours
    for (let hour = sorted[index - 1] + 1; hour < sorted[index]; hour += 1) {
      freeHours.push(hour);
    }
  }
  return freeHours;
}

assert.deepEqual(freeHoursBetween([14, 9, 10, 14, 12]), [11, 13]);
assert.deepEqual(freeHoursBetween([8, 12]), [9, 10, 11]);
assert.deepEqual(freeHoursBetween([9, 10, 11]), []);
assert.deepEqual(freeHoursBetween([]), []);
assert.deepEqual(freeHoursBetween([5]), []);
const wholeDay = freeHoursBetween([23, 0]); // additional test: 22 free hours
assert.equal(wholeDay.length, 22);
assert.equal(wholeDay[0], 1);
assert.equal(wholeDay[21], 22);
console.log('Solution 11: all tests passed');
```

**Approach:** After sorting, free hours can only hide between two neighbours whose difference is more than 1. For each neighbour pair, the hours `previous + 1` up to `current - 1` are free. Equal neighbours and consecutive neighbours give an empty inner loop. Nothing outside the earliest and latest booking is reported, because the loop only looks between neighbours.

**Dry run:** `bookedHours = [14, 9, 10, 14, 12]`, sorted copy `[9, 10, 12, 14, 14]`.

| index | previous | current | hours tried (previous + 1 up to current - 1) | freeHours after |
|---|---|---|---|---|
| 1 | 9 | 10 | none | [] |
| 2 | 10 | 12 | 11 | [11] |
| 3 | 12 | 14 | 13 | [11, 13] |
| 4 | 14 | 14 | none (15 < 14 is false) | [11, 13] |

**Time complexity:** O(n log n + k), where n is the number of bookings and k is the number of free hours reported (at most 22 here): the sort, the scan, and one push per free hour.

**Space complexity:** O(n) auxiliary for the sorted copy, plus the output.

**Edge cases:** An empty list or one booking returns `[]`. Repeated hours hide nothing.

**Additional test:** `[23, 0]` leaves hours 1 to 22 free, so 22 values (also asserted above).

### Solution 12: Zigzag Order

```js
const assert = require('node:assert/strict');

function zigzagOrder(numbers) {
  const result = numbers.slice().sort((a, b) => a - b);
  for (let index = 1; index + 1 < result.length; index += 2) {
    const spare = result[index];
    result[index] = result[index + 1];
    result[index + 1] = spare;
  }
  return result;
}

// Testing helper: true when the list goes up into odd positions and down into even positions.
function isZigzag(list) {
  for (let index = 1; index < list.length; index += 1) {
    if (index % 2 === 1 && list[index - 1] > list[index]) {
      return false;
    }
    if (index % 2 === 0 && list[index - 1] < list[index]) {
      return false;
    }
  }
  return true;
}

assert.deepEqual(zigzagOrder([4, 1, 3, 2]), [1, 3, 2, 4]);
assert.deepEqual(zigzagOrder([1, 2, 3, 4, 5]), [1, 3, 2, 5, 4]);
assert.deepEqual(zigzagOrder([7]), [7]);
assert.deepEqual(zigzagOrder([]), []);
const messy = [9, 2, 2, 7, 5, 1, 8];
const answer = zigzagOrder(messy); // additional test: checked by the rule, not by one fixed answer
assert.equal(isZigzag(answer), true);
assert.deepEqual(answer.slice().sort((a, b) => a - b), [1, 2, 2, 5, 7, 8, 9]); // same numbers
assert.deepEqual(messy, [9, 2, 2, 7, 5, 1, 8]); // input untouched
console.log('Solution 12: all tests passed');
```

**Approach:** In the sorted list `s0 <= s1 <= s2 <= ...`, swapping the pairs at positions (1, 2), (3, 4), ... puts a larger item at each odd position and a smaller one after it. A small item after a swap is still no bigger than everything that comes later, so every "down then up" step holds. The loop condition `index + 1 < result.length` stops before a swap would run off the end.

**Dry run:** `numbers = [4, 1, 3, 2]`, sorted copy `[1, 2, 3, 4]`.

| index | `index + 1 < length`? | swap | result after |
|---|---|---|---|
| start | | | [1, 2, 3, 4] |
| 1 | 2 < 4 yes | positions 1 and 2 | [1, 3, 2, 4] |
| 3 | 4 < 4 no, stop | | [1, 3, 2, 4] |

**Time complexity:** O(n log n), where n is the number of items: the sort dominates the O(n) swapping pass.

**Space complexity:** O(n) auxiliary for the copy, which is also the output.

**Edge cases:** Empty and one-item lists skip the loop. Repeated values are fine because the rule allows `<=` and `>=`.

**Additional test:** For `[9, 2, 2, 7, 5, 1, 8]` the checks use the zigzag rule, the same multiset of numbers, and the untouched input (also asserted above).

### Solution 13: Smallest Number Without a Leading Zero

```js
const assert = require('node:assert/strict');

function smallestNumber(digits) {
  const sorted = digits.slice().sort((a, b) => a - b);
  let firstNonZero = 0;
  while (firstNonZero < sorted.length && sorted[firstNonZero] === 0) {
    firstNonZero += 1;
  }
  if (firstNonZero === sorted.length) {
    return '0'; // every digit is zero
  }
  const leading = sorted[firstNonZero];
  const others = sorted.slice(0, firstNonZero).concat(sorted.slice(firstNonZero + 1));
  return String(leading) + others.join('');
}

assert.equal(smallestNumber([3, 0, 7, 0]), '3007');
assert.equal(smallestNumber([5, 2, 9]), '259');
assert.equal(smallestNumber([0, 0]), '0');
assert.equal(smallestNumber([0]), '0');
assert.equal(smallestNumber([9, 0, 0, 0]), '9000'); // additional test
assert.equal(smallestNumber([1, 0]), '10');
console.log('Solution 13: all tests passed');
```

**Approach:** Ascending digits give the smallest digit string, but leading zeros are not allowed. So the first place gets the smallest non-zero digit, and the remaining digits (the zeros, then the others) follow in ascending order, which is the best choice for every later place.

**Dry run:** `digits = [3, 0, 7, 0]`, sorted copy `[0, 0, 3, 7]`.

| Step | firstNonZero | sorted[firstNonZero] | note |
|---|---|---|---|
| start | 0 | 0 | zero, move on |
| after one move | 1 | 0 | zero, move on |
| after two moves | 2 | 3 | non-zero, stop |
| build | 2 | | `leading = 3`, `others = [0, 0].concat([7])` = `[0, 0, 7]` |

The answer is `'3'` followed by `'007'`, which is `'3007'`.

**Time complexity:** O(d log d), where d is the number of digits. Digits have only 10 possible values, so counting sort would make it O(d).

**Space complexity:** O(d) auxiliary for the copy and the pieces.

**Edge cases:** All zeros (or a single `0`) return `'0'`. One non-zero digit among zeros, like `[9, 0, 0, 0]`, gives `'9000'`.

**Additional test:** `[9, 0, 0, 0]` is `'9000'` and `[1, 0]` is `'10'` (both asserted above).

### Solution 14: Smallest Total Pair Gap

```js
const assert = require('node:assert/strict');

function smallestTotalPairGap(heights) {
  const sorted = heights.slice().sort((a, b) => a - b);
  let total = 0;
  for (let index = 0; index < sorted.length; index += 2) {
    total += sorted[index + 1] - sorted[index];
  }
  return total;
}

assert.equal(smallestTotalPairGap([9, 3, 6, 4]), 4);
assert.equal(smallestTotalPairGap([5, 5]), 0);
assert.equal(smallestTotalPairGap([]), 0);
assert.equal(smallestTotalPairGap([1, 10, 2, 11, 3, 12]), 9); // additional test
const original = [9, 3, 6, 4];
smallestTotalPairGap(original);
assert.deepEqual(original, [9, 3, 6, 4]);
console.log('Solution 14: all tests passed');
```

**Approach:** Pair each student with the next one in sorted order. Swapping partners in any other pairing never makes the total smaller: if `a <= b <= c <= d` and the pairs were (a, c) and (b, d) or (a, d) and (b, c), then (a, b) and (c, d) costs `(b - a) + (d - c)`, which is no more than `(c - a) + (d - b)` and no more than `(d - a) + (c - b)`. The loop jumps by 2, so each pair is counted once.

**Dry run:** `heights = [9, 3, 6, 4]`, sorted copy `[3, 4, 6, 9]`.

| index | pair | gap | total after |
|---|---|---|---|
| start | | | 0 |
| 0 | (3, 4) | 1 | 1 |
| 2 | (6, 9) | 3 | 4 |

**Time complexity:** O(n log n), where n is the number of students: the sort dominates the O(n) pairing loop.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** An empty list gives 0. The even length is promised, so `sorted[index + 1]` always exists.

**Additional test:** `[1, 10, 2, 11, 3, 12]` sorts to `1, 2, 3, 10, 11, 12`: gaps 1 + 7 + 1 = 9 (also asserted above).

### Solution 15: Snake Draft Teams

```js
const assert = require('node:assert/strict');

function snakeDraft(skills) {
  const strongestFirst = skills.slice().sort((a, b) => b - a);
  const teamA = [];
  const teamB = [];
  for (let pick = 0; pick < strongestFirst.length; pick += 1) {
    if (pick % 4 === 0 || pick % 4 === 3) {
      teamA.push(strongestFirst[pick]);
    } else {
      teamB.push(strongestFirst[pick]);
    }
  }
  return { teamA, teamB };
}

assert.deepEqual(snakeDraft([5, 9, 1, 7, 3, 8]), { teamA: [9, 5, 3], teamB: [8, 7, 1] });
assert.deepEqual(snakeDraft([4]), { teamA: [4], teamB: [] });
assert.deepEqual(snakeDraft([]), { teamA: [], teamB: [] });
assert.deepEqual(snakeDraft([1, 2, 3, 4, 5, 6, 7, 8]), { teamA: [8, 5, 4, 1], teamB: [7, 6, 3, 2] }); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** Sorting strongest first gives the order of picks. The snake pattern A, B, B, A repeats every four picks, so `pick % 4` is 0 or 3 for Team A and 1 or 2 for Team B. The reversing order balances the teams: the team that picks last in one round picks first in the next.

**Dry run:** `skills = [5, 9, 1, 7, 3, 8]`, strongest first `[9, 8, 7, 5, 3, 1]`.

| pick | skill | pick % 4 | team | teamA after | teamB after |
|---|---|---|---|---|---|
| 0 | 9 | 0 | A | [9] | [] |
| 1 | 8 | 1 | B | [9] | [8] |
| 2 | 7 | 2 | B | [9] | [8, 7] |
| 3 | 5 | 3 | A | [9, 5] | [8, 7] |
| 4 | 3 | 0 | A | [9, 5, 3] | [8, 7] |
| 5 | 1 | 1 | B | [9, 5, 3] | [8, 7, 1] |

**Time complexity:** O(n log n), where n is the number of players: the sort dominates the O(n) dealing loop.

**Space complexity:** O(n) auxiliary for the sorted copy and the two teams.

**Edge cases:** An empty list gives two empty teams. A single player goes to Team A.

**Additional test:** Eight players give totals 18 and 18: `[8, 5, 4, 1]` and `[7, 6, 3, 2]` (also asserted above).

### Solution 16: Nearest-Rank Percentile

```js
const assert = require('node:assert/strict');

function percentile(values, p) {
  const sorted = values.slice().sort((a, b) => a - b);
  // multiply first, divide last: p * n is a whole number, so the division is exact when it should be
  const rank = Math.ceil((p * sorted.length) / 100);
  return sorted[rank - 1];
}

assert.equal(percentile([15, 20, 35, 40, 50], 40), 20);
assert.equal(percentile([50, 15, 40, 20, 35], 30), 20);
assert.equal(percentile([7], 25), 7);
assert.equal(percentile([3, 1, 2], 1), 1); // additional test: a tiny p still gives rank 1
assert.equal(percentile([3, 1, 2], 100), 3);
assert.equal(percentile([10, 20, 30, 40], 50), 20);
console.log('Solution 16: all tests passed');
```

**Approach:** The sorted copy turns "p percent of the way up" into a position. `Math.ceil` rounds the rank up, so every `p` from 1 to 100 gives a rank from 1 to `n`. The rank counts from 1 and the array from 0, hence `rank - 1`.

**Dry run:** `values = [50, 15, 40, 20, 35]`, `p = 30`.

| Step | value |
|---|---|
| sorted copy | [15, 20, 35, 40, 50] |
| n | 5 |
| `p * n / 100` | 30 * 5 / 100 = 1.5 |
| `rank = Math.ceil(1.5)` | 2 |
| `sorted[rank - 1]` | `sorted[1]` = 20 |

**Time complexity:** O(n log n), where n is the number of values: the sort dominates the O(1) rank arithmetic. For one percentile of a huge array, quickselect would be O(n) on average, but sorting is the better choice when you read several percentiles from the same sorted copy.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** A single value is every percentile. `p = 100` gives rank `n`, the maximum. A small `p` such as 1 still rounds up to rank 1, never rank 0.

**Additional test:** `percentile([3, 1, 2], 1)` is `1` and `percentile([3, 1, 2], 100)` is `3` (also asserted above).

### Solution 17: Mixed Bag Order

```js
const assert = require('node:assert/strict');

function mixedBagOrder(items) {
  return items.slice().sort((a, b) => {
    const aIsNumber = typeof a === 'number';
    const bIsNumber = typeof b === 'number';
    if (aIsNumber && bIsNumber) {
      return a - b;
    }
    if (!aIsNumber && !bIsNumber) {
      return a.localeCompare(b);
    }
    return aIsNumber ? -1 : 1; // different kinds: the number goes first
  });
}

assert.deepEqual(mixedBagOrder(['pear', 10, 'apple', 2, 33]), [2, 10, 33, 'apple', 'pear']);
assert.deepEqual(mixedBagOrder(['b', 'a']), ['a', 'b']);
assert.deepEqual(mixedBagOrder([]), []);
assert.deepEqual(mixedBagOrder([9, 'z', 100, 'a']), [9, 100, 'a', 'z']); // additional test: 100 stays a number
const original = ['b', 1];
mixedBagOrder(original);
assert.deepEqual(original, ['b', 1]);
console.log('Solution 17: all tests passed');
```

**Approach:** The comparator first asks what kind each entry is. Two numbers are subtracted, two texts use `localeCompare`, and for one of each the number wins by returning a negative value (or a positive one when the text comes first in the pair). This gives a consistent order for every possible pair.

**Dry run (a few comparator calls):**

| a | b | case | returns | meaning |
|---|---|---|---|---|
| `'pear'` | `10` | text, number | `1` | `b` (the number) goes first |
| `10` | `'apple'` | number, text | `-1` | `a` (the number) goes first |
| `2` | `10` | two numbers | `-8` | 2 before 10 |
| `'apple'` | `'pear'` | two texts | negative | `'apple'` before `'pear'` |

Every pair is settled the same way, so the result is `[2, 10, 33, 'apple', 'pear']`.

**Time complexity:** O(n log n) comparisons, where n is the number of entries, and each comparison is O(L) for texts of length L.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** An empty list returns `[]`. Lists of only numbers or only texts use a single branch. The number 100 stays before `'a'` because the kinds are checked before the values.

**Additional test:** `[9, 'z', 100, 'a']` becomes `[9, 100, 'a', 'z']` (also asserted above).

### Solution 18: Order the File Sizes

```js
const assert = require('node:assert/strict');

const UNIT_SIZE = { KB: 1024, MB: 1024 * 1024, GB: 1024 * 1024 * 1024 };

function toBytes(sizeText) {
  const lastTwo = sizeText.slice(-2);
  if (UNIT_SIZE[lastTwo] !== undefined) {
    return Number(sizeText.slice(0, -2)) * UNIT_SIZE[lastTwo];
  }
  return Number(sizeText.slice(0, -1)); // plain bytes: the text ends in B alone
}

function orderFileSizes(sizes) {
  return sizes.slice().sort((a, b) => toBytes(a) - toBytes(b));
}

assert.equal(toBytes('1.5KB'), 1536);
assert.equal(toBytes('512B'), 512);
assert.deepEqual(orderFileSizes(['2MB', '900KB', '1.5KB', '1GB', '512B']), ['512B', '1.5KB', '900KB', '2MB', '1GB']);
assert.deepEqual(orderFileSizes(['1KB', '1024B']), ['1KB', '1024B']);
assert.deepEqual(orderFileSizes([]), []);
assert.deepEqual(orderFileSizes(['1024B', '1KB']), ['1024B', '1KB']); // additional test: equal sizes keep their order
console.log('Solution 18: all tests passed');
```

**Approach:** Text order is not size order, so every size is first converted to bytes. The last two characters tell the unit: `KB`, `MB` or `GB` are looked up in a table, and anything else is a plain `B` suffix. The comparator subtracts the byte counts, and equal byte counts return 0, so the stable sort keeps their original order.

**Dry run:** `['2MB', '900KB', '1.5KB', '1GB', '512B']`.

| text | last two characters | number part | multiplier | bytes |
|---|---|---|---|---|
| `2MB` | `MB` | 2 | 1048576 | 2097152 |
| `900KB` | `KB` | 900 | 1024 | 921600 |
| `1.5KB` | `KB` | 1.5 | 1024 | 1536 |
| `1GB` | `GB` | 1 | 1073741824 | 1073741824 |
| `512B` | `2B` (not a unit) | 512 | none | 512 |

Sorted by bytes: 512, 1536, 921600, 2097152, 1073741824.

**Time complexity:** O(n log n), where n is the number of texts: the sort makes about n log n comparisons and each one converts two short texts in O(1). Problem 40 shows how to convert each text only once when conversion is costly.

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** An empty list returns `[]`. Plain byte sizes like `512B` have no table entry, so they fall through to the second return.

**Additional test:** `['1024B', '1KB']` stays in that order because both are 1024 bytes (also asserted above).

### Solution 19: Custom Priority Order

```js
const assert = require('node:assert/strict');

const PRIORITY_RANK = new Map([['urgent', 0], ['high', 1], ['normal', 2], ['low', 3]]);

function rankOfLabel(label) {
  // a Map has no inherited keys, so a label such as 'constructor' is simply "not found"
  return PRIORITY_RANK.has(label) ? PRIORITY_RANK.get(label) : PRIORITY_RANK.size;
}

function orderTickets(tickets) {
  const ordered = tickets.slice().sort(
    (a, b) => rankOfLabel(a.priority) - rankOfLabel(b.priority) || a.id - b.id
  );
  return ordered.map((ticket) => ticket.id);
}

assert.deepEqual(
  orderTickets([
    { id: 4, priority: 'low' },
    { id: 2, priority: 'urgent' },
    { id: 7, priority: 'hgih' },
    { id: 1, priority: 'low' },
    { id: 5, priority: 'high' },
  ]),
  [2, 5, 1, 4, 7]
);
assert.deepEqual(orderTickets([{ id: 3, priority: 'normal' }]), [3]);
assert.deepEqual(orderTickets([]), []);
assert.deepEqual(
  orderTickets([{ id: 1, priority: 'constructor' }, { id: 2, priority: 'low' }]),
  [2, 1]
); // additional test: an odd label is simply unknown
console.log('Solution 19: all tests passed');
```

**Approach:** The labels are not in alphabetical order, so a `Map` turns each label into a rank number (`urgent` 0 up to `low` 3). A label that is not in the `Map` gets the next number, 4, which puts every typo after `low`. In the comparator, `||` runs the id rule only when the ranks are equal.

**Dry run:** the first example.

| id | priority | rank |
|---|---|---|
| 4 | low | 3 |
| 2 | urgent | 0 |
| 7 | hgih | 4 (unknown) |
| 1 | low | 3 |
| 5 | high | 1 |

Sorted by (rank, id): (0, 2), (1, 5), (3, 1), (3, 4), (4, 7). The ids are `[2, 5, 1, 4, 7]`.

**Time complexity:** O(n log n), where n is the number of tickets: the sort dominates, and each comparison does O(1) lookups.

**Space complexity:** O(n) auxiliary for the sorted copy and the id list.

**Edge cases:** An empty list returns `[]`. Several unknown labels share the last rank and are ordered by id.

**Additional test:** The label `'constructor'` is treated as unknown and goes last (also asserted above). A plain object used as the table would have found an inherited property instead.

### Solution 20: Top Scores Including Ties

```js
const assert = require('node:assert/strict');

function topScoresWithTies(scores, n) {
  const sorted = scores.slice().sort((a, b) => b - a);
  if (n >= sorted.length) {
    return sorted;
  }
  const cutoff = sorted[n - 1];
  const top = [];
  for (const score of sorted) {
    if (score < cutoff) {
      break; // sorted highest first, so every later score is lower still
    }
    top.push(score);
  }
  return top;
}

assert.deepEqual(topScoresWithTies([70, 90, 85, 85, 60, 85], 2), [90, 85, 85, 85]);
assert.deepEqual(topScoresWithTies([50, 40], 5), [50, 40]);
assert.deepEqual(topScoresWithTies([], 3), []);
assert.deepEqual(topScoresWithTies([5, 5, 5], 1), [5, 5, 5]); // additional test: everyone ties for first
assert.deepEqual(topScoresWithTies([9, 8, 7], 3), [9, 8, 7]);
console.log('Solution 20: all tests passed');
```

**Approach:** After sorting highest first, the score in n-th place is the cutoff. Everyone at or above the cutoff makes the list, and the loop stops at the first lower score. When `n` is at least the number of scores there is no cutoff to find, so everyone is on the list.

**Dry run:** `scores = [70, 90, 85, 85, 60, 85]`, `n = 2`, sorted `[90, 85, 85, 85, 70, 60]`, `cutoff = sorted[1] = 85`.

| score | score < cutoff? | top after |
|---|---|---|
| 90 | no | [90] |
| 85 | no | [90, 85] |
| 85 | no | [90, 85, 85] |
| 85 | no | [90, 85, 85, 85] |
| 70 | yes, stop | [90, 85, 85, 85] |

**Time complexity:** O(n log n), where n is the number of scores: the sort dominates the O(n) loop.

**Space complexity:** O(n) auxiliary for the sorted copy and the output.

**Edge cases:** An empty list returns `[]` (0 is below any `n >= 1`). `n` equal to the length returns everything through the first return.

**Additional test:** `[5, 5, 5]` with `n = 1` returns all three 5s, because they tie for first place (also asserted above).

### Solution 21: Who Climbed the Most

```js
const assert = require('node:assert/strict');

// Map from each score to its rank: the place where that score first appears, highest first.
function placeOfEachScore(scores) {
  const sortedHighFirst = scores.slice().sort((a, b) => b - a);
  const firstPlace = new Map();
  sortedHighFirst.forEach((score, index) => {
    if (!firstPlace.has(score)) {
      firstPlace.set(score, index + 1);
    }
  });
  return firstPlace;
}

function biggestClimber(students) {
  if (students.length === 0) {
    return null;
  }
  const firstRanks = placeOfEachScore(students.map((student) => student.first));
  const secondRanks = placeOfEachScore(students.map((student) => student.second));
  let bestName = null;
  let bestClimb = -Infinity;
  for (const student of students) {
    const climb = firstRanks.get(student.first) - secondRanks.get(student.second);
    if (climb > bestClimb) {
      bestClimb = climb;
      bestName = student.name;
    }
  }
  return bestName;
}

assert.equal(
  biggestClimber([
    { name: 'Ana', first: 60, second: 90 },
    { name: 'Ben', first: 80, second: 70 },
    { name: 'Cy', first: 70, second: 85 },
    { name: 'Dee', first: 90, second: 60 },
  ]),
  'Ana'
);
assert.equal(
  biggestClimber([
    { name: 'A', first: 80, second: 80 },
    { name: 'B', first: 80, second: 90 },
    { name: 'C', first: 70, second: 70 },
  ]),
  'B'
);
assert.equal(biggestClimber([]), null);
assert.equal(biggestClimber([{ name: 'Solo', first: 1, second: 1 }]), 'Solo'); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** The helper sorts a copy highest first and records the first place of each score, so tied scores share a rank. It runs once per test. The loop then compares ranks per student, and `climb > bestClimb` is strict, so the first listed student wins a tie.

**Dry run:** first example.

| student | rank in test one | rank in test two | climb | bestClimb after | bestName after |
|---|---|---|---|---|---|
| start | | | | -Infinity | null |
| Ana | 4 | 1 | 3 | 3 | Ana |
| Ben | 2 | 3 | -1 | 3 | Ana |
| Cy | 3 | 2 | 1 | 3 | Ana |
| Dee | 1 | 4 | -3 | 3 | Ana |

**Time complexity:** O(n log n), where n is the number of students: two sorts and two linear passes.

**Space complexity:** O(n) auxiliary for the sorted copies and the two Maps.

**Edge cases:** No students returns `null` before any ranking. In the second example A and B share rank 1 in test one, and in test two the ranks are B 1, A 2, C 3. The climbs are A -1, B 0 and C 0, so B and C tie and B, listed first, wins.

**Additional test:** A single student has climb 0 and is the answer (also asserted above).

### Solution 22: Medal Labels in Input Order

```js
const assert = require('node:assert/strict');

function medalLabels(times) {
  const positions = times.map((time, index) => index);
  // fastest first; an earlier position wins a tie
  positions.sort((a, b) => times[a] - times[b] || a - b);
  const labels = times.map(() => '');
  const medals = ['gold', 'silver', 'bronze'];
  for (let place = 0; place < medals.length && place < positions.length; place += 1) {
    labels[positions[place]] = medals[place];
  }
  return labels;
}

assert.deepEqual(medalLabels([12.5, 11.8, 13.0, 11.8, 12.0]), ['', 'gold', '', 'silver', 'bronze']);
assert.deepEqual(medalLabels([9]), ['gold']);
assert.deepEqual(medalLabels([]), []);
assert.deepEqual(medalLabels([5, 4]), ['silver', 'gold']); // additional test: fewer than three runners
const original = [3, 1, 2, 4];
assert.deepEqual(medalLabels(original), ['bronze', 'gold', 'silver', '']);
assert.deepEqual(original, [3, 1, 2, 4]);
console.log('Solution 22: all tests passed');
```

**Approach:** Sorting the times would lose who ran each one, so the positions are sorted instead, using the time stored at each position as the key (D.3 in the lesson). After the sort, `positions[0]` is the fastest runner's start position. Each medal is written into `labels` at that position, which keeps the output in start order.

**Dry run:** `times = [12.5, 11.8, 13.0, 11.8, 12.0]`.

| Step | value |
|---|---|
| `positions` before sorting | [0, 1, 2, 3, 4] |
| `positions` after sorting by (time, position) | [1, 3, 4, 0, 2] |
| place 0 | `labels[1] = 'gold'` |
| place 1 | `labels[3] = 'silver'` |
| place 2 | `labels[4] = 'bronze'` |
| `labels` | `['', 'gold', '', 'silver', 'bronze']` |

**Time complexity:** O(n log n), where n is the number of runners: the sort dominates; writing three medals is O(1).

**Space complexity:** O(n) auxiliary for `positions` and `labels`.

**Edge cases:** Fewer than three runners stop the loop early through `place < positions.length`. An empty list returns `[]`.

**Additional test:** `[5, 4]` gives `['silver', 'gold']`, and `[3, 1, 2, 4]` gives `['bronze', 'gold', 'silver', '']` (both asserted above).

### Solution 23: Group Words by Their Letters

```js
const assert = require('node:assert/strict');

function anagramGroups(words) {
  const groups = new Map();
  for (const word of words) {
    const key = word.toLowerCase().split('').sort().join('');
    if (!groups.has(key)) {
      groups.set(key, []);
    }
    groups.get(key).push(word);
  }
  const bigGroups = [...groups.values()].filter((group) => group.length >= 2);
  for (const group of bigGroups) {
    group.sort((a, b) => a.localeCompare(b));
  }
  bigGroups.sort((a, b) => b.length - a.length || a[0].localeCompare(b[0]));
  return bigGroups;
}

assert.deepEqual(
  anagramGroups(['Listen', 'cat', 'silent', 'Act', 'dog', 'enlist', 'tac']),
  [['Act', 'cat', 'tac'], ['enlist', 'Listen', 'silent']]
);
assert.deepEqual(anagramGroups(['ab', 'ba', 'abc', 'cba', 'bca']), [['abc', 'bca', 'cba'], ['ab', 'ba']]);
assert.deepEqual(anagramGroups(['a', 'b']), []);
assert.deepEqual(anagramGroups([]), []);
assert.deepEqual(anagramGroups(['Stop', 'pots', 'tops']), [['pots', 'Stop', 'tops']]); // additional test: capital S
console.log('Solution 23: all tests passed');
```

**Approach:** The key is the lower-cased word with its letters sorted, so `Listen` and `silent` meet in one `Map` list. Only then is the output shaped: lists with fewer than two words are dropped, each list is sorted A to Z, and the lists are sorted by size (biggest first) and by their first word. Each `Map` list is a new array, so sorting it never touches the input.

**Dry run:** first example, building the `Map`.

| word | key | list that receives the word | that list after |
|---|---|---|---|
| Listen | eilnst | eilnst (new) | [Listen] |
| cat | act | act (new) | [cat] |
| silent | eilnst | eilnst | [Listen, silent] |
| Act | act | act | [cat, Act] |
| dog | dgo | dgo (new) | [dog] |
| enlist | eilnst | eilnst | [Listen, silent, enlist] |
| tac | act | act | [cat, Act, tac] |

Dropping `dgo` leaves two groups. Sorted inside: `['enlist', 'Listen', 'silent']` and `['Act', 'cat', 'tac']`. Both have 3 words, and `'Act'` is before `'enlist'`.

**Time complexity:** O(n · L log L) for the keys, where n is the number of words and L the longest word, plus O(n log n · L) for the sorts (comparing two words costs up to O(L)).

**Space complexity:** O(n · L) for the Map and its lists.

**Edge cases:** No words, or all words different, give `[]`. `localeCompare` compares letter by letter and does not put every capital letter before every lower-case one, so `'Stop'` sits between `'pots'` and `'tops'`.

**Additional test:** `['Stop', 'pots', 'tops']` forms one group in the order `pots, Stop, tops` (also asserted above).

### Solution 24: Same Team, Different Order

```js
const assert = require('node:assert/strict');

function countDistinctTeams(teams) {
  const seenKeys = new Set();
  for (const team of teams) {
    // sort a COPY of the names so the caller's team stays as it was; '|' never appears in a name
    const key = team.slice().sort().join('|');
    seenKeys.add(key);
  }
  return seenKeys.size;
}

assert.equal(countDistinctTeams([['Ana', 'Ben'], ['Ben', 'Ana'], ['Cy', 'Dee']]), 2);
assert.equal(countDistinctTeams([['ab', 'c'], ['a', 'bc']]), 2);
assert.equal(countDistinctTeams([]), 0);
assert.equal(countDistinctTeams([['a,b', 'c'], ['a', 'b,c']]), 2); // additional test: commas inside names
const team = ['Zoe', 'Al'];
countDistinctTeams([team]);
assert.deepEqual(team, ['Zoe', 'Al']);
console.log('Solution 24: all tests passed');
```

**Approach:** Sorting each team's names gives one agreed spelling of "the same players". Joining them into text lets a `Set` compare teams by content (a `Set` compares arrays by identity, so it could not do this with arrays). The separator `|` cannot appear inside a name, so two different teams can never produce the same text. The default `sort` is enough here because names are text and only need a consistent order.

**Dry run:** first example.

| team | sorted copy | key | seenKeys size after |
|---|---|---|---|
| ['Ana', 'Ben'] | ['Ana', 'Ben'] | `Ana|Ben` | 1 |
| ['Ben', 'Ana'] | ['Ana', 'Ben'] | `Ana|Ben` | 1 (already there) |
| ['Cy', 'Dee'] | ['Cy', 'Dee'] | `Cy|Dee` | 2 |

**Time complexity:** O(n · m log m), where n is the number of teams and m the largest team: each team is sorted and joined once, and each `Set` operation is O(m) on average to hash the key.

**Space complexity:** O(n · m) for the keys in the `Set`.

**Edge cases:** No teams gives 0. Two empty teams share the key `''`, so they count as one team. With an empty-string separator, `['ab', 'c']` and `['a', 'bc']` would collide, which the second example checks.

**Additional test:** `[['a,b', 'c'], ['a', 'b,c']]` gives 2, because a comma separator would have merged them (also asserted above).

### Solution 25: Rooms Needed at Once

```js
const assert = require('node:assert/strict');

function roomsNeeded(meetings) {
  const starts = meetings.map((meeting) => meeting[0]).sort((a, b) => a - b);
  const ends = meetings.map((meeting) => meeting[1]).sort((a, b) => a - b);
  let rooms = 0;
  let endIndex = 0;
  for (const start of starts) {
    if (start < ends[endIndex]) {
      rooms += 1; // no meeting has finished yet, so a new room is needed
    } else {
      endIndex += 1; // the earliest unused end has passed: reuse that room
    }
  }
  return rooms;
}

assert.equal(roomsNeeded([[9, 11], [10, 12], [11, 13]]), 2);
assert.equal(roomsNeeded([[1, 2], [2, 3], [3, 4]]), 1);
assert.equal(roomsNeeded([]), 0);
assert.equal(roomsNeeded([[1, 10], [2, 9], [3, 8]]), 3);
assert.equal(roomsNeeded([[0, 30], [5, 10], [15, 20]]), 2); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** Which end belongs to which start does not matter. Walking the starts in order, `ends[endIndex]` is the earliest end that no later start has used yet. If the new start is before it, nothing has finished, so a room is added. Otherwise a room has been freed and is reused, and the end marker moves on. `<` lets a meeting start exactly when another ends. `map` makes new arrays, so the input keeps its order.

**Dry run:** `[[9, 11], [10, 12], [11, 13]]`: starts `[9, 10, 11]`, ends `[11, 12, 13]`.

| start | ends[endIndex] | start < end? | action | rooms after | endIndex after |
|---|---|---|---|---|---|
| start | | | | 0 | 0 |
| 9 | 11 | yes | add a room | 1 | 0 |
| 10 | 11 | yes | add a room | 2 | 0 |
| 11 | 11 | no | reuse, move on | 2 | 1 |

**Time complexity:** O(n log n), where n is the number of meetings: two sorts, then one O(n) walk.

**Space complexity:** O(n) auxiliary for the two sorted lists.

**Edge cases:** An empty list returns 0. Meetings that only touch (end 2, start 2) share a room. `endIndex` never runs past the end, because it can only move once per earlier start.

**Additional test:** `[[0, 30], [5, 10], [15, 20]]` needs 2 rooms: the 0 to 30 meeting is always running (also asserted above).

### Solution 26: Closest Two Times on the Clock

```js
const assert = require('node:assert/strict');

const MINUTES_PER_DAY = 1440;

function closestClockGap(minutes) {
  if (minutes.length < 2) {
    return null;
  }
  const sorted = minutes.slice().sort((a, b) => a - b);
  // start with the gap across midnight: last alarm of the day to first alarm of the next day
  let closest = sorted[0] + MINUTES_PER_DAY - sorted[sorted.length - 1];
  for (let index = 1; index < sorted.length; index += 1) {
    const gap = sorted[index] - sorted[index - 1];
    if (gap < closest) {
      closest = gap;
    }
  }
  return closest;
}

assert.equal(closestClockGap([1430, 10, 600]), 20);
assert.equal(closestClockGap([100, 400]), 300);
assert.equal(closestClockGap([5]), null);
assert.equal(closestClockGap([]), null);
assert.equal(closestClockGap([720, 720]), 0);
assert.equal(closestClockGap([0, 1439]), 1); // additional test: midnight sits between them
console.log('Solution 26: all tests passed');
```

**Approach:** On a straight line the closest pair is a pair of sorted neighbours. A clock is a circle, so the last time and the first time are neighbours too, with the day length added to the first. The code starts with that wrap-around gap and then lowers it with every ordinary neighbour gap.

**Dry run:** `minutes = [1430, 10, 600]`, sorted copy `[10, 600, 1430]`.

| step | gap | closest after |
|---|---|---|
| start: wrap gap `10 + 1440 - 1430` | 20 | 20 |
| index 1: `600 - 10` | 590 | 20 |
| index 2: `1430 - 600` | 830 | 20 |

**Time complexity:** O(n log n), where n is the number of alarms: the sort dominates the O(n) scan.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Fewer than two alarms return `null`. Two equal alarms are adjacent and give 0. With exactly two alarms the wrap gap is the long way round, and the answer is the smaller of the two paths.

**Additional test:** `[0, 1439]` has a plain gap of 1439 and a wrap gap of 1, so the answer is 1 (also asserted above).

### Solution 27: Where to Build the Shop

```js
const assert = require('node:assert/strict');

function bestShopSpot(houses) {
  const sorted = houses.slice().sort((a, b) => a - b);
  const spot = sorted[Math.floor((sorted.length - 1) / 2)]; // the lower middle position
  let totalDistance = 0;
  for (const house of sorted) {
    totalDistance += Math.abs(house - spot);
  }
  return { spot, totalDistance };
}

// Testing helper: try every house position as the spot and keep the smallest total.
function smallestTotalByTrying(houses) {
  let smallest = Infinity;
  for (const spot of houses) {
    let total = 0;
    for (const house of houses) {
      total += Math.abs(house - spot);
    }
    smallest = Math.min(smallest, total);
  }
  return smallest;
}

assert.deepEqual(bestShopSpot([2, 10, 4, 7, 1]), { spot: 4, totalDistance: 14 });
assert.deepEqual(bestShopSpot([3, 9]), { spot: 3, totalDistance: 6 });
assert.deepEqual(bestShopSpot([5]), { spot: 5, totalDistance: 0 });
const crowd = [8, 1, 1, 9, 30, 2, 6, 3]; // additional test: even count, one far house
assert.deepEqual(bestShopSpot(crowd), { spot: 3, totalDistance: smallestTotalByTrying(crowd) });
assert.equal(bestShopSpot(crowd).totalDistance, 46);
console.log('Solution 27: all tests passed');
```

**Approach:** Moving the shop one step right brings every house on its right closer and pushes every house on its left farther away. The total only stops improving when about as many houses are on each side, which is the middle of the sorted list. With an even count both middle positions give the same total, and the lower one is the smaller spot, so it is returned. A single huge position (30) changes nothing, because only the order matters.

**Dry run:** `houses = [2, 10, 4, 7, 1]`, sorted copy `[1, 2, 4, 7, 10]`, `n = 5`.

| Step | value |
|---|---|
| index of the spot | `Math.floor((5 - 1) / 2)` = 2 |
| spot | `sorted[2]` = 4 |
| distances | 3, 2, 0, 3, 6 |
| totalDistance | 14 |

**Time complexity:** O(n log n), where n is the number of houses: the sort dominates the O(n) sum. The brute-force check in the tests is O(n²).

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** One house gives distance 0. Two houses return the left one, because both give the same total and the smaller spot wins.

**Additional test:** For `[8, 1, 1, 9, 30, 2, 6, 3]` the sorted list is `1, 1, 2, 3, 6, 8, 9, 30`, the lower middle is 3, and the total 46 equals the brute-force answer (also asserted above).

### Solution 28: Minimum Seat Moves

```js
const assert = require('node:assert/strict');

function minimumSeatMoves(seats, students) {
  const sortedSeats = seats.slice().sort((a, b) => a - b);
  const sortedStudents = students.slice().sort((a, b) => a - b);
  let moves = 0;
  for (let index = 0; index < sortedSeats.length; index += 1) {
    moves += Math.abs(sortedSeats[index] - sortedStudents[index]);
  }
  return moves;
}

assert.equal(minimumSeatMoves([3, 1, 5], [2, 7, 4]), 4);
assert.equal(minimumSeatMoves([4, 1, 5, 9], [1, 3, 2, 6]), 7);
assert.equal(minimumSeatMoves([], []), 0);
assert.equal(minimumSeatMoves([2, 2, 6, 6], [1, 3, 5, 7]), 4); // additional test: students share no seat
const seats = [3, 1, 5];
minimumSeatMoves(seats, [2, 7, 4]);
assert.deepEqual(seats, [3, 1, 5]);
console.log('Solution 28: all tests passed');
```

**Approach:** If the paths of two students cross, swapping their seats never costs more and removes the crossing, so an optimal plan has no crossings. That means the leftmost student takes the leftmost seat, the second takes the second, and so on: sort both lists and pair them by position.

**Dry run:** `seats = [3, 1, 5]`, `students = [2, 7, 4]`, sorted seats `[1, 3, 5]`, sorted students `[2, 4, 7]`.

| index | seat | student | steps | moves after |
|---|---|---|---|---|
| start | | | | 0 |
| 0 | 1 | 2 | 1 | 1 |
| 1 | 3 | 4 | 1 | 2 |
| 2 | 5 | 7 | 2 | 4 |

**Time complexity:** O(n log n), where n is the number of students: two sorts and one O(n) pass.

**Space complexity:** O(n) auxiliary for the two sorted copies.

**Edge cases:** Empty lists give 0. Students standing on a seat cost 0. The two lists have the same length, so one index is enough.

**Additional test:** Seats `[2, 2, 6, 6]` and students `[1, 3, 5, 7]` cost 4 (also asserted above).

### Solution 29: Cheapest Pairing of Prices and Counts

```js
const assert = require('node:assert/strict');

function cheapestTotal(prices, amounts) {
  const pricesAscending = prices.slice().sort((a, b) => a - b);
  const amountsDescending = amounts.slice().sort((a, b) => b - a);
  let total = 0;
  for (let index = 0; index < pricesAscending.length; index += 1) {
    total += pricesAscending[index] * amountsDescending[index];
  }
  return total;
}

assert.equal(cheapestTotal([4, 1, 2], [3, 5, 1]), 15);
assert.equal(cheapestTotal([10], [3]), 30);
assert.equal(cheapestTotal([], []), 0);
assert.equal(cheapestTotal([2, 2], [3, 4]), 14); // additional test: equal prices, any pairing is the same
assert.equal(cheapestTotal([1, 100], [50, 1]), 150);
console.log('Solution 29: all tests passed');
```

**Approach:** Suppose a big amount is paired with a big price while a small amount has a small price. Swapping the two prices moves the big price onto the small amount, and the total does not go up. So in the cheapest plan the biggest amount meets the smallest price. That is the opposite of Problem 28: here one list is sorted ascending and the other descending.

**Dry run:** `prices = [4, 1, 2]`, `amounts = [3, 5, 1]`, prices ascending `[1, 2, 4]`, amounts descending `[5, 3, 1]`.

| index | price | amount | product | total after |
|---|---|---|---|---|
| start | | | | 0 |
| 0 | 1 | 5 | 5 | 5 |
| 1 | 2 | 3 | 6 | 11 |
| 2 | 4 | 1 | 4 | 15 |

**Time complexity:** O(n log n), where n is the number of ingredients: two sorts and one O(n) pass.

**Space complexity:** O(n) auxiliary for the two sorted copies.

**Edge cases:** Empty lists give 0. Equal prices make every pairing cost the same.

**Additional test:** `cheapestTotal([1, 100], [50, 1])` pairs 1 with 50 and 100 with 1, giving `50 + 100 = 150` (also asserted above).

### Solution 30: Can All the Dolls Nest

```js
const assert = require('node:assert/strict');

function canAllNest(dolls) {
  const sorted = dolls.slice().sort((a, b) => a[0] - b[0]);
  for (let index = 1; index < sorted.length; index += 1) {
    const inner = sorted[index - 1];
    const outer = sorted[index];
    if (outer[0] <= inner[0] || outer[1] <= inner[1]) {
      return false; // both width and height must be strictly bigger
    }
  }
  return true;
}

assert.equal(canAllNest([[4, 6], [1, 2], [3, 5], [2, 3]]), true);
assert.equal(canAllNest([[1, 5], [2, 3]]), false);
assert.equal(canAllNest([[2, 2], [2, 3]]), false);
assert.equal(canAllNest([]), true);
assert.equal(canAllNest([[5, 5]]), true);
assert.equal(canAllNest([[1, 1], [2, 2], [3, 2]]), false); // additional test: heights stop growing
console.log('Solution 30: all tests passed');
```

**Approach:** In any chain the widths must grow strictly from the innermost doll outwards, so the chain can only be the dolls sorted by width. After that sort, one check of each doll against the previous one decides everything: both numbers must be strictly bigger. Two dolls with equal widths fail the width test, whatever order the sort leaves them in.

**Dry run:** `dolls = [[4, 6], [1, 2], [3, 5], [2, 3]]`, sorted by width `[[1, 2], [2, 3], [3, 5], [4, 6]]`.

| index | inner | outer | outer width > inner width? | outer height > inner height? |
|---|---|---|---|---|
| 1 | [1, 2] | [2, 3] | 2 > 1 yes | 3 > 2 yes |
| 2 | [2, 3] | [3, 5] | 3 > 2 yes | 5 > 3 yes |
| 3 | [3, 5] | [4, 6] | 4 > 3 yes | 6 > 5 yes |

No check fails, so the function returns `true`.

**Time complexity:** O(n log n), where n is the number of dolls: the sort dominates the O(n) check.

**Space complexity:** O(n) auxiliary for the sorted copy (the pairs themselves are shared, not copied).

**Edge cases:** No dolls, or one doll, form a chain because there is nothing to compare. `[[1, 5], [2, 3]]` fails on the height at index 1, and `[[2, 2], [2, 3]]` fails on the width.

**Additional test:** `[[1, 1], [2, 2], [3, 2]]` fails because the last doll is not taller (also asserted above).

### Solution 31: Top k in Original Order

```js
const assert = require('node:assert/strict');

function topKInOriginalOrder(scores, k) {
  const positions = scores.map((score, index) => index);
  positions.sort((a, b) => scores[b] - scores[a] || a - b); // best first, earlier game wins a tie
  const chosen = positions.slice(0, k); // slice stops at the end if k is too big
  chosen.sort((a, b) => a - b); // back to the order the games were played
  return chosen.map((position) => scores[position]);
}

assert.deepEqual(topKInOriginalOrder([5, 9, 6, 9, 1], 3), [9, 6, 9]);
assert.deepEqual(topKInOriginalOrder([7, 9, 7], 2), [7, 9]);
assert.deepEqual(topKInOriginalOrder([3, 1, 2], 5), [3, 1, 2]);
assert.deepEqual(topKInOriginalOrder([], 2), []);
assert.deepEqual(topKInOriginalOrder([4, 8], 0), []); // additional test: k is zero
console.log('Solution 31: all tests passed');
```

**Approach:** The first sort ranks the games, so that the first `k` positions are the winners. That order is by score, not by time, so a second sort puts only the winners' positions in ascending order, and `map` reads the scores. Breaking ties with `a - b` decides which of several equal scores gets the last place.

**Dry run:** `scores = [5, 9, 6, 9, 1]`, `k = 3`.

| Step | positions |
|---|---|
| list of positions | `[0, 1, 2, 3, 4]` |
| sorted by score, ties by position | `[1, 3, 2, 0, 4]` (scores 9, 9, 6, 5, 1) |
| first 3 | `[1, 3, 2]` |
| sorted ascending | `[1, 2, 3]` |
| scores at those positions | `[9, 6, 9]` |

**Time complexity:** O(n log n), where n is the number of scores: the first sort dominates, the second sort is O(k log k).

**Space complexity:** O(n) auxiliary for the positions list.

**Edge cases:** `k = 0` gives `[]`. A `k` above the length keeps everything. An empty list gives `[]`.

**Additional test:** `topKInOriginalOrder([4, 8], 0)` returns `[]` (also asserted above). Quickselect or a heap can find the top `k` without sorting everything, but the full sort is the simplest correct start.

### Solution 32: Largest Triangle Perimeter

```js
const assert = require('node:assert/strict');

function largestTrianglePerimeter(sticks) {
  const sorted = sticks.slice().sort((a, b) => b - a);
  for (let index = 0; index + 2 < sorted.length; index += 1) {
    const longest = sorted[index];
    const second = sorted[index + 1];
    const third = sorted[index + 2];
    if (second + third > longest) {
      return longest + second + third;
    }
  }
  return 0;
}

assert.equal(largestTrianglePerimeter([2, 1, 2]), 5);
assert.equal(largestTrianglePerimeter([1, 2, 1, 10]), 0);
assert.equal(largestTrianglePerimeter([3, 2, 3, 4]), 10);
assert.equal(largestTrianglePerimeter([]), 0);
assert.equal(largestTrianglePerimeter([1, 2, 1, 10, 4, 3]), 9); // additional test: the first triple fails
assert.equal(largestTrianglePerimeter([1, 2, 3]), 0); // 1 + 2 is not strictly above 3
console.log('Solution 32: all tests passed');
```

**Approach:** Fix a stick as the longest. The best partners for it are the two sticks right after it in the descending list, because they are the longest ones that are not longer. If this pair fails the test, every other pair is even shorter and fails too, so only neighbours need checking. The first index that passes also has the biggest perimeter, since every later triple is made of shorter sticks.

**Dry run:** `[1, 2, 1, 10, 4, 3]`, sorted biggest first `[10, 4, 3, 2, 1, 1]`.

| index | longest | second + third | above longest? | result |
|---|---|---|---|---|
| 0 | 10 | 4 + 3 = 7 | no | go on |
| 1 | 4 | 3 + 2 = 5 | yes | return `4 + 3 + 2 = 9` |

**Time complexity:** O(n log n), where n is the number of sticks: the sort dominates the O(n) scan.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Fewer than three sticks never enter the loop and return `0`. A flat triple like `1, 2, 3` fails because the test is strict.

**Additional test:** `[1, 2, 1, 10, 4, 3]` returns `9` because the stick of length 10 can never be used (also asserted above).

### Solution 33: Maximum Product of Three

```js
const assert = require('node:assert/strict');

function maxProductOfThree(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  const last = sorted.length - 1;
  const threeBiggest = sorted[last] * sorted[last - 1] * sorted[last - 2];
  const twoSmallestAndBiggest = sorted[0] * sorted[1] * sorted[last];
  return Math.max(threeBiggest, twoSmallestAndBiggest);
}

assert.equal(maxProductOfThree([1, 2, 3, 4]), 24);
assert.equal(maxProductOfThree([-10, -10, 1, 3, 2]), 300);
assert.equal(maxProductOfThree([-5, -4, -3]), -60);
assert.equal(maxProductOfThree([-4, -3, 1, 2]), 24); // additional test: negatives win again
assert.equal(maxProductOfThree([7, 7, 7]), 343);
console.log('Solution 33: all tests passed');
```

**Approach:** The biggest product is either three large positives or two large negatives (which multiply to a positive) times the biggest positive. In the sorted list, the large positives are the last three and the large negatives are the first two. Comparing these two candidates is enough: a candidate with one negative factor, or three, is never the best when another option exists.

**Dry run:** `[-10, -10, 1, 3, 2]`, sorted `[-10, -10, 1, 2, 3]`, `last = 4`.

| Candidate | factors | product |
|---|---|---|
| `threeBiggest` | `sorted[4] * sorted[3] * sorted[2]` = 3, 2, 1 | 6 |
| `twoSmallestAndBiggest` | `sorted[0] * sorted[1] * sorted[4]` = -10, -10, 3 | 300 |
| `Math.max` | | 300 |

**Time complexity:** O(n log n), where n is the number of values: the sort dominates the O(1) products.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** With exactly three numbers both candidates use the same three values. Zeros are fine because the larger candidate is chosen.

**Additional test:** `[-4, -3, 1, 2]` gives `(-4) * (-3) * 2 = 24`, not `-3 * 1 * 2` (also asserted above).

#### Improved approach: one pass

```js
const assert = require('node:assert/strict');

function maxProductOfThreeOnePass(numbers) {
  let big1 = -Infinity; // biggest
  let big2 = -Infinity;
  let big3 = -Infinity; // third biggest
  let small1 = Infinity; // smallest
  let small2 = Infinity;
  for (const value of numbers) {
    if (value > big1) {
      big3 = big2;
      big2 = big1;
      big1 = value;
    } else if (value > big2) {
      big3 = big2;
      big2 = value;
    } else if (value > big3) {
      big3 = value;
    }
    if (value < small1) {
      small2 = small1;
      small1 = value;
    } else if (value < small2) {
      small2 = value;
    }
  }
  return Math.max(big1 * big2 * big3, small1 * small2 * big1);
}

assert.equal(maxProductOfThreeOnePass([1, 2, 3, 4]), 24);
assert.equal(maxProductOfThreeOnePass([-10, -10, 1, 3, 2]), 300);
assert.equal(maxProductOfThreeOnePass([-5, -4, -3]), -60);
assert.equal(maxProductOfThreeOnePass([7, 7, 7]), 343);
console.log('Solution 33 (one pass): all tests passed');
```

**Trade-offs:** The scan keeps the three biggest and two smallest values seen so far, so it is O(n) time and O(1) extra space and leaves the input alone without copying it. It has more lines and more places for a slip (the order of the shifts matters). Use the sorted version when n is small or clarity matters, and the scan when n is large.

### Solution 34: Groups With a Small Spread

```js
const assert = require('node:assert/strict');

function groupsWithSmallSpread(ages, maxSpread) {
  const sorted = ages.slice().sort((a, b) => a - b);
  const groups = [];
  for (const age of sorted) {
    const lastGroup = groups[groups.length - 1];
    if (lastGroup === undefined || age - lastGroup[0] > maxSpread) {
      groups.push([age]); // too far from the group's youngest: open a new group
    } else {
      lastGroup.push(age);
    }
  }
  return groups;
}

assert.deepEqual(groupsWithSmallSpread([8, 3, 1, 10, 4, 12], 3), [[1, 3, 4], [8, 10], [12]]);
assert.deepEqual(groupsWithSmallSpread([2, 2, 2], 0), [[2, 2, 2]]);
assert.deepEqual(groupsWithSmallSpread([], 5), []);
assert.deepEqual(groupsWithSmallSpread([1, 2, 3, 4, 5, 6], 2), [[1, 2, 3], [4, 5, 6]]); // additional test
assert.deepEqual(groupsWithSmallSpread([5, 1], 100), [[1, 5]]);
console.log('Solution 34: all tests passed');
```

**Approach:** The youngest person must belong to some lane, and the lane that starts with them can take everyone up to `youngest + maxSpread`. Taking all of those loses nothing, because anyone left over needs a later lane anyway. So walk the sorted ages: compare each with the **first** age of the last lane (its smallest), and open a new lane when the gap is too large.

**Dry run:** sorted `[1, 3, 4, 8, 10, 12]`, `maxSpread = 3`.

| age | first age of last lane | gap | action | groups after |
|---|---|---|---|---|
| 1 | none | | open a lane | `[[1]]` |
| 3 | 1 | 2 | add | `[[1, 3]]` |
| 4 | 1 | 3 | add | `[[1, 3, 4]]` |
| 8 | 1 | 7 | open a lane | `[[1, 3, 4], [8]]` |
| 10 | 8 | 2 | add | `[[1, 3, 4], [8, 10]]` |
| 12 | 8 | 4 | open a lane | `[[1, 3, 4], [8, 10], [12]]` |

**Time complexity:** O(n log n), where n is the number of ages: the sort dominates the O(n) pass.

**Space complexity:** O(n) auxiliary for the sorted copy (the lanes hold the same n ages).

**Edge cases:** An empty list gives `[]`. With `maxSpread = 0`, only equal ages share a lane.

**Additional test:** `[1, 2, 3, 4, 5, 6]` with spread 2 gives two lanes of three (also asserted above).

### Solution 35: Fairest Team of k

```js
const assert = require('node:assert/strict');

function fairestGap(skills, k) {
  if (k > skills.length) {
    return -1;
  }
  const sorted = skills.slice().sort((a, b) => a - b);
  let smallestGap = Infinity;
  for (let start = 0; start + k - 1 < sorted.length; start += 1) {
    const gap = sorted[start + k - 1] - sorted[start];
    smallestGap = Math.min(smallestGap, gap);
  }
  return smallestGap;
}

assert.equal(fairestGap([90, 4, 87, 100, 85, 2], 3), 5);
assert.equal(fairestGap([5, 5, 5], 2), 0);
assert.equal(fairestGap([1, 2], 3), -1);
assert.equal(fairestGap([], 1), -1);
assert.equal(fairestGap([10, 1, 7], 1), 0); // additional test: a team of one has no spread
assert.equal(fairestGap([1, 10, 20], 3), 19);
console.log('Solution 35: all tests passed');
```

**Approach:** Take any team of `k` players, with weakest `L` and strongest `H`. In the sorted list, the `k` players that start at `L` all lie between `L` and `H`, so that team is at least as fair. So the best team is always `k` neighbours. There are `n - k + 1` such teams, and each gap is read from two positions.

**Dry run:** sorted `[2, 4, 85, 87, 90, 100]`, `k = 3`.

| start | `sorted[start + 2] - sorted[start]` | gap | smallestGap after |
|---|---|---|---|
| start | | | Infinity |
| 0 | 85 - 2 | 83 | 83 |
| 1 | 87 - 4 | 83 | 83 |
| 2 | 90 - 85 | 5 | 5 |
| 3 | 100 - 87 | 13 | 5 |

**Time complexity:** O(n log n), where n is the number of players: the sort dominates the O(n) window check.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** `k = 1` gives 0. If `k` is more than the squad, no team exists and the early return gives `-1`. An empty squad also gives `-1` since `k >= 1`.

**Additional test:** `fairestGap([10, 1, 7], 1)` is 0 (also asserted above).

### Solution 36: Most Meetings in One Room

```js
const assert = require('node:assert/strict');

function mostMeetings(meetings) {
  const byEnd = meetings.slice().sort((a, b) => a[1] - b[1]);
  let held = 0;
  let lastEnd = -Infinity;
  for (const meeting of byEnd) {
    if (meeting[0] >= lastEnd) {
      held += 1;
      lastEnd = meeting[1];
    }
  }
  return held;
}

assert.equal(mostMeetings([[1, 3], [2, 4], [3, 5]]), 2);
assert.equal(mostMeetings([[1, 10], [2, 3], [4, 5]]), 2);
assert.equal(mostMeetings([]), 0);
assert.equal(mostMeetings([[0, 30], [5, 10], [15, 20]]), 2); // additional test
assert.equal(mostMeetings([[1, 2], [2, 3], [3, 4]]), 3); // meetings that only touch all fit
console.log('Solution 36: all tests passed');
```

**Approach:** Sorting by start time fails: the long meeting `[1, 10]` starts first and blocks the room. Sorting by end time works because the meeting that ends earliest leaves the most room free afterwards, so taking it can never be worse than taking a later-ending one (an exchange argument). Walk the meetings by end time, and take each one that starts at or after `lastEnd`. `>=` lets a meeting start the moment another ends.

**Dry run:** `[[1, 10], [2, 3], [4, 5]]`, sorted by end `[[2, 3], [4, 5], [1, 10]]`.

| meeting | start >= lastEnd? | action | held | lastEnd |
|---|---|---|---|---|
| start | | | 0 | -Infinity |
| `[2, 3]` | 2 >= -Infinity yes | take | 1 | 3 |
| `[4, 5]` | 4 >= 3 yes | take | 2 | 5 |
| `[1, 10]` | 1 >= 5 no | skip | 2 | 5 |

**Time complexity:** O(n log n), where n is the number of requests: the sort dominates the O(n) pass.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** No meetings give 0. Meetings with equal ends: whichever comes first is taken, and the other starts before that end, so the count is the same.

**Additional test:** `[[0, 30], [5, 10], [15, 20]]` gives 2: the all-day meeting is skipped (also asserted above).

### Solution 37: Cookies for Children

```js
const assert = require('node:assert/strict');

function contentChildren(greed, cookies) {
  const sortedGreed = greed.slice().sort((a, b) => a - b);
  const sortedCookies = cookies.slice().sort((a, b) => a - b);
  let child = 0; // the least greedy child who is still waiting
  for (const cookie of sortedCookies) {
    if (child < sortedGreed.length && cookie >= sortedGreed[child]) {
      child += 1;
    }
  }
  return child;
}

assert.equal(contentChildren([1, 2, 3], [1, 1]), 1);
assert.equal(contentChildren([10, 9, 8, 7], [5, 6, 7, 8]), 2);
assert.equal(contentChildren([5], []), 0);
assert.equal(contentChildren([1, 2], [1, 2, 3]), 2); // additional test: cookies to spare
assert.equal(contentChildren([], [3]), 0);
console.log('Solution 37: all tests passed');
```

**Approach:** Offer the cookies from smallest to biggest, each to the least greedy child still waiting. If the cookie is too small for that child, it is too small for everyone else waiting, so it is thrown away. If it fits, using the smallest cookie that works leaves the bigger ones for greedier children. `child` counts how many children are content, and also points at the next one to serve.

**Dry run:** `greed = [10, 9, 8, 7]`, `cookies = [5, 6, 7, 8]`. Sorted greed `[7, 8, 9, 10]`.

| cookie | `sortedGreed[child]` | fits? | child after |
|---|---|---|---|
| start | | | 0 |
| 5 | 7 | no | 0 |
| 6 | 7 | no | 0 |
| 7 | 7 | yes | 1 |
| 8 | 8 | yes | 2 |

**Time complexity:** O(g log g + c log c), where g is the number of children and c the number of cookies: two sorts and one O(c) pass.

**Space complexity:** O(g + c) auxiliary for the two sorted copies.

**Edge cases:** No cookies, or no children, gives 0. The `child < sortedGreed.length` check stops the pointer from running past the last child when cookies are plentiful.

**Additional test:** `contentChildren([1, 2], [1, 2, 3])` is 2: the spare cookie is left over (also asserted above).

### Solution 38: Fewest Bills to Pass Half

```js
const assert = require('node:assert/strict');

function fewestBillsForHalf(bills) {
  let total = 0;
  for (const bill of bills) {
    total += bill;
  }
  const sorted = bills.slice().sort((a, b) => b - a);
  let paid = 0;
  let count = 0;
  while (paid * 2 < total) {
    paid += sorted[count];
    count += 1;
  }
  return count;
}

assert.equal(fewestBillsForHalf([5, 1, 4, 2, 8]), 2);
assert.equal(fewestBillsForHalf([3, 3, 3, 3]), 2);
assert.equal(fewestBillsForHalf([]), 0);
assert.equal(fewestBillsForHalf([7]), 1);
assert.equal(fewestBillsForHalf([1, 1, 1, 1, 10]), 1); // additional test: one huge bill is enough
console.log('Solution 38: all tests passed');
```

**Approach:** To reach a target with as few items as possible, take the biggest ones first, because no other choice of the same size can add up to more. Sorting biggest first and adding until `paid * 2 >= total` gives the smallest count. Doubling `paid` avoids dividing the total by 2, so odd totals need no fractions. The loop cannot run past the end: once every bill is paid, `paid` equals `total`.

**Dry run:** `[5, 1, 4, 2, 8]`, total 20, sorted `[8, 5, 4, 2, 1]`.

| step | paid | count | `paid * 2 < 20`? |
|---|---|---|---|
| start | 0 | 0 | yes, so pay `sorted[0]` |
| after paying 8 | 8 | 1 | 16 < 20 yes |
| after paying 5 | 13 | 2 | 26 < 20 no, stop |

**Time complexity:** O(n log n), where n is the number of bills: the sort dominates the O(n) sum and loop.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** No bills: `0 < 0` is false, so the loop never runs and the answer is 0. Exactly half counts: `[3, 3, 3, 3]` stops at 6 of 12.

**Additional test:** `[1, 1, 1, 1, 10]` needs one bill, the 10, which is more than half of 14 (also asserted above). A max-heap could find the answer in O(n + k log n) for k bills, but sorting is simpler.

### Solution 39: Load the Truck

```js
const assert = require('node:assert/strict');

function bestLoadValue(items, capacity) {
  const byRatio = items.slice().sort((a, b) => b[0] / b[1] - a[0] / a[1]);
  let room = capacity;
  let total = 0;
  for (const item of byRatio) {
    const value = item[0];
    const weight = item[1];
    if (room === 0) {
      break;
    }
    if (weight <= room) {
      total += value;
      room -= weight;
    } else {
      total += (value * room) / weight; // take only the part that fits
      room = 0;
    }
  }
  return total;
}

assert.equal(bestLoadValue([[60, 10], [100, 20], [120, 30]], 50), 240);
assert.equal(bestLoadValue([[10, 5]], 3), 6);
assert.equal(bestLoadValue([], 10), 0);
assert.equal(bestLoadValue([[30, 10], [20, 10]], 15), 40); // additional test: a half of the second offer
assert.equal(bestLoadValue([[5, 5]], 0), 0);
console.log('Solution 39: all tests passed');
```

**Approach:** Every kilogram of space should carry as much value as possible, so the offers go in by value per kilogram, best first. Whole offers are taken while they fit. For the first offer that does not fit, the part that does fit (`value * room / weight`) is taken, and then the truck is full. No other choice of the same weight can carry more value, because swapping any kilogram for a worse one loses value. Multiplying before dividing keeps the examples exact.

**Dry run:** `[[60, 10], [100, 20], [120, 30]]`, capacity 50. Ratios: 6, 5 and 4, so the order is unchanged.

| offer | `weight <= room`? | action | total | room |
|---|---|---|---|---|
| start | | | 0 | 50 |
| `[60, 10]` | 10 <= 50 yes | take all | 60 | 40 |
| `[100, 20]` | 20 <= 40 yes | take all | 160 | 20 |
| `[120, 30]` | 30 <= 20 no | take `120 * 20 / 30` = 80 | 240 | 0 |

**Time complexity:** O(n log n), where n is the number of offers: the sort dominates the O(n) loop.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Capacity 0 returns 0. A truck bigger than all offers takes everything. Offers with the same ratio can come in either order without changing the total.

**Additional test:** `[[30, 10], [20, 10]]` with capacity 15 takes the first whole (30) and half of the second (10): 40 (also asserted above).

### Solution 40: Deal Cards in Runs

```js
const assert = require('node:assert/strict');

function canDealInRuns(cards, runLength) {
  if (cards.length % runLength !== 0) {
    return false;
  }
  const sorted = cards.slice().sort((a, b) => a - b);
  const remaining = new Map(); // how many copies of each number are not used yet
  for (const card of sorted) {
    remaining.set(card, (remaining.get(card) || 0) + 1);
  }
  for (const card of sorted) {
    if (remaining.get(card) === 0) {
      continue; // every copy of this number already sits in a run
    }
    for (let step = 0; step < runLength; step += 1) {
      const needed = card + step;
      const copiesLeft = remaining.get(needed) || 0;
      if (copiesLeft === 0) {
        return false;
      }
      remaining.set(needed, copiesLeft - 1);
    }
  }
  return true;
}

assert.equal(canDealInRuns([1, 2, 3, 6, 2, 3, 4, 7, 8], 3), true);
assert.equal(canDealInRuns([1, 2, 3, 4, 5], 4), false);
assert.equal(canDealInRuns([1, 3], 2), false);
assert.equal(canDealInRuns([], 3), true);
assert.equal(canDealInRuns([1, 1, 2, 2, 3, 3], 3), true); // additional test: two identical runs
assert.equal(canDealInRuns([1, 1, 2, 3], 2), false);
console.log('Solution 40: all tests passed');
```

**Approach:** The smallest unused card has nothing smaller to follow, so it must **start** a run. Sorting makes that card easy to find, and the `Map` tells whether the next numbers are still available. Each run uses one copy of `card`, `card + 1`, and so on, and a missing number means the deal is impossible. A card whose count is 0 was already used inside an earlier run, so the loop skips it.

**Dry run:** `[1, 2, 3, 6, 2, 3, 4, 7, 8]`, length 3. Sorted `[1, 2, 2, 3, 3, 4, 6, 7, 8]`.

| card | copies left | action | result |
|---|---|---|---|
| 1 | 1 | run 1, 2, 3 | 1 used up; 2 and 3 have one copy left |
| 2 | 1 | run 2, 3, 4 | 2, 3 and 4 used up |
| 2, 3, 3, 4 | 0 | skip | already in runs |
| 6 | 1 | run 6, 7, 8 | 6, 7 and 8 used up |
| 7, 8 | 0 | skip | the loop ends: `true` |

**Time complexity:** O(n log n), where n is the number of cards: the sort dominates. Building the `Map` and the runs is O(n) on average, because every card is used in exactly one run.

**Space complexity:** O(n) auxiliary for the sorted copy and the `Map`.

**Edge cases:** An empty hand has `0 % runLength === 0` and no runs to build, so it is `true`. `runLength = 1` is always `true`. A length that is not a multiple of `runLength` fails at once.

**Additional test:** `[1, 1, 2, 3]` with runs of 2 fails: the second 1 has no 2 left (also asserted above).

### Solution 41: Reorder the Log Lines

```js
const assert = require('node:assert/strict');

function reorderLogs(logs) {
  const letterLogs = [];
  const digitLogs = [];
  for (const line of logs) {
    const firstSpace = line.indexOf(' ');
    const content = line.slice(firstSpace + 1);
    if (content[0] >= '0' && content[0] <= '9') {
      digitLogs.push(line); // digit-logs are never sorted, so their order is kept
    } else {
      letterLogs.push({ line, id: line.slice(0, firstSpace), content });
    }
  }
  letterLogs.sort((a, b) => a.content.localeCompare(b.content) || a.id.localeCompare(b.id));
  return letterLogs.map((entry) => entry.line).concat(digitLogs);
}

assert.deepEqual(
  reorderLogs(['dig1 8 1 5', 'let1 art can', 'dig2 3 6', 'let2 own kit', 'let3 art zero']),
  ['let1 art can', 'let3 art zero', 'let2 own kit', 'dig1 8 1 5', 'dig2 3 6']
);
assert.deepEqual(reorderLogs(['b2 x y', 'a9 x y']), ['a9 x y', 'b2 x y']);
assert.deepEqual(reorderLogs([]), []);
assert.deepEqual(
  reorderLogs(['m1 zeta', 'k5 7 7', 'a2 zeta', 'x9 alpha beta']), // additional test
  ['x9 alpha beta', 'a2 zeta', 'm1 zeta', 'k5 7 7']
);
assert.deepEqual(reorderLogs(['d2 5', 'd1 9']), ['d2 5', 'd1 9']); // digit-logs keep their order
console.log('Solution 41: all tests passed');
```

**Approach:** Two kinds of lines need two treatments, so split them while reading. Digit-logs go straight into one list, which keeps their order for free. Letter-logs are stored as small objects with the pieces already cut out (`id`, `content`), so the comparator does not parse text again. The comparator uses `||`: the second rule (id) runs only when the first (content) returns `0`.

**Dry run:** the first example.

| line | id | content | kind | goes to |
|---|---|---|---|---|
| `dig1 8 1 5` | dig1 | `8 1 5` | digit | digitLogs |
| `let1 art can` | let1 | `art can` | letter | letterLogs |
| `dig2 3 6` | dig2 | `3 6` | digit | digitLogs |
| `let2 own kit` | let2 | `own kit` | letter | letterLogs |
| `let3 art zero` | let3 | `art zero` | letter | letterLogs |

Sorting `letterLogs` by content gives `let1` (`art can`), `let3` (`art zero`), `let2` (`own kit`). The result is these three lines followed by `dig1` and `dig2`.

**Time complexity:** O(n log n) comparisons for n lines. If a line has at most L characters, one comparison costs O(L), so the total is O(n L log n) for the sort plus O(n L) for the parsing.

**Space complexity:** O(n) auxiliary for the two lists and the objects (they point at the same strings).

**Edge cases:** An empty list gives `[]`. If every line is a digit-log, nothing is sorted. Equal contents fall back to the identifier.

**Additional test:** `['m1 zeta', 'k5 7 7', 'a2 zeta', 'x9 alpha beta']` gives `x9`, then the tied `zeta` lines `a2`, `m1`, then the digit-log (also asserted above).

### Solution 42: Closest Across Two Lists

```js
const assert = require('node:assert/strict');

function closestAcrossLists(pricesA, pricesB) {
  if (pricesA.length === 0 || pricesB.length === 0) {
    return null;
  }
  const sortedA = pricesA.slice().sort((a, b) => a - b);
  const sortedB = pricesB.slice().sort((a, b) => a - b);
  let indexA = 0;
  let indexB = 0;
  let smallest = Infinity;
  while (indexA < sortedA.length && indexB < sortedB.length) {
    smallest = Math.min(smallest, Math.abs(sortedA[indexA] - sortedB[indexB]));
    if (sortedA[indexA] < sortedB[indexB]) {
      indexA += 1; // this A value cannot get closer to any later B value
    } else {
      indexB += 1;
    }
  }
  return smallest;
}

// Testing helper: try every pair.
function closestByTryingAllPairs(listA, listB) {
  let smallest = Infinity;
  for (const a of listA) {
    for (const b of listB) {
      smallest = Math.min(smallest, Math.abs(a - b));
    }
  }
  return smallest;
}

assert.equal(closestAcrossLists([1, 9, 15, 3], [20, 8, 12]), 1);
assert.equal(closestAcrossLists([5], [5]), 0);
assert.equal(closestAcrossLists([], [4]), null);
assert.equal(closestAcrossLists([100, 1], [50, 60]), 40); // additional test
const listA = [14, 2, 99, -7, 31];
const listB = [40, -20, 5, 60];
assert.equal(closestAcrossLists(listA, listB), closestByTryingAllPairs(listA, listB));
assert.deepEqual(listA, [14, 2, 99, -7, 31]);
console.log('Solution 42: all tests passed');
```

**Approach:** Sort both lists, then walk them like the two piles of a merge. Look at the current pair. If the A value is smaller, then every later B value is even bigger, so this A value has already met its closest partner (the current B or an earlier one). Move A on. Otherwise move B on. Each step discards one value, so the walk needs at most `n + m` steps.

**Dry run:** `sortedA = [1, 3, 9, 15]`, `sortedB = [8, 12, 20]`.

| step | A value | B value | gap | smallest | moves |
|---|---|---|---|---|---|
| 1 | 1 | 8 | 7 | 7 | A smaller, `indexA` up |
| 2 | 3 | 8 | 5 | 5 | A smaller, `indexA` up |
| 3 | 9 | 8 | 1 | 1 | B smaller, `indexB` up |
| 4 | 9 | 12 | 3 | 1 | A smaller, `indexA` up |
| 5 | 15 | 12 | 3 | 1 | B smaller, `indexB` up |
| 6 | 15 | 20 | 5 | 1 | A smaller, `indexA` up: A is used up, stop |

**Time complexity:** O(n log n + m log m), where n and m are the two list lengths: two sorts and one O(n + m) walk. Trying every pair costs O(n * m).

**Space complexity:** O(n + m) auxiliary for the two sorted copies.

**Edge cases:** An empty list gives `null`. Equal values give 0. Repeated values are fine.

**Additional test:** `[100, 1]` and `[50, 60]` give 40, from 100 and 60 (also asserted above, together with a comparison against the try-every-pair helper).

### Solution 43: Rank Teams by Votes

```js
const assert = require('node:assert/strict');

function rankTeams(votes) {
  if (votes.length === 0) {
    return '';
  }
  const teamCount = votes[0].length;
  const tallies = new Map(); // team -> counts, where counts[p] = votes that put it in position p
  for (const team of votes[0]) {
    tallies.set(team, new Array(teamCount).fill(0));
  }
  for (const vote of votes) {
    for (let position = 0; position < vote.length; position += 1) {
      tallies.get(vote[position])[position] += 1;
    }
  }
  const teams = [...tallies.keys()];
  teams.sort((a, b) => {
    const countsA = tallies.get(a);
    const countsB = tallies.get(b);
    for (let position = 0; position < teamCount; position += 1) {
      if (countsA[position] !== countsB[position]) {
        return countsB[position] - countsA[position]; // more votes at this position comes first
      }
    }
    return a.localeCompare(b); // all positions tie: alphabetical
  });
  return teams.join('');
}

assert.equal(rankTeams(['MNO', 'NMO', 'NOM']), 'NMO');
assert.equal(rankTeams(['PQ', 'QP']), 'PQ');
assert.equal(rankTeams(['Z']), 'Z');
assert.equal(rankTeams([]), '');
assert.equal(rankTeams(['CAB', 'CBA', 'ABC']), 'CAB'); // additional test
console.log('Solution 43: all tests passed');
```

**Approach:** A team's whole history is its array of counts, so ranking teams means comparing two arrays position by position. The first position where the counts differ decides, and the bigger count wins. If every position ties, the letters decide. Reading every vote once builds all the arrays.

**Dry run:** `['MNO', 'NMO', 'NOM']`: the tallies.

| team | position 0 | position 1 | position 2 |
|---|---|---|---|
| M | 1 | 1 | 1 |
| N | 2 | 1 | 0 |
| O | 0 | 1 | 2 |

N against M: position 0 gives 2 against 1, so N first. M against O: position 0 gives 1 against 0, so M first. The order is `N`, `M`, `O`.

**Time complexity:** O(v * t + t * t * log t), where v is the number of votes and t the number of teams (at most 26): tallying reads every vote once, and each of the O(t log t) comparisons looks at up to t positions.

**Space complexity:** O(t * t) auxiliary for the counts of all teams.

**Edge cases:** No votes give `''`. One team gives that team. Teams that tie everywhere are ordered by letter, which also makes the result the same for any order of equal votes.

**Additional test:** For `['CAB', 'CBA', 'ABC']`, C has two first places, A has one and B has none, giving `CAB` (also asserted above).

### Solution 44: Comparator From Rules

```js
const assert = require('node:assert/strict');

function makeComparator(rules) {
  return function compare(a, b) {
    for (const rule of rules) {
      const left = a[rule.field];
      const right = b[rule.field];
      if (left === right) {
        continue; // this rule does not separate them: try the next one
      }
      const result = left < right ? -1 : 1;
      return rule.order === 'desc' ? -result : result;
    }
    return 0;
  };
}

const people = [{ name: 'Cy', age: 30 }, { name: 'Ann', age: 25 }, { name: 'Bo', age: 30 }];
const namesFor = (rules) => people.slice().sort(makeComparator(rules)).map((person) => person.name);

assert.deepEqual(namesFor([{ field: 'age', order: 'desc' }, { field: 'name', order: 'asc' }]), ['Bo', 'Cy', 'Ann']);
assert.deepEqual(namesFor([{ field: 'name', order: 'asc' }]), ['Ann', 'Bo', 'Cy']);
assert.deepEqual(namesFor([]), ['Cy', 'Ann', 'Bo']);
assert.deepEqual(namesFor([{ field: 'age', order: 'asc' }, { field: 'name', order: 'desc' }]), ['Ann', 'Cy', 'Bo']); // additional test
const byAgeDesc = makeComparator([{ field: 'age', order: 'desc' }]);
assert.equal(byAgeDesc({ age: 30 }, { age: 25 }), -1);
assert.equal(byAgeDesc({ age: 25 }, { age: 30 }), 1);
assert.equal(byAgeDesc({ age: 30 }, { age: 30 }), 0);
console.log('Solution 44: all tests passed');
```

**Approach:** The rules are data, and `makeComparator` turns them into a function. The returned function closes over `rules`, so it can use them later when `sort` calls it. For each rule it reads the two values. Equal values mean this rule has no opinion, so the next rule is tried. At the first difference it returns `-1` or `1`, flipped for `'desc'`. If every rule ties, it returns `0`, and a stable sort keeps the original order.

**Dry run:** rules `[age desc, name asc]`, comparing two pairs.

| call | rule | left | right | decision |
|---|---|---|---|---|
| Cy against Bo | age desc | 30 | 30 | equal, next rule |
| Cy against Bo | name asc | `Cy` | `Bo` | `Cy < Bo` is false, so 1: Bo first |
| Cy against Ann | age desc | 30 | 25 | `30 < 25` is false, so 1, flipped to -1: Cy first |

**Time complexity:** One comparison costs O(r), where r is the number of rules. Sorting n items costs O(r * n log n).

**Space complexity:** O(1) per comparison. The returned function keeps a reference to `rules`.

**Edge cases:** An empty rule list always returns 0. Text values compare by character codes with `<`, so `'Z'` comes before `'a'`.

**Additional test:** Ages ascending then names descending gives Ann, then Cy before Bo (also asserted above).

### Solution 45: Lazy Sorted Tracker

```js
const assert = require('node:assert/strict');

class LazySortedList {
  constructor() {
    this.items = [];
    this.isSorted = true; // an empty list is in order
    this.sortsDone = 0;
  }

  add(value) {
    this.items.push(value);
    this.isSorted = false; // the new value may be out of place
  }

  ensureSorted() {
    if (!this.isSorted) {
      this.items.sort((a, b) => a - b);
      this.isSorted = true;
      this.sortsDone += 1;
    }
  }

  kthSmallest(k) {
    if (k < 1 || k > this.items.length) {
      return null;
    }
    this.ensureSorted();
    return this.items[k - 1];
  }

  median() {
    if (this.items.length === 0) {
      return null;
    }
    this.ensureSorted();
    return this.items[Math.floor((this.items.length - 1) / 2)];
  }
}

const list = new LazySortedList();
list.add(5);
list.add(1);
list.add(3);
assert.equal(list.kthSmallest(2), 3);
assert.equal(list.sortsDone, 1);
assert.equal(list.median(), 3);
assert.equal(list.sortsDone, 1);
list.add(2);
assert.equal(list.kthSmallest(1), 1);
assert.equal(list.sortsDone, 2);
assert.equal(list.median(), 2); // additional test: an even count gives the lower middle
const empty = new LazySortedList();
assert.equal(empty.median(), null);
assert.equal(empty.sortsDone, 0);
assert.equal(list.kthSmallest(9), null);
assert.equal(list.kthSmallest(0), null);
assert.equal(list.sortsDone, 2); // invalid questions never sort
console.log('Solution 45: all tests passed');
```

**Approach:** Sorting is only needed when someone asks a question, and only if something changed. The flag `isSorted` records whether the order can be trusted. `add` clears it. `ensureSorted` sorts and sets it again, and counts the real sorts. Questions with invalid input return `null` before touching the flag.

**Dry run:** the calls of the first example.

| call | `items` | `isSorted` | `sortsDone` | returns |
|---|---|---|---|---|
| start | `[]` | true | 0 | |
| `add(5)`, `add(1)`, `add(3)` | `[5, 1, 3]` | false | 0 | |
| `kthSmallest(2)` | `[1, 3, 5]` | true | 1 | 3 |
| `median()` | `[1, 3, 5]` | true | 1 | 3 (index 1) |
| `add(2)` | `[1, 3, 5, 2]` | false | 1 | |
| `kthSmallest(1)` | `[1, 2, 3, 5]` | true | 2 | 1 |

**Time complexity:** `add` is O(1). A question right after adds is O(m log m) for m stored numbers, and a question with nothing added is O(1). A run of adds followed by one question therefore costs one sort, not one per add. Real engines may sort an almost ordered array faster.

**Space complexity:** O(m) for the stored numbers.

**Edge cases:** An empty list returns `null` without sorting. `k = 0` or `k` above the size returns `null` without sorting.

**Additional test:** After the sequence, the list holds `1, 2, 3, 5`, so `median()` is `2`, the lower middle (also asserted above). Keeping the list sorted at every `add` would make each add O(m), which is the better trade when questions are as frequent as additions.

### Solution 46: Comparator Contract Checker

```js
const assert = require('node:assert/strict');

function findComparatorFlaw(compare, samples) {
  for (const x of samples) {
    if (Math.sign(compare(x, x)) !== 0) {
      return 'reflexive';
    }
  }
  for (const x of samples) {
    for (const y of samples) {
      if (Math.sign(compare(x, y)) !== -Math.sign(compare(y, x))) {
        return 'antisymmetric';
      }
    }
  }
  for (const x of samples) {
    for (const y of samples) {
      for (const z of samples) {
        if (compare(x, y) <= 0 && compare(y, z) <= 0 && compare(x, z) > 0) {
          return 'transitive';
        }
      }
    }
  }
  return null;
}

const beats = { rock: 'scissors', scissors: 'paper', paper: 'rock' };
const rockPaperScissors = (a, b) => (a === b ? 0 : beats[a] === b ? -1 : 1);
const withTolerance = (a, b) => (Math.abs(a - b) <= 5 ? 0 : a - b); // "close enough counts as equal"

assert.equal(findComparatorFlaw((a, b) => a - b, [3, 1, 2]), null);
assert.equal(findComparatorFlaw((a, b) => (a < b ? -1 : 1), [2, 5]), 'reflexive');
assert.equal(findComparatorFlaw((a, b) => a > b, [1, 2]), 'antisymmetric');
assert.equal(findComparatorFlaw(rockPaperScissors, ['rock', 'paper', 'scissors']), 'transitive');
assert.equal(findComparatorFlaw((a, b) => a - b, []), null);
assert.equal(findComparatorFlaw(withTolerance, [1, 5, 9]), 'transitive'); // additional test
assert.equal(findComparatorFlaw((a, b) => a.length - b.length, ['aa', 'b', 'cc']), null);
console.log('Solution 46: all tests passed');
```

**Approach:** Each rule is a statement about all values, so the checker tries every combination of samples: one at a time, then pairs, then triples. The rules are tested in the stated order, so the answer is the first failing rule. `Math.sign` reduces every result to `-1`, `0` or `1` (it also turns `true` and `false` into `1` and `0`), and `!==` treats `0` and `-0` as equal. The tolerance comparator, which treats numbers within 5 of each other as equal, is a real-world flaw: 1 and 5 are "equal", 5 and 9 are "equal", yet 1 and 9 are not.

**Dry run:** rock-paper-scissors, samples `['rock', 'paper', 'scissors']`.

| rule | values checked | result |
|---|---|---|
| reflexive | each move against itself | 0, 0, 0: passes |
| antisymmetric | `compare(rock, paper)` = 1, `compare(paper, rock)` = -1 | opposite signs: passes, and so do the other pairs |
| transitive | x = rock, y = scissors, z = paper | `compare(rock, scissors)` = -1, `compare(scissors, paper)` = -1, but `compare(rock, paper)` = 1 |

The last row breaks the rule, so the function returns `'transitive'`.

**Time complexity:** O(n³) calls to `compare`, where n is the number of samples (at most 27,000 calls for 30 samples). The first two rules cost O(n) and O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No samples give `null`. A checker can only find flaws among its samples, so passing does not prove a comparator correct.

**Additional test:** The tolerance comparator on `[1, 5, 9]` fails transitivity, for the triple 9, 5, 1 (also asserted above).

### Solution 47: Pick the Sort for the Job

```js
const assert = require('node:assert/strict');

function pickSortingTool(values, task) {
  if (task === 'largest') {
    return 'scan';
  }
  if (task === 'kth') {
    return values.length > 1000 ? 'quickselect' : 'built-in sort';
  }
  if (values.length <= 20) {
    return 'insertion sort'; // tiny input: the simplest sort is fast enough
  }
  let smallest = values[0];
  let biggest = values[0];
  let allWhole = true;
  for (const value of values) {
    if (!Number.isInteger(value)) {
      allWhole = false;
    }
    if (value < smallest) {
      smallest = value;
    }
    if (value > biggest) {
      biggest = value;
    }
  }
  const range = biggest - smallest + 1;
  if (allWhole && range <= 2 * values.length) {
    return 'counting sort';
  }
  return 'built-in sort';
}

const ages = Array.from({ length: 500 }, (unused, index) => index % 100);
const prices = Array.from({ length: 500 }, (unused, index) => (index % 3 === 0 ? index + 0.5 : index));
const wide = Array.from({ length: 100 }, (unused, index) => index * 1000);

assert.equal(pickSortingTool([5, 3, 9], 'sorted'), 'insertion sort');
assert.equal(pickSortingTool(ages, 'sorted'), 'counting sort');
assert.equal(pickSortingTool(prices, 'sorted'), 'built-in sort');
assert.equal(pickSortingTool([], 'largest'), 'scan');
assert.equal(pickSortingTool(Array.from({ length: 2000 }, (unused, index) => index), 'kth'), 'quickselect');
assert.equal(pickSortingTool(ages, 'kth'), 'built-in sort');
assert.equal(pickSortingTool(wide, 'sorted'), 'built-in sort'); // additional test: whole numbers, huge range
assert.equal(pickSortingTool(Array.from({ length: 20 }, (unused, index) => index), 'sorted'), 'insertion sort');
assert.equal(pickSortingTool(Array.from({ length: 21 }, (unused, index) => index), 'sorted'), 'counting sort');
console.log('Solution 47: all tests passed');
```

**Approach:** The cheap decisions come first, and they need no facts about the data. Only the `'sorted'` task needs a scan, and one loop reads the three facts at once: the smallest value, the biggest value and whether every value is a whole number. Counting sort costs about `n + range`, so it wins only when the range is not much bigger than `n`, which is what the "twice the length" rule says. The rules are a simplified version of the table in the lesson.

**Dry run:** `ages` (500 whole numbers, 0 to 99), task `'sorted'`.

| step | fact | value |
|---|---|---|
| task is not `'largest'` or `'kth'` | | continue |
| length | 500 | above 20, so scan |
| scan | smallest, biggest, allWhole | 0, 99, true |
| range | `99 - 0 + 1` | 100 |
| rule | `100 <= 2 * 500` | true: `'counting sort'` |

**Time complexity:** O(1) for `'largest'` and `'kth'`, and O(n) for `'sorted'`, where n is the number of values: one scan, and no sorting at all.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty list with `'sorted'` has 20 values or fewer, so `values[0]` is never read. A single decimal among the whole numbers is enough to rule out counting sort.

**Additional test:** 100 whole numbers spread over 0 to 99000 have a range far above 200, so the answer is `'built-in sort'` (also asserted above).

### Solution 48: Keep the Newest Record per Id

```js
const assert = require('node:assert/strict');

function newestPerId(records) {
  const sorted = records.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const newest = [];
  for (let index = 0; index < sorted.length; index += 1) {
    const isLast = index === sorted.length - 1;
    if (isLast || sorted[index + 1][0] !== sorted[index][0]) {
      newest.push(sorted[index]); // the end of an id's block holds its newest record
    }
  }
  return newest;
}

assert.deepEqual(newestPerId([[2, 5, 'b1'], [1, 3, 'a1'], [2, 9, 'b2'], [1, 3, 'a2']]), [[1, 3, 'a2'], [2, 9, 'b2']]);
assert.deepEqual(newestPerId([[4, 1, 'x']]), [[4, 1, 'x']]);
assert.deepEqual(newestPerId([]), []);
assert.deepEqual(newestPerId([[1, 5, 'p'], [1, 2, 'q'], [1, 5, 'r']]), [[1, 5, 'r']]); // additional test
const input = [[2, 1, 'z'], [1, 1, 'y']];
newestPerId(input);
assert.deepEqual(input, [[2, 1, 'z'], [1, 1, 'y']]);
console.log('Solution 48: all tests passed');
```

**Approach:** Sort by id first and by time second, so each id forms a block with the oldest record at the front and the newest at the back. `sort` is stable, so records tied on both id and time stay in input order, which puts the later one at the back. The newest record of a block is the last one: the record before a change of id, or the very last record.

**Dry run:** the first example, sorted `[[1, 3, 'a1'], [1, 3, 'a2'], [2, 5, 'b1'], [2, 9, 'b2']]`.

| index | record | last, or next id differs? | newest after |
|---|---|---|---|
| 0 | `[1, 3, 'a1']` | no (next id is 1) | `[]` |
| 1 | `[1, 3, 'a2']` | yes (next id is 2) | `[[1, 3, 'a2']]` |
| 2 | `[2, 5, 'b1']` | no | same |
| 3 | `[2, 9, 'b2']` | yes (last) | `[[1, 3, 'a2'], [2, 9, 'b2']]` |

**Time complexity:** O(n log n), where n is the number of records: the sort dominates the O(n) walk.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** No records give `[]`. One record is the last one and is kept. Ties rely on `sort` being stable.

**Additional test:** For id 1 the records `'p'` and `'r'` tie at time 5, so the later one, `'r'`, wins (also asserted above).

#### Improved approach: a Map

```js
const assert = require('node:assert/strict');

function newestPerIdWithMap(records) {
  const best = new Map(); // id -> newest record seen so far
  for (const record of records) {
    const current = best.get(record[0]);
    if (current === undefined || record[1] >= current[1]) {
      best.set(record[0], record); // >= lets a later record win a tie
    }
  }
  return [...best.values()].sort((a, b) => a[0] - b[0]);
}

assert.deepEqual(newestPerIdWithMap([[2, 5, 'b1'], [1, 3, 'a1'], [2, 9, 'b2'], [1, 3, 'a2']]), [[1, 3, 'a2'], [2, 9, 'b2']]);
assert.deepEqual(newestPerIdWithMap([[1, 5, 'p'], [1, 2, 'q'], [1, 5, 'r']]), [[1, 5, 'r']]);
assert.deepEqual(newestPerIdWithMap([]), []);
console.log('Solution 48 (Map): all tests passed');
```

**Trade-offs:** The `Map` keeps one record per id while reading the list once, so the time is O(n + u log u), where u is the number of different ids, and only the ids are sorted. It uses O(u) extra memory. With a few ids and millions of records this is much faster. The sorting version needs no hash structure, and it is the better choice when you also want the records grouped for other questions.

### Solution 49: Flag the Outliers

```js
const assert = require('node:assert/strict');

function medianOfSorted(sorted) {
  const middle = Math.floor(sorted.length / 2);
  if (sorted.length % 2 === 1) {
    return sorted[middle];
  }
  return (sorted[middle - 1] + sorted[middle]) / 2;
}

function findOutliers(sales) {
  if (sales.length < 4) {
    return [];
  }
  const sorted = sales.slice().sort((a, b) => a - b);
  const half = Math.floor(sorted.length / 2);
  const q1 = medianOfSorted(sorted.slice(0, half));
  const q3 = medianOfSorted(sorted.slice(sorted.length - half)); // skips the middle value when n is odd
  const spread = q3 - q1;
  const lowFence = q1 - 1.5 * spread;
  const highFence = q3 + 1.5 * spread;
  return sales.filter((sale) => sale < lowFence || sale > highFence);
}

assert.deepEqual(findOutliers([10, 12, 11, 13, 12, 95, 11, 10, 13]), [95]);
assert.deepEqual(findOutliers([3, 3, 3, 3, 40, -30]), [40, -30]);
assert.deepEqual(findOutliers([1, 2, 3]), []);
assert.deepEqual(findOutliers([]), []);
assert.deepEqual(findOutliers([-100, 5, 6, 7, 8, 9, 10]), [-100]); // additional test: a low outlier
assert.deepEqual(findOutliers([1, 2, 3, 4]), []);
console.log('Solution 49: all tests passed');
```

**Approach:** Quartiles are positions in sorted order, so a sorted copy gives them directly: `q1` is the median of the lower half and `q3` the median of the upper half. Values far outside the middle half of the data, by more than 1.5 times the spread, are outliers. The final `filter` runs on the **original** array, so the outliers come out in the order they were recorded, and the sorted copy is used only to find the fences.

**Dry run:** `[10, 12, 11, 13, 12, 95, 11, 10, 13]`, `n = 9`, `half = 4`.

| step | value |
|---|---|
| sorted | `[10, 10, 11, 11, 12, 12, 13, 13, 95]` |
| lower half (first 4) | `[10, 10, 11, 11]`, so `q1 = (10 + 11) / 2 = 10.5` |
| upper half (last 4) | `[12, 13, 13, 95]`, so `q3 = (13 + 13) / 2 = 13` |
| spread | `13 - 10.5 = 2.5` |
| fences | low `10.5 - 3.75 = 6.75`, high `13 + 3.75 = 16.75` |
| outside the fences | only 95 |

**Time complexity:** O(n log n), where n is the number of sales: the sort dominates the O(n) slices and filter. A selection algorithm could find the quartiles in O(n).

**Space complexity:** O(n) auxiliary for the sorted copy and the two halves.

**Edge cases:** Fewer than 4 values give `[]`. If all values are equal, the spread is 0 and nothing is an outlier. With a spread of 0 and a few different values, anything off the common value is flagged (as in `[3, 3, 3, 3, 40, -30]`).

**Additional test:** `[-100, 5, 6, 7, 8, 9, 10]` has `q1 = 5`, `q3 = 9`, a low fence of `-1`, and flags `-100` (also asserted above).

### Solution 50: Unique Seat Numbers

```js
const assert = require('node:assert/strict');

function minimumRaises(tickets) {
  const sorted = tickets.slice().sort((a, b) => a - b);
  let lastUsed = -Infinity; // the highest number handed out so far
  let steps = 0;
  for (const ticket of sorted) {
    const newNumber = Math.max(ticket, lastUsed + 1); // never below its own value, always above the last
    steps += newNumber - ticket;
    lastUsed = newNumber;
  }
  return steps;
}

assert.equal(minimumRaises([3, 2, 1, 2, 1, 7]), 6);
assert.equal(minimumRaises([5, 5, 5]), 3);
assert.equal(minimumRaises([]), 0);
assert.equal(minimumRaises([0, 10, 5]), 0); // additional test: nothing clashes
assert.equal(minimumRaises(new Array(1000).fill(0)), 499500); // 0 + 1 + ... + 999
const original = [2, 2];
minimumRaises(original);
assert.deepEqual(original, [2, 2]);
console.log('Solution 50: all tests passed');
```

**Approach:** In sorted order the smallest ticket gets its own number, because nothing is below it. Each later ticket gets the smallest number that is not below its own value and is above everything handed out so far, which is `max(ticket, lastUsed + 1)`. A single marker `lastUsed` replaces any search through the earlier tickets. Giving a smaller ticket a bigger number than a larger ticket would only cost more steps, so this order is cheapest.

**Dry run:** `[3, 2, 1, 2, 1, 7]`, sorted `[1, 1, 2, 2, 3, 7]`.

| ticket | `lastUsed` before | `newNumber` | steps added | steps | `lastUsed` after |
|---|---|---|---|---|---|
| 1 | -Infinity | 1 | 0 | 0 | 1 |
| 1 | 1 | 2 | 1 | 1 | 2 |
| 2 | 2 | 3 | 1 | 2 | 3 |
| 2 | 3 | 4 | 2 | 4 | 4 |
| 3 | 4 | 5 | 2 | 6 | 5 |
| 7 | 5 | 7 | 0 | 6 | 7 |

**Time complexity:** O(n log n), where n is the number of tickets: the sort dominates the O(n) pass. Raising each clashing ticket one step at a time and checking a `Set` each time could take O(n²) steps.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** No tickets cost 0. When all numbers differ, every `newNumber` equals the ticket and the cost is 0. A thousand equal tickets cost `0 + 1 + ... + 999 = 499500`.

**Additional test:** `[0, 10, 5]` needs no raises (also asserted above). With values limited to a small range, a counting sort could replace the comparison sort.

