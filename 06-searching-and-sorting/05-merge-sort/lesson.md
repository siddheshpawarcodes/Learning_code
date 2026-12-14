# Merge Sort

> **Phase 6 · Topic 5 of 8 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Bubble, Selection and Insertion Sort](../../06-searching-and-sorting/04-elementary-sorts/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Two teachers each sorted their own pile of exam papers by student number. The head teacher wants one sorted pile. She puts the piles side by side, looks at the top paper of each, takes the one with the smaller number, and repeats. Two sorted piles become one without starting again. That routine is called **merging**, and merge sort is what you get when you use merging again and again until a whole messy pile is sorted.

The same idea shows up in real programs:

- **Combining sorted sources.** Two servers each write a log in time order, and a tool prints one combined timeline by merging them.
- **A speed guarantee.** Merge sort takes about `n * log2(n)` steps for random, sorted or reversed input. The elementary sorts can take about `n * n`. For a million items that is the difference between seconds and days (section C.3).
- **Keeping ties in order.** Merge sort is **stable**: items that are equal for sorting purposes keep their original order. Sorting a spreadsheet by one column and then another relies on that. Many languages use a close relative of merge sort (Timsort) as their built-in sort, though you should not rely on engine details.
- **Counting disorder.** A small change to the merge step counts how out of order a list is, which can compare two people's rankings of the same films.

In DSA (data structures and algorithms) merge sort is the standard first example of **divide and conquer**: split a big problem into smaller copies of itself, solve those, and combine the answers. The same shape appears in quicksort (next topic) and in binary trees.

## B. Prerequisites

Each item links to the lesson that taught it.

- Recursion, base cases and the call stack: [Recursion, the Call Stack and Base Cases](../../03-javascript-for-dsa/11-recursion-and-the-call-stack/lesson.md).
- Arrays, `push` and copying part of an array with `slice`: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- Comparison functions, and copying instead of changing the caller's array: [Sorting Basics](../../03-javascript-for-dsa/03-sorting-basics/lesson.md) and [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Big O and counting the work of a recursion: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md) and [Analyzing Loops and Recursion](../../04-complexity-analysis/03-analyzing-loops-and-recursion/lesson.md).
- The three elementary sorts, their `O(n^2)` cost and stability: [Bubble, Selection and Insertion Sort](../04-elementary-sorts/lesson.md).
- Halving a problem again and again: [Binary Search](../02-binary-search/lesson.md).
- Class syntax, for one problem near the end: [Linked Lists](../../05-data-structures/03-linked-lists/lesson.md).

## C. Explanation from zero

### C.1 Sorting is hard, merging is not

Sort eight cards from scratch and you must decide where every card goes among all the others. Now suppose someone hands you **two piles that are already sorted** and asks you to combine them. The smallest card overall must be on top of one of the two piles. Compare the two top cards, take the smaller one, place it face down on a new pile, and repeat. You never look deeper than the top of each pile.

```text
left pile:   3  6        right pile:  1  8
step 1: compare 3 and 1 -> take 1      new pile: 1
step 2: compare 3 and 8 -> take 3      new pile: 1 3
step 3: compare 6 and 8 -> take 6      new pile: 1 3 6
step 4: the left pile is empty -> the rest of the right pile (8) goes on:  1 3 6 8
```

Because each pile is sorted, its top card is the smallest card left in that pile. So the smaller of the two tops is the smallest card left anywhere. That sentence is why merging works. It also gives the cost: every comparison places one card, so merging `n` cards takes at most `n - 1` comparisons, which is **linear**: one pass.

### C.2 Divide, conquer, combine

Merging needs two sorted piles. Where do they come from? From sorting two smaller piles, the same way. The recursion stops at piles of one card, because a single card is already sorted.

> **Divide and conquer** has three steps. **Divide:** split the problem into smaller pieces of the same kind. **Conquer:** solve each piece (by recursion). **Combine:** put the piece answers together.

```text
mergeSort(pile):
    if the pile has 0 or 1 cards: it is already sorted, return it   (base case)
    cut the pile into a left half and a right half                   (divide)
    sorted left  = mergeSort(left half)                              (conquer)
    sorted right = mergeSort(right half)                             (conquer)
    return merge(sorted left, sorted right)                          (combine)
```

The divide step is almost free (cut in the middle). The combine step does all the comparing, so the sorting really happens **on the way back up** the recursion.

### C.3 The recursion tree

Draw every call as a box. For eight cards `6 3 8 1 5 2 7 4`:

```text
level 0:                  [6 3 8 1 5 2 7 4]
                         /                 \
level 1:         [6 3 8 1]                 [5 2 7 4]
                 /       \                 /       \
level 2:    [6 3]       [8 1]         [5 2]       [7 4]
            /   \       /   \         /   \       /   \
level 3:   [6]   [3]   [8]  [1]      [5]  [2]    [7]  [4]
```

Going down, every level cuts each pile in half. Going up, every level merges pairs: `[6] [3]` become `[3 6]`, then `[3 6] [1 8]` become `[1 3 6 8]`, and the last merge makes `[1 2 3 4 5 6 7 8]`. Count with the picture:

- **Levels.** Each level halves the pile size, so the number of levels is `log2(n)`, rounded up when `n` is not a power of two (a pile of 7 splits into 3 and 4). For 8 cards that is 3. For 1,024 cards, 10. For a million, about 20.
- **Work per level.** On each level every card sits in exactly one pile being merged, so that level's merges together make at most about `n` comparisons.
- **Total.** `n` work per level times `log2(n)` levels gives **O(n log n)** time.

For `n = 1,000,000`, `n * n` is a million million and `n * log2(n)` is about 20 million. At one microsecond per step (a slow guess) that is about 11 days against 20 seconds.

### C.4 Words we will use

- **Stable.** Equal items keep the order they had in the input. If Asha and Cleo both scored 90 and Asha came first, she is still first afterwards.
- **Auxiliary space.** Extra memory beyond the input and output. Merge sort needs about `n` extra slots for merged piles: **O(n)**. (Insertion and selection sort use O(1).) The recursion is `log2(n)` calls deep, which adds O(log n) of call stack.
- **Inversion.** A pair of positions `i < j` where the earlier item is larger than the later one. A sorted list has none; a reversed list has the most.

### C.5 Stability: why the tie rule matters

When the two top cards are **equal**, which do you take? If you always take the **left** one, equal cards from the left pile (earlier in the input) stay ahead of equal cards from the right pile. The same rule one level down keeps order inside each pile, so the original order of equals survives all the way up. Take the right card on ties and the sort still sorts, but equal items swap places. The whole difference is `<=` against `<` in one line.

Why care? A class list is alphabetical and you sort it by grade. A stable sort leaves each grade group alphabetical. An unstable sort scrambles the names inside each group.

### C.6 Bottom-up merge sort

Treat the array as many sorted piles of width 1. Merge neighbours into piles of width 2, merge those into piles of width 4, and keep doubling until one pile covers everything.

```text
start:    [5] [2] [9] [1] [7]            width 1
width 1:  [2 5] [1 9] [7]                merge pairs (the last pile has no partner and moves on)
width 2:  [1 2 5 9] [7]
width 4:  [1 2 5 7 9]                    done: one pile covers everything
```

The work is the same, about `log2(n)` rounds of `n` cards, but a loop replaces the recursion.

### C.7 Counting inversions during the merge

When `merge` takes a card from the **right** pile while cards still wait in the left pile, every waiting left card is larger than the card just taken (the left pile is sorted and its top card lost the comparison). Each such pair is an inversion. Adding "how many cards still wait in the left pile" at that moment counts all inversions between the two halves, and adding these counts through the recursion counts every inversion in O(n log n) instead of the O(n^2) of checking every pair.

### C.8 Merge sort against the elementary sorts

| | Bubble / selection / insertion | Merge sort |
|---|---|---|
| Time, typical and worst | O(n^2) | O(n log n) |
| Extra space | O(1) | O(n) |
| Stable? | bubble and insertion yes, selection usually no | yes (with the `<=` rule) |
| Good for | tiny or nearly sorted arrays | large arrays, a guaranteed speed, merging sorted sources |

Merge sort buys speed with memory. Quicksort (next topic) is usually faster in practice and uses less memory, but has no speed guarantee and is not stable.

## D. Syntax and rules

Merge sort uses no new JavaScript. These are the pieces you combine.

### Template 1: merge two sorted arrays

```js
function merge(left, right, compare) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;

  while (leftIndex < left.length && rightIndex < right.length) {
    if (compare(left[leftIndex], right[rightIndex]) <= 0) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  // At most one of these two loops does anything: copy what is left.
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}
```

- `compare(a, b)` is a function the caller supplies: negative when `a` goes first, zero for a tie, positive when `b` goes first. For numbers it is `(a, b) => a - b`.
- `leftIndex` and `rightIndex` are fingers on the top card of each pile.
- The first `while` runs while **both** piles have a card (`&&` means "and").
- `<= 0` means "left first, or a tie". This is the stability rule.
- After the main loop one pile is empty. The two small loops copy the other pile's leftovers. They are already in order and at least as large as everything taken so far.

### Template 2: top-down merge sort

```js
function mergeSort(items, compare) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  const left = mergeSort(items.slice(0, middle), compare);
  const right = mergeSort(items.slice(middle), compare);
  return merge(left, right, compare);
}
```

- `items.length <= 1` is the base case. It must include **0**, or an empty array recurses forever.
- `Math.floor(items.length / 2)` rounds down: a pile of 7 gives `middle = 3`.
- `items.slice(0, middle)` copies positions 0 **up to but not including** `middle`; `items.slice(middle)` copies the rest. For length 2 or more both halves are non-empty, so every call makes progress.
- The function returns a **new** array, so the caller must use the result.

### Template 3: bottom-up merge sort

```js
let current = items.slice();
for (let width = 1; width < current.length; width *= 2) {
  const next = [];
  for (let start = 0; start < current.length; start += 2 * width) {
    const left = current.slice(start, start + width);
    const right = current.slice(start + width, start + 2 * width);
    // merge left and right, then push every merged item onto next
  }
  current = next;
}
```

`width` is the pile size and `start` jumps over two piles at a time. `slice` stops quietly at the end of the array, so a last pile with no partner gives an empty `right`, and merging with an empty array copies the left pile.

### Rules, with reasons

1. **Both inputs to `merge` must already be sorted** (Mistake 6).
2. **Use `<= 0` (left first on ties)** for stability, and say so in a comment.
3. **Base case `length <= 1`**, and copy the leftovers after the main loop.
4. **Return a new array and use it** (Mistake 4).
5. **Time is `O(n log n)` in every case; auxiliary space is `O(n)`**, where `n` is the number of items.
6. **The simple version allocates new arrays at every level.** Memory in use at once is O(n), but a careful version uses one buffer of size `n` (Problem 48).

## E. Code examples

### Example 1: Merge two sorted arrays

**The problem in words.** Given two arrays that are each sorted from smallest to largest, build one new sorted array holding all their items.

**The plan.**

```text
one index per array, both at 0
while both arrays still have an unused item:
    take the smaller front item (on a tie, take from the left array)
    advance only the index of the array it came from
copy whatever is left in the array that still has items
```

**The code and its verified output.**

```js
function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;

  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

console.log(merge([3, 6], [1, 8]).join(' '));
console.log(merge([], [4, 9]).join(' '));
console.log(merge([5, 5], [5]).join(' '));
```

```output
1 3 6 8
4 9
5 5 5
```

**Line by line.**

1. `const merged = [];` is the new array being built. The inputs are never changed.
2. `leftIndex` and `rightIndex` start at 0: one finger per pile.
3. The first `while` runs while both piles have a card. The `if` compares the two top cards with `<=`, so a tie takes the left one, and only the winner's finger moves.
4. The two later loops copy leftovers. For `[3, 6]` and `[1, 8]` the left pile runs out first, so only the right-hand loop runs and copies the `8`.
5. The three `console.log` lines test a normal merge, an empty left array and equal values.

### Example 2: Top-down merge sort and its comparison count

**The problem in words.** Sort an array with merge sort and count the comparisons, for a scrambled list and for one already sorted.

**The plan.** Cut at the middle, sort each half recursively, merge. To count, add 1 inside the compare function each time it is called.

**The code and its verified output.**

```js
function merge(left, right, compare) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (compare(left[leftIndex], right[rightIndex]) <= 0) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function mergeSort(items, compare) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  const left = mergeSort(items.slice(0, middle), compare);
  const right = mergeSort(items.slice(middle), compare);
  return merge(left, right, compare);
}

function sortAndCount(items) {
  let comparisons = 0;
  function countedCompare(a, b) {
    comparisons += 1;
    return a - b;
  }
  const sorted = mergeSort(items, countedCompare);
  return { sorted, comparisons };
}

const scrambled = sortAndCount([6, 3, 8, 1, 5, 2, 7, 4]);
console.log('sorted:', scrambled.sorted.join(' '));
console.log('comparisons, scrambled:', scrambled.comparisons);
console.log('comparisons, already sorted:', sortAndCount([1, 2, 3, 4, 5, 6, 7, 8]).comparisons);
```

```output
sorted: 1 2 3 4 5 6 7 8
comparisons, scrambled: 17
comparisons, already sorted: 12
```

**Line by line.**

1. `merge` is Template 1 with the comparison passed in, and `mergeSort` is Template 2.
2. `sortAndCount` builds a `countedCompare` that adds one every time `merge` asks "which goes first?". The sort itself is unchanged.
3. The counts, 17 and 12, both lie between `(8 / 2) * 3 = 12` and `8 * 3 = 24`. A sorted input is the best case but not free: every merge still compares before it can copy leftovers. Only the constant changes, not the `O(n log n)`.

### Example 3: Stability with records

**The problem in words.** Sort students from the highest grade to the lowest. Students with the same grade must stay in the order they were listed.

**The plan.** Use the same `mergeSort` with a compare function that looks at `grade`: `(a, b) => b.grade - a.grade`, negative when `a` has the higher grade. The tie rule in `merge` does the rest.

**The code and its verified output.**

```js
function merge(left, right, compare) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (compare(left[leftIndex], right[rightIndex]) <= 0) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function mergeSort(items, compare) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  return merge(
    mergeSort(items.slice(0, middle), compare),
    mergeSort(items.slice(middle), compare),
    compare
  );
}

const students = [
  { name: 'Asha', grade: 90 },
  { name: 'Ben', grade: 85 },
  { name: 'Cleo', grade: 90 },
  { name: 'Dev', grade: 85 },
];
const ranked = mergeSort(students, (a, b) => b.grade - a.grade);
console.log(ranked.map((student) => student.name + ':' + student.grade).join(' '));
```

```output
Asha:90 Cleo:90 Ben:85 Dev:85
```

**Line by line.**

1. `merge` and `mergeSort` are the same as in Example 2.
2. Asha and Cleo tie on 90. Asha came first, so she is on the left side of their merge, and `<= 0` lets the left item win. Ben and Dev tie on 85 and stay in order for the same reason.
3. `map` builds a short text for each student and `join(' ')` prints them on one line.

### Example 4: Bottom-up merge sort

**The problem in words.** Sort an array without recursion, by merging piles of width 1, then 2, then 4.

**The plan.** Keep `current` (a copy of the items) and double `width` each round. In each round, merge every pair of neighbouring piles into `next`, then make `next` the new `current`.

**The code and its verified output.**

```js
function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function mergeSortBottomUp(items) {
  let current = items.slice();
  for (let width = 1; width < current.length; width *= 2) {
    const next = [];
    for (let start = 0; start < current.length; start += 2 * width) {
      const left = current.slice(start, start + width);
      const right = current.slice(start + width, start + 2 * width);
      const merged = merge(left, right);
      for (const item of merged) {
        next.push(item);
      }
    }
    current = next;
    console.log('after width ' + width + ':', current.join(' '));
  }
  return current;
}

console.log('result:', mergeSortBottomUp([5, 2, 9, 1, 7]).join(' '));
```

```output
after width 1: 2 5 1 9 7
after width 2: 1 2 5 9 7
after width 4: 1 2 5 7 9
result: 1 2 5 7 9
```

**Line by line.**

1. `current` starts as a copy, so the input is untouched. Each item is a sorted pile of width 1.
2. The outer `for` doubles `width` each round (`width *= 2` means `width = width * 2`) and stops when one pile would cover everything.
3. The inner `for` jumps `2 * width` at a time, so each jump handles two neighbouring piles, cut with `slice`. Near the end `slice` returns fewer items, or none: in round one the last `7` has an empty partner, and `merge` copies it unchanged.
4. The `for (const item of merged)` loop copies the merged pile into `next`, and `current = next;` starts the next round.
5. The `console.log` inside the loop prints each round: the picture from section C.6.

### Example 5: Counting inversions while merging

**The problem in words.** Count the pairs of positions `i < j` with `items[i] > items[j]` in `O(n log n)`.

**The plan.** Each call returns the sorted array **and** the inversions inside it. When the merge takes an item from the right pile, add the number of items still waiting in the left pile.

**The code and its verified output.**

```js
function sortAndCountInversions(items) {
  if (items.length <= 1) {
    return { sorted: items.slice(), inversions: 0 };
  }
  const middle = Math.floor(items.length / 2);
  const leftResult = sortAndCountInversions(items.slice(0, middle));
  const rightResult = sortAndCountInversions(items.slice(middle));
  const left = leftResult.sorted;
  const right = rightResult.sorted;

  const merged = [];
  let inversions = leftResult.inversions + rightResult.inversions;
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
      inversions += left.length - leftIndex;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return { sorted: merged, inversions };
}

console.log(sortAndCountInversions([2, 4, 1, 3, 5]).inversions);
console.log(sortAndCountInversions([5, 4, 3, 2, 1]).inversions);
console.log(sortAndCountInversions([1, 2, 3]).inversions);
console.log(sortAndCountInversions([2, 2]).inversions);
```

```output
3
10
0
0
```

**Line by line.**

1. Each call returns an object, so the sorted half and its count both travel upward.
2. `let inversions = leftResult.inversions + rightResult.inversions;` starts from the inversions **inside** each half. The merge adds the ones **between** the halves.
3. `<=` takes the left item on a tie and counts nothing, so `[2, 2]` gives 0: equal items are not out of order.
4. `inversions += left.length - leftIndex;` runs only when a right item wins. The `left.length - leftIndex` cards still waiting are each larger than that right card.
5. `[5, 4, 3, 2, 1]` gives 10, every pair: `5 * 4 / 2`.

## F. Manual dry runs

### Dry run 1: Merging `[3, 6]` and `[1, 8]`

| Step | leftIndex | rightIndex | compare | taken | merged after the step |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 3 <= 1 is false | 1 (right) | 1 |
| 2 | 0 | 1 | 3 <= 8 is true | 3 (left) | 1, 3 |
| 3 | 1 | 1 | 6 <= 8 is true | 6 (left) | 1, 3, 6 |
| 4 | 2 | 1 | left is empty: main loop ends | | 1, 3, 6 |
| 5 | 2 | 1 | leftover loop copies the right pile | 8 (right) | 1, 3, 6, 8 |

Three comparisons for four items: the last item was copied for free.

### Dry run 2: Top-down merge sort on `[6, 3, 8, 1, 5, 2, 7, 4]`

The merges run in this order, because the left half of each call finishes before the right half starts.

| Merge | Left pile | Right pile | Comparisons | Result | Running total |
|---|---|---|---|---|---|
| 1 | [6] | [3] | 1 | [3, 6] | 1 |
| 2 | [8] | [1] | 1 | [1, 8] | 2 |
| 3 | [3, 6] | [1, 8] | 3 | [1, 3, 6, 8] | 5 |
| 4 | [5] | [2] | 1 | [2, 5] | 6 |
| 5 | [7] | [4] | 1 | [4, 7] | 7 |
| 6 | [2, 5] | [4, 7] | 3 | [2, 4, 5, 7] | 10 |
| 7 | [1, 3, 6, 8] | [2, 4, 5, 7] | 7 | [1, 2, 3, 4, 5, 6, 7, 8] | 17 |

Seven merges for eight items (always `n - 1`) and 17 comparisons, matching Example 2. In merge 7 the piles alternate as much as they can: the worst case for 8 items.

### Dry run 3: Counting inversions in `[2, 4, 1, 3, 5]`

The call splits into `[2, 4]` and `[1, 3, 5]`. Both halves are already in order, so they contribute 0 inversions each. The final merge:

| Step | leftIndex | rightIndex | compare | action | inversions added | total |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 2 <= 1 is false | take 1 (right) | 2 (`2` and `4` wait) | 2 |
| 2 | 0 | 1 | 2 <= 3 is true | take 2 (left) | 0 | 2 |
| 3 | 1 | 1 | 4 <= 3 is false | take 3 (right) | 1 (`4` waits) | 3 |
| 4 | 1 | 2 | 4 <= 5 is true | take 4 (left) | 0 | 3 |
| 5 | 2 | 2 | left is empty | copy 5 | 0 | 3 |

The answer is 3, for the pairs `(2, 1)`, `(4, 1)` and `(4, 3)`.

## G. Common mistakes

### Mistake 1: Forgetting the leftovers

**What you will see.** The result is shorter than the input.

```js
function mergeWithoutLeftovers(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  return merged; // missing: the leftover items
}

console.log(mergeWithoutLeftovers([3, 6], [1, 8]).join(' '));
```

```output
1 3 6
```

**Why it happens.** The loop stops as soon as one pile is empty, and the `8` in the other pile is never copied.

**How to fix it.** After the main loop, add one loop per pile that copies whatever remains.

### Mistake 2: Using `<` instead of `<=`, which breaks stability

**What you will see.** The sort is correct, but equal items swap places.

```js
function mergeUnstable(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex].grade < right[rightIndex].grade) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

const early = [{ name: 'Asha', grade: 90 }];
const late = [{ name: 'Cleo', grade: 90 }];
console.log(mergeUnstable(early, late).map((student) => student.name).join(' '));
```

```output
Cleo Asha
```

**Why it happens.** On a tie `<` is false, so the **right** (later) student is taken first.

**How to fix it.** Use `<=`, or `compare(...) <= 0`, so the left item goes first on a tie.

### Mistake 3: A base case that misses the empty array

**What you will see.** The program stops with a stack overflow error.

```text
function mergeSort(items) {
  if (items.length === 1) {      // wrong: an empty array never matches
    return items;
  }
  const middle = Math.floor(items.length / 2);
  ...
}
// mergeSort([]) -> RangeError: Maximum call stack size exceeded
```

**Why it happens.** An empty array has length 0, so it splits into two empty arrays, which split into two empty arrays, and the recursion never reaches the base case.

**How to fix it.** Use `items.length <= 1`, and test an empty and a one-item array every time you write a recursive function.

### Mistake 4: Ignoring the returned array

**What you will see.** The array looks unsorted after you "sorted" it.

```js
function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

function mergeSort(items) {
  if (items.length <= 1) {
    return items.slice();
  }
  const middle = Math.floor(items.length / 2);
  return merge(mergeSort(items.slice(0, middle)), mergeSort(items.slice(middle)));
}

const numbers = [3, 1, 2];
mergeSort(numbers); // the result is thrown away
console.log('numbers:', numbers.join(' '));
const sortedNumbers = mergeSort(numbers);
console.log('sortedNumbers:', sortedNumbers.join(' '));
```

```output
numbers: 3 1 2
sortedNumbers: 1 2 3
```

**Why it happens.** This merge sort builds new arrays and returns the answer. It never rearranges the array you passed in, which keeps your input safe.

**How to fix it.** Store the return value. If you really need the original array rearranged, copy the result back into it with a loop.

### Mistake 5: Counting equal items as inversions

**What you will see.** The inversion count is too large when values repeat.

```js
function countInversionsWrongTie(items) {
  if (items.length <= 1) {
    return { sorted: items.slice(), inversions: 0 };
  }
  const middle = Math.floor(items.length / 2);
  const leftResult = countInversionsWrongTie(items.slice(0, middle));
  const rightResult = countInversionsWrongTie(items.slice(middle));
  const left = leftResult.sorted;
  const right = rightResult.sorted;
  const merged = [];
  let inversions = leftResult.inversions + rightResult.inversions;
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] < right[rightIndex]) { // wrong: a tie goes to the right side
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
      inversions += left.length - leftIndex;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return { sorted: merged, inversions };
}

console.log(countInversionsWrongTie([2, 2]).inversions);
```

```output
1
```

**Why it happens.** An inversion needs the earlier item to be **strictly** larger. With `<`, a tie takes the right item and adds a count for the waiting left item, which is only equal.

**How to fix it.** Take the left item when `left[leftIndex] <= right[rightIndex]`, so only strictly larger left items are ever counted.

### Mistake 6: Merging piles that are not sorted

**What you will see.** The output is not sorted, although `merge` looks correct.

```js
function merge(left, right) {
  const merged = [];
  let leftIndex = 0;
  let rightIndex = 0;
  while (leftIndex < left.length && rightIndex < right.length) {
    if (left[leftIndex] <= right[rightIndex]) {
      merged.push(left[leftIndex]);
      leftIndex += 1;
    } else {
      merged.push(right[rightIndex]);
      rightIndex += 1;
    }
  }
  while (leftIndex < left.length) {
    merged.push(left[leftIndex]);
    leftIndex += 1;
  }
  while (rightIndex < right.length) {
    merged.push(right[rightIndex]);
    rightIndex += 1;
  }
  return merged;
}

const numbers = [5, 1, 4, 2];
const middle = Math.floor(numbers.length / 2);
// wrong: the halves were cut but never sorted before merging
console.log(merge(numbers.slice(0, middle), numbers.slice(middle)).join(' '));
```

```output
4 2 5 1
```

**Why it happens.** Merge trusts that the top card of each pile is the smallest in that pile. In `[5, 1]` the top card is 5, but 1 is smaller.

**How to fix it.** Sort each half first (`mergeSort(left)` and `mergeSort(right)`), then merge.

## H. Guided exercises

### Guided exercise 1: Predict a merge with ties

Merge `left = [1, 4, 4, 9]` and `right = [2, 4, 10]` with the code from Example 1. Write the result, the number of comparisons, and say which `4` comes first.

<details><summary>Check your answer</summary>

| Step | compare | taken |
|---|---|---|
| 1 | 1 <= 2 | 1 (left) |
| 2 | 4 <= 2 false | 2 (right) |
| 3 | 4 <= 4 true | first 4 of left |
| 4 | 4 <= 4 true | second 4 of left |
| 5 | 9 <= 4 false | 4 (right) |
| 6 | 9 <= 10 true | 9 (left) |

The left pile is now empty, so `10` is copied free. The result is `1 2 4 4 4 9 10` with 6 comparisons. Both `4`s from `left` come before the `4` from `right`, because a tie takes the left item.

</details>

### Guided exercise 2: Plan the bottom-up passes

An array has 11 items. List the `width` values the bottom-up loop uses. In the pass with `width = 4`, what happens to positions 8, 9 and 10?

<details><summary>Check your answer</summary>

The widths are 1, 2, 4 and 8 (16 is not smaller than 11). In the width-4 pass the starts are 0 and 8. For `start = 8` the left pile is `slice(8, 12)`, which holds only positions 8, 9 and 10, and the right pile is `slice(12, 16)`, which is empty. Merging with an empty pile copies the left pile unchanged. In the last pass (`width = 8`) these three items become the right pile.

</details>

### Guided exercise 3: Fewest and most comparisons

Two sorted arrays have 3 and 5 items. What are the fewest and the most comparisons a merge can use? Give an input pair for each.

<details><summary>Check your answer</summary>

The fewest is 3: with `[1, 2, 3]` and `[4, 5, 6, 7, 8]` each left item wins once, the left pile empties, and the five right items are copied free. The most is 7, which is `3 + 5 - 1`: with `[1, 3, 8]` and `[2, 4, 5, 6, 7]` the items 1 to 7 are each placed by a comparison because the `8` keeps losing, then the `8` is copied free. Each comparison places one item and the last item is always free.

</details>

## I. Practice problems

The file [problems.md](./problems.md) holds 50 problems, from one merge step to inversion counting, k-way merging and merge sort on a linked list, followed by full solutions. No solution uses the built-in `sort`, because sorting by hand is the point.

Suggested pacing:

1. Attempt problems 1 to 10 right after this lesson, with a dry-run table on paper first.
2. Re-read section G, then attempt 11 to 20.
3. For 21 to 30, predict comparison counts by hand, then check with code.
4. For 31 to 40, write the time and space (and what `n` means) before you code.
5. Treat 41 to 50 as interview practice. Many only change the merge step.

## J. Mastery checklist

- [ ] I can write `merge` from memory, including the leftover loops.
- [ ] I can write top-down merge sort with a correct base case and explain divide, conquer and combine.
- [ ] I can draw the recursion tree for 8 items and count its levels and merges.
- [ ] I can explain why merge sort is `O(n log n)` in every case, saying what `n` is.
- [ ] I can state the auxiliary space (`O(n)`) and say where the extra arrays come from.
- [ ] I can point at the token (`<=`) that makes the merge stable and say why.
- [ ] I can write the bottom-up version with a `width` loop and trace it on 5 items.
- [ ] I can count inversions with `left.length - leftIndex` and explain why it is correct.
- [ ] I can sort objects by a key and strings alphabetically with a compare function, without the built-in `sort`.
- [ ] I can find and fix the bugs in section G in code I have not seen before.

## K. Revision

### Recap

Merge sort splits a list in halves until single items remain, then merges sorted halves back together. Merging is one pass that takes the smaller of the two top items, and on a tie the left one, which makes the sort stable. The recursion tree has about `log2(n)` levels of `n` items each, so the time is `O(n log n)` for every input and the auxiliary space is `O(n)`. A bottom-up version does the same merges with a loop. Small changes to the merge step count inversions, merge many lists, or drop duplicates.

### Rules to remember

- Merge needs two **sorted** inputs and places one item per comparison.
- Base case `items.length <= 1`; divide with `Math.floor`; copy the leftovers.
- Take the left item on ties (`<= 0`) to stay stable.
- Return a new array and use it.
- Time `O(n log n)`; auxiliary space `O(n)`; recursion depth `O(log n)`.
- An inversion is counted when a right item is taken while `left.length - leftIndex` items wait on the left.

### Self-test

1. Name the three steps of divide and conquer and say which one does the comparing in merge sort.

<details><summary>Answer</summary>

Divide (cut in the middle), conquer (sort each half) and combine (merge). The combine step does all the comparing.

</details>

2. Which operator in `merge` decides stability, and what must it be?

<details><summary>Answer</summary>

The comparison of the two top items. It must be `<=` (or `compare(a, b) <= 0`), so a tie puts the left, earlier item first.

</details>

3. For 1,024 items, how many levels of merging are there, and what is the approximate total work?

<details><summary>Answer</summary>

`log2(1024) = 10` levels, each handling about 1,024 items, so roughly 10,240 steps. An `O(n^2)` sort would need about a million (`1,024 * 1,024`).

</details>

4. What is the auxiliary space of the top-down merge sort here, and why is it not O(1)?

<details><summary>Answer</summary>

`O(n)`. The halves are `slice` copies and `merge` writes into a new array, so memory proportional to the number of items is in use at once. The call stack adds only `O(log n)`.

</details>

5. A right-pile item is taken while 3 items wait in the left pile. How many inversions does this add, and why?

<details><summary>Answer</summary>

3. The left pile is sorted and its top item lost the comparison, so it is strictly larger than the right item, and every item behind it is at least as large. Each waiting left item forms an out-of-order pair with the right item.

</details>

**Previous:** [Bubble, Selection and Insertion Sort](../04-elementary-sorts/lesson.md) · **Next:** [Quicksort and Partitioning](../06-quicksort/lesson.md)
