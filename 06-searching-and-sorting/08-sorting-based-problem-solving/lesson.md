# Sorting as a Problem-Solving Tool

> **Phase 6 · Topic 8 of 8 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Counting Sort and Other Non-Comparison Sorts](../07-counting-sort/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

The earlier topics of Phase 6 taught **how** a list gets sorted. This topic is about **why you would sort it**. Sorting is one of the most common first moves in problem solving: put the data in order once, and many questions that looked expensive turn into one short walk along neighbours.

Picture a teacher who must find the two students whose birthdays are closest together. Reading the class list in roll-call order, she would compare every student with every other student. If she first writes each birthday on a card and lines the cards up by date, the closest pair must be standing **next to each other**, and one walk along the line finds it.

Where this shows up:

- **Calendars and bookings.** "Can one person attend all of these meetings?" Sort by start time, and each meeting only has to be compared with the one before it.
- **Leaderboards and rankings.** A position in the sorted list is a rank, including shared places for equal scores.
- **Data cleaning.** Duplicate records, the same basket typed in a different order, words made of the same letters: sorting makes "the same thing" visible, as neighbours or as an identical sorted key.
- **Fair assignment and reports.** Pairing students with seats starts by sorting both sides. The median, percentiles and top-k lists are read straight from a sorted list.

In DSA (data structures and algorithms), "sort first" opens many solutions, and binary search, two pointers, interval problems and greedy algorithms all need ordered data. The habit this topic builds matters as much as any trick: **state the total cost**, the sort plus the work after it, and compare it with the hash-based and brute-force alternatives.

## B. Prerequisites

- Calling `sort` with a comparator, sorting a copy, and stability (equal items keep their order): [Sorting Basics with sort() and Comparators](../../03-javascript-for-dsa/03-sorting-basics/lesson.md).
- Why elementary sorts cost O(n²) and merge sort and quicksort cost O(n log n), and when counting sort beats them all: [Bubble, Selection and Insertion Sort](../04-elementary-sorts/lesson.md), [Merge Sort](../05-merge-sort/lesson.md), [Quicksort and Partitioning](../06-quicksort/lesson.md) and [Counting Sort and Other Non-Comparison Sorts](../07-counting-sort/lesson.md).
- Binary search on sorted data: [Binary Search](../02-binary-search/lesson.md).
- Big O, and comparing a brute-force idea with an improved one: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md) and [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md).
- `Map` and `Set` for grouping and for "have I seen this?": [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md).

## C. Explanation from zero

### C.1 Tidy once, then answer many questions

Imagine a shelf of 200 books in random order. Which two were published in the closest years? As the shelf stands, you would compare every book with every other book: about 20,000 pairs. Arrange the shelf by year once, and the closest pair must be **side by side**. One walk along the shelf, comparing each book with the next, takes 199 comparisons.

That is the idea of this topic: **pay for sorting once, then let the order do the work.** A sorted list makes five things visible:

| What sorting gives you | Questions it answers | Example in this lesson |
|---|---|---|
| Equal items become neighbours | duplicates, runs, groups | does a value repeat? |
| Close items become neighbours | closest pair, minimum difference, spread | the closest pair of readings |
| A position is a rank | kth largest, median, percentile, ranking | exam ranks |
| A good order to process things in | scheduling, conflict checks, pairing by size | meetings by start time |
| A canonical form (one agreed spelling) | "same contents in any order" | anagrams by sorted letters |

### C.2 Sort, then one pass

Almost every solution here has two steps:

```text
1. sort (a copy, unless the problem lets you change the input)
2. one pass that looks at neighbours, or a lookup by position, or a Map of keys
```

The cost is the sum of the two steps. In this lesson `n` is the number of items. Sorting costs O(n log n) time and the pass costs O(n), so the total is O(n log n). For 100,000 items, trying every pair costs about 5 billion steps, while sorting costs about 1.7 million. A sorted **copy** needs O(n) extra memory, plus the working memory of the sort itself (this course counts O(n) for that too).

Two cautions: **do not sort to answer a question a single scan answers** (the largest value costs O(n) by scanning, O(n log n) by sorting), and **state the sort in your complexity**. A solution that "loops once" after sorting is O(n log n), not O(n).

### C.3 Why checking neighbours is enough

A neighbour check feels like it might miss something, so here is the reason it does not.

- **Duplicates.** In a sorted list everything between two equal values is also equal to them, so two equal values are always **adjacent**.
- **Closest pair.** Suppose `a` and `c` are the closest pair and some `b` sits between them. Then `a` to `b` is no bigger than `a` to `c`, so a neighbour pair is at least as close. Some neighbour pair always achieves the minimum.
- **Meetings.** Sort by start time. If no clash was found so far, the previous meeting ends **latest** of all earlier ones, because every earlier meeting finished before the previous one started. A new meeting clashes with something earlier only if it starts before the previous meeting ends.

Before you trust a neighbour check, say a sentence like these aloud. If you cannot, the check may be wrong.

### C.4 A five-question recipe

```text
1. What is the question about: pairs, groups, positions, or an order to process things in?
2. Which order makes the answer visible: ascending, descending, by start time, by a key?
3. What exactly is the sort key (what do I compare)? Does it need computing from each item?
4. After sorting, which single pass, lookup or Map finishes the job, and which neighbours does it compare?
5. What is the total cost, and would a Set, a Map or a single scan be cheaper?
```

### C.5 Sorting versus hashing

A hash structure (`Set`, `Map`) answers "have I seen this exact value?" in about O(1) per item, so for plain duplicates a `Set` gives O(n) time against O(n log n) for sorting. Why ever sort? The two tools answer different questions:

| | Sort first | Hash (Set or Map) |
|---|---|---|
| Time | O(n log n) | O(n) on average |
| Extra memory | a copy, O(n) (or none beyond the engine's own scratch, if you may reorder the input) | O(n) for the structure |
| Gives an order | yes | no |
| Answers "same?" | yes | yes |
| Answers "near?" (closest, within k, ranges) | yes | no |
| Answers "how many are smaller?" (rank, kth) | yes | no |
| Needs | a rule for "which goes first" | a key that is equal for equal items |

Rule of thumb: for **sameness or counting**, try a hash first. For **order, nearness or rank**, or when the sorted result is wanted anyway, sort first. A strong solution says which it chose and why.

### C.6 Picking the sort for the constraints

You have four sorting families by now. Choose by what the input looks like:

| Situation | Choice | Why |
|---|---|---|
| General values, any size | built-in `sort` with a comparator | O(n log n), stable, well tuned |
| Whole numbers in a small range (ages, grades, digits) and a large n | counting sort | O(n + k) for a range of k values beats n log n |
| Only the smallest or largest | one scan | O(n), no sort needed |
| One kth value from a huge array, or top k with small k | quickselect (average O(n)) or a heap of size k | sorting everything is wasted work |
| Tiny or nearly sorted input | insertion sort | close to O(n) when every item is near its final place |
| Many questions about the same data | sort once, then binary search or neighbour scans | one up-front cost |
| Data that changes between questions | keep it sorted as items arrive, or choose another structure | re-sorting after every change costs O(n log n) each time |

The built-in sort is the right default, and it is allowed in this topic because here it is the tool. Real speed also depends on the engine.

## D. Syntax and rules

There is no new syntax. These are the five recipes you will use again and again.

### D.1 Sorted copy, ordering rules

```js
const ascending = items.slice().sort((a, b) => a - b);               // numbers, smallest first
const descending = items.slice().sort((a, b) => b - a);              // numbers, biggest first
const byStart = meetings.slice().sort((a, b) => a.start - b.start);  // objects by a number field
const ranked = players.slice().sort(
  (a, b) => b.score - a.score || a.name.localeCompare(b.name)        // first key, then tie-break
);
```

`slice()` copies, so the caller's array keeps its order. In `x || y`, the second rule runs only when the first returned `0`, a tie.

### D.2 Neighbour scan

```js
for (let index = 1; index < sorted.length; index += 1) {
  // compare sorted[index - 1] with sorted[index]
}
```

Starting at 1 gives every pass a previous item. An array of 0 or 1 items has no neighbours, so the body never runs, and the code after the loop must still give the right answer.

### D.3 Sort positions, not values

Sorting values loses where each value came from. To keep that, sort the **positions** and read values through them:

```js
const positions = scores.map((score, index) => index);   // [0, 1, 2, ...]
positions.sort((a, b) => scores[b] - scores[a] || a - b); // best score first, earlier position wins a tie
```

The comparator receives positions `a` and `b` and looks their scores up in the original array. The result lists positions, so `positions[0]` is where the best score sits.

### D.4 Compute each sort key once

If the key needs real work (parsing text, adding digits), do not compute it inside the comparator, which runs about `n log n` times and computes two keys per call. Compute each key once, sort the pairs, then take the items back out:

```js
const decorated = items.map((item) => ({ item, key: expensiveKey(item) })); // n calls
decorated.sort((a, b) => a.key - b.key);
const result = decorated.map((entry) => entry.item);
```

### D.5 A sorted key as a canonical form

Two collections with the same contents in a different order have **the same sorted version**. Use the sorted version as a `Map` key:

```js
const key = word.split('').sort().join('');            // letters sorted: 'silent' -> 'eilnst'
const teamKey = names.slice().sort().join('|');         // names sorted, joined with a separator
```

Two rules. The key must be a **string or number**, because a `Map` compares arrays by identity, not by contents. And when joining several items, use a separator that cannot appear inside an item, otherwise `['ab', 'c']` and `['a', 'bc']` would both give `'abc'`.

### D.6 Rules of the pattern, with reasons

1. **Say what `n` is, then give sort plus pass.** The sort sets the total.
2. **Sort a copy** unless the task allows changing the input. `sort` rearranges the array it is called on.
3. **Numbers need a comparator.** The default order compares text, so `[9, 10]` sorts as `[10, 9]`.
4. **A comparator returns a number, is consistent, and breaks ties on purpose.** Decide what equal items do before you code.
5. **If the answer is a position, sort positions** (or pairs of value and position), not bare values.
6. **Subtraction is safe only for finite numbers.** `Infinity - Infinity` is `NaN`, which `sort` treats as a tie.
7. **Compare with the alternatives first:** a scan, a `Set`, a `Map` or counting sort may cost less.

## E. Code examples

### Example 1: Closest pair of readings

**The problem in words.** A list of sensor readings is in no particular order. Return the two readings that are closest in value (the smaller one first), or `null` if there are fewer than two readings. If several pairs are equally close, return the one with the smaller values.

**The plan.**

```text
if fewer than 2 readings: return null
sorted = sorted copy, smallest first
for each neighbour pair (sorted[index - 1], sorted[index]):
    gap = difference
    if gap is smaller than the best gap so far: remember the pair
return the remembered pair
```

**The code and its verified output.**

```js
function closestPair(numbers) {
  if (numbers.length < 2) {
    return null;
  }
  const sorted = numbers.slice().sort((a, b) => a - b);
  let bestGap = Infinity;
  let bestPair = null;
  for (let index = 1; index < sorted.length; index += 1) {
    const gap = sorted[index] - sorted[index - 1];
    if (gap < bestGap) {
      bestGap = gap;
      bestPair = [sorted[index - 1], sorted[index]];
    }
  }
  return bestPair;
}

const readings = [8, 1, 15, 4, 12];
console.log(closestPair(readings));
console.log('input still:', readings.join(' '));
console.log(closestPair([5, 5, 9]));
console.log(closestPair([7]));
```

```output
[ 1, 4 ]
input still: 8 1 15 4 12
[ 5, 5 ]
null
```

**Line by line.**

1. `if (numbers.length < 2) { return null; }` a pair needs two readings.
2. `numbers.slice().sort((a, b) => a - b)` copies, then sorts smallest first. The third `console.log` proves `readings` kept its order.
3. `let bestGap = Infinity;` starts with a gap that every real gap beats.
4. The loop starts at index 1, so each pass has a previous reading. The gap `sorted[index] - sorted[index - 1]` is never negative.
5. `if (gap < bestGap)` uses `<`, not `<=`, so on a tie the earlier (smaller) pair stays.
6. **Cost.** O(n log n) for the sort plus O(n) for the scan is O(n log n) time. O(n) auxiliary space for the copy.

### Example 2: Can one person attend every meeting?

**The problem in words.** Each meeting has a `name`, a `start` and an `end`. A meeting that starts exactly when another ends does **not** clash. Return the names of the first two clashing meetings (in start-time order), or `null` if there is no clash.

**The plan.**

```text
ordered = copy of the meetings sorted by start time
for each meeting from the second one on:
    if it starts before the previous meeting ends: return the two names
return null
```

**The code and its verified output.**

```js
function firstClash(meetings) {
  const ordered = meetings.slice().sort((a, b) => a.start - b.start);
  for (let index = 1; index < ordered.length; index += 1) {
    if (ordered[index].start < ordered[index - 1].end) {
      return [ordered[index - 1].name, ordered[index].name];
    }
  }
  return null;
}

const day = [
  { name: 'Review', start: 13, end: 15 },
  { name: 'Standup', start: 9, end: 10 },
  { name: 'Planning', start: 10, end: 12 },
  { name: 'Demo', start: 14, end: 16 },
];
console.log(firstClash(day));
console.log(firstClash(day.filter((meeting) => meeting.name !== 'Demo')));
console.log(firstClash([]));
```

```output
[ 'Review', 'Demo' ]
null
null
```

**Line by line.**

1. `sort((a, b) => a.start - b.start)` orders the objects by their `start` field. The list `day` keeps its order.
2. `ordered[index].start < ordered[index - 1].end` is the clash test. `<` lets touching meetings (end 10, start 10) pass.
3. The first clash is returned at once, which is why "the previous meeting ends latest" holds: before the first clash, no two meetings overlap.
4. The second call removes `Demo` with `filter`. Standup and Planning touch at 10 without clashing, so the answer is `null`.
5. **Cost.** O(n log n) time (sort plus scan), O(n) auxiliary space for the copy.

### Example 3: Group words made of the same letters

**The problem in words.** Words are **anagrams** when they use the same letters the same number of times (`listen` and `silent`). Given lowercase words, return the groups of anagrams. Words stay in input order inside a group, and groups appear in the order their first word appeared.

**The plan.**

```text
groups = empty Map from key to a list of words
for each word:
    key = the word's letters sorted and joined
    if the Map has no list for key: store an empty list
    add the word to the list for key
return the lists
```

**The code and its verified output.**

```js
function groupAnagrams(words) {
  const groups = new Map();
  for (const word of words) {
    const key = word.split('').sort().join('');
    if (!groups.has(key)) {
      groups.set(key, []);
    }
    groups.get(key).push(word);
  }
  return [...groups.values()];
}

const groups = groupAnagrams(['listen', 'cat', 'silent', 'act', 'dog', 'enlist', 'tac']);
for (const group of groups) {
  console.log(group.join(' '));
}
```

```output
listen silent enlist
cat act tac
dog
```

**Line by line.**

1. `const groups = new Map();` maps a sorted-letters key to the list of words that have it.
2. `word.split('').sort().join('')` splits the word into letters, sorts them and glues them back. `listen`, `silent` and `enlist` all give `eilnst`.
3. `if (!groups.has(key)) { groups.set(key, []); }` creates the list the first time a key appears, and `groups.get(key).push(word)` adds the word.
4. `[...groups.values()]` makes a real array. A `Map` remembers insertion order, so groups come out in first-appearance order.
5. **Cost.** Sorting one word of length `L` costs O(L log L), and it happens once **per word**, inside the loop. For `n` words: O(n · L log L) time and O(n · L) space for the Map.

### Example 4: Ranks with ties, and sorting positions

**The problem in words.** Exam scores are listed in student order. Return each student's rank, in the same order. The highest score has rank 1, and equal scores share a rank, so the next rank is skipped (scores `90, 85, 70, 70` have ranks `1, 2, 3, 3`, and a student below them would be rank 5). Also return the **positions** of the students from best to worst, where an earlier position wins a tie.

**The plan.**

```text
ranks:     sort a copy highest first; remember the FIRST place of each score in a Map;
           look every original score up in the Map
positions: list the positions 0, 1, 2, ...; sort them by the score stored at each position
```

**The code and its verified output.**

```js
function competitionRanks(scores) {
  const sortedHighFirst = scores.slice().sort((a, b) => b - a);
  const firstPlace = new Map();
  sortedHighFirst.forEach((score, index) => {
    if (!firstPlace.has(score)) {
      firstPlace.set(score, index + 1);
    }
  });
  return scores.map((score) => firstPlace.get(score));
}

function positionsBestFirst(scores) {
  const positions = scores.map((score, index) => index);
  positions.sort((a, b) => scores[b] - scores[a] || a - b);
  return positions;
}

const exam = [70, 90, 70, 85];
console.log('ranks:', competitionRanks(exam).join(' '));
console.log('best first (positions):', positionsBestFirst(exam).join(' '));
console.log('no students:', competitionRanks([]));
```

```output
ranks: 3 1 3 2
best first (positions): 1 3 0 2
no students: []
```

**Line by line.**

1. `sortedHighFirst` is `[90, 85, 70, 70]`. The `forEach` records only the **first** index of each score, so both 70s get place 3.
2. `scores.map((score) => firstPlace.get(score))` reads each original score's rank, in the original order.
3. In `positionsBestFirst`, `scores.map((score, index) => index)` builds `[0, 1, 2, 3]`.
4. The comparator sorts positions by the score stored there, biggest first. `a - b` settles the tie between positions 0 and 2 (both 70) in favour of position 0.
5. **Cost.** Both functions are O(n log n) time (the sort) and O(n) space.

### Example 5: Three ways to find a duplicate, counted

**The problem in words.** Does a list contain a repeated value? We solve it by trying all pairs, by sorting, and with a `Set`. Each function also counts its steps, and we run them on 1,000 different numbers. That is the worst case, because no early exit is possible.

**The code and its verified output.**

```js
function duplicateByPairs(items) {
  let steps = 0;
  for (let first = 0; first < items.length; first += 1) {
    for (let second = first + 1; second < items.length; second += 1) {
      steps += 1;
      if (items[first] === items[second]) {
        return { found: true, steps };
      }
    }
  }
  return { found: false, steps };
}

function duplicateBySorting(items) {
  const sorted = items.slice().sort((a, b) => a - b);
  let steps = 0; // neighbour checks only: the sort itself is extra
  for (let index = 1; index < sorted.length; index += 1) {
    steps += 1;
    if (sorted[index] === sorted[index - 1]) {
      return { found: true, steps };
    }
  }
  return { found: false, steps };
}

function duplicateBySet(items) {
  const seen = new Set();
  let steps = 0; // one lookup per item
  for (const item of items) {
    steps += 1;
    if (seen.has(item)) {
      return { found: true, steps };
    }
    seen.add(item);
  }
  return { found: false, steps };
}

const distinct = [];
for (let value = 1000; value >= 1; value -= 1) {
  distinct.push(value * 3);
}
const n = distinct.length;
console.log('all pairs:', duplicateByPairs(distinct).steps, 'pair checks');
console.log('sorted scan:', duplicateBySorting(distinct).steps, 'neighbour checks, plus a sort of about', Math.round(n * Math.log2(n)), 'steps');
console.log('Set:', duplicateBySet(distinct).steps, 'lookups, plus a Set holding', n, 'values');
console.log(duplicateBySorting([4, 9, 4]).found, duplicateBySet([4, 9, 4]).found);
```

```output
all pairs: 499500 pair checks
sorted scan: 999 neighbour checks, plus a sort of about 9966 steps
Set: 1000 lookups, plus a Set holding 1000 values
true true
```

**Line by line.**

1. `duplicateByPairs` has a loop inside a loop. The inner index starts at `first + 1`, so each pair is checked once: `1000 * 999 / 2 = 499,500`.
2. `duplicateBySorting` sorts a copy, then makes at most `n - 1 = 999` neighbour checks. `n * Math.log2(n)` estimates the sort itself at about 9,966 steps.
3. `duplicateBySet` makes one lookup per item and stores every item, so its extra memory is O(n).
4. The last line shows that the sorting and `Set` versions agree when a repeat exists.

**Reading the result.** Sorting costs about 11,000 steps in total against 499,500 for all pairs. The `Set` has the lowest time and keeps no order. Which one is better depends on whether you need the order, and how much memory you have.

## F. Manual dry runs

### Dry run 1: Closest pair

Input `closestPair([8, 1, 15, 4, 12])`. After sorting the copy: `[1, 4, 8, 12, 15]`.

| index | sorted[index - 1] | sorted[index] | gap | bestGap before | action | bestPair after |
|---|---|---|---|---|---|---|
| 1 | 1 | 4 | 3 | Infinity | 3 < Infinity, remember | [1, 4] |
| 2 | 4 | 8 | 4 | 3 | 4 < 3 is false | [1, 4] |
| 3 | 8 | 12 | 4 | 3 | 4 < 3 is false | [1, 4] |
| 4 | 12 | 15 | 3 | 3 | 3 < 3 is false, the earlier pair stays | [1, 4] |

The function returns `[1, 4]`. Four neighbour checks for five numbers.

### Dry run 2: Meetings

Input `firstClash(day)`. Sorted by start: Standup 9-10, Planning 10-12, Review 13-15, Demo 14-16.

| index | previous meeting | this meeting | start < previous end? | result |
|---|---|---|---|---|
| 1 | Standup (ends 10) | Planning (starts 10) | 10 < 10 is false | no clash, they touch |
| 2 | Planning (ends 12) | Review (starts 13) | 13 < 12 is false | no clash |
| 3 | Review (ends 15) | Demo (starts 14) | 14 < 15 is true | return `['Review', 'Demo']` |

### Dry run 3: Ranks with ties

Input `competitionRanks([70, 90, 70, 85])`. Sorted high first: `[90, 85, 70, 70]`.

| index in sorted | score | already in Map? | Map after the step |
|---|---|---|---|
| 0 | 90 | no | 90 -> 1 |
| 1 | 85 | no | 90 -> 1, 85 -> 2 |
| 2 | 70 | no | 90 -> 1, 85 -> 2, 70 -> 3 |
| 3 | 70 | yes, keep the first place | unchanged |

Looking up the original scores `[70, 90, 70, 85]` gives `[3, 1, 3, 2]`.

## G. Common mistakes

### Mistake 1: Sorting numbers without a comparator

**What you will see.** The "largest" or "kth largest" value is wrong.

```js
const sizes = [40, 100, 9];
const wrongOrder = sizes.slice().sort();
console.log(wrongOrder.join(' '));
console.log('"largest":', wrongOrder[wrongOrder.length - 1]);
```

```output
100 40 9
"largest": 9
```

**Why it happens.** The default order compares values as text, and `'9'` comes after `'40'` and `'100'` letter by letter.

**How to fix it.** Always pass `(a, b) => a - b` (or `b - a`) when the items are numbers.

### Mistake 2: Sorting the caller's array

**What you will see.** The list outside the function changes order after you only asked for a median.

```js
function medianBad(numbers) {
  numbers.sort((a, b) => a - b); // rearranges the caller's array
  return numbers[Math.floor(numbers.length / 2)];
}

const original = [9, 1, 5];
console.log(medianBad(original));
console.log('caller sees:', original.join(' '));
```

```output
5
caller sees: 1 5 9
```

**Why it happens.** `sort` rearranges the array it is called on instead of returning a new one.

**How to fix it.** Call `numbers.slice().sort(...)` and say that the copy costs O(n) space.

### Mistake 3: Sorting away the original positions

**What you will see.** A function that should report positions reports positions in the sorted list.

```js
function positionOfLargestBad(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  return sorted.indexOf(sorted[sorted.length - 1]); // a position in the SORTED copy
}

console.log(positionOfLargestBad([8, 3, 6]));
```

```output
2
```

**Why it happens.** Sorting rewrites positions. In `[8, 3, 6]` the largest value is at position 0, but after the sort it always sits at the last index (here 2).

**How to fix it.** Sort **positions** (D.3), or sort pairs of `[value, position]`. For this particular question a single scan is cheaper still.

### Mistake 4: Checking neighbours before sorting

**What you will see.** A clash is reported for meetings that do not clash, because the list is not in time order.

```js
function hasClashUnsorted(meetings) {
  for (let index = 1; index < meetings.length; index += 1) {
    if (meetings[index].start < meetings[index - 1].end) {
      return true;
    }
  }
  return false;
}

// 13-14 and 9-10 are far apart, but the afternoon meeting happens to be listed first.
const meetings = [{ start: 13, end: 14 }, { start: 9, end: 10 }];
console.log(hasClashUnsorted(meetings));
```

```output
true
```

**Why it happens.** "Compare with the previous meeting" is justified only when the list is sorted by start time (C.3). Here the second meeting starts at 9, "before the previous one ends at 14", although the meetings are hours apart.

**How to fix it.** Sort a copy by start time first, then run the same loop. The sorted list `[9-10, 13-14]` gives `false`.

### Mistake 5: Giving tied scores different ranks

**What you will see.** Two students with the same score get ranks 2 and 3.

```js
function ranksByPlace(scores) {
  const positions = scores.map((score, index) => index);
  positions.sort((a, b) => scores[b] - scores[a]);
  const ranks = scores.slice(); // same length; every slot is overwritten below
  positions.forEach((position, place) => {
    ranks[position] = place + 1;
  });
  return ranks;
}

console.log(ranksByPlace([90, 70, 70]).join(' '));
```

```output
1 2 3
```

**Why it happens.** `place + 1` counts how many people stand in front, so the second 70 gets place 3 even though it has the same score as the first 70.

**How to fix it.** Decide the rule for ties before you code. For shared ranks, give every score the place of its **first** appearance, as in Example 4, which gives `1 2 2`.

## H. Guided exercises

### Guided exercise 1: Which words share a key?

Using `word.split('').sort().join('')`, write the key of each word `'Tea'`, `'eat'` and `'ate'`. Do all three land in one group? If not, what small change fixes it?

<details><summary>Check your answer</summary>

The keys are `'Tae'`, `'aet'` and `'aet'`. A capital `T` sorts **before** every lower-case letter (capital letters have smaller character codes), so `'Tea'` becomes `'Tae'` and misses the group. The fix is to lower-case the word before computing the key: `word.toLowerCase().split('').sort().join('')`. Then all three words share `'aet'`.

</details>

### Guided exercise 2: Fill in the blanks

This function should return `true` when one person can attend every meeting (touching meetings are allowed). Fill the two blanks marked `___`.

```text
function canAttendAll(meetings) {
  const ordered = meetings.slice().sort((a, b) => ___);
  for (let index = 1; index < ordered.length; index += 1) {
    if (___) {
      return false;
    }
  }
  return true;
}
```

<details><summary>Check your answer</summary>

The first blank is `a.start - b.start` (sort by start time, smallest first). The second blank is `ordered[index].start < ordered[index - 1].end` (the meeting starts before the previous one ends). With `<=` instead of `<`, meetings that touch would wrongly count as a clash. Total cost: O(n log n) for the sort plus O(n) for the loop.

</details>

### Guided exercise 3: Sort, hash or scan?

For each task, name the cheapest sensible tool and the total time.

1. "Is any value repeated in 100,000 numbers? Memory is plentiful."
2. "Which two of 100,000 numbers are closest in value?"
3. "What is the largest of 100,000 numbers?"
4. "Ages of 1,000,000 people (whole numbers 0 to 120): sort them."
5. "Report the median and the 90th percentile of 100,000 scores."

<details><summary>Check your answer</summary>

1. A `Set`, O(n). Sorting also works, in O(n log n), and is better if memory is tight.
2. Sort a copy and scan the neighbours, O(n log n). A `Set` cannot answer "near".
3. One scan, O(n). Sorting would cost more for no benefit.
4. Counting sort over the 121 possible ages, O(n + 121), which beats O(n log n).
5. Sort a copy once, O(n log n), then read both values by position.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems. They start with one-idea drills (neighbour scans, pairing the ends), move through ranking, grouping, meetings and assignment by sorted order, and end with comparator design, sorting versus hashing, and choosing a sort for given limits. Every solution states its total cost including the sort.

Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson. Before each one, say the C.3 sentence: why are neighbours enough?
2. Re-read section G, then attempt 11 to 20.
3. For 21 to 30, write down the key and the order that makes the answer visible before you code.
4. For 31 to 40, try the brute-force idea first and measure what the sort saves.
5. For 41 to 50, name the alternative (hash, scan, counting sort) and say why you chose or rejected it.

## J. Mastery checklist

- [ ] I can explain, in one sentence each, why equal values and closest values end up next to each other after sorting.
- [ ] I can write a neighbour scan over a sorted copy with a correct loop start and the right answer for empty and one-item lists.
- [ ] I can check whether meetings clash by sorting by start time and comparing each meeting with the previous end.
- [ ] I can sort positions instead of values, so that the answer is reported in terms of the original list.
- [ ] I can build a sorted-letters key for a word and a separator-safe key for a list of names, and group items in a `Map`.
- [ ] I can give ranks that handle ties on purpose, and say which tie rule I used.
- [ ] I can compute a sort key once instead of inside the comparator.
- [ ] I can state the total complexity of a "sort, then scan" solution and name when a `Set`, a single scan or counting sort is cheaper.
- [ ] I can choose between a built-in sort, counting sort, insertion sort, a heap or quickselect for given limits.
- [ ] I can find the bug in a sorting solution that mutates its input, sorts numbers as text, or compares neighbours before sorting.

## K. Revision

### Recap

Sorting turns questions about sameness, nearness, rank and order into neighbour checks and position lookups. The usual solution has two steps: sort a copy, then make one pass, a lookup or a `Map` of sorted keys. The total cost is the sort plus the pass, normally O(n log n), and it should be stated that way. Sorting competes with other tools: a single scan for a minimum, a `Set` for plain duplicates, counting sort for small ranges, a heap or quickselect when only the top few matter.

### Rules to remember

- Sort a copy unless the task says you may change the input.
- Numbers need a comparator. Ties need a decision.
- Sort positions (or value and position pairs) when the answer is a position.
- Justify every neighbour check with a sentence you can say aloud.
- Compute each sort key once, not inside the comparator.
- A map key must be a string or number, and joined items need a separator.
- Total cost = sort + pass, so at least O(n log n).
- Do not sort when one scan or a `Set` already answers the question.

### Self-test

1. After sorting, why does a duplicate always have a neighbour that equals it?

<details><summary>Answer</summary>

Everything between two equal values in a sorted list is at least the first and at most the second, so it equals them. Two equal values are therefore adjacent.

</details>

2. A function sorts a copy and then loops once over it. What are its time and auxiliary space, with `n` items?

<details><summary>Answer</summary>

Time O(n log n) (sort) plus O(n) (loop), so O(n log n). Auxiliary space O(n) for the copy, plus the sort's own working memory, which this course also counts as O(n).

</details>

3. Why can you not find the original position of the smallest number by sorting the values and calling `indexOf`?

<details><summary>Answer</summary>

Sorting rewrites the positions: the smallest value is always at index 0 of the sorted copy. Sort the positions (or value and position pairs) instead, or use one scan.

</details>

4. Give one question where a `Set` beats sorting, and one where sorting beats a `Set`.

<details><summary>Answer</summary>

A `Set` wins on "is any value repeated?" when memory is plentiful: O(n) on average. Sorting wins on "which two values are closest?", because a `Set` knows nothing about nearness, or whenever the sorted order itself is wanted.

</details>

5. Ages of a million people (0 to 120) must be sorted. Which sort, and why?

<details><summary>Answer</summary>

Counting sort. Only 121 values are possible, so it costs O(n + 121), less than O(n log n). The built-in sort is the default when the range is not small compared with `n`.

</details>

**Previous:** [Counting Sort and Other Non-Comparison Sorts](../07-counting-sort/lesson.md) · **Next:** [Phase 6 checkpoint](../../assessments/phase-6-checkpoint.md)
