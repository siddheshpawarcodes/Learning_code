# Two Pointers: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 7** · **Level 3**
> **Prerequisites:** [Hash Map and Hash Set Techniques](../01-hash-map-and-set-techniques/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Place two index variables (pointers) at the right starting positions for the job: both ends, both at the start, one per sequence, or one in the middle.
- Explain **why** each pointer move is safe, and name the invariant (the sentence that stays true) that makes the algorithm correct.
- Use opposite-end pointers on sorted data and on symmetric data (pairs, palindromes, mirrors, partitions, containers).
- Use a reader and a writer to filter, compact and rearrange an array in place.
- Merge, intersect and compare two sorted or ordered sequences with one pointer each.
- Extend a pair search to three and four numbers by fixing anchors.
- Recognise when two pointers does not apply, and choose sorting a copy, a hash set, or another pattern instead.
- Write down the brute-force idea first, measure it, and then show how the pointers improve it, with honest time and space complexity.

## The concept in brief

Two pointers means walking through data with **two index variables** instead of one. A single index can only look at one place at a time, so many questions need a loop inside a loop. With two indexes whose moves are justified, a single walk can answer the same question.

There are four common shapes:

| Shape | Start | Moves | Typical tasks |
|---|---|---|---|
| Opposite ends | `left = 0`, `right = length - 1` | toward each other | pair sums, palindromes, reversing, partitioning, container with most water |
| Reader and writer | both at the start | reader every step, writer only on a keep | remove, filter, compact, deduplicate in place |
| One pointer per sequence | each at the start of its own input | the one that gave an item | merge, intersect, subsequence, compare two texts |
| Anchor plus pair, or spreading outward | anchor from an ordinary loop, or both in the middle | converging or diverging | three sum, four sum, longest palindrome around a centre |

The skill that matters most is **recognition**. A statement that mentions a sorted array and a pair, a palindrome, an in-place change with O(1) extra space, or merging two sorted inputs is probably a two-pointer problem. A statement that needs the original positions of unsorted numbers, every combination, or a contiguous stretch with a rule that changes as it grows is probably something else.

## Syntax and important rules

There is no new syntax. You use `let` for pointers, `while` or `for` loops, and indexing such as `items[left]`.

```text
Opposite ends            Reader and writer              One pointer per sequence
let left = 0;            let writeIndex = 0;            let i = 0;  let j = 0;
let right = n - 1;       for (read = 0; read < n; ...)  while (i < a.length && j < b.length)
while (left < right)       if keep: items[write] = ...     compare a[i] and b[j], advance one
  move at least one        write += 1                   then copy the leftovers of a or b
```

Rules that apply to every problem:

1. **Name your pointers by meaning** (`left`, `right`, `readIndex`, `writeIndex`, `firstIndex`).
2. **Every pass of a loop must move at least one pointer, or return.** Otherwise the program never ends.
3. **Before moving a pointer, finish this sentence:** "I can move it because everything it skips is certain to be useless, since ...".
4. Opposite-end searches on pairs need **sorted** input. If the input is unsorted, sort a **copy** (`numbers.slice().sort((a, b) => a - b)`) and state the O(n log n) cost.
5. After an in-place filter the array keeps its length. Report the new length, and only trust the front part.
6. JavaScript strings cannot be changed in place. Convert to an array of characters with `split('')` when a problem says "in place", and say that the array costs O(n) extra space unless the problem hands you the array already.
7. Complexity: say time, auxiliary space (extra), and mention total space if the input counts.
8. From Problem 21 on, write the brute-force version first when it is the natural first idea, then improve it.

## Worked examples

### Worked Example 1: Largest Pair Sum Not Above a Limit

**Restate the task.** You are given prices sorted from smallest to largest and a spending limit. Find the largest total of **two different** prices that does not go above the limit. If no two prices fit, return `-1`.

**Inputs and outputs.** Input: `sortedPrices` (array of numbers, ascending), `limit` (number). Output: a number.

**Example by hand.** `sortedPrices = [1, 3, 5, 8, 9]`, `limit = 12`. Pairs that fit: `1 + 9 = 10`, `3 + 9 = 12`, `3 + 8 = 11`, `1 + 8 = 9`, and so on. The largest is `3 + 9 = 12`.

**Thinking about the pointers.** Put `left` on the cheapest price and `right` on the dearest.

- If `prices[left] + prices[right] <= limit`, then `right` is the **best possible partner** for `left` (a smaller partner gives a smaller total). So the best total for `left` is now known: record it. Nothing more can be learned about `left`, so move it right to try a larger first price.
- If the total is above the limit, `right` is too expensive even with the cheapest first price still in play. Nothing can pair with `right` successfully, so discard it by moving `right` left.

**Pseudocode.**

```text
best = -1
left = 0, right = last index
while left < right:
    total = prices[left] + prices[right]
    if total <= limit:
        best = max(best, total)
        left = left + 1
    else:
        right = right - 1
return best
```

**Code, with a test and its verified output.**

```js
function largestPairSumNotAbove(sortedPrices, limit) {
  let best = -1;
  let left = 0;
  let right = sortedPrices.length - 1;

  while (left < right) {
    const total = sortedPrices[left] + sortedPrices[right];
    if (total <= limit) {
      if (total > best) {
        best = total;
      }
      left += 1;
    } else {
      right -= 1;
    }
  }
  return best;
}

console.log(largestPairSumNotAbove([1, 3, 5, 8, 9], 12));
console.log(largestPairSumNotAbove([5, 6, 7], 10));
console.log(largestPairSumNotAbove([4], 10));
```

```output
12
-1
-1
```

**Why it works, by trace.** For `[1, 3, 5, 8, 9]` and limit 12: `1 + 9 = 10` fits, best 10, `left` becomes 1. `3 + 9 = 12` fits, best 12, `left` becomes 2. `5 + 9 = 14` is too much, `right` becomes 3. `5 + 8 = 13` is too much, `right` becomes 2. The pointers meet, so the answer is 12. Time O(n), auxiliary space O(1).

### Worked Example 2: Smallest Gap Between Two Sorted Lists

**Restate the task.** Two lists of numbers are each sorted from smallest to largest, and neither is empty. Find the smallest difference `|a - b|` where `a` comes from the first list and `b` from the second.

**Inputs and outputs.** Input: `firstSorted`, `secondSorted` (arrays of numbers). Output: a non-negative number.

**Example by hand.** `firstSorted = [1, 5, 11]`, `secondSorted = [4, 8, 20]`. The closest values are `5` and `4`, so the answer is `1`.

**Thinking about the pointers.** Use one pointer per list. Compare the two values the pointers point at and record their gap. Now decide which pointer to move. Suppose `first[i] < second[j]`. Every later value in the second list is at least `second[j]`, so it is even farther from `first[i]`. That means the gap for `first[i]` is already as small as it will get, so `first[i]` is finished: move `i`. If `second[j]` is the smaller one, move `j`. So: **always move the pointer that sits on the smaller value.**

**Pseudocode.**

```text
smallest = infinity
i = 0, j = 0
while i is inside first and j is inside second:
    gap = absolute value of (first[i] - second[j])
    smallest = min(smallest, gap)
    if first[i] < second[j]: i = i + 1
    else: j = j + 1
return smallest
```

**Code, with a test and its verified output.**

```js
function smallestGapBetweenLists(firstSorted, secondSorted) {
  let smallest = Infinity;
  let firstIndex = 0;
  let secondIndex = 0;

  while (firstIndex < firstSorted.length && secondIndex < secondSorted.length) {
    const gap = Math.abs(firstSorted[firstIndex] - secondSorted[secondIndex]);
    if (gap < smallest) {
      smallest = gap;
    }
    if (firstSorted[firstIndex] < secondSorted[secondIndex]) {
      firstIndex += 1;
    } else {
      secondIndex += 1;
    }
  }
  return smallest;
}

console.log(smallestGapBetweenLists([1, 5, 11], [4, 8, 20]));
console.log(smallestGapBetweenLists([10], [10, 12]));
console.log(smallestGapBetweenLists([-7, 0], [3]));
```

```output
1
0
3
```

**Why it works, by trace.** For `[1, 5, 11]` and `[4, 8, 20]`: `1` vs `4` gap 3, move first. `5` vs `4` gap 1, move second. `5` vs `8` gap 3, move first. `11` vs `8` gap 3, move second. `11` vs `20` gap 9, move first. The first list is used up. The smallest gap seen is 1. Time O(n + m), auxiliary space O(1).

### Worked Example 3: Remove the Vowels From a Character List, In Place

**Restate the task.** You are given an array of single-letter strings. Remove every vowel (`a`, `e`, `i`, `o`, `u`, lower case only) by compacting the array in place, keep the other letters in their original order, and return how many letters remain. Only the first `returned length` slots matter afterwards.

**Inputs and outputs.** Input: `characters` (array of one-character strings). Output: a number, with `characters` rearranged in its front part.

**Example by hand.** `['h', 'e', 'l', 'l', 'o']` becomes `['h', 'l', 'l', ...]` and the function returns `3`.

**Thinking about the pointers.** The reader looks at every letter. The writer marks the next free slot at the front. A consonant is copied to the writer's slot and the writer moves on. A vowel is skipped. Because the writer is never ahead of the reader, no unread letter is overwritten.

**Pseudocode.**

```text
write = 0
for read from 0 to last index:
    if characters[read] is not a vowel:
        characters[write] = characters[read]
        write = write + 1
return write
```

**Code, with a test and its verified output.**

```js
function removeVowelsInPlace(characters) {
  const vowels = 'aeiou';
  let writeIndex = 0;

  for (let readIndex = 0; readIndex < characters.length; readIndex += 1) {
    const letter = characters[readIndex];
    if (!vowels.includes(letter)) {
      characters[writeIndex] = letter;
      writeIndex += 1;
    }
  }
  return writeIndex;
}

const letters = ['h', 'e', 'l', 'l', 'o'];
const keptLetters = removeVowelsInPlace(letters);
console.log(keptLetters, letters.slice(0, keptLetters).join(''));
console.log(removeVowelsInPlace(['a', 'e']), removeVowelsInPlace([]));
```

```output
3 hll
0 0
```

**Why it works, by trace.** `h` is kept at slot 0 (writer 1). `e` is skipped. `l` goes to slot 1 (writer 2). `l` goes to slot 2 (writer 3). `o` is skipped. The array is now `h, l, l, l, o` and the function returns 3, so only `h, l, l` count. Time O(n), auxiliary space O(1).

## How to use this file

1. **Pick the next problem in order.** The problems are arranged so that each one adds a small idea to the ones before it.
2. **Read the statement twice.** Say in your own words what goes in and what must come out. Check the `Example` block.
3. **Try before you peek.** Open the hints one at a time: Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea (never the finished code).
4. **Dry run on paper.** Use a small input and a table with one row per pointer move. A dry run catches most off-by-one mistakes before you run anything.
5. **Write the code in a separate file** (for example `problem-07.js`), call your function on the examples, and compare with the expected output. Tick the practice status boxes.
6. **Only then read the solution.** Compare approaches, check the complexity notes, and run the solution file to see the assertions pass.
7. **From Problem 21 on,** try the brute-force idea first. Many solutions show the brute force, then an "Improved approach" with both versions tested and a short "Trade-offs" paragraph.

Difficulty bands: problems 1 to 20 are **Beginner** (1 to 10 are direct uses of one shape, 11 to 20 are variations and small reasoning steps), 21 to 30 are **Basic** (combining ideas and edge cases), 31 to 40 are **Intermediate** (less obvious approaches and a first optimisation), and 41 to 50 are **Medium** (interview-style challenges).

Conventions used in the examples: arrays are written like `[1, 2, 3]`, `null` means "nothing found" and is printed as `null`. When a problem says "in place", the function changes the array it receives, and the tests check the array afterwards.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Reverse an Array In Place | Beginner | Swapping with opposite-end pointers |
| 2 | Exact Palindrome Check | Beginner | Comparing characters from both ends inward |
| 3 | Pair Sum in Descending Order | Beginner | Choosing which pointer moves when the order is reversed |
| 4 | Count Matching Outer Layers | Beginner | Walking two pointers inward until the first mismatch |
| 5 | Merge Two Scoreboards | Beginner | Merging two sorted lists of records with a tie rule |
| 6 | Move Zeros to the End | Beginner | Reader and writer, stable filter plus fill |
| 7 | Remove a Value In Place | Beginner | Reader and writer returning the new length |
| 8 | Is It a Subsequence | Beginner | One pointer per sequence, advancing only on a match |
| 9 | Merge Strings Alternately | Beginner | Two string pointers and leftover tails |
| 10 | Pair Up the Ends | Beginner | Opposite ends with an odd-length middle |
| 11 | Fix the Pair Hunter | Beginner | Debugging a pair search that moves both pointers |
| 12 | Squash Runs of Zeros | Beginner | Writer checks the last written value before keeping |
| 13 | Trim Both Ends by Hand | Beginner | Two pointers moving independently inward |
| 14 | Reverse Only the Letters | Beginner | Opposite ends with skipping |
| 15 | Separate Evens and Odds | Beginner | Partitioning with swaps |
| 16 | Minimum Changes to Make a Palindrome | Beginner | Counting mismatched mirror pairs |
| 17 | Mirror Arrays | Beginner | Pointers moving in opposite directions over two arrays |
| 18 | Compare Text Ignoring Spaces | Beginner | Skipping in two strings at once |
| 19 | Trace the Pointer Path | Beginner | Recording every step of a pair search |
| 20 | Ends With Suffix | Beginner | Two pointers walking left from the ends of two strings |
| 21 | Squares of a Sorted Array | Basic | The largest square is at an end, so fill from the back |
| 22 | Closest Pair Sum | Basic | Tracking the best pair while converging |
| 23 | Intersection of Sorted Arrays | Basic | Advance the smaller side and keep duplicates |
| 24 | Merge Without Repeats | Basic | Merging while skipping duplicates |
| 25 | Palindrome After One Deletion | Basic | Branching once at the first mismatch |
| 26 | Valid Mountain Array | Basic | Climbing from both ends and checking they meet |
| 27 | Long Pressed Name | Basic | Matching runs of repeated letters |
| 28 | Squeeze Extra Spaces | Basic | In-place reader and writer with a state flag |
| 29 | Sort a Copy, Then Use Pointers | Basic | Sorting first when the input is not ordered |
| 30 | Remove a Value Without Keeping Order | Basic | Comparing two in-place strategies by number of writes |
| 31 | Container With Most Water | Intermediate | Discarding the shorter wall |
| 32 | Pair With a Given Difference | Intermediate | Same-direction pointers on sorted data |
| 33 | Count Pairs Below a Limit | Intermediate | Counting many pairs with one comparison |
| 34 | Unique Pairs With a Target Sum | Intermediate | Skipping duplicates after a hit |
| 35 | Backspace String Compare | Intermediate | Comparing from the right with skip counters |
| 36 | Remove Duplicates Allowing Two | Intermediate | Writer compares with the slot two behind |
| 37 | Sort Colors | Intermediate | Three pointers in one pass |
| 38 | Merge Into the First Array | Intermediate | Merging from the back into spare room |
| 39 | Sort Array by Parity Positions | Intermediate | Two writers stepping by two |
| 40 | Rotate Array Using Reversals | Intermediate | Three reversals with converging pointers |
| 41 | Three Sum | Medium | Anchor plus pair with duplicate handling |
| 42 | Three Sum Closest | Medium | Anchor plus pair with a best-so-far |
| 43 | Count Valid Triangles | Medium | Fixing the longest side and counting ranges |
| 44 | Trapping Rain Water | Medium | Moving the lower side with running maxima |
| 45 | Shortest Subarray to Sort | Medium | Finding the first and last misplaced positions |
| 46 | Boats to Save People | Medium | Pairing the lightest with the heaviest |
| 47 | K Closest Elements in a Sorted Array | Medium | Shrinking from both ends |
| 48 | Duplicate Zeros In Place | Medium | Writing from the back with two pointers |
| 49 | Longest Palindromic Substring | Medium | Expanding pointers outward from each centre |
| 50 | Four Sum | Medium | Two anchors plus a converging pair |

## Problems

### Problem 01: Reverse an Array In Place

- **Difficulty:** Beginner
- **Concepts:** opposite-end pointers, swapping with a temporary variable, in-place change
- **Problem description:** Write `reverseInPlace(items)` so that the order of the elements in the array it receives is reversed: the first element becomes the last, the second becomes the second-to-last, and so on. Change the array itself instead of building a second one, and do not use the built-in `reverse()` method. This is the simplest use of two pointers: one pointer at each end, swapping and walking toward the middle.
- **Input:** `items`, an array of any values.
- **Output:** Nothing is returned. The array `items` is reversed after the call.
- **Constraints:** `0 <= items.length <= 1000`. Use O(1) extra memory (a few variables, no second array).
- **Example:**

  ```text
  Input:  items = [1, 2, 3, 4, 5]
  After:  items = [5, 4, 3, 2, 1]
  Input:  items = [7, 8]
  After:  items = [8, 7]
  Input:  items = []
  After:  items = []
  ```

- **Explanation:** For `[1, 2, 3, 4, 5]` the first swap exchanges `1` and `5`. The second swap exchanges `2` and `4`. The pointers have now met on the `3`, which is already in the right place because it is exactly in the middle. An empty array has nothing to swap.
- **Hints:**
  - **Hint 1:** Where must the first element end up? Where must the last element end up? What if you swapped just those two?
  - **Hint 2:** Keep two index variables, one starting at `0` and one at `items.length - 1`. A swap needs a temporary variable to hold one value while the other is copied over it.
  - **Hint 3:** Loop while `left < right`. Inside the loop swap `items[left]` and `items[right]`, then move `left` one step right and `right` one step left. Stop when the pointers meet or cross, because the middle element (or an empty gap) needs no swap.
- **Starter code:**

  ```js
  function reverseInPlace(items) {
    // TODO: swap the two ends, then move both pointers inward
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Exact Palindrome Check

- **Difficulty:** Beginner
- **Concepts:** opposite-end pointers on a string, early `return`, loop condition `left < right`
- **Problem description:** A **palindrome** reads the same from the left and from the right. Write `isExactPalindrome(text)` that returns `true` when `text` is a palindrome and `false` otherwise. "Exact" means that every character counts: capital letters differ from small letters, and spaces and punctuation are ordinary characters.
- **Input:** `text`, a string.
- **Output:** A boolean.
- **Constraints:** `0 <= text.length <= 10000`. Do not build a reversed copy of the string; compare characters using two indexes.
- **Example:**

  ```text
  Input:  isExactPalindrome('level')
  Output: true
  Input:  isExactPalindrome('Level')
  Output: false
  Input:  isExactPalindrome('abca')
  Output: false
  Input:  isExactPalindrome('')
  Output: true
  ```

- **Explanation:** In `'level'` the outer letters `l` and `l` match, then `e` and `e` match, and `v` sits alone in the middle. In `'Level'` the first letter is a capital `L` and the last is a small `l`, which are different characters. In `'abca'` the outer `a` letters match but `b` and `c` do not. An empty string has no mismatching pair, so it counts as a palindrome.
- **Hints:**
  - **Hint 1:** Put a finger on the first character and another on the last. If those two differ, you already know the answer.
  - **Hint 2:** If they match, move both fingers one step toward each other and compare the next pair. You can read a character with `text[index]`.
  - **Hint 3:** `left = 0`, `right = text.length - 1`. While `left < right`: if `text[left] !== text[right]` return `false`; otherwise `left += 1` and `right -= 1`. If the loop ends without a mismatch, return `true`.
- **Starter code:**

  ```js
  function isExactPalindrome(text) {
    // TODO: compare text[left] with text[right], moving the pointers inward
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Pair Sum in Descending Order

- **Difficulty:** Beginner
- **Concepts:** opposite-end pointers, deciding which pointer to move, sorted order
- **Problem description:** The lesson's pair search assumes numbers sorted from **smallest to largest**. Here the list is sorted from **largest to smallest**, as on a leaderboard. Write `hasPairInDescending(descendingNumbers, target)` that returns `true` if two different positions hold numbers that add up to `target`, and `false` otherwise. The pointers start in the same places as before, but think carefully about which pointer must move when the sum is too big and when it is too small.
- **Input:** `descendingNumbers`, an array of numbers sorted from largest to smallest (equal numbers may repeat); `target`, a number.
- **Output:** A boolean.
- **Constraints:** `0 <= descendingNumbers.length <= 10000`. The two numbers must come from two different positions.
- **Example:**

  ```text
  Input:  hasPairInDescending([20, 15, 11, 8, 5, 2], 19)
  Output: true
  Input:  hasPairInDescending([20, 15, 11, 8, 5, 2], 4)
  Output: false
  Input:  hasPairInDescending([9, 9], 18)
  Output: true
  Input:  hasPairInDescending([5], 10)
  Output: false
  ```

- **Explanation:** In the first example `11 + 8 = 19` uses two different positions. No two numbers add up to 4 (the smallest possible sum is `5 + 2 = 7`). In the third example the number 9 appears twice, at two different positions, so `9 + 9` is allowed. A single number cannot form a pair.
- **Hints:**
  - **Hint 1:** In a descending list, which end holds the biggest number? Which end holds the smallest?
  - **Hint 2:** If the current sum is **too big**, you need a smaller number. The biggest number sits at the left end, so shrinking the sum means moving the pointer that sits on the big values.
  - **Hint 3:** `left = 0`, `right = length - 1`, loop while `left < right`. If the sum equals the target return `true`. If the sum is bigger than the target move `left` forward. Otherwise move `right` backward. Return `false` when the loop ends.
- **Starter code:**

  ```js
  function hasPairInDescending(descendingNumbers, target) {
    // TODO: converge from both ends, remembering that the biggest value is on the left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Count Matching Outer Layers

- **Difficulty:** Beginner
- **Concepts:** opposite-end pointers, counting, stopping at the first mismatch
- **Problem description:** Picture a string as an onion. **Layer 1** is the first and the last character, **layer 2** is the second and the second-to-last character, and so on toward the centre. A layer **matches** when its two characters are equal. Write `countMatchingLayers(text)` that returns how many layers match, counting from the outside, **stopping at the first layer that does not match**. A single character left alone in the middle of an odd-length string is not a layer, because a layer needs two characters.
- **Input:** `text`, a string.
- **Output:** A non-negative integer.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  countMatchingLayers('abcba')
  Output: 2
  Input:  countMatchingLayers('abcxa')
  Output: 1
  Input:  countMatchingLayers('xy')
  Output: 0
  Input:  countMatchingLayers('')
  Output: 0
  ```

- **Explanation:** In `'abcba'` layer 1 is `a` and `a` (match), layer 2 is `b` and `b` (match), and `c` is alone in the middle, so the answer is 2. In `'abcxa'` layer 1 matches but layer 2 is `b` and `x`, so counting stops at 1. In `'xy'` layer 1 does not match, so the answer is 0.
- **Hints:**
  - **Hint 1:** This is the palindrome walk from Problem 02, but instead of returning at a mismatch you want to know how far you got.
  - **Hint 2:** Keep a counter. Each time the two characters match, add one to the counter and move both pointers inward.
  - **Hint 3:** `while (left < right && text[left] === text[right])`: increase the counter and move both pointers. When the loop stops (mismatch or pointers met), return the counter.
- **Starter code:**

  ```js
  function countMatchingLayers(text) {
    // TODO: walk both pointers inward while the characters match, counting layers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Merge Two Scoreboards

- **Difficulty:** Beginner
- **Concepts:** one pointer per list, merge, tie rule, leftovers, objects in arrays
- **Problem description:** Two game servers each keep a scoreboard. Each scoreboard is an array of player objects like `{ name: 'Ana', score: 10 }`, sorted by `score` from lowest to highest. Write `mergeScoreboards(first, second)` that returns a **new** array containing every player from both boards, still sorted from lowest to highest score. If two players have the **same score**, the one from `first` must come before the one from `second`. Do not change `first` or `second`.
- **Input:** `first` and `second`, arrays of objects with a `name` string and a `score` number, each sorted by `score` ascending.
- **Output:** A new array of the same player objects, sorted by `score` ascending, with ties favouring `first`.
- **Constraints:** `0 <= first.length, second.length <= 5000`. Do not call `sort`; use one pointer per list.
- **Example:** (in the examples a player is written as `Name score` to save space; each one stands for an object)

  ```text
  Input:  first  = [Ana 10, Bo 30]
          second = [Cy 10, Di 20]
  Output: [Ana 10, Cy 10, Di 20, Bo 30]
  Input:  first  = []
          second = [Eve 5]
  Output: [Eve 5]
  ```

- **Explanation:** `Ana 10` and `Cy 10` tie, and `Ana` is from `first`, so `Ana` comes out first. Then `Cy` (10) is smaller than `Bo` (30), then `Di` (20) is smaller than `Bo`. When `second` runs out, `Bo` is copied from the leftovers of `first`.
- **Hints:**
  - **Hint 1:** Think of two queues. At each step only the player at the **front** of each queue matters.
  - **Hint 2:** Compare `first[i].score` with `second[j].score`. Take from `first` when its score is less than **or equal to** the other, otherwise take from `second`. Advance only the pointer that gave the player.
  - **Hint 3:** Loop while both pointers are inside their lists. Afterwards copy whatever remains of `first`, then whatever remains of `second` (only one of the two has anything left).
- **Starter code:**

  ```js
  function mergeScoreboards(first, second) {
    // TODO: merge with one pointer per list; on a tie take the player from first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Move Zeros to the End

- **Difficulty:** Beginner
- **Concepts:** reader and writer, stable filtering, filling the tail
- **Problem description:** Write `moveZerosToEnd(numbers)` that moves every `0` in the array to the end while keeping the other numbers in the **same relative order**. Change the array itself. Do not create a second array of the same size. Use a **reader** pointer that looks at every number and a **writer** pointer that marks where the next non-zero number belongs.
- **Input:** `numbers`, an array of integers.
- **Output:** Nothing is returned. The array `numbers` is rearranged in place.
- **Constraints:** `0 <= numbers.length <= 10000`. Extra memory must be O(1).
- **Example:**

  ```text
  Input:  numbers = [0, 1, 0, 3, 12]
  After:  numbers = [1, 3, 12, 0, 0]
  Input:  numbers = [4, 5]
  After:  numbers = [4, 5]
  Input:  numbers = [0, 0]
  After:  numbers = [0, 0]
  ```

- **Explanation:** The non-zero numbers `1, 3, 12` keep their order and move to the front. Two zeros are left over, so two zeros fill the last two slots.
- **Hints:**
  - **Hint 1:** First forget the zeros at the end. How would you collect the non-zero numbers at the front, in order, using one extra index?
  - **Hint 2:** The writer index starts at 0. Each time the reader finds a non-zero number, copy it to `numbers[writeIndex]` and move the writer forward.
  - **Hint 3:** After the reading loop, `writeIndex` is the count of non-zero numbers. Run a second loop from `writeIndex` to the end and set each slot to `0`.
- **Starter code:**

  ```js
  function moveZerosToEnd(numbers) {
    // TODO: copy non-zero numbers forward with a writer, then fill the rest with zeros
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Remove a Value In Place

- **Difficulty:** Beginner
- **Concepts:** reader and writer, returning the new length, the "front part is the answer" idea
- **Problem description:** Write `removeValueInPlace(numbers, value)` that removes every occurrence of `value` from the array **in place**, keeping the other numbers in their original order. Return how many numbers remain. The first `k` slots of the array (where `k` is the returned count) must hold the remaining numbers. What the slots after `k` contain does **not** matter. Do not use `filter`, `splice` or a second array.
- **Input:** `numbers`, an array of integers; `value`, the integer to remove.
- **Output:** The count `k` of numbers that remain. The array is changed in place.
- **Constraints:** `0 <= numbers.length <= 10000`. Extra memory must be O(1).
- **Example:**

  ```text
  Input:  numbers = [3, 2, 2, 3], value = 3
  Output: 2   (the first 2 slots hold [2, 2])
  Input:  numbers = [0, 1, 2, 2, 3, 0, 4, 2], value = 2
  Output: 5   (the first 5 slots hold [0, 1, 3, 0, 4])
  Input:  numbers = [], value = 5
  Output: 0
  ```

- **Explanation:** In the first example both `3` values are dropped and the two `2` values move to the front. In the second example `2` appears three times, so `8 - 3 = 5` numbers remain, in their original order: `0, 1, 3, 0, 4`.
- **Hints:**
  - **Hint 1:** Decide what the loop should do with a number that equals `value`, and what it should do with every other number.
  - **Hint 2:** Use a reader that visits every number and a writer that only moves when a number is kept. Copy kept numbers to `numbers[writeIndex]`.
  - **Hint 3:** `writeIndex = 0`. For each `readIndex`: if `numbers[readIndex] !== value`, store it at `numbers[writeIndex]` and add one to `writeIndex`. Return `writeIndex`.
- **Starter code:**

  ```js
  function removeValueInPlace(numbers, value) {
    // TODO: keep every number that is not value, then return how many were kept
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Is It a Subsequence

- **Difficulty:** Beginner
- **Concepts:** one pointer per sequence, advancing a pointer only on a match
- **Problem description:** A string `small` is a **subsequence** of `big` if you can get `small` by deleting zero or more characters from `big` **without changing the order of the rest**. For example `'ace'` is a subsequence of `'abcde'` (delete `b` and `d`), but `'aec'` is not (the `c` comes before the `e` in `big`). Write `isSubsequence(small, big)` that returns `true` or `false`.
- **Input:** `small` and `big`, two strings.
- **Output:** A boolean.
- **Constraints:** `0 <= small.length, big.length <= 100000`. The empty string is a subsequence of every string.
- **Example:**

  ```text
  Input:  isSubsequence('ace', 'abcde')
  Output: true
  Input:  isSubsequence('aec', 'abcde')
  Output: false
  Input:  isSubsequence('', 'abc')
  Output: true
  Input:  isSubsequence('abc', '')
  Output: false
  ```

- **Explanation:** For `'ace'` inside `'abcde'`, `a` is at position 0, `c` is at position 2 and `e` is at position 4, in increasing order. For `'aec'` the letter `e` is found at position 4, but then there is no `c` after it.
- **Hints:**
  - **Hint 1:** Use one finger on `big` that always moves forward, and one finger on `small` that marks the next letter you are still looking for.
  - **Hint 2:** When the letter in `big` equals the letter you are looking for, you have found it: move the finger on `small` forward. Otherwise leave that finger where it is.
  - **Hint 3:** Loop over every position of `big`. After the loop, `small` is a subsequence exactly when the finger on `small` has reached `small.length`.
- **Starter code:**

  ```js
  function isSubsequence(small, big) {
    // TODO: walk through big, advancing a pointer on small whenever a letter matches
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Merge Strings Alternately

- **Difficulty:** Beginner
- **Concepts:** one pointer per string, leftover tails, building a result
- **Problem description:** Write `mergeAlternately(first, second)` that builds a new string by taking letters alternately: one from `first`, then one from `second`, then the next from `first`, and so on, starting with `first`. When one string runs out, append all the remaining letters of the other string.
- **Input:** `first` and `second`, two strings.
- **Output:** The merged string.
- **Constraints:** `0 <= first.length, second.length <= 10000`.
- **Example:**

  ```text
  Input:  mergeAlternately('abc', 'pqr')
  Output: 'apbqcr'
  Input:  mergeAlternately('ab', 'pqrs')
  Output: 'apbqrs'
  Input:  mergeAlternately('abcd', 'pq')
  Output: 'apbqcd'
  Input:  mergeAlternately('', 'xy')
  Output: 'xy'
  ```

- **Explanation:** In the second example the letters alternate while both strings have letters: `a`, `p`, `b`, `q`. Then `first` is used up and the leftover `rs` of `second` is appended unchanged.
- **Hints:**
  - **Hint 1:** Imagine two stacks of cards. You deal one card from each stack in turn, until a stack is empty.
  - **Hint 2:** Keep one index per string. While both indexes are inside their strings, take a letter from each. Then handle what remains.
  - **Hint 3:** After the alternating loop, at most one string still has letters. Add the rest of `first` (from `firstIndex`) and the rest of `second` (from `secondIndex`) using two small loops. Collect the pieces in an array and `join('')` at the end.
- **Starter code:**

  ```js
  function mergeAlternately(first, second) {
    // TODO: alternate letters with two indexes, then append the leftover tail
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Pair Up the Ends

- **Difficulty:** Beginner
- **Concepts:** opposite-end pointers, odd-length middle, building a result array
- **Problem description:** Write `pairUpEnds(numbers)` that adds the first number to the last, the second number to the second-to-last, and so on toward the middle, and returns the sums in a **new** array (outermost pair first). If the array has an odd length, the single middle number has no partner, so it is added to the result as it is, last.
- **Input:** `numbers`, an array of numbers.
- **Output:** A new array of sums.
- **Constraints:** `0 <= numbers.length <= 10000`. Do not change `numbers`.
- **Example:**

  ```text
  Input:  pairUpEnds([1, 2, 3, 4, 5])
  Output: [6, 6, 3]
  Input:  pairUpEnds([1, 2, 3, 4])
  Output: [5, 5]
  Input:  pairUpEnds([7])
  Output: [7]
  Input:  pairUpEnds([])
  Output: []
  ```

- **Explanation:** For `[1, 2, 3, 4, 5]` the pairs are `1 + 5 = 6` and `2 + 4 = 6`. The number `3` has no partner and is added as it is. For an even length such as `[1, 2, 3, 4]` every number has a partner.
- **Hints:**
  - **Hint 1:** Use the same two pointers as in the reverse problem, but instead of swapping, add the two numbers and store the sum.
  - **Hint 2:** The loop `while (left < right)` handles every full pair. Think about where the pointers are after the loop ends when the length is odd.
  - **Hint 3:** After the loop, if `left === right` the pointers stand on the same middle element. Push that element on its own.
- **Starter code:**

  ```js
  function pairUpEnds(numbers) {
    // TODO: add numbers[left] and numbers[right] while left < right, then handle the middle
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Fix the Pair Hunter

- **Difficulty:** Beginner
- **Concepts:** debugging a pointer loop, moving only the pointer that the comparison justifies, 1-based positions
- **Problem description:** A classmate wrote `pairHunter(sortedNumbers, target)`. It should find two different numbers in an ascending sorted array that add up to `target`, and return their **1-based positions** `[i, j]` with `i < j` (the first number is position 1, not position 0). If there is no such pair it returns an empty array `[]`. The starter code below finds some pairs but misses others. The bug: after every check that is not a match, it moves **both** pointers, so it can jump over the real answer. Fix the code so that exactly one pointer moves, chosen by comparing the sum with the target.
- **Input:** `sortedNumbers`, an array of numbers sorted from smallest to largest; `target`, a number.
- **Output:** An array `[i, j]` of 1-based positions, or `[]`.
- **Constraints:** `0 <= sortedNumbers.length <= 10000`. At most one answer needs to be returned; any valid pair is accepted when several exist (the tests use inputs with one pair).
- **Example:**

  ```text
  Input:  pairHunter([2, 7, 11, 15], 9)
  Output: [1, 2]
  Input:  pairHunter([1, 3, 4, 8], 12)
  Output: [3, 4]
  Input:  pairHunter([1, 2, 3], 7)
  Output: []
  Input:  pairHunter([5], 5)
  Output: []
  ```

- **Explanation:** In the first example `2 + 7 = 9` at 1-based positions 1 and 2. The buggy code checks `2 + 15 = 17`, then moves both pointers and checks `7 + 11 = 18`, then the pointers cross and it gives up, never looking at the pair `2 + 7`. In the second example `4 + 8 = 12` sit at positions 3 and 4.
- **Hints:**
  - **Hint 1:** Run the starter code by hand on the first example. At which step does it throw away something it still needed?
  - **Hint 2:** When the sum is too small you only want a **bigger** number, which lives on the right of `left`. When the sum is too big you only want a **smaller** number. Each case should move one pointer, not two.
  - **Hint 3:** After checking for equality: `if (sum < target) left += 1; else right -= 1;`. Remember to return 1-based positions, `left + 1` and `right + 1`.
- **Starter code:**

  ```js
  function pairHunter(sortedNumbers, target) {
    let left = 0;
    let right = sortedNumbers.length - 1;
    while (left < right) {
      const sum = sortedNumbers[left] + sortedNumbers[right];
      if (sum === target) {
        return [left + 1, right + 1];
      }
      // TODO: this version moves BOTH pointers after every check. Move only the right one.
      left += 1;
      right -= 1;
    }
    return [];
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Squash Runs of Zeros

- **Difficulty:** Beginner
- **Concepts:** reader and writer, comparing with the last **written** value, in-place compaction
- **Problem description:** An array of numbers contains runs of consecutive zeros, such as `0, 0, 0`. Write `squashZeroRuns(numbers)` that replaces every run of two or more consecutive zeros by a single zero, **in place**, keeping every other number (even repeated ones) exactly as it is and in the same order. Return the new length `k`. The first `k` slots must hold the result; the slots after `k` do not matter.
- **Input:** `numbers`, an array of integers.
- **Output:** The new length `k`. The array is changed in place.
- **Constraints:** `0 <= numbers.length <= 10000`. Extra memory must be O(1).
- **Example:**

  ```text
  Input:  numbers = [0, 0, 1, 0, 0, 0, 2, 0]
  Output: 5   (the first 5 slots hold [0, 1, 0, 2, 0])
  Input:  numbers = [5, 5, 0, 0]
  Output: 3   (the first 3 slots hold [5, 5, 0])
  Input:  numbers = [0, 0, 0]
  Output: 1   (the first slot holds [0])
  Input:  numbers = []
  Output: 0
  ```

- **Explanation:** In the first example the runs `0, 0` and `0, 0, 0` each shrink to one zero, and the single zeros stay. In the second example the two fives are **not** removed, because only zeros are squashed.
- **Hints:**
  - **Hint 1:** This is a filter, so a reader and a writer fit. Decide when the reader's number must be skipped.
  - **Hint 2:** A zero must be skipped exactly when the number you wrote most recently is also a zero. That number sits at `numbers[writeIndex - 1]`, but only if `writeIndex` is at least 1.
  - **Hint 3:** For each `readIndex`: `const isRepeatedZero = numbers[readIndex] === 0 && writeIndex > 0 && numbers[writeIndex - 1] === 0`. If it is not a repeated zero, copy it to `numbers[writeIndex]` and move the writer. Return `writeIndex`.
- **Starter code:**

  ```js
  function squashZeroRuns(numbers) {
    // TODO: keep a number unless it is a zero that follows a zero you already wrote
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Trim Both Ends by Hand

- **Difficulty:** Beginner
- **Concepts:** two pointers moving independently inward, `slice`, loop conditions with `<=`
- **Problem description:** Write `trimByHand(text)` that returns `text` without the space characters (`' '`) at its beginning and at its end. Spaces in the middle stay. Do not use the built-in `trim()`. Use a `left` pointer that skips spaces from the start and a `right` pointer that skips spaces from the end, then return the part between them.
- **Input:** `text`, a string. Only the space character `' '` counts as whitespace.
- **Output:** The trimmed string.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  trimByHand('  hello world  ')
  Output: 'hello world'
  Input:  trimByHand('a')
  Output: 'a'
  Input:  trimByHand('     ')
  Output: ''
  Input:  trimByHand('')
  Output: ''
  ```

- **Explanation:** The two leading spaces and two trailing spaces are dropped, and the single space between the words stays. A text made only of spaces is trimmed to nothing.
- **Hints:**
  - **Hint 1:** The two pointers do not move together this time. Each one has its own job: one eats spaces from the left, the other from the right.
  - **Hint 2:** Move `left` forward while the character at `left` is a space. Then move `right` backward while the character at `right` is a space. Be careful not to let the pointers cross when the whole text is spaces.
  - **Hint 3:** `while (left <= right && text[left] === ' ') left += 1;` then `while (right >= left && text[right] === ' ') right -= 1;`. Return `text.slice(left, right + 1)`.
- **Starter code:**

  ```js
  function trimByHand(text) {
    // TODO: skip spaces from both ends, then return the part in between
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Reverse Only the Letters

- **Difficulty:** Beginner
- **Concepts:** opposite-end pointers with skipping, strings as arrays of characters
- **Problem description:** Write `reverseLettersOnly(text)` that reverses the order of the English letters (`a` to `z` and `A` to `Z`) in `text`, while every other character (digits, dashes, spaces and so on) stays at **its original position**. Strings cannot be changed in place in JavaScript, so split the text into an array of characters, work on that array, and join it back at the end.
- **Input:** `text`, a string of ASCII characters.
- **Output:** The new string.
- **Constraints:** `0 <= text.length <= 10000`. Only ASCII characters appear.
- **Example:**

  ```text
  Input:  reverseLettersOnly('ab-cd')
  Output: 'dc-ba'
  Input:  reverseLettersOnly('a-bC-dEf-ghIj')
  Output: 'j-Ih-gfE-dCba'
  Input:  reverseLettersOnly('123')
  Output: '123'
  Input:  reverseLettersOnly('')
  Output: ''
  ```

- **Explanation:** In `'ab-cd'` the letters `a, b, c, d` become `d, c, b, a`, but the dash stays in position 2. A text with no letters is returned unchanged.
- **Hints:**
  - **Hint 1:** This is the reverse-in-place walk from Problem 01 with one extra rule: a pointer may only swap when it stands on a letter.
  - **Hint 2:** If the character at `left` is not a letter, move `left` alone. Else if the character at `right` is not a letter, move `right` alone. Otherwise both are letters: swap them and move both.
  - **Hint 3:** Write a small helper `isAsciiLetter(character)` that lowercases the character and checks it is between `'a'` and `'z'`. Use `text.split('')` at the start and `characters.join('')` at the end.
- **Starter code:**

  ```js
  function reverseLettersOnly(text) {
    // TODO: split into characters, swap letters from both ends, skip everything else
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Separate Evens and Odds

- **Difficulty:** Beginner
- **Concepts:** partitioning, opposite-end pointers, swapping, `%` with negative numbers
- **Problem description:** Write `separateEvensOdds(numbers)` that rearranges the array **in place** so that every even number comes before every odd number. The order inside the even group and inside the odd group does not matter, so the tests only check that no odd number appears before an even number and that you did not lose or change any number. Use two pointers from opposite ends and swaps. Watch out for negative numbers: in JavaScript `-3 % 2` is `-1`, not `1`.
- **Input:** `numbers`, an array of integers (negative numbers and zero are possible).
- **Output:** Nothing is returned. The array is rearranged in place.
- **Constraints:** `0 <= numbers.length <= 10000`. Extra memory must be O(1).
- **Example:**

  ```text
  Input:  numbers = [3, 1, 2, 4]
  After:  numbers = [4, 2, 1, 3]   (one valid result; [2, 4, 3, 1] is also valid)
  Input:  numbers = [2, 4]
  After:  numbers = [2, 4]
  Input:  numbers = []
  After:  numbers = []
  ```

- **Explanation:** In the first example the odd `3` at the left and the even `4` at the right are swapped, then the odd `1` and the even `2` are swapped. Evens `4, 2` are now first and odds `1, 3` are last.
- **Hints:**
  - **Hint 1:** Think of two sorting boxes: evens belong on the left, odds on the right. Each pointer looks for a number that is in the wrong box.
  - **Hint 2:** If `numbers[left]` is even it is already in the right place, so move `left`. If `numbers[right]` is odd it is already in the right place, so move `right`. If neither case applies, the left number is odd and the right number is even: they are both misplaced.
  - **Hint 3:** Swap the two misplaced numbers, then move both pointers. Test evenness with `number % 2 === 0` and oddness with `number % 2 !== 0`, which also works for negatives.
- **Starter code:**

  ```js
  function separateEvensOdds(numbers) {
    // TODO: skip numbers already in place, swap the misplaced pair, move inward
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Minimum Changes to Make a Palindrome

- **Difficulty:** Beginner
- **Concepts:** opposite-end pointers, counting mismatched pairs, reasoning about a minimum
- **Problem description:** You may **replace** any single character of a string with any other character. Write `minChangesForPalindrome(text)` that returns the smallest number of replacements needed to turn `text` into a palindrome. Do not build the palindrome, only count. Think about what one replacement can fix: it changes one character, so it can fix at most one mirrored pair.
- **Input:** `text`, a string.
- **Output:** A non-negative integer.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  minChangesForPalindrome('abcd')
  Output: 2
  Input:  minChangesForPalindrome('abca')
  Output: 1
  Input:  minChangesForPalindrome('racecar')
  Output: 0
  Input:  minChangesForPalindrome('')
  Output: 0
  ```

- **Explanation:** In `'abcd'` the pairs are `(a, d)` and `(b, c)`, and both pairs mismatch. Each needs one replacement, so the answer is 2. In `'abca'` the pair `(a, a)` matches and `(b, c)` mismatches, so one replacement is enough.
- **Hints:**
  - **Hint 1:** Compare the pairs from the outside in. Which pairs need fixing?
  - **Hint 2:** A matching pair needs nothing. A mismatching pair needs exactly one replacement (change either character to equal the other). Replacing a character affects only its own pair.
  - **Hint 3:** Walk `left` and `right` inward while `left < right`. Add one to a counter whenever `text[left] !== text[right]`. Unlike Problem 04, do **not** stop at the first mismatch.
- **Starter code:**

  ```js
  function minChangesForPalindrome(text) {
    // TODO: count the mismatched mirror pairs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Mirror Arrays

- **Difficulty:** Beginner
- **Concepts:** pointers moving in opposite directions over two arrays, checking equal lengths
- **Problem description:** Two arrays are **mirror images** if the second one is the first one written backwards. Write `areMirrorImages(first, second)` that returns `true` when `second` is the reverse of `first`. Do not create a reversed copy and do not call `reverse()`. Instead, walk one pointer from the start of `first` and another from the **end** of `second`, comparing the two values they point at.
- **Input:** `first` and `second`, arrays of numbers.
- **Output:** A boolean.
- **Constraints:** `0 <= first.length, second.length <= 10000`.
- **Example:**

  ```text
  Input:  areMirrorImages([1, 2, 3], [3, 2, 1])
  Output: true
  Input:  areMirrorImages([1, 2, 3], [1, 2, 3])
  Output: false
  Input:  areMirrorImages([1, 2], [2, 1, 0])
  Output: false
  Input:  areMirrorImages([], [])
  Output: true
  ```

- **Explanation:** In the first example `1` (start of `first`) matches `1` (end of `second`), then `2` matches `2`, then `3` matches `3`. In the third example the lengths differ, so they cannot be mirrors.
- **Hints:**
  - **Hint 1:** First decide what the lengths must satisfy before any comparing happens.
  - **Hint 2:** `firstIndex` starts at `0` and goes up. `secondIndex` starts at `second.length - 1` and goes down. They move at the same time.
  - **Hint 3:** After the length check, loop while `firstIndex < first.length`. If `first[firstIndex] !== second[secondIndex]` return `false`. Otherwise `firstIndex += 1` and `secondIndex -= 1`. Return `true` after the loop.
- **Starter code:**

  ```js
  function areMirrorImages(first, second) {
    // TODO: check the lengths, then compare first from the front with second from the back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Compare Text Ignoring Spaces

- **Difficulty:** Beginner
- **Concepts:** one pointer per string, skipping characters, avoiding extra copies
- **Problem description:** Write `sameIgnoringSpaces(first, second)` that returns `true` when the two strings are equal after **all space characters** (`' '`) are removed from both. Do not build cleaned-up copies of the strings. Use one pointer per string: each pointer skips spaces, and then the two characters they stand on are compared.
- **Input:** `first` and `second`, two strings.
- **Output:** A boolean.
- **Constraints:** `0 <= first.length, second.length <= 10000`. Only the space character `' '` is ignored.
- **Example:**

  ```text
  Input:  sameIgnoringSpaces('a b c', 'abc')
  Output: true
  Input:  sameIgnoringSpaces('he llo', 'hell o')
  Output: true
  Input:  sameIgnoringSpaces('ab', 'a b c')
  Output: false
  Input:  sameIgnoringSpaces('', '   ')
  Output: true
  ```

- **Explanation:** `'a b c'` without spaces is `'abc'`. `'he llo'` and `'hell o'` both become `'hello'`. In the third example `'ab'` runs out while `'a b c'` still has the letter `c`. A string of only spaces is the same as the empty string.
- **Hints:**
  - **Hint 1:** Imagine two readers reading aloud, each skipping the spaces. At every step they must say the same letter.
  - **Hint 2:** On each round, first move each pointer past its spaces. Then there are three cases: both strings finished, only one finished, or both stand on a letter.
  - **Hint 3:** Loop while either pointer is still inside its string. After skipping, if one pointer is at its end return whether **both** are at their ends. Otherwise compare the two letters: different means `false`, equal means advance both pointers.
- **Starter code:**

  ```js
  function sameIgnoringSpaces(first, second) {
    // TODO: skip spaces in each string, then compare the letters the pointers stand on
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Trace the Pointer Path

- **Difficulty:** Beginner
- **Concepts:** recording pointer positions, predicting before coding, the n - 1 step bound
- **Problem description:** Write `tracePairSearch(sortedNumbers, target)` that runs the usual opposite-end pair search on an ascending sorted array and returns the **path** the pointers took: an array that contains one `[left, right]` entry for every sum that was checked, in order. If the sum equals the target, that final check is the last entry in the path and the search stops. If there is no pair, the path ends after the last check. **Before you code,** predict the path for the second example below on paper, and predict how many entries a path can have at most for an array of 6 numbers.
- **Input:** `sortedNumbers`, an array of numbers sorted ascending; `target`, a number.
- **Output:** An array of `[left, right]` pairs.
- **Constraints:** `0 <= sortedNumbers.length <= 10000`.
- **Example:**

  ```text
  Input:  tracePairSearch([2, 3, 7, 10, 12, 18], 20)
  Output: [[0, 5]]
  Input:  tracePairSearch([2, 3, 7, 10, 12, 18], 17)
  Output: [[0, 5], [0, 4], [1, 4], [2, 4], [2, 3]]
  Input:  tracePairSearch([2, 3, 7, 10, 12, 18], 100)
  Output: [[0, 5], [1, 5], [2, 5], [3, 5], [4, 5]]
  Input:  tracePairSearch([5], 5)
  Output: []
  ```

- **Explanation:** For target 17: `2 + 18 = 20` is too big (move right), `2 + 12 = 14` is too small (move left), `3 + 12 = 15` is too small, `7 + 12 = 19` is too big (move right), and `7 + 10 = 17` matches. For target 100 every sum is too small, so only `left` moves, and the path has 5 entries, which is `n - 1`.
- **Hints:**
  - **Hint 1:** Write the plain pair search first. Where in the loop does one check happen?
  - **Hint 2:** Create an empty array named `path`. At the very start of each pass of the loop, before looking at the sum, push `[left, right]`.
  - **Hint 3:** Use the normal rules: equal returns the path, sum too small moves `left`, otherwise moves `right`. After the loop, return the path. A path can have at most `n - 1` entries because every check moves one pointer one step and the pointers start `n - 1` apart.
- **Starter code:**

  ```js
  function tracePairSearch(sortedNumbers, target) {
    // TODO: run the pair search and record [left, right] before every sum check
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Ends With Suffix

- **Difficulty:** Beginner
- **Concepts:** pointers walking left from the ends of two strings, length check
- **Problem description:** Write `endsWithSuffix(text, suffix)` that returns `true` when `text` ends with `suffix`, without using the built-in `endsWith`. Put one pointer on the last character of `text` and one on the last character of `suffix`, compare them, and walk both to the left. This right-to-left walk is the same skill used later to compare texts that contain backspaces.
- **Input:** `text` and `suffix`, two strings.
- **Output:** A boolean.
- **Constraints:** `0 <= text.length, suffix.length <= 10000`. Every string ends with the empty string.
- **Example:**

  ```text
  Input:  endsWithSuffix('JavaScript', 'Script')
  Output: true
  Input:  endsWithSuffix('JavaScript', 'script')
  Output: false
  Input:  endsWithSuffix('abc', '')
  Output: true
  Input:  endsWithSuffix('ab', 'xab')
  Output: false
  ```

- **Explanation:** In the first example the last six letters of `'JavaScript'` are `'Script'`. In the second example the capital `S` does not equal the small `s`. In the last example the suffix is longer than the text, so the text cannot end with it.
- **Hints:**
  - **Hint 1:** What must be true about the two lengths before any letters are compared?
  - **Hint 2:** `textIndex` starts at `text.length - 1` and `suffixIndex` starts at `suffix.length - 1`. Both move left on every comparison.
  - **Hint 3:** If `suffix.length > text.length` return `false`. Then, while `suffixIndex >= 0`, return `false` at the first pair of letters that differ; otherwise decrease both indexes. If the loop finishes, return `true`.
- **Starter code:**

  ```js
  function endsWithSuffix(text, suffix) {
    // TODO: compare from the right end of both strings, moving left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Squares of a Sorted Array

- **Difficulty:** Basic
- **Concepts:** opposite-end pointers, filling a result from the back, negative numbers, brute force against pointers
- **Problem description:** You are given numbers sorted from smallest to largest. The list may contain negative numbers. Write `sortedSquares(sortedNumbers)` that returns a **new** array with the square of every number, also sorted from smallest to largest. A first idea is to square everything and sort again. The pointer idea avoids the sort: after squaring, the **largest** value must come from one of the two ends of the input (a big positive number or a big-magnitude negative one), so you can fill the answer from its last slot backward.
- **Input:** `sortedNumbers`, an array of integers sorted ascending (duplicates and negatives allowed).
- **Output:** A new array of squares sorted ascending.
- **Constraints:** `0 <= sortedNumbers.length <= 10000`, `-10000 <= value <= 10000`. Do not change the input.
- **Example:**

  ```text
  Input:  sortedSquares([-4, -1, 0, 3, 10])
  Output: [0, 1, 9, 16, 100]
  Input:  sortedSquares([-7, -3, 2, 3, 11])
  Output: [4, 9, 9, 49, 121]
  Input:  sortedSquares([5])
  Output: [25]
  Input:  sortedSquares([])
  Output: []
  ```

- **Explanation:** In the first example the squares in input order are `16, 1, 0, 9, 100`, which is not sorted because the negative numbers turn into big squares. The largest square, `100`, comes from the right end; the next largest, `16`, comes from the left end; and so on inward.
- **Hints:**
  - **Hint 1:** Where in the sorted input can the number with the biggest square be? Think about both signs.
  - **Hint 2:** Compare the square at the left end with the square at the right end. The bigger one belongs in the last empty slot of the answer.
  - **Hint 3:** Create the result array with `sortedNumbers.length` slots. Fill it from the last index down to index 0. At each slot take the larger square from `left` or `right`, and move that pointer inward.
- **Starter code:**

  ```js
  function sortedSquares(sortedNumbers) {
    // TODO: brute force first (square, then sort), then improve with two pointers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Closest Pair Sum

- **Difficulty:** Basic
- **Concepts:** opposite-end pointers, tracking a best answer, distance from a target, tie rule
- **Problem description:** You are given numbers sorted ascending and a `target`. Choose two numbers at **different positions** so that their sum is as close to `target` as possible (the smallest absolute difference between the sum and the target). Write `closestPairSum(sortedNumbers, target)` that returns that **sum**. If two different sums are equally close, return the **smaller** sum.
- **Input:** `sortedNumbers`, an array of integers sorted ascending with at least 2 elements; `target`, an integer.
- **Output:** The sum (an integer) closest to `target`.
- **Constraints:** `2 <= sortedNumbers.length <= 5000`.
- **Example:**

  ```text
  Input:  closestPairSum([1, 4, 8, 12], 10)
  Output: 9
  Input:  closestPairSum([-5, -2, 3, 6], 0)
  Output: 1
  Input:  closestPairSum([1, 5, 9], 8)
  Output: 6
  Input:  closestPairSum([2, 5, 9, 14], 28)
  Output: 23
  ```

- **Explanation:** In the first example the possible sums are 5, 9, 13, 12, 16 and 20. The sum 9 is 1 away from 10, which is the closest. In the third example the sums are 6, 10 and 14; both 6 and 10 are 2 away from 8, so the smaller one, 6, is returned. In the last example even the largest pair `9 + 14 = 23` is below 28, and it is the closest.
- **Hints:**
  - **Hint 1:** First write the slow idea: try every pair and remember the best. How many pairs are there?
  - **Hint 2:** With two pointers, each step computes one sum. A sum below the target can only get closer by moving `left`; a sum above can only get closer by moving `right`. Before moving, compare this sum's distance with the best so far.
  - **Hint 3:** Keep `bestSum` and `bestDistance`. After each sum, update them when the distance is smaller, or equal with a smaller sum. If the sum equals the target return it immediately. Otherwise move `left` when the sum is below the target and `right` when it is above.
- **Starter code:**

  ```js
  function closestPairSum(sortedNumbers, target) {
    // TODO: converge from both ends, remembering the closest sum seen so far
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Intersection of Sorted Arrays

- **Difficulty:** Basic
- **Concepts:** one pointer per array, advancing the smaller side, duplicates
- **Problem description:** Two arrays are sorted ascending and may contain repeated values. Write `intersectSorted(first, second)` that returns a new sorted array of the values the two arrays share. A value appears in the result as many times as it appears in **both** arrays (the smaller of its two counts). For example, if `2` appears twice in `first` and three times in `second`, it appears twice in the result. Do not use a hash map or set: both inputs being sorted is enough.
- **Input:** `first` and `second`, arrays of integers sorted ascending.
- **Output:** A new array sorted ascending.
- **Constraints:** `0 <= first.length, second.length <= 10000`.
- **Example:**

  ```text
  Input:  intersectSorted([1, 2, 2, 3, 5], [2, 2, 2, 5, 6])
  Output: [2, 2, 5]
  Input:  intersectSorted([1, 3], [2, 4])
  Output: []
  Input:  intersectSorted([4, 4], [4, 4, 4])
  Output: [4, 4]
  Input:  intersectSorted([], [1])
  Output: []
  ```

- **Explanation:** In the first example `2` appears twice in `first` and three times in `second`, so it is kept twice. `5` appears once in each, so once. The values `1`, `3` and `6` appear in only one array.
- **Hints:**
  - **Hint 1:** Slow idea: for every element of `first`, look through `second` for a match that has not been used yet. How long does that take?
  - **Hint 2:** With two pointers, compare the two front values. If they are equal, keep the value and move **both** pointers. If one is smaller, it can never match anything later in the other array, so move only that pointer.
  - **Hint 3:** Loop while both pointers are inside their arrays. There is no leftover step: once one array is used up nothing more can match.
- **Starter code:**

  ```js
  function intersectSorted(first, second) {
    // TODO: advance the pointer on the smaller value; keep the value when they are equal
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Merge Without Repeats

- **Difficulty:** Basic
- **Concepts:** merging, skipping duplicates, building a sorted union
- **Problem description:** Two arrays are each sorted ascending, and each may contain repeated values. Write `sortedUnion(first, second)` that returns a new array, sorted ascending, containing every distinct value that appears in **either** array exactly once. A simple idea is to join the arrays, sort them and remove repeats. A better idea uses the fact that both arrays are already sorted, so a merge produces the values in order and repeats appear next to each other.
- **Input:** `first` and `second`, arrays of integers sorted ascending.
- **Output:** A new sorted array without repeated values.
- **Constraints:** `0 <= first.length, second.length <= 10000`. Do not change the inputs.
- **Example:**

  ```text
  Input:  sortedUnion([1, 3, 3, 5], [2, 3, 6])
  Output: [1, 2, 3, 5, 6]
  Input:  sortedUnion([1, 1], [1])
  Output: [1]
  Input:  sortedUnion([1, 2], [3, 4])
  Output: [1, 2, 3, 4]
  Input:  sortedUnion([], [])
  Output: []
  ```

- **Explanation:** In the first example `3` appears twice in `first` and once in `second`, but only once in the answer. The values `1`, `2`, `5` and `6` appear once each.
- **Hints:**
  - **Hint 1:** Think about the plain merge from the lesson. In the merged output, where do equal values sit relative to each other?
  - **Hint 2:** Each value you take from the merge is compared with the **last value you already put in the result**. If they are equal, skip it.
  - **Hint 3:** One loop can cover both the main merge and the leftovers: keep going while either pointer is inside its array, and decide which array supplies the next value (the second array supplies it when the first is used up, or when its front value is smaller).
- **Starter code:**

  ```js
  function sortedUnion(first, second) {
    // TODO: merge both arrays but never add a value equal to the last one added
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Palindrome After One Deletion

- **Difficulty:** Basic
- **Concepts:** opposite-end pointers, branching once at the first mismatch, helper functions
- **Problem description:** Write `almostPalindrome(text)` that returns `true` if `text` is already a palindrome, or can become one by deleting **at most one character** (from any position). Otherwise return `false`. Compare exactly: capital and small letters are different. A natural first idea is to try deleting every character and testing each result. The pointer idea runs the ordinary palindrome walk, and at the **first mismatch** it only needs to try two things: delete the left character, or delete the right character.
- **Input:** `text`, a string of lower-case letters.
- **Output:** A boolean.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  almostPalindrome('aba')
  Output: true
  Input:  almostPalindrome('abca')
  Output: true
  Input:  almostPalindrome('abc')
  Output: false
  Input:  almostPalindrome('abcdba')
  Output: true
  ```

- **Explanation:** `'abca'` becomes `'aca'` when `b` is deleted (or `'aba'` when `c` is deleted). `'abc'` cannot be fixed with a single deletion: removing `a` gives `'bc'`, removing `b` gives `'ac'`, removing `c` gives `'ab'`, and none of those is a palindrome. In `'abcdba'` deleting `c` leaves `'abdba'`.
- **Hints:**
  - **Hint 1:** Walk in from both ends as in Problem 02. What do you know at the moment the two characters first differ?
  - **Hint 2:** The deleted character must be one of those two, either the left one or the right one. If neither deletion works, no single deletion works.
  - **Hint 3:** Write a helper `isPalindromeBetween(text, left, right)` that checks only that range of the string. At the first mismatch return `isPalindromeBetween(text, left + 1, right) || isPalindromeBetween(text, left, right - 1)`.
- **Starter code:**

  ```js
  function almostPalindrome(text) {
    // TODO: on the first mismatch, test the two possible deletions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Valid Mountain Array

- **Difficulty:** Basic
- **Concepts:** pointers climbing from both ends, strict comparisons, checking that pointers meet
- **Problem description:** An array of heights is a **mountain** when it has at least 3 elements and there is a peak position `p`, not the first and not the last position, such that the heights **strictly increase** from the start up to `p` and then **strictly decrease** from `p` to the end. A flat step (two equal neighbours) breaks the mountain. Write `isValidMountain(heights)` that returns `true` or `false`. Solve it with two pointers: one climbs uphill from the left end, the other climbs uphill from the right end (that is, it walks backward while the heights keep increasing toward the left). For a real mountain they stop on the same peak.
- **Input:** `heights`, an array of integers.
- **Output:** A boolean.
- **Constraints:** `0 <= heights.length <= 10000`.
- **Example:**

  ```text
  Input:  isValidMountain([0, 3, 2, 1])
  Output: true
  Input:  isValidMountain([0, 2, 3, 4, 5, 2, 1, 0])
  Output: true
  Input:  isValidMountain([3, 5, 5])
  Output: false
  Input:  isValidMountain([2, 1])
  Output: false
  Input:  isValidMountain([1, 2, 3])
  Output: false
  Input:  isValidMountain([3, 2, 1])
  Output: false
  ```

- **Explanation:** `[0, 3, 2, 1]` rises to `3` and then falls. `[3, 5, 5]` has a flat step, so it is not strictly increasing before the peak. `[1, 2, 3]` only rises, so its "peak" is the last position, which is not allowed. `[3, 2, 1]` only falls, so its peak would be the first position.
- **Hints:**
  - **Hint 1:** Imagine walking up the left side of the mountain and, at the same time, up the right side. Where must both walkers end up?
  - **Hint 2:** Move `left` forward while `heights[left] < heights[left + 1]`. Move `right` backward while `heights[right - 1] > heights[right]`. Protect both loops from reading outside the array.
  - **Hint 3:** After both loops it is a valid mountain exactly when `left === right` and that common position is neither the first nor the last index (that is, `left > 0` and `right < heights.length - 1`).
- **Starter code:**

  ```js
  function isValidMountain(heights) {
    // TODO: climb from both ends, then check that the two pointers stopped on the same inner peak
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Long Pressed Name

- **Difficulty:** Basic
- **Concepts:** one pointer per string, repeated letters, run-length comparison, reducing extra space
- **Problem description:** While typing a name, a key can get **long-pressed**, which repeats that letter one or more extra times. Write `isLongPressedName(name, typed)` that returns `true` if `typed` could be the result of typing `name` where some keys (possibly none) were long-pressed. Every letter of `name` must appear in `typed` in the same order, each at least once, and nothing else may appear. A first idea is to split both texts into runs of equal letters and compare the runs. A better idea uses one pointer on each string and no extra lists.
- **Input:** `name` and `typed`, two strings of lower-case letters.
- **Output:** A boolean.
- **Constraints:** `0 <= name.length, typed.length <= 10000`.
- **Example:**

  ```text
  Input:  isLongPressedName('alex', 'aaleex')
  Output: true
  Input:  isLongPressedName('saeed', 'ssaaedd')
  Output: false
  Input:  isLongPressedName('leelee', 'lleeelee')
  Output: true
  Input:  isLongPressedName('abc', 'abcd')
  Output: false
  ```

- **Explanation:** `'aaleex'` is `'alex'` with the `a` and the `e` long-pressed. In `'ssaaedd'` the name needs two `e` letters in a row (`saeed`), but `typed` has only one, so it cannot be a long-press of `saeed`. In the last example `typed` ends with a `d` that is not in the name.
- **Hints:**
  - **Hint 1:** Walk through `typed` one letter at a time. At each letter there are only three possibilities. What are they?
  - **Hint 2:** Keep a pointer `nameIndex` for the next letter you still need from `name`. If the letter in `typed` equals `name[nameIndex]`, that letter is typed normally: advance `nameIndex`. Otherwise it is only allowed when it repeats the previous letter of `typed` (a long press).
  - **Hint 3:** If a letter matches neither case, return `false`. At the end every letter of `name` must have been matched, so return `nameIndex === name.length`.
- **Starter code:**

  ```js
  function isLongPressedName(name, typed) {
    // TODO: match letters of name in order; allow extra repeats of the previous typed letter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Squeeze Extra Spaces

- **Difficulty:** Basic
- **Concepts:** reader and writer with state, in-place editing of a character array, leading and trailing cases
- **Problem description:** You are given an array of single-character strings. Write `squeezeSpaces(characters)` that edits the array **in place** so that its front part holds the same text with (1) no spaces at the beginning, (2) no spaces at the end, and (3) every run of two or more spaces in the middle replaced by a single space. Return the new length `k`. The first `k` slots hold the result; the slots after `k` do not matter. The built-in way (`split`, `filter`, `join`) builds new strings; the in-place way uses a reader and a writer and only a few variables.
- **Input:** `characters`, an array of one-character strings.
- **Output:** The new length `k`. The array is changed in place.
- **Constraints:** `0 <= characters.length <= 10000`. Only the space character `' '` counts as a space.
- **Example:** (the arrays are written as text to save space; `'  hi   you '` stands for `[' ', ' ', 'h', 'i', ' ', ' ', ' ', 'y', 'o', 'u', ' ']`)

  ```text
  Input:  '  hi   you '
  Output: 6   (the first 6 slots spell 'hi you')
  Input:  'a  b'
  Output: 3   (the first 3 slots spell 'a b')
  Input:  '     '
  Output: 0
  Input:  ''
  Output: 0
  ```

- **Explanation:** In the first example the two leading spaces and the trailing space disappear, and the run of three spaces between `hi` and `you` becomes one space. A text of only spaces ends up empty.
- **Hints:**
  - **Hint 1:** Decide which spaces to keep. Which spaces must never be written?
  - **Hint 2:** A letter is always copied. A space is copied only when something has already been written **and** the last written character is not a space. That rule drops leading spaces and shrinks runs.
  - **Hint 3:** After the loop, a single space may have been written at the very end (from a trailing run). If the last written character is a space, reduce `writeIndex` by one.
- **Starter code:**

  ```js
  function squeezeSpaces(characters) {
    // TODO: copy letters; copy a space only after a non-space; drop one trailing space at the end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Sort a Copy, Then Use Pointers

- **Difficulty:** Basic
- **Concepts:** recognising a missing precondition, sorting a copy, stating the cost of sorting
- **Problem description:** The pointer pair search only works on sorted data, but here the numbers come in **any order**. Write `hasPairSumUnsorted(numbers, target)` that returns `true` if two numbers at different positions add up to `target`, and `false` otherwise. You must **not change** the array you receive. Start with the brute-force idea (try every pair), then improve it by sorting a **copy** and using the pair search from the lesson. In your solution notes state the cost of the sort and of the copy.
- **Input:** `numbers`, an array of integers in any order; `target`, an integer.
- **Output:** A boolean.
- **Constraints:** `0 <= numbers.length <= 5000`. The input array must be unchanged after the call.
- **Example:**

  ```text
  Input:  hasPairSumUnsorted([6, 1, 9, 2, 8], 10)
  Output: true
  Input:  hasPairSumUnsorted([6, 1, 9, 2, 8], 16)
  Output: false
  Input:  hasPairSumUnsorted([4, 4], 8)
  Output: true
  Input:  hasPairSumUnsorted([5], 10)
  Output: false
  ```

- **Explanation:** `1 + 9 = 10` is a pair. For 16 the possible sums are 7, 15, 8, 14, 10, 3, 9, 11, 17 and 10, and 16 is not among them. In the third example the two fours are at two different positions.
- **Hints:**
  - **Hint 1:** What exactly breaks if you run the sorted pair search directly on `[6, 1, 9, 2, 8]`? (The lesson's section G shows this.)
  - **Hint 2:** Make a copy with `numbers.slice()`, sort the copy with `(a, b) => a - b`, and run the pair search on the copy.
  - **Hint 3:** Sorting costs O(n log n) time and the copy costs O(n) space, so the whole solution is O(n log n) time. Remember that `sort` without a comparator sorts numbers as text.
- **Starter code:**

  ```js
  function hasPairSumUnsorted(numbers, target) {
    // TODO: brute force first, then sort a copy and use two pointers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Remove a Value Without Keeping Order

- **Difficulty:** Basic
- **Concepts:** comparing two in-place strategies, shrinking an end pointer, counting writes
- **Problem description:** Problem 07 removed a value while keeping the other numbers in order, which costs one write for every number that is **kept**. Suppose the value you are removing is rare and the order of the remaining numbers does **not** matter. Write `removeValueFewWrites(numbers, value)` that removes every occurrence of `value` in place and returns the number `k` of remaining numbers, so that the first `k` slots hold the remaining numbers in **any order**. Your version should write to the array only about once per **removed** number. Idea: when you find `value`, overwrite it with the last number still in play and shrink the end.
- **Input:** `numbers`, an array of integers; `value`, the integer to remove.
- **Output:** The count `k` of remaining numbers. The array is changed in place.
- **Constraints:** `0 <= numbers.length <= 10000`. Extra memory must be O(1). The tests compare the front `k` slots as a group, ignoring their order.
- **Example:**

  ```text
  Input:  numbers = [3, 2, 2, 3], value = 3
  Output: 2   (the first 2 slots hold 2 and 2)
  Input:  numbers = [1, 2, 3, 4, 5], value = 5
  Output: 4   (the first 4 slots hold 1, 2, 3, 4 in some order)
  Input:  numbers = [7, 7, 7], value = 7
  Output: 0
  Input:  numbers = [1, 2, 3], value = 9
  Output: 3
  ```

- **Explanation:** In the first example both `3` values are overwritten by numbers taken from the end, and the end shrinks twice. In the second example only one number is removed, so only one write is needed.
- **Hints:**
  - **Hint 1:** Which approach does less work when `value` appears once in a million numbers: shifting every kept number forward, or replacing only the one unwanted number?
  - **Hint 2:** Keep a variable `end` equal to the number of items still in play (it starts at `numbers.length`). Scan from the left with `index`.
  - **Hint 3:** If `numbers[index] === value`, copy `numbers[end - 1]` into `numbers[index]` and decrease `end` by one, and **do not move `index`**, because the number that was just copied in has not been examined yet. Otherwise move `index` forward. Return `end` when `index` reaches `end`.
- **Starter code:**

  ```js
  function removeValueFewWrites(numbers, value) {
    // TODO: stable version first, then the version that swaps in the last item
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Container With Most Water

- **Difficulty:** Intermediate
- **Concepts:** opposite-end pointers, discarding the shorter wall, maximising a product
- **Problem description:** `heights[i]` is the height of a vertical wall standing at position `i` on a line. Choose **two** walls. Together with the ground they form a container. Its width is the distance between the two positions (`j - i`), and the water level is limited by the **shorter** of the two walls, so its area is `(j - i) * Math.min(heights[i], heights[j])`. Write `maxWaterArea(heights)` that returns the largest area any pair of walls can hold. If there are fewer than two walls the answer is `0`. Start with the brute-force idea (try every pair of walls), then improve it with two pointers.
- **Input:** `heights`, an array of non-negative integers.
- **Output:** The largest possible area (an integer).
- **Constraints:** `0 <= heights.length <= 10000`, `0 <= heights[i] <= 10000`.
- **Example:**

  ```text
  Input:  maxWaterArea([1, 8, 6, 2, 5, 4, 8, 3, 7])
  Output: 49
  Input:  maxWaterArea([1, 1])
  Output: 1
  Input:  maxWaterArea([4, 3, 2, 1, 4])
  Output: 16
  Input:  maxWaterArea([5])
  Output: 0
  ```

- **Explanation:** In the first example the walls of height `8` (position 1) and height `7` (position 8) are 7 apart, and the water level is `min(8, 7) = 7`, so the area is `7 * 7 = 49`. In the third example the two walls of height `4` are 4 apart: `4 * 4 = 16`.
- **Hints:**
  - **Hint 1:** Start with the widest container (the first and last walls). Moving a pointer inward always makes the container narrower. What would you need for the area to grow anyway?
  - **Hint 2:** The area is limited by the shorter wall. If you keep the shorter wall and move the other pointer inward, the width shrinks and the height can still be at most the shorter wall, so the area cannot get better. So the shorter wall's pointer is the one to move.
  - **Hint 3:** Loop while `left < right`. Compute the area, keep the best, then move `left` if `heights[left] < heights[right]`, otherwise move `right`.
- **Starter code:**

  ```js
  function maxWaterArea(heights) {
    // TODO: brute force first, then improve with two pointers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Pair With a Given Difference

- **Difficulty:** Intermediate
- **Concepts:** same-direction pointers on sorted data, discarding by comparing a gap with a target
- **Problem description:** Given numbers sorted ascending and a positive integer `difference`, write `hasPairWithDifference(sortedNumbers, difference)` that returns `true` if two numbers at **different positions** have a difference (larger minus smaller) exactly equal to `difference`. This time both pointers start at the **left** and both only move right. Think carefully about why the pointers never need to move backward. Start with the brute-force idea, then improve it.
- **Input:** `sortedNumbers`, an array of integers sorted ascending (duplicates allowed); `difference`, an integer with `difference >= 1`.
- **Output:** A boolean.
- **Constraints:** `0 <= sortedNumbers.length <= 10000`, `1 <= difference <= 10^9`.
- **Example:**

  ```text
  Input:  hasPairWithDifference([1, 3, 5, 9], 4)
  Output: true
  Input:  hasPairWithDifference([1, 3, 5, 9], 7)
  Output: false
  Input:  hasPairWithDifference([1, 2, 2, 3], 1)
  Output: true
  Input:  hasPairWithDifference([2, 2], 1)
  Output: false
  ```

- **Explanation:** `5 - 1 = 4` in the first example. No two numbers in `[1, 3, 5, 9]` differ by 7 (the differences are 2, 4, 8, 2, 6 and 4). Two equal numbers have difference 0, not 1.
- **Hints:**
  - **Hint 1:** Use a `lower` pointer and an `upper` pointer, both starting at index 0. Look at `sortedNumbers[upper] - sortedNumbers[lower]`.
  - **Hint 2:** If the gap is **too small**, a bigger upper value is needed, so move `upper` forward. If the gap is **too big**, this lower value can never work with this or any later upper value, so move `lower` forward.
  - **Hint 3:** Stop with `true` when the gap equals `difference`. Loop while `upper < sortedNumbers.length`. Because `difference >= 1`, the pointers can never be forced to use the same position: when `lower === upper` the gap is 0, which is too small, so `upper` moves.
- **Starter code:**

  ```js
  function hasPairWithDifference(sortedNumbers, difference) {
    // TODO: brute force first, then move lower or upper depending on the gap
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Count Pairs Below a Limit

- **Difficulty:** Intermediate
- **Concepts:** opposite-end pointers, counting a whole range with one comparison
- **Problem description:** Given numbers sorted ascending and a `limit`, write `countPairsBelow(sortedNumbers, limit)` that returns how many pairs of **different positions** (each pair counted once) have a sum **strictly less than** `limit`. Trying every pair works but is slow. The key observation: when `sortedNumbers[left] + sortedNumbers[right] < limit`, then `left` also works with **every** position between `left + 1` and `right`, because those numbers are not larger than `sortedNumbers[right]`. One comparison therefore counts many pairs at once.
- **Input:** `sortedNumbers`, an array of integers sorted ascending; `limit`, an integer.
- **Output:** The number of pairs (an integer).
- **Constraints:** `0 <= sortedNumbers.length <= 10000`.
- **Example:**

  ```text
  Input:  countPairsBelow([1, 2, 3, 4, 5], 6)
  Output: 4
  Input:  countPairsBelow([1, 1, 1], 3)
  Output: 3
  Input:  countPairsBelow([5, 6], 10)
  Output: 0
  Input:  countPairsBelow([-2, 0, 3], 1)
  Output: 1
  ```

- **Explanation:** In the first example the pairs with a sum below 6 are `1 + 2`, `1 + 3`, `1 + 4` and `2 + 3`. The pair `1 + 5` has sum 6, which is not below 6. In the second example every one of the 3 pairs has sum 2.
- **Hints:**
  - **Hint 1:** Think about the pair search with `left` and `right`. What do you know about all the numbers between them when `numbers[left] + numbers[right]` is below the limit?
  - **Hint 2:** If the sum is below the limit, then `left` pairs successfully with every position from `left + 1` up to `right`. That is `right - left` pairs. After counting them, `left` is finished, so move `left` forward.
  - **Hint 3:** If the sum is **not** below the limit, `right` is too big for `left` and for every larger left value, so move `right` backward. Stop when `left >= right`.
- **Starter code:**

  ```js
  function countPairsBelow(sortedNumbers, limit) {
    // TODO: brute force first, then count right - left pairs whenever the sum is below the limit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Unique Pairs With a Target Sum

- **Difficulty:** Intermediate
- **Concepts:** opposite-end pointers, skipping duplicates after a hit, returning all answers
- **Problem description:** Given numbers sorted ascending (duplicates allowed) and a `target`, write `uniquePairsWithSum(sortedNumbers, target)` that returns **every distinct pair of values** that adds up to `target`, each pair written as `[smaller, larger]`, in ascending order of the smaller value. A pair of values must be reported only once, even if those values appear several times in the array. Two equal values such as `[3, 3]` are allowed as long as the array contains the value at least twice.
- **Input:** `sortedNumbers`, an array of integers sorted ascending; `target`, an integer.
- **Output:** An array of `[smaller, larger]` pairs (possibly empty).
- **Constraints:** `0 <= sortedNumbers.length <= 10000`.
- **Example:**

  ```text
  Input:  uniquePairsWithSum([1, 1, 2, 3, 3, 4, 5, 5], 6)
  Output: [[1, 5], [2, 4], [3, 3]]
  Input:  uniquePairsWithSum([2, 2, 2, 2], 4)
  Output: [[2, 2]]
  Input:  uniquePairsWithSum([1, 2], 10)
  Output: []
  Input:  uniquePairsWithSum([], 0)
  Output: []
  ```

- **Explanation:** In the first example the pair of values `1, 5` can be formed in four ways (two ones and two fives), but it is reported once. `3 + 3` is reported once because the array has two threes.
- **Hints:**
  - **Hint 1:** Use the ordinary pair search. What goes wrong if you keep the usual rule "after a hit, move both pointers by one" when duplicates exist?
  - **Hint 2:** After recording a pair, move `left` forward past **all** copies of the left value, and move `right` backward past all copies of the right value.
  - **Hint 3:** Remember the two values before the skip loops, and guard every skip loop with `left < right`. The brute force can use a `Set` of text keys such as `'1,5'` to remember which pairs were already added.
- **Starter code:**

  ```js
  function uniquePairsWithSum(sortedNumbers, target) {
    // TODO: brute force with a seen-pairs set first, then pointers that skip duplicates
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Backspace String Compare

- **Difficulty:** Intermediate
- **Concepts:** one pointer per string, walking from the right, skip counters, O(1) extra space
- **Problem description:** Two texts were typed on a keyboard. The character `'#'` means **backspace**: it deletes the character typed just before it (if there is one). Pressing backspace on an empty text does nothing. Write `backspaceCompare(first, second)` that returns `true` when the two texts are equal after all backspaces are applied. The usual first solution builds the final text of each input with an array used as a stack. The better solution uses two pointers that walk from the **right** end of each text, because a backspace affects characters to its **left**, and builds no new text.
- **Input:** `first` and `second`, strings of lower-case letters and `'#'` characters.
- **Output:** A boolean.
- **Constraints:** `0 <= first.length, second.length <= 10000`.
- **Example:**

  ```text
  Input:  backspaceCompare('ab#c', 'ad#c')
  Output: true
  Input:  backspaceCompare('ab##', 'c#d#')
  Output: true
  Input:  backspaceCompare('a#c', 'b')
  Output: false
  Input:  backspaceCompare('', '#')
  Output: true
  ```

- **Explanation:** `'ab#c'` becomes `'ac'` (the `b` is deleted) and `'ad#c'` also becomes `'ac'`. `'ab##'` becomes empty (both letters deleted), and so does `'c#d#'`. `'a#c'` becomes `'c'`, which is not `'b'`.
- **Hints:**
  - **Hint 1:** If you build both final strings, how would you apply a backspace? (A stack of kept letters: push a letter, pop on `'#'`.) That already solves it. Now think about doing it without building anything.
  - **Hint 2:** From the right, a `'#'` tells you to skip one letter that is further left. Keep a counter of pending skips. Write a helper `nextValidIndex(text, index)` that walks left from `index` and returns the index of the next character that survives, or `-1` if none.
  - **Hint 3:** Inside the helper: on `'#'` add one to `skip` and step left; else if `skip > 0` subtract one and step left; otherwise stop. Then in the main function compare the letters at the two surviving indexes, step both pointers left past the compared letters, and fetch the next survivors. Both texts must run out together.
- **Starter code:**

  ```js
  function backspaceCompare(first, second) {
    // TODO: build both final texts first, then compare from the right with skip counters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Remove Duplicates Allowing Two

- **Difficulty:** Intermediate
- **Concepts:** reader and writer, comparing with the slot two behind the writer, in-place filtering
- **Problem description:** The array is sorted ascending. Write `removeDuplicatesAtMostTwo(sortedNumbers)` that edits it **in place** so that every value appears **at most twice**, keeping the order, and returns the new length `k`. The first `k` slots must hold the result; the slots after `k` do not matter. The usual remove-duplicates rule compares a number with the **last kept** number. Think about what to compare with when two copies are allowed. First write a straightforward version that is allowed to use extra memory, then improve it to O(1) extra memory.
- **Input:** `sortedNumbers`, an array of integers sorted ascending.
- **Output:** The new length `k`. The array is changed in place.
- **Constraints:** `0 <= sortedNumbers.length <= 10000`.
- **Example:**

  ```text
  Input:  numbers = [1, 1, 1, 2, 2, 3]
  Output: 5   (the first 5 slots hold [1, 1, 2, 2, 3])
  Input:  numbers = [0, 0, 1, 1, 1, 1, 2, 3, 3]
  Output: 7   (the first 7 slots hold [0, 0, 1, 1, 2, 3, 3])
  Input:  numbers = [5, 5, 5]
  Output: 2   (the first 2 slots hold [5, 5])
  Input:  numbers = []
  Output: 0
  ```

- **Explanation:** In the first example the three `1` values are cut down to two, and the `2` and `3` values stay. In the second example four `1` values become two.
- **Hints:**
  - **Hint 1:** Think about when a number must be dropped: only when two copies of it are already in the result.
  - **Hint 2:** The result so far is `numbers[0 .. writeIndex - 1]`. If the number at `numbers[writeIndex - 2]` equals the number the reader is looking at, then (because the array is sorted) the result already ends with two copies of it.
  - **Hint 3:** Keep the first two numbers unconditionally. After that, copy `numbers[readIndex]` to `numbers[writeIndex]` only when it differs from `numbers[writeIndex - 2]`. Return `writeIndex`.
- **Starter code:**

  ```js
  function removeDuplicatesAtMostTwo(sortedNumbers) {
    // TODO: straightforward version first, then a reader and writer that checks two slots back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Sort Colors

- **Difficulty:** Intermediate
- **Concepts:** three pointers, partitioning into three groups, one pass
- **Problem description:** An array contains only the numbers `0`, `1` and `2`, standing for red, white and blue, in any order. Write `sortColors(colors)` that rearranges the array **in place** so that all `0` values come first, then all `1` values, then all `2` values. The first idea is to call `sort`, which costs O(n log n) time. A better idea uses three pointers and a single pass: `low` marks where the next `0` belongs, `high` marks where the next `2` belongs, and `mid` scans the unknown part in between.
- **Input:** `colors`, an array whose elements are only `0`, `1` or `2`.
- **Output:** Nothing is returned. The array is sorted in place.
- **Constraints:** `0 <= colors.length <= 10000`. Extra memory must be O(1).
- **Example:**

  ```text
  Input:  colors = [2, 0, 2, 1, 1, 0]
  After:  colors = [0, 0, 1, 1, 2, 2]
  Input:  colors = [2, 0, 1]
  After:  colors = [0, 1, 2]
  Input:  colors = [1, 1]
  After:  colors = [1, 1]
  Input:  colors = []
  After:  colors = []
  ```

- **Explanation:** In the first example two zeros go to the front, two ones go in the middle and two twos go to the back.
- **Hints:**
  - **Hint 1:** Divide the array into four zones: zeros (finished), ones (finished), unknown, and twos (finished). At the start everything is unknown.
  - **Hint 2:** `mid` looks at the first unknown number. If it is `0`, swap it with the number at `low`, then move both `low` and `mid`. If it is `1`, it is already in the right zone: move `mid`. If it is `2`, swap it with the number at `high` and move `high` only.
  - **Hint 3:** After swapping with `high`, do **not** move `mid`: the number that arrived from the back has not been examined. Loop while `mid <= high`.
- **Starter code:**

  ```js
  function sortColors(colors) {
    // TODO: use sort first if you like, then replace it with low, mid and high pointers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Merge Into the First Array

- **Difficulty:** Intermediate
- **Concepts:** merging from the back, three pointers, using spare room, avoiding overwrites
- **Problem description:** `nums1` has length `m + n`. Its first `m` slots hold numbers sorted ascending, and its last `n` slots are spare room filled with `0`. `nums2` holds `n` numbers sorted ascending. Write `mergeIntoFirst(nums1, m, nums2, n)` that merges all numbers of `nums2` into `nums1` **in place**, so that `nums1` becomes one sorted array of length `m + n`. A simple idea is to copy `nums2` into the spare room and sort. A better idea fills `nums1` from the **back**, so that nothing is overwritten before it is used.
- **Input:** `nums1` (array of length `m + n`), `m` (integer), `nums2` (array of length `n`), `n` (integer).
- **Output:** Nothing is returned. `nums1` is changed in place.
- **Constraints:** `0 <= m, n <= 5000`. `nums2` is not changed.
- **Example:**

  ```text
  Input:  nums1 = [1, 2, 3, 0, 0, 0], m = 3, nums2 = [2, 5, 6], n = 3
  After:  nums1 = [1, 2, 2, 3, 5, 6]
  Input:  nums1 = [4, 5, 6, 0, 0, 0], m = 3, nums2 = [1, 2, 3], n = 3
  After:  nums1 = [1, 2, 3, 4, 5, 6]
  Input:  nums1 = [1], m = 1, nums2 = [], n = 0
  After:  nums1 = [1]
  Input:  nums1 = [0], m = 0, nums2 = [1], n = 1
  After:  nums1 = [1]
  ```

- **Explanation:** In the first example the largest number overall is `6` (from `nums2`), which belongs in the last slot. The next largest is `5`, and so on. Filling from the back never overwrites a number of `nums1` that has not been placed yet, because the spare room is at the back.
- **Hints:**
  - **Hint 1:** If you merged from the front, you would overwrite numbers of `nums1` that have not been used yet. Where is the free room?
  - **Hint 2:** Use three indexes: `firstIndex = m - 1` (last real number of `nums1`), `secondIndex = n - 1` (last number of `nums2`), and `writeIndex = m + n - 1` (the last slot). Place the larger of the two numbers at `writeIndex` and step back.
  - **Hint 3:** Loop while `secondIndex >= 0`. When `nums1` runs out (`firstIndex < 0`), copy from `nums2`. When `nums2` runs out, the remaining numbers of `nums1` are already in the right place, so stop.
- **Starter code:**

  ```js
  function mergeIntoFirst(nums1, m, nums2, n) {
    // TODO: copy and sort first, then fill nums1 from the back with three pointers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Sort Array by Parity Positions

- **Difficulty:** Intermediate
- **Concepts:** two pointers that both step by two, in-place swaps, `%` with negatives
- **Problem description:** An array has an even length. Exactly half of its numbers are even and exactly half are odd. Write `arrangeByParityIndex(numbers)` that rearranges it **in place** so that every even number sits at an **even index** (0, 2, 4, ...) and every odd number sits at an **odd index** (1, 3, 5, ...). Any arrangement that satisfies the rule is accepted. A simple idea collects evens and odds into two new arrays and writes them back at alternating positions. The pointer idea uses an `evenSlot` that walks over the even indexes and an `oddSlot` that walks over the odd indexes, swapping misplaced numbers.
- **Input:** `numbers`, an array of integers with an even length and as many even numbers as odd numbers.
- **Output:** Nothing is returned. The array is rearranged in place.
- **Constraints:** `0 <= numbers.length <= 10000`, and the length is even. Zero counts as even. Negative numbers are allowed.
- **Example:**

  ```text
  Input:  numbers = [4, 2, 5, 7]
  After:  numbers = [4, 5, 2, 7]   (one valid result)
  Input:  numbers = [3, 2]
  After:  numbers = [2, 3]
  Input:  numbers = [3, 1, 2, 4]
  After:  numbers = [4, 1, 2, 3]   (one valid result)
  Input:  numbers = []
  After:  numbers = []
  ```

- **Explanation:** In `[4, 2, 5, 7]` the even number `4` is already at index 0 and the even number `2` sits at index 1, which is wrong. The odd number `5` sits at the even index 2, which is also wrong. Swapping indexes 1 and 2 fixes both.
- **Hints:**
  - **Hint 1:** Scan the even indexes only. For every even index that holds an odd number, a partner must exist somewhere: an odd index holding an even number.
  - **Hint 2:** Keep a second pointer `oddSlot` that starts at 1 and moves by 2. When the number at `evenSlot` is odd, move `oddSlot` forward by 2 until it stands on an even number, then swap the two.
  - **Hint 3:** `oddSlot` never needs to move backward, because every odd index it has passed already holds an odd number. Test oddness with `% 2 !== 0`, which works for negative numbers too.
- **Starter code:**

  ```js
  function arrangeByParityIndex(numbers) {
    // TODO: two extra arrays first, then in place with evenSlot and oddSlot
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Rotate Array Using Reversals

- **Difficulty:** Intermediate
- **Concepts:** opposite-end pointers used three times, in-place rotation, `k` larger than the length
- **Problem description:** Write `rotateRight(numbers, k)` that rotates the array **in place** to the right by `k` steps: each step moves every number one position to the right, and the last number wraps around to the front. The value `k` may be larger than the array length. A first idea rotates by one step, `k` times. A cleverer idea reverses **three** parts of the array using the two-pointer reverse from Problem 01: first the whole array, then the first `k` numbers, then the remaining numbers.
- **Input:** `numbers`, an array of any values; `k`, a non-negative integer.
- **Output:** Nothing is returned. The array is rotated in place.
- **Constraints:** `0 <= numbers.length <= 100000`, `0 <= k <= 1000000000`. Extra memory must be O(1).
- **Example:**

  ```text
  Input:  numbers = [1, 2, 3, 4, 5, 6, 7], k = 3
  After:  numbers = [5, 6, 7, 1, 2, 3, 4]
  Input:  numbers = [-1, -100, 3, 99], k = 2
  After:  numbers = [3, 99, -1, -100]
  Input:  numbers = [1, 2], k = 5
  After:  numbers = [2, 1]
  Input:  numbers = [], k = 3
  After:  numbers = []
  ```

- **Explanation:** Rotating `[1, 2, 3, 4, 5, 6, 7]` right by 3 moves the last three numbers `5, 6, 7` to the front. In the third example rotating by 5 is the same as rotating by `5 % 2 = 1`, because every 2 steps brings a 2-element array back to where it started.
- **Hints:**
  - **Hint 1:** Rotating by `k` gives the same result as rotating by `k % length`. Do that first, and watch out for an empty array (the remainder by zero is not a number).
  - **Hint 2:** Reverse the whole array. The numbers that must end up at the front are now at the front, but each group is backwards.
  - **Hint 3:** Reverse the first `k` numbers, then reverse the rest. Write one helper `reverseRange(numbers, start, end)` that swaps from both ends of that range and use it three times.
- **Starter code:**

  ```js
  function rotateRight(numbers, k) {
    // TODO: reduce k, then reverse the whole array, the first k numbers, and the rest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Three Sum

- **Difficulty:** Medium
- **Concepts:** sorting a copy, anchor plus converging pair, skipping duplicates at two levels
- **Problem description:** Given an array of integers in any order, write `threeSumZero(numbers)` that returns **every distinct triplet of values** `[a, b, c]` with `a <= b <= c` whose sum is `0`. The three numbers must come from three different positions, but the same **triplet of values** must be reported only once, even if it can be formed in several ways. Return the triplets in ascending order (compare the first value, then the second). Do not change `numbers`. The brute-force idea is three nested loops; the improved idea sorts a copy, fixes one number as an **anchor**, and runs the opposite-end pair search on the numbers to its right.
- **Input:** `numbers`, an array of integers (any order, duplicates allowed).
- **Output:** An array of `[a, b, c]` triplets, possibly empty.
- **Constraints:** `0 <= numbers.length <= 1000`. The input must not be changed.
- **Example:**

  ```text
  Input:  threeSumZero([-1, 0, 1, 2, -1, -4])
  Output: [[-1, -1, 2], [-1, 0, 1]]
  Input:  threeSumZero([0, 0, 0, 0])
  Output: [[0, 0, 0]]
  Input:  threeSumZero([-2, 0, 1, 1, 2])
  Output: [[-2, 0, 2], [-2, 1, 1]]
  Input:  threeSumZero([1, 2])
  Output: []
  ```

- **Explanation:** In the first example the sorted array is `[-4, -1, -1, 0, 1, 2]`. The triplet `-1, -1, 2` and the triplet `-1, 0, 1` each sum to zero. There are two copies of `-1`, so `-1, 0, 1` could be formed twice, but it is reported once.
- **Hints:**
  - **Hint 1:** Once you fix the first number, the remaining task is "find two numbers that add up to the negative of it", which you already know how to do on sorted data.
  - **Hint 2:** Sort a copy. Loop `anchor` from the start. For each anchor, put `left` just after it and `right` at the end, and run the pair search for the sum `0 - sorted[anchor]`.
  - **Hint 3:** To avoid repeated triplets: skip an anchor whose value equals the previous anchor's value, and after recording a hit move `left` and `right` past all copies of the values just used (guard with `left < right`). You can stop looking at anchors once the anchor is larger than 0, but that shortcut is optional.
- **Starter code:**

  ```js
  function threeSumZero(numbers) {
    // TODO: brute force with a set of keys first, then sort a copy and use an anchor with two pointers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Three Sum Closest

- **Difficulty:** Medium
- **Concepts:** anchor plus converging pair, tracking the best sum, distance to a target, tie rule
- **Problem description:** Given an array of at least 3 integers (any order) and a `target`, choose three numbers from **three different positions** so that their sum is as close to `target` as possible. Write `threeSumClosest(numbers, target)` that returns that **sum**. If two different sums are equally close, return the smaller one. Do not change `numbers`.
- **Input:** `numbers`, an array of integers with `numbers.length >= 3`; `target`, an integer.
- **Output:** The closest sum (an integer).
- **Constraints:** `3 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  threeSumClosest([-1, 2, 1, -4], 1)
  Output: 2
  Input:  threeSumClosest([0, 0, 0], 1)
  Output: 0
  Input:  threeSumClosest([0, 2, 4, 6], 9)
  Output: 8
  Input:  threeSumClosest([1, 1, 1, 0], -100)
  Output: 2
  ```

- **Explanation:** In the first example the possible sums are `2`, `-3`, `-4` and `-1`; the sum `2` is only 1 away from the target `1`. In the third example the sums are 6, 8, 10 and 12, so 8 and 10 are both 1 away from 9, and the smaller one, 8, is returned. In the last example every sum is far above -100, and the smallest sum, `0 + 1 + 1 = 2`, is the closest.
- **Hints:**
  - **Hint 1:** This is Problem 22 (closest pair sum) with an extra number fixed in front.
  - **Hint 2:** Sort a copy. For each anchor, run the converging pair search on the numbers to its right. For the current triple sum, update the best sum if it is closer, or equally close and smaller.
  - **Hint 3:** If the triple sum equals the target you can return immediately. Otherwise move `left` when the sum is below the target and `right` when it is above.
- **Starter code:**

  ```js
  function threeSumClosest(numbers, target) {
    // TODO: triple loop first, then sort a copy, fix an anchor and converge with two pointers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Count Valid Triangles

- **Difficulty:** Medium
- **Concepts:** sorting a copy, fixing the longest side, counting a range of pairs in one step
- **Problem description:** Three side lengths can form a triangle with positive area when **the sum of the two shorter sides is greater than the longest side** (that single condition is enough, because the other two conditions then hold automatically). Given an array of side lengths, write `countValidTriangles(sides)` that returns how many ways there are to pick **three different positions** whose lengths can form a triangle. Two triples are different when they use different positions, even if the lengths are equal. Do not change `sides`.
- **Input:** `sides`, an array of non-negative integers in any order.
- **Output:** The number of valid triples (an integer).
- **Constraints:** `0 <= sides.length <= 1000`.
- **Example:**

  ```text
  Input:  countValidTriangles([2, 2, 3, 4])
  Output: 3
  Input:  countValidTriangles([4, 2, 3, 4])
  Output: 4
  Input:  countValidTriangles([1, 2, 3])
  Output: 0
  Input:  countValidTriangles([2, 2])
  Output: 0
  ```

- **Explanation:** In `[2, 2, 3, 4]` the valid triples are `(2, 2, 3)`, and `(2, 3, 4)` twice (once for each 2). `(2, 2, 4)` is not valid because `2 + 2 = 4` is not greater than 4. In `[1, 2, 3]` we have `1 + 2 = 3`, which is not greater than 3.
- **Hints:**
  - **Hint 1:** After sorting, if you pick the longest side as `sorted[c]`, the other two sides come from positions before `c`, and the shorter one is always at the smaller index.
  - **Hint 2:** For a fixed `c`, put `left = 0` and `right = c - 1`. If `sorted[left] + sorted[right] > sorted[c]`, then **every** position from `left` to `right - 1` also works with `right`, because those lengths are not smaller than `sorted[left]`. That is `right - left` triangles at once.
  - **Hint 3:** After counting, move `right` backward. If the sum is not greater than `sorted[c]`, move `left` forward because `left` is too short for every partner up to `right`. Loop over `c` from `2` up to the end.
- **Starter code:**

  ```js
  function countValidTriangles(sides) {
    // TODO: triple loop first, then sort a copy, fix the longest side and count with two pointers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Trapping Rain Water

- **Difficulty:** Medium
- **Concepts:** opposite-end pointers, running maxima from both sides, moving the side with the lower wall
- **Problem description:** An elevation map is an array where `heights[i]` is the height of the bar at position `i`, each bar having width 1. After rain, water collects in the dips between taller bars. Write `trappedRainWater(heights)` that returns the total number of units of water trapped. The water above a bar is `Math.min(tallest bar to its left, tallest bar to its right) - the bar's own height`, never below zero (the bar itself counts as part of both sides). The brute-force idea computes, for every bar, the two tallest bars by scanning. The pointer idea keeps a running maximum for each side and always advances the side whose maximum is lower.
- **Input:** `heights`, an array of non-negative integers.
- **Output:** The total water (an integer).
- **Constraints:** `0 <= heights.length <= 10000`.
- **Example:**

  ```text
  Input:  trappedRainWater([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1])
  Output: 6
  Input:  trappedRainWater([4, 2, 0, 3, 2, 5])
  Output: 9
  Input:  trappedRainWater([5, 0, 5])
  Output: 5
  Input:  trappedRainWater([1, 2, 3])
  Output: 0
  ```

- **Explanation:** In `[5, 0, 5]` the middle bar has height 0 and walls of height 5 on both sides, so it holds `5 - 0 = 5` units. In `[1, 2, 3]` every bar has no taller bar on its left side, so nothing is trapped.
- **Hints:**
  - **Hint 1:** Look at one bar at a time. What two numbers decide how much water sits above it?
  - **Hint 2:** Keep `leftMax` (the tallest bar from the left end up to `left`) and `rightMax` (the tallest bar from the right end down to `right`). If `leftMax < rightMax`, the right side already has a wall taller than `leftMax`, so the water above the next bar on the left is decided by `leftMax` alone.
  - **Hint 3:** Start with `leftMax = heights[0]` and `rightMax = heights[last]`. While `left < right`: if `leftMax < rightMax`, move `left` one step, update `leftMax` with the new bar, and add `leftMax - heights[left]`. Otherwise do the mirror image on the right. Arrays shorter than 3 bars trap nothing.
- **Starter code:**

  ```js
  function trappedRainWater(heights) {
    // TODO: brute force first (scan for both maxima per bar), then use two pointers with running maxima
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Shortest Subarray to Sort

- **Difficulty:** Medium
- **Concepts:** opposite-end pointers, comparing with a sorted copy, running maximum and minimum, O(1) extra space
- **Problem description:** Given an array of integers, find the **shortest contiguous stretch** such that sorting only that stretch in ascending order makes the **whole array** sorted. Write `shortestUnsortedLength(numbers)` that returns the length of that stretch (`0` if the array is already sorted). A first idea: compare the array with a sorted copy and walk inward from both ends while the values agree. A better idea finds the same two boundaries in one loop without sorting, using a running maximum from the left and a running minimum from the right.
- **Input:** `numbers`, an array of integers (duplicates allowed).
- **Output:** The length of the shortest stretch (an integer).
- **Constraints:** `0 <= numbers.length <= 100000`. The input must not be changed.
- **Example:**

  ```text
  Input:  shortestUnsortedLength([2, 6, 4, 8, 10, 9, 15])
  Output: 5
  Input:  shortestUnsortedLength([1, 2, 3, 4])
  Output: 0
  Input:  shortestUnsortedLength([2, 1])
  Output: 2
  Input:  shortestUnsortedLength([1, 3, 2, 2, 2])
  Output: 4
  ```

- **Explanation:** In the first example the stretch `6, 4, 8, 10, 9` (positions 1 to 5) sorted becomes `4, 6, 8, 9, 10`, and the whole array `[2, 4, 6, 8, 9, 10, 15]` is sorted. No shorter stretch works. In the last example the stretch `3, 2, 2, 2` is enough.
- **Hints:**
  - **Hint 1:** Sort a copy. Where do the original and the sorted copy first differ from the left? Where do they last differ?
  - **Hint 2:** Without sorting: scanning left to right, an element smaller than the maximum seen so far is out of place, so the last such position is the **end** of the stretch. Scanning right to left, an element larger than the minimum seen so far is out of place, so the last such position is the **start**.
  - **Hint 3:** Both scans can share one loop with a `left` index going up and a `right` index going down. If no out-of-place element was found, return 0; otherwise return `end - start + 1`.
- **Starter code:**

  ```js
  function shortestUnsortedLength(numbers) {
    // TODO: compare with a sorted copy first, then find both boundaries in one pass without sorting
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Boats to Save People

- **Difficulty:** Medium
- **Concepts:** sorting a copy, pairing the lightest with the heaviest, opposite-end pointers as a pairing strategy
- **Problem description:** People wait to cross a river. Each boat carries **at most two people**, and the total weight in a boat must not exceed `limit`. Every single person weighs at most `limit`, so everyone can cross alone if needed. Write `minBoats(weights, limit)` that returns the **smallest number of boats** needed to carry everybody. Do not change `weights`. A first idea: take the heaviest person left, then search for the heaviest person who still fits in the same boat. A better idea sorts a copy and uses two pointers on the lightest and the heaviest person.
- **Input:** `weights`, an array of positive integers (one per person); `limit`, a positive integer with `weights[i] <= limit`.
- **Output:** The minimum number of boats (an integer).
- **Constraints:** `0 <= weights.length <= 10000`. The input array must not be changed.
- **Example:**

  ```text
  Input:  minBoats([1, 2], 3)
  Output: 1
  Input:  minBoats([3, 2, 2, 1], 3)
  Output: 3
  Input:  minBoats([3, 5, 3, 4], 5)
  Output: 4
  Input:  minBoats([], 5)
  Output: 0
  ```

- **Explanation:** In the second example the boats can carry `1 + 2`, then `2` alone and `3` alone, which is 3 boats. Two boats are not enough because `3` can only share a boat with nobody (`3 + 1 = 4` is above 3), and `2 + 2 = 4` is above 3. In the third example every pair is above 5, so everybody crosses alone.
- **Hints:**
  - **Hint 1:** Think about the heaviest person. Whom could they share a boat with?
  - **Hint 2:** If the heaviest person cannot share a boat even with the **lightest** person, they cannot share with anybody, so they travel alone. If they can share with the lightest, pairing with the lightest wastes the least capacity.
  - **Hint 3:** Sort a copy. Use `light = 0` and `heavy = last`. Every pass uses one boat: always move `heavy` inward; also move `light` forward if `sorted[light] + sorted[heavy] <= limit` (and `light` is a different person from `heavy`). Stop when `light > heavy`.
- **Starter code:**

  ```js
  function minBoats(weights, limit) {
    // TODO: nested search first, then sort a copy and pair the lightest with the heaviest
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: K Closest Elements in a Sorted Array

- **Difficulty:** Medium
- **Concepts:** opposite-end pointers shrinking a range, distance comparison, tie rule
- **Problem description:** Given an array sorted ascending, a count `k` and a value `x`, return the `k` numbers of the array that are **closest to `x`**, in ascending order. A number `a` is closer to `x` than a number `b` when `|a - x| < |b - x|`, or when the distances are equal and `a < b` (so on a tie the smaller number wins). Write `kClosestInSorted(sortedNumbers, k, x)`. A first idea sorts all the numbers by distance and takes `k` of them. A better idea notices that the answer is always a **contiguous stretch** of the sorted array and shrinks the whole array from both ends until `k` numbers remain.
- **Input:** `sortedNumbers`, an array of integers sorted ascending; `k`, an integer with `1 <= k <= sortedNumbers.length`; `x`, an integer (it need not be in the array).
- **Output:** A new array of `k` numbers, sorted ascending.
- **Constraints:** `1 <= sortedNumbers.length <= 10000`.
- **Example:**

  ```text
  Input:  kClosestInSorted([1, 2, 3, 4, 5], 4, 3)
  Output: [1, 2, 3, 4]
  Input:  kClosestInSorted([1, 2, 3, 4, 5], 4, -1)
  Output: [1, 2, 3, 4]
  Input:  kClosestInSorted([1, 1, 2, 3, 4, 5], 3, 3)
  Output: [2, 3, 4]
  Input:  kClosestInSorted([1, 3], 1, 2)
  Output: [1]
  ```

- **Explanation:** In the first example, 1 and 5 are both 2 away from 3, which is a tie, so the smaller number `1` stays and `5` is dropped. In the last example both numbers are 1 away from 2, and the smaller number `1` wins.
- **Hints:**
  - **Hint 1:** If the array is sorted, the numbers closest to `x` sit next to each other. What does the answer look like inside the array?
  - **Hint 2:** Put `left` at the start and `right` at the end. While the stretch from `left` to `right` holds more than `k` numbers, one of its two ends must be removed. Which end is farther from `x`?
  - **Hint 3:** Compare `|sortedNumbers[left] - x|` with `|sortedNumbers[right] - x|`. If the left distance is smaller **or equal**, remove the right number (on a tie the smaller number stays). Otherwise remove the left number. Return `sortedNumbers.slice(left, right + 1)`.
- **Starter code:**

  ```js
  function kClosestInSorted(sortedNumbers, k, x) {
    // TODO: sort by distance first, then shrink a window from both ends instead
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Duplicate Zeros In Place

- **Difficulty:** Medium
- **Concepts:** reading and writing from the back, counting first, write index beyond the array, in-place shifting
- **Problem description:** Write `duplicateZerosInPlace(numbers)` that changes the array **in place** so that every `0` is followed by a second `0`, and all the other numbers shift to the right to make room. The array keeps its original length, so the numbers that are pushed past the end are discarded. Do not use a second array. A first idea shifts the rest of the array one position every time a zero is found. A better idea first counts the zeros and then fills the array from the **back** with two pointers, one for where to read and one for where to write.
- **Input:** `numbers`, an array of integers.
- **Output:** Nothing is returned. The array is changed in place.
- **Constraints:** `0 <= numbers.length <= 10000`. Extra memory must be O(1).
- **Example:**

  ```text
  Input:  numbers = [1, 0, 2, 3, 0, 4, 5, 0]
  After:  numbers = [1, 0, 0, 2, 3, 0, 0, 4]
  Input:  numbers = [1, 2, 3]
  After:  numbers = [1, 2, 3]
  Input:  numbers = [0, 1]
  After:  numbers = [0, 0]
  Input:  numbers = []
  After:  numbers = []
  ```

- **Explanation:** In the first example the full duplicated sequence would be `1, 0, 0, 2, 3, 0, 0, 4, 5, 0, 0`, which is longer than the array. Only the first 8 numbers fit: `1, 0, 0, 2, 3, 0, 0, 4`. In `[0, 1]` the zero is duplicated and the `1` is pushed out.
- **Hints:**
  - **Hint 1:** Imagine the array were long enough to hold the full result. Which position would each original number go to?
  - **Hint 2:** The final (virtual) length is `numbers.length + zeroCount`. Walk `readIndex` backward from the last original number, and keep a `writeIndex` that starts at `numbers.length + zeroCount - 1`. Because `writeIndex >= readIndex`, writing never destroys an unread number.
  - **Hint 3:** Copy `numbers[readIndex]` to `numbers[writeIndex]` only when `writeIndex < numbers.length`. If the number is a zero, step `writeIndex` back once more and write a second zero (again only when it is inside the array).
- **Starter code:**

  ```js
  function duplicateZerosInPlace(numbers) {
    // TODO: shifting version first, then count zeros and write from the back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Longest Palindromic Substring

- **Difficulty:** Medium
- **Concepts:** pointers expanding outward from a centre, odd and even centres, comparing with brute force
- **Problem description:** A **substring** is a stretch of consecutive characters of a string. Write `longestPalindromicSubstring(text)` that returns the longest substring of `text` that is a palindrome. If several substrings have the same longest length, return the one that **starts first**. For the empty string return `''`. The brute-force idea checks every substring. The better idea treats every position (and every gap between two positions) as a **centre** and expands two pointers outward while the characters match. Pointers that move **apart** are a different shape from the converging ones used so far.
- **Input:** `text`, a string of lower-case letters.
- **Output:** The longest palindromic substring.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  longestPalindromicSubstring('babad')
  Output: 'bab'
  Input:  longestPalindromicSubstring('cbbd')
  Output: 'bb'
  Input:  longestPalindromicSubstring('forgeeksskeegfor')
  Output: 'geeksskeeg'
  Input:  longestPalindromicSubstring('abc')
  Output: 'a'
  ```

- **Explanation:** In `'babad'` both `'bab'` and `'aba'` are palindromes of length 3, and `'bab'` starts first. In `'cbbd'` the centre is the gap between the two `b` letters. In `'abc'` no substring longer than one letter is a palindrome, so the first letter is returned.
- **Hints:**
  - **Hint 1:** Every palindrome has a centre: one letter (odd length) or the gap between two letters (even length). What happens to the letters at distance 1, 2, 3 ... from the centre?
  - **Hint 2:** For each centre start with `left` and `right` on the centre (`left = right = i` for odd, `left = i` and `right = i + 1` for even). While both are inside the string and `text[left] === text[right]`, move `left` back and `right` forward.
  - **Hint 3:** When the expansion stops, the palindrome is `text.slice(left + 1, right)`. Keep the longest, replacing the best only when the new one is **strictly** longer so that the earliest wins. The brute force can reuse a pointer-based palindrome check for every `(start, end)` pair.
- **Starter code:**

  ```js
  function longestPalindromicSubstring(text) {
    // TODO: check every substring first, then expand around every centre instead
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Four Sum

- **Difficulty:** Medium
- **Concepts:** two anchors plus a converging pair, reducing k-sum to a smaller sum, duplicate skipping at every level
- **Problem description:** Given an array of integers in any order and a `target`, write `fourSumTarget(numbers, target)` that returns every **distinct quadruplet of values** `[a, b, c, d]` with `a <= b <= c <= d` whose sum equals `target`. The four numbers come from four different positions, and the same quadruplet of values is reported only once. Return the quadruplets in ascending order (compare the first value, then the second, and so on). Do not change `numbers`. This extends Three Sum: fix **two** anchors with two loops and finish with the opposite-end pair search. A brute-force version uses four nested loops.
- **Input:** `numbers`, an array of integers (any order, duplicates allowed); `target`, an integer.
- **Output:** An array of `[a, b, c, d]` quadruplets, possibly empty.
- **Constraints:** `0 <= numbers.length <= 200`. The input must not be changed.
- **Example:**

  ```text
  Input:  fourSumTarget([1, 0, -1, 0, -2, 2], 0)
  Output: [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
  Input:  fourSumTarget([2, 2, 2, 2, 2], 8)
  Output: [[2, 2, 2, 2]]
  Input:  fourSumTarget([1, 2, 3], 6)
  Output: []
  Input:  fourSumTarget([0, 0, 0, 0], 0)
  Output: [[0, 0, 0, 0]]
  ```

- **Explanation:** The sorted array of the first example is `[-2, -1, 0, 0, 1, 2]`. Three groups of four add up to zero. The second example has five equal numbers, which give five ways to choose four of them, but only one distinct quadruplet of values.
- **Hints:**
  - **Hint 1:** Look at how Three Sum was solved: sort, fix one number, run a pair search on the rest. How would you fix two numbers instead?
  - **Hint 2:** After sorting a copy, loop `first` from the start, and inside it loop `second` from `first + 1`. For each pair of anchors, `left` starts at `second + 1` and `right` at the end, and you look for the sum `target`.
  - **Hint 3:** Skip a `first` equal to the previous `first`, skip a `second` equal to the previous `second` (but only when it is after `first + 1`), and after a hit move `left` and `right` past all copies of the values used. Loop limits: `first < length - 3` and `second < length - 2`.
- **Starter code:**

  ```js
  function fourSumTarget(numbers, target) {
    // TODO: four loops first, then two anchors with a converging pair
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can write the opposite-ends loop (`left = 0`, `right = length - 1`, `while (left < right)`) and explain each part.
- [ ] I can write the reader and writer loop and explain why the writer never overtakes the reader.
- [ ] I can merge two sorted arrays and remember the leftovers.
- [ ] I can explain, for a sorted pair-sum search, why moving one pointer never skips a valid answer.
- [ ] I can partition an array in place with swaps.
- [ ] I can compare two strings from the right while skipping characters (backspaces or spaces).
- [ ] I can extend a pair search to three or four numbers by fixing anchors, and skip duplicates correctly.
- [ ] I can state when two pointers does not apply, and name the better tool (hash set, sliding window, sorting a copy).
- [ ] I can write a brute-force solution first and then explain what the pointers saved, with time and auxiliary space.
- [ ] I can dry-run a pointer solution on paper with a table and match it to the code.

## Solutions and Explanations

### Solution 01: Reverse an Array In Place

```js
const assert = require('node:assert/strict');

function reverseInPlace(items) {
  let left = 0;
  let right = items.length - 1;

  while (left < right) {
    const temporary = items[left];
    items[left] = items[right];
    items[right] = temporary;
    left += 1;
    right -= 1;
  }
}

const odd = [1, 2, 3, 4, 5];
reverseInPlace(odd);
assert.deepEqual(odd, [5, 4, 3, 2, 1]);

const even = [7, 8];
reverseInPlace(even);
assert.deepEqual(even, [8, 7]);

const empty = [];
reverseInPlace(empty);
assert.deepEqual(empty, []);

const single = ['x'];
reverseInPlace(single);
assert.deepEqual(single, ['x']);

const words = ['a', 'b', 'c', 'd']; // additional test
reverseInPlace(words);
assert.deepEqual(words, ['d', 'c', 'b', 'a']);
console.log('Solution 01: all tests passed');
```

**Approach:** Put one pointer on each end. Swapping the two elements they point at puts both of them in their final places, so both ends are finished and the pointers can step inward. The swap needs a temporary variable because writing `items[left] = items[right]` would otherwise destroy the old left value. When `left` reaches `right` (one element left) or passes it (nothing left), every element is in its final place.

**Dry run:** `items = [1, 2, 3, 4, 5]`.

| Step | left | right | action | array after the step |
|---|---|---|---|---|
| start | 0 | 4 | | 1, 2, 3, 4, 5 |
| 1 | 0 | 4 | swap 1 and 5, then move both | 5, 2, 3, 4, 1 |
| 2 | 1 | 3 | swap 2 and 4, then move both | 5, 4, 3, 2, 1 |
| 3 | 2 | 2 | `left < right` is false, so the loop stops | 5, 4, 3, 2, 1 |

**Time complexity:** O(n). Each loop pass finishes two elements, so there are about n / 2 passes.

**Space complexity:** O(1) auxiliary. Only `left`, `right` and `temporary` are created. The input array is changed in place, so no output array is built.

**Edge cases:** An empty array gives `right = -1`, so `left < right` is false at once and nothing happens. A one-element array has `left === right`, so nothing happens. An even length ends with `left` just past `right`. An odd length ends with both on the middle element.

**Additional test:** `['a', 'b', 'c', 'd']` becomes `['d', 'c', 'b', 'a']` (also asserted above).

### Solution 02: Exact Palindrome Check

```js
const assert = require('node:assert/strict');

function isExactPalindrome(text) {
  let left = 0;
  let right = text.length - 1;

  while (left < right) {
    if (text[left] !== text[right]) {
      return false;
    }
    left += 1;
    right -= 1;
  }
  return true;
}

assert.equal(isExactPalindrome('level'), true);
assert.equal(isExactPalindrome('Level'), false);
assert.equal(isExactPalindrome('abca'), false);
assert.equal(isExactPalindrome(''), true);
assert.equal(isExactPalindrome('x'), true);
assert.equal(isExactPalindrome('ab ba'), true); // additional test: the space is a character too
console.log('Solution 02: all tests passed');
```

**Approach:** A palindrome is symmetric, so the first character must equal the last, the second must equal the second-to-last, and so on. Two pointers check exactly those pairs. The first mismatch proves the text is not a palindrome, so we can return `false` immediately. If every pair matches, the text is a palindrome. The middle character of an odd-length text pairs with itself, so it never needs checking.

**Dry run:** `text = 'abca'`.

| Step | left | right | text[left] | text[right] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 3 | a | a | equal, so move both: left 1, right 2 |
| 2 | 1 | 2 | b | c | different, so return `false` |

**Time complexity:** O(n) in the worst case (every pair matches), about n / 2 comparisons. It is faster when a mismatch appears early.

**Space complexity:** O(1) auxiliary. No reversed copy is built.

**Edge cases:** The empty string and a one-character string never enter the loop and return `true`. Case matters (`'Level'` is `false`). Spaces and punctuation are ordinary characters.

**Additional test:** `isExactPalindrome('ab ba')` is `true` because the string reads `a`, `b`, space, `b`, `a` in both directions (also asserted above).

### Solution 03: Pair Sum in Descending Order

```js
const assert = require('node:assert/strict');

function hasPairInDescending(descendingNumbers, target) {
  let left = 0;
  let right = descendingNumbers.length - 1;

  while (left < right) {
    const sum = descendingNumbers[left] + descendingNumbers[right];
    if (sum === target) {
      return true;
    }
    if (sum > target) {
      // The left value is the biggest one still in play, so it is too big for every partner.
      left += 1;
    } else {
      // The right value is the smallest one still in play, so it is too small for every partner.
      right -= 1;
    }
  }
  return false;
}

assert.equal(hasPairInDescending([20, 15, 11, 8, 5, 2], 19), true);
assert.equal(hasPairInDescending([20, 15, 11, 8, 5, 2], 4), false);
assert.equal(hasPairInDescending([9, 9], 18), true);
assert.equal(hasPairInDescending([5], 10), false);
assert.equal(hasPairInDescending([], 0), false);
assert.equal(hasPairInDescending([4, 3, 0, -3, -4], 0), true); // additional test: negative numbers
console.log('Solution 03: all tests passed');
```

**Approach:** The idea is identical to the ascending pair search, only the directions are swapped. In a descending list the **largest** numbers are on the left. If the sum is too big, the left value is the biggest value still in play, and even with the smallest partner (at `right`) it is too big, so it can be discarded: move `left` forward. If the sum is too small, the right value is the smallest in play and even the biggest partner is too small for it: move `right` backward.

**Dry run:** `numbers = [20, 15, 11, 8, 5, 2]`, `target = 19`.

| Step | left | right | numbers[left] | numbers[right] | sum | decision |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 20 | 2 | 22 | too big, so left becomes 1 |
| 2 | 1 | 5 | 15 | 2 | 17 | too small, so right becomes 4 |
| 3 | 1 | 4 | 15 | 5 | 20 | too big, so left becomes 2 |
| 4 | 2 | 4 | 11 | 5 | 16 | too small, so right becomes 3 |
| 5 | 2 | 3 | 11 | 8 | 19 | equal, so return `true` |

**Time complexity:** O(n). Every pass moves one pointer one step, and the pointers can move at most n - 1 steps in total.

**Space complexity:** O(1) auxiliary. Only the two indexes and the sum.

**Edge cases:** An empty array or a one-element array cannot form a pair. Equal neighbours such as `[9, 9]` are fine because they are at different positions. Negative numbers work, because only the sorted order matters.

**Additional test:** `hasPairInDescending([4, 3, 0, -3, -4], 0)` is `true` (also asserted above): `4 + -4` is found on the first pass.

### Solution 04: Count Matching Outer Layers

```js
const assert = require('node:assert/strict');

function countMatchingLayers(text) {
  let matchingLayers = 0;
  let left = 0;
  let right = text.length - 1;

  while (left < right && text[left] === text[right]) {
    matchingLayers += 1;
    left += 1;
    right -= 1;
  }
  return matchingLayers;
}

assert.equal(countMatchingLayers('abcba'), 2);
assert.equal(countMatchingLayers('abcxa'), 1);
assert.equal(countMatchingLayers('xy'), 0);
assert.equal(countMatchingLayers(''), 0);
assert.equal(countMatchingLayers('a'), 0);
assert.equal(countMatchingLayers('aaaa'), 2); // additional test: even length, all layers match
console.log('Solution 04: all tests passed');
```

**Approach:** This is the palindrome walk with a counter. The loop condition does two jobs at once: `left < right` means the layer still has two characters, and `text[left] === text[right]` means the layer matches. When either condition fails the loop stops, and the counter already holds the number of matching layers.

**Dry run:** `text = 'abcxa'`.

| Step | left | right | text[left] | text[right] | loop continues? | matchingLayers after |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | a | a | yes, they match | 1 |
| 2 | 1 | 3 | b | x | no, mismatch, the loop stops | 1 |

The function returns 1.

**Time complexity:** O(n) at worst (about n / 2 passes for a palindrome).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty string and one character: the first check `left < right` is false, so the answer is 0 (a lone character is not a layer). In a palindrome of even length every layer matches, for example `'aaaa'` gives 2.

**Additional test:** `countMatchingLayers('aaaa')` is `2` (also asserted above).

### Solution 05: Merge Two Scoreboards

```js
const assert = require('node:assert/strict');

function mergeScoreboards(first, second) {
  const merged = [];
  let firstIndex = 0;
  let secondIndex = 0;

  while (firstIndex < first.length && secondIndex < second.length) {
    // "<=" makes a tie go to the first board, as the problem requires.
    if (first[firstIndex].score <= second[secondIndex].score) {
      merged.push(first[firstIndex]);
      firstIndex += 1;
    } else {
      merged.push(second[secondIndex]);
      secondIndex += 1;
    }
  }

  while (firstIndex < first.length) {
    merged.push(first[firstIndex]);
    firstIndex += 1;
  }
  while (secondIndex < second.length) {
    merged.push(second[secondIndex]);
    secondIndex += 1;
  }
  return merged;
}

function namesOf(players) {
  return players.map((player) => player.name);
}

const first = [{ name: 'Ana', score: 10 }, { name: 'Bo', score: 30 }];
const second = [{ name: 'Cy', score: 10 }, { name: 'Di', score: 20 }];
assert.deepEqual(namesOf(mergeScoreboards(first, second)), ['Ana', 'Cy', 'Di', 'Bo']);
assert.deepEqual(namesOf(mergeScoreboards([], [{ name: 'Eve', score: 5 }])), ['Eve']);
assert.deepEqual(mergeScoreboards([], []), []);
// The inputs are not changed.
assert.equal(first.length, 2);
assert.equal(second.length, 2);
// Additional test: the tie goes to the first board even when the second board is listed with more players.
const tieFirst = [{ name: 'P', score: 7 }];
const tieSecond = [{ name: 'Q', score: 7 }, { name: 'R', score: 7 }];
assert.deepEqual(namesOf(mergeScoreboards(tieFirst, tieSecond)), ['P', 'Q', 'R']);
console.log('Solution 05: all tests passed');
```

**Approach:** Each scoreboard is already sorted, so the lowest remaining score of each board is at its front. Comparing the two fronts tells us which player comes next overall. We take that player and move only that board's pointer. When one board is empty we copy whatever the other still holds. Using `<=` (instead of `<`) sends equal scores to the first board, which is the required tie rule.

**Dry run:** `first = [Ana 10, Bo 30]`, `second = [Cy 10, Di 20]`.

| Step | firstIndex | secondIndex | compare | taken | merged after |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 10 <= 10 is true | Ana (first) | Ana |
| 2 | 1 | 0 | 30 <= 10 is false | Cy (second) | Ana, Cy |
| 3 | 1 | 1 | 30 <= 20 is false | Di (second) | Ana, Cy, Di |
| 4 | 1 | 2 | second is used up, main loop ends | | Ana, Cy, Di |
| 5 | 1 | 2 | leftover loop copies Bo | Bo | Ana, Cy, Di, Bo |

**Time complexity:** O(n + m), where n and m are the two lengths. Each pass of each loop moves one pointer forward and no pointer ever moves back.

**Space complexity:** O(n + m) for the returned array (the output). The auxiliary space beyond the output is O(1). The player objects are shared, not copied.

**Edge cases:** One or both boards empty; all scores equal (the first board's players come first, in order); one board entirely lower than the other (the second loop or the leftover loop copies everything).

**Additional test:** Tie handling is also checked with `tieFirst` and `tieSecond` above: the result is `['P', 'Q', 'R']`.

### Solution 06: Move Zeros to the End

```js
const assert = require('node:assert/strict');

function moveZerosToEnd(numbers) {
  let writeIndex = 0;

  // Pass 1: copy every non-zero number forward, in order.
  for (let readIndex = 0; readIndex < numbers.length; readIndex += 1) {
    if (numbers[readIndex] !== 0) {
      numbers[writeIndex] = numbers[readIndex];
      writeIndex += 1;
    }
  }

  // Pass 2: everything from writeIndex onward must be zero.
  for (let fillIndex = writeIndex; fillIndex < numbers.length; fillIndex += 1) {
    numbers[fillIndex] = 0;
  }
}

const mixed = [0, 1, 0, 3, 12];
moveZerosToEnd(mixed);
assert.deepEqual(mixed, [1, 3, 12, 0, 0]);

const noZeros = [4, 5];
moveZerosToEnd(noZeros);
assert.deepEqual(noZeros, [4, 5]);

const onlyZeros = [0, 0];
moveZerosToEnd(onlyZeros);
assert.deepEqual(onlyZeros, [0, 0]);

const empty = [];
moveZerosToEnd(empty);
assert.deepEqual(empty, []);

const negatives = [-1, 0, -2, 0, 3]; // additional test
moveZerosToEnd(negatives);
assert.deepEqual(negatives, [-1, -2, 3, 0, 0]);
console.log('Solution 06: all tests passed');
```

**Approach:** The reader visits every slot. Whenever it finds a non-zero number it copies the number to the writer's slot and the writer moves on. Because the writer is never ahead of the reader, no unread number is overwritten. After the first loop the front of the array holds all the non-zero numbers in their original order, and `writeIndex` says how many there are. The second loop overwrites everything after that point with zeros, which are exactly the zeros that had to move to the end.

**Dry run:** `numbers = [0, 1, 0, 3, 12]`.

| readIndex | value | action | writeIndex after | array after the step |
|---|---|---|---|---|
| 0 | 0 | zero, skip | 0 | 0, 1, 0, 3, 12 |
| 1 | 1 | write 1 to slot 0 | 1 | 1, 1, 0, 3, 12 |
| 2 | 0 | zero, skip | 1 | 1, 1, 0, 3, 12 |
| 3 | 3 | write 3 to slot 1 | 2 | 1, 3, 0, 3, 12 |
| 4 | 12 | write 12 to slot 2 | 3 | 1, 3, 12, 3, 12 |
| fill | | slots 3 and 4 become 0 | 3 | 1, 3, 12, 0, 0 |

**Time complexity:** O(n). The first loop makes n passes, the second at most n passes, so about 2n steps in total.

**Space complexity:** O(1) auxiliary. The array is changed in place, so only `writeIndex`, `readIndex` and `fillIndex` are extra.

**Edge cases:** No zeros (the second loop has nothing to do). All zeros (the writer never moves, so the second loop writes zeros over zeros). Empty array. Negative numbers are non-zero and are kept.

**Additional test:** `[-1, 0, -2, 0, 3]` becomes `[-1, -2, 3, 0, 0]` (also asserted above).

### Solution 07: Remove a Value In Place

```js
const assert = require('node:assert/strict');

function removeValueInPlace(numbers, value) {
  let writeIndex = 0;

  for (let readIndex = 0; readIndex < numbers.length; readIndex += 1) {
    if (numbers[readIndex] !== value) {
      numbers[writeIndex] = numbers[readIndex];
      writeIndex += 1;
    }
  }
  return writeIndex;
}

// Test helper: runs the function and returns the count and the meaningful front part.
function run(numbers, value) {
  const kept = removeValueInPlace(numbers, value);
  return { kept, front: numbers.slice(0, kept) };
}

assert.deepEqual(run([3, 2, 2, 3], 3), { kept: 2, front: [2, 2] });
assert.deepEqual(run([0, 1, 2, 2, 3, 0, 4, 2], 2), { kept: 5, front: [0, 1, 3, 0, 4] });
assert.deepEqual(run([], 5), { kept: 0, front: [] });
assert.deepEqual(run([5, 5], 5), { kept: 0, front: [] });
assert.deepEqual(run([1, 2, 3], 9), { kept: 3, front: [1, 2, 3] }); // additional test: value absent
console.log('Solution 07: all tests passed');
```

**Approach:** The reader looks at every number. A number equal to `value` is skipped. Any other number is copied to the writer's slot, and the writer moves forward. At the end the writer's index equals the number of kept elements, so it is also the answer. We never erase the old values after `writeIndex`, because the problem says they do not matter.

**Dry run:** `numbers = [3, 2, 2, 3]`, `value = 3`.

| readIndex | numbers[readIndex] | action | writeIndex after | array after the step |
|---|---|---|---|---|
| 0 | 3 | equals value, skip | 0 | 3, 2, 2, 3 |
| 1 | 2 | write 2 to slot 0 | 1 | 2, 2, 2, 3 |
| 2 | 2 | write 2 to slot 1 | 2 | 2, 2, 2, 3 |
| 3 | 3 | equals value, skip | 2 | 2, 2, 2, 3 |

The function returns 2, and the front two slots are `2, 2`. The last two slots (`2, 3`) are leftovers that the caller ignores.

**Time complexity:** O(n), one pass.

**Space complexity:** O(1) auxiliary. The result lives inside the input array.

**Edge cases:** Empty array returns 0. Every element equal to `value` returns 0. `value` not present returns `numbers.length` and leaves the array unchanged.

**Additional test:** `run([1, 2, 3], 9)` keeps all three numbers (also asserted above).

### Solution 08: Is It a Subsequence

```js
const assert = require('node:assert/strict');

function isSubsequence(small, big) {
  let smallIndex = 0;

  for (let bigIndex = 0; bigIndex < big.length; bigIndex += 1) {
    if (smallIndex < small.length && big[bigIndex] === small[smallIndex]) {
      smallIndex += 1;
    }
  }
  return smallIndex === small.length;
}

assert.equal(isSubsequence('ace', 'abcde'), true);
assert.equal(isSubsequence('aec', 'abcde'), false);
assert.equal(isSubsequence('', 'abc'), true);
assert.equal(isSubsequence('abc', ''), false);
assert.equal(isSubsequence('abc', 'abc'), true);
assert.equal(isSubsequence('aaa', 'aabca'), true); // additional test: repeated letters
console.log('Solution 08: all tests passed');
```

**Approach:** The finger on `big` (`bigIndex`) walks through every letter exactly once. The finger on `small` (`smallIndex`) always points at the next letter we still need to find. When the current letter of `big` equals the needed letter we have found it, so `smallIndex` moves forward. Matching each needed letter at the earliest possible position is always safe, because taking an earlier match leaves the most letters of `big` available for the rest. At the end, `small` is a subsequence exactly when every one of its letters was found, that is, when `smallIndex` reached `small.length`.

**Dry run:** `small = 'ace'`, `big = 'abcde'`.

| bigIndex | big[bigIndex] | letter needed | match? | smallIndex after |
|---|---|---|---|---|
| 0 | a | a (small[0]) | yes | 1 |
| 1 | b | c (small[1]) | no | 1 |
| 2 | c | c (small[1]) | yes | 2 |
| 3 | d | e (small[2]) | no | 2 |
| 4 | e | e (small[2]) | yes | 3 |

`smallIndex` is 3, which equals `small.length`, so the answer is `true`.

**Time complexity:** O(n), where n is `big.length`. Each letter of `big` is looked at once.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty `small` is always a subsequence (`smallIndex` starts equal to `small.length`). Empty `big` with non-empty `small` is `false`. The check `smallIndex < small.length` keeps us from reading past the end of `small` after it is fully matched.

**Additional test:** `isSubsequence('aaa', 'aabca')` is `true`: the three `a` letters are at positions 0, 1 and 4 (also asserted above).

### Solution 09: Merge Strings Alternately

```js
const assert = require('node:assert/strict');

function mergeAlternately(first, second) {
  const pieces = [];
  let firstIndex = 0;
  let secondIndex = 0;

  while (firstIndex < first.length && secondIndex < second.length) {
    pieces.push(first[firstIndex]);
    pieces.push(second[secondIndex]);
    firstIndex += 1;
    secondIndex += 1;
  }

  // At most one of the two strings still has letters.
  while (firstIndex < first.length) {
    pieces.push(first[firstIndex]);
    firstIndex += 1;
  }
  while (secondIndex < second.length) {
    pieces.push(second[secondIndex]);
    secondIndex += 1;
  }
  return pieces.join('');
}

assert.equal(mergeAlternately('abc', 'pqr'), 'apbqcr');
assert.equal(mergeAlternately('ab', 'pqrs'), 'apbqrs');
assert.equal(mergeAlternately('abcd', 'pq'), 'apbqcd');
assert.equal(mergeAlternately('', 'xy'), 'xy');
assert.equal(mergeAlternately('', ''), '');
assert.equal(mergeAlternately('z', 'z'), 'zz'); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** Give each string its own index. While both indexes are inside their strings, take one letter from each, `first` before `second`. When the loop ends, one string is used up and the other may still have letters, so two small loops append whichever tail remains. Letters are collected in an array and joined once at the end, which is cheaper than building the string with repeated `+=` in a long loop.

**Dry run:** `first = 'ab'`, `second = 'pqrs'`.

| Step | firstIndex | secondIndex | action | pieces after |
|---|---|---|---|---|
| 1 | 0 | 0 | take `a`, then `p`; move both | a, p |
| 2 | 1 | 1 | take `b`, then `q`; move both | a, p, b, q |
| 3 | 2 | 2 | `first` is used up, so the main loop ends | a, p, b, q |
| 4 | 2 | 2 | first tail loop has nothing; second tail loop takes `r` | a, p, b, q, r |
| 5 | 2 | 3 | second tail loop takes `s` | a, p, b, q, r, s |

The result is `'apbqrs'`.

**Time complexity:** O(n + m), where n and m are the string lengths.

**Space complexity:** O(n + m) for the result. Beyond the output the auxiliary space is O(1) in terms of variables, although the temporary `pieces` array is as large as the output.

**Edge cases:** Either or both strings empty. Equal lengths (both tail loops do nothing). A much longer string (a long tail is appended).

**Additional test:** `mergeAlternately('z', 'z')` is `'zz'` (also asserted above).

### Solution 10: Pair Up the Ends

```js
const assert = require('node:assert/strict');

function pairUpEnds(numbers) {
  const sums = [];
  let left = 0;
  let right = numbers.length - 1;

  while (left < right) {
    sums.push(numbers[left] + numbers[right]);
    left += 1;
    right -= 1;
  }

  // For an odd length the pointers stop on the same middle element, which has no partner.
  if (left === right) {
    sums.push(numbers[left]);
  }
  return sums;
}

assert.deepEqual(pairUpEnds([1, 2, 3, 4, 5]), [6, 6, 3]);
assert.deepEqual(pairUpEnds([1, 2, 3, 4]), [5, 5]);
assert.deepEqual(pairUpEnds([7]), [7]);
assert.deepEqual(pairUpEnds([]), []);
const original = [10, 20, 30];
assert.deepEqual(pairUpEnds(original), [40, 20]); // additional test
assert.deepEqual(original, [10, 20, 30]); // the input is not changed
console.log('Solution 10: all tests passed');
```

**Approach:** Opposite-end pointers visit the outer pair first, then the next pair inward. The loop `while (left < right)` handles every full pair. After the loop, for an even length the pointers have crossed (`left > right`), so nothing is left. For an odd length they have met on the middle element (`left === right`), which is pushed as it is.

**Dry run:** `numbers = [1, 2, 3, 4, 5]`.

| Step | left | right | action | sums after |
|---|---|---|---|---|
| 1 | 0 | 4 | 1 + 5 = 6, move both | 6 |
| 2 | 1 | 3 | 2 + 4 = 6, move both | 6, 6 |
| 3 | 2 | 2 | `left < right` is false, loop ends | 6, 6 |
| 4 | 2 | 2 | `left === right`, push the middle number 3 | 6, 6, 3 |

**Time complexity:** O(n), about n / 2 passes.

**Space complexity:** O(n) for the result array (about n / 2 values). Auxiliary space beyond the output is O(1).

**Edge cases:** Empty array: `right` is -1, so the loop does not run, and `left === right` is false (0 and -1), so the result is `[]`. One element: the loop does not run, `left === right` is true, so the single number is returned. Even length: pointers cross, no middle element.

**Additional test:** `pairUpEnds([10, 20, 30])` is `[40, 20]`, and the input stays `[10, 20, 30]` (also asserted above).

### Solution 11: Fix the Pair Hunter

```js
const assert = require('node:assert/strict');

function pairHunter(sortedNumbers, target) {
  let left = 0;
  let right = sortedNumbers.length - 1;

  while (left < right) {
    const sum = sortedNumbers[left] + sortedNumbers[right];
    if (sum === target) {
      return [left + 1, right + 1];
    }
    if (sum < target) {
      left += 1; // a bigger left number is needed
    } else {
      right -= 1; // a smaller right number is needed
    }
  }
  return [];
}

assert.deepEqual(pairHunter([2, 7, 11, 15], 9), [1, 2]);
assert.deepEqual(pairHunter([1, 3, 4, 8], 12), [3, 4]);
assert.deepEqual(pairHunter([1, 2, 3], 7), []);
assert.deepEqual(pairHunter([5], 5), []);
assert.deepEqual(pairHunter([], 0), []);
assert.deepEqual(pairHunter([-4, -1, 0, 3], -1), [1, 4]); // additional test: negative numbers
console.log('Solution 11: all tests passed');
```

**Approach:** The bug in the starter code is that it moves **both** pointers whenever the sum is not the target. That throws away two elements per check, but a single comparison only justifies discarding one. When the sum is too small, only the left number is known to be useless (it is too small even with the biggest partner), so only `left` may move. When the sum is too big, only the right number is known to be useless, so only `right` may move. With exactly one pointer moving per pass, nothing that could be part of an answer is ever skipped.

**Dry run:** `sortedNumbers = [1, 3, 4, 8]`, `target = 12`. (The buggy version checks `1 + 8 = 9`, moves both pointers, checks `3 + 4 = 7`, and gives up, never looking at `4 + 8`.)

| Step | left | right | sum | decision |
|---|---|---|---|---|
| 1 | 0 | 3 | 1 + 8 = 9 | too small, so left becomes 1 |
| 2 | 1 | 3 | 3 + 8 = 11 | too small, so left becomes 2 |
| 3 | 2 | 3 | 4 + 8 = 12 | equal, so return `[3, 4]` (1-based positions) |

**Time complexity:** O(n). Every pass moves one pointer, so there are at most n - 1 passes.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two numbers returns `[]`. No pair returns `[]` after the pointers meet. The returned positions are 1-based (`left + 1`, `right + 1`).

**Additional test:** `pairHunter([-4, -1, 0, 3], -1)` is `[1, 4]`, because `-4 + 3 = -1` (also asserted above).

### Solution 12: Squash Runs of Zeros

```js
const assert = require('node:assert/strict');

function squashZeroRuns(numbers) {
  let writeIndex = 0;

  for (let readIndex = 0; readIndex < numbers.length; readIndex += 1) {
    const current = numbers[readIndex];
    const lastWrittenIsZero = writeIndex > 0 && numbers[writeIndex - 1] === 0;
    const isRepeatedZero = current === 0 && lastWrittenIsZero;

    if (!isRepeatedZero) {
      numbers[writeIndex] = current;
      writeIndex += 1;
    }
  }
  return writeIndex;
}

// Test helper: returns the count and the meaningful front part.
function run(numbers) {
  const kept = squashZeroRuns(numbers);
  return { kept, front: numbers.slice(0, kept) };
}

assert.deepEqual(run([0, 0, 1, 0, 0, 0, 2, 0]), { kept: 5, front: [0, 1, 0, 2, 0] });
assert.deepEqual(run([5, 5, 0, 0]), { kept: 3, front: [5, 5, 0] });
assert.deepEqual(run([0, 0, 0]), { kept: 1, front: [0] });
assert.deepEqual(run([]), { kept: 0, front: [] });
assert.deepEqual(run([0]), { kept: 1, front: [0] }); // additional test
assert.deepEqual(run([1, 2, 3]), { kept: 3, front: [1, 2, 3] });
console.log('Solution 12: all tests passed');
```

**Approach:** This is the reader and writer pattern with a rule that looks **backward at what has already been written**. A zero is a repeat if the number most recently written is also zero, and repeats are skipped. Everything else is copied. The check uses `numbers[writeIndex - 1]` (the output so far), not the number just before the reader, because the output is what must not contain two zeros in a row. The guard `writeIndex > 0` prevents reading index -1 on the very first number.

**Dry run:** `numbers = [0, 0, 1, 0, 0, 0, 2, 0]`.

| readIndex | current | last written | action | writeIndex after | array after the step |
|---|---|---|---|---|---|
| 0 | 0 | none | keep, write to slot 0 | 1 | 0, 0, 1, 0, 0, 0, 2, 0 |
| 1 | 0 | 0 | repeated zero, skip | 1 | 0, 0, 1, 0, 0, 0, 2, 0 |
| 2 | 1 | 0 | keep, write to slot 1 | 2 | 0, 1, 1, 0, 0, 0, 2, 0 |
| 3 | 0 | 1 | keep, write to slot 2 | 3 | 0, 1, 0, 0, 0, 0, 2, 0 |
| 4 | 0 | 0 | repeated zero, skip | 3 | 0, 1, 0, 0, 0, 0, 2, 0 |
| 5 | 0 | 0 | repeated zero, skip | 3 | 0, 1, 0, 0, 0, 0, 2, 0 |
| 6 | 2 | 0 | keep, write to slot 3 | 4 | 0, 1, 0, 2, 0, 0, 2, 0 |
| 7 | 0 | 2 | keep, write to slot 4 | 5 | 0, 1, 0, 2, 0, 0, 2, 0 |

The function returns 5 and the first five slots are `0, 1, 0, 2, 0`.

**Time complexity:** O(n), one pass.

**Space complexity:** O(1) auxiliary. The result is written into the input array.

**Edge cases:** Empty array returns 0. A single zero is kept. Repeated non-zero numbers such as `5, 5` are never squashed. All zeros collapse to one.

**Additional test:** `run([0])` keeps one zero and `run([1, 2, 3])` keeps all three numbers (both asserted above).

### Solution 13: Trim Both Ends by Hand

```js
const assert = require('node:assert/strict');

function trimByHand(text) {
  let left = 0;
  let right = text.length - 1;

  while (left <= right && text[left] === ' ') {
    left += 1;
  }
  while (right >= left && text[right] === ' ') {
    right -= 1;
  }
  return text.slice(left, right + 1);
}

assert.equal(trimByHand('  hello world  '), 'hello world');
assert.equal(trimByHand('a'), 'a');
assert.equal(trimByHand('     '), '');
assert.equal(trimByHand(''), '');
assert.equal(trimByHand(' a b '), 'a b'); // additional test: a space in the middle stays
assert.equal(trimByHand('no spaces at the ends'), 'no spaces at the ends');
console.log('Solution 13: all tests passed');
```

**Approach:** The two pointers do independent jobs. The first loop walks `left` rightward over leading spaces and stops on the first non-space character. The second loop walks `right` leftward over trailing spaces and stops on the last non-space character. `slice(left, right + 1)` then returns the part between them (the end index of `slice` is not included, hence the `+ 1`). The guards `left <= right` and `right >= left` stop the pointers from running past each other when the text is made only of spaces.

**Dry run:** `text = '  hi  '` (two spaces, `hi`, two spaces; length 6).

| Step | left | right | action |
|---|---|---|---|
| start | 0 | 5 | |
| 1 | 0 | 5 | `text[0]` is a space, so left becomes 1 |
| 2 | 1 | 5 | `text[1]` is a space, so left becomes 2 |
| 3 | 2 | 5 | `text[2]` is `h`, left loop stops |
| 4 | 2 | 5 | `text[5]` is a space, so right becomes 4 |
| 5 | 2 | 4 | `text[4]` is a space, so right becomes 3 |
| 6 | 2 | 3 | `text[3]` is `i`, right loop stops |
| 7 | 2 | 3 | return `text.slice(2, 4)`, which is `'hi'` |

**Time complexity:** O(n) in the worst case (a text of spaces). Reading the characters is O(n). `slice` copies the result, which is also O(n).

**Space complexity:** O(n) for the returned substring. Auxiliary space beyond the output is O(1).

**Edge cases:** Empty string: `right = -1`, both loops are skipped, and `slice(0, 0)` is `''`. All spaces: the first loop moves `left` past the last index, so the guard `right >= left` of the second loop is false at once, and `slice` returns `''`. No spaces at the ends: nothing moves.

**Additional test:** `trimByHand(' a b ')` is `'a b'`: the middle space is kept (also asserted above).

### Solution 14: Reverse Only the Letters

```js
const assert = require('node:assert/strict');

function isAsciiLetter(character) {
  const lower = character.toLowerCase();
  return lower >= 'a' && lower <= 'z';
}

function reverseLettersOnly(text) {
  const characters = text.split('');
  let left = 0;
  let right = characters.length - 1;

  while (left < right) {
    if (!isAsciiLetter(characters[left])) {
      left += 1;
    } else if (!isAsciiLetter(characters[right])) {
      right -= 1;
    } else {
      const temporary = characters[left];
      characters[left] = characters[right];
      characters[right] = temporary;
      left += 1;
      right -= 1;
    }
  }
  return characters.join('');
}

assert.equal(reverseLettersOnly('ab-cd'), 'dc-ba');
assert.equal(reverseLettersOnly('a-bC-dEf-ghIj'), 'j-Ih-gfE-dCba');
assert.equal(reverseLettersOnly('123'), '123');
assert.equal(reverseLettersOnly(''), '');
assert.equal(reverseLettersOnly('a-b-c'), 'c-b-a'); // additional test: skips on both sides
console.log('Solution 14: all tests passed');
```

**Approach:** Strings are immutable in JavaScript, so the text is split into an array of characters. The two pointers walk inward as in a normal reverse, but a pointer standing on a non-letter is simply moved past it without swapping, because that character must stay where it is. A swap only happens when **both** pointers stand on letters. Skipped characters are never touched, so they keep their positions.

**Dry run:** `text = 'a-b-c'`, characters `a, -, b, -, c`.

| Step | left | right | characters[left] | characters[right] | action | array after the step |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | a | c | both letters, swap, move both | c, -, b, -, a |
| 2 | 1 | 3 | - | - | left is not a letter, left becomes 2 | c, -, b, -, a |
| 3 | 2 | 3 | b | - | right is not a letter, right becomes 2 | c, -, b, -, a |
| 4 | 2 | 2 | | | `left < right` is false, stop | c, -, b, -, a |

The result is `'c-b-a'`.

**Time complexity:** O(n). Each pass moves at least one pointer.

**Space complexity:** O(n) auxiliary, for the array of characters (strings cannot be changed in place). The pointer logic itself uses O(1) extra.

**Edge cases:** No letters at all (nothing is swapped). A single letter (pointers meet immediately). Letters in upper and lower case are both letters. Only ASCII characters are expected, as the constraints promise.

**Additional test:** `reverseLettersOnly('a-b-c')` is `'c-b-a'` (also asserted above).

### Solution 15: Separate Evens and Odds

```js
const assert = require('node:assert/strict');

function separateEvensOdds(numbers) {
  let left = 0;
  let right = numbers.length - 1;

  while (left < right) {
    if (numbers[left] % 2 === 0) {
      left += 1; // already in the even section
    } else if (numbers[right] % 2 !== 0) {
      right -= 1; // already in the odd section
    } else {
      // numbers[left] is odd and numbers[right] is even: both are misplaced.
      const temporary = numbers[left];
      numbers[left] = numbers[right];
      numbers[right] = temporary;
      left += 1;
      right -= 1;
    }
  }
}

// Test helper: checks that no odd number comes before an even number and that nothing was lost.
function assertSeparated(result, original) {
  let seenOdd = false;
  for (const number of result) {
    if (number % 2 !== 0) {
      seenOdd = true;
    } else {
      assert.equal(seenOdd, false); // an even number after an odd number would be wrong
    }
  }
  const sortedResult = result.slice().sort((a, b) => a - b);
  const sortedOriginal = original.slice().sort((a, b) => a - b);
  assert.deepEqual(sortedResult, sortedOriginal);
}

const cases = [[3, 1, 2, 4], [2, 4], [], [1, 3], [3, 8, 5, 2, 7, 4], [-3, -2, 5, 6], [0, 1]];
for (const original of cases) {
  const working = original.slice();
  separateEvensOdds(working);
  assertSeparated(working, original);
}

const example = [3, 1, 2, 4];
separateEvensOdds(example);
assert.deepEqual(example, [4, 2, 1, 3]); // the exact result of this algorithm
const negatives = [-3, -2, 5, 6]; // additional test: negative odd numbers
separateEvensOdds(negatives);
assert.deepEqual(negatives, [6, -2, 5, -3]);
console.log('Solution 15: all tests passed');
```

**Approach:** The array is split into an even section on the left and an odd section on the right. `left` skips even numbers (already correct) and `right` skips odd numbers (already correct). When `left` stands on an odd number and `right` stands on an even number, both are in the wrong section, and one swap fixes both. Every swap puts two numbers into their final section, so the loop finishes after at most n / 2 swaps. Oddness is tested with `% 2 !== 0`, which is true for `-3` (because `-3 % 2` is `-1`), whereas `% 2 === 1` would wrongly treat `-3` as even.

**Dry run:** `numbers = [3, 8, 5, 2, 7, 4]`.

| Step | left | right | numbers[left] | numbers[right] | action | array after the step |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 3 (odd) | 4 (even) | swap, move both | 4, 8, 5, 2, 7, 3 |
| 2 | 1 | 4 | 8 (even) | 7 | left is even, left becomes 2 | 4, 8, 5, 2, 7, 3 |
| 3 | 2 | 4 | 5 (odd) | 7 (odd) | right is odd, right becomes 3 | 4, 8, 5, 2, 7, 3 |
| 4 | 2 | 3 | 5 (odd) | 2 (even) | swap, move both | 4, 8, 2, 5, 7, 3 |
| 5 | 3 | 2 | | | `left < right` is false, stop | 4, 8, 2, 5, 7, 3 |

Evens `4, 8, 2` come first, odds `5, 7, 3` last.

**Time complexity:** O(n). Each pass moves at least one pointer, and the pointers cover n positions in total.

**Space complexity:** O(1) auxiliary. The swaps happen inside the input array.

**Edge cases:** Empty array and single element (nothing to do). All even or all odd (one pointer simply walks across). Zero counts as even. Negative numbers work because of the `!== 0` test.

**Additional test:** `[-3, -2, 5, 6]` becomes `[6, -2, 5, -3]` (also asserted above).

### Solution 16: Minimum Changes to Make a Palindrome

```js
const assert = require('node:assert/strict');

function minChangesForPalindrome(text) {
  let changes = 0;
  let left = 0;
  let right = text.length - 1;

  while (left < right) {
    if (text[left] !== text[right]) {
      changes += 1;
    }
    left += 1;
    right -= 1;
  }
  return changes;
}

assert.equal(minChangesForPalindrome('abcd'), 2);
assert.equal(minChangesForPalindrome('abca'), 1);
assert.equal(minChangesForPalindrome('racecar'), 0);
assert.equal(minChangesForPalindrome(''), 0);
assert.equal(minChangesForPalindrome('ab'), 1);
assert.equal(minChangesForPalindrome('abcba'), 0); // additional test: odd length, middle letter is free
console.log('Solution 16: all tests passed');
```

**Approach:** A string is a palindrome exactly when every mirrored pair (the first and last, the second and second-to-last, and so on) is equal. A mismatched pair needs at least one replacement, because the two characters are different. One replacement is enough: change either character to equal the other. A replacement affects one character, so it can repair only one pair, and the pairs do not share characters. Therefore the minimum is the number of mismatched pairs. The middle character of an odd-length string pairs with itself and never needs changing.

**Dry run:** `text = 'abcd'`.

| Step | left | right | text[left] | text[right] | mismatch? | changes after |
|---|---|---|---|---|---|---|
| 1 | 0 | 3 | a | d | yes | 1 |
| 2 | 1 | 2 | b | c | yes | 2 |
| 3 | 2 | 1 | | | `left < right` is false, stop | 2 |

**Time complexity:** O(n), about n / 2 comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-character strings need 0 changes. Odd lengths ignore the middle letter. Every pair different gives `floor(n / 2)`.

**Additional test:** `minChangesForPalindrome('abcba')` is `0` (also asserted above).

### Solution 17: Mirror Arrays

```js
const assert = require('node:assert/strict');

function areMirrorImages(first, second) {
  if (first.length !== second.length) {
    return false;
  }

  let firstIndex = 0;
  let secondIndex = second.length - 1;

  while (firstIndex < first.length) {
    if (first[firstIndex] !== second[secondIndex]) {
      return false;
    }
    firstIndex += 1;
    secondIndex -= 1;
  }
  return true;
}

assert.equal(areMirrorImages([1, 2, 3], [3, 2, 1]), true);
assert.equal(areMirrorImages([1, 2, 3], [1, 2, 3]), false);
assert.equal(areMirrorImages([1, 2], [2, 1, 0]), false);
assert.equal(areMirrorImages([], []), true);
assert.equal(areMirrorImages([7], [7]), true);
assert.equal(areMirrorImages([1, 2, 1], [1, 2, 1]), true); // additional test: a palindrome array mirrors itself
console.log('Solution 17: all tests passed');
```

**Approach:** If `second` is `first` backwards, then `first[0]` equals the **last** item of `second`, `first[1]` equals the second-to-last item of `second`, and so on. So one pointer walks up through `first` while another walks down through `second`. Arrays of different lengths can never be mirrors, which is checked first so that the pointers never read outside an array. The first pair that disagrees ends the search.

**Dry run:** `first = [1, 2, 3]`, `second = [3, 2, 1]`.

| Step | firstIndex | secondIndex | first[firstIndex] | second[secondIndex] | result |
|---|---|---|---|---|---|
| 1 | 0 | 2 | 1 | 1 | equal, move on |
| 2 | 1 | 1 | 2 | 2 | equal, move on |
| 3 | 2 | 0 | 3 | 3 | equal, move on |
| 4 | 3 | -1 | | | `firstIndex < first.length` is false, return `true` |

**Time complexity:** O(n), one comparison per pair.

**Space complexity:** O(1) auxiliary. No reversed copy is made.

**Edge cases:** Different lengths return `false` at once. Two empty arrays are mirrors (the loop never runs). A palindrome-shaped array mirrors itself.

**Additional test:** `areMirrorImages([1, 2, 1], [1, 2, 1])` is `true` (also asserted above).

### Solution 18: Compare Text Ignoring Spaces

```js
const assert = require('node:assert/strict');

function sameIgnoringSpaces(first, second) {
  let firstIndex = 0;
  let secondIndex = 0;

  while (firstIndex < first.length || secondIndex < second.length) {
    while (firstIndex < first.length && first[firstIndex] === ' ') {
      firstIndex += 1;
    }
    while (secondIndex < second.length && second[secondIndex] === ' ') {
      secondIndex += 1;
    }

    const firstDone = firstIndex === first.length;
    const secondDone = secondIndex === second.length;
    if (firstDone || secondDone) {
      return firstDone && secondDone;
    }
    if (first[firstIndex] !== second[secondIndex]) {
      return false;
    }
    firstIndex += 1;
    secondIndex += 1;
  }
  return true;
}

assert.equal(sameIgnoringSpaces('a b c', 'abc'), true);
assert.equal(sameIgnoringSpaces('he llo', 'hell o'), true);
assert.equal(sameIgnoringSpaces('ab', 'a b c'), false);
assert.equal(sameIgnoringSpaces('', '   '), true);
assert.equal(sameIgnoringSpaces('a ', 'b'), false);
assert.equal(sameIgnoringSpaces('x  y', 'xy '), true); // additional test: several spaces in a row
console.log('Solution 18: all tests passed');
```

**Approach:** Each string gets its own pointer. At the start of every round each pointer first skips its spaces, so each one stands on the next real letter or at the end of its string. If either string is finished, the texts are equal only if the **other one is finished too**. Otherwise the two letters must be equal, and then both pointers step past them. No cleaned-up copies are created.

**Dry run:** `first = 'a b c'`, `second = 'abc'`.

| Round | firstIndex (after skipping) | secondIndex (after skipping) | letters compared | result |
|---|---|---|---|---|
| 1 | 0 | 0 | a and a | equal, both move: 1 and 1 |
| 2 | 2 (skipped the space at 1) | 1 | b and b | equal, both move: 3 and 2 |
| 3 | 4 (skipped the space at 3) | 2 | c and c | equal, both move: 5 and 3 |
| end | 5 | 3 | | both pointers are at the end, so the loop condition is false, return `true` |

**Time complexity:** O(n + m), where n and m are the lengths. Each pointer only moves forward.

**Space complexity:** O(1) auxiliary. Compare with `first.split(' ').join('') === second.split(' ').join('')`, which is shorter but builds two new strings (O(n + m) extra space).

**Edge cases:** Both empty (true). One string only spaces and the other empty (true). One string finishes first (false, unless the other has only spaces left, which the skipping loops consume before the check).

**Additional test:** `sameIgnoringSpaces('x  y', 'xy ')` is `true` (also asserted above).

### Solution 19: Trace the Pointer Path

```js
const assert = require('node:assert/strict');

function tracePairSearch(sortedNumbers, target) {
  const path = [];
  let left = 0;
  let right = sortedNumbers.length - 1;

  while (left < right) {
    path.push([left, right]);
    const sum = sortedNumbers[left] + sortedNumbers[right];
    if (sum === target) {
      return path;
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return path;
}

const numbers = [2, 3, 7, 10, 12, 18];
assert.deepEqual(tracePairSearch(numbers, 20), [[0, 5]]);
assert.deepEqual(tracePairSearch(numbers, 17), [[0, 5], [0, 4], [1, 4], [2, 4], [2, 3]]);
assert.deepEqual(tracePairSearch(numbers, 100), [[0, 5], [1, 5], [2, 5], [3, 5], [4, 5]]);
assert.deepEqual(tracePairSearch([5], 5), []);
assert.deepEqual(tracePairSearch([], 1), []);
// Additional test: the path never has more than n - 1 entries.
assert.equal(tracePairSearch(numbers, 1).length, 5);
assert.equal(tracePairSearch(numbers, 100).length <= numbers.length - 1, true);
console.log('Solution 19: all tests passed');
```

**Approach:** This is the standard pair search with one extra line: before each sum is examined, the current `[left, right]` is recorded. Predicting the path by hand first shows the rule at work: a sum that is too small moves `left` right, and a sum that is too big moves `right` left. The path length is at most `n - 1` because the pointers start `n - 1` positions apart, and each check moves exactly one pointer by one position until they meet.

**Dry run:** `sortedNumbers = [2, 3, 7, 10, 12, 18]`, `target = 17`.

| Step | left | right | sum | decision | path after the step |
|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 + 18 = 20 | too big, right becomes 4 | [0,5] |
| 2 | 0 | 4 | 2 + 12 = 14 | too small, left becomes 1 | [0,5] [0,4] |
| 3 | 1 | 4 | 3 + 12 = 15 | too small, left becomes 2 | [0,5] [0,4] [1,4] |
| 4 | 2 | 4 | 7 + 12 = 19 | too big, right becomes 3 | [0,5] [0,4] [1,4] [2,4] |
| 5 | 2 | 3 | 7 + 10 = 17 | equal, return the path | [0,5] [0,4] [1,4] [2,4] [2,3] |

**Time complexity:** O(n). The path has at most n - 1 entries and each costs O(1) to record.

**Space complexity:** O(n) for the returned path (at most n - 1 entries of two numbers). Auxiliary space beyond the output is O(1).

**Edge cases:** Fewer than two numbers: the loop does not run, so the path is empty. A match on the very first check returns a path of one entry. No match returns all n - 1 checks.

**Additional test:** For target `1` on the six-number array, every sum is too big, so only `right` moves and the path has exactly 5 entries (asserted above), which is `n - 1`.

### Solution 20: Ends With Suffix

```js
const assert = require('node:assert/strict');

function endsWithSuffix(text, suffix) {
  if (suffix.length > text.length) {
    return false;
  }

  let textIndex = text.length - 1;
  let suffixIndex = suffix.length - 1;

  while (suffixIndex >= 0) {
    if (text[textIndex] !== suffix[suffixIndex]) {
      return false;
    }
    textIndex -= 1;
    suffixIndex -= 1;
  }
  return true;
}

assert.equal(endsWithSuffix('JavaScript', 'Script'), true);
assert.equal(endsWithSuffix('JavaScript', 'script'), false);
assert.equal(endsWithSuffix('abc', ''), true);
assert.equal(endsWithSuffix('ab', 'xab'), false);
assert.equal(endsWithSuffix('abc', 'abc'), true);
assert.equal(endsWithSuffix('', ''), true); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** The end of `text` must equal `suffix` letter for letter. If the suffix is longer than the text, that is impossible, so we return `false` first. Otherwise one pointer starts on the last letter of `text` and one on the last letter of `suffix`, and both walk left. The first pair of letters that differ proves the answer is `false`. When the suffix pointer has moved past the first letter of `suffix` (`suffixIndex` is -1), every letter matched. The text pointer is never ahead of its end, because the suffix is not longer than the text.

**Dry run:** `text = 'JavaScript'`, `suffix = 'Script'`.

| Step | textIndex | suffixIndex | text[textIndex] | suffix[suffixIndex] | result |
|---|---|---|---|---|---|
| 1 | 9 | 5 | t | t | equal, move both left |
| 2 | 8 | 4 | p | p | equal |
| 3 | 7 | 3 | i | i | equal |
| 4 | 6 | 2 | r | r | equal |
| 5 | 5 | 1 | c | c | equal |
| 6 | 4 | 0 | S | S | equal, suffixIndex becomes -1 |
| end | 3 | -1 | | | the loop stops, return `true` |

**Time complexity:** O(k), where k is the suffix length (at most k comparisons).

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty suffix is always a suffix (the loop never runs). A suffix longer than the text is `false`. Two empty strings give `true`.

**Additional test:** `endsWithSuffix('', '')` is `true` (also asserted above).

### Solution 21: Squares of a Sorted Array

The straightforward idea comes first: square every number, then sort.

```js
const assert = require('node:assert/strict');

function sortedSquares(sortedNumbers) {
  const squares = sortedNumbers.map((number) => number * number);
  squares.sort((a, b) => a - b);
  return squares;
}

assert.deepEqual(sortedSquares([-4, -1, 0, 3, 10]), [0, 1, 9, 16, 100]);
assert.deepEqual(sortedSquares([-7, -3, 2, 3, 11]), [4, 9, 9, 49, 121]);
assert.deepEqual(sortedSquares([5]), [25]);
assert.deepEqual(sortedSquares([]), []);
const original = [-2, 1];
assert.deepEqual(sortedSquares(original), [1, 4]); // additional test
assert.deepEqual(original, [-2, 1]); // the input is not changed
console.log('Solution 21: all tests passed (brute force)');
```

**Approach:** `map` builds a new array of squares, which already keeps the input untouched. Negative numbers become large squares in the wrong place, so a sort with a numeric comparator puts them in order. It is correct but ignores the fact that the input was already sorted.

**Dry run:** `[-4, -1, 0, 3, 10]`.

| Step | action | array |
|---|---|---|
| 1 | square every number | 16, 1, 0, 9, 100 |
| 2 | sort ascending | 0, 1, 9, 16, 100 |

**Time complexity:** O(n log n), dominated by the sort.

**Space complexity:** O(n) for the new array (the output). Sorting may use extra memory inside the engine; we do not count it separately.

**Edge cases:** Empty array (empty result). One element. All negative numbers (the squares come out in reverse order, so the sort is really needed). Zero.

**Additional test:** `sortedSquares([-2, 1])` is `[1, 4]` and the input stays `[-2, 1]` (also asserted above).

#### Improved approach: two pointers filling from the back

The input is sorted, so the biggest square is at one of the two ends. Compare the squares at both ends, put the bigger one in the last free slot, and move the pointer that supplied it. No sort is needed.

```js
const assert = require('node:assert/strict');

function sortedSquares(sortedNumbers) {
  const length = sortedNumbers.length;
  const squares = new Array(length).fill(0);
  let left = 0;
  let right = length - 1;

  for (let writeIndex = length - 1; writeIndex >= 0; writeIndex -= 1) {
    const leftSquare = sortedNumbers[left] * sortedNumbers[left];
    const rightSquare = sortedNumbers[right] * sortedNumbers[right];
    if (leftSquare > rightSquare) {
      squares[writeIndex] = leftSquare;
      left += 1;
    } else {
      squares[writeIndex] = rightSquare;
      right -= 1;
    }
  }
  return squares;
}

assert.deepEqual(sortedSquares([-4, -1, 0, 3, 10]), [0, 1, 9, 16, 100]);
assert.deepEqual(sortedSquares([-7, -3, 2, 3, 11]), [4, 9, 9, 49, 121]);
assert.deepEqual(sortedSquares([5]), [25]);
assert.deepEqual(sortedSquares([]), []);
assert.deepEqual(sortedSquares([-5, -4, -3]), [9, 16, 25]); // all negative
assert.deepEqual(sortedSquares([0, 0, 2]), [0, 0, 4]);
console.log('Solution 21: all tests passed (two pointers)');
```

**Dry run of the improved approach:** `[-4, -1, 0, 3, 10]`.

| writeIndex | left | right | leftSquare | rightSquare | taken | squares after |
|---|---|---|---|---|---|---|
| 4 | 0 | 4 | 16 | 100 | right (100), right becomes 3 | _, _, _, _, 100 |
| 3 | 0 | 3 | 16 | 9 | left (16), left becomes 1 | _, _, _, 16, 100 |
| 2 | 1 | 3 | 1 | 9 | right (9), right becomes 2 | _, _, 9, 16, 100 |
| 1 | 1 | 2 | 1 | 0 | left (1), left becomes 2 | _, 1, 9, 16, 100 |
| 0 | 2 | 2 | 0 | 0 | tie goes to right (0), right becomes 1 | 0, 1, 9, 16, 100 |

(The underscore marks a slot that still holds its initial 0.)

**Time complexity of the improved approach:** O(n). One pass fills n slots and each slot costs O(1).

**Space complexity of the improved approach:** O(n) for the output array. Auxiliary space beyond the output is O(1).

**Trade-offs:** The sort-based version is one short line of logic that is clearly correct, and for small inputs the difference is invisible. The pointer version is faster for large inputs (O(n) against O(n log n)) but it depends on the input being sorted: if the input were not sorted, the largest square could be anywhere. Both need O(n) space for the answer. The pointer version is also a good template for any problem where "the extremes come from the ends".

### Solution 22: Closest Pair Sum

The slow idea comes first: try every pair.

```js
const assert = require('node:assert/strict');

function closestPairSum(sortedNumbers, target) {
  let bestSum = sortedNumbers[0] + sortedNumbers[1];
  let bestDistance = Math.abs(bestSum - target);

  for (let first = 0; first < sortedNumbers.length; first += 1) {
    for (let second = first + 1; second < sortedNumbers.length; second += 1) {
      const sum = sortedNumbers[first] + sortedNumbers[second];
      const distance = Math.abs(sum - target);
      if (distance < bestDistance || (distance === bestDistance && sum < bestSum)) {
        bestSum = sum;
        bestDistance = distance;
      }
    }
  }
  return bestSum;
}

assert.equal(closestPairSum([1, 4, 8, 12], 10), 9);
assert.equal(closestPairSum([-5, -2, 3, 6], 0), 1);
assert.equal(closestPairSum([1, 5, 9], 8), 6);
assert.equal(closestPairSum([2, 5, 9, 14], 28), 23);
assert.equal(closestPairSum([3, 3], 100), 6); // additional test: only one pair exists
console.log('Solution 22: all tests passed (brute force)');
```

**Approach:** Start with the first possible pair as the best so far, then look at every pair of positions (`second` always after `first`, so each pair is looked at once). A pair becomes the new best if its distance to the target is smaller, or if the distance is equal and the sum is smaller (the tie rule).

**Dry run:** `[1, 5, 9]`, `target = 8`.

| first | second | sum | distance | best sum after | best distance after |
|---|---|---|---|---|---|
| start | | 1 + 5 = 6 | 2 | 6 | 2 |
| 0 | 1 | 6 | 2 | 6 | 2 (not smaller, and 6 is not smaller than 6) |
| 0 | 2 | 10 | 2 | 6 | 2 (tie, but 10 is larger than 6) |
| 1 | 2 | 14 | 6 | 6 | 2 |

**Time complexity:** O(n²), because there are n * (n - 1) / 2 pairs.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Exactly two numbers (one pair, which is returned). Negative sums. A tie in distance between a sum below and a sum above the target (the smaller sum wins).

**Additional test:** `closestPairSum([3, 3], 100)` is `6` (also asserted above).

#### Improved approach: converge from both ends

The sum of the two pointers tells us which way to move. If the sum is below the target, only a bigger left value can improve it; if it is above, only a smaller right value can. Each pair that is skipped is certain to be no better than a pair already looked at.

```js
const assert = require('node:assert/strict');

function closestPairSum(sortedNumbers, target) {
  let left = 0;
  let right = sortedNumbers.length - 1;
  let bestSum = sortedNumbers[left] + sortedNumbers[right];
  let bestDistance = Math.abs(bestSum - target);

  while (left < right) {
    const sum = sortedNumbers[left] + sortedNumbers[right];
    const distance = Math.abs(sum - target);
    if (distance < bestDistance || (distance === bestDistance && sum < bestSum)) {
      bestSum = sum;
      bestDistance = distance;
    }
    if (sum === target) {
      return sum;
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return bestSum;
}

assert.equal(closestPairSum([1, 4, 8, 12], 10), 9);
assert.equal(closestPairSum([-5, -2, 3, 6], 0), 1);
assert.equal(closestPairSum([1, 5, 9], 8), 6);
assert.equal(closestPairSum([2, 5, 9, 14], 28), 23);
assert.equal(closestPairSum([3, 3], 100), 6);
assert.equal(closestPairSum([1, 2, 3, 4], 5), 5); // exact hit
console.log('Solution 22: all tests passed (two pointers)');
```

**Dry run of the improved approach:** `[-5, -2, 3, 6]`, `target = 0`.

| Step | left | right | sum | distance | best sum after | decision |
|---|---|---|---|---|---|---|
| start | | | | | 1 (from -5 + 6) | |
| 1 | 0 | 3 | 1 | 1 | 1 | sum above target, right becomes 2 |
| 2 | 0 | 2 | -2 | 2 | 1 | sum below target, left becomes 1 |
| 3 | 1 | 2 | 1 | 1 | 1 (tie, 1 is not smaller than 1) | sum above target, right becomes 1 |
| 4 | 1 | 1 | | | 1 | `left < right` is false, return 1 |

**Time complexity of the improved approach:** O(n). Every pass moves one pointer and the pointers cross after at most n - 1 passes.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The brute force needs no sorted input and is simple to trust, but 5,000 numbers means about 12.5 million pair checks. The pointer version needs about 5,000 checks, but only works because the numbers are sorted. When the input arrives unsorted, sorting a copy first costs O(n log n) and the whole solution is O(n log n), still far better than O(n²). The reason it never misses the best pair: a pair that is skipped has a sum that is at least as far from the target as the pair that caused the skip, and on equal distance its sum is not smaller.

### Solution 23: Intersection of Sorted Arrays

The straightforward idea comes first: for each value of `first`, find an unused equal value in `second`.

```js
const assert = require('node:assert/strict');

function intersectSorted(first, second) {
  const result = [];
  const used = new Array(second.length).fill(false);

  for (let firstIndex = 0; firstIndex < first.length; firstIndex += 1) {
    for (let secondIndex = 0; secondIndex < second.length; secondIndex += 1) {
      if (!used[secondIndex] && second[secondIndex] === first[firstIndex]) {
        used[secondIndex] = true;
        result.push(first[firstIndex]);
        break;
      }
    }
  }
  return result;
}

assert.deepEqual(intersectSorted([1, 2, 2, 3, 5], [2, 2, 2, 5, 6]), [2, 2, 5]);
assert.deepEqual(intersectSorted([1, 3], [2, 4]), []);
assert.deepEqual(intersectSorted([4, 4], [4, 4, 4]), [4, 4]);
assert.deepEqual(intersectSorted([], [1]), []);
assert.deepEqual(intersectSorted([7, 7, 7], [7]), [7]); // additional test: smaller count wins
console.log('Solution 23: all tests passed (brute force)');
```

**Approach:** For each value in `first`, scan `second` for a value that is equal and has not been matched before (the `used` flags make sure that each value of `second` is matched at most once, which gives the "smaller of the two counts" rule). Because `first` is in ascending order, the result comes out in ascending order.

**Dry run:** `first = [1, 2, 2, 3, 5]`, `second = [2, 2, 2, 5, 6]`.

| firstIndex | value | search in second | result after |
|---|---|---|---|
| 0 | 1 | no equal value | (empty) |
| 1 | 2 | finds slot 0, marks it used | 2 |
| 2 | 2 | slot 0 is used, finds slot 1 | 2, 2 |
| 3 | 3 | no equal value | 2, 2 |
| 4 | 5 | finds slot 3 | 2, 2, 5 |

**Time complexity:** O(n * m), because each element of `first` may scan all of `second`.

**Space complexity:** O(m) for the `used` flags, plus the output.

**Edge cases:** Either array empty. No common values. One array much shorter. Many equal values.

**Additional test:** `intersectSorted([7, 7, 7], [7])` is `[7]` (also asserted above).

#### Improved approach: one pointer per array

Both arrays are sorted, so a smaller front value can never match anything that comes later in the other array. That tells us which pointer to move without searching.

```js
const assert = require('node:assert/strict');

function intersectSorted(first, second) {
  const result = [];
  let firstIndex = 0;
  let secondIndex = 0;

  while (firstIndex < first.length && secondIndex < second.length) {
    if (first[firstIndex] === second[secondIndex]) {
      result.push(first[firstIndex]);
      firstIndex += 1;
      secondIndex += 1;
    } else if (first[firstIndex] < second[secondIndex]) {
      firstIndex += 1;
    } else {
      secondIndex += 1;
    }
  }
  return result;
}

assert.deepEqual(intersectSorted([1, 2, 2, 3, 5], [2, 2, 2, 5, 6]), [2, 2, 5]);
assert.deepEqual(intersectSorted([1, 3], [2, 4]), []);
assert.deepEqual(intersectSorted([4, 4], [4, 4, 4]), [4, 4]);
assert.deepEqual(intersectSorted([], [1]), []);
assert.deepEqual(intersectSorted([7, 7, 7], [7]), [7]);
assert.deepEqual(intersectSorted([1, 2, 3], [1, 2, 3]), [1, 2, 3]);
console.log('Solution 23: all tests passed (two pointers)');
```

**Dry run of the improved approach:** `first = [1, 2, 2, 3, 5]`, `second = [2, 2, 2, 5, 6]`.

| Step | firstIndex | secondIndex | values | decision | result after |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 vs 2 | 1 is smaller, firstIndex becomes 1 | (empty) |
| 2 | 1 | 0 | 2 vs 2 | equal, keep 2, both move | 2 |
| 3 | 2 | 1 | 2 vs 2 | equal, keep 2, both move | 2, 2 |
| 4 | 3 | 2 | 3 vs 2 | 3 is bigger, secondIndex becomes 3 | 2, 2 |
| 5 | 3 | 3 | 3 vs 5 | 3 is smaller, firstIndex becomes 4 | 2, 2 |
| 6 | 4 | 3 | 5 vs 5 | equal, keep 5, both move | 2, 2, 5 |
| 7 | 5 | 4 | | `first` is used up, the loop ends | 2, 2, 5 |

**Time complexity of the improved approach:** O(n + m). Every pass moves at least one pointer and no pointer moves back.

**Space complexity of the improved approach:** O(1) auxiliary (plus the output).

**Trade-offs:** The brute force needs no sorted input, but its cost multiplies the two lengths. The pointer version adds the two lengths, which is a huge saving for big arrays (10,000 by 10,000 is 100 million steps against 20,000). It only works for **sorted** inputs. For unsorted inputs, a hash map of counts (previous topic) gives O(n + m) time with O(min(n, m)) extra space, while sorting both and then using pointers gives O(n log n + m log m) time with no map.

### Solution 24: Merge Without Repeats

The straightforward idea comes first: join, sort, and remove repeats.

```js
const assert = require('node:assert/strict');

function sortedUnion(first, second) {
  const everything = first.concat(second);
  everything.sort((a, b) => a - b);

  const union = [];
  for (const value of everything) {
    if (union.length === 0 || union[union.length - 1] !== value) {
      union.push(value);
    }
  }
  return union;
}

assert.deepEqual(sortedUnion([1, 3, 3, 5], [2, 3, 6]), [1, 2, 3, 5, 6]);
assert.deepEqual(sortedUnion([1, 1], [1]), [1]);
assert.deepEqual(sortedUnion([1, 2], [3, 4]), [1, 2, 3, 4]);
assert.deepEqual(sortedUnion([], []), []);
const left = [2, 4];
assert.deepEqual(sortedUnion(left, [4, 8]), [2, 4, 8]); // additional test
assert.deepEqual(left, [2, 4]); // the input is not changed
console.log('Solution 24: all tests passed (join and sort)');
```

**Approach:** `concat` creates a new array holding both inputs (the inputs are not changed). After sorting, equal values are neighbours, so the loop adds a value only when it differs from the last value added.

**Dry run:** `first = [1, 3, 3, 5]`, `second = [2, 3, 6]`.

| Step | action | array |
|---|---|---|
| 1 | concat | 1, 3, 3, 5, 2, 3, 6 |
| 2 | sort | 1, 2, 3, 3, 3, 5, 6 |
| 3 | keep a value only when it differs from the last kept | 1, 2, 3, 5, 6 |

**Time complexity:** O((n + m) log(n + m)) for the sort, plus O(n + m) for the pass.

**Space complexity:** O(n + m) for the joined array, plus the output.

**Edge cases:** Both empty. All values equal. Values that appear in both arrays. Negative numbers (the comparator `a - b` sorts them correctly).

**Additional test:** `sortedUnion([2, 4], [4, 8])` is `[2, 4, 8]` (also asserted above).

#### Improved approach: merge while skipping repeats

Both arrays are already sorted, so a merge hands out the values in order without any sorting. Repeats arrive next to each other, so comparing with the last value added is enough.

```js
const assert = require('node:assert/strict');

function sortedUnion(first, second) {
  const union = [];
  let firstIndex = 0;
  let secondIndex = 0;

  while (firstIndex < first.length || secondIndex < second.length) {
    let next;
    const firstIsUsedUp = firstIndex >= first.length;
    const secondIsUsedUp = secondIndex >= second.length;
    if (secondIsUsedUp || (!firstIsUsedUp && first[firstIndex] <= second[secondIndex])) {
      next = first[firstIndex];
      firstIndex += 1;
    } else {
      next = second[secondIndex];
      secondIndex += 1;
    }

    if (union.length === 0 || union[union.length - 1] !== next) {
      union.push(next);
    }
  }
  return union;
}

assert.deepEqual(sortedUnion([1, 3, 3, 5], [2, 3, 6]), [1, 2, 3, 5, 6]);
assert.deepEqual(sortedUnion([1, 1], [1]), [1]);
assert.deepEqual(sortedUnion([1, 2], [3, 4]), [1, 2, 3, 4]);
assert.deepEqual(sortedUnion([], []), []);
assert.deepEqual(sortedUnion([], [5, 5, 6]), [5, 6]);
assert.deepEqual(sortedUnion([-3, 0], [-3, 1]), [-3, 0, 1]);
console.log('Solution 24: all tests passed (merge)');
```

**Dry run of the improved approach:** `first = [1, 3, 3, 5]`, `second = [2, 3, 6]`.

| Step | firstIndex | secondIndex | next value taken | last value in union | action | union after |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 (first) | none | add | 1 |
| 2 | 1 | 0 | 2 (second, since 3 <= 2 is false) | 1 | add | 1, 2 |
| 3 | 1 | 1 | 3 (first, tie goes to first) | 2 | add | 1, 2, 3 |
| 4 | 2 | 1 | 3 (first) | 3 | repeat, skip | 1, 2, 3 |
| 5 | 3 | 1 | 3 (second, since 5 <= 3 is false) | 3 | repeat, skip | 1, 2, 3 |
| 6 | 3 | 2 | 5 (first, since 5 <= 6) | 3 | add | 1, 2, 3, 5 |
| 7 | 4 | 2 | 6 (second, first is used up) | 5 | add | 1, 2, 3, 5, 6 |

**Time complexity of the improved approach:** O(n + m). Each pass takes one value and advances one pointer.

**Space complexity of the improved approach:** O(1) auxiliary (plus the output).

**Trade-offs:** The sort-based version is shorter and still correct when the inputs are **not** sorted (it sorts them for you). The merge version avoids the O((n + m) log(n + m)) sort and the temporary joined array, but it is only correct when both inputs are already sorted ascending. A hash set would also work for unsorted input in O(n + m) time but would not produce sorted output without another sort.

### Solution 25: Palindrome After One Deletion

The straightforward idea comes first: try deleting each character.

```js
const assert = require('node:assert/strict');

function isPalindromeText(text) {
  let left = 0;
  let right = text.length - 1;
  while (left < right) {
    if (text[left] !== text[right]) {
      return false;
    }
    left += 1;
    right -= 1;
  }
  return true;
}

function almostPalindrome(text) {
  if (isPalindromeText(text)) {
    return true;
  }
  for (let removed = 0; removed < text.length; removed += 1) {
    const shorter = text.slice(0, removed) + text.slice(removed + 1);
    if (isPalindromeText(shorter)) {
      return true;
    }
  }
  return false;
}

assert.equal(almostPalindrome('aba'), true);
assert.equal(almostPalindrome('abca'), true);
assert.equal(almostPalindrome('abc'), false);
assert.equal(almostPalindrome('abcdba'), true);
assert.equal(almostPalindrome(''), true);
assert.equal(almostPalindrome('ab'), true); // additional test: deleting either letter leaves one letter
console.log('Solution 25: all tests passed (brute force)');
```

**Approach:** If the text is already a palindrome the answer is `true`. Otherwise try every possible single deletion: build the shorter string and test it with the normal pointer palindrome check.

**Dry run:** `text = 'abc'`.

| removed index | shorter string | palindrome? |
|---|---|---|
| (none) | abc | no |
| 0 | bc | no |
| 1 | ac | no |
| 2 | ab | no |

No deletion works, so the result is `false`.

**Time complexity:** O(n²). There are n deletions, and each builds a string of length n - 1 and checks it in O(n).

**Space complexity:** O(n) auxiliary for each shorter string.

**Edge cases:** Empty string and one character are already palindromes. Two different letters become a one-letter palindrome after one deletion.

**Additional test:** `almostPalindrome('ab')` is `true` (also asserted above).

#### Improved approach: pointers with one branch

Walk inward as usual. Everything outside the first mismatch already matches. At the first mismatch, one of the two mismatching characters must be the deleted one, so check just those two options on the remaining middle part.

```js
const assert = require('node:assert/strict');

function isPalindromeBetween(text, left, right) {
  while (left < right) {
    if (text[left] !== text[right]) {
      return false;
    }
    left += 1;
    right -= 1;
  }
  return true;
}

function almostPalindrome(text) {
  let left = 0;
  let right = text.length - 1;

  while (left < right) {
    if (text[left] !== text[right]) {
      return isPalindromeBetween(text, left + 1, right) || isPalindromeBetween(text, left, right - 1);
    }
    left += 1;
    right -= 1;
  }
  return true;
}

assert.equal(almostPalindrome('aba'), true);
assert.equal(almostPalindrome('abca'), true);
assert.equal(almostPalindrome('abc'), false);
assert.equal(almostPalindrome('abcdba'), true);
assert.equal(almostPalindrome(''), true);
assert.equal(almostPalindrome('ab'), true);
assert.equal(almostPalindrome('deeee'), true); // delete the first letter
assert.equal(almostPalindrome('abcdefdba'), false);
console.log('Solution 25: all tests passed (two pointers)');
```

**Dry run of the improved approach:** `text = 'abcdba'`.

| Step | left | right | text[left] | text[right] | decision |
|---|---|---|---|---|---|
| 1 | 0 | 5 | a | a | match, move both |
| 2 | 1 | 4 | b | b | match, move both |
| 3 | 2 | 3 | c | d | mismatch: try `isPalindromeBetween(text, 3, 3)` (skip the left c), which is true (a single letter), so return `true` |

**Time complexity of the improved approach:** O(n). The main walk is at most n / 2 steps, and the two helper checks together are at most n steps.

**Space complexity of the improved approach:** O(1) auxiliary. No new strings are built.

**Trade-offs:** The try-everything version is simple to believe but quadratic, which is slow for 100,000 letters (about 5 billion character reads). The pointer version is linear. The key reasoning is that the first mismatch pins the deletion down to two candidates. A common beginner bug is to return `false` at the first mismatch, forgetting the deletion, or to keep deleting more than once (which would allow more than one deletion).

### Solution 26: Valid Mountain Array

```js
const assert = require('node:assert/strict');

function isValidMountain(heights) {
  const lastIndex = heights.length - 1;
  let left = 0;
  let right = lastIndex;

  // The left pointer climbs while the next height is strictly higher.
  while (left < lastIndex && heights[left] < heights[left + 1]) {
    left += 1;
  }
  // The right pointer climbs (walking backward) while the previous height is strictly higher.
  while (right > 0 && heights[right - 1] > heights[right]) {
    right -= 1;
  }

  return left > 0 && right < lastIndex && left === right;
}

assert.equal(isValidMountain([0, 3, 2, 1]), true);
assert.equal(isValidMountain([0, 2, 3, 4, 5, 2, 1, 0]), true);
assert.equal(isValidMountain([3, 5, 5]), false);
assert.equal(isValidMountain([2, 1]), false);
assert.equal(isValidMountain([1, 2, 3]), false);
assert.equal(isValidMountain([3, 2, 1]), false);
assert.equal(isValidMountain([]), false);
assert.equal(isValidMountain([1, 3, 2]), true); // additional test: the smallest valid mountain
assert.equal(isValidMountain([1, 3, 3, 2]), false); // a flat top is not a mountain
console.log('Solution 26: all tests passed');
```

**Approach:** On a real mountain the climb from the left stops at the peak, and the climb from the right (walking backward, so also uphill) stops at the very same peak. If there is a flat step, a dip in the middle or a second hill, the two climbs stop at different places. If the "peak" is the first or last position the shape is only uphill or only downhill, which is not a mountain. So the shape is valid exactly when both pointers stop on the same position and that position is an inner one. The `lastIndex` and `> 0` guards stop the loops from reading outside the array.

**Dry run:** `heights = [0, 2, 3, 4, 5, 2, 1, 0]` (indexes 0 to 7).

| Phase | pointer | check | result |
|---|---|---|---|
| left climbs | left = 0 | 0 < 2 | left becomes 1 |
| left climbs | left = 1 | 2 < 3 | left becomes 2 |
| left climbs | left = 2 | 3 < 4 | left becomes 3 |
| left climbs | left = 3 | 4 < 5 | left becomes 4 |
| left climbs | left = 4 | 5 < 2 is false | stop at 4 |
| right climbs | right = 7 | heights[6] = 1 > heights[7] = 0 | right becomes 6 |
| right climbs | right = 6 | heights[5] = 2 > heights[6] = 1 | right becomes 5 |
| right climbs | right = 5 | heights[4] = 5 > heights[5] = 2 | right becomes 4 |
| right climbs | right = 4 | heights[3] = 4 > heights[4] = 5 is false | stop at 4 |
| final check | | left = 4, right = 4, `4 > 0`, `4 < 7` | return `true` |

**Time complexity:** O(n). Each pointer moves at most n - 1 steps.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than 3 elements can never pass: the left pointer cannot be both above 0 and equal to the right pointer while right is below the last index. A plateau (equal neighbours) stops a climb early, so the pointers disagree. All-increasing arrays end with `right < lastIndex` false. All-decreasing arrays end with `left > 0` false.

**Additional test:** `[1, 3, 2]` is the smallest mountain (`true`), and `[1, 3, 3, 2]` is `false` (both asserted above).

### Solution 27: Long Pressed Name

The idea of comparing runs of equal letters comes first.

```js
const assert = require('node:assert/strict');

// Turns 'aabccc' into [{letter:'a',count:2},{letter:'b',count:1},{letter:'c',count:3}].
function runsOf(text) {
  const runs = [];
  let start = 0;
  while (start < text.length) {
    let end = start;
    while (end < text.length && text[end] === text[start]) {
      end += 1;
    }
    runs.push({ letter: text[start], count: end - start });
    start = end;
  }
  return runs;
}

function isLongPressedName(name, typed) {
  const nameRuns = runsOf(name);
  const typedRuns = runsOf(typed);
  if (nameRuns.length !== typedRuns.length) {
    return false;
  }
  for (let index = 0; index < nameRuns.length; index += 1) {
    if (nameRuns[index].letter !== typedRuns[index].letter) {
      return false;
    }
    if (typedRuns[index].count < nameRuns[index].count) {
      return false;
    }
  }
  return true;
}

assert.equal(isLongPressedName('alex', 'aaleex'), true);
assert.equal(isLongPressedName('saeed', 'ssaaedd'), false);
assert.equal(isLongPressedName('leelee', 'lleeelee'), true);
assert.equal(isLongPressedName('abc', 'abcd'), false);
assert.equal(isLongPressedName('', ''), true);
assert.equal(isLongPressedName('a', 'aaa'), true); // additional test: a long press of a single letter
console.log('Solution 27: all tests passed (runs)');
```

**Approach:** Break both texts into runs of equal letters. A typed text is a long-pressed version of the name exactly when it has the same number of runs, the same letter in each run, and each typed run is **at least as long** as the matching name run (a long press can only add repeats, never remove them).

**Dry run:** `name = 'saeed'`, `typed = 'ssaaedd'`.

| Run number | name run | typed run | verdict |
|---|---|---|---|
| 0 | s x 1 | s x 2 | same letter, 2 >= 1, fine |
| 1 | a x 1 | a x 2 | fine |
| 2 | e x 2 | e x 1 | same letter, but 1 < 2, so return `false` |

**Time complexity:** O(n + m), where n and m are the two lengths. Each letter is looked at once while building runs.

**Space complexity:** O(n + m) for the two run lists.

**Edge cases:** Both empty (no runs, `true`). One empty and the other not (different run counts, `false`). A typed text with an extra letter at the end has a different run count.

**Additional test:** `isLongPressedName('a', 'aaa')` is `true` (also asserted above).

#### Improved approach: two pointers, no run lists

A typed letter is only allowed to do one of two things: be the next needed letter of the name, or repeat the letter typed just before it. That needs only one pointer into the name and a look at the previous typed letter.

```js
const assert = require('node:assert/strict');

function isLongPressedName(name, typed) {
  let nameIndex = 0;

  for (let typedIndex = 0; typedIndex < typed.length; typedIndex += 1) {
    if (nameIndex < name.length && typed[typedIndex] === name[nameIndex]) {
      nameIndex += 1; // the next needed letter was typed
    } else if (typedIndex > 0 && typed[typedIndex] === typed[typedIndex - 1]) {
      continue; // a long press: the same letter again
    } else {
      return false; // a letter that does not belong here
    }
  }
  return nameIndex === name.length;
}

assert.equal(isLongPressedName('alex', 'aaleex'), true);
assert.equal(isLongPressedName('saeed', 'ssaaedd'), false);
assert.equal(isLongPressedName('leelee', 'lleeelee'), true);
assert.equal(isLongPressedName('abc', 'abcd'), false);
assert.equal(isLongPressedName('', ''), true);
assert.equal(isLongPressedName('a', 'aaa'), true);
assert.equal(isLongPressedName('aab', 'ab'), false); // the name needs two a letters
assert.equal(isLongPressedName('ab', 'a'), false); // the typed text ended too early
console.log('Solution 27: all tests passed (two pointers)');
```

**Dry run of the improved approach:** `name = 'alex'`, `typed = 'aaleex'`.

| typedIndex | typed letter | needed (name[nameIndex]) | case | nameIndex after |
|---|---|---|---|---|
| 0 | a | a | matches the needed letter | 1 |
| 1 | a | l | no match, but repeats the previous typed `a` (long press) | 1 |
| 2 | l | l | matches | 2 |
| 3 | e | e | matches | 3 |
| 4 | e | x | no match, repeats the previous typed `e` | 3 |
| 5 | x | x | matches | 4 |

The loop ends and `nameIndex` is 4, which equals `name.length`, so the result is `true`.

**Time complexity of the improved approach:** O(m), where m is the length of `typed` (one pass). The final check is O(1).

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The run-comparison version mirrors the problem statement closely and is simple to explain, but it builds two lists. The pointer version needs no lists. It is subtler: the check order matters, because a typed letter that matches the needed name letter must be consumed as the "real" press first (that is why the name pointer is tested before the long-press case). Both are linear in time.

### Solution 28: Squeeze Extra Spaces

The built-in tools come first: split into words, drop the empty pieces, join with single spaces, and copy back.

```js
const assert = require('node:assert/strict');

function squeezeSpaces(characters) {
  const words = characters.join('').split(' ').filter((word) => word !== '');
  const squeezed = words.join(' ');
  for (let index = 0; index < squeezed.length; index += 1) {
    characters[index] = squeezed[index];
  }
  return squeezed.length;
}

// Test helper: runs the function on the characters of a text and returns the resulting text.
function squeezeText(text) {
  const characters = text.split('');
  const kept = squeezeSpaces(characters);
  return characters.slice(0, kept).join('');
}

assert.equal(squeezeText('  hi   you '), 'hi you');
assert.equal(squeezeText('a  b'), 'a b');
assert.equal(squeezeText('     '), '');
assert.equal(squeezeText(''), '');
assert.equal(squeezeText('one'), 'one'); // additional test: nothing to squeeze
const sample = '  hi   you '.split('');
assert.equal(squeezeSpaces(sample), 6);
console.log('Solution 28: all tests passed (split and join)');
```

**Approach:** Joining the characters gives one string. Splitting on single spaces turns every run of spaces into empty pieces, which `filter` removes. Joining the words with one space gives the squeezed text, which is copied back into the front of the array. It is short and clear, but it creates a string, an array of words and another string.

**Dry run:** `'  hi   you '`.

| Step | value |
|---|---|
| join the characters | `'  hi   you '` |
| split on `' '` | `['', '', 'hi', '', '', 'you', '']` |
| filter out empty pieces | `['hi', 'you']` |
| join with one space | `'hi you'` (6 letters) |
| copy back and return | the front 6 slots spell `hi you`, the function returns 6 |

**Time complexity:** O(n).

**Space complexity:** O(n) auxiliary for the temporary strings and the word list.

**Edge cases:** Only spaces (no words, result length 0). Empty input. No extra spaces (the text is rebuilt unchanged).

**Additional test:** `squeezeText('one')` is `'one'` (also asserted above).

#### Improved approach: reader and writer in place

A reader looks at every character. A writer copies characters forward. Letters are always copied. A space is copied only when something has been written already and the last written character is not a space. That drops leading spaces and shrinks middle runs. A trailing run leaves one space at the end, which is removed after the loop.

```js
const assert = require('node:assert/strict');

function squeezeSpaces(characters) {
  let writeIndex = 0;

  for (let readIndex = 0; readIndex < characters.length; readIndex += 1) {
    const current = characters[readIndex];
    if (current !== ' ') {
      characters[writeIndex] = current;
      writeIndex += 1;
    } else if (writeIndex > 0 && characters[writeIndex - 1] !== ' ') {
      characters[writeIndex] = ' ';
      writeIndex += 1;
    }
  }

  // A trailing run of spaces leaves one written space at the very end: drop it.
  if (writeIndex > 0 && characters[writeIndex - 1] === ' ') {
    writeIndex -= 1;
  }
  return writeIndex;
}

function squeezeText(text) {
  const characters = text.split('');
  const kept = squeezeSpaces(characters);
  return characters.slice(0, kept).join('');
}

assert.equal(squeezeText('  hi   you '), 'hi you');
assert.equal(squeezeText('a  b'), 'a b');
assert.equal(squeezeText('     '), '');
assert.equal(squeezeText(''), '');
assert.equal(squeezeText('one'), 'one');
assert.equal(squeezeText(' a '), 'a');
assert.equal(squeezeText('a b  c   d'), 'a b c d');
const sample = '  hi   you '.split('');
assert.equal(squeezeSpaces(sample), 6);
console.log('Solution 28: all tests passed (reader and writer)');
```

**Dry run of the improved approach:** `'  hi   you '` (11 characters, indexes 0 to 10).

| readIndex | current | action | writeIndex after | front part written so far |
|---|---|---|---|---|
| 0 | space | nothing written yet, skip | 0 | (empty) |
| 1 | space | nothing written yet, skip | 0 | (empty) |
| 2 | h | copy | 1 | h |
| 3 | i | copy | 2 | hi |
| 4 | space | last written is `i`, copy one space | 3 | hi (space) |
| 5 | space | last written is a space, skip | 3 | hi (space) |
| 6 | space | last written is a space, skip | 3 | hi (space) |
| 7 | y | copy | 4 | hi y |
| 8 | o | copy | 5 | hi yo |
| 9 | u | copy | 6 | hi you |
| 10 | space | last written is `u`, copy one space | 7 | hi you (space) |
| after the loop | | last written is a space, so `writeIndex` becomes 6 | 6 | hi you |

The function returns 6.

**Time complexity of the improved approach:** O(n), one pass.

**Space complexity of the improved approach:** O(1) auxiliary. The result lives in the input array. (The test helper creates arrays, but the function itself does not.)

**Trade-offs:** The `split`/`filter`/`join` version is short and clearly right, which is a good choice when memory does not matter. The in-place version uses no extra memory and visits each character once, but you have to reason about three states (nothing written yet, last written is a space, last written is a letter) and about the trailing space. Most bugs come from forgetting the final adjustment.

### Solution 29: Sort a Copy, Then Use Pointers

The brute-force idea comes first.

```js
const assert = require('node:assert/strict');

function hasPairSumUnsorted(numbers, target) {
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if (numbers[first] + numbers[second] === target) {
        return true;
      }
    }
  }
  return false;
}

assert.equal(hasPairSumUnsorted([6, 1, 9, 2, 8], 10), true);
assert.equal(hasPairSumUnsorted([6, 1, 9, 2, 8], 16), false);
assert.equal(hasPairSumUnsorted([4, 4], 8), true);
assert.equal(hasPairSumUnsorted([5], 10), false);
assert.equal(hasPairSumUnsorted([], 0), false);
assert.equal(hasPairSumUnsorted([3, -3], 0), true); // additional test: negative number
console.log('Solution 29: all tests passed (brute force)');
```

**Approach:** Try every pair of different positions (`second` always after `first`, so each pair is checked once). Return `true` at the first pair that adds up to the target.

**Dry run:** `numbers = [6, 1, 9, 2, 8]`, `target = 10`.

| first | second | pair | sum | result |
|---|---|---|---|---|
| 0 | 1 | 6 + 1 | 7 | no |
| 0 | 2 | 6 + 9 | 15 | no |
| 0 | 3 | 6 + 2 | 8 | no |
| 0 | 4 | 6 + 8 | 14 | no |
| 1 | 2 | 1 + 9 | 10 | yes, return `true` |

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-element arrays have no pairs. A value cannot pair with itself (same position), but equal values at two positions can. Negative numbers work.

**Additional test:** `hasPairSumUnsorted([3, -3], 0)` is `true` (also asserted above).

#### Improved approach: sort a copy, then converge

The pair search needs sorted numbers. The input must not change, so sort a **copy**. After sorting, the opposite-end pointers do the rest in a single pass.

```js
const assert = require('node:assert/strict');

function hasPairSumUnsorted(numbers, target) {
  const sortedCopy = numbers.slice().sort((a, b) => a - b);
  let left = 0;
  let right = sortedCopy.length - 1;

  while (left < right) {
    const sum = sortedCopy[left] + sortedCopy[right];
    if (sum === target) {
      return true;
    }
    if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return false;
}

const original = [6, 1, 9, 2, 8];
assert.equal(hasPairSumUnsorted(original, 10), true);
assert.equal(hasPairSumUnsorted(original, 16), false);
assert.deepEqual(original, [6, 1, 9, 2, 8]); // the input is not changed
assert.equal(hasPairSumUnsorted([4, 4], 8), true);
assert.equal(hasPairSumUnsorted([5], 10), false);
assert.equal(hasPairSumUnsorted([], 0), false);
assert.equal(hasPairSumUnsorted([3, -3], 0), true);
assert.equal(hasPairSumUnsorted([10, 9, 8], 100), false);
console.log('Solution 29: all tests passed (sorted copy)');
```

**Dry run of the improved approach:** `numbers = [6, 1, 9, 2, 8]`, `target = 16`. The sorted copy is `[1, 2, 6, 8, 9]`.

| Step | left | right | sum | decision |
|---|---|---|---|---|
| 1 | 0 | 4 | 1 + 9 = 10 | too small, left becomes 1 |
| 2 | 1 | 4 | 2 + 9 = 11 | too small, left becomes 2 |
| 3 | 2 | 4 | 6 + 9 = 15 | too small, left becomes 3 |
| 4 | 3 | 4 | 8 + 9 = 17 | too big, right becomes 3 |
| 5 | 3 | 3 | | `left < right` is false, return `false` |

**Time complexity of the improved approach:** O(n log n). Sorting the copy is O(n log n) and the pointer walk is O(n), so sorting dominates. Copying is O(n).

**Space complexity of the improved approach:** O(n) auxiliary for the copy (plus whatever the sort uses internally). If you were allowed to sort the input itself, the extra space would drop to about O(1) but the caller's array would be reordered.

**Trade-offs:** For a handful of numbers the brute force is perfectly fine and the simplest. For thousands of numbers the sorted-copy version is dramatically faster (12.5 million pair checks against about 60,000 steps for 5,000 numbers). A hash set from the previous topic does the same job in O(n) average time and O(n) space, so it is faster still, but it cannot easily be extended to the three-number and four-number versions later in this topic, which rely on sorted order. Sorting also destroys original positions, so if the question asked for the original indexes you would have to sort pairs of (value, index), which makes this approach clumsier than a hash map.

### Solution 30: Remove a Value Without Keeping Order

The stable version comes first: copy every number that is kept.

```js
const assert = require('node:assert/strict');

function removeValueFewWrites(numbers, value) {
  let writeIndex = 0;
  for (let readIndex = 0; readIndex < numbers.length; readIndex += 1) {
    if (numbers[readIndex] !== value) {
      numbers[writeIndex] = numbers[readIndex]; // one write for every kept number
      writeIndex += 1;
    }
  }
  return writeIndex;
}

// Test helper: returns the count and the front part sorted, so the order does not matter.
function runSorted(numbers, value) {
  const kept = removeValueFewWrites(numbers, value);
  return { kept, front: numbers.slice(0, kept).sort((a, b) => a - b) };
}

assert.deepEqual(runSorted([3, 2, 2, 3], 3), { kept: 2, front: [2, 2] });
assert.deepEqual(runSorted([1, 2, 3, 4, 5], 5), { kept: 4, front: [1, 2, 3, 4] });
assert.deepEqual(runSorted([7, 7, 7], 7), { kept: 0, front: [] });
assert.deepEqual(runSorted([1, 2, 3], 9), { kept: 3, front: [1, 2, 3] });
assert.deepEqual(runSorted([], 1), { kept: 0, front: [] });
assert.deepEqual(runSorted([9, 1, 9, 2], 9), { kept: 2, front: [1, 2] }); // additional test
console.log('Solution 30: all tests passed (stable writer)');
```

**Approach:** This is the reader and writer from Problem 07. It keeps the order of the remaining numbers, but it writes once for every number that is **kept** (even when a number is already in the right slot). For a million numbers with one unwanted value it performs almost a million writes.

**Dry run:** `numbers = [3, 2, 2, 3]`, `value = 3`.

| readIndex | number | action | writes so far | array after |
|---|---|---|---|---|
| 0 | 3 | equals value, skip | 0 | 3, 2, 2, 3 |
| 1 | 2 | write to slot 0 | 1 | 2, 2, 2, 3 |
| 2 | 2 | write to slot 1 | 2 | 2, 2, 2, 3 |
| 3 | 3 | equals value, skip | 2 | 2, 2, 2, 3 |

**Time complexity:** O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array, value absent (every number is written onto itself), value everywhere.

**Additional test:** `[9, 1, 9, 2]` with value `9` keeps `1` and `2` (also asserted above).

#### Improved approach: overwrite with the last item

If the order does not matter, an unwanted number can be overwritten by the **last** number still in play. Then the end shrinks by one. Only unwanted numbers cause writes.

```js
const assert = require('node:assert/strict');

function removeValueFewWrites(numbers, value) {
  let index = 0;
  let end = numbers.length; // numbers[0 .. end - 1] is still in play

  while (index < end) {
    if (numbers[index] === value) {
      numbers[index] = numbers[end - 1]; // one write for every removed number
      end -= 1;
      // Do not move index: the number just copied in has not been examined yet.
    } else {
      index += 1;
    }
  }
  return end;
}

function runSorted(numbers, value) {
  const kept = removeValueFewWrites(numbers, value);
  return { kept, front: numbers.slice(0, kept).sort((a, b) => a - b) };
}

assert.deepEqual(runSorted([3, 2, 2, 3], 3), { kept: 2, front: [2, 2] });
assert.deepEqual(runSorted([1, 2, 3, 4, 5], 5), { kept: 4, front: [1, 2, 3, 4] });
assert.deepEqual(runSorted([7, 7, 7], 7), { kept: 0, front: [] });
assert.deepEqual(runSorted([1, 2, 3], 9), { kept: 3, front: [1, 2, 3] });
assert.deepEqual(runSorted([], 1), { kept: 0, front: [] });
assert.deepEqual(runSorted([9, 1, 9, 2], 9), { kept: 2, front: [1, 2] });
assert.deepEqual(runSorted([4, 5, 5, 5, 6], 5), { kept: 2, front: [4, 6] }); // a repeated value moved in
console.log('Solution 30: all tests passed (swap with last)');
```

**Dry run of the improved approach:** `numbers = [3, 2, 2, 3]`, `value = 3`.

| Step | index | end | numbers[index] | action | writes so far | array after |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 3 | equals value: copy `numbers[3]` (3) into slot 0, end becomes 3 | 1 | 3, 2, 2, 3 |
| 2 | 0 | 3 | 3 | equals value again: copy `numbers[2]` (2) into slot 0, end becomes 2 | 2 | 2, 2, 2, 3 |
| 3 | 0 | 2 | 2 | not the value, index becomes 1 | 2 | 2, 2, 2, 3 |
| 4 | 1 | 2 | 2 | not the value, index becomes 2 | 2 | 2, 2, 2, 3 |
| 5 | 2 | 2 | | `index < end` is false, return 2 | 2 | 2, 2 (front) |

**Time complexity of the improved approach:** O(n). Each pass either advances `index` or shrinks `end`, so the two pointers meet after at most n passes.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The swap version performs one write per **removed** number instead of one per **kept** number, which is a big saving when the value is rare. The price is that the order of the remaining numbers changes, so it cannot be used when order matters (use the stable writer then). The classic mistake is to advance `index` after copying the last number into place: if that number is also the unwanted value (as in `[4, 5, 5, 5, 6]`), it would be skipped and left in the answer. Total time is the same, O(n), for both versions.

### Solution 31: Container With Most Water

The brute-force idea comes first: try every pair of walls.

```js
const assert = require('node:assert/strict');

function maxWaterArea(heights) {
  let best = 0;
  for (let first = 0; first < heights.length; first += 1) {
    for (let second = first + 1; second < heights.length; second += 1) {
      const width = second - first;
      const level = Math.min(heights[first], heights[second]);
      if (width * level > best) {
        best = width * level;
      }
    }
  }
  return best;
}

assert.equal(maxWaterArea([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49);
assert.equal(maxWaterArea([1, 1]), 1);
assert.equal(maxWaterArea([4, 3, 2, 1, 4]), 16);
assert.equal(maxWaterArea([5]), 0);
assert.equal(maxWaterArea([]), 0);
assert.equal(maxWaterArea([0, 0, 0]), 0); // additional test: walls of height zero hold nothing
console.log('Solution 31: all tests passed (brute force)');
```

**Approach:** For every pair of positions compute the width (the distance) and the water level (the shorter wall), multiply, and remember the largest area. It checks every possible container, so it cannot miss the best one.

**Dry run:** `heights = [1, 1]`.

| first | second | width | level | area | best after |
|---|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 | 1 |

**Time complexity:** O(n²), because there are n * (n - 1) / 2 pairs.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two walls gives 0 (the loops never run). Zero-height walls give area 0. Equal heights.

**Additional test:** `maxWaterArea([0, 0, 0])` is `0` (also asserted above).

#### Improved approach: shrink from both ends, moving the shorter wall

Start with the widest container. Any other container that uses the **shorter** of the two current walls has a smaller width, and its height can be at most that shorter wall, so it cannot beat the current area. The shorter wall can therefore be discarded, and the pointer standing on it moves inward.

```js
const assert = require('node:assert/strict');

function maxWaterArea(heights) {
  let best = 0;
  let left = 0;
  let right = heights.length - 1;

  while (left < right) {
    const width = right - left;
    const level = Math.min(heights[left], heights[right]);
    if (width * level > best) {
      best = width * level;
    }

    if (heights[left] < heights[right]) {
      left += 1; // the left wall is the limit, so it cannot do better with a smaller width
    } else {
      right -= 1;
    }
  }
  return best;
}

assert.equal(maxWaterArea([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49);
assert.equal(maxWaterArea([1, 1]), 1);
assert.equal(maxWaterArea([4, 3, 2, 1, 4]), 16);
assert.equal(maxWaterArea([5]), 0);
assert.equal(maxWaterArea([]), 0);
assert.equal(maxWaterArea([0, 0, 0]), 0);
assert.equal(maxWaterArea([2, 3, 10, 5, 7, 8, 9]), 36);
console.log('Solution 31: all tests passed (two pointers)');
```

**Dry run of the improved approach:** `heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]`.

| Step | left | right | width | level | area | best after | move |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 8 | 8 | 1 | 8 | 8 | left wall (1) is shorter, left becomes 1 |
| 2 | 1 | 8 | 7 | 7 | 49 | 49 | right wall (7) is shorter, right becomes 7 |
| 3 | 1 | 7 | 6 | 3 | 18 | 49 | right wall (3) is shorter, right becomes 6 |
| 4 | 1 | 6 | 5 | 8 | 40 | 49 | equal walls (8 and 8), right becomes 5 |
| 5 | 1 | 5 | 4 | 4 | 16 | 49 | right wall (4) is shorter, right becomes 4 |
| 6 | 1 | 4 | 3 | 5 | 15 | 49 | right wall (5) is shorter, right becomes 3 |
| 7 | 1 | 3 | 2 | 2 | 4 | 49 | right wall (2) is shorter, right becomes 2 |
| 8 | 1 | 2 | 1 | 6 | 6 | 49 | right wall (6) is shorter, right becomes 1 |
| 9 | 1 | 1 | | | | 49 | `left < right` is false, return 49 |

**Time complexity of the improved approach:** O(n). Each pass moves one pointer inward, so there are at most n - 1 passes.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The brute force is simple to trust but does about 50 million checks for 10,000 walls. The pointer version does under 10,000. The pointer version is only correct because of the discard argument: if you moved the **taller** wall instead, you could throw away a pair that is better than anything you check later. When the two walls are equal, moving either pointer is safe, because a container that keeps one of two equal walls and loses width cannot beat the current one either.

### Solution 32: Pair With a Given Difference

The brute-force idea comes first.

```js
const assert = require('node:assert/strict');

function hasPairWithDifference(sortedNumbers, difference) {
  for (let first = 0; first < sortedNumbers.length; first += 1) {
    for (let second = first + 1; second < sortedNumbers.length; second += 1) {
      if (sortedNumbers[second] - sortedNumbers[first] === difference) {
        return true;
      }
    }
  }
  return false;
}

assert.equal(hasPairWithDifference([1, 3, 5, 9], 4), true);
assert.equal(hasPairWithDifference([1, 3, 5, 9], 7), false);
assert.equal(hasPairWithDifference([1, 2, 2, 3], 1), true);
assert.equal(hasPairWithDifference([2, 2], 1), false);
assert.equal(hasPairWithDifference([], 1), false);
assert.equal(hasPairWithDifference([-5, 0, 5], 5), true); // additional test: negative numbers
console.log('Solution 32: all tests passed (brute force)');
```

**Approach:** Because the array is sorted, the later number of a pair is never smaller than the earlier one, so the difference `sortedNumbers[second] - sortedNumbers[first]` is never negative. Try every pair and look for the one equal to `difference`.

**Dry run:** `[1, 3, 5, 9]`, `difference = 4`.

| first | second | difference found | result |
|---|---|---|---|
| 0 | 1 | 3 - 1 = 2 | no |
| 0 | 2 | 5 - 1 = 4 | yes, return `true` |

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty and one-element arrays. Equal neighbours (difference 0 never equals a positive `difference`). Negative numbers.

**Additional test:** `hasPairWithDifference([-5, 0, 5], 5)` is `true` (also asserted above).

#### Improved approach: two pointers moving the same way

Keep a `lower` and an `upper` pointer, both starting at index 0. The gap `numbers[upper] - numbers[lower]` tells you what to do. Too small: a bigger upper value is needed, so `upper` moves right. Too big: this lower value is too small to ever work with the current or any later upper value (later upper values are even bigger), so `lower` moves right. Neither pointer ever moves back.

```js
const assert = require('node:assert/strict');

function hasPairWithDifference(sortedNumbers, difference) {
  let lower = 0;
  let upper = 0;

  while (upper < sortedNumbers.length) {
    const gap = sortedNumbers[upper] - sortedNumbers[lower];
    if (gap === difference) {
      return true;
    }
    if (gap < difference) {
      upper += 1;
    } else {
      lower += 1;
    }
  }
  return false;
}

assert.equal(hasPairWithDifference([1, 3, 5, 9], 4), true);
assert.equal(hasPairWithDifference([1, 3, 5, 9], 7), false);
assert.equal(hasPairWithDifference([1, 2, 2, 3], 1), true);
assert.equal(hasPairWithDifference([2, 2], 1), false);
assert.equal(hasPairWithDifference([], 1), false);
assert.equal(hasPairWithDifference([-5, 0, 5], 5), true);
assert.equal(hasPairWithDifference([7], 1), false);
console.log('Solution 32: all tests passed (two pointers)');
```

**Dry run of the improved approach:** `[1, 3, 5, 9]`, `difference = 7` (no answer exists).

| Step | lower | upper | gap | decision |
|---|---|---|---|---|
| 1 | 0 | 0 | 1 - 1 = 0 | too small, upper becomes 1 |
| 2 | 0 | 1 | 3 - 1 = 2 | too small, upper becomes 2 |
| 3 | 0 | 2 | 5 - 1 = 4 | too small, upper becomes 3 |
| 4 | 0 | 3 | 9 - 1 = 8 | too big, lower becomes 1 |
| 5 | 1 | 3 | 9 - 3 = 6 | too small, upper becomes 4 |
| 6 | 1 | 4 | | `upper < length` is false, return `false` |

**Time complexity of the improved approach:** O(n). Each pointer only moves forward, so there are at most 2n passes.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The brute force is straightforward but quadratic. The pointer version is linear, but it needs sorted input. A hash set would also do this in O(n) time without sorting, using O(n) extra space (for each value, check whether `value + difference` was seen). Note the difference from the opposite-end pair search: here the pointers both move **forward**, and one comparison discards one index for good. This is still different from a sliding window: no running total of the stretch between `lower` and `upper` is needed, only the two numbers at its edges. The condition `difference >= 1` matters: with `difference = 0` the starting position `lower === upper` would wrongly count an element as a pair with itself.

### Solution 33: Count Pairs Below a Limit

The brute-force idea comes first.

```js
const assert = require('node:assert/strict');

function countPairsBelow(sortedNumbers, limit) {
  let count = 0;
  for (let first = 0; first < sortedNumbers.length; first += 1) {
    for (let second = first + 1; second < sortedNumbers.length; second += 1) {
      if (sortedNumbers[first] + sortedNumbers[second] < limit) {
        count += 1;
      }
    }
  }
  return count;
}

assert.equal(countPairsBelow([1, 2, 3, 4, 5], 6), 4);
assert.equal(countPairsBelow([1, 1, 1], 3), 3);
assert.equal(countPairsBelow([5, 6], 10), 0);
assert.equal(countPairsBelow([-2, 0, 3], 1), 1);
assert.equal(countPairsBelow([], 5), 0);
assert.equal(countPairsBelow([1, 2], 100), 1); // additional test: one pair, well below the limit
console.log('Solution 33: all tests passed (brute force)');
```

**Approach:** Look at every pair once and count the ones whose sum is strictly below the limit.

**Dry run:** `[1, 2, 3, 4, 5]`, `limit = 6`.

| first | pairs checked with later positions | sums | counted |
|---|---|---|---|
| 0 (value 1) | 2, 3, 4, 5 | 3, 4, 5, 6 | 3 (the sum 6 is not below 6) |
| 1 (value 2) | 3, 4, 5 | 5, 6, 7 | 1 |
| 2 (value 3) | 4, 5 | 7, 8 | 0 |
| 3 (value 4) | 5 | 9 | 0 |

The total is 4.

**Time complexity:** O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than two numbers (no pairs). Every pair below the limit (the answer is n * (n - 1) / 2). No pair below the limit.

**Additional test:** `countPairsBelow([1, 2], 100)` is `1` (also asserted above).

#### Improved approach: count a whole range per comparison

When `numbers[left] + numbers[right] < limit`, every position between `left + 1` and `right` is not larger than `numbers[right]`, so each of them also forms a valid pair with `left`. That is `right - left` pairs counted at once, and `left` is finished. When the sum is not below the limit, `right` is too big for `left` and for every larger left value, so `right` is finished.

```js
const assert = require('node:assert/strict');

function countPairsBelow(sortedNumbers, limit) {
  let count = 0;
  let left = 0;
  let right = sortedNumbers.length - 1;

  while (left < right) {
    if (sortedNumbers[left] + sortedNumbers[right] < limit) {
      count += right - left; // left pairs with every position from left + 1 to right
      left += 1;
    } else {
      right -= 1;
    }
  }
  return count;
}

assert.equal(countPairsBelow([1, 2, 3, 4, 5], 6), 4);
assert.equal(countPairsBelow([1, 1, 1], 3), 3);
assert.equal(countPairsBelow([5, 6], 10), 0);
assert.equal(countPairsBelow([-2, 0, 3], 1), 1);
assert.equal(countPairsBelow([], 5), 0);
assert.equal(countPairsBelow([1, 2], 100), 1);
assert.equal(countPairsBelow([1, 2, 3, 4], 100), 6); // all 6 pairs
console.log('Solution 33: all tests passed (two pointers)');
```

**Dry run of the improved approach:** `[1, 2, 3, 4, 5]`, `limit = 6`.

| Step | left | right | sum | below 6? | count after | move |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 1 + 5 = 6 | no | 0 | right becomes 3 |
| 2 | 0 | 3 | 1 + 4 = 5 | yes, add `3 - 0 = 3` | 3 | left becomes 1 |
| 3 | 1 | 3 | 2 + 4 = 6 | no | 3 | right becomes 2 |
| 4 | 1 | 2 | 2 + 3 = 5 | yes, add `2 - 1 = 1` | 4 | left becomes 2 |
| 5 | 2 | 2 | | `left < right` is false | 4 | stop, return 4 |

**Time complexity of the improved approach:** O(n). Every pass moves a pointer, so there are at most n - 1 passes, even though the count may be of order n².

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The brute force looks at every pair, one by one, so its running time grows with the number of pairs. The pointer version never looks at the pairs individually: it counts them in blocks, which is only valid because the numbers are sorted. The answer itself can be as large as n * (n - 1) / 2, so for 10,000 numbers it can reach about 50 million, which fits comfortably in a JavaScript number.

### Solution 34: Unique Pairs With a Target Sum

The brute-force idea comes first: check every pair and remember which pairs were already reported.

```js
const assert = require('node:assert/strict');

function uniquePairsWithSum(sortedNumbers, target) {
  const pairs = [];
  const reported = new Set();

  for (let first = 0; first < sortedNumbers.length; first += 1) {
    for (let second = first + 1; second < sortedNumbers.length; second += 1) {
      const small = sortedNumbers[first];
      const large = sortedNumbers[second];
      if (small + large === target) {
        const key = small + ',' + large;
        if (!reported.has(key)) {
          reported.add(key);
          pairs.push([small, large]);
        }
      }
    }
  }
  return pairs;
}

assert.deepEqual(uniquePairsWithSum([1, 1, 2, 3, 3, 4, 5, 5], 6), [[1, 5], [2, 4], [3, 3]]);
assert.deepEqual(uniquePairsWithSum([2, 2, 2, 2], 4), [[2, 2]]);
assert.deepEqual(uniquePairsWithSum([1, 2], 10), []);
assert.deepEqual(uniquePairsWithSum([], 0), []);
assert.deepEqual(uniquePairsWithSum([0, 0, 0], 0), [[0, 0]]); // additional test
console.log('Solution 34: all tests passed (brute force)');
```

**Approach:** Check every pair of positions. When a pair adds up to the target, build a text key like `'1,5'` from its two values. If that key has not been seen, remember it and store the pair. Because the array is sorted and `first < second`, each stored pair is automatically `[smaller, larger]`, and the pairs come out in ascending order of the smaller value.

**Dry run:** `[1, 1, 2, 3, 3, 4, 5, 5]`, `target = 6` (first few hits only).

| first | second | pair | sum | key | action |
|---|---|---|---|---|---|
| 0 | 6 | 1, 5 | 6 | `1,5` | new, store `[1, 5]` |
| 0 | 7 | 1, 5 | 6 | `1,5` | already reported, skip |
| 1 | 6 | 1, 5 | 6 | `1,5` | already reported, skip |
| 2 | 5 | 2, 4 | 6 | `2,4` | new, store `[2, 4]` |
| 3 | 4 | 3, 3 | 6 | `3,3` | new, store `[3, 3]` |

The final answer is `[[1, 5], [2, 4], [3, 3]]`.

**Time complexity:** O(n²) for the double loop (each set lookup is O(1) on average).

**Space complexity:** O(p) auxiliary for the set of reported pairs, where p is the number of distinct pairs found (plus the output).

**Edge cases:** Empty array. All values equal (a single pair such as `[2, 2]`). Pairs that include zero or negative numbers.

**Additional test:** `uniquePairsWithSum([0, 0, 0], 0)` is `[[0, 0]]` (also asserted above).

#### Improved approach: pointers that skip duplicates after a hit

The opposite-end pair search finds hits in ascending order of the left value. After a hit, every further copy of the same left value would produce the same pair of values, so skip all copies of the left value and all copies of the right value before searching on.

```js
const assert = require('node:assert/strict');

function uniquePairsWithSum(sortedNumbers, target) {
  const pairs = [];
  let left = 0;
  let right = sortedNumbers.length - 1;

  while (left < right) {
    const sum = sortedNumbers[left] + sortedNumbers[right];
    if (sum === target) {
      const leftValue = sortedNumbers[left];
      const rightValue = sortedNumbers[right];
      pairs.push([leftValue, rightValue]);
      while (left < right && sortedNumbers[left] === leftValue) {
        left += 1;
      }
      while (left < right && sortedNumbers[right] === rightValue) {
        right -= 1;
      }
    } else if (sum < target) {
      left += 1;
    } else {
      right -= 1;
    }
  }
  return pairs;
}

assert.deepEqual(uniquePairsWithSum([1, 1, 2, 3, 3, 4, 5, 5], 6), [[1, 5], [2, 4], [3, 3]]);
assert.deepEqual(uniquePairsWithSum([2, 2, 2, 2], 4), [[2, 2]]);
assert.deepEqual(uniquePairsWithSum([1, 2], 10), []);
assert.deepEqual(uniquePairsWithSum([], 0), []);
assert.deepEqual(uniquePairsWithSum([0, 0, 0], 0), [[0, 0]]);
assert.deepEqual(uniquePairsWithSum([-3, -1, 0, 1, 3, 3], 0), [[-3, 3], [-1, 1]]);
console.log('Solution 34: all tests passed (two pointers)');
```

**Dry run of the improved approach:** `[1, 1, 2, 3, 3, 4, 5, 5]` (indexes 0 to 7), `target = 6`.

| Step | left | right | values | sum | action | pairs after |
|---|---|---|---|---|---|---|
| 1 | 0 | 7 | 1 and 5 | 6 | hit: store `[1, 5]`; skip the ones (left becomes 2) and the fives (right becomes 5) | [1,5] |
| 2 | 2 | 5 | 2 and 4 | 6 | hit: store `[2, 4]`; skip the two (left becomes 3) and the four (right becomes 4) | [1,5] [2,4] |
| 3 | 3 | 4 | 3 and 3 | 6 | hit: store `[3, 3]`; the left skip moves left to 4 (stopped by `left < right`), the right skip has nothing to do | [1,5] [2,4] [3,3] |
| 4 | 4 | 4 | | | `left < right` is false, return the pairs | |

**Time complexity of the improved approach:** O(n). Each pointer only moves in one direction, and the duplicate-skipping loops move the same pointers, so the total number of moves is at most n.

**Space complexity of the improved approach:** O(1) auxiliary (plus the output array).

**Trade-offs:** The brute force with a set works even if you forget the array is sorted, but it is quadratic and needs the set. The pointer version is linear and needs no set because the sorted order puts equal values next to each other. The two skip loops must be guarded by `left < right`; without the guard, an array such as `[2, 2, 2, 2]` makes `left` run past `right` and past the end of the array.

### Solution 35: Backspace String Compare

The first idea builds both final texts, using an array as a stack of kept letters.

```js
const assert = require('node:assert/strict');

function finalText(typed) {
  const kept = [];
  for (const character of typed) {
    if (character === '#') {
      kept.pop(); // pop on an empty array does nothing, as the problem requires
    } else {
      kept.push(character);
    }
  }
  return kept.join('');
}

function backspaceCompare(first, second) {
  return finalText(first) === finalText(second);
}

assert.equal(backspaceCompare('ab#c', 'ad#c'), true);
assert.equal(backspaceCompare('ab##', 'c#d#'), true);
assert.equal(backspaceCompare('a#c', 'b'), false);
assert.equal(backspaceCompare('', '#'), true);
assert.equal(backspaceCompare('a##c', '#a#c'), true);
assert.equal(backspaceCompare('abc', 'abd'), false); // additional test: no backspaces at all
console.log('Solution 35: all tests passed (stack)');
```

**Approach:** Typing is simulated: a letter is pushed onto an array, and `'#'` removes the last pushed letter if there is one (`pop` on an empty array returns `undefined` and changes nothing). The array at the end is the final text, and the two final texts are compared.

**Dry run:** `first = 'ab#c'`.

| Character | action | kept after |
|---|---|---|
| a | push | a |
| b | push | a, b |
| # | pop | a |
| c | push | a, c |

The final text is `'ac'`. The second text `'ad#c'` gives `'ac'` in the same way, so the result is `true`.

**Time complexity:** O(n + m).

**Space complexity:** O(n + m) auxiliary for the two final texts.

**Edge cases:** Backspace on an empty text. Only backspaces. A backspace at the very start.

**Additional test:** `backspaceCompare('abc', 'abd')` is `false` (also asserted above).

#### Improved approach: two pointers from the right, with skip counters

Walking from the right, a `'#'` tells us how many letters further left to skip. A helper finds the next surviving character of a text, and the main loop compares the surviving characters of both texts one pair at a time. No final text is built.

```js
const assert = require('node:assert/strict');

// Returns the index of the next character, at or to the left of index, that survives
// the backspaces, or -1 when there is none.
function nextValidIndex(text, index) {
  let skip = 0;
  while (index >= 0) {
    if (text[index] === '#') {
      skip += 1;
      index -= 1;
    } else if (skip > 0) {
      skip -= 1;
      index -= 1;
    } else {
      break;
    }
  }
  return index;
}

function backspaceCompare(first, second) {
  let firstIndex = nextValidIndex(first, first.length - 1);
  let secondIndex = nextValidIndex(second, second.length - 1);

  while (firstIndex >= 0 && secondIndex >= 0) {
    if (first[firstIndex] !== second[secondIndex]) {
      return false;
    }
    firstIndex = nextValidIndex(first, firstIndex - 1);
    secondIndex = nextValidIndex(second, secondIndex - 1);
  }
  // Equal only if both texts ran out of surviving characters at the same time.
  return firstIndex < 0 && secondIndex < 0;
}

assert.equal(backspaceCompare('ab#c', 'ad#c'), true);
assert.equal(backspaceCompare('ab##', 'c#d#'), true);
assert.equal(backspaceCompare('a#c', 'b'), false);
assert.equal(backspaceCompare('', '#'), true);
assert.equal(backspaceCompare('a##c', '#a#c'), true);
assert.equal(backspaceCompare('abc', 'abd'), false);
assert.equal(backspaceCompare('bxj##tw', 'bxo#j##tw'), true);
assert.equal(backspaceCompare('ab', 'b'), false); // the first text has a survivor left over
console.log('Solution 35: all tests passed (two pointers)');
```

**Dry run of the improved approach:** `first = 'ab#c'`, `second = 'ad#c'` (indexes 0 to 3 in both).

| Step | action | firstIndex | secondIndex |
|---|---|---|---|
| start | `nextValidIndex` from index 3 in each text: `c` survives | 3 | 3 |
| 1 | compare `first[3]` = c with `second[3]` = c: equal | 3 | 3 |
| 2 | next survivors from index 2: in `first`, `#` sets skip to 1, `b` is skipped, then `a` survives; in `second`, `#` sets skip to 1, `d` is skipped, then `a` survives | 0 | 0 |
| 3 | compare a with a: equal | 0 | 0 |
| 4 | next survivors from index -1: none in either text | -1 | -1 |
| end | the loop condition fails, both are below 0, so return `true` | -1 | -1 |

**Time complexity of the improved approach:** O(n + m). Each pointer only moves left, and the helper never revisits a character.

**Space complexity of the improved approach:** O(1) auxiliary. The two final texts are never built.

**Trade-offs:** The stack version is short, clear and the first thing to write. Its cost is the extra memory for the two final texts. The pointer version saves that memory but is subtler: it must walk from the **right**, because a backspace only affects characters to its left. Walking from the left would force you to remember what you might still have to delete, which brings back the stack. Both are linear in time.

### Solution 36: Remove Duplicates Allowing Two

The straightforward version comes first: count each value as you go, build the kept numbers in a new array, and copy them back.

```js
const assert = require('node:assert/strict');

function removeDuplicatesAtMostTwo(sortedNumbers) {
  const kept = [];
  let copiesSeen = 0;

  for (let index = 0; index < sortedNumbers.length; index += 1) {
    if (index > 0 && sortedNumbers[index] === sortedNumbers[index - 1]) {
      copiesSeen += 1;
    } else {
      copiesSeen = 1;
    }
    if (copiesSeen <= 2) {
      kept.push(sortedNumbers[index]);
    }
  }

  for (let index = 0; index < kept.length; index += 1) {
    sortedNumbers[index] = kept[index];
  }
  return kept.length;
}

// Test helper: returns the new length and the meaningful front part.
function run(numbers) {
  const length = removeDuplicatesAtMostTwo(numbers);
  return { length, front: numbers.slice(0, length) };
}

assert.deepEqual(run([1, 1, 1, 2, 2, 3]), { length: 5, front: [1, 1, 2, 2, 3] });
assert.deepEqual(run([0, 0, 1, 1, 1, 1, 2, 3, 3]), { length: 7, front: [0, 0, 1, 1, 2, 3, 3] });
assert.deepEqual(run([5, 5, 5]), { length: 2, front: [5, 5] });
assert.deepEqual(run([]), { length: 0, front: [] });
assert.deepEqual(run([1, 2, 3]), { length: 3, front: [1, 2, 3] }); // additional test: nothing to remove
console.log('Solution 36: all tests passed (extra array)');
```

**Approach:** Because the array is sorted, equal numbers are neighbours. Walk through the array and count how many copies of the current value have been seen in a row. Keep a number only while its count is 1 or 2. The kept numbers are then copied into the front of the original array.

**Dry run:** `[1, 1, 1, 2, 2, 3]`.

| index | value | copies seen | kept? | kept array after |
|---|---|---|---|---|
| 0 | 1 | 1 | yes | 1 |
| 1 | 1 | 2 | yes | 1, 1 |
| 2 | 1 | 3 | no | 1, 1 |
| 3 | 2 | 1 | yes | 1, 1, 2 |
| 4 | 2 | 2 | yes | 1, 1, 2, 2 |
| 5 | 3 | 1 | yes | 1, 1, 2, 2, 3 |

**Time complexity:** O(n).

**Space complexity:** O(n) auxiliary for the `kept` array.

**Edge cases:** Empty array. All equal values (only two survive). No duplicates.

**Additional test:** `[1, 2, 3]` is unchanged and has length 3 (also asserted above).

#### Improved approach: reader and writer, comparing two slots back

The result so far is the front part `numbers[0 .. writeIndex - 1]`. The reader's number must be dropped exactly when the result already ends with two copies of it. Since the input is sorted, that happens exactly when `numbers[writeIndex - 2]` equals the reader's number. No extra array is needed.

```js
const assert = require('node:assert/strict');

function removeDuplicatesAtMostTwo(sortedNumbers) {
  let writeIndex = 0;

  for (let readIndex = 0; readIndex < sortedNumbers.length; readIndex += 1) {
    const current = sortedNumbers[readIndex];
    if (writeIndex < 2 || current !== sortedNumbers[writeIndex - 2]) {
      sortedNumbers[writeIndex] = current;
      writeIndex += 1;
    }
  }
  return writeIndex;
}

function run(numbers) {
  const length = removeDuplicatesAtMostTwo(numbers);
  return { length, front: numbers.slice(0, length) };
}

assert.deepEqual(run([1, 1, 1, 2, 2, 3]), { length: 5, front: [1, 1, 2, 2, 3] });
assert.deepEqual(run([0, 0, 1, 1, 1, 1, 2, 3, 3]), { length: 7, front: [0, 0, 1, 1, 2, 3, 3] });
assert.deepEqual(run([5, 5, 5]), { length: 2, front: [5, 5] });
assert.deepEqual(run([]), { length: 0, front: [] });
assert.deepEqual(run([1, 2, 3]), { length: 3, front: [1, 2, 3] });
assert.deepEqual(run([7]), { length: 1, front: [7] });
assert.deepEqual(run([-2, -2, -2, -2, 4]), { length: 3, front: [-2, -2, 4] });
console.log('Solution 36: all tests passed (reader and writer)');
```

**Dry run of the improved approach:** `[1, 1, 1, 2, 2, 3]`.

| readIndex | current | writeIndex | numbers[writeIndex - 2] | action | writeIndex after | array after |
|---|---|---|---|---|---|---|
| 0 | 1 | 0 | none | `writeIndex < 2`, keep | 1 | 1, 1, 1, 2, 2, 3 |
| 1 | 1 | 1 | none | `writeIndex < 2`, keep | 2 | 1, 1, 1, 2, 2, 3 |
| 2 | 1 | 2 | 1 | equal, skip | 2 | 1, 1, 1, 2, 2, 3 |
| 3 | 2 | 2 | 1 | different, write 2 to slot 2 | 3 | 1, 1, 2, 2, 2, 3 |
| 4 | 2 | 3 | 1 | different, write 2 to slot 3 | 4 | 1, 1, 2, 2, 2, 3 |
| 5 | 3 | 4 | 2 | different, write 3 to slot 4 | 5 | 1, 1, 2, 2, 3, 3 |

The function returns 5, and the first 5 slots are `1, 1, 2, 2, 3`.

**Time complexity of the improved approach:** O(n), one pass.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The counting version adapts readily when the rule is more complicated (for example "keep numbers whose count is odd"), and it is simple to reason about, but it allocates an array as big as the input. The reader and writer version uses no extra memory and generalises neatly: to allow at most `c` copies, compare with `numbers[writeIndex - c]` instead of two slots back. It depends on the array being sorted, so that all copies of a value are neighbours.

### Solution 37: Sort Colors

The built-in sort comes first.

```js
const assert = require('node:assert/strict');

function sortColors(colors) {
  colors.sort((a, b) => a - b);
}

const mixed = [2, 0, 2, 1, 1, 0];
sortColors(mixed);
assert.deepEqual(mixed, [0, 0, 1, 1, 2, 2]);

const small = [2, 0, 1];
sortColors(small);
assert.deepEqual(small, [0, 1, 2]);

const flat = [1, 1];
sortColors(flat);
assert.deepEqual(flat, [1, 1]);

const empty = [];
sortColors(empty);
assert.deepEqual(empty, []);

const reversed = [2, 2, 1, 0, 0]; // additional test
sortColors(reversed);
assert.deepEqual(reversed, [0, 0, 1, 2, 2]);
console.log('Solution 37: all tests passed (sort)');
```

**Approach:** `sort` with a numeric comparator sorts the array in place. It works for any numbers and it is one line, but it does more work than needed, because it does not know that there are only three distinct values.

**Dry run:** `[2, 0, 2, 1, 1, 0]`.

| Step | action | array |
|---|---|---|
| 1 | `sort((a, b) => a - b)` | 0, 0, 1, 1, 2, 2 |

**Time complexity:** O(n log n).

**Space complexity:** O(1) auxiliary in the sense that no second array is created by our code (the engine's sort may use some working memory of its own).

**Edge cases:** Empty array, one color only, already sorted, reverse sorted.

**Additional test:** `[2, 2, 1, 0, 0]` becomes `[0, 0, 1, 2, 2]` (also asserted above).

#### Improved approach: three pointers in one pass

Keep three zones: everything before `low` is `0`, everything from `low` up to (but not including) `mid` is `1`, everything after `high` is `2`, and the numbers from `mid` to `high` are not yet examined. The pointer `mid` examines one number at a time and sends it to the right zone.

```js
const assert = require('node:assert/strict');

function swap(items, firstIndex, secondIndex) {
  const temporary = items[firstIndex];
  items[firstIndex] = items[secondIndex];
  items[secondIndex] = temporary;
}

function sortColors(colors) {
  let low = 0;
  let mid = 0;
  let high = colors.length - 1;

  while (mid <= high) {
    if (colors[mid] === 0) {
      swap(colors, low, mid);
      low += 1;
      mid += 1;
    } else if (colors[mid] === 1) {
      mid += 1;
    } else {
      swap(colors, mid, high);
      high -= 1; // do not move mid: the number that arrived has not been examined
    }
  }
}

const mixed = [2, 0, 2, 1, 1, 0];
sortColors(mixed);
assert.deepEqual(mixed, [0, 0, 1, 1, 2, 2]);

const small = [2, 0, 1];
sortColors(small);
assert.deepEqual(small, [0, 1, 2]);

const flat = [1, 1];
sortColors(flat);
assert.deepEqual(flat, [1, 1]);

const empty = [];
sortColors(empty);
assert.deepEqual(empty, []);

const reversed = [2, 2, 1, 0, 0];
sortColors(reversed);
assert.deepEqual(reversed, [0, 0, 1, 2, 2]);

const alternating = [1, 0, 2, 1, 0, 2, 1];
sortColors(alternating);
assert.deepEqual(alternating, [0, 0, 1, 1, 1, 2, 2]);
console.log('Solution 37: all tests passed (three pointers)');
```

**Dry run of the improved approach:** `[2, 0, 2, 1, 1, 0]`.

| Step | low | mid | high | colors[mid] | action | array after |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 5 | 2 | swap `mid` with `high`, high becomes 4 | 0, 0, 2, 1, 1, 2 |
| 2 | 0 | 0 | 4 | 0 | swap `low` with `mid`, both move | 0, 0, 2, 1, 1, 2 |
| 3 | 1 | 1 | 4 | 0 | swap `low` with `mid`, both move | 0, 0, 2, 1, 1, 2 |
| 4 | 2 | 2 | 4 | 2 | swap `mid` with `high`, high becomes 3 | 0, 0, 1, 1, 2, 2 |
| 5 | 2 | 2 | 3 | 1 | mid becomes 3 | 0, 0, 1, 1, 2, 2 |
| 6 | 2 | 3 | 3 | 1 | mid becomes 4 | 0, 0, 1, 1, 2, 2 |
| 7 | 2 | 4 | 3 | | `mid <= high` is false, stop | 0, 0, 1, 1, 2, 2 |

**Time complexity of the improved approach:** O(n). Each pass either increases `mid` or decreases `high`, so the two pointers meet after at most n passes.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** `sort` is shorter and works for any values, but costs O(n log n). The three-pointer version is O(n) and reads each number once, but it only works because there are exactly three possible values, and it needs care with the rule "do not advance `mid` after swapping with `high`". A two-pass alternative counts the zeros, ones and twos and then overwrites the array: it is also O(n) time and O(1) space, and some people find it easier to write; the one-pass version is the classic exercise in partitioning with three groups.

### Solution 38: Merge Into the First Array

The straightforward version comes first: copy `nums2` into the spare room and sort.

```js
const assert = require('node:assert/strict');

function mergeIntoFirst(nums1, m, nums2, n) {
  for (let index = 0; index < n; index += 1) {
    nums1[m + index] = nums2[index];
  }
  nums1.sort((a, b) => a - b);
}

const first = [1, 2, 3, 0, 0, 0];
mergeIntoFirst(first, 3, [2, 5, 6], 3);
assert.deepEqual(first, [1, 2, 2, 3, 5, 6]);

const second = [4, 5, 6, 0, 0, 0];
mergeIntoFirst(second, 3, [1, 2, 3], 3);
assert.deepEqual(second, [1, 2, 3, 4, 5, 6]);

const third = [1];
mergeIntoFirst(third, 1, [], 0);
assert.deepEqual(third, [1]);

const fourth = [0];
mergeIntoFirst(fourth, 0, [1], 1);
assert.deepEqual(fourth, [1]);

const fifth = [-3, 0, 0]; // additional test: negative numbers
mergeIntoFirst(fifth, 1, [-5, 2], 2);
assert.deepEqual(fifth, [-5, -3, 2]);
console.log('Solution 38: all tests passed (copy and sort)');
```

**Approach:** The spare slots at the back of `nums1` are exactly the right size for `nums2`. Copy the numbers of `nums2` there, then sort the whole array with a numeric comparator. It ignores the fact that both halves are already sorted.

**Dry run:** `nums1 = [1, 2, 3, 0, 0, 0]`, `nums2 = [2, 5, 6]`.

| Step | action | nums1 |
|---|---|---|
| 1 | copy `nums2` into slots 3 to 5 | 1, 2, 3, 2, 5, 6 |
| 2 | sort | 1, 2, 2, 3, 5, 6 |

**Time complexity:** O((m + n) log(m + n)).

**Space complexity:** O(1) auxiliary (our code creates no new array).

**Edge cases:** `n = 0` (nothing to copy). `m = 0` (all of `nums1` is spare room). Negative numbers.

**Additional test:** merging `[-5, 2]` into `[-3, 0, 0]` with `m = 1` gives `[-5, -3, 2]` (also asserted above).

#### Improved approach: three pointers, filling from the back

The largest numbers belong at the back, and the spare room is also at the back, so writing from the back never overwrites a number of `nums1` that has not been used. Compare the last unused numbers of both arrays and place the larger one at `writeIndex`.

```js
const assert = require('node:assert/strict');

function mergeIntoFirst(nums1, m, nums2, n) {
  let firstIndex = m - 1;
  let secondIndex = n - 1;
  let writeIndex = m + n - 1;

  while (secondIndex >= 0) {
    if (firstIndex >= 0 && nums1[firstIndex] > nums2[secondIndex]) {
      nums1[writeIndex] = nums1[firstIndex];
      firstIndex -= 1;
    } else {
      nums1[writeIndex] = nums2[secondIndex];
      secondIndex -= 1;
    }
    writeIndex -= 1;
  }
  // When nums2 is used up, the numbers still in nums1 are already in their final places.
}

const first = [1, 2, 3, 0, 0, 0];
mergeIntoFirst(first, 3, [2, 5, 6], 3);
assert.deepEqual(first, [1, 2, 2, 3, 5, 6]);

const second = [4, 5, 6, 0, 0, 0];
mergeIntoFirst(second, 3, [1, 2, 3], 3);
assert.deepEqual(second, [1, 2, 3, 4, 5, 6]);

const third = [1];
mergeIntoFirst(third, 1, [], 0);
assert.deepEqual(third, [1]);

const fourth = [0];
mergeIntoFirst(fourth, 0, [1], 1);
assert.deepEqual(fourth, [1]);

const fifth = [-3, 0, 0];
mergeIntoFirst(fifth, 1, [-5, 2], 2);
assert.deepEqual(fifth, [-5, -3, 2]);

const donor = [3, 4];
const sixth = [1, 5, 0, 0];
mergeIntoFirst(sixth, 2, donor, 2);
assert.deepEqual(sixth, [1, 3, 4, 5]);
assert.deepEqual(donor, [3, 4]); // nums2 is not changed
console.log('Solution 38: all tests passed (merge from the back)');
```

**Dry run of the improved approach:** `nums1 = [1, 2, 3, 0, 0, 0]`, `m = 3`, `nums2 = [2, 5, 6]`, `n = 3`.

| Step | firstIndex | secondIndex | writeIndex | compare | placed | nums1 after |
|---|---|---|---|---|---|---|
| 1 | 2 | 2 | 5 | 3 > 6 is false | 6 from `nums2` | 1, 2, 3, 0, 0, 6 |
| 2 | 2 | 1 | 4 | 3 > 5 is false | 5 from `nums2` | 1, 2, 3, 0, 5, 6 |
| 3 | 2 | 0 | 3 | 3 > 2 is true | 3 from `nums1` | 1, 2, 3, 3, 5, 6 |
| 4 | 1 | 0 | 2 | 2 > 2 is false | 2 from `nums2` | 1, 2, 2, 3, 5, 6 |
| 5 | 1 | -1 | 1 | | `secondIndex >= 0` is false, stop | 1, 2, 2, 3, 5, 6 |

**Time complexity of the improved approach:** O(m + n). Each pass places one number.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** Copy-and-sort is two lines, correct, and fine for small arrays. Merging from the back is O(m + n), uses no extra memory, and is the standard in-place merge. Merging from the **front** would overwrite unused numbers of `nums1`, which is why the direction matters. When two numbers are equal, the code takes from `nums2` (the `>` is strict). That is a valid choice because the numbers are plain values and equal numbers look the same.

### Solution 39: Sort Array by Parity Positions

The extra-arrays version comes first.

```js
const assert = require('node:assert/strict');

function arrangeByParityIndex(numbers) {
  const evens = [];
  const odds = [];
  for (const number of numbers) {
    if (number % 2 === 0) {
      evens.push(number);
    } else {
      odds.push(number);
    }
  }

  for (let pairIndex = 0; pairIndex < evens.length; pairIndex += 1) {
    numbers[2 * pairIndex] = evens[pairIndex];
    numbers[2 * pairIndex + 1] = odds[pairIndex];
  }
}

// Test helper: every even number is at an even index, every odd number at an odd index,
// and the same numbers are still there.
function assertArranged(result, original) {
  result.forEach((number, index) => {
    const isOdd = number % 2 !== 0;
    assert.equal(isOdd, index % 2 === 1);
  });
  const sortedResult = result.slice().sort((a, b) => a - b);
  const sortedOriginal = original.slice().sort((a, b) => a - b);
  assert.deepEqual(sortedResult, sortedOriginal);
}

const cases = [[4, 2, 5, 7], [3, 2], [3, 1, 2, 4], [], [2, 4, 1, 3], [-3, -2, 6, 5]];
for (const original of cases) {
  const working = original.slice();
  arrangeByParityIndex(working);
  assertArranged(working, original);
}
const sample = [4, 2, 5, 7];
arrangeByParityIndex(sample);
assert.deepEqual(sample, [4, 5, 2, 7]); // the exact result of this version
const swapped = [3, 2]; // additional test
arrangeByParityIndex(swapped);
assert.deepEqual(swapped, [2, 3]);
console.log('Solution 39: all tests passed (two lists)');
```

**Approach:** Split the numbers into an even list and an odd list. Because the two lists have the same length, writing the `i`-th even number at index `2i` and the `i`-th odd number at index `2i + 1` fills the array and satisfies the rule.

**Dry run:** `[4, 2, 5, 7]`.

| Step | action | result |
|---|---|---|
| 1 | collect evens | 4, 2 |
| 2 | collect odds | 5, 7 |
| 3 | write pair 0: even 4 at index 0, odd 5 at index 1 | 4, 5, 5, 7 |
| 4 | write pair 1: even 2 at index 2, odd 7 at index 3 | 4, 5, 2, 7 |

**Time complexity:** O(n).

**Space complexity:** O(n) auxiliary for the two lists.

**Edge cases:** Empty array. Already arranged input. Negative numbers (tested with `% 2 === 0`, which is true for negative even numbers too).

**Additional test:** `[3, 2]` becomes `[2, 3]` (also asserted above).

#### Improved approach: two slot pointers that step by two

Walk `evenSlot` over the even indexes. Whenever it finds an odd number, some odd index must hold an even number (the counts are equal). A second pointer `oddSlot`, which only ever moves forward over the odd indexes, finds it. Swap the two.

```js
const assert = require('node:assert/strict');

function arrangeByParityIndex(numbers) {
  let oddSlot = 1;

  for (let evenSlot = 0; evenSlot < numbers.length; evenSlot += 2) {
    if (numbers[evenSlot] % 2 !== 0) {
      // The even slot holds an odd number. Find an odd slot that holds an even number.
      while (numbers[oddSlot] % 2 !== 0) {
        oddSlot += 2;
      }
      const temporary = numbers[evenSlot];
      numbers[evenSlot] = numbers[oddSlot];
      numbers[oddSlot] = temporary;
    }
  }
}

function assertArranged(result, original) {
  result.forEach((number, index) => {
    const isOdd = number % 2 !== 0;
    assert.equal(isOdd, index % 2 === 1);
  });
  const sortedResult = result.slice().sort((a, b) => a - b);
  const sortedOriginal = original.slice().sort((a, b) => a - b);
  assert.deepEqual(sortedResult, sortedOriginal);
}

const cases = [[4, 2, 5, 7], [3, 2], [3, 1, 2, 4], [], [2, 4, 1, 3], [-3, -2, 6, 5], [1, 3, 5, 2, 4, 6]];
for (const original of cases) {
  const working = original.slice();
  arrangeByParityIndex(working);
  assertArranged(working, original);
}
const sample = [4, 2, 5, 7];
arrangeByParityIndex(sample);
assert.deepEqual(sample, [4, 5, 2, 7]);
const another = [3, 1, 2, 4];
arrangeByParityIndex(another);
assert.deepEqual(another, [4, 1, 2, 3]);
console.log('Solution 39: all tests passed (two slot pointers)');
```

**Dry run of the improved approach:** `[3, 1, 2, 4]`.

| Step | evenSlot | oddSlot | numbers[evenSlot] | action | array after |
|---|---|---|---|---|---|
| 1 | 0 | 1 | 3 (odd) | the even slot is wrong; `numbers[1]` = 1 is odd, so oddSlot becomes 3; `numbers[3]` = 4 is even, so swap slots 0 and 3 | 4, 1, 2, 3 |
| 2 | 2 | 3 | 2 (even) | already correct | 4, 1, 2, 3 |
| 3 | 4 | | | `evenSlot < length` is false, stop | 4, 1, 2, 3 |

**Time complexity of the improved approach:** O(n). `evenSlot` visits n / 2 positions, and `oddSlot` moves forward only, over at most n / 2 positions in total.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The two-list version is simple to understand and needs no reasoning about pointers, at the cost of O(n) extra memory. The in-place version uses O(1) memory but relies on the guarantee that the numbers of evens and odds are equal. Without that guarantee, `oddSlot` could run past the end of the array, so the precondition must be stated. The reason `oddSlot` never needs to go backward: every odd index before it already holds an odd number (it was checked, or it received one in a swap).

### Solution 40: Rotate Array Using Reversals

The rotate-by-one version comes first.

```js
const assert = require('node:assert/strict');

function rotateRight(numbers, k) {
  const length = numbers.length;
  if (length === 0) {
    return;
  }
  const steps = k % length;

  for (let step = 0; step < steps; step += 1) {
    const last = numbers[length - 1];
    for (let index = length - 1; index > 0; index -= 1) {
      numbers[index] = numbers[index - 1];
    }
    numbers[0] = last;
  }
}

const seven = [1, 2, 3, 4, 5, 6, 7];
rotateRight(seven, 3);
assert.deepEqual(seven, [5, 6, 7, 1, 2, 3, 4]);

const four = [-1, -100, 3, 99];
rotateRight(four, 2);
assert.deepEqual(four, [3, 99, -1, -100]);

const two = [1, 2];
rotateRight(two, 5);
assert.deepEqual(two, [2, 1]);

const empty = [];
rotateRight(empty, 3);
assert.deepEqual(empty, []);

const unchanged = [1, 2, 3]; // additional test: k = 0 and k equal to the length
rotateRight(unchanged, 0);
assert.deepEqual(unchanged, [1, 2, 3]);
rotateRight(unchanged, 3);
assert.deepEqual(unchanged, [1, 2, 3]);
console.log('Solution 40: all tests passed (one step at a time)');
```

**Approach:** First reduce `k` to `k % length`, because rotating by the full length changes nothing. Then repeat a one-step rotation: remember the last number, slide every other number one place to the right (starting from the back so nothing is overwritten before it is moved), and put the remembered number at the front.

**Dry run:** `[1, 2, 3, 4, 5, 6, 7]`, `k = 3`.

| Step | array after the rotation by one |
|---|---|
| 1 | 7, 1, 2, 3, 4, 5, 6 |
| 2 | 6, 7, 1, 2, 3, 4, 5 |
| 3 | 5, 6, 7, 1, 2, 3, 4 |

**Time complexity:** O(n * k) where `k` is the reduced step count (less than n), so up to O(n²).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array (the remainder by zero would be `NaN`, so return early). `k = 0`. `k` a multiple of the length. `k` larger than the length.

**Additional test:** `k = 0` and `k = 3` on a 3-element array leave `[1, 2, 3]` unchanged (also asserted above).

#### Improved approach: three reversals

Reversing the whole array puts the last `k` numbers at the front, but backwards, and the other numbers at the back, also backwards. Reversing each of the two parts again puts every part back in its original order.

```js
const assert = require('node:assert/strict');

function reverseRange(items, start, end) {
  let left = start;
  let right = end;
  while (left < right) {
    const temporary = items[left];
    items[left] = items[right];
    items[right] = temporary;
    left += 1;
    right -= 1;
  }
}

function rotateRight(numbers, k) {
  const length = numbers.length;
  if (length === 0) {
    return;
  }
  const steps = k % length;

  reverseRange(numbers, 0, length - 1);
  reverseRange(numbers, 0, steps - 1);
  reverseRange(numbers, steps, length - 1);
}

const seven = [1, 2, 3, 4, 5, 6, 7];
rotateRight(seven, 3);
assert.deepEqual(seven, [5, 6, 7, 1, 2, 3, 4]);

const four = [-1, -100, 3, 99];
rotateRight(four, 2);
assert.deepEqual(four, [3, 99, -1, -100]);

const two = [1, 2];
rotateRight(two, 5);
assert.deepEqual(two, [2, 1]);

const empty = [];
rotateRight(empty, 3);
assert.deepEqual(empty, []);

const unchanged = [1, 2, 3];
rotateRight(unchanged, 0);
assert.deepEqual(unchanged, [1, 2, 3]);
rotateRight(unchanged, 3);
assert.deepEqual(unchanged, [1, 2, 3]);

const big = [1, 2, 3, 4, 5];
rotateRight(big, 1000000002); // 1000000002 % 5 = 2
assert.deepEqual(big, [4, 5, 1, 2, 3]);
console.log('Solution 40: all tests passed (three reversals)');
```

**Dry run of the improved approach:** `[1, 2, 3, 4, 5, 6, 7]`, `k = 3` (so `steps = 3`).

| Step | action | array after |
|---|---|---|
| 1 | reverse the whole array (indexes 0 to 6) | 7, 6, 5, 4, 3, 2, 1 |
| 2 | reverse the first `steps` numbers (indexes 0 to 2) | 5, 6, 7, 4, 3, 2, 1 |
| 3 | reverse the rest (indexes 3 to 6) | 5, 6, 7, 1, 2, 3, 4 |

**Time complexity of the improved approach:** O(n). Each element is swapped at most twice in total across the three reversals.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The one-step version is simple but slow when `k` is large, because it moves every number `k` times. The three-reversal version always moves each number a constant number of times. Another O(n) approach copies into a new array at position `(index + k) % length`, which is simpler but uses O(n) extra memory. When `steps` is 0 the second reversal covers the range `0` to `-1`, which does nothing because the `left < right` loop does not run. That is why the helper's loop condition makes the edge case safe without an extra check.

### Solution 41: Three Sum

The brute-force idea comes first: sort a copy, try every triple of positions, and remember which triplets were already reported.

```js
const assert = require('node:assert/strict');

function threeSumZero(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  const triplets = [];
  const reported = new Set();

  for (let first = 0; first < sorted.length; first += 1) {
    for (let second = first + 1; second < sorted.length; second += 1) {
      for (let third = second + 1; third < sorted.length; third += 1) {
        if (sorted[first] + sorted[second] + sorted[third] === 0) {
          const key = sorted[first] + ',' + sorted[second] + ',' + sorted[third];
          if (!reported.has(key)) {
            reported.add(key);
            triplets.push([sorted[first], sorted[second], sorted[third]]);
          }
        }
      }
    }
  }
  return triplets;
}

assert.deepEqual(threeSumZero([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]]);
assert.deepEqual(threeSumZero([0, 0, 0, 0]), [[0, 0, 0]]);
assert.deepEqual(threeSumZero([-2, 0, 1, 1, 2]), [[-2, 0, 2], [-2, 1, 1]]);
assert.deepEqual(threeSumZero([1, 2]), []);
assert.deepEqual(threeSumZero([]), []);
const original = [3, -1, -2];
assert.deepEqual(threeSumZero(original), [[-2, -1, 3]]); // additional test
assert.deepEqual(original, [3, -1, -2]); // the input is not changed
console.log('Solution 41: all tests passed (brute force)');
```

**Approach:** Sort a copy so each triplet is written smallest to largest and equal triplets look identical. Try every combination of three positions in increasing order. When the sum is zero, build a text key such as `'-1,0,1'`; if the key is new, store the triplet. The loops visit triplets in ascending order, so the result is ascending as the problem asks.

**Dry run:** `[-1, 0, 1, 2, -1, -4]`, sorted copy `[-4, -1, -1, 0, 1, 2]` (first zero-sum triples only).

| first | second | third | values | sum | action |
|---|---|---|---|---|---|
| 1 | 2 | 5 | -1, -1, 2 | 0 | new key `-1,-1,2`, store |
| 1 | 3 | 4 | -1, 0, 1 | 0 | new key `-1,0,1`, store |
| 2 | 3 | 4 | -1, 0, 1 | 0 | key already reported, skip |

The result is `[[-1, -1, 2], [-1, 0, 1]]`.

**Time complexity:** O(n³) for the loops (the sort adds O(n log n)).

**Space complexity:** O(n + t) auxiliary: the sorted copy, plus the set and the result for t distinct triplets.

**Edge cases:** Fewer than 3 numbers. All zeros (one triplet). No triplets. Negative-only or positive-only arrays (no zero sum).

**Additional test:** `threeSumZero([3, -1, -2])` is `[[-2, -1, 3]]` and the input stays `[3, -1, -2]` (also asserted above).

#### Improved approach: sort, anchor, converge

After sorting, fix an `anchor`. The other two numbers must add up to `-sorted[anchor]`, and they lie to the right of the anchor, which is exactly the sorted pair search. Duplicates are handled by skipping an anchor equal to the previous anchor, and by skipping repeated values after each hit.

```js
const assert = require('node:assert/strict');

function threeSumZero(numbers) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  const triplets = [];

  for (let anchor = 0; anchor < sorted.length - 2; anchor += 1) {
    if (sorted[anchor] > 0) {
      break; // all three numbers would be positive, so the sum cannot be zero
    }
    if (anchor > 0 && sorted[anchor] === sorted[anchor - 1]) {
      continue; // the triplets for this anchor value were already found
    }

    let left = anchor + 1;
    let right = sorted.length - 1;
    while (left < right) {
      const sum = sorted[anchor] + sorted[left] + sorted[right];
      if (sum === 0) {
        triplets.push([sorted[anchor], sorted[left], sorted[right]]);
        const leftValue = sorted[left];
        const rightValue = sorted[right];
        while (left < right && sorted[left] === leftValue) {
          left += 1;
        }
        while (left < right && sorted[right] === rightValue) {
          right -= 1;
        }
      } else if (sum < 0) {
        left += 1;
      } else {
        right -= 1;
      }
    }
  }
  return triplets;
}

assert.deepEqual(threeSumZero([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]]);
assert.deepEqual(threeSumZero([0, 0, 0, 0]), [[0, 0, 0]]);
assert.deepEqual(threeSumZero([-2, 0, 1, 1, 2]), [[-2, 0, 2], [-2, 1, 1]]);
assert.deepEqual(threeSumZero([1, 2]), []);
assert.deepEqual(threeSumZero([]), []);
const original = [3, -1, -2];
assert.deepEqual(threeSumZero(original), [[-2, -1, 3]]);
assert.deepEqual(original, [3, -1, -2]);
assert.deepEqual(threeSumZero([-5, 1, 2, 3, 4]), [[-5, 1, 4], [-5, 2, 3]]);
console.log('Solution 41: all tests passed (anchor and two pointers)');
```

**Dry run of the improved approach:** `[-1, 0, 1, 2, -1, -4]`, sorted `[-4, -1, -1, 0, 1, 2]` (indexes 0 to 5).

| anchor (value) | left | right | sum | action | triplets after |
|---|---|---|---|---|---|
| 0 (-4) | 1 | 5 | -4 - 1 + 2 = -3 | too small, left becomes 2 | none |
| 0 (-4) | 2 | 5 | -4 - 1 + 2 = -3 | too small, left becomes 3 | none |
| 0 (-4) | 3 | 5 | -4 + 0 + 2 = -2 | too small, left becomes 4 | none |
| 0 (-4) | 4 | 5 | -4 + 1 + 2 = -1 | too small, left becomes 5, loop ends | none |
| 1 (-1) | 2 | 5 | -1 - 1 + 2 = 0 | hit: store `[-1, -1, 2]`; skip the copies, left becomes 3, right becomes 4 | [-1,-1,2] |
| 1 (-1) | 3 | 4 | -1 + 0 + 1 = 0 | hit: store `[-1, 0, 1]`; skip the copies, left becomes 4, and the loop ends | [-1,-1,2] [-1,0,1] |
| 2 (-1) | | | | same value as the previous anchor, skip | |
| 3 (0) | 4 | 5 | 0 + 1 + 2 = 3 | too big, right becomes 4, loop ends | |
| 4 | | | | `anchor < length - 2` is false, the loop ends | |

**Time complexity of the improved approach:** O(n²). The sort is O(n log n). Each anchor runs a pointer walk of O(n), and there are n anchors.

**Space complexity of the improved approach:** O(n) auxiliary for the sorted copy (plus the output). If you may sort the input itself the extra space is O(1), ignoring the sort's own memory.

**Trade-offs:** The brute force is easy to trust and perfectly fine for 50 numbers, but for 1,000 numbers it checks about 166 million triples. The sorted-anchor version checks about half a million pair steps. Sorting is also what makes duplicate handling straightforward: equal values sit together, so skipping them is a short loop. A hash-set version exists (for each anchor, look up the complement), but removing duplicate triplets from it needs extra bookkeeping, which is why this problem is the classic place to prefer pointers.

### Solution 42: Three Sum Closest

The brute-force idea comes first: try every triple of positions.

```js
const assert = require('node:assert/strict');

function threeSumClosest(numbers, target) {
  let bestSum = numbers[0] + numbers[1] + numbers[2];
  let bestDistance = Math.abs(bestSum - target);

  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      for (let third = second + 1; third < numbers.length; third += 1) {
        const sum = numbers[first] + numbers[second] + numbers[third];
        const distance = Math.abs(sum - target);
        if (distance < bestDistance || (distance === bestDistance && sum < bestSum)) {
          bestSum = sum;
          bestDistance = distance;
        }
      }
    }
  }
  return bestSum;
}

assert.equal(threeSumClosest([-1, 2, 1, -4], 1), 2);
assert.equal(threeSumClosest([0, 0, 0], 1), 0);
assert.equal(threeSumClosest([0, 2, 4, 6], 9), 8);
assert.equal(threeSumClosest([1, 1, 1, 0], -100), 2);
assert.equal(threeSumClosest([1, 2, 3], 6), 6); // additional test: an exact hit
console.log('Solution 42: all tests passed (brute force)');
```

**Approach:** Start with the first three numbers as the best sum so far. Try every triple of positions, and replace the best sum whenever a triple is closer to the target, or equally close with a smaller sum.

**Dry run:** `[0, 2, 4, 6]`, `target = 9`.

| triple (positions) | values | sum | distance | best sum after |
|---|---|---|---|---|
| start (0, 1, 2) | 0, 2, 4 | 6 | 3 | 6 |
| (0, 1, 3) | 0, 2, 6 | 8 | 1 | 8 |
| (0, 2, 3) | 0, 4, 6 | 10 | 1 | 8 (equal distance, 10 is not smaller) |
| (1, 2, 3) | 2, 4, 6 | 12 | 3 | 8 |

**Time complexity:** O(n³).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Exactly three numbers (one triple). Negative numbers. A tie in distance between two different sums.

**Additional test:** `threeSumClosest([1, 2, 3], 6)` is `6` (also asserted above).

#### Improved approach: sort a copy, anchor, converge

Sort a copy. For each anchor, the best partner pair is found by the closest-pair-sum pointer walk of Problem 22, now aiming at `target - anchor value`. Inside one anchor the argument is the same as before: a skipped pair is never better than a pair already checked.

```js
const assert = require('node:assert/strict');

function threeSumClosest(numbers, target) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  let bestSum = sorted[0] + sorted[1] + sorted[2];
  let bestDistance = Math.abs(bestSum - target);

  for (let anchor = 0; anchor < sorted.length - 2; anchor += 1) {
    let left = anchor + 1;
    let right = sorted.length - 1;
    while (left < right) {
      const sum = sorted[anchor] + sorted[left] + sorted[right];
      const distance = Math.abs(sum - target);
      if (distance < bestDistance || (distance === bestDistance && sum < bestSum)) {
        bestSum = sum;
        bestDistance = distance;
      }
      if (sum === target) {
        return sum;
      }
      if (sum < target) {
        left += 1;
      } else {
        right -= 1;
      }
    }
  }
  return bestSum;
}

assert.equal(threeSumClosest([-1, 2, 1, -4], 1), 2);
assert.equal(threeSumClosest([0, 0, 0], 1), 0);
assert.equal(threeSumClosest([0, 2, 4, 6], 9), 8);
assert.equal(threeSumClosest([1, 1, 1, 0], -100), 2);
assert.equal(threeSumClosest([1, 2, 3], 6), 6);
const original = [5, -3, 8, 1];
assert.equal(threeSumClosest(original, 100), 14);
assert.deepEqual(original, [5, -3, 8, 1]); // the input is not changed
console.log('Solution 42: all tests passed (anchor and two pointers)');
```

**Dry run of the improved approach:** `[-1, 2, 1, -4]`, `target = 1`; the sorted copy is `[-4, -1, 1, 2]`.

| anchor (value) | left | right | sum | distance | best sum after | decision |
|---|---|---|---|---|---|---|
| start | | | -4 - 1 + 1 = -4 | 5 | -4 | (initial best from the first three sorted numbers) |
| 0 (-4) | 1 | 3 | -4 - 1 + 2 = -3 | 4 | -3 | below the target, left becomes 2 |
| 0 (-4) | 2 | 3 | -4 + 1 + 2 = -1 | 2 | -1 | below the target, left becomes 3, loop ends |
| 1 (-1) | 2 | 3 | -1 + 1 + 2 = 2 | 1 | 2 | above the target, right becomes 2, loop ends |
| 2 | | | | | 2 | `anchor < length - 2` is false, the loop ends |

The function returns 2.

**Time complexity of the improved approach:** O(n²). The sort is O(n log n), and each of the n anchors runs an O(n) pointer walk.

**Space complexity of the improved approach:** O(n) auxiliary for the sorted copy.

**Trade-offs:** The brute force needs no sorting and shows the idea clearly, but 1,000 numbers mean about 166 million triples. The pointer version is quadratic: about half a million steps. Unlike Three Sum there is no need to skip duplicates, because the answer is a single number rather than a list of triplets. The early return when the sum equals the target is an optimisation only, not needed for correctness.

### Solution 43: Count Valid Triangles

The brute-force idea comes first: test every triple of positions.

```js
const assert = require('node:assert/strict');

function countValidTriangles(sides) {
  let count = 0;
  for (let first = 0; first < sides.length; first += 1) {
    for (let second = first + 1; second < sides.length; second += 1) {
      for (let third = second + 1; third < sides.length; third += 1) {
        const a = sides[first];
        const b = sides[second];
        const c = sides[third];
        if (a + b > c && a + c > b && b + c > a) {
          count += 1;
        }
      }
    }
  }
  return count;
}

assert.equal(countValidTriangles([2, 2, 3, 4]), 3);
assert.equal(countValidTriangles([4, 2, 3, 4]), 4);
assert.equal(countValidTriangles([1, 2, 3]), 0);
assert.equal(countValidTriangles([2, 2]), 0);
assert.equal(countValidTriangles([]), 0);
assert.equal(countValidTriangles([5, 5, 5, 5]), 4); // additional test: four positions give four triples
console.log('Solution 43: all tests passed (brute force)');
```

**Approach:** Look at every triple of positions and test all three triangle inequalities: each side must be shorter than the sum of the other two. Count the triples that pass.

**Dry run:** `[2, 2, 3, 4]`.

| positions | sides | inequalities hold? | count after |
|---|---|---|---|
| (0, 1, 2) | 2, 2, 3 | 4 > 3, 5 > 2, 5 > 2: yes | 1 |
| (0, 1, 3) | 2, 2, 4 | 4 > 4 is false: no | 1 |
| (0, 2, 3) | 2, 3, 4 | 5 > 4, 6 > 3, 7 > 2: yes | 2 |
| (1, 2, 3) | 2, 3, 4 | yes | 3 |

**Time complexity:** O(n³).

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than 3 sides. Degenerate triples such as `1, 2, 3` (the sum of the two shorter sides equals the longest side, which does not count). Equal sides.

**Additional test:** `countValidTriangles([5, 5, 5, 5])` is `4` (choosing 3 of 4 positions, also asserted above).

#### Improved approach: sort, fix the longest side, count with pointers

After sorting, for the triple with the longest side at index `c`, the other two sides come from earlier positions, and the only condition left is `shorter + middle > longest`. For a fixed `c`, run `left` from the start and `right` from `c - 1`. When `sorted[left] + sorted[right] > sorted[c]`, every position from `left` to `right - 1` also works with `right`, because those sides are at least `sorted[left]`. That is `right - left` triangles in one step.

```js
const assert = require('node:assert/strict');

function countValidTriangles(sides) {
  const sorted = sides.slice().sort((a, b) => a - b);
  let count = 0;

  for (let longest = sorted.length - 1; longest >= 2; longest -= 1) {
    let left = 0;
    let right = longest - 1;
    while (left < right) {
      if (sorted[left] + sorted[right] > sorted[longest]) {
        count += right - left; // sorted[left .. right - 1] each pair with sorted[right]
        right -= 1;
      } else {
        left += 1; // sorted[left] is too short for sorted[right] and for everything before right
      }
    }
  }
  return count;
}

assert.equal(countValidTriangles([2, 2, 3, 4]), 3);
assert.equal(countValidTriangles([4, 2, 3, 4]), 4);
assert.equal(countValidTriangles([1, 2, 3]), 0);
assert.equal(countValidTriangles([2, 2]), 0);
assert.equal(countValidTriangles([]), 0);
assert.equal(countValidTriangles([5, 5, 5, 5]), 4);
assert.equal(countValidTriangles([0, 1, 1, 1]), 1); // zero-length sides never help
console.log('Solution 43: all tests passed (sort, fix the longest, two pointers)');
```

**Dry run of the improved approach:** `[2, 2, 3, 4]`, already sorted (indexes 0 to 3).

| longest (value) | left | right | sum of sorted[left] + sorted[right] | greater than the longest? | count after | move |
|---|---|---|---|---|---|---|
| 3 (4) | 0 | 2 | 2 + 3 = 5 | yes, add `2 - 0 = 2` | 2 | right becomes 1 |
| 3 (4) | 0 | 1 | 2 + 2 = 4 | no (4 > 4 is false) | 2 | left becomes 1, loop ends |
| 2 (3) | 0 | 1 | 2 + 2 = 4 | yes (4 > 3), add `1 - 0 = 1` | 3 | right becomes 0, loop ends |

The function returns 3. The loop over `longest` stops after index 2.

**Time complexity of the improved approach:** O(n²). The sort is O(n log n). For each longest side the pointers walk at most n steps.

**Space complexity of the improved approach:** O(n) auxiliary for the sorted copy.

**Trade-offs:** The brute force needs no sort and makes the triangle rule explicit, but it is cubic: about 166 million triples for 1,000 sides. The pointer version needs the sort, and its correctness rests on the observation that after sorting only one inequality (`two shorter > longest`) matters. It counts triples by **position**, so equal lengths at different positions count as different triangles, exactly as the problem says.

### Solution 44: Trapping Rain Water

The brute-force idea comes first: for each bar, scan for the tallest bar on each side.

```js
const assert = require('node:assert/strict');

function trappedRainWater(heights) {
  let water = 0;

  for (let index = 0; index < heights.length; index += 1) {
    let tallestLeft = heights[index];
    for (let left = 0; left < index; left += 1) {
      tallestLeft = Math.max(tallestLeft, heights[left]);
    }
    let tallestRight = heights[index];
    for (let right = index + 1; right < heights.length; right += 1) {
      tallestRight = Math.max(tallestRight, heights[right]);
    }
    water += Math.min(tallestLeft, tallestRight) - heights[index];
  }
  return water;
}

assert.equal(trappedRainWater([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6);
assert.equal(trappedRainWater([4, 2, 0, 3, 2, 5]), 9);
assert.equal(trappedRainWater([5, 0, 5]), 5);
assert.equal(trappedRainWater([1, 2, 3]), 0);
assert.equal(trappedRainWater([]), 0);
assert.equal(trappedRainWater([3]), 0);
assert.equal(trappedRainWater([2, 0, 2]), 2); // additional test
console.log('Solution 44: all tests passed (brute force)');
```

**Approach:** The water above a bar depends only on the tallest bar to its left and the tallest bar to its right (each side includes the bar itself, so the difference is never negative). For every bar, scan both sides to find those two heights, take the smaller, subtract the bar's own height, and add the result to the total.

**Dry run:** `[5, 0, 5]`.

| index | height | tallest left | tallest right | water above | total after |
|---|---|---|---|---|---|
| 0 | 5 | 5 | 5 | 5 - 5 = 0 | 0 |
| 1 | 0 | 5 | 5 | 5 - 0 = 5 | 5 |
| 2 | 5 | 5 | 5 | 0 | 5 |

**Time complexity:** O(n²), because each bar triggers two scans.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Fewer than 3 bars (no water). Strictly increasing or decreasing heights (no water). A flat map (no water).

**Additional test:** `trappedRainWater([2, 0, 2])` is `2` (also asserted above).

#### Improved approach: two pointers with running maxima

Keep `leftMax` (the tallest bar from the left end up to `left`) and `rightMax` (the tallest bar from the right end down to `right`). If `leftMax < rightMax`, the right side has a wall taller than `leftMax`, so the water above the **next bar on the left** is decided by `leftMax` alone, and that bar can be finished right now. Otherwise do the mirror image on the right. Each bar is finished exactly once.

```js
const assert = require('node:assert/strict');

function trappedRainWater(heights) {
  if (heights.length < 3) {
    return 0;
  }

  let left = 0;
  let right = heights.length - 1;
  let leftMax = heights[left];
  let rightMax = heights[right];
  let water = 0;

  while (left < right) {
    if (leftMax < rightMax) {
      left += 1;
      leftMax = Math.max(leftMax, heights[left]);
      water += leftMax - heights[left];
    } else {
      right -= 1;
      rightMax = Math.max(rightMax, heights[right]);
      water += rightMax - heights[right];
    }
  }
  return water;
}

assert.equal(trappedRainWater([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6);
assert.equal(trappedRainWater([4, 2, 0, 3, 2, 5]), 9);
assert.equal(trappedRainWater([5, 0, 5]), 5);
assert.equal(trappedRainWater([1, 2, 3]), 0);
assert.equal(trappedRainWater([]), 0);
assert.equal(trappedRainWater([3]), 0);
assert.equal(trappedRainWater([2, 0, 2]), 2);
assert.equal(trappedRainWater([3, 2, 1, 0, 1, 2, 3]), 9);
console.log('Solution 44: all tests passed (two pointers)');
```

**Dry run of the improved approach:** `[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]` (indexes 0 to 11). Start: `left = 0`, `right = 11`, `leftMax = 0`, `rightMax = 1`, water 0.

| Step | comparison | move | bar finished | leftMax | rightMax | water added | water total |
|---|---|---|---|---|---|---|---|
| 1 | 0 < 1 | left becomes 1 | height 1 | 1 | 1 | 0 | 0 |
| 2 | 1 < 1 is false | right becomes 10 | height 2 | 1 | 2 | 0 | 0 |
| 3 | 1 < 2 | left becomes 2 | height 0 | 1 | 2 | 1 | 1 |
| 4 | 1 < 2 | left becomes 3 | height 2 | 2 | 2 | 0 | 1 |
| 5 | 2 < 2 is false | right becomes 9 | height 1 | 2 | 2 | 1 | 2 |
| 6 | 2 < 2 is false | right becomes 8 | height 2 | 2 | 2 | 0 | 2 |
| 7 | 2 < 2 is false | right becomes 7 | height 3 | 2 | 3 | 0 | 2 |
| 8 | 2 < 3 | left becomes 4 | height 1 | 2 | 3 | 1 | 3 |
| 9 | 2 < 3 | left becomes 5 | height 0 | 2 | 3 | 2 | 5 |
| 10 | 2 < 3 | left becomes 6 | height 1 | 2 | 3 | 1 | 6 |
| 11 | 2 < 3 | left becomes 7 | height 3 | 3 | 3 | 0 | 6 |
| end | `left < right` is false (both are 7) | | | | | | 6 |

**Time complexity of the improved approach:** O(n). Each pass moves one pointer inward, so there are n - 1 passes.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The brute force is the direct translation of the definition and is fine for a few hundred bars, but it does about n² / 2 reads, which is 50 million for 10,000 bars. A middle solution precomputes two arrays (tallest to the left of each bar, tallest to the right of each bar) in O(n) time and O(n) space. The pointer version reaches O(n) time with O(1) space by never storing those arrays: it only needs to know, at each step, which side has the lower wall, because that side's maximum decides the water over the bar being finished.

### Solution 45: Shortest Subarray to Sort

The idea of comparing with a sorted copy comes first.

```js
const assert = require('node:assert/strict');

function shortestUnsortedLength(numbers) {
  const sortedCopy = numbers.slice().sort((a, b) => a - b);
  let left = 0;
  let right = numbers.length - 1;

  while (left <= right && numbers[left] === sortedCopy[left]) {
    left += 1;
  }
  while (right >= left && numbers[right] === sortedCopy[right]) {
    right -= 1;
  }
  return right - left + 1;
}

assert.equal(shortestUnsortedLength([2, 6, 4, 8, 10, 9, 15]), 5);
assert.equal(shortestUnsortedLength([1, 2, 3, 4]), 0);
assert.equal(shortestUnsortedLength([2, 1]), 2);
assert.equal(shortestUnsortedLength([1, 3, 2, 2, 2]), 4);
assert.equal(shortestUnsortedLength([]), 0);
assert.equal(shortestUnsortedLength([1]), 0);
const original = [3, 2, 1]; // additional test
assert.equal(shortestUnsortedLength(original), 3);
assert.deepEqual(original, [3, 2, 1]); // the input is not changed
console.log('Solution 45: all tests passed (sorted copy)');
```

**Approach:** In the sorted copy every element is at its final position. Walk `left` forward while the original already matches the sorted copy: those positions are fine. Walk `right` backward the same way. What is left between `left` and `right` is the shortest stretch that must be sorted: everything outside it already sits in its final position, and the stretch itself contains at least one mismatch at each end. If the array is already sorted, `left` passes `right` and the length is 0.

**Dry run:** `[2, 6, 4, 8, 10, 9, 15]`; the sorted copy is `[2, 4, 6, 8, 9, 10, 15]`.

| Step | pointer | compared | result |
|---|---|---|---|
| 1 | left = 0 | 2 and 2 | equal, left becomes 1 |
| 2 | left = 1 | 6 and 4 | different, stop at 1 |
| 3 | right = 6 | 15 and 15 | equal, right becomes 5 |
| 4 | right = 5 | 9 and 10 | different, stop at 5 |
| 5 | | | return `5 - 1 + 1 = 5` |

**Time complexity:** O(n log n), dominated by the sort.

**Space complexity:** O(n) auxiliary for the sorted copy.

**Edge cases:** Already sorted (the first loop runs to the end, the result is 0). Empty or one-element array. Duplicates (compared by value, which is correct because equal values are interchangeable).

**Additional test:** `shortestUnsortedLength([3, 2, 1])` is `3` and the input is unchanged (also asserted above).

#### Improved approach: one loop with two moving indexes, no sorting

Scan from the left keeping the maximum so far: an element **smaller** than that maximum is out of place, because something bigger is before it. The last such element is the **end** of the stretch. Scan from the right keeping the minimum so far: an element **larger** than that minimum is out of place, because something smaller is after it. The last such element (the leftmost one) is the **start**. The two scans can share one loop where `left` goes up and `right` goes down.

```js
const assert = require('node:assert/strict');

function shortestUnsortedLength(numbers) {
  const length = numbers.length;
  let maxSoFar = -Infinity;
  let minSoFar = Infinity;
  let start = 0;
  let end = -1; // stays -1 when nothing is out of place

  for (let left = 0, right = length - 1; left < length; left += 1, right -= 1) {
    if (numbers[left] < maxSoFar) {
      end = left;
    } else {
      maxSoFar = numbers[left];
    }

    if (numbers[right] > minSoFar) {
      start = right;
    } else {
      minSoFar = numbers[right];
    }
  }
  return end === -1 ? 0 : end - start + 1;
}

assert.equal(shortestUnsortedLength([2, 6, 4, 8, 10, 9, 15]), 5);
assert.equal(shortestUnsortedLength([1, 2, 3, 4]), 0);
assert.equal(shortestUnsortedLength([2, 1]), 2);
assert.equal(shortestUnsortedLength([1, 3, 2, 2, 2]), 4);
assert.equal(shortestUnsortedLength([]), 0);
assert.equal(shortestUnsortedLength([1]), 0);
assert.equal(shortestUnsortedLength([3, 2, 1]), 3);
assert.equal(shortestUnsortedLength([1, 2, 3, 3, 3]), 0);
assert.equal(shortestUnsortedLength([1, 5, 2, 3, 4, 6]), 4);
console.log('Solution 45: all tests passed (running max and min)');
```

**Dry run of the improved approach:** `[1, 3, 2, 2, 2]` (length 5). Start: `maxSoFar = -Infinity`, `minSoFar = Infinity`, `start = 0`, `end = -1`.

| Step | left | numbers[left] | maxSoFar after | end after | right | numbers[right] | minSoFar after | start after |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1 | 1 | -1 | 4 | 2 | 2 | 0 |
| 2 | 1 | 3 | 3 | -1 | 3 | 2 | 2 | 0 |
| 3 | 2 | 2 (below the max 3) | 3 | 2 | 2 | 2 | 2 | 0 |
| 4 | 3 | 2 (below the max 3) | 3 | 3 | 1 | 3 (above the min 2) | 2 | 1 |
| 5 | 4 | 2 (below the max 3) | 3 | 4 | 0 | 1 | 1 | 1 |

The result is `end - start + 1 = 4 - 1 + 1 = 4`.

**Time complexity of the improved approach:** O(n), one loop.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The sorted-copy version is easy to explain and to check, but it needs O(n log n) time and O(n) memory. The one-loop version needs neither. Its idea is subtler: an element is "misplaced" if a larger value appeared before it, or a smaller value appears after it. The "last such" positions give the exact boundaries, because positions beyond them are not out of place. A common mistake is to use `<=` and `>=`, which would treat equal neighbours as out of place and give a longer answer for inputs such as `[1, 2, 3, 3, 3]`.

### Solution 46: Boats to Save People

The nested-search idea comes first: take the heaviest person left, then search for the heaviest person who still fits with them.

```js
const assert = require('node:assert/strict');

function minBoats(weights, limit) {
  const sorted = weights.slice().sort((a, b) => a - b);
  const used = new Array(sorted.length).fill(false);
  let boats = 0;

  for (let heavy = sorted.length - 1; heavy >= 0; heavy -= 1) {
    if (used[heavy]) {
      continue;
    }
    used[heavy] = true;
    boats += 1;

    // Find the heaviest unused person who still fits in this boat.
    for (let partner = heavy - 1; partner >= 0; partner -= 1) {
      if (!used[partner] && sorted[heavy] + sorted[partner] <= limit) {
        used[partner] = true;
        break;
      }
    }
  }
  return boats;
}

assert.equal(minBoats([1, 2], 3), 1);
assert.equal(minBoats([3, 2, 2, 1], 3), 3);
assert.equal(minBoats([3, 5, 3, 4], 5), 4);
assert.equal(minBoats([], 5), 0);
assert.equal(minBoats([5], 5), 1);
const original = [4, 1, 3, 2];
assert.equal(minBoats(original, 5), 2); // additional test: 4 + 1 and 3 + 2
assert.deepEqual(original, [4, 1, 3, 2]); // the input is not changed
console.log('Solution 46: all tests passed (nested search)');
```

**Approach:** Sort a copy so people are in weight order. Starting from the heaviest unassigned person, open a boat for them and look through the lighter people (heaviest first) for one who is still unassigned and fits. Mark both as assigned. Pairing the heaviest person with the heaviest partner who fits is never worse than any other pairing, so the count is minimal.

**Dry run:** `weights = [3, 2, 2, 1]`, `limit = 3`; sorted `[1, 2, 2, 3]`.

| heavy index (weight) | action | boats after |
|---|---|---|
| 3 (weight 3) | open a boat; try partners 2, 2, 1: `3 + 2 = 5`, `3 + 2 = 5`, `3 + 1 = 4` all exceed 3, so alone | 1 |
| 2 (weight 2) | open a boat; partner at index 1 (weight 2): `4 > 3`; partner at index 0 (weight 1): `3 <= 3`, pair them | 2 |
| 1 (weight 2) | open a boat; the only lighter person is already used, so alone | 3 |
| 0 (weight 1) | already used, skip | 3 |

**Time complexity:** O(n²) for the nested search, plus O(n log n) for the sort.

**Space complexity:** O(n) auxiliary for the sorted copy and the `used` flags.

**Edge cases:** Nobody waiting (0 boats). One person. Nobody can pair (every person gets a boat). Everyone can pair.

**Additional test:** `minBoats([4, 1, 3, 2], 5)` is `2` and the input is unchanged (also asserted above).

#### Improved approach: lightest and heaviest with two pointers

After sorting, the heaviest person must travel somehow. If even the lightest person cannot share a boat with them, nobody can, so they go alone. If the lightest can share, pairing the heaviest with the lightest is at least as good as any other pairing: it uses a boat that has room and removes the person who is easiest to place from the line. Each pass of the loop uses exactly one boat.

```js
const assert = require('node:assert/strict');

function minBoats(weights, limit) {
  const sorted = weights.slice().sort((a, b) => a - b);
  let light = 0;
  let heavy = sorted.length - 1;
  let boats = 0;

  while (light <= heavy) {
    if (light < heavy && sorted[light] + sorted[heavy] <= limit) {
      light += 1; // the lightest person shares this boat
    }
    heavy -= 1; // the heaviest person always leaves in this boat
    boats += 1;
  }
  return boats;
}

assert.equal(minBoats([1, 2], 3), 1);
assert.equal(minBoats([3, 2, 2, 1], 3), 3);
assert.equal(minBoats([3, 5, 3, 4], 5), 4);
assert.equal(minBoats([], 5), 0);
assert.equal(minBoats([5], 5), 1);
const original = [4, 1, 3, 2];
assert.equal(minBoats(original, 5), 2);
assert.deepEqual(original, [4, 1, 3, 2]);
assert.equal(minBoats([1, 1, 1, 1], 2), 2);
console.log('Solution 46: all tests passed (two pointers)');
```

**Dry run of the improved approach:** `weights = [3, 2, 2, 1]`, `limit = 3`; sorted `[1, 2, 2, 3]`.

| Step | light | heavy | people | sum | shares a boat? | boats after |
|---|---|---|---|---|---|---|
| 1 | 0 | 3 | 1 and 3 | 4 | no (4 > 3), heavy leaves alone, heavy becomes 2 | 1 |
| 2 | 0 | 2 | 1 and 2 | 3 | yes (3 <= 3), light becomes 1, heavy becomes 1 | 2 |
| 3 | 1 | 1 | 2 alone | | `light < heavy` is false, so one person, heavy becomes 0 | 3 |
| 4 | 1 | 0 | | | `light <= heavy` is false, stop | 3 |

**Time complexity of the improved approach:** O(n log n) for the sort, plus O(n) for the pointer walk, so O(n log n) overall.

**Space complexity of the improved approach:** O(n) auxiliary for the sorted copy.

**Trade-offs:** The nested search follows the "heaviest person first" reasoning directly, but it is quadratic. The pointer version needs the sorted order and does one pass. Both give the same count. The pointer version works because the decision about the heaviest person can be made at once when you can see the lightest person: if the lightest person does not fit with the heaviest, nobody does. If you sorted in place instead of on a copy, the caller's array would be reordered.

### Solution 47: K Closest Elements in a Sorted Array

The sort-by-distance idea comes first.

```js
const assert = require('node:assert/strict');

function kClosestInSorted(sortedNumbers, k, x) {
  const byDistance = sortedNumbers.slice().sort((a, b) => {
    const distanceDifference = Math.abs(a - x) - Math.abs(b - x);
    return distanceDifference !== 0 ? distanceDifference : a - b;
  });
  const closest = byDistance.slice(0, k);
  closest.sort((a, b) => a - b);
  return closest;
}

assert.deepEqual(kClosestInSorted([1, 2, 3, 4, 5], 4, 3), [1, 2, 3, 4]);
assert.deepEqual(kClosestInSorted([1, 2, 3, 4, 5], 4, -1), [1, 2, 3, 4]);
assert.deepEqual(kClosestInSorted([1, 1, 2, 3, 4, 5], 3, 3), [2, 3, 4]);
assert.deepEqual(kClosestInSorted([1, 3], 1, 2), [1]);
assert.deepEqual(kClosestInSorted([5], 1, 100), [5]);
assert.deepEqual(kClosestInSorted([1, 2, 3], 3, 0), [1, 2, 3]); // additional test: k is the whole array
console.log('Solution 47: all tests passed (sort by distance)');
```

**Approach:** Sort a copy by distance to `x` (with the smaller number first when distances tie), take the first `k`, and sort those back into ascending order. It does not use the fact that the input is already sorted.

**Dry run:** `[1, 3]`, `k = 1`, `x = 2`.

| Step | action | result |
|---|---|---|
| 1 | distances from 2 | 1 is 1 away, 3 is 1 away |
| 2 | sort by distance, tie goes to the smaller number | 1, 3 |
| 3 | take the first 1 | 1 |
| 4 | sort ascending | 1 |

**Time complexity:** O(n log n).

**Space complexity:** O(n) auxiliary for the copy.

**Edge cases:** `x` far outside the array. `k` equal to the whole array. Ties on distance. Duplicates.

**Additional test:** `kClosestInSorted([1, 2, 3], 3, 0)` is `[1, 2, 3]` (also asserted above).

#### Improved approach: shrink from both ends

In a sorted array the numbers closest to `x` are always one contiguous stretch. Start with the whole array. While the stretch holds more than `k` numbers, the end that is **farther** from `x` cannot be in the answer, so remove it. On a tie, the larger number loses (the smaller number wins the tie by the problem's rule).

```js
const assert = require('node:assert/strict');

function kClosestInSorted(sortedNumbers, k, x) {
  let left = 0;
  let right = sortedNumbers.length - 1;

  while (right - left + 1 > k) {
    const leftDistance = Math.abs(sortedNumbers[left] - x);
    const rightDistance = Math.abs(sortedNumbers[right] - x);
    if (leftDistance <= rightDistance) {
      right -= 1; // the right end is farther, or tied and larger
    } else {
      left += 1; // the left end is farther
    }
  }
  return sortedNumbers.slice(left, right + 1);
}

assert.deepEqual(kClosestInSorted([1, 2, 3, 4, 5], 4, 3), [1, 2, 3, 4]);
assert.deepEqual(kClosestInSorted([1, 2, 3, 4, 5], 4, -1), [1, 2, 3, 4]);
assert.deepEqual(kClosestInSorted([1, 1, 2, 3, 4, 5], 3, 3), [2, 3, 4]);
assert.deepEqual(kClosestInSorted([1, 3], 1, 2), [1]);
assert.deepEqual(kClosestInSorted([5], 1, 100), [5]);
assert.deepEqual(kClosestInSorted([1, 2, 3], 3, 0), [1, 2, 3]);
assert.deepEqual(kClosestInSorted([1, 2, 3, 4, 5], 2, 10), [4, 5]);
console.log('Solution 47: all tests passed (shrinking range)');
```

**Dry run of the improved approach:** `[1, 1, 2, 3, 4, 5]`, `k = 3`, `x = 3`.

| Step | left | right | stretch size | left distance | right distance | action |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 6 | \|1 - 3\| = 2 | \|5 - 3\| = 2 | tie, remove the larger number (right becomes 4) |
| 2 | 0 | 4 | 5 | 2 | \|4 - 3\| = 1 | left is farther, left becomes 1 |
| 3 | 1 | 4 | 4 | 2 | 1 | left is farther, left becomes 2 |
| 4 | 2 | 4 | 3 | | | size equals `k`, stop |

The result is `sortedNumbers.slice(2, 5)`, which is `[2, 3, 4]`.

**Time complexity of the improved approach:** O(n - k) for the pointer walk, plus O(k) for the final slice, so O(n) in the worst case, with no sort.

**Space complexity of the improved approach:** O(k) for the returned slice. Auxiliary space beyond the output is O(1).

**Trade-offs:** The sort-by-distance version works even if the input were not sorted (it ignores the order), and it is easy to extend to other rules. The shrinking version is linear but depends on sorted input: it is correct because the answer must be contiguous. For large arrays, a binary search for the starting position of the window gives O(log(n - k) + k), which is faster still but needs the binary search topic. Note that this problem uses pointers that remove elements from both ends of a range, which is how it differs from the sliding window of the next topic: the window never moves, it only gets smaller.

### Solution 48: Duplicate Zeros In Place

The shifting idea comes first: every time a zero is found, shift everything after it one position to the right.

```js
const assert = require('node:assert/strict');

function duplicateZerosInPlace(numbers) {
  const length = numbers.length;

  for (let index = 0; index < length; index += 1) {
    if (numbers[index] === 0) {
      for (let shift = length - 1; shift > index + 1; shift -= 1) {
        numbers[shift] = numbers[shift - 1];
      }
      if (index + 1 < length) {
        numbers[index + 1] = 0;
      }
      index += 1; // skip the zero that was just inserted
    }
  }
}

const first = [1, 0, 2, 3, 0, 4, 5, 0];
duplicateZerosInPlace(first);
assert.deepEqual(first, [1, 0, 0, 2, 3, 0, 0, 4]);

const second = [1, 2, 3];
duplicateZerosInPlace(second);
assert.deepEqual(second, [1, 2, 3]);

const third = [0, 1];
duplicateZerosInPlace(third);
assert.deepEqual(third, [0, 0]);

const empty = [];
duplicateZerosInPlace(empty);
assert.deepEqual(empty, []);

const fourth = [8, 4, 5, 0, 0, 0, 0, 7]; // additional test: many zeros push out the tail
duplicateZerosInPlace(fourth);
assert.deepEqual(fourth, [8, 4, 5, 0, 0, 0, 0, 0]);
console.log('Solution 48: all tests passed (shifting)');
```

**Approach:** Scan from the left. When a zero is found, move every number after it one position to the right (starting from the back so nothing is overwritten before it is moved; the last number falls off the end), then write a second zero right after the first, and skip over that new zero so it is not duplicated again.

**Dry run:** `[0, 1]`.

| index | number | action | array after |
|---|---|---|---|
| 0 | 0 | the shifting loop has nothing to move (no slot after index 1), so write a 0 at index 1 | 0, 0 |
| end | | the skip makes `index` 1 and the loop step makes it 2, so the scan ends | 0, 0 |

**Time complexity:** O(n²) in the worst case. A zero causes a shift of up to n positions.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty array. No zeros. A zero in the last slot (its duplicate falls off the end: the `index + 1 < length` check). Many zeros.

**Additional test:** `[8, 4, 5, 0, 0, 0, 0, 7]` becomes `[8, 4, 5, 0, 0, 0, 0, 0]` (also asserted above).

#### Improved approach: count the zeros, then write from the back

Imagine the array were long enough to hold the full result. The last original element would end at index `length + zeroCount - 1`. Walk `readIndex` backward over the original numbers and `writeIndex` backward over that imagined longer array, writing only the positions that exist. Since `writeIndex >= readIndex` at every step, a write never destroys a number that has not been read.

```js
const assert = require('node:assert/strict');

function duplicateZerosInPlace(numbers) {
  const length = numbers.length;
  let zeroCount = 0;
  for (const number of numbers) {
    if (number === 0) {
      zeroCount += 1;
    }
  }

  let writeIndex = length + zeroCount - 1; // where the last number would go if there were room
  for (let readIndex = length - 1; readIndex >= 0; readIndex -= 1) {
    if (writeIndex < length) {
      numbers[writeIndex] = numbers[readIndex];
    }
    if (numbers[readIndex] === 0) {
      writeIndex -= 1;
      if (writeIndex < length) {
        numbers[writeIndex] = 0; // the duplicate zero
      }
    }
    writeIndex -= 1;
  }
}

const first = [1, 0, 2, 3, 0, 4, 5, 0];
duplicateZerosInPlace(first);
assert.deepEqual(first, [1, 0, 0, 2, 3, 0, 0, 4]);

const second = [1, 2, 3];
duplicateZerosInPlace(second);
assert.deepEqual(second, [1, 2, 3]);

const third = [0, 1];
duplicateZerosInPlace(third);
assert.deepEqual(third, [0, 0]);

const empty = [];
duplicateZerosInPlace(empty);
assert.deepEqual(empty, []);

const fourth = [8, 4, 5, 0, 0, 0, 0, 7];
duplicateZerosInPlace(fourth);
assert.deepEqual(fourth, [8, 4, 5, 0, 0, 0, 0, 0]);

const allZeros = [0, 0, 0];
duplicateZerosInPlace(allZeros);
assert.deepEqual(allZeros, [0, 0, 0]);
console.log('Solution 48: all tests passed (write from the back)');
```

**Dry run of the improved approach:** `[1, 0, 2, 3, 0, 4, 5, 0]` (length 8, three zeros), so `writeIndex` starts at `8 + 3 - 1 = 10`.

| readIndex | number | writeIndex before | action | writeIndex after | array after |
|---|---|---|---|---|---|
| 7 | 0 | 10 | position 10 is outside the array, nothing written; zero: step back to 9, also outside | 8 | 1, 0, 2, 3, 0, 4, 5, 0 |
| 6 | 5 | 8 | position 8 is outside the array | 7 | 1, 0, 2, 3, 0, 4, 5, 0 |
| 5 | 4 | 7 | write 4 at index 7 | 6 | 1, 0, 2, 3, 0, 4, 5, 4 |
| 4 | 0 | 6 | write 0 at index 6; zero: step back to 5 and write the duplicate zero at index 5 | 4 | 1, 0, 2, 3, 0, 0, 0, 4 |
| 3 | 3 | 4 | write 3 at index 4 | 3 | 1, 0, 2, 3, 3, 0, 0, 4 |
| 2 | 2 | 3 | write 2 at index 3 | 2 | 1, 0, 2, 2, 3, 0, 0, 4 |
| 1 | 0 | 2 | write 0 at index 2; zero: step back to 1 and write the duplicate zero at index 1 | 0 | 1, 0, 0, 2, 3, 0, 0, 4 |
| 0 | 1 | 0 | write 1 at index 0 | -1 | 1, 0, 0, 2, 3, 0, 0, 4 |

The final array is `[1, 0, 0, 2, 3, 0, 0, 4]`.

**Time complexity of the improved approach:** O(n). One pass to count the zeros and one pass to write.

**Space complexity of the improved approach:** O(1) auxiliary.

**Trade-offs:** The shifting version is the direct translation of the problem and is fine for a few hundred numbers, but each zero can move up to n numbers. The backward version moves each number at most once. A forward pass would overwrite numbers before they are read, which is why the direction matters. The guard `writeIndex < length` is what discards the numbers that would fall past the end. The quick alternative of building a second array and copying back is also O(n) time but uses O(n) extra memory.

### Solution 49: Longest Palindromic Substring

The check-every-substring idea comes first.

```js
const assert = require('node:assert/strict');

function isPalindromeBetween(text, left, right) {
  while (left < right) {
    if (text[left] !== text[right]) {
      return false;
    }
    left += 1;
    right -= 1;
  }
  return true;
}

function longestPalindromicSubstring(text) {
  let bestStart = 0;
  let bestLength = 0;

  for (let start = 0; start < text.length; start += 1) {
    for (let end = start; end < text.length; end += 1) {
      const length = end - start + 1;
      if (length > bestLength && isPalindromeBetween(text, start, end)) {
        bestStart = start;
        bestLength = length;
      }
    }
  }
  return text.slice(bestStart, bestStart + bestLength);
}

assert.equal(longestPalindromicSubstring('babad'), 'bab');
assert.equal(longestPalindromicSubstring('cbbd'), 'bb');
assert.equal(longestPalindromicSubstring('forgeeksskeegfor'), 'geeksskeeg');
assert.equal(longestPalindromicSubstring('abc'), 'a');
assert.equal(longestPalindromicSubstring(''), '');
assert.equal(longestPalindromicSubstring('racecar'), 'racecar'); // additional test: the whole text
console.log('Solution 49: all tests passed (every substring)');
```

**Approach:** Try every start and every end. A substring replaces the best only if it is **strictly longer** and is a palindrome (checked with the usual two pointers). Because starts are tried from left to right, an earlier substring of the same length is never replaced, so the answer starts first.

**Dry run:** `text = 'cbbd'`.

| start | end | substring | longer than best? | palindrome? | best after |
|---|---|---|---|---|---|
| 0 | 0 | c | yes | yes | c |
| 0 | 1 | cb | yes | no | c |
| 0 | 2 | cbb | yes | no | c |
| 0 | 3 | cbbd | yes | no | c |
| 1 | 1 | b | no (length 1 is not longer than 1) | | c |
| 1 | 2 | bb | yes | yes | bb |
| 1 | 3 | bbd | yes | no | bb |
| 2 | 2 | b | no | | bb |
| 2 | 3 | bd | no (length 2 is not longer than 2) | | bb |
| 3 | 3 | d | no | | bb |

**Time complexity:** O(n³): about n² / 2 substrings, each checked in up to O(n).

**Space complexity:** O(1) auxiliary (plus the returned substring).

**Edge cases:** Empty string (returns `''`). One letter. No repeated letters (the first letter is returned). The whole text a palindrome.

**Additional test:** `longestPalindromicSubstring('racecar')` is `'racecar'` (also asserted above).

#### Improved approach: expand around every centre

Every palindrome has a centre. For an odd length it is one letter, for an even length it is the gap between two letters. Start two pointers on the centre and move them apart while the letters match. There are `2n - 1` centres and each expansion costs at most O(n).

```js
const assert = require('node:assert/strict');

// Expands outward from the centre and returns the length of the palindrome found.
function expandAround(text, leftStart, rightStart) {
  let left = leftStart;
  let right = rightStart;
  while (left >= 0 && right < text.length && text[left] === text[right]) {
    left -= 1;
    right += 1;
  }
  return right - left - 1; // the pointers stopped one step beyond the palindrome on each side
}

function longestPalindromicSubstring(text) {
  let bestStart = 0;
  let bestLength = 0;

  for (let centre = 0; centre < text.length; centre += 1) {
    const oddLength = expandAround(text, centre, centre);
    const evenLength = expandAround(text, centre, centre + 1);
    const length = Math.max(oddLength, evenLength);
    if (length > bestLength) {
      bestLength = length;
      bestStart = centre - Math.floor((length - 1) / 2);
    }
  }
  return text.slice(bestStart, bestStart + bestLength);
}

assert.equal(longestPalindromicSubstring('babad'), 'bab');
assert.equal(longestPalindromicSubstring('cbbd'), 'bb');
assert.equal(longestPalindromicSubstring('forgeeksskeegfor'), 'geeksskeeg');
assert.equal(longestPalindromicSubstring('abc'), 'a');
assert.equal(longestPalindromicSubstring(''), '');
assert.equal(longestPalindromicSubstring('racecar'), 'racecar');
assert.equal(longestPalindromicSubstring('aaaa'), 'aaaa');
assert.equal(longestPalindromicSubstring('abacdfgdcaba'), 'aba');
console.log('Solution 49: all tests passed (expand around centres)');
```

**Dry run of the improved approach:** `text = 'babad'` (indexes 0 to 4).

| centre | odd expansion | even expansion | length | best after |
|---|---|---|---|---|
| 0 | `b` only (next pair `-1, 1` is outside) = length 1 | `b` and `a` differ = length 0 | 1 | `b` (start 0, length 1) |
| 1 | `a`, then `b...b` match (indexes 0 and 2), then the pointers leave the string = length 3 | `a` and `b` differ = 0 | 3 | `bab` (start 0, length 3) |
| 2 | `b`, then `a...a` match (indexes 1 and 3), then `b` and `d` differ = length 3 | `b` and `a` differ = 0 | 3 | not longer than 3, so `bab` stays |
| 3 | `a`, then `b` and `d` differ = length 1 | `a` and `d` differ = 0 | 1 | `bab` |
| 4 | `d` only = length 1 | the right pointer is outside = 0 | 1 | `bab` |

The start of a palindrome of length `length` found at `centre` is `centre - Math.floor((length - 1) / 2)`. For centre 1 and length 3 that is `1 - 1 = 0`.

**Time complexity of the improved approach:** O(n²). There are 2n - 1 centres, and each expansion takes at most O(n) steps.

**Space complexity of the improved approach:** O(1) auxiliary (plus the returned substring).

**Trade-offs:** The substring-by-substring version is a direct translation of the definition and is fine for text of a few dozen letters; at 1,000 letters it performs on the order of 100 million letter comparisons. Expanding around centres is quadratic, so at most about a million steps, and it is the usual interview answer. (Faster linear-time algorithms exist, such as Manacher's algorithm, but they are beyond this topic.) The two pointers here move **apart**, the opposite of the converging walk used for checking one palindrome.

### Solution 50: Four Sum

The four-loops idea comes first.

```js
const assert = require('node:assert/strict');

function fourSumTarget(numbers, target) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  const quadruplets = [];
  const reported = new Set();

  for (let first = 0; first < sorted.length; first += 1) {
    for (let second = first + 1; second < sorted.length; second += 1) {
      for (let third = second + 1; third < sorted.length; third += 1) {
        for (let fourth = third + 1; fourth < sorted.length; fourth += 1) {
          const sum = sorted[first] + sorted[second] + sorted[third] + sorted[fourth];
          if (sum === target) {
            const quadruplet = [sorted[first], sorted[second], sorted[third], sorted[fourth]];
            const key = quadruplet.join(',');
            if (!reported.has(key)) {
              reported.add(key);
              quadruplets.push(quadruplet);
            }
          }
        }
      }
    }
  }
  return quadruplets;
}

assert.deepEqual(fourSumTarget([1, 0, -1, 0, -2, 2], 0), [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]);
assert.deepEqual(fourSumTarget([2, 2, 2, 2, 2], 8), [[2, 2, 2, 2]]);
assert.deepEqual(fourSumTarget([1, 2, 3], 6), []);
assert.deepEqual(fourSumTarget([0, 0, 0, 0], 0), [[0, 0, 0, 0]]);
assert.deepEqual(fourSumTarget([], 0), []);
const original = [4, 1, 2, 3];
assert.deepEqual(fourSumTarget(original, 10), [[1, 2, 3, 4]]); // additional test
assert.deepEqual(original, [4, 1, 2, 3]); // the input is not changed
console.log('Solution 50: all tests passed (four loops)');
```

**Approach:** Sort a copy so each quadruplet is written smallest to largest. Try every combination of four positions in increasing order. A quadruplet with the right sum is stored if its text key has not been seen yet. The loops visit combinations in ascending order, so the stored quadruplets come out in ascending order.

**Dry run:** `[1, 0, -1, 0, -2, 2]`, sorted `[-2, -1, 0, 0, 1, 2]`, `target = 0` (the hits only).

| positions | values | sum | action |
|---|---|---|---|
| (0, 1, 4, 5) | -2, -1, 1, 2 | 0 | new key, store |
| (0, 2, 3, 5) | -2, 0, 0, 2 | 0 | new key, store |
| (1, 2, 3, 4) | -1, 0, 0, 1 | 0 | new key, store |

**Time complexity:** O(n⁴).

**Space complexity:** O(n + q) auxiliary: the sorted copy, plus the set and the result for q distinct quadruplets.

**Edge cases:** Fewer than 4 numbers (no loops complete). All numbers equal. No quadruplet.

**Additional test:** `fourSumTarget([4, 1, 2, 3], 10)` is `[[1, 2, 3, 4]]` and the input stays unchanged (also asserted above).

#### Improved approach: two anchors and a converging pair

Sort a copy. Two nested loops fix the first two numbers (the **anchors**). For each pair of anchors, the other two numbers lie to their right, and the sorted pair search finds them in one pass. Duplicates are skipped at every level: a repeated first anchor, a repeated second anchor, and repeated values after a hit.

```js
const assert = require('node:assert/strict');

function fourSumTarget(numbers, target) {
  const sorted = numbers.slice().sort((a, b) => a - b);
  const length = sorted.length;
  const quadruplets = [];

  for (let first = 0; first < length - 3; first += 1) {
    if (first > 0 && sorted[first] === sorted[first - 1]) {
      continue; // same first value as before: its quadruplets were already found
    }
    for (let second = first + 1; second < length - 2; second += 1) {
      if (second > first + 1 && sorted[second] === sorted[second - 1]) {
        continue; // same second value as before for this first anchor
      }

      let left = second + 1;
      let right = length - 1;
      while (left < right) {
        const sum = sorted[first] + sorted[second] + sorted[left] + sorted[right];
        if (sum === target) {
          quadruplets.push([sorted[first], sorted[second], sorted[left], sorted[right]]);
          const leftValue = sorted[left];
          const rightValue = sorted[right];
          while (left < right && sorted[left] === leftValue) {
            left += 1;
          }
          while (left < right && sorted[right] === rightValue) {
            right -= 1;
          }
        } else if (sum < target) {
          left += 1;
        } else {
          right -= 1;
        }
      }
    }
  }
  return quadruplets;
}

assert.deepEqual(fourSumTarget([1, 0, -1, 0, -2, 2], 0), [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]);
assert.deepEqual(fourSumTarget([2, 2, 2, 2, 2], 8), [[2, 2, 2, 2]]);
assert.deepEqual(fourSumTarget([1, 2, 3], 6), []);
assert.deepEqual(fourSumTarget([0, 0, 0, 0], 0), [[0, 0, 0, 0]]);
assert.deepEqual(fourSumTarget([], 0), []);
const original = [4, 1, 2, 3];
assert.deepEqual(fourSumTarget(original, 10), [[1, 2, 3, 4]]);
assert.deepEqual(original, [4, 1, 2, 3]);
assert.deepEqual(fourSumTarget([-3, -1, 0, 2, 4, 5], 2), [[-3, -1, 2, 4]]);
console.log('Solution 50: all tests passed (two anchors and two pointers)');
```

**Dry run of the improved approach:** `[1, 0, -1, 0, -2, 2]`, sorted `[-2, -1, 0, 0, 1, 2]` (indexes 0 to 5), `target = 0`. The first anchor runs over indexes 0 to 2 and the second anchor over `first + 1` to 3.

| first (value) | second (value) | left, right searches | result |
|---|---|---|---|
| 0 (-2) | 1 (-1) | left 2, right 5: sum -1, too small, left 3: sum -1, too small, left 4: sum 0 | hit: store `[-2, -1, 1, 2]`; the pointers meet |
| 0 (-2) | 2 (0) | left 3, right 5: -2 + 0 + 0 + 2 = 0 | hit: store `[-2, 0, 0, 2]`; the pointers meet |
| 0 (-2) | 3 (0) | | same value as the previous second anchor, skip |
| 1 (-1) | 2 (0) | left 3, right 5: sum 1, too big, right 4: -1 + 0 + 0 + 1 = 0 | hit: store `[-1, 0, 0, 1]`; the pointers meet |
| 1 (-1) | 3 (0) | | same value as the previous second anchor, skip |
| 2 (0) | 3 (0) | left 4, right 5: 0 + 0 + 1 + 2 = 3, too big, right 4 | no hit, the pointers meet |

The result is `[[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]`.

**Time complexity of the improved approach:** O(n³). The sort is O(n log n), two nested anchor loops give n² pairs, and each pair runs an O(n) pointer walk.

**Space complexity of the improved approach:** O(n) auxiliary for the sorted copy (plus the output).

**Trade-offs:** The four-loop version is simple and checks itself against nothing but the definition, but 200 numbers already mean about 64 million quadruples. The anchor version checks at most a few million pair steps. The method generalises: k-sum is solved by fixing k - 2 anchors with nested loops and finishing with the converging pair, which gives O(n^(k-1)) time. It relies on sorting, which also makes duplicate skipping at every level a short loop. The checks `first < length - 3` and `second < length - 2` stop the anchors early enough that `left` and `right` always have room.
