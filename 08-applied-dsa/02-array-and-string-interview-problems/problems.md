# Mixed Array and String Interview Problems: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 8** · **Level 3**
> **Prerequisites:** [Debugging and Reading Unfamiliar Code](../01-debugging-and-code-reading/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these problems you will be able to:

- Follow the six-step method (clarify, examples, brute force, optimise, test, explain) on a problem that does not name its pattern.
- Choose between hash maps, sorting, two pointers, stacks, binary search, greedy rules and sweeps from the wording of a problem.
- Write a correct brute force, say what it wastes, and replace it with a faster version.
- State time, auxiliary space and total space with `n` defined.
- Handle edge cases: empty input, one item, ties, repeated values, and "exactly half".
- Test a clever solution against a slow trusted one.

## The concept in brief

Interview problems arrive without a label. The wording gives clues: "more than half" suggests counting, "nested" suggests a stack, "sorted" suggests two pointers or binary search. A clue is a lead, not a proof, so check it with an example. Then write the simple correct idea (brute force), find what it repeats, and fix that: a map to remember, a prefix or window to avoid recomputing, a sort to put neighbours together, an early stop to skip hopeless candidates. Finally test and explain.

## Syntax and important rules

- Copy with `slice()` before `sort()` when the input must not change; pass `(a, b) => a - b` for numbers.
- Strings cannot be edited in place; collect pieces in an array and `join('')`.
- Check `stack.length > 0` before reading `stack[stack.length - 1]`.
- Use `has` (not `||`) when `0` is a legitimate stored value.
- After a palindrome expansion the pointers are one step too far: length is `right - left - 1`.
- Unless a problem says otherwise, inputs are valid and you may not change them: return new values.
- Complexity: `n` is the input length unless stated; auxiliary space excludes input and output.

## Worked examples

### Worked Example 1: First Repeated Letter

**Clarify.** Given a text, return the first letter whose second appearance comes earliest, or `null` if no letter repeats. Letters are compared exactly (case matters).

**Examples.** `'crabcake'` gives `'c'` (the second `c` at index 4 arrives before any other repeat). `'stove'` gives `null`. `'abba'` gives `'b'` (the repeated `b` at index 2 arrives before the second `a`).

**Brute force.** For each position, scan the earlier positions for the same letter: O(n²) time, O(1) space. It wastes time re-searching what we already walked past.

**Optimise.** Remember the letters seen so far in a `Set`; a lookup costs O(1). Pseudocode:

```text
seen = empty set
for each letter in order:
    if seen has letter: return letter
    add letter to seen
return null
```

```js
function firstRepeatedLetter(text) {
  const seen = new Set();
  for (const letter of text) {
    if (seen.has(letter)) {
      return letter;
    }
    seen.add(letter);
  }
  return null;
}

console.log(firstRepeatedLetter('crabcake'));
console.log(firstRepeatedLetter('stove'));
console.log(firstRepeatedLetter('abba'));
```

```output
c
null
b
```

**Explain.** Pattern: hash set ("have I seen it?"). Time O(n), auxiliary space O(k) for `k` different letters (at most the alphabet size).

### Worked Example 2: Brackets to Add

**Clarify.** A text contains only `(` and `)`. Return the fewest brackets to insert so that the text becomes balanced.

**Examples.** `'())('` needs 2 (one `(` for the extra `)`, one `)` for the last `(`). `'((('` needs 3. `''` needs 0.

**Brute force.** Try inserting brackets in every position, smallest count first: exponential. Too slow, but it shows the target.

**Optimise.** A stack of brackets is not needed, because only one kind exists: a counter of open brackets is a stack reduced to its size. A `)` with `open > 0` cancels one opener. A `)` with no opener can never be matched, so it needs an inserted `(`. At the end the leftover openers each need an inserted `)`.

```text
open = 0, unmatchedClosers = 0
for each mark: "(" -> open + 1; ")" -> open > 0 ? open - 1 : unmatchedClosers + 1
return open + unmatchedClosers
```

```js
function bracketsToAdd(text) {
  let open = 0;
  let unmatchedClosers = 0;
  for (const mark of text) {
    if (mark === '(') {
      open += 1;
    } else if (open > 0) {
      open -= 1;
    } else {
      unmatchedClosers += 1;
    }
  }
  return open + unmatchedClosers;
}

console.log(bracketsToAdd('())('));
console.log(bracketsToAdd('((('));
console.log(bracketsToAdd(''));
```

```output
2
3
0
```

**Explain.** Pattern: stack, shrunk to a counter because one bracket kind needs only a size. Time O(n), auxiliary space O(1).

## How to use this file

1. Read a problem and write the clarifying questions it leaves open as comments.
2. Do the examples by hand, then write the brute force, even if you do not code it.
3. Use the hints in order and only after a real attempt. Hint 3 gives the idea, never the code.
4. Compare with the solution: its pattern, its brute force and its improvement.
5. Tick the practice status boxes honestly. Come back in a week to the ones you needed hints for.

Problems 01-20 are Beginner, 21-30 Basic, 31-40 Intermediate, 41-50 Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Longest Shared Ending | Beginner | scanning columns from the right |
| 2 | Shift the Queue Forward | Beginner | rotation with modulo |
| 3 | Most Common Letter, Earliest Wins | Beginner | frequency map with a tie rule |
| 4 | Brackets in Balance | Beginner | stack matching |
| 5 | Middle of Two Sorted Rows | Beginner | merging only as far as the middle |
| 6 | Mirror Width at a Centre | Beginner | expanding around a centre |
| 7 | Shared Items With Repeats | Beginner | multiset intersection with counts |
| 8 | First Letter Seen Once | Beginner | counts then ordered scan |
| 9 | The Gap in the Numbers | Beginner | sum formula instead of search |
| 10 | Add One to a Digit Row | Beginner | carry from the right |
| 11 | Squeeze Only If Shorter | Beginner | run-length compression with a guard |
| 12 | Flip the Word Order | Beginner | splitting and rebuilding text |
| 13 | Fix the Anagram Counter | Beginner | debugging a missing length check |
| 14 | Second Place Without Sorting | Beginner | one pass tracking two values |
| 15 | Best Single Trade | Beginner | one pass with the minimum so far |
| 16 | Same Ring, Different Start | Beginner | rotation test by doubling |
| 17 | Fix the Number Sort | Beginner | sort comparator bug |
| 18 | Trace the Voting Candidate | Beginner | predicting the voting method |
| 19 | Pick the Tool From the Clue | Beginner | recognising patterns from wording |
| 20 | Palindrome Ignoring Punctuation | Beginner | two pointers that skip characters |
| 21 | Largest Anagram Family | Basic | grouping by a canonical key |
| 22 | Longest Palindrome You Can Rearrange | Basic | counting pairs |
| 23 | Count Mirror Substrings | Basic | expand around every centre |
| 24 | Where the Rotation Starts | Basic | binary search on a rotated row |
| 25 | First Unmatched Bracket | Basic | stack storing indexes |
| 26 | Appointments That Clash With Another | Basic | sorting then sweeping intervals |
| 27 | Cancel Equal Neighbours | Basic | stack as a cleaner |
| 28 | Absent From the Range | Basic | set difference over a range |
| 29 | Top Words With Ties | Basic | map plus comparator sort |
| 30 | Two Receipts One Total | Basic | brute force against a map |
| 31 | Everything Else Multiplied | Intermediate | prefix and suffix products |
| 32 | Arrange for the Largest Number | Intermediate | comparator on concatenations |
| 33 | Best Total of a Stretch | Intermediate | running best ending here |
| 34 | Which Version Is Newer | Intermediate | parsing and comparing fields |
| 35 | Can the Letters Build the Note | Intermediate | counting available letters |
| 36 | Sort Letters by Frequency | Intermediate | count then sort by rule |
| 37 | Evaluate a Postfix Expression | Intermediate | stack of operands |
| 38 | Search a Rotated Row | Intermediate | binary search with a sorted half |
| 39 | Roman Numerals to Number | Intermediate | lookup table with a look-ahead rule |
| 40 | Binary Sum of Two Long Texts | Intermediate | carry on strings |
| 41 | Next Bigger Arrangement | Medium | find the pivot, swap, reverse the tail |
| 42 | Names Above a Third | Medium | voting with two candidates |
| 43 | Candy for Rated Children | Medium | greedy with two passes |
| 44 | Remove Extra Brackets | Medium | stack of indexes to delete |
| 45 | Decode the Repeats | Medium | nested stack of counts and text |
| 46 | Longest Valid Bracket Stretch | Medium | stack with a base index |
| 47 | Does the Short Form Fit | Medium | two pointers over text and digits |
| 48 | Wrap Text at a Width | Medium | greedy line filling |
| 49 | Zigzag Rows Text | Medium | simulating row bounces |
| 50 | Find the First Disagreement | Medium | testing a fast solution against brute force |

## Problems

### Problem 01: Longest Shared Ending

- **Difficulty:** Beginner
- **Concepts:** scanning columns, early return, `slice`
- **Problem description:** File names often share a common ending (an extension such as `ing`). Write `sharedEnding(words)` that returns the longest string that every word **ends** with. Compare the last letters first, then the second to last, and stop at the first disagreement.
- **Input:** `words`, an array of lowercase words.
- **Output:** The longest common ending, or `''` if there is none or the list is empty.
- **Constraints:** `0 <= words.length <= 200`; each word has `0` to `100` letters.
- **Example:**

  ```text
  Input:  sharedEnding(['running', 'jumping', 'sing'])
  Output: 'ing'
  Input:  sharedEnding(['cat', 'dog'])
  Output: ''
  ```

- **Explanation:** All three words end in `g`, then `n`, then `i`. The fourth letter from the end differs (`n`, `p`, and `sing` has run out), so we stop with `'ing'`.
- **Hints:**
  - **Hint 1:** Walk backwards from the last letter of the first word.
  - **Hint 2:** A word that is too short also counts as a disagreement.
  - **Hint 3:** `length = 0`; loop while `length < first.length`: take `letter = first[first.length - 1 - length]`; if any word has run out or has a different letter at that offset from its end, return the last `length` letters of `first`; otherwise `length + 1`. If the loop ends, return `first`.
- **Starter code:**

  ```js
  function sharedEnding(words) {
    // TODO: compare words column by column from the end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Shift the Queue Forward

- **Difficulty:** Beginner
- **Concepts:** rotation, modulo, `slice`, `concat`
- **Problem description:** In a queue, the first `k` people step out and go to the back, keeping their order. Write `shiftQueue(items, k)` that returns a **new** array in that order. `k` may be larger than the queue.
- **Input:** `items`, an array; `k`, a whole number.
- **Output:** A new array. The input must not change.
- **Constraints:** `0 <= items.length <= 1000`; `0 <= k <= 1,000,000`.
- **Example:**

  ```text
  Input:  shiftQueue([1, 2, 3, 4, 5], 2)
  Output: [3, 4, 5, 1, 2]
  Input:  shiftQueue([1, 2, 3], 7)
  Output: [2, 3, 1]
  ```

- **Explanation:** Two steps out of five: `1, 2` move to the back. For the second case `7 % 3` is `1`, so only one person moves.
- **Hints:**
  - **Hint 1:** Moving `n` people in a queue of `n` changes nothing. What does that say about big `k`?
  - **Hint 2:** Reduce `k` with `%` by the length, but guard the empty array.
  - **Hint 3:** `if length is 0 return []`; `s = k % length`; result is the items from index `s` to the end followed by the items from `0` up to `s`.
- **Starter code:**

  ```js
  function shiftQueue(items, k) {
    // TODO: return a new array with the first k items moved to the back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Most Common Letter, Earliest Wins

- **Difficulty:** Beginner
- **Concepts:** frequency `Map`, ties, insertion order
- **Problem description:** Write `commonestLetter(text)` that returns the letter that appears most often. If two letters tie, return the one that appeared **first** in the text.
- **Input:** `text`, a string of lowercase letters.
- **Output:** One letter, or `''` for an empty text.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  commonestLetter('banana')
  Output: 'a'
  Input:  commonestLetter('abab')
  Output: 'a'
  Input:  commonestLetter('')
  Output: ''
  ```

- **Explanation:** In `banana`, `a` appears 3 times. In `abab` both letters appear twice, and `a` came first.
- **Hints:**
  - **Hint 1:** The brute force counts each letter by scanning the whole text again. What could remember the counts?
  - **Hint 2:** A `Map` iterates its keys in the order they were first added.
  - **Hint 3:** Count with a `Map`. Then walk the map entries in order, keeping the letter whose count is **strictly greater** than the best so far (strict keeps the earliest on ties).
- **Starter code:**

  ```js
  function commonestLetter(text) {
    // TODO: count letters, then pick the highest count, earliest on ties
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Brackets in Balance

- **Difficulty:** Beginner
- **Concepts:** stack, matching pairs, empty-stack guard
- **Problem description:** A text may contain `()`, `[]` and `{}` and other characters, which are ignored. Write `bracketsBalanced(text)` that tells whether every opener is closed by the right closer, in the right order.
- **Input:** `text`, a string.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  bracketsBalanced('a(b[c]{d})')
  Output: true
  Input:  bracketsBalanced('([)]')
  Output: false
  Input:  bracketsBalanced(')')
  Output: false
  ```

- **Explanation:** In `([)]` the `)` arrives while the most recent unclosed opener is `[`, so the nesting is broken.
- **Hints:**
  - **Hint 1:** Which opener must be closed first: the oldest or the newest?
  - **Hint 2:** Push openers; on a closer, compare it with the top. What if the stack is empty?
  - **Hint 3:** For an opener push it. For a closer: if the stack is empty or the popped opener is not the partner, return `false`. At the end return whether the stack is empty.
- **Starter code:**

  ```js
  function bracketsBalanced(text) {
    // TODO: use an array as a stack of unclosed openers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Middle of Two Sorted Rows

- **Difficulty:** Beginner
- **Concepts:** merging with two readers, stopping early, median
- **Problem description:** Two arrays are each sorted ascending. Write `middleOfTwoSorted(a, b)` that returns the median of all their numbers together (the middle one, or the average of the two middle ones) **without building the merged array**. Walk both rows like a merge and stop at the middle.
- **Input:** `a`, `b`: sorted arrays of numbers.
- **Output:** The median as a number.
- **Constraints:** `a.length + b.length >= 1`.
- **Example:**

  ```text
  Input:  middleOfTwoSorted([1, 3], [2])
  Output: 2
  Input:  middleOfTwoSorted([1, 2], [3, 4])
  Output: 2.5
  ```

- **Explanation:** Merged, the first case is `1, 2, 3` with middle `2`; the second is `1, 2, 3, 4`, and `(2 + 3) / 2 = 2.5`.
- **Hints:**
  - **Hint 1:** How many numbers must a merge produce before it has seen the middle?
  - **Hint 2:** Keep the last two values taken, `previous` and `current`.
  - **Hint 3:** Repeat `floor(total / 2) + 1` times: `previous = current`; take the smaller front number (from `b` if `a` has run out) into `current`. Odd total: return `current`; even: `(previous + current) / 2`.
- **Starter code:**

  ```js
  function middleOfTwoSorted(a, b) {
    // TODO: merge only as far as the middle
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Mirror Width at a Centre

- **Difficulty:** Beginner
- **Concepts:** expanding around a centre, bounds first, length formula
- **Problem description:** Write `mirrorWidth(text, left, right)` that starts with the pair of positions `left` and `right` and grows outwards while the characters match. Return the length of the palindrome found. Start with `left === right` for an odd centre or `right === left + 1` for an even centre.
- **Input:** `text`, a non-empty string; `left` and `right` as described (`right` may equal `text.length`).
- **Output:** The palindrome length (`0` when an even centre does not match).
- **Constraints:** `1 <= text.length <= 1000`; `0 <= left < text.length`.
- **Example:**

  ```text
  Input:  mirrorWidth('racecar', 3, 3)
  Output: 7
  Input:  mirrorWidth('abba', 1, 2)
  Output: 4
  Input:  mirrorWidth('abc', 0, 1)
  Output: 0
  ```

- **Explanation:** In `racecar` the centre `e` grows to `c`/`c`, `a`/`a`, `r`/`r`. In `abc`, `a` and `b` differ at once.
- **Hints:**
  - **Hint 1:** Check that both positions are inside the text before comparing letters.
  - **Hint 2:** After the loop, both pointers are one step too far.
  - **Hint 3:** While `left >= 0` and `right < length` and letters match: `left - 1`, `right + 1`. Return `right - left - 1`.
- **Starter code:**

  ```js
  function mirrorWidth(text, left, right) {
    // TODO: expand while the two ends match
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Shared Items With Repeats

- **Difficulty:** Beginner
- **Concepts:** counting with a `Map`, multiset intersection
- **Problem description:** Two shoppers list the items they have. Write `sharedWithRepeats(a, b)` that returns the items they both have, counting repeats: if `a` has three apples and `b` has two, the result holds two apples. List items in the order they appear in `a`.
- **Input:** `a`, `b`: arrays of numbers or strings.
- **Output:** A new array.
- **Constraints:** each array has at most `10000` items.
- **Example:**

  ```text
  Input:  sharedWithRepeats([1, 2, 2, 1], [2, 2])
  Output: [2, 2]
  Input:  sharedWithRepeats([4, 9, 5], [9, 4, 9, 8, 4])
  Output: [4, 9]
  ```

- **Explanation:** In the second case `b` has two nines but `a` only one, so one `9` is shared. `5` is not in `b`.
- **Hints:**
  - **Hint 1:** The brute force searches `b` for every item of `a` and crosses off the match. Can a count replace the search?
  - **Hint 2:** Count the items of `b` in a `Map`.
  - **Hint 3:** For each item of `a`: if its count in the map is above 0, push it and subtract 1 from that count.
- **Starter code:**

  ```js
  function sharedWithRepeats(a, b) {
    // TODO: count b, then spend the counts while walking a
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: First Letter Seen Once

- **Difficulty:** Beginner
- **Concepts:** two passes, counts then order
- **Problem description:** Write `firstSingleLetter(text)` that returns the first letter (reading left to right) that appears exactly once in the whole text, or `''` if every letter repeats.
- **Input:** `text`, a lowercase string.
- **Output:** One letter or `''`.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  firstSingleLetter('swiss')
  Output: 'w'
  Input:  firstSingleLetter('aabb')
  Output: ''
  ```

- **Explanation:** `s` appears three times, `w` once. `aabb` has no letter that appears once.
- **Hints:**
  - **Hint 1:** You cannot know a letter is unique until you have seen the whole text.
  - **Hint 2:** Count in one pass, decide in a second pass.
  - **Hint 3:** Pass 1: `counts.set(letter, (counts.get(letter) || 0) + 1)`. Pass 2: return the first letter whose count is `1`. Otherwise return `''`.
- **Starter code:**

  ```js
  function firstSingleLetter(text) {
    // TODO: count first, then scan in text order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: The Gap in the Numbers

- **Difficulty:** Beginner
- **Concepts:** formula instead of searching, brute-force comparison
- **Problem description:** An array holds the numbers `0, 1, ..., n` in any order, with exactly one number missing (`n` is the array length). Write `missingFromRun(numbers)` that returns the missing number. Aim for one pass and no extra memory.
- **Input:** `numbers`, distinct whole numbers.
- **Output:** The missing number.
- **Constraints:** `0 <= numbers.length <= 10000`; exactly one of `0..n` is missing.
- **Example:**

  ```text
  Input:  missingFromRun([3, 0, 1])
  Output: 2
  Input:  missingFromRun([1])
  Output: 0
  ```

- **Explanation:** For `[3, 0, 1]`, `n = 3` so we expect `0, 1, 2, 3`; `2` is absent.
- **Hints:**
  - **Hint 1:** The brute force asks, for each candidate, "is it in the array?". What does a complete run add up to?
  - **Hint 2:** `0 + 1 + ... + n = n * (n + 1) / 2`.
  - **Hint 3:** `expected = n * (n + 1) / 2`; subtract every array number; what is left is the missing one.
- **Starter code:**

  ```js
  function missingFromRun(numbers) {
    // TODO: expected total minus the actual total
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Add One to a Digit Row

- **Difficulty:** Beginner
- **Concepts:** carry, scanning from the right, new array
- **Problem description:** A big number is stored as an array of digits, most significant digit first. Write `bumpDigits(digits)` that returns a new array holding the number plus one.
- **Input:** `digits`, an array of `0` to `9` with no leading zero (except the single digit `[0]`).
- **Output:** A new digit array.
- **Constraints:** `1 <= digits.length <= 1000`.
- **Example:**

  ```text
  Input:  bumpDigits([1, 2, 9])
  Output: [1, 3, 0]
  Input:  bumpDigits([9, 9])
  Output: [1, 0, 0]
  ```

- **Explanation:** `129 + 1 = 130`; `99 + 1 = 100` needs an extra leading digit.
- **Hints:**
  - **Hint 1:** Work like school addition: start at the last digit.
  - **Hint 2:** A `9` becomes `0` and passes a carry. Anything else absorbs the carry and ends the work.
  - **Hint 3:** Copy the digits. From the end: if the digit is below 9, add 1 and return the copy; else set it to 0. If the loop finishes, every digit was 9: return `1` followed by the zeros.
- **Starter code:**

  ```js
  function bumpDigits(digits) {
    // TODO: add one with a carry, return a new array
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Squeeze Only If Shorter

- **Difficulty:** Beginner
- **Concepts:** run-length compression, building with an array, a guard on the result
- **Problem description:** Write `squeezeIfShorter(text)` that replaces each run of the same letter by the letter and the run length (`aabccc` becomes `a2b1c3`). Return the squeezed text **only if it is strictly shorter** than the original; otherwise return the original.
- **Input:** `text`, a string of letters.
- **Output:** A string.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  squeezeIfShorter('aabcccccaaa')
  Output: 'a2b1c5a3'
  Input:  squeezeIfShorter('abc')
  Output: 'abc'
  ```

- **Explanation:** The first text has runs `aa`, `b`, `ccccc`, `aaa`; 8 characters beat 11. For `abc` the squeezed text `a1b1c1` is longer, so the original is returned.
- **Hints:**
  - **Hint 1:** Track the current run letter and how long the run is.
  - **Hint 2:** When the letter changes, finish the old run and start a new one. Do not forget the last run.
  - **Hint 3:** Loop; same letter: `runLength + 1`; different letter: push `runLetter + runLength`, restart at 1. After the loop push the last run, `join('')`, compare lengths.
- **Starter code:**

  ```js
  function squeezeIfShorter(text) {
    // TODO: build the run-length text and keep it only if it is shorter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Flip the Word Order

- **Difficulty:** Beginner
- **Concepts:** `split`, skipping empty pieces, `join`
- **Problem description:** Write `flipWordOrder(sentence)` that returns the words in reverse order, separated by **one** space, with no space at the start or end. The input may contain extra spaces.
- **Input:** `sentence`, a string of words and spaces.
- **Output:** A string.
- **Constraints:** `0 <= sentence.length <= 10000`.
- **Example:**

  ```text
  Input:  flipWordOrder('the sky  is blue ')
  Output: 'blue is sky the'
  Input:  flipWordOrder('   ')
  Output: ''
  ```

- **Explanation:** Splitting on single spaces gives empty pieces where spaces repeat; those are dropped, and the real words are read from the last to the first.
- **Hints:**
  - **Hint 1:** What does `'a  b'.split(' ')` return?
  - **Hint 2:** Walk the pieces from the end and keep only non-empty ones.
  - **Hint 3:** `pieces = sentence.split(' ')`; for `index` from the last down to 0: if `pieces[index] !== ''` push it to `kept`. Return `kept.join(' ')`.
- **Starter code:**

  ```js
  function flipWordOrder(sentence) {
    // TODO: collect the non-empty words from last to first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Fix the Anagram Counter

- **Difficulty:** Beginner
- **Concepts:** debugging, counting up and down, a missing length check
- **Problem description:** `sameLetterCounts(a, b)` should return `true` when `b` uses exactly the same letters as `a`, in any order. The starter code passes some tests but is wrong. Find the failing input and fix it.
- **Input:** `a`, `b`: lowercase strings.
- **Output:** `true` or `false`.
- **Constraints:** each string has at most `100000` letters.
- **Example:**

  ```text
  Input:  sameLetterCounts('listen', 'silent')
  Output: true
  Input:  sameLetterCounts('abcd', 'abc')
  Output: false
  Input:  sameLetterCounts('aab', 'abb')
  Output: false
  ```

- **Explanation:** The code counts the letters of `a` up, then removes the letters of `b`. It returns `false` if a count would go below zero. Which input defeats that rule?
- **Hints:**
  - **Hint 1:** Try `('abcd', 'abc')`. What does the starter code return?
  - **Hint 2:** Leftover letters in `a` are never noticed. When can that happen?
  - **Hint 3:** Strings of different length can never be anagrams, so return `false` first. Then every removal succeeding means every count ends at zero.
- **Starter code:**

  ```js
  function sameLetterCounts(a, b) {
    const counts = new Map();
    for (const letter of a) {
      counts.set(letter, (counts.get(letter) || 0) + 1);
    }
    for (const letter of b) {
      if ((counts.get(letter) || 0) === 0) {
        return false;
      }
      counts.set(letter, counts.get(letter) - 1);
    }
    return true; // TODO: this line is reached for some wrong inputs; find the bug and fix it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Second Place Without Sorting

- **Difficulty:** Beginner
- **Concepts:** one pass, two tracked values, distinct values
- **Problem description:** Write `runnerUpScore(scores)` that returns the second-largest **distinct** score without sorting. If there are fewer than two distinct scores, return `null`.
- **Input:** `scores`, an array of numbers (may be negative or repeated).
- **Output:** A number or `null`.
- **Constraints:** `0 <= scores.length <= 100000`.
- **Example:**

  ```text
  Input:  runnerUpScore([5, 9, 9, 7])
  Output: 7
  Input:  runnerUpScore([4, 4])
  Output: null
  ```

- **Explanation:** The largest distinct score is `9`, the next is `7`. In `[4, 4]` there is only one distinct value.
- **Hints:**
  - **Hint 1:** Keep `first` and `second`, both starting at `-Infinity`.
  - **Hint 2:** A score equal to `first` must change nothing.
  - **Hint 3:** If `score > first`: `second = first`, `first = score`. Else if `score < first` and `score > second`: `second = score`. At the end, `second` still `-Infinity` means `null`.
- **Starter code:**

  ```js
  function runnerUpScore(scores) {
    // TODO: track the best and second best distinct scores in one pass
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Best Single Trade

- **Difficulty:** Beginner
- **Concepts:** one pass, minimum so far, greedy choice
- **Problem description:** `prices[i]` is a share price on day `i`. You may buy on one day and sell on a **later** day, once. Write `bestSingleTrade(prices)` that returns the largest profit, or `0` if every trade would lose money.
- **Input:** `prices`, an array of non-negative numbers.
- **Output:** The best profit (never negative).
- **Constraints:** `0 <= prices.length <= 100000`.
- **Example:**

  ```text
  Input:  bestSingleTrade([7, 1, 5, 3, 6, 4])
  Output: 5
  Input:  bestSingleTrade([7, 6, 4, 3, 1])
  Output: 0
  ```

- **Explanation:** Buy at `1`, sell at `6`: profit 5. In a falling market, doing nothing is best.
- **Hints:**
  - **Hint 1:** The brute force tries every buy day with every later sell day. What does a sell day need to know?
  - **Hint 2:** The best buy for today's sale is the cheapest earlier price.
  - **Hint 3:** `minPrice = Infinity`, `best = 0`. For each price: if it is below `minPrice`, update `minPrice`; otherwise `best = max(best, price - minPrice)`.
- **Starter code:**

  ```js
  function bestSingleTrade(prices) {
    // TODO: keep the cheapest price so far and the best profit so far
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Same Ring, Different Start

- **Difficulty:** Beginner
- **Concepts:** rotation test, doubling a string, comparing with a brute force
- **Problem description:** Write `isRotationOf(a, b)` that returns `true` when `b` can be made by moving some letters from the front of `a` to its back (for example `abcde` becomes `cdeab`).
- **Input:** `a`, `b`: strings.
- **Output:** `true` or `false`.
- **Constraints:** each string has at most `10000` characters.
- **Example:**

  ```text
  Input:  isRotationOf('waterbottle', 'erbottlewat')
  Output: true
  Input:  isRotationOf('abc', 'acb')
  Output: false
  ```

- **Explanation:** `a + a` is `waterbottlewaterbottle`, which contains `erbottlewat` starting at index 3.
- **Hints:**
  - **Hint 1:** The brute force builds every rotation of `a` and compares each with `b`.
  - **Hint 2:** Write `a` twice in a row. Where do all the rotations of `a` hide?
  - **Hint 3:** If the lengths differ return `false`. Otherwise `b` is a rotation exactly when `(a + a).includes(b)`.
- **Starter code:**

  ```js
  function isRotationOf(a, b) {
    // TODO: check lengths, then search for b inside a doubled
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Fix the Number Sort

- **Difficulty:** Beginner
- **Concepts:** `sort` comparator, in-place mutation, copying
- **Problem description:** `sortAscending(numbers)` must return the numbers from smallest to largest **without changing the caller's array**. The starter code has two faults. Find both.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A new sorted array.
- **Constraints:** `0 <= numbers.length <= 10000`.
- **Example:**

  ```text
  Input:  sortAscending([10, 9, 1, 100])
  Output: [1, 9, 10, 100]
  ```

- **Explanation:** Without a comparator, `sort` compares text, so `10` comes before `9`. Also, `sort` rearranges the array it is called on.
- **Hints:**
  - **Hint 1:** What does `[10, 9, 1, 100].sort()` return?
  - **Hint 2:** Which method makes a copy?
  - **Hint 3:** Copy with `slice()`, then sort the copy with a comparator that returns `a - b`.
- **Starter code:**

  ```js
  function sortAscending(numbers) {
    return numbers.sort(); // TODO: fix both faults
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Trace the Voting Candidate

- **Difficulty:** Beginner
- **Concepts:** predicting code, voting method, why verification is needed
- **Problem description:** The voting method keeps a `candidate` and a `votes` counter. Same value: `votes + 1`. Different value: `votes - 1`. When `votes` is `0` before an item, that item becomes the candidate. **Predict** the final candidate for `[5, 5, 6, 6, 7]` and for `[1, 2, 3, 1]` on paper, then write `votingCandidate(values)` that returns it (no verification) and check your predictions.
- **Input:** `values`, an array of numbers.
- **Output:** The final candidate, or `null` for an empty array.
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  votingCandidate([4, 7, 4, 4, 9, 4, 7, 4])
  Output: 4
  Input:  votingCandidate([1, 2, 3, 1])
  Output: 3
  ```

- **Explanation:** The second array has no majority, yet the loop still ends with a candidate (`3`). That is why a counting pass must follow in a real solution.
- **Hints:**
  - **Hint 1:** Make a table with columns `value`, `votes before`, `candidate`, `votes after`.
  - **Hint 2:** Test `votes === 0` **before** comparing with the candidate.
  - **Hint 3:** For each value: if `votes === 0`, `candidate = value`; then `votes += value === candidate ? 1 : -1`. Return `candidate`.
- **Starter code:**

  ```js
  function votingCandidate(values) {
    // TODO: run the voting loop and return the surviving candidate
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Pick the Tool From the Clue

- **Difficulty:** Beginner
- **Concepts:** recognising patterns from wording, a rules table, order of checks
- **Problem description:** Write `toolForClue(clue)` that reads a one-line problem description (case does not matter) and names the tool to try first. Check these rules **in this order** and return the first that matches: contains `rotated` gives `'binary search'`; contains both `sorted` and `pair` gives `'two pointers'`; contains `nested` or `brackets` gives `'stack'`; contains `contiguous`, `substring` or `subarray` gives `'sliding window'`; contains `range sum` gives `'prefix sums'`; contains `overlap` or `schedule` gives `'intervals'`; contains `more than half`, `first unique` or `seen before` gives `'hash map'`; otherwise `'brute force'`.
- **Input:** `clue`, a string.
- **Output:** One of the tool names above.
- **Constraints:** `0 <= clue.length <= 200`.
- **Example:**

  ```text
  Input:  toolForClue('Find a pair in a sorted list that adds to 10')
  Output: 'two pointers'
  Input:  toolForClue('Is this schedule free of any overlap?')
  Output: 'intervals'
  Input:  toolForClue('Print every even number')
  Output: 'brute force'
  ```

- **Explanation:** The first clue contains `sorted` and `pair`. The last matches no rule, so the fallback applies.
- **Hints:**
  - **Hint 1:** Lower-case the clue once so the search is case-insensitive.
  - **Hint 2:** Store each rule as `{ words: [...], needsAll: true or false, tool: '...' }` in an array and loop over it.
  - **Hint 3:** For a rule, test `words.every(...)` when `needsAll` is true, otherwise `words.some(...)`, with `lower.includes(word)`. Return the tool of the first rule that passes.
- **Starter code:**

  ```js
  function toolForClue(clue) {
    // TODO: check the rules in order and return the first tool that matches
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Palindrome Ignoring Punctuation

- **Difficulty:** Beginner
- **Concepts:** two pointers that skip characters, case folding
- **Problem description:** Write `isCleanPalindrome(text)` that returns `true` if the text reads the same backwards when you consider only letters and digits and ignore case. Do not build a cleaned copy: use two pointers that skip other characters.
- **Input:** `text`, a string with letters, digits, spaces and punctuation.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  isCleanPalindrome('A man, a plan, a canal: Panama')
  Output: true
  Input:  isCleanPalindrome('race a car')
  Output: false
  Input:  isCleanPalindrome('.,')
  Output: true
  ```

- **Explanation:** Ignoring spaces and punctuation, the first text reads `amanaplanacanalpanama`. A text with no letters or digits is a palindrome, because there is nothing to compare.
- **Hints:**
  - **Hint 1:** Two indexes start at the ends and move towards each other.
  - **Hint 2:** Move each index past characters that are not letters or digits.
  - **Hint 3:** `left = 0`, `right = length - 1`. While `left < right`: skip `left` forward and `right` back over non-alphanumerics (keep `left < right`); compare lower-cased letters, return `false` on a difference; move both inward.
- **Starter code:**

  ```js
  function isCleanPalindrome(text) {
    // TODO: two pointers that skip characters that are not letters or digits
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Largest Anagram Family

- **Difficulty:** Basic
- **Concepts:** grouping by a canonical key, sorting letters, `Map`
- **Problem description:** Two words are in the same **family** if one is an anagram of the other (same letters, any order). Write `largestAnagramFamily(words)` that returns the size of the biggest family.
- **Input:** `words`, an array of lowercase words.
- **Output:** The size of the largest family, or `0` for an empty list.
- **Constraints:** `0 <= words.length <= 10000`; each word has at most `50` letters.
- **Example:**

  ```text
  Input:  largestAnagramFamily(['eat', 'tea', 'tan', 'ate', 'nat', 'bat'])
  Output: 3
  Input:  largestAnagramFamily(['a', 'b'])
  Output: 1
  ```

- **Explanation:** `eat`, `tea` and `ate` all become `aet` when their letters are sorted. `tan` and `nat` form a family of 2.
- **Hints:**
  - **Hint 1:** Comparing every pair of words is slow. Is there a label that is the same for all words in a family?
  - **Hint 2:** Sort the letters of a word to get that label.
  - **Hint 3:** For each word: `key = letters sorted and joined`; add 1 to the count stored under `key`; track the largest count seen.
- **Starter code:**

  ```js
  function largestAnagramFamily(words) {
    // TODO: count words per sorted-letters key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Longest Palindrome You Can Rearrange

- **Difficulty:** Basic
- **Concepts:** counting letters, pairs, one odd centre
- **Problem description:** You may rearrange some or all letters of `text` to build a palindrome. Write `longestBuildablePalindrome(text)` that returns the length of the longest palindrome you can build. Uppercase and lowercase letters are different.
- **Input:** `text`, a string of letters.
- **Output:** A whole number.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  longestBuildablePalindrome('abccccdd')
  Output: 7
  Input:  longestBuildablePalindrome('Aa')
  Output: 1
  ```

- **Explanation:** `dccaccd` uses both `d`, all four `c` and one `a` as the centre. In `Aa` the two letters differ, so only one fits.
- **Hints:**
  - **Hint 1:** What must be true of the letters on each side of a palindrome's centre?
  - **Hint 2:** Every letter can contribute its pairs. At most one leftover letter can sit in the middle.
  - **Hint 3:** Count letters. Add `count - count % 2` for each letter. If any count is odd, add 1 for the centre.
- **Starter code:**

  ```js
  function longestBuildablePalindrome(text) {
    // TODO: count letters, add up pairs, allow one odd centre
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Count Mirror Substrings

- **Difficulty:** Basic
- **Concepts:** expanding around every centre, counting each success
- **Problem description:** Write `countMirrors(text)` that returns how many substrings of `text` are palindromes. Substrings at different positions count separately, even if their letters are equal.
- **Input:** `text`, a string.
- **Output:** A whole number.
- **Constraints:** `0 <= text.length <= 2000`.
- **Example:**

  ```text
  Input:  countMirrors('aaa')
  Output: 6
  Input:  countMirrors('abc')
  Output: 3
  ```

- **Explanation:** In `aaa` the palindromes are `a` (three times), `aa` (twice) and `aaa`: 6. In `abc` only the single letters qualify.
- **Hints:**
  - **Hint 1:** The brute force checks all O(n²) substrings, each in O(n). Use centres instead.
  - **Hint 2:** Every successful step outwards from a centre is one more palindrome.
  - **Hint 3:** For each `centre` and each `extra` in `[0, 1]`: set `left = centre`, `right = centre + extra`; while in bounds and equal, add 1 to the total and widen.
- **Starter code:**

  ```js
  function countMirrors(text) {
    // TODO: expand around each centre and count every match
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Where the Rotation Starts

- **Difficulty:** Basic
- **Concepts:** binary search, comparing with the right end
- **Problem description:** A sorted array of distinct numbers was rotated: some numbers moved from the front to the back (`[1, 2, 3, 4, 5]` became `[4, 5, 1, 2, 3]`). Write `rotationStart(numbers)` that returns the index of the smallest number, in O(log n) time.
- **Input:** `numbers`, a rotated (possibly not rotated) ascending array of distinct numbers.
- **Output:** The index of the minimum.
- **Constraints:** `1 <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  rotationStart([4, 5, 6, 1, 2, 3])
  Output: 3
  Input:  rotationStart([1, 2, 3])
  Output: 0
  ```

- **Explanation:** In the first array `1` is the smallest, at index 3, right after the drop from `6` to `1`.
- **Hints:**
  - **Hint 1:** Compare the middle element with the last element.
  - **Hint 2:** If the middle is larger than the last, the smallest lies to the right of the middle.
  - **Hint 3:** `lo = 0`, `hi = length - 1`. While `lo < hi`: `mid = floor((lo + hi) / 2)`; if `numbers[mid] > numbers[hi]` then `lo = mid + 1`, else `hi = mid`. Return `lo`.
- **Starter code:**

  ```js
  function rotationStart(numbers) {
    // TODO: binary search comparing the middle with the right end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: First Unmatched Bracket

- **Difficulty:** Basic
- **Concepts:** stack of indexes, reporting a position, leftover openers
- **Problem description:** Write `firstBracketError(text)` for a text that may contain `()`, `[]`, `{}` and other characters. Return `-1` if the brackets are balanced. Otherwise return the 0-based index of the first problem: a closer that has no matching opener (or the wrong one), found left to right; if all closers are fine but openers remain open, the index of the **earliest** unclosed opener.
- **Input:** `text`, a string.
- **Output:** An index, or `-1`.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  firstBracketError('([)]')
  Output: 2
  Input:  firstBracketError('(()')
  Output: 0
  Input:  firstBracketError('a(b)c')
  Output: -1
  ```

- **Explanation:** In `([)]` the `)` at index 2 meets `[` on the stack. In `(()` the second opener is closed, but the first at index 0 never is.
- **Hints:**
  - **Hint 1:** Store the **index** of each opener, not the character.
  - **Hint 2:** On a closer, an empty stack or a partner mismatch is an error at the closer's index.
  - **Hint 3:** After the loop, if the stack is not empty the earliest unclosed opener is the bottom entry, `stack[0]`.
- **Starter code:**

  ```js
  function firstBracketError(text) {
    // TODO: stack of opener indexes; report where it first goes wrong
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Appointments That Clash With Another

- **Difficulty:** Basic
- **Concepts:** sort then sweep, intervals, tracking the furthest end
- **Problem description:** Each appointment is `[start, end]`, where the end is **not** included, so `[1, 3]` and `[3, 5]` do not clash. Write `clashingAppointments(slots)` that returns the original indexes of all appointments that overlap at least one other, in increasing order.
- **Input:** `slots`, an array of `[start, end]` pairs with `start < end`.
- **Output:** An array of indexes.
- **Constraints:** `0 <= slots.length <= 10000`.
- **Example:**

  ```text
  Input:  clashingAppointments([[1, 3], [2, 5], [6, 8], [8, 9]])
  Output: [0, 1]
  Input:  clashingAppointments([[1, 10], [2, 3], [4, 5]])
  Output: [0, 1, 2]
  ```

- **Explanation:** In the first case `[1, 3]` and `[2, 5]` overlap on `2..3`. `[6, 8]` and `[8, 9]` only touch. In the second case the long appointment overlaps both short ones.
- **Hints:**
  - **Hint 1:** The brute force compares every pair, O(n²). Sorting by start puts clashing appointments near each other.
  - **Hint 2:** Walk in sorted order, remembering which appointment ends **latest** so far (the holder).
  - **Hint 3:** If the next start is below the holder's end, mark both the next one and the holder; if the next one ends later it becomes the holder. If not, the next one becomes the holder. Sort the marked indexes.
- **Starter code:**

  ```js
  function clashingAppointments(slots) {
    // TODO: sort indexes by start and sweep with a "latest end" holder
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Cancel Equal Neighbours

- **Difficulty:** Basic
- **Concepts:** stack as a cleaner, repeated reduction
- **Problem description:** Repeatedly remove two equal letters that sit next to each other until none remain. Write `cancelNeighbours(text)` that returns what is left. The result does not depend on the order of removals.
- **Input:** `text`, a string of lowercase letters.
- **Output:** A string (possibly empty).
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  cancelNeighbours('abbaca')
  Output: 'ca'
  Input:  cancelNeighbours('abba')
  Output: ''
  ```

- **Explanation:** `bb` goes first, leaving `aaca`; then `aa` goes, leaving `ca`.
- **Hints:**
  - **Hint 1:** Rescanning the text after each removal is O(n²).
  - **Hint 2:** After removing a pair, the letters that become neighbours are the top of what you have built so far and the next letter.
  - **Hint 3:** For each letter: if the stack is not empty and its top equals the letter, pop; otherwise push. Join the stack.
- **Starter code:**

  ```js
  function cancelNeighbours(text) {
    // TODO: push letters, popping when the top equals the new letter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Absent From the Range

- **Difficulty:** Basic
- **Concepts:** set membership, known range, no sorting
- **Problem description:** An array of length `n` holds numbers between `1` and `n`, and some numbers appear more than once, so others are absent. Write `absentNumbers(numbers)` that returns every number from `1` to `n` that does not appear, in increasing order.
- **Input:** `numbers`, with every value in `1..numbers.length`.
- **Output:** A sorted array of the absent numbers.
- **Constraints:** `0 <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  absentNumbers([4, 3, 2, 7, 8, 2, 3, 1])
  Output: [5, 6]
  Input:  absentNumbers([1, 1])
  Output: [2]
  ```

- **Explanation:** The array has length 8, so we expect `1..8`. The numbers `5` and `6` never appear.
- **Hints:**
  - **Hint 1:** The brute force asks `includes` for each of `1..n`: O(n²).
  - **Hint 2:** Put all numbers into a `Set` first.
  - **Hint 3:** Build `present = new Set(numbers)`. Loop `value` from `1` to `n`; push `value` when `present.has(value)` is false. The loop order already gives sorted output.
- **Starter code:**

  ```js
  function absentNumbers(numbers) {
    // TODO: use a Set, then walk 1..n
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Top Words With Ties

- **Difficulty:** Basic
- **Concepts:** counting with a `Map`, sorting entries with a two-part comparator
- **Problem description:** Write `topWords(text, k)` for lowercase words separated by single spaces. Return the `k` most frequent words, highest count first. Words with equal counts are ordered alphabetically. If there are fewer than `k` different words, return them all.
- **Input:** `text`, a string (possibly empty); `k`, a whole number.
- **Output:** An array of words.
- **Constraints:** `0 <= text.length <= 100000`; `0 <= k <= 1000`.
- **Example:**

  ```text
  Input:  topWords('the day is sunny the the sunny is is', 2)
  Output: ['is', 'the']
  Input:  topWords('a b a', 5)
  Output: ['a', 'b']
  ```

- **Explanation:** `the` and `is` both appear 3 times; alphabetically `is` comes first. `sunny` (2) and `day` (1) are cut off.
- **Hints:**
  - **Hint 1:** Count words with a `Map`, then turn the entries into an array.
  - **Hint 2:** A comparator can return the count difference first and fall back to comparing words when the difference is `0`.
  - **Hint 3:** If the text is empty return `[]`. Sort entries by `(x, y) => y[1] - x[1] || (x[0] < y[0] ? -1 : 1)`, take the first `k`, and keep only the words.
- **Starter code:**

  ```js
  function topWords(text, k) {
    // TODO: count, sort by count then alphabet, take k
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Two Receipts One Total

- **Difficulty:** Basic
- **Concepts:** brute force against a hash map, not reusing an item
- **Problem description:** Write `receiptPair(prices, target)` that finds two **different positions** whose prices add up to `target`, and returns `[earlierIndex, laterIndex]`, or `null`. It is guaranteed that at most one such pair of positions exists. Write the slow double loop first, then the one-pass version, and compare.
- **Input:** `prices`, an array of numbers; `target`, a number.
- **Output:** `[i, j]` with `i < j`, or `null`.
- **Constraints:** `0 <= prices.length <= 100000`; at most one valid pair of positions.
- **Example:**

  ```text
  Input:  receiptPair([2, 7, 11, 15], 9)
  Output: [0, 1]
  Input:  receiptPair([3, 2, 4], 6)
  Output: [1, 2]
  Input:  receiptPair([1, 2], 10)
  Output: null
  ```

- **Explanation:** In `[3, 2, 4]` the first `3` must not be paired with itself (`3 + 3`); the real pair is `2 + 4` at positions 1 and 2.
- **Hints:**
  - **Hint 1:** For each price, what other price would complete the total?
  - **Hint 2:** Remember where you have already seen each price.
  - **Hint 3:** For each `j`: `need = target - prices[j]`; if `need` is stored return `[stored index, j]`; then store `prices[j]` (only if not stored yet). Checking **before** storing prevents pairing a position with itself.
- **Starter code:**

  ```js
  function receiptPair(prices, target) {
    // TODO: one pass with a Map from price to earliest index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Everything Else Multiplied

- **Difficulty:** Intermediate
- **Concepts:** prefix products, suffix products, no division, zeros
- **Problem description:** Write `productsAroundEach(numbers)` that returns an array where position `i` holds the product of **all the other** numbers. Do not use division (the array may contain zeros), and keep the extra working space to O(1) besides the output.
- **Input:** `numbers`, an array of whole numbers `0` to `100`.
- **Output:** A new array of the same length.
- **Constraints:** `0 <= numbers.length <= 1000`; products stay below `2^53`.
- **Example:**

  ```text
  Input:  productsAroundEach([1, 2, 3, 4])
  Output: [24, 12, 8, 6]
  Input:  productsAroundEach([2, 0, 3])
  Output: [0, 6, 0]
  ```

- **Explanation:** For position 1 of the first array: `1 * 3 * 4 = 12`. With one zero, every position except the zero's own gets product 0.
- **Hints:**
  - **Hint 1:** The product of the others is (product of everything to the left) times (product of everything to the right).
  - **Hint 2:** Fill the output with left products in one pass, then multiply in right products in a second pass going backwards.
  - **Hint 3:** `before = 1`; for each `i`: `result[i] = before`, then `before *= numbers[i]`. Then `after = 1`; for `i` from the end down: `result[i] *= after`, then `after *= numbers[i]`.
- **Starter code:**

  ```js
  function productsAroundEach(numbers) {
    // TODO: left products first, then multiply by right products
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Arrange for the Largest Number

- **Difficulty:** Intermediate
- **Concepts:** custom comparator on joined strings, sort as a problem-solving tool
- **Problem description:** Write `largestJoined(numbers)` that joins the given whole numbers end to end, in the best order, to make the largest possible number. Return it as a **string** because it can be very long.
- **Input:** `numbers`, an array of whole numbers `0` or more.
- **Output:** A string of digits.
- **Constraints:** `1 <= numbers.length <= 100`; a result of only zeros should be `'0'`.
- **Example:**

  ```text
  Input:  largestJoined([3, 30, 34, 5, 9])
  Output: '9534330'
  Input:  largestJoined([0, 0])
  Output: '0'
  ```

- **Explanation:** `34` before `3` because `343 > 334`; `3` before `30` because `330 > 303`. Sorting by plain value would put `30` before `3` and get this wrong.
- **Hints:**
  - **Hint 1:** Which comes first, `3` or `30`? Try both joins.
  - **Hint 2:** Compare two texts `x` and `y` by the joined results `x + y` and `y + x`.
  - **Hint 3:** Convert numbers to strings; sort with a comparator returning `-1` when `x + y > y + x`, `1` when smaller, `0` otherwise; join. If the first piece is `'0'`, return `'0'`.
- **Starter code:**

  ```js
  function largestJoined(numbers) {
    // TODO: sort the number texts by which joined order is larger
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Best Total of a Stretch

- **Difficulty:** Intermediate
- **Concepts:** running best ending here, negatives (why a window fails)
- **Problem description:** Write `bestStretchTotal(numbers)` that returns the largest total of any non-empty run of neighbouring numbers. The numbers may be negative, so a sliding window with a sum rule is not safe here.
- **Input:** `numbers`, a non-empty array of whole numbers.
- **Output:** The largest stretch total.
- **Constraints:** `1 <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  bestStretchTotal([-2, 1, -3, 4, -1, 2, 1, -5, 4])
  Output: 6
  Input:  bestStretchTotal([-3, -1, -2])
  Output: -1
  ```

- **Explanation:** The stretch `4, -1, 2, 1` totals 6. When every number is negative, the best stretch is the single largest one.
- **Hints:**
  - **Hint 1:** The brute force sums every stretch: O(n²) with running sums.
  - **Hint 2:** For each position, ask: is it better to extend the best stretch that ends just before it, or to start fresh here?
  - **Hint 3:** `endingHere = numbers[0]`, `best = numbers[0]`. For each later number: `endingHere = max(number, endingHere + number)`; `best = max(best, endingHere)`.
- **Starter code:**

  ```js
  function bestStretchTotal(numbers) {
    // TODO: track the best total of a stretch ending at each position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Which Version Is Newer

- **Difficulty:** Intermediate
- **Concepts:** parsing fields, comparing numbers not text, unequal lengths
- **Problem description:** Version names look like `1.2.10`. Write `compareVersions(a, b)` that returns `1` if `a` is newer, `-1` if `b` is newer and `0` if they are the same version. Fields are compared as numbers from left to right, and missing fields count as `0` (so `1.0` equals `1`).
- **Input:** `a`, `b`: strings of whole numbers separated by dots.
- **Output:** `1`, `-1` or `0`.
- **Constraints:** each version has 1 to 10 fields; each field fits in a normal number.
- **Example:**

  ```text
  Input:  compareVersions('1.2.10', '1.2.9')
  Output: 1
  Input:  compareVersions('1.0', '1')
  Output: 0
  Input:  compareVersions('0.9', '1.0.1')
  Output: -1
  ```

- **Explanation:** `10 > 9` as numbers (as text `'10' < '9'`). `1.0` and `1` have the same value because the missing field is `0`.
- **Hints:**
  - **Hint 1:** Split each version on `'.'`.
  - **Hint 2:** Loop up to the longer of the two field lists.
  - **Hint 3:** For each position read `Number(field)` or `0` if the list has run out; return `1` or `-1` at the first difference, `0` after the loop.
- **Starter code:**

  ```js
  function compareVersions(a, b) {
    // TODO: compare field by field as numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Can the Letters Build the Note

- **Difficulty:** Intermediate
- **Concepts:** counting available letters, using each once
- **Problem description:** A note is cut together from magazine letters, each magazine letter used at most once. Write `canBuildNote(note, magazine)` that returns whether every letter of `note` can be taken from `magazine`. Case matters.
- **Input:** `note`, `magazine`: strings.
- **Output:** `true` or `false`.
- **Constraints:** each string has at most `100000` characters.
- **Example:**

  ```text
  Input:  canBuildNote('aab', 'baa')
  Output: true
  Input:  canBuildNote('aa', 'ab')
  Output: false
  ```

- **Explanation:** The magazine has two `a` for the note's two. In the second case it has only one `a`.
- **Hints:**
  - **Hint 1:** Searching the magazine for each note letter and crossing it out is O(n * m).
  - **Hint 2:** Count the magazine's letters once.
  - **Hint 3:** For each note letter: if its count is missing or `0`, return `false`; otherwise subtract 1. Return `true` at the end.
- **Starter code:**

  ```js
  function canBuildNote(note, magazine) {
    // TODO: count the magazine, then spend letters for the note
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Sort Letters by Frequency

- **Difficulty:** Intermediate
- **Concepts:** count then sort by a rule, stable ordering, `repeat`
- **Problem description:** Write `sortByFrequency(text)` that returns a string in which the most frequent letters come first, each letter repeated as many times as it appears. When two letters appear equally often, the one that appeared **first** in `text` goes first. Uppercase and lowercase are different letters.
- **Input:** `text`, a string.
- **Output:** A string with the same letters as `text`.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  sortByFrequency('tree')
  Output: 'eetr'
  Input:  sortByFrequency('cccaaa')
  Output: 'cccaaa'
  ```

- **Explanation:** `e` appears twice. `t` and `r` once each; `t` was seen first.
- **Hints:**
  - **Hint 1:** Count letters in a `Map`. A `Map` remembers first-seen order.
  - **Hint 2:** Sorting is stable in modern JavaScript: items that compare equal keep their order.
  - **Hint 3:** `entries = [...counts]`; sort by `y[1] - x[1]`; for each entry append `letter.repeat(count)`; join.
- **Starter code:**

  ```js
  function sortByFrequency(text) {
    // TODO: count, sort entries by count, rebuild the string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Evaluate a Postfix Expression

- **Difficulty:** Intermediate
- **Concepts:** stack of operands, operand order, truncating division
- **Problem description:** In postfix notation the operator comes after its two operands: `2 1 + 3 *` means `(2 + 1) * 3`. Write `evalPostfix(tokens)` for an array of strings that are whole numbers or one of `+ - * /`. Division truncates toward zero.
- **Input:** `tokens`, a valid postfix expression as an array of strings.
- **Output:** The value as a number.
- **Constraints:** `1 <= tokens.length <= 10000`; no division by zero.
- **Example:**

  ```text
  Input:  evalPostfix(['2', '1', '+', '3', '*'])
  Output: 9
  Input:  evalPostfix(['4', '13', '5', '/', '+'])
  Output: 6
  ```

- **Explanation:** `13 / 5` truncates to `2`, then `4 + 2 = 6`.
- **Hints:**
  - **Hint 1:** Numbers wait on a stack until an operator needs them.
  - **Hint 2:** The first value you pop is the **right** operand.
  - **Hint 3:** For an operator: `right = pop`, `left = pop`, push `left op right` (use `Math.trunc(left / right)` for `/`). For a number push `Number(token)`. The answer is the only value left.
- **Starter code:**

  ```js
  function evalPostfix(tokens) {
    // TODO: stack of numbers; pop two for each operator
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Search a Rotated Row

- **Difficulty:** Intermediate
- **Concepts:** binary search, deciding which half is sorted
- **Problem description:** An ascending array of distinct numbers was rotated at an unknown point. Write `searchRotated(numbers, target)` that returns the index of `target`, or `-1`, in O(log n) time.
- **Input:** `numbers`, a rotated ascending array of distinct numbers; `target`, a number.
- **Output:** An index or `-1`.
- **Constraints:** `0 <= numbers.length <= 100000`.
- **Example:**

  ```text
  Input:  searchRotated([4, 5, 6, 7, 0, 1, 2], 0)
  Output: 4
  Input:  searchRotated([4, 5, 6, 7, 0, 1, 2], 3)
  Output: -1
  ```

- **Explanation:** `0` sits at index 4, after the rotation point. `3` is not present.
- **Hints:**
  - **Hint 1:** In a rotated array at least one half around the middle is in normal sorted order.
  - **Hint 2:** Check whether `numbers[lo] <= numbers[mid]` to know if the left half is the sorted one.
  - **Hint 3:** If the left half is sorted and `numbers[lo] <= target < numbers[mid]` go left, else go right. If the right half is sorted and `numbers[mid] < target <= numbers[hi]` go right, else go left.
- **Starter code:**

  ```js
  function searchRotated(numbers, target) {
    // TODO: binary search; find the sorted half, then decide where target can be
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Roman Numerals to Number

- **Difficulty:** Intermediate
- **Concepts:** lookup table, look-ahead rule, edge cases
- **Problem description:** Roman numerals use `I=1, V=5, X=10, L=50, C=100, D=500, M=1000`. Letters add up, except that a smaller letter placed **before** a larger one is subtracted (`IV` is 4, `IX` is 9). Write `romanToNumber(text)` for a valid numeral.
- **Input:** `text`, a valid Roman numeral in capitals.
- **Output:** The number it stands for.
- **Constraints:** result between `1` and `3999`.
- **Example:**

  ```text
  Input:  romanToNumber('LVIII')
  Output: 58
  Input:  romanToNumber('MCMXCIV')
  Output: 1994
  ```

- **Explanation:** `MCMXCIV` is `1000 + (1000 - 100) + (100 - 10) + (5 - 1) = 1994`.
- **Hints:**
  - **Hint 1:** Store the letter values in an object.
  - **Hint 2:** The rule needs a look at the **next** letter.
  - **Hint 3:** For each position: `value`, `next` (value of the next letter, or `0` at the end). If `value < next` subtract `value`, else add it.
- **Starter code:**

  ```js
  function romanToNumber(text) {
    // TODO: add each value, or subtract it when the next letter is larger
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Binary Sum of Two Long Texts

- **Difficulty:** Intermediate
- **Concepts:** carry on strings, two readers from the end, loop condition
- **Problem description:** Two binary numbers are given as strings of `0` and `1`. Write `addBinaryTexts(a, b)` that returns their sum as a binary string, without converting the whole text to a number (the strings can be much longer than a number can hold).
- **Input:** `a`, `b`: non-empty binary strings without leading zeros except the text `'0'`.
- **Output:** A binary string.
- **Constraints:** each string has at most `10000` digits.
- **Example:**

  ```text
  Input:  addBinaryTexts('11', '1')
  Output: '100'
  Input:  addBinaryTexts('1010', '1011')
  Output: '10101'
  ```

- **Explanation:** `3 + 1 = 4` which is `100`. In the second case `10 + 11 = 21 = 10101`.
- **Hints:**
  - **Hint 1:** Add like on paper: from the last digit towards the first, with a carry.
  - **Hint 2:** Keep going while either string has digits **or** a carry remains.
  - **Hint 3:** `sum = carry + digit of a + digit of b` (missing digits count as 0); push `sum % 2`; `carry = floor(sum / 2)`. The digits come out reversed, so read them backwards to build the text.
- **Starter code:**

  ```js
  function addBinaryTexts(a, b) {
    // TODO: add from the right with a carry; build the result backwards
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Next Bigger Arrangement

- **Difficulty:** Medium
- **Concepts:** array manipulation, finding a pivot, swap and reverse
- **Problem description:** Listing all arrangements of some numbers in dictionary order, write `nextBiggerArrangement(numbers)` that returns the arrangement that comes right after the given one. If the given one is the last (the numbers are in descending order), return the first (ascending order). Do not generate all arrangements.
- **Input:** `numbers`, an array of whole numbers (repeats allowed).
- **Output:** A new array. The input must not change.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  nextBiggerArrangement([1, 2, 3])
  Output: [1, 3, 2]
  Input:  nextBiggerArrangement([3, 2, 1])
  Output: [1, 2, 3]
  Input:  nextBiggerArrangement([1, 3, 2])
  Output: [2, 1, 3]
  ```

- **Explanation:** After `1 2 3` the next arrangement is `1 3 2`. After `3 2 1` we wrap round to the smallest.
- **Hints:**
  - **Hint 1:** From the right, the digits climb (read backwards) for as long as the tail is the biggest it can be. Find where that stops: the first index `pivot` with `numbers[pivot] < numbers[pivot + 1]`.
  - **Hint 2:** Swap the pivot with the smallest number to its right that is still larger than it. That number is the rightmost larger one.
  - **Hint 3:** If there is no pivot, reverse everything. Otherwise: swap, then reverse the part after the pivot so the tail becomes as small as possible.
- **Starter code:**

  ```js
  function nextBiggerArrangement(numbers) {
    // TODO: copy; find pivot; swap with the next larger value on the right; reverse the tail
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Names Above a Third

- **Difficulty:** Medium
- **Concepts:** voting with two candidates, verification, comparing with a map
- **Problem description:** Write `aboveAThird(values)` that returns every value appearing **more than** `n / 3` times, where `n` is the array length, sorted ascending. Do it in O(n) time with O(1) extra space (no map), using a voting idea with two candidates.
- **Input:** `values`, an array of whole numbers.
- **Output:** An ascending array of qualifying values (at most two).
- **Constraints:** `0 <= values.length <= 100000`.
- **Example:**

  ```text
  Input:  aboveAThird([1, 1, 1, 3, 3, 2, 2, 2])
  Output: [1, 2]
  Input:  aboveAThird([1, 2, 3, 4])
  Output: []
  ```

- **Explanation:** With 8 values the threshold is `8 / 3`, about 2.67, so a value needs 3 appearances: `1` and `2` have 3 each; `3` has only 2.
- **Hints:**
  - **Hint 1:** At most two values can appear more than a third of the time. Why?
  - **Hint 2:** Keep two candidates with two counters. A third distinct value cancels one vote from each.
  - **Hint 3:** For each value: matches candidate A, add to A's counter; else matches B, add to B's; else if A's counter is 0 take A; else if B's counter is 0 take B; else subtract 1 from both. Then count each candidate for real and keep those above `n / 3`.
- **Starter code:**

  ```js
  function aboveAThird(values) {
    // TODO: two candidates, two counters, then verify with a count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Candy for Rated Children

- **Difficulty:** Medium
- **Concepts:** greedy, two passes, neighbour rules
- **Problem description:** Children stand in a line, each with a rating. Everyone gets at least one candy, and a child with a **higher rating than a neighbour** must get more candy than that neighbour. Write `fewestCandies(ratings)` that returns the smallest total number of candies.
- **Input:** `ratings`, an array of numbers.
- **Output:** The minimum total.
- **Constraints:** `0 <= ratings.length <= 100000`.
- **Example:**

  ```text
  Input:  fewestCandies([1, 0, 2])
  Output: 5
  Input:  fewestCandies([1, 2, 2])
  Output: 4
  ```

- **Explanation:** For `[1, 0, 2]` give `2, 1, 2`. For `[1, 2, 2]` give `1, 2, 1`: equal ratings do not force different amounts.
- **Hints:**
  - **Hint 1:** Handle the rule "more than the left neighbour" first, ignoring the right.
  - **Hint 2:** Then handle "more than the right neighbour" in a second pass from the right, without breaking the first result.
  - **Hint 3:** Start every child at 1. Left to right: if `ratings[i] > ratings[i - 1]`, `candies[i] = candies[i - 1] + 1`. Right to left: if `ratings[i] > ratings[i + 1]`, `candies[i] = max(candies[i], candies[i + 1] + 1)`. Sum.
- **Starter code:**

  ```js
  function fewestCandies(ratings) {
    // TODO: left-to-right pass, right-to-left pass, then add up
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Remove Extra Brackets

- **Difficulty:** Medium
- **Concepts:** stack of indexes, deleting by position, building a result
- **Problem description:** A text may contain letters and round brackets. Write `removeExtraBrackets(text)` that deletes the fewest brackets so the rest are balanced, and returns the text. Use this rule so the answer is unique: a `)` is deleted when no unmatched `(` is waiting before it, and any `(` still unmatched at the end is deleted.
- **Input:** `text`, a string of lowercase letters, `(` and `)`.
- **Output:** The cleaned string.
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  removeExtraBrackets('a)b(c)d')
  Output: 'ab(c)d'
  Input:  removeExtraBrackets('(a(b(c)d)')
  Output: 'a(b(c)d)'
  Input:  removeExtraBrackets('))((')
  Output: ''
  ```

- **Explanation:** In the first text the `)` after `a` has no opener. In the second the first `(` never finds a closer, so it goes.
- **Hints:**
  - **Hint 1:** The earlier "balanced?" stack tells you whether a text is valid; here you must know **which** brackets to drop.
  - **Hint 2:** Push the **index** of each `(`. A `)` with an empty stack is marked for deletion; otherwise it pops an index.
  - **Hint 3:** After the loop, every index left on the stack is an unmatched `(`: mark them too. Build the answer from the characters whose index is not marked.
- **Starter code:**

  ```js
  function removeExtraBrackets(text) {
    // TODO: stack of opener indexes plus a set of indexes to delete
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Decode the Repeats

- **Difficulty:** Medium
- **Concepts:** nested structure with a stack, multi-digit numbers, `repeat`
- **Problem description:** A text is encoded as `k[part]`, meaning `part` repeated `k` times; encodings can nest. Write `decodeRepeats(text)` that returns the decoded text. Letters outside brackets are copied as they are.
- **Input:** `text`, a valid encoding of lowercase letters, digits and `[` `]`; every `[` is preceded by its number `k` (one or more digits).
- **Output:** The decoded string.
- **Constraints:** the decoded length is at most `100000`.
- **Example:**

  ```text
  Input:  decodeRepeats('3[a]2[bc]')
  Output: 'aaabcbc'
  Input:  decodeRepeats('2[a2[c]]')
  Output: 'accacc'
  Input:  decodeRepeats('x10[y]')
  Output: 'xyyyyyyyyyy'
  ```

- **Explanation:** In the second case the inner `2[c]` becomes `cc`, so `a2[c]` is `acc`, and doubling gives `accacc`.
- **Hints:**
  - **Hint 1:** When you meet `[`, the text built so far must wait. What else must wait with it?
  - **Hint 2:** Digits can be more than one character: `number = number * 10 + digit`.
  - **Hint 3:** On `[` push `[current, number]` and reset both. On `]` pop `[previous, times]` and set `current = previous + current.repeat(times)`. Other letters join `current`.
- **Starter code:**

  ```js
  function decodeRepeats(text) {
    // TODO: stack of [text so far, repeat count] pairs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Longest Valid Bracket Stretch

- **Difficulty:** Medium
- **Concepts:** stack with a base index, lengths from indexes
- **Problem description:** A text contains only `(` and `)`. Write `longestValidBrackets(text)` that returns the length of the longest **contiguous** stretch that is a correctly balanced bracket string.
- **Input:** `text`, a string of `(` and `)`.
- **Output:** The longest length (`0` if none).
- **Constraints:** `0 <= text.length <= 100000`.
- **Example:**

  ```text
  Input:  longestValidBrackets(')()())')
  Output: 4
  Input:  longestValidBrackets('(()')
  Output: 2
  ```

- **Explanation:** In the first text, `()()` is the longest valid stretch. In the second, only the last two characters match.
- **Hints:**
  - **Hint 1:** The brute force checks every substring for balance: O(n²) or worse.
  - **Hint 2:** Keep a stack of **indexes**, starting with `-1` as a base that marks "just before the text".
  - **Hint 3:** For `(` push the index. For `)` pop; if the stack is now empty push this index as the new base; otherwise the stretch length is `index - top of stack`.
- **Starter code:**

  ```js
  function longestValidBrackets(text) {
    // TODO: stack of indexes with a base entry of -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Does the Short Form Fit

- **Difficulty:** Medium
- **Concepts:** two pointers over different strings, parsing digits, skipping
- **Problem description:** An abbreviation replaces any run of letters by the **number** of letters it skips: `i12iz4n` stands for a 20-letter word that starts `i`, skips 12 letters, then `iz`, skips 4 and ends `n`. Write `shortFormFits(word, abbreviation)` that returns whether the abbreviation describes `word` exactly.
- **Input:** `word`, a lowercase string; `abbreviation`, lowercase letters and numbers (numbers have no leading zeros and are never next to each other).
- **Output:** `true` or `false`.
- **Constraints:** `1 <= word.length <= 1000`.
- **Example:**

  ```text
  Input:  shortFormFits('internationalization', 'i12iz4n')
  Output: true
  Input:  shortFormFits('apple', 'a2e')
  Output: false
  ```

- **Explanation:** In the second case `a`, skip 2 lands on index 3 which is `l`, not `e`.
- **Hints:**
  - **Hint 1:** Keep one index in the word and one in the abbreviation.
  - **Hint 2:** A letter must match the current word letter; a number moves the word index forward by its value.
  - **Hint 3:** While the abbreviation has characters: if it is a digit, read all consecutive digits into a number and add it to the word index; else compare the letter (fail if the word is exhausted or different) and move both. At the end the word index must equal the word length.
- **Starter code:**

  ```js
  function shortFormFits(word, abbreviation) {
    // TODO: two indexes; read numbers as skips
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Wrap Text at a Width

- **Difficulty:** Medium
- **Concepts:** greedy line filling, counting separators, building lines
- **Problem description:** Write `wrapText(words, width)` that places the words into lines, in order, as many words per line as fit. Words in a line are separated by one space, and a line is never longer than `width`. Return the lines as an array of strings.
- **Input:** `words`, an array of non-empty words each no longer than `width`; `width`, a whole number.
- **Output:** An array of lines (empty for no words).
- **Constraints:** `0 <= words.length <= 10000`.
- **Example:**

  ```text
  Input:  wrapText(['This', 'is', 'an', 'example', 'of', 'text'], 16)
  Output: ['This is an', 'example of text']
  Input:  wrapText(['aaa', 'bb', 'c'], 3)
  Output: ['aaa', 'bb', 'c']
  ```

- **Explanation:** `This is an` has 10 characters; adding ` example` would make 18, which is over 16. In the second case `bb c` would be 4 characters, over the limit.
- **Hints:**
  - **Hint 1:** Keep the current line as a string.
  - **Hint 2:** A word fits if `line.length + 1 + word.length <= width`, except on an empty line, where no space is needed.
  - **Hint 3:** For each word: empty line takes the word; fits, append a space and the word; otherwise push the line and start a new one with the word. Push the last line after the loop (if not empty).
- **Starter code:**

  ```js
  function wrapText(words, width) {
    // TODO: fill the current line greedily and start a new one when a word does not fit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Zigzag Rows Text

- **Difficulty:** Medium
- **Concepts:** simulating a bouncing row index, direction variable
- **Problem description:** Write a text in a zigzag over `rows` rows (down the first column, then diagonally up, then down again), and read it row by row. For `PAYPALISHIRING` with 3 rows the zigzag is `P A H N / A P L S I I G / Y I R` and the answer is `PAHNAPLSIIGYIR`. Write `zigzagRows(text, rows)`.
- **Input:** `text`, a string; `rows`, a whole number of at least 1.
- **Output:** The row-by-row reading.
- **Constraints:** `0 <= text.length <= 100000`; `1 <= rows <= 1000`.
- **Example:**

  ```text
  Input:  zigzagRows('PAYPALISHIRING', 3)
  Output: 'PAHNAPLSIIGYIR'
  Input:  zigzagRows('AB', 5)
  Output: 'AB'
  ```

- **Explanation:** Characters are dealt to rows 0, 1, 2, 1, 0, 1, 2, ... in that bouncing order. With one row, or more rows than letters, the text is unchanged.
- **Hints:**
  - **Hint 1:** You do not need a grid. Only the row each character lands in matters.
  - **Hint 2:** The row index goes down to the last row, then up to row 0, over and over. Use a `step` of `+1` or `-1`.
  - **Hint 3:** If `rows` is 1 return the text. Keep `rowTexts` (one string per row), `row = 0`, `step = 1`. For each letter: add it to `rowTexts[row]`; if `row` is 0 set `step = 1`, else if it is the last row set `step = -1`; `row += step`. Join the rows.
- **Starter code:**

  ```js
  function zigzagRows(text, rows) {
    // TODO: deal each letter to a row that bounces between the first and last
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Find the First Disagreement

- **Difficulty:** Medium
- **Concepts:** testing a fast solution against brute force, functions as arguments
- **Problem description:** The best way to trust a clever solution is to compare it with a slow one whose correctness is easy to see. Write `firstDisagreement(fast, brute, cases)`. Run both functions on each case, in order, with the case as the single argument. Return `{ input, fast, brute }` for the first case where their results differ, or `null` if they always agree. Compare results by their `JSON.stringify` text so arrays compare by content.
- **Input:** `fast`, `brute`: functions taking one argument; `cases`, an array of inputs.
- **Output:** An object describing the first disagreement, or `null`.
- **Constraints:** `0 <= cases.length <= 1000`; the functions do not change their input.
- **Example:**

  ```text
  Input:  firstDisagreement((n) => n * (n + 1) / 2, sumUpTo, [0, 1, 5, 10])
  Output: null
  Input:  firstDisagreement((n) => n * n / 2, sumUpTo, [0, 1, 5])
  Output: { input: 1, fast: 0.5, brute: 1 }
  ```

- **Explanation:** `sumUpTo` adds `1 + 2 + ... + n` with a loop. The first formula is right; the second is wrong, and `n = 0` happens to agree, so the first disagreement is `n = 1`.
- **Hints:**
  - **Hint 1:** Loop over `cases` and call both functions on the same input.
  - **Hint 2:** `JSON.stringify` turns numbers and arrays into text you can compare with `!==`.
  - **Hint 3:** For each `input`: `fastResult = fast(input)`, `bruteResult = brute(input)`; if the stringified results differ return the object; after the loop return `null`.
- **Starter code:**

  ```js
  function firstDisagreement(fast, brute, cases) {
    // TODO: return the first case where the two functions disagree
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

- [ ] I attempted every problem in 01-20 before reading its solution.
- [ ] I can state the brute force and the improved cost for at least 25 problems.
- [ ] I solved at least 10 of problems 31-50 without hints.
- [ ] I can say which clue in the wording pointed to the tool, for any problem here.
- [ ] I can write a stack, a frequency map and a two-pointer loop without notes.
- [ ] I tested edge cases (empty, one item, ties) before running each solution.

## Solutions and Explanations

### Solution 01: Longest Shared Ending

```js
const assert = require('node:assert/strict');

function sharedEnding(words) {
  if (words.length === 0) {
    return '';
  }
  const first = words[0];
  let length = 0;
  while (length < first.length) {
    const letter = first[first.length - 1 - length];
    for (const word of words) {
      if (length >= word.length || word[word.length - 1 - length] !== letter) {
        return first.slice(first.length - length);
      }
    }
    length += 1;
  }
  return first;
}

assert.equal(sharedEnding(['running', 'jumping', 'sing']), 'ing');
assert.equal(sharedEnding(['cat', 'dog']), '');
assert.equal(sharedEnding(['ab', 'b']), 'b'); // additional test
assert.equal(sharedEnding([]), '');
assert.equal(sharedEnding(['solo']), 'solo');
console.log('Solution 01: all tests passed');
```

**Approach:** Pattern: column scan (the vertical scan from the lesson, run from the right). Brute force: for each candidate length from longest to shortest, test every word with `endsWith`: up to O(n * L²). The scan stops at the first disagreement, so it does at most (words × shortest word) comparisons.

**Dry run:** `['running', 'jumping', 'sing']`.

| length | letter from first | all words agree? | action |
|---|---|---|---|
| 0 | g | yes | length 1 |
| 1 | n | yes | length 2 |
| 2 | i | yes | length 3 |
| 3 | n | `jumping` has `p` | return `first.slice(7 - 3)` = `ing` |

**Time complexity:** O(w * m), with `w` words and `m` the length of the shortest word.

**Space complexity:** O(1) auxiliary (the result is a copy of at most `m` letters).

**Edge cases:** empty list, one word (returns the word), a word shorter than the offset.

**Additional test:** `['ab', 'b']` gives `'b'` (also asserted above).

### Solution 02: Shift the Queue Forward

```js
const assert = require('node:assert/strict');

function shiftQueue(items, k) {
  if (items.length === 0) {
    return [];
  }
  const steps = k % items.length;
  return items.slice(steps).concat(items.slice(0, steps));
}

assert.deepEqual(shiftQueue([1, 2, 3, 4, 5], 2), [3, 4, 5, 1, 2]);
assert.deepEqual(shiftQueue([1, 2, 3], 7), [2, 3, 1]);
assert.deepEqual(shiftQueue([], 4), []);
const original = [1, 2];
shiftQueue(original, 1);
assert.deepEqual(original, [1, 2]); // additional test: input untouched
console.log('Solution 02: all tests passed');
```

**Approach:** Pattern: rotation with modulo. Brute force: move the first person to the back, `k` times, costing O(n * k). A full turn changes nothing, so only `k % n` moves matter, and two slices do them at once.

**Dry run:** `shiftQueue([1, 2, 3, 4, 5], 2)`.

| Step | value |
|---|---|
| `steps = 2 % 5` | 2 |
| `items.slice(2)` | `[3, 4, 5]` |
| `items.slice(0, 2)` | `[1, 2]` |
| concat | `[3, 4, 5, 1, 2]` |

**Time complexity:** O(n), `n` the length of `items`.

**Space complexity:** O(n) for the new array; O(1) auxiliary besides it.

**Edge cases:** an empty array (avoids `% 0`, which gives `NaN`); `k` a multiple of `n` returns a copy in the same order.

**Additional test:** the caller's array is unchanged after the call (asserted above).

### Solution 03: Most Common Letter, Earliest Wins

```js
const assert = require('node:assert/strict');

function commonestLetter(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) || 0) + 1);
  }
  let best = '';
  let bestCount = 0;
  for (const [letter, count] of counts) {
    if (count > bestCount) {
      best = letter;
      bestCount = count;
    }
  }
  return best;
}

assert.equal(commonestLetter('banana'), 'a');
assert.equal(commonestLetter('abab'), 'a');
assert.equal(commonestLetter(''), '');
assert.equal(commonestLetter('xyzzy'), 'y'); // additional test: y and z tie, y came first
console.log('Solution 03: all tests passed');
```

**Approach:** Pattern: hash map of counts. Brute force: for each letter count it with a full scan, O(n²). The map counts everything in one pass. A `Map` lists keys in the order they were first inserted, which is the order of first appearance, so choosing a **strictly** larger count keeps the earliest letter on a tie.

**Dry run:** `'xyzzy'`.

| Step | counts | best |
|---|---|---|
| after counting | x:1, y:2, z:2 | none |
| x | 1 > 0 | x (1) |
| y | 2 > 1 | y (2) |
| z | 2 > 2 is false | y (2) |

**Time complexity:** O(n) with `n` the text length.

**Space complexity:** O(k) for `k` different letters, at most 26 for lowercase text.

**Edge cases:** empty text returns `''`; all letters equal; a tie between the first and last letters.

**Additional test:** `'xyzzy'` returns `'y'` (also asserted above).

### Solution 04: Brackets in Balance

```js
const assert = require('node:assert/strict');

function bracketsBalanced(text) {
  const partner = { ')': '(', ']': '[', '}': '{' };
  const stack = [];
  for (const mark of text) {
    if (mark === '(' || mark === '[' || mark === '{') {
      stack.push(mark);
    } else if (partner[mark] !== undefined) {
      if (stack.length === 0 || stack.pop() !== partner[mark]) {
        return false;
      }
    }
  }
  return stack.length === 0;
}

assert.equal(bracketsBalanced('a(b[c]{d})'), true);
assert.equal(bracketsBalanced('([)]'), false);
assert.equal(bracketsBalanced(')'), false);
assert.equal(bracketsBalanced('((('), false); // additional test: unclosed openers
assert.equal(bracketsBalanced(''), true);
console.log('Solution 04: all tests passed');
```

**Approach:** Pattern: stack (most recent unmatched opener closes first). Brute force: keep deleting the pairs `()`, `[]`, `{}` from the text until nothing changes: O(n²). The stack finds each match in one step.

**Dry run:** `'([)]'`.

| mark | action | stack after |
|---|---|---|
| `(` | push | `(` |
| `[` | push | `( [` |
| `)` | pop gives `[`, expected `(` | return `false` |

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(n) auxiliary in the worst case (all openers).

**Edge cases:** a closer on an empty stack, leftover openers, text with no brackets (true).

**Additional test:** `'((('` is `false` (also asserted above).

### Solution 05: Middle of Two Sorted Rows

```js
const assert = require('node:assert/strict');

function middleOfTwoSorted(a, b) {
  const total = a.length + b.length;
  let i = 0;
  let j = 0;
  let previous = 0;
  let current = 0;
  for (let step = 0; step <= Math.floor(total / 2); step += 1) {
    previous = current;
    if (j >= b.length || (i < a.length && a[i] <= b[j])) {
      current = a[i];
      i += 1;
    } else {
      current = b[j];
      j += 1;
    }
  }
  return total % 2 === 1 ? current : (previous + current) / 2;
}

assert.equal(middleOfTwoSorted([1, 3], [2]), 2);
assert.equal(middleOfTwoSorted([1, 2], [3, 4]), 2.5);
assert.equal(middleOfTwoSorted([], [5]), 5);
assert.equal(middleOfTwoSorted([7], []), 7); // additional test
assert.equal(middleOfTwoSorted([1, 1, 1], [1, 1, 1]), 1);
console.log('Solution 05: all tests passed');
```

**Approach:** Pattern: two pointers merging sorted rows. Brute force: concatenate and sort, O((n + m) log(n + m)). The rows are already sorted, so a merge that stops at the middle takes `floor(total / 2) + 1` steps and stores only two values.

**Dry run:** `a = [1, 2]`, `b = [3, 4]`, total 4, so 3 steps.

| step | takes | previous | current |
|---|---|---|---|
| 0 | `a[0]` = 1 | 0 | 1 |
| 1 | `a[1]` = 2 | 1 | 2 |
| 2 | `b[0]` = 3 | 2 | 3 |

Total is even: `(2 + 3) / 2 = 2.5`.

**Time complexity:** O(n + m) with row lengths `n` and `m`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** one row empty (the other row is read directly), equal values (`<=` takes from `a`, harmless), one single number.

**Additional test:** `([7], [])` returns `7` (also asserted above).

### Solution 06: Mirror Width at a Centre

```js
const assert = require('node:assert/strict');

function mirrorWidth(text, left, right) {
  let l = left;
  let r = right;
  while (l >= 0 && r < text.length && text[l] === text[r]) {
    l -= 1;
    r += 1;
  }
  return r - l - 1;
}

assert.equal(mirrorWidth('racecar', 3, 3), 7);
assert.equal(mirrorWidth('abba', 1, 2), 4);
assert.equal(mirrorWidth('abc', 0, 1), 0);
assert.equal(mirrorWidth('abc', 2, 3), 0); // additional test: right starts at the end
assert.equal(mirrorWidth('abc', 1, 1), 1);
console.log('Solution 06: all tests passed');
```

**Approach:** Pattern: expand around a centre. Brute force: test every substring around that centre for being a palindrome, O(n²). Growing outwards stops at the first mismatch, so we only visit matching letters. Bounds are tested before the letters so we never read outside the text.

**Dry run:** `mirrorWidth('abba', 1, 2)`.

| Step | l | r | letters | action |
|---|---|---|---|---|
| start | 1 | 2 | b, b | match, move |
| 1 | 0 | 3 | a, a | match, move |
| 2 | -1 | 4 | stops (out of bounds) | |

Return `4 - (-1) - 1 = 4`.

**Time complexity:** O(n) in the worst case, `n` the text length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** an even centre that fails at once gives `0`; `right` equal to the length gives `0`; a single character gives `1`.

**Additional test:** `mirrorWidth('abc', 2, 3)` is `0` (also asserted above).

### Solution 07: Shared Items With Repeats

```js
const assert = require('node:assert/strict');

function sharedWithRepeats(a, b) {
  const available = new Map();
  for (const item of b) {
    available.set(item, (available.get(item) || 0) + 1);
  }
  const shared = [];
  for (const item of a) {
    if ((available.get(item) || 0) > 0) {
      shared.push(item);
      available.set(item, available.get(item) - 1);
    }
  }
  return shared;
}

assert.deepEqual(sharedWithRepeats([1, 2, 2, 1], [2, 2]), [2, 2]);
assert.deepEqual(sharedWithRepeats([4, 9, 5], [9, 4, 9, 8, 4]), [4, 9]);
assert.deepEqual(sharedWithRepeats([], [1]), []);
assert.deepEqual(sharedWithRepeats(['a', 'a'], ['a']), ['a']); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** Pattern: frequency map used as a bank of "uses left". Brute force: for each item of `a`, search `b` for an unused match, O(n * m). The map holds how many of each item `b` still offers, so every lookup is O(1).

**Dry run:** `a = [4, 9, 5]`, `b = [9, 4, 9, 8, 4]`; the map starts as 9:2, 4:2, 8:1.

| item of a | available before | push? | available after |
|---|---|---|---|
| 4 | 2 | yes | 4:1 |
| 9 | 2 | yes | 9:1 |
| 5 | 0 | no | unchanged |

**Time complexity:** O(n + m) with array lengths `n` and `m`.

**Space complexity:** O(m) for the map, plus the output.

**Edge cases:** empty arrays, an item absent from `b`, more copies in `a` than in `b`.

**Additional test:** `(['a', 'a'], ['a'])` gives `['a']` (also asserted above).

### Solution 08: First Letter Seen Once

```js
const assert = require('node:assert/strict');

function firstSingleLetter(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) || 0) + 1);
  }
  for (const letter of text) {
    if (counts.get(letter) === 1) {
      return letter;
    }
  }
  return '';
}

assert.equal(firstSingleLetter('swiss'), 'w');
assert.equal(firstSingleLetter('aabb'), '');
assert.equal(firstSingleLetter('lovelace'), 'o');
assert.equal(firstSingleLetter('z'), 'z'); // additional test
assert.equal(firstSingleLetter(''), '');
console.log('Solution 08: all tests passed');
```

**Approach:** Pattern: counts, then an ordered scan. Brute force: for each letter, scan the whole text to count it, O(n²). The map gives all counts after one pass, and the second pass over the **text** (not the map) keeps the left-to-right order the problem asks for.

**Dry run:** `'swiss'`.

| Pass | detail |
|---|---|
| count | s:3, w:1, i:1 |
| scan `s` | count 3, skip |
| scan `w` | count 1, return `w` |

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(k) for `k` different letters (at most 26 here).

**Edge cases:** no unique letter, empty text, one letter.

**Additional test:** `'z'` gives `'z'` (also asserted above).

### Solution 09: The Gap in the Numbers

```js
const assert = require('node:assert/strict');

function missingFromRun(numbers) {
  const n = numbers.length;
  let missing = (n * (n + 1)) / 2;
  for (const number of numbers) {
    missing -= number;
  }
  return missing;
}

assert.equal(missingFromRun([3, 0, 1]), 2);
assert.equal(missingFromRun([1]), 0);
assert.equal(missingFromRun([]), 0);
assert.equal(missingFromRun([0, 1, 2, 3, 5, 4, 7]), 6); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** Pattern: arithmetic formula in place of a search. Brute force: for each candidate `0..n`, scan the array to see whether it is there, O(n²). A complete run adds up to `n(n+1)/2`, so subtracting what is present leaves exactly the missing number. (Sorting and comparing neighbours, or a `Set`, also work; the formula needs no extra memory.)

**Dry run:** `[3, 0, 1]`, `n = 3`.

| Step | missing |
|---|---|
| start: `3 * 4 / 2` | 6 |
| minus 3 | 3 |
| minus 0 | 3 |
| minus 1 | 2 |

**Time complexity:** O(n), `n` the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** the missing number may be `0` or `n`; an empty array means `0` is missing.

**Additional test:** `[0, 1, 2, 3, 5, 4, 7]` has `n = 7`, so the missing number is `6` (also asserted above).

### Solution 10: Add One to a Digit Row

```js
const assert = require('node:assert/strict');

function bumpDigits(digits) {
  const result = digits.slice();
  for (let index = result.length - 1; index >= 0; index -= 1) {
    if (result[index] < 9) {
      result[index] += 1;
      return result;
    }
    result[index] = 0;
  }
  return [1].concat(result);
}

assert.deepEqual(bumpDigits([1, 2, 9]), [1, 3, 0]);
assert.deepEqual(bumpDigits([9, 9]), [1, 0, 0]);
assert.deepEqual(bumpDigits([0]), [1]);
assert.deepEqual(bumpDigits([4, 9, 9]), [5, 0, 0]); // additional test
const keep = [8];
bumpDigits(keep);
assert.deepEqual(keep, [8]);
console.log('Solution 10: all tests passed');
```

**Approach:** Pattern: carry, scanning from the right. Brute force: convert to a number, add one and convert back, which breaks for numbers beyond 2^53 (the safe-integer limit). The digit scan works for any length: a `9` turns to `0` and passes the carry; any other digit absorbs it and we stop.

**Dry run:** `[9, 9]`.

| index | digit | action | result |
|---|---|---|---|
| 1 | 9 | set 0, carry | `[9, 0]` |
| 0 | 9 | set 0, carry | `[0, 0]` |
| after loop | | prepend 1 | `[1, 0, 0]` |

**Time complexity:** O(n), `n` the number of digits (usually stops early).

**Space complexity:** O(n) for the copy.

**Edge cases:** all nines, a single `0`, the input array is not changed.

**Additional test:** `[4, 9, 9]` gives `[5, 0, 0]` (also asserted above).

### Solution 11: Squeeze Only If Shorter

```js
const assert = require('node:assert/strict');

function squeezeIfShorter(text) {
  if (text.length === 0) {
    return text;
  }
  const pieces = [];
  let runLetter = text[0];
  let runLength = 0;
  for (const letter of text) {
    if (letter === runLetter) {
      runLength += 1;
    } else {
      pieces.push(runLetter + runLength);
      runLetter = letter;
      runLength = 1;
    }
  }
  pieces.push(runLetter + runLength);
  const squeezed = pieces.join('');
  return squeezed.length < text.length ? squeezed : text;
}

assert.equal(squeezeIfShorter('aabcccccaaa'), 'a2b1c5a3');
assert.equal(squeezeIfShorter('abc'), 'abc');
assert.equal(squeezeIfShorter(''), '');
assert.equal(squeezeIfShorter('aa'), 'aa'); // additional test: a2 is not shorter
assert.equal(squeezeIfShorter('aaaa'), 'a4');
console.log('Solution 11: all tests passed');
```

**Approach:** Pattern: run counting with a state (letter, length). Brute force: at every position scan ahead to measure its run, which repeats work inside long runs, up to O(n²). One pass that carries the current run avoids the re-scan. Pieces go into an array and are joined once, because strings cannot be edited in place. The guard compares lengths at the end.

**Dry run:** `'aabcccccaaa'`.

| letter read | action | pieces |
|---|---|---|
| a, a | run of `a` grows to 2 | |
| b | push `a2`, start `b` | `a2` |
| c | push `b1`, start `c` | `a2 b1` |
| c x4 more | run of `c` grows to 5 | |
| a | push `c5`, start `a` | `a2 b1 c5` |
| a, a, then end | run is 3, push `a3` | `a2 b1 c5 a3` |

Result `a2b1c5a3` has 8 characters, fewer than 11.

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(n) auxiliary for the pieces.

**Edge cases:** empty text, a text where the squeezed form ties in length (`aa`), a single letter.

**Additional test:** `'aa'` stays `'aa'` (also asserted above).

### Solution 12: Flip the Word Order

```js
const assert = require('node:assert/strict');

function flipWordOrder(sentence) {
  const pieces = sentence.split(' ');
  const kept = [];
  for (let index = pieces.length - 1; index >= 0; index -= 1) {
    if (pieces[index] !== '') {
      kept.push(pieces[index]);
    }
  }
  return kept.join(' ');
}

assert.equal(flipWordOrder('the sky  is blue '), 'blue is sky the');
assert.equal(flipWordOrder('   '), '');
assert.equal(flipWordOrder('  hello world  '), 'world hello'); // additional test
assert.equal(flipWordOrder('one'), 'one');
assert.equal(flipWordOrder(''), '');
console.log('Solution 12: all tests passed');
```

**Approach:** Pattern: split, filter, rebuild. Brute force: swap characters of the whole text then fix each word, which needs several passes and many edge cases. Splitting on one space gives an empty piece for every extra space, so reading the pieces from the end and skipping empty ones handles all spacing at once.

**Dry run:** `'  hello world  '`.

| Step | value |
|---|---|
| `split(' ')` | `['', '', 'hello', 'world', '', '']` |
| index 5, 4 | empty, skipped |
| index 3 | push `world` |
| index 2 | push `hello` |
| index 1, 0 | empty, skipped |
| `join(' ')` | `world hello` |

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(n) for the pieces and result.

**Edge cases:** only spaces, a single word, an empty string (`''.split(' ')` is `['']`, which is skipped).

**Additional test:** `'  hello world  '` gives `'world hello'` (also asserted above).

### Solution 13: Fix the Anagram Counter

```js
const assert = require('node:assert/strict');

function sameLetterCounts(a, b) {
  if (a.length !== b.length) {
    return false; // the fix: leftover letters in a could never be noticed otherwise
  }
  const counts = new Map();
  for (const letter of a) {
    counts.set(letter, (counts.get(letter) || 0) + 1);
  }
  for (const letter of b) {
    if ((counts.get(letter) || 0) === 0) {
      return false;
    }
    counts.set(letter, counts.get(letter) - 1);
  }
  return true;
}

assert.equal(sameLetterCounts('listen', 'silent'), true);
assert.equal(sameLetterCounts('abcd', 'abc'), false);
assert.equal(sameLetterCounts('aab', 'abb'), false);
assert.equal(sameLetterCounts('', ''), true); // additional test
assert.equal(sameLetterCounts('abc', 'abcd'), false);
console.log('Solution 13: all tests passed');
```

**Approach:** Pattern: counting up and down. The fault: with `('abcd', 'abc')` every removal succeeds, one `d` stays in the map and the function wrongly returns `true`. Brute force: sort both strings and compare, O(n log n). Counting is O(n). With equal lengths, `n` removals that never hit zero must use up every counted letter, so all counts end at zero.

**Dry run:** `('aab', 'abb')` after the length check passes (3 = 3).

| letter of b | count before | action |
|---|---|---|
| start | a:2, b:1 | |
| a | 2 | now a:1 |
| b | 1 | now b:0 |
| b | 0 | return `false` |

**Time complexity:** O(n), `n` the string length.

**Space complexity:** O(k) for `k` different letters (at most 26).

**Edge cases:** two empty strings are anagrams; different lengths; a letter in `b` that `a` never had.

**Additional test:** `('', '')` is `true` (also asserted above).

### Solution 14: Second Place Without Sorting

```js
const assert = require('node:assert/strict');

function runnerUpScore(scores) {
  let first = -Infinity;
  let second = -Infinity;
  for (const score of scores) {
    if (score > first) {
      second = first;
      first = score;
    } else if (score < first && score > second) {
      second = score;
    }
  }
  return second === -Infinity ? null : second;
}

assert.equal(runnerUpScore([5, 9, 9, 7]), 7);
assert.equal(runnerUpScore([4, 4]), null);
assert.equal(runnerUpScore([]), null);
assert.equal(runnerUpScore([-3, -1, -8]), -3); // additional test: negatives
assert.equal(runnerUpScore([1, 2]), 1);
console.log('Solution 14: all tests passed');
```

**Approach:** Pattern: one pass with two trackers. Brute force: sort descending and walk to the second distinct value, O(n log n). A score only matters if it beats `first`, or sits strictly between `second` and `first`; an equal score changes nothing, which keeps duplicates from filling both places.

**Dry run:** `[5, 9, 9, 7, 6]`.

| score | first | second |
|---|---|---|
| start | -Infinity | -Infinity |
| 5 | 5 | -Infinity |
| 9 | 9 | 5 |
| 9 | 9 | 5 (equal, ignored) |
| 7 | 9 | 7 |
| 6 | 9 | 7 (6 is below second) |

**Time complexity:** O(n), `n` the number of scores.

**Space complexity:** O(1) auxiliary.

**Edge cases:** all equal, one score, empty array, negative scores.

**Additional test:** `[-3, -1, -8]` gives `-3` (also asserted above).

### Solution 15: Best Single Trade

```js
const assert = require('node:assert/strict');

function bestSingleTrade(prices) {
  let minPrice = Infinity;
  let best = 0;
  for (const price of prices) {
    if (price < minPrice) {
      minPrice = price;
    } else if (price - minPrice > best) {
      best = price - minPrice;
    }
  }
  return best;
}

assert.equal(bestSingleTrade([7, 1, 5, 3, 6, 4]), 5);
assert.equal(bestSingleTrade([7, 6, 4, 3, 1]), 0);
assert.equal(bestSingleTrade([]), 0);
assert.equal(bestSingleTrade([2, 4, 1, 7]), 6); // additional test: the best buy is the later low
console.log('Solution 15: all tests passed');
```

**Approach:** Pattern: greedy one pass (remember the best buy so far). Brute force: try every buy day with every later sell day, O(n²). For any sell day the best buy is the cheapest earlier price, so tracking `minPrice` gives each day its best profit in O(1).

**Dry run:** `[7, 1, 5, 3, 6, 4]`.

| price | minPrice | best |
|---|---|---|
| 7 | 7 | 0 |
| 1 | 1 | 0 |
| 5 | 1 | 4 |
| 3 | 1 | 4 |
| 6 | 1 | 5 |
| 4 | 1 | 5 |

**Time complexity:** O(n), `n` the number of days.

**Space complexity:** O(1) auxiliary.

**Edge cases:** falling prices give `0`, an empty list gives `0`, a later low replaces an earlier one.

**Additional test:** `[2, 4, 1, 7]` gives `6` (also asserted above).

### Solution 16: Same Ring, Different Start

```js
const assert = require('node:assert/strict');

function isRotationOf(a, b) {
  if (a.length !== b.length) {
    return false;
  }
  return (a + a).includes(b);
}

function isRotationBrute(a, b) {
  if (a.length !== b.length) {
    return false;
  }
  for (let shift = 0; shift < Math.max(a.length, 1); shift += 1) {
    if (a.slice(shift) + a.slice(0, shift) === b) {
      return true;
    }
  }
  return false;
}

assert.equal(isRotationOf('waterbottle', 'erbottlewat'), true);
assert.equal(isRotationOf('abc', 'acb'), false);
assert.equal(isRotationOf('', ''), true);
assert.equal(isRotationOf('ab', 'abc'), false); // additional test: lengths differ
for (const [x, y] of [['abcde', 'cdeab'], ['abcde', 'abced'], ['aa', 'aa']]) {
  assert.equal(isRotationOf(x, y), isRotationBrute(x, y));
}
console.log('Solution 16: all tests passed');
```

**Approach:** Pattern: string doubling. Brute force (included in the code as `isRotationBrute`): build every rotation of `a` and compare with `b`, O(n²). In `a + a`, every rotation of `a` appears as a window of length `n`, so one substring search answers the question. The length check matters: `'ab'` appears inside `'abab'` even though `'ab'` is not a rotation of `'abc'`-length strings.

**Dry run:** `('waterbottle', 'erbottlewat')`.

| Step | value |
|---|---|
| lengths | 11 and 11, continue |
| `a + a` | `waterbottlewaterbottle` |
| search for `b` | found at index 3 |
| result | `true` |

**Time complexity:** O(n) to build the doubled text, plus the substring search (O(n) with a good search, up to O(n²) for a naive one). `n` is the string length.

**Space complexity:** O(n) for the doubled text.

**Edge cases:** empty strings, equal strings, different lengths.

**Additional test:** `('ab', 'abc')` is `false` (also asserted above), and three pairs are cross-checked against the brute force.

### Solution 17: Fix the Number Sort

```js
const assert = require('node:assert/strict');

function sortAscending(numbers) {
  return numbers.slice().sort((a, b) => a - b);
}

assert.deepEqual(sortAscending([10, 9, 1, 100]), [1, 9, 10, 100]);
assert.deepEqual(sortAscending([]), []);
assert.deepEqual(sortAscending([-5, 3, -10]), [-10, -5, 3]); // additional test
const original = [3, 1, 2];
sortAscending(original);
assert.deepEqual(original, [3, 1, 2]);
console.log('Solution 17: all tests passed');
```

**Approach:** Pattern: sort with a comparator. Fault 1: `sort()` with no comparator compares items as text, so `10` sits before `9`. Fault 2: `sort` rearranges the array it is called on, so the caller's array changes. Fix: copy with `slice()` and sort the copy with `a - b`. Brute force: a hand-written selection sort is O(n²); the built-in is O(n log n).

**Dry run:** `[10, 9, 1]`.

| Step | value |
|---|---|
| `sort()` as text | `'1' < '10' < '9'`, giving `[1, 10, 9]` (wrong) |
| `slice()` | copy `[10, 9, 1]` |
| comparator `a - b` | compares 10 and 9 as numbers, giving `[1, 9, 10]` |

**Time complexity:** O(n log n), `n` the array length.

**Space complexity:** O(n) for the copy.

**Edge cases:** an empty array, negative numbers, the original stays unchanged.

**Additional test:** `[-5, 3, -10]` gives `[-10, -5, 3]`, and the caller's array stays as it was (both asserted above).

### Solution 18: Trace the Voting Candidate

```js
const assert = require('node:assert/strict');

function votingCandidate(values) {
  let candidate = null;
  let votes = 0;
  for (const value of values) {
    if (votes === 0) {
      candidate = value;
    }
    votes += value === candidate ? 1 : -1;
  }
  return candidate;
}

assert.equal(votingCandidate([4, 7, 4, 4, 9, 4, 7, 4]), 4);
assert.equal(votingCandidate([1, 2, 3, 1]), 3);
assert.equal(votingCandidate([5, 5, 6, 6, 7]), 7); // additional test
assert.equal(votingCandidate([]), null);
console.log('Solution 18: all tests passed');
```

**Approach:** Pattern: voting (Boyer-Moore). Brute force: count every value, O(n²) or O(n) with a map. Different values cancel in pairs, so a true majority survives, but when there is no majority the loop still ends with a candidate. `[1, 2, 3, 1]` ends with `3`, a value that does not even have a majority; a counting pass must confirm it.

**Dry run:** `[5, 5, 6, 6, 7]`.

| value | votes before | candidate | votes after |
|---|---|---|---|
| 5 | 0 | 5 | 1 |
| 5 | 1 | 5 | 2 |
| 6 | 2 | 5 | 1 |
| 6 | 1 | 5 | 0 |
| 7 | 0 | 7 | 1 |

**Time complexity:** O(n), `n` the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** an empty array returns `null`; with a true majority the answer is that value.

**Additional test:** `[5, 5, 6, 6, 7]` ends on `7` although `7` is not a majority (also asserted above).

### Solution 19: Pick the Tool From the Clue

```js
const assert = require('node:assert/strict');

const RULES = [
  { words: ['rotated'], needsAll: false, tool: 'binary search' },
  { words: ['sorted', 'pair'], needsAll: true, tool: 'two pointers' },
  { words: ['nested', 'brackets'], needsAll: false, tool: 'stack' },
  { words: ['contiguous', 'substring', 'subarray'], needsAll: false, tool: 'sliding window' },
  { words: ['range sum'], needsAll: false, tool: 'prefix sums' },
  { words: ['overlap', 'schedule'], needsAll: false, tool: 'intervals' },
  { words: ['more than half', 'first unique', 'seen before'], needsAll: false, tool: 'hash map' },
];

function toolForClue(clue) {
  const lower = clue.toLowerCase();
  for (const rule of RULES) {
    const found = rule.needsAll
      ? rule.words.every((word) => lower.includes(word))
      : rule.words.some((word) => lower.includes(word));
    if (found) {
      return rule.tool;
    }
  }
  return 'brute force';
}

assert.equal(toolForClue('Find a pair in a sorted list that adds to 10'), 'two pointers');
assert.equal(toolForClue('Is this schedule free of any overlap?'), 'intervals');
assert.equal(toolForClue('Print every even number'), 'brute force');
assert.equal(toolForClue('Search a ROTATED sorted row'), 'binary search'); // additional test
assert.equal(toolForClue('Longest contiguous run'), 'sliding window');
console.log('Solution 19: all tests passed');
```

**Approach:** Pattern: a rules table checked in order. Brute force: a long chain of `if` statements, which works but hides the order and is hard to extend. A table makes the priority visible: `rotated` is checked before `sorted` because a rotated sorted row needs binary search, not two pointers. Real clues are only leads, so this function names the first tool to **try**.

**Dry run:** `'Find a pair in a sorted list that adds to 10'`.

| rule | test | result |
|---|---|---|
| `rotated` | no `rotated` in the text | skip |
| `sorted` and `pair` | both present, and `needsAll` is true | return `two pointers` |

**Time complexity:** O(r * c) for `r` rules and a clue of `c` characters, effectively O(c) since `r` is fixed.

**Space complexity:** O(c) for the lower-cased copy.

**Edge cases:** an empty clue falls through to `'brute force'`; capital letters are handled by `toLowerCase`.

**Additional test:** a clue with `ROTATED` in capitals gives `'binary search'` (also asserted above).

### Solution 20: Palindrome Ignoring Punctuation

```js
const assert = require('node:assert/strict');

function isLetterOrDigit(character) {
  const lower = character.toLowerCase();
  return (lower >= 'a' && lower <= 'z') || (lower >= '0' && lower <= '9');
}

function isCleanPalindrome(text) {
  let left = 0;
  let right = text.length - 1;
  while (left < right) {
    while (left < right && !isLetterOrDigit(text[left])) {
      left += 1;
    }
    while (left < right && !isLetterOrDigit(text[right])) {
      right -= 1;
    }
    if (text[left].toLowerCase() !== text[right].toLowerCase()) {
      return false;
    }
    left += 1;
    right -= 1;
  }
  return true;
}

assert.equal(isCleanPalindrome('A man, a plan, a canal: Panama'), true);
assert.equal(isCleanPalindrome('race a car'), false);
assert.equal(isCleanPalindrome('.,'), true);
assert.equal(isCleanPalindrome(''), true);
assert.equal(isCleanPalindrome('0P'), false); // additional test: digit versus letter
console.log('Solution 20: all tests passed');
```

**Approach:** Pattern: two pointers with skipping. Brute force: build a cleaned, lower-cased copy, reverse it and compare, O(n) time but O(n) extra space. The pointers read the original text and skip other characters, so no copy is needed. The inner loops keep `left < right` so the pointers never cross while skipping.

**Dry run:** `'race a car'`.

| left | right | letters | action |
|---|---|---|---|
| 0 | 9 | r, r | equal, move |
| 1 | 8 | a, a | equal, move |
| 2 | 7 | c, c | equal, move |
| 3 | 6 | e and a space | right skips to 5 (`a`); `e` and `a` differ, return `false` |

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** no letters or digits (true), an empty text, a digit compared with a letter.

**Additional test:** `'0P'` is `false` (also asserted above).

### Solution 21: Largest Anagram Family

```js
const assert = require('node:assert/strict');

function largestAnagramFamily(words) {
  const families = new Map();
  let biggest = 0;
  for (const word of words) {
    const key = word.split('').sort().join('');
    const size = (families.get(key) || 0) + 1;
    families.set(key, size);
    if (size > biggest) {
      biggest = size;
    }
  }
  return biggest;
}

assert.equal(largestAnagramFamily(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']), 3);
assert.equal(largestAnagramFamily(['a', 'b']), 1);
assert.equal(largestAnagramFamily([]), 0);
assert.equal(largestAnagramFamily(['ab', 'ba', 'ab']), 3); // additional test: repeated word
console.log('Solution 21: all tests passed');
```

**Approach:** Pattern: hash map keyed by a canonical form. Brute force: compare every pair of words as anagrams, O(w² * L log L). Sorting a word's letters gives the same key for every anagram, so each word needs one sort and one map update.

**Dry run:** `['eat', 'tea', 'tan', 'ate', 'nat', 'bat']`.

| word | key | family size | biggest |
|---|---|---|---|
| eat | aet | 1 | 1 |
| tea | aet | 2 | 2 |
| tan | ant | 1 | 2 |
| ate | aet | 3 | 3 |
| nat | ant | 2 | 3 |
| bat | abt | 1 | 3 |

**Time complexity:** O(w * L log L) for `w` words of length at most `L`.

**Space complexity:** O(w * L) for the keys.

**Edge cases:** an empty list gives `0`; identical words count separately; one word gives `1`.

**Additional test:** `['ab', 'ba', 'ab']` gives `3` (also asserted above).

### Solution 22: Longest Palindrome You Can Rearrange

```js
const assert = require('node:assert/strict');

function longestBuildablePalindrome(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) || 0) + 1);
  }
  let length = 0;
  let hasOdd = false;
  for (const count of counts.values()) {
    length += count - (count % 2);
    if (count % 2 === 1) {
      hasOdd = true;
    }
  }
  return hasOdd ? length + 1 : length;
}

assert.equal(longestBuildablePalindrome('abccccdd'), 7);
assert.equal(longestBuildablePalindrome('Aa'), 1);
assert.equal(longestBuildablePalindrome(''), 0);
assert.equal(longestBuildablePalindrome('aaa'), 3); // additional test
assert.equal(longestBuildablePalindrome('abc'), 1);
console.log('Solution 22: all tests passed');
```

**Approach:** Pattern: counting. Brute force: try every rearrangement of every subset of letters: exponential. A palindrome is made of mirrored **pairs** plus at most one middle letter, so each letter contributes its pairs, and one leftover letter (from any odd count) can be the centre.

**Dry run:** `'abccccdd'`.

| letter | count | pairs added | length | hasOdd |
|---|---|---|---|---|
| a | 1 | 0 | 0 | true |
| b | 1 | 0 | 0 | true |
| c | 4 | 4 | 4 | true |
| d | 2 | 2 | 6 | true |

An odd count was seen, so the answer is `6 + 1 = 7`.

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(k) for `k` different letters.

**Edge cases:** an empty text gives `0`; all letters with even counts have no centre; case matters.

**Additional test:** `'aaa'` gives `3` (also asserted above).

### Solution 23: Count Mirror Substrings

```js
const assert = require('node:assert/strict');

function countMirrors(text) {
  let total = 0;
  for (let centre = 0; centre < text.length; centre += 1) {
    for (const extra of [0, 1]) {
      let left = centre;
      let right = centre + extra;
      while (left >= 0 && right < text.length && text[left] === text[right]) {
        total += 1;
        left -= 1;
        right += 1;
      }
    }
  }
  return total;
}

assert.equal(countMirrors('aaa'), 6);
assert.equal(countMirrors('abc'), 3);
assert.equal(countMirrors(''), 0);
assert.equal(countMirrors('abba'), 6); // additional test: a, b, b, a, bb, abba
console.log('Solution 23: all tests passed');
```

**Approach:** Pattern: expand around every centre. Brute force: check all O(n²) substrings, each in O(n), so O(n³). Each time the expansion succeeds, the current stretch is a new palindrome, so counting successes counts palindromes. A mismatch stops the centre because any wider stretch would contain the mismatch.

**Dry run:** `'aaa'`.

| centre | odd centre finds | even centre finds | running total |
|---|---|---|---|
| 0 | 1 (`a`) | 1 (`aa`) | 2 |
| 1 | 2 (`a`, `aaa`) | 1 (`aa`) | 5 |
| 2 | 1 (`a`) | 0 | 6 |

**Time complexity:** O(n²) worst case (a text of one repeated letter), `n` the text length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** an empty text gives `0`; no repeated neighbours gives `n`.

**Additional test:** `'abba'` gives `6` (also asserted above).

### Solution 24: Where the Rotation Starts

```js
const assert = require('node:assert/strict');

function rotationStart(numbers) {
  let lo = 0;
  let hi = numbers.length - 1;
  while (lo < hi) {
    const mid = Math.floor((lo + hi) / 2);
    if (numbers[mid] > numbers[hi]) {
      lo = mid + 1;
    } else {
      hi = mid;
    }
  }
  return lo;
}

assert.equal(rotationStart([4, 5, 6, 1, 2, 3]), 3);
assert.equal(rotationStart([1, 2, 3]), 0);
assert.equal(rotationStart([2, 1]), 1);
assert.equal(rotationStart([7]), 0);
assert.equal(rotationStart([3, 4, 5, 1, 2]), 3); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** Pattern: binary search on a rotated row. Brute force: scan for the smallest value, O(n). If the middle value is larger than the last, the drop (the smallest value) must lie right of the middle. Otherwise the middle could itself be the smallest or the smallest lies to its left, so `hi` moves to `mid` (not `mid - 1`).

**Dry run:** `[4, 5, 6, 1, 2, 3]`.

| lo | hi | mid | `numbers[mid]` vs `numbers[hi]` | move |
|---|---|---|---|---|
| 0 | 5 | 2 | 6 > 3 | lo = 3 |
| 3 | 5 | 4 | 2 > 3 is false | hi = 4 |
| 3 | 4 | 3 | 1 > 2 is false | hi = 3 |
| 3 | 3 | | loop ends | return 3 |

**Time complexity:** O(log n), `n` the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** an unrotated array returns `0`; one element; two elements. Distinct values are required: with duplicates, the comparison with `numbers[hi]` can be ambiguous.

**Additional test:** `[3, 4, 5, 1, 2]` gives `3` (also asserted above).

### Solution 25: First Unmatched Bracket

```js
const assert = require('node:assert/strict');

function firstBracketError(text) {
  const partner = { ')': '(', ']': '[', '}': '{' };
  const openIndexes = [];
  for (let index = 0; index < text.length; index += 1) {
    const mark = text[index];
    if (mark === '(' || mark === '[' || mark === '{') {
      openIndexes.push(index);
    } else if (partner[mark] !== undefined) {
      if (openIndexes.length === 0 || text[openIndexes.pop()] !== partner[mark]) {
        return index;
      }
    }
  }
  return openIndexes.length === 0 ? -1 : openIndexes[0];
}

assert.equal(firstBracketError('([)]'), 2);
assert.equal(firstBracketError('(()'), 0);
assert.equal(firstBracketError('a(b)c'), -1);
assert.equal(firstBracketError(')'), 0);
assert.equal(firstBracketError('[({})]'), -1); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** Pattern: stack of indexes. Brute force: repeatedly delete matched pairs and map positions back, which is O(n²) and loses indexes. Pushing the **index** of each opener lets us read its character with `text[index]` and also report positions. After the loop, any remaining opener is unclosed, and the bottom one is the earliest.

**Dry run:** `'(()'`.

| index | mark | action | stack of indexes |
|---|---|---|---|
| 0 | `(` | push | `[0]` |
| 1 | `(` | push | `[0, 1]` |
| 2 | `)` | pop 1, partner matches | `[0]` |
| end | | stack not empty | return `0` |

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(n) auxiliary in the worst case.

**Edge cases:** a closer on an empty stack reports its own index; no brackets gives `-1`.

**Additional test:** `'[({})]'` gives `-1` (also asserted above).

### Solution 26: Appointments That Clash With Another

```js
const assert = require('node:assert/strict');

function clashingAppointments(slots) {
  if (slots.length === 0) {
    return [];
  }
  const order = slots.map((slot, index) => index).sort((x, y) => slots[x][0] - slots[y][0]);
  const clashes = new Set();
  let holder = order[0]; // the appointment that ends latest so far
  for (let position = 1; position < order.length; position += 1) {
    const current = order[position];
    if (slots[current][0] < slots[holder][1]) {
      clashes.add(current);
      clashes.add(holder);
      if (slots[current][1] > slots[holder][1]) {
        holder = current;
      }
    } else {
      holder = current;
    }
  }
  return [...clashes].sort((a, b) => a - b);
}

assert.deepEqual(clashingAppointments([[1, 3], [2, 5], [6, 8], [8, 9]]), [0, 1]);
assert.deepEqual(clashingAppointments([[1, 10], [2, 3], [4, 5]]), [0, 1, 2]);
assert.deepEqual(clashingAppointments([]), []);
assert.deepEqual(clashingAppointments([[5, 6], [1, 2]]), []); // additional test: unsorted, no clash
console.log('Solution 26: all tests passed');
```

**Approach:** Pattern: sort by start, then sweep. Brute force: compare every pair, O(n²). After sorting, a slot overlaps an earlier one exactly when its start is before the **latest end** seen so far, and that latest end belongs to the holder, which then overlaps it. Slots are sorted by index lists so the original positions can be reported.

**Dry run:** `[[1, 3], [2, 5], [6, 8], [8, 9]]` (already in start order).

| current | start vs holder's end | action | holder |
|---|---|---|---|
| 0 | first slot | start the sweep | 0 |
| 1 | 2 < 3 | mark 1 and 0; end 5 is later | 1 |
| 2 | 6 < 5 is false | no clash | 2 |
| 3 | 8 < 8 is false | touching is not a clash | 3 |

The marked indexes are `[0, 1]`.

**Time complexity:** O(n log n) for the sort, `n` the number of appointments.

**Space complexity:** O(n) for the index list and the set.

**Edge cases:** an empty list; touching slots; a long slot covering several short ones.

**Additional test:** `[[5, 6], [1, 2]]` gives `[]` (also asserted above).

### Solution 27: Cancel Equal Neighbours

```js
const assert = require('node:assert/strict');

function cancelNeighbours(text) {
  const stack = [];
  for (const letter of text) {
    if (stack.length > 0 && stack[stack.length - 1] === letter) {
      stack.pop();
    } else {
      stack.push(letter);
    }
  }
  return stack.join('');
}

assert.equal(cancelNeighbours('abbaca'), 'ca');
assert.equal(cancelNeighbours('abba'), '');
assert.equal(cancelNeighbours('abc'), 'abc');
assert.equal(cancelNeighbours(''), '');
assert.equal(cancelNeighbours('aaa'), 'a'); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** Pattern: stack. Brute force: rescan the text and delete one pair at a time until nothing changes, up to O(n²). The stack holds the already-cleaned prefix. A new letter can only cancel with the letter just before it, which is the stack top, and a cancellation exposes the next letter to compare, which is the new top.

**Dry run:** `'abbaca'`.

| letter | top before | action | stack |
|---|---|---|---|
| a | none | push | `a` |
| b | a | push | `a b` |
| b | b | pop | `a` |
| a | a | pop | empty |
| c | none | push | `c` |
| a | c | push | `c a` |

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(n) auxiliary.

**Edge cases:** an empty text; a text that cancels fully; three equal letters leave one.

**Additional test:** `'aaa'` gives `'a'` (also asserted above).

### Solution 28: Absent From the Range

```js
const assert = require('node:assert/strict');

function absentNumbers(numbers) {
  const present = new Set(numbers);
  const absent = [];
  for (let value = 1; value <= numbers.length; value += 1) {
    if (!present.has(value)) {
      absent.push(value);
    }
  }
  return absent;
}

assert.deepEqual(absentNumbers([4, 3, 2, 7, 8, 2, 3, 1]), [5, 6]);
assert.deepEqual(absentNumbers([1, 1]), [2]);
assert.deepEqual(absentNumbers([]), []);
assert.deepEqual(absentNumbers([1, 2, 3]), []); // additional test: nothing absent
console.log('Solution 28: all tests passed');
```

**Approach:** Pattern: hash set over a known range. Brute force: test each of `1..n` with `includes`, O(n²). A `Set` answers membership in O(1), and walking `1..n` in order produces sorted output without sorting. (An O(1)-space version marks seen values by negating entries in place, but it changes the input.)

**Dry run:** `[1, 1]`.

| Step | value |
|---|---|
| present | `{1}` |
| value 1 | in the set, skip |
| value 2 | not in the set, push 2 |
| result | `[2]` |

**Time complexity:** O(n), `n` the array length.

**Space complexity:** O(n) for the set.

**Edge cases:** empty array; a full permutation gives `[]`; every value equal.

**Additional test:** `[1, 2, 3]` gives `[]` (also asserted above).

### Solution 29: Top Words With Ties

```js
const assert = require('node:assert/strict');

function topWords(text, k) {
  if (text === '') {
    return [];
  }
  const counts = new Map();
  for (const word of text.split(' ')) {
    counts.set(word, (counts.get(word) || 0) + 1);
  }
  const entries = [...counts];
  entries.sort((x, y) => y[1] - x[1] || (x[0] < y[0] ? -1 : 1));
  return entries.slice(0, k).map((entry) => entry[0]);
}

assert.deepEqual(topWords('the day is sunny the the sunny is is', 2), ['is', 'the']);
assert.deepEqual(topWords('a b a', 5), ['a', 'b']);
assert.deepEqual(topWords('', 3), []);
assert.deepEqual(topWords('b a', 1), ['a']); // additional test: tie broken alphabetically
assert.deepEqual(topWords('x y', 0), []);
console.log('Solution 29: all tests passed');
```

**Approach:** Pattern: hash map plus a two-part sort. Brute force: for each word count it by scanning the whole text, O(n²). The map counts in one pass; the comparator returns the count difference, and only when it is `0` (a tie) does `||` fall through to the alphabetical comparison.

**Dry run:** `'the day is sunny the the sunny is is'`, `k = 2`.

| Step | value |
|---|---|
| counts | the:3, day:1, is:3, sunny:2 |
| sorted by count, then word | is (3), the (3), sunny (2), day (1) |
| `slice(0, 2)` | `is`, `the` |

**Time complexity:** O(w + d log d) with `w` words and `d` different words.

**Space complexity:** O(d) for the map and entries.

**Edge cases:** empty text (`''.split(' ')` would give one empty word, so we return early); `k` larger than `d`; `k = 0`.

**Additional test:** `topWords('b a', 1)` is `['a']` (also asserted above).

### Solution 30: Two Receipts One Total

```js
const assert = require('node:assert/strict');

function receiptPairBrute(prices, target) {
  for (let i = 0; i < prices.length; i += 1) {
    for (let j = i + 1; j < prices.length; j += 1) {
      if (prices[i] + prices[j] === target) {
        return [i, j];
      }
    }
  }
  return null;
}

function receiptPair(prices, target) {
  const seenAt = new Map();
  for (let j = 0; j < prices.length; j += 1) {
    const need = target - prices[j];
    if (seenAt.has(need)) {
      return [seenAt.get(need), j];
    }
    if (!seenAt.has(prices[j])) {
      seenAt.set(prices[j], j);
    }
  }
  return null;
}

assert.deepEqual(receiptPair([2, 7, 11, 15], 9), [0, 1]);
assert.deepEqual(receiptPair([3, 2, 4], 6), [1, 2]);
assert.equal(receiptPair([1, 2], 10), null);
assert.deepEqual(receiptPair([3, 3], 6), [0, 1]); // additional test: equal prices
for (const [prices, target] of [[[2, 7, 11, 15], 9], [[3, 2, 4], 6], [[1, 2], 10], [[5], 10]]) {
  assert.deepEqual(receiptPair(prices, target), receiptPairBrute(prices, target));
}
console.log('Solution 30: all tests passed');
```

**Approach:** Pattern: hash map of "what I have seen". Brute force (`receiptPairBrute`): try every pair, O(n²) time, O(1) space. The map version looks up the **complement** `target - price` in O(1), trading O(n) space for time. It checks for the complement before storing the current price, so a position is never paired with itself. The last loop compares both functions on sample inputs.

**Dry run:** `[3, 2, 4]`, target 6.

| j | price | need | seen before? | action |
|---|---|---|---|---|
| 0 | 3 | 3 | no (map is empty) | store 3 at 0 |
| 1 | 2 | 4 | no | store 2 at 1 |
| 2 | 4 | 2 | yes, at 1 | return `[1, 2]` |

**Time complexity:** O(n), `n` the number of prices (the brute force is O(n²)).

**Space complexity:** O(n) auxiliary for the map.

**Edge cases:** the same price twice (`[3, 3]`), a single price, no pair.

**Additional test:** `([3, 3], 6)` gives `[0, 1]` (also asserted above).

### Solution 31: Everything Else Multiplied

```js
const assert = require('node:assert/strict');

function productsAroundEach(numbers) {
  const result = new Array(numbers.length).fill(1);
  let before = 1;
  for (let index = 0; index < numbers.length; index += 1) {
    result[index] = before; // product of everything to the left
    before *= numbers[index];
  }
  let after = 1;
  for (let index = numbers.length - 1; index >= 0; index -= 1) {
    result[index] *= after; // times everything to the right
    after *= numbers[index];
  }
  return result;
}

assert.deepEqual(productsAroundEach([1, 2, 3, 4]), [24, 12, 8, 6]);
assert.deepEqual(productsAroundEach([2, 0, 3]), [0, 6, 0]);
assert.deepEqual(productsAroundEach([]), []);
assert.deepEqual(productsAroundEach([0, 0, 5]), [0, 0, 0]); // additional test: two zeros
assert.deepEqual(productsAroundEach([7]), [1]);
console.log('Solution 31: all tests passed');
```

**Approach:** Pattern: prefix and suffix products. Brute force: for each position multiply all others, O(n²). Division by the total fails with zeros. Instead the answer at `i` is (product left of `i`) times (product right of `i`). The first pass stores left products in the output; the second multiplies in the right products with one running variable, so only the output array is extra.

**Dry run:** `[1, 2, 3, 4]`.

| Step | result |
|---|---|
| after left pass | `[1, 1, 2, 6]` |
| index 3: `6 * 1`, after becomes 4 | `[1, 1, 2, 6]` |
| index 2: `2 * 4`, after becomes 12 | `[1, 1, 8, 6]` |
| index 1: `1 * 12`, after becomes 24 | `[1, 12, 8, 6]` |
| index 0: `1 * 24` | `[24, 12, 8, 6]` |

**Time complexity:** O(n), `n` the array length.

**Space complexity:** O(1) auxiliary; O(n) for the output.

**Edge cases:** empty array; one number gives `[1]` (empty product); two or more zeros make everything `0`. With negative numbers, `negative * 0` is `-0`, which is why the problem keeps numbers non-negative.

**Additional test:** `[0, 0, 5]` gives `[0, 0, 0]` (also asserted above).

### Solution 32: Arrange for the Largest Number

```js
const assert = require('node:assert/strict');

function largestJoined(numbers) {
  const pieces = numbers.map((number) => String(number));
  pieces.sort((x, y) => {
    if (x + y > y + x) {
      return -1;
    }
    if (x + y < y + x) {
      return 1;
    }
    return 0;
  });
  return pieces[0] === '0' ? '0' : pieces.join('');
}

assert.equal(largestJoined([3, 30, 34, 5, 9]), '9534330');
assert.equal(largestJoined([0, 0]), '0');
assert.equal(largestJoined([10, 2]), '210');
assert.equal(largestJoined([824, 8247]), '8248247'); // additional test
assert.equal(largestJoined([7]), '7');
console.log('Solution 32: all tests passed');
```

**Approach:** Pattern: sort with a custom comparator. Brute force: try every order of the numbers and keep the largest join: `n!` orders. For two pieces `x` and `y`, `x` should go first when `x + y` is larger than `y + x` as text (same length, so text order equals number order). That pairwise rule is consistent, so a sort places everything correctly. If the biggest piece is `'0'`, all are zeros.

**Dry run:** the order of `3`, `30`, `34`.

| pair | `x + y` | `y + x` | result |
|---|---|---|---|
| 3, 30 | 330 | 303 | 3 first |
| 34, 3 | 343 | 334 | 34 first |
| 34, 30 | 3430 | 3034 | 34 first |

The final order is `34, 3, 30`, joined as `34330`.

**Time complexity:** O(n log n) comparisons, each costing the length of the pieces.

**Space complexity:** O(n) for the string pieces.

**Edge cases:** all zeros (`'0'`, not `'00'`); one number; pieces where one is the start of another (`824` and `8247`).

**Additional test:** `[824, 8247]` gives `'8248247'` (also asserted above).

### Solution 33: Best Total of a Stretch

```js
const assert = require('node:assert/strict');

function bestStretchTotal(numbers) {
  let endingHere = numbers[0];
  let best = numbers[0];
  for (let index = 1; index < numbers.length; index += 1) {
    endingHere = Math.max(numbers[index], endingHere + numbers[index]);
    best = Math.max(best, endingHere);
  }
  return best;
}

assert.equal(bestStretchTotal([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6);
assert.equal(bestStretchTotal([-3, -1, -2]), -1);
assert.equal(bestStretchTotal([5]), 5);
assert.equal(bestStretchTotal([2, -5, 3]), 3); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** Pattern: running best that ends here (a greedy choice per position). Brute force: sum every stretch with a running sum from each start, O(n²). A window with a "total at most" rule fails with negatives, but this question has a direct recurrence: the best stretch ending at `i` is either `numbers[i]` alone or the best stretch ending at `i - 1` extended by `numbers[i]`. A negative running total is never worth carrying forward.

**Dry run:** `[-2, 1, -3, 4, -1, 2, 1, -5, 4]`.

| number | endingHere | best |
|---|---|---|
| -2 (start) | -2 | -2 |
| 1 | max(1, -1) = 1 | 1 |
| -3 | max(-3, -2) = -2 | 1 |
| 4 | max(4, 2) = 4 | 4 |
| -1 | max(-1, 3) = 3 | 4 |
| 2, 1 | 5, then 6 | 6 |

The later numbers `-5` and `4` leave `best` at 6.

**Time complexity:** O(n), `n` the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** all negative numbers (the largest single number), one element, a positive number after a very negative prefix.

**Additional test:** `[2, -5, 3]` gives `3` (also asserted above).

### Solution 34: Which Version Is Newer

```js
const assert = require('node:assert/strict');

function compareVersions(a, b) {
  const left = a.split('.');
  const right = b.split('.');
  const fields = Math.max(left.length, right.length);
  for (let index = 0; index < fields; index += 1) {
    const leftNumber = index < left.length ? Number(left[index]) : 0;
    const rightNumber = index < right.length ? Number(right[index]) : 0;
    if (leftNumber > rightNumber) {
      return 1;
    }
    if (leftNumber < rightNumber) {
      return -1;
    }
  }
  return 0;
}

assert.equal(compareVersions('1.2.10', '1.2.9'), 1);
assert.equal(compareVersions('1.0', '1'), 0);
assert.equal(compareVersions('0.9', '1.0.1'), -1);
assert.equal(compareVersions('1.0.0.1', '1'), 1); // additional test: extra non-zero field
assert.equal(compareVersions('2', '10'), -1);
console.log('Solution 34: all tests passed');
```

**Approach:** Pattern: parse, then compare field by field. Brute force: compare the two texts directly, which is wrong because `'1.2.10' < '1.2.9'` as text. Converting each field with `Number` fixes that, and treating a missing field as `0` makes `1.0` equal `1`. The first different field decides.

**Dry run:** `compareVersions('0.9', '1.0.1')`.

| index | left field | right field | result |
|---|---|---|---|
| 0 | 0 | 1 | `0 < 1`, return `-1` |

For `('1.2.10', '1.2.9')` the fields 1 and 2 tie and at index 2 `10 > 9` returns `1`.

**Time complexity:** O(n + m), the lengths of the two texts.

**Space complexity:** O(n + m) for the split arrays.

**Edge cases:** different field counts, trailing zero fields, multi-digit fields.

**Additional test:** `('1.0.0.1', '1')` gives `1` (also asserted above).

### Solution 35: Can the Letters Build the Note

```js
const assert = require('node:assert/strict');

function canBuildNote(note, magazine) {
  const available = new Map();
  for (const letter of magazine) {
    available.set(letter, (available.get(letter) || 0) + 1);
  }
  for (const letter of note) {
    const left = available.get(letter) || 0;
    if (left === 0) {
      return false;
    }
    available.set(letter, left - 1);
  }
  return true;
}

assert.equal(canBuildNote('aab', 'baa'), true);
assert.equal(canBuildNote('aa', 'ab'), false);
assert.equal(canBuildNote('', 'x'), true);
assert.equal(canBuildNote('A', 'a'), false); // additional test: case matters
assert.equal(canBuildNote('a', ''), false);
console.log('Solution 35: all tests passed');
```

**Approach:** Pattern: a frequency map used as a stock of letters. Brute force: for each note letter, search the magazine for an unused copy, O(n * m). The map stores how many copies of each letter remain; taking one is a lookup and a subtraction. We can stop at the first letter that runs out.

**Dry run:** `canBuildNote('aa', 'ab')`.

| Step | available | action |
|---|---|---|
| count magazine | a:1, b:1 | |
| note letter `a` | a: 1 | take it, a:0 |
| note letter `a` | a: 0 | return `false` |

**Time complexity:** O(n + m), note length `n` and magazine length `m`.

**Space complexity:** O(k) for `k` different magazine letters.

**Edge cases:** an empty note is always buildable; an empty magazine builds only an empty note; capitals differ.

**Additional test:** `canBuildNote('A', 'a')` is `false` (also asserted above).

### Solution 36: Sort Letters by Frequency

```js
const assert = require('node:assert/strict');

function sortByFrequency(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) || 0) + 1);
  }
  const entries = [...counts];
  entries.sort((x, y) => y[1] - x[1]); // stable: equal counts keep first-seen order
  let result = '';
  for (const [letter, count] of entries) {
    result += letter.repeat(count);
  }
  return result;
}

assert.equal(sortByFrequency('tree'), 'eetr');
assert.equal(sortByFrequency('cccaaa'), 'cccaaa');
assert.equal(sortByFrequency(''), '');
assert.equal(sortByFrequency('Aabb'), 'bbAa'); // additional test: A and a are different letters
console.log('Solution 36: all tests passed');
```

**Approach:** Pattern: count, then sort by a rule. Brute force: repeatedly scan for the most frequent remaining letter, O(k * n). Counting gives each letter's total, sorting the `k` entries by count orders them, and `repeat` rebuilds the text. The `Map` lists letters in first-seen order and `sort` is stable, so ties keep that order.

**Dry run:** `'tree'`.

| Step | value |
|---|---|
| counts | t:1, r:1, e:2 |
| entries sorted by count (stable) | e:2, t:1, r:1 |
| rebuilt | `ee` + `t` + `r` = `eetr` |

**Time complexity:** O(n + k log k), `n` the text length, `k` the number of different letters.

**Space complexity:** O(n) for the result, O(k) for the entries.

**Edge cases:** empty text; all counts equal (text order kept); case differences.

**Additional test:** `'Aabb'` gives `'bbAa'` (also asserted above).

### Solution 37: Evaluate a Postfix Expression

```js
const assert = require('node:assert/strict');

function evalPostfix(tokens) {
  const stack = [];
  for (const token of tokens) {
    if (token === '+' || token === '-' || token === '*' || token === '/') {
      const right = stack.pop();
      const left = stack.pop();
      if (token === '+') {
        stack.push(left + right);
      } else if (token === '-') {
        stack.push(left - right);
      } else if (token === '*') {
        stack.push(left * right);
      } else {
        stack.push(Math.trunc(left / right));
      }
    } else {
      stack.push(Number(token));
    }
  }
  return stack[0];
}

assert.equal(evalPostfix(['2', '1', '+', '3', '*']), 9);
assert.equal(evalPostfix(['4', '13', '5', '/', '+']), 6);
assert.equal(evalPostfix(['7']), 7);
assert.equal(evalPostfix(['3', '10', '-']), -7); // additional test: operand order
assert.equal(evalPostfix(['9', '2', '/']), 4);
console.log('Solution 37: all tests passed');
```

**Approach:** Pattern: stack of operands. Brute force: convert to ordinary notation with brackets first, which needs a parser. Postfix needs none: numbers wait on the stack, and an operator takes the two most recent. The first pop is the right operand, so `3 10 -` is `3 - 10`, not `10 - 3`.

**Dry run:** `['4', '13', '5', '/', '+']`.

| token | action | stack |
|---|---|---|
| 4 | push | `4` |
| 13 | push | `4 13` |
| 5 | push | `4 13 5` |
| / | right 5, left 13, push trunc(2.6) = 2 | `4 2` |
| + | right 2, left 4, push 6 | `6` |

**Time complexity:** O(n), `n` the number of tokens.

**Space complexity:** O(n) auxiliary for the stack.

**Edge cases:** one number; subtraction order; division truncating toward zero (`Math.trunc(-1 / 5)` gives `-0`, which behaves like `0` in later sums).

**Additional test:** `['3', '10', '-']` gives `-7` (also asserted above).

### Solution 38: Search a Rotated Row

```js
const assert = require('node:assert/strict');

function searchRotated(numbers, target) {
  let lo = 0;
  let hi = numbers.length - 1;
  while (lo <= hi) {
    const mid = Math.floor((lo + hi) / 2);
    if (numbers[mid] === target) {
      return mid;
    }
    if (numbers[lo] <= numbers[mid]) {
      if (numbers[lo] <= target && target < numbers[mid]) {
        hi = mid - 1;
      } else {
        lo = mid + 1;
      }
    } else if (numbers[mid] < target && target <= numbers[hi]) {
      lo = mid + 1;
    } else {
      hi = mid - 1;
    }
  }
  return -1;
}

assert.equal(searchRotated([4, 5, 6, 7, 0, 1, 2], 0), 4);
assert.equal(searchRotated([4, 5, 6, 7, 0, 1, 2], 3), -1);
assert.equal(searchRotated([1], 0), -1);
assert.equal(searchRotated([3, 1], 1), 1); // additional test
assert.equal(searchRotated([], 5), -1);
console.log('Solution 38: all tests passed');
```

**Approach:** Pattern: binary search on a rotated row. Brute force: a linear scan, O(n). After splitting at `mid`, one half is always in normal order. If `target` falls inside the sorted half's range we search it, otherwise the other half. Discarding half each time gives O(log n).

**Dry run:** `[4, 5, 6, 7, 0, 1, 2]`, target 0.

| lo | hi | mid | `numbers[mid]` | sorted half | move |
|---|---|---|---|---|---|
| 0 | 6 | 3 | 7 | left (4 <= 7) | 0 is not in [4, 7), so lo = 4 |
| 4 | 6 | 5 | 1 | left (0 <= 1) | 0 is in [0, 1), so hi = 4 |
| 4 | 4 | 4 | 0 | | found, return 4 |

**Time complexity:** O(log n), `n` the array length.

**Space complexity:** O(1) auxiliary.

**Edge cases:** empty array; one element; target at either end; values must be distinct.

**Additional test:** `([3, 1], 1)` gives `1` (also asserted above).

### Solution 39: Roman Numerals to Number

```js
const assert = require('node:assert/strict');

function romanToNumber(text) {
  const values = { I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 };
  let total = 0;
  for (let index = 0; index < text.length; index += 1) {
    const value = values[text[index]];
    const next = index + 1 < text.length ? values[text[index + 1]] : 0;
    if (value < next) {
      total -= value;
    } else {
      total += value;
    }
  }
  return total;
}

assert.equal(romanToNumber('LVIII'), 58);
assert.equal(romanToNumber('MCMXCIV'), 1994);
assert.equal(romanToNumber('IV'), 4);
assert.equal(romanToNumber('III'), 3); // additional test
assert.equal(romanToNumber('MMMCMXCIX'), 3999);
console.log('Solution 39: all tests passed');
```

**Approach:** Pattern: lookup table plus a one-letter look-ahead. Brute force: list every special pair (`IV`, `IX`, `XL`, ...) and match them first, which is long and easy to get wrong. The single rule "a smaller letter before a larger one is subtracted" covers all of them, because only the letter in front of a bigger one is ever negative.

**Dry run:** `'XIV'`.

| letter | value | next | action | total |
|---|---|---|---|---|
| X | 10 | 1 | add | 10 |
| I | 1 | 5 | 1 < 5, subtract | 9 |
| V | 5 | none (0) | add | 14 |

**Time complexity:** O(n), `n` the numeral length.

**Space complexity:** O(1) auxiliary (a table of 7 entries).

**Edge cases:** a single letter; the last letter has no next; repeated letters (`III`).

**Additional test:** `'MMMCMXCIX'` gives `3999`, the largest valid numeral (also asserted above), and `'III'` gives `3`.

### Solution 40: Binary Sum of Two Long Texts

```js
const assert = require('node:assert/strict');

function addBinaryTexts(a, b) {
  let i = a.length - 1;
  let j = b.length - 1;
  let carry = 0;
  const digits = [];
  while (i >= 0 || j >= 0 || carry > 0) {
    let sum = carry;
    if (i >= 0) {
      sum += Number(a[i]);
      i -= 1;
    }
    if (j >= 0) {
      sum += Number(b[j]);
      j -= 1;
    }
    digits.push(sum % 2);
    carry = Math.floor(sum / 2);
  }
  let result = '';
  for (let index = digits.length - 1; index >= 0; index -= 1) {
    result += digits[index];
  }
  return result;
}

assert.equal(addBinaryTexts('11', '1'), '100');
assert.equal(addBinaryTexts('1010', '1011'), '10101');
assert.equal(addBinaryTexts('0', '0'), '0');
assert.equal(addBinaryTexts('1', '1111'), '10000'); // additional test: carry runs to a new digit
console.log('Solution 40: all tests passed');
```

**Approach:** Pattern: carry on strings with two readers. Brute force: convert both texts with `parseInt`, add and convert back, which fails when the texts are longer than a number can hold exactly. Two indexes read from the right, `sum` collects a carry and two digits (a missing digit counts as 0), the low bit is stored and the high bit becomes the next carry. The loop also runs while a carry remains, which creates the extra leading digit.

**Dry run:** `addBinaryTexts('11', '1')`.

| i | j | carry before | sum | digit stored | carry after |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 + 1 = 2 | 0 | 1 |
| 0 | -1 | 1 | 1 + 1 = 2 | 0 | 1 |
| -1 | -1 | 1 | 1 | 1 | 0 |

Digits stored `0, 0, 1`, read backwards: `100`.

**Time complexity:** O(max(n, m)) for the two text lengths.

**Space complexity:** O(max(n, m)) for the digits and the result.

**Edge cases:** `'0' + '0'` gives `'0'`; strings of different lengths; a final carry.

**Additional test:** `('1', '1111')` gives `'10000'` (also asserted above).

### Solution 41: Next Bigger Arrangement

```js
const assert = require('node:assert/strict');

function reverseFrom(items, start) {
  let left = start;
  let right = items.length - 1;
  while (left < right) {
    const held = items[left];
    items[left] = items[right];
    items[right] = held;
    left += 1;
    right -= 1;
  }
}

function nextBiggerArrangement(numbers) {
  const result = numbers.slice();
  let pivot = result.length - 2;
  while (pivot >= 0 && result[pivot] >= result[pivot + 1]) {
    pivot -= 1;
  }
  if (pivot >= 0) {
    let swapWith = result.length - 1;
    while (result[swapWith] <= result[pivot]) {
      swapWith -= 1;
    }
    const held = result[pivot];
    result[pivot] = result[swapWith];
    result[swapWith] = held;
  }
  reverseFrom(result, pivot + 1);
  return result;
}

assert.deepEqual(nextBiggerArrangement([1, 2, 3]), [1, 3, 2]);
assert.deepEqual(nextBiggerArrangement([3, 2, 1]), [1, 2, 3]);
assert.deepEqual(nextBiggerArrangement([1, 3, 2]), [2, 1, 3]);
assert.deepEqual(nextBiggerArrangement([1, 1, 5]), [1, 5, 1]); // additional test: repeats
assert.deepEqual(nextBiggerArrangement([]), []);
assert.deepEqual(nextBiggerArrangement([4]), [4]);
console.log('Solution 41: all tests passed');
```

**Approach:** Pattern: scan from the right, swap, reverse. Brute force: list every arrangement in order and pick the one after the input: `n!` arrangements. The tail after the pivot is in descending order (the largest it can be), so to move to the next arrangement we raise the pivot slightly, swapping it with the smallest larger number on its right, and then reset the tail to its smallest (ascending) form by reversing it. With no pivot the whole array is descending and reversing it gives the first arrangement.

**Dry run:** `[1, 3, 2]`.

| Step | array | note |
|---|---|---|
| start | `[1, 3, 2]` | |
| find pivot | | index 1: `3 >= 2` keep moving; index 0: `1 < 3`, pivot = 0 |
| find swap partner | | from the right, `2 > 1`, so index 2 |
| swap | `[2, 3, 1]` | |
| reverse after the pivot | `[2, 1, 3]` | tail `3, 1` becomes `1, 3` |

**Time complexity:** O(n), `n` the array length.

**Space complexity:** O(n) for the copy; O(1) otherwise.

**Edge cases:** an empty or one-element array; a fully descending array wraps to ascending; repeated values (the `>=` and `<=` comparisons skip equals).

**Additional test:** `[1, 1, 5]` gives `[1, 5, 1]` (also asserted above).

### Solution 42: Names Above a Third

```js
const assert = require('node:assert/strict');

function aboveAThird(values) {
  let candidateA = null;
  let candidateB = null;
  let countA = 0;
  let countB = 0;
  for (const value of values) {
    if (value === candidateA) {
      countA += 1;
    } else if (value === candidateB) {
      countB += 1;
    } else if (countA === 0) {
      candidateA = value;
      countA = 1;
    } else if (countB === 0) {
      candidateB = value;
      countB = 1;
    } else {
      countA -= 1;
      countB -= 1;
    }
  }
  const winners = [];
  for (const candidate of [candidateA, candidateB]) {
    if (candidate === null) {
      continue;
    }
    let howMany = 0;
    for (const value of values) {
      if (value === candidate) {
        howMany += 1;
      }
    }
    if (howMany > values.length / 3) {
      winners.push(candidate);
    }
  }
  return winners.sort((a, b) => a - b);
}

assert.deepEqual(aboveAThird([1, 1, 1, 3, 3, 2, 2, 2]), [1, 2]);
assert.deepEqual(aboveAThird([1, 2, 3, 4]), []);
assert.deepEqual(aboveAThird([]), []);
assert.deepEqual(aboveAThird([3, 2, 3]), [3]); // additional test
assert.deepEqual(aboveAThird([1]), [1]);
console.log('Solution 42: all tests passed');
```

**Approach:** Pattern: voting extended to two candidates. Brute force: count every value with a `Map` (O(n) time, O(n) space) or by scanning for each value (O(n²)). At most two values can exceed a third, so we keep two candidates. A third different value cancels one vote from each, and groups of three different values cancel completely, which cannot remove a true winner. As with plain voting, the candidates are only suspects: a counting pass confirms them.

**Dry run:** `[1, 1, 1, 3, 3, 2, 2, 2]`.

| value | action | A (count) | B (count) |
|---|---|---|---|
| 1, 1, 1 | A takes 1, then two more votes | 1 (3) | none (0) |
| 3 | B takes 3 | 1 (3) | 3 (1) |
| 3 | matches B | 1 (3) | 3 (2) |
| 2 | different from both: subtract | 1 (2) | 3 (1) |
| 2 | subtract | 1 (1) | 3 (0) |
| 2 | B is at 0, so B takes 2 | 1 (1) | 2 (1) |

Real counts: `1` appears 3 times and `2` appears 3 times, both above `8 / 3`. Result `[1, 2]`.

**Time complexity:** O(n), `n` the array length (three passes).

**Space complexity:** O(1) auxiliary; the result holds at most two numbers.

**Edge cases:** an empty array; one value; four different values (candidates exist but fail the check).

**Additional test:** `[3, 2, 3]` gives `[3]` (also asserted above).

### Solution 43: Candy for Rated Children

```js
const assert = require('node:assert/strict');

function fewestCandies(ratings) {
  const candies = new Array(ratings.length).fill(1);
  for (let index = 1; index < ratings.length; index += 1) {
    if (ratings[index] > ratings[index - 1]) {
      candies[index] = candies[index - 1] + 1;
    }
  }
  for (let index = ratings.length - 2; index >= 0; index -= 1) {
    if (ratings[index] > ratings[index + 1]) {
      candies[index] = Math.max(candies[index], candies[index + 1] + 1);
    }
  }
  let total = 0;
  for (const amount of candies) {
    total += amount;
  }
  return total;
}

assert.equal(fewestCandies([1, 0, 2]), 5);
assert.equal(fewestCandies([1, 2, 2]), 4);
assert.equal(fewestCandies([]), 0);
assert.equal(fewestCandies([1, 3, 4, 5, 2]), 11); // additional test
assert.equal(fewestCandies([5]), 1);
console.log('Solution 43: all tests passed');
```

**Approach:** Pattern: greedy with two passes. Brute force: repeat "fix any child who breaks a rule" over the line until nothing changes, up to O(n²). The two neighbour rules are independent, so each gets its own pass. The left pass makes every child satisfy the left rule with the smallest amounts. The right pass raises a child only when needed, using `max` so the left rule stays true.

**Dry run:** `[1, 0, 2]`.

| Pass | index | action | candies |
|---|---|---|---|
| start | | all ones | `[1, 1, 1]` |
| left | 1 | 0 > 1 is false | `[1, 1, 1]` |
| left | 2 | 2 > 0, so 1 + 1 | `[1, 1, 2]` |
| right | 1 | 0 > 2 is false | `[1, 1, 2]` |
| right | 0 | 1 > 0, so max(1, 1 + 1) | `[2, 1, 2]` |

The total is 5.

**Time complexity:** O(n), `n` the number of children.

**Space complexity:** O(n) for the candies array.

**Edge cases:** an empty line gives `0`; equal ratings need no extra candy; a long rising run gives `1, 2, 3, ...`.

**Additional test:** `[1, 3, 4, 5, 2]` gives `11` (also asserted above).

### Solution 44: Remove Extra Brackets

```js
const assert = require('node:assert/strict');

function removeExtraBrackets(text) {
  const openIndexes = [];
  const removed = new Set();
  for (let index = 0; index < text.length; index += 1) {
    if (text[index] === '(') {
      openIndexes.push(index);
    } else if (text[index] === ')') {
      if (openIndexes.length === 0) {
        removed.add(index);
      } else {
        openIndexes.pop();
      }
    }
  }
  for (const index of openIndexes) {
    removed.add(index);
  }
  let result = '';
  for (let index = 0; index < text.length; index += 1) {
    if (!removed.has(index)) {
      result += text[index];
    }
  }
  return result;
}

assert.equal(removeExtraBrackets('a)b(c)d'), 'ab(c)d');
assert.equal(removeExtraBrackets('(a(b(c)d)'), 'a(b(c)d)');
assert.equal(removeExtraBrackets('))(('), '');
assert.equal(removeExtraBrackets('lee(t(c)o)de)'), 'lee(t(c)o)de'); // additional test
assert.equal(removeExtraBrackets(''), '');
console.log('Solution 44: all tests passed');
```

**Approach:** Pattern: stack of indexes, then rebuild. Brute force: try deleting every subset of brackets and keep the largest valid result: exponential. A `)` with no waiting `(` can never be matched, so it is deleted at once. Every `(` still on the stack at the end was never closed, so it is deleted too. These are exactly the unavoidable deletions, so their number is the minimum.

**Dry run:** `'(a(b(c)d)'`.

| index | char | action | stack | removed |
|---|---|---|---|---|
| 0 | `(` | push | `[0]` | |
| 2 | `(` | push | `[0, 2]` | |
| 4 | `(` | push | `[0, 2, 4]` | |
| 6 | `)` | pop | `[0, 2]` | |
| 8 | `)` | pop | `[0]` | |
| end | | leftover opener 0 | | `{0}` |

Skipping index 0 gives `a(b(c)d)`.

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(n) for the stack, the set and the result.

**Edge cases:** no brackets; only closers; only openers.

**Additional test:** `'lee(t(c)o)de)'` loses only its last `)` (also asserted above).

### Solution 45: Decode the Repeats

```js
const assert = require('node:assert/strict');

function decodeRepeats(text) {
  const stack = [];
  let current = '';
  let number = 0;
  for (const mark of text) {
    if (mark >= '0' && mark <= '9') {
      number = number * 10 + Number(mark);
    } else if (mark === '[') {
      stack.push([current, number]);
      current = '';
      number = 0;
    } else if (mark === ']') {
      const [previous, times] = stack.pop();
      current = previous + current.repeat(times);
    } else {
      current += mark;
    }
  }
  return current;
}

assert.equal(decodeRepeats('3[a]2[bc]'), 'aaabcbc');
assert.equal(decodeRepeats('2[a2[c]]'), 'accacc');
assert.equal(decodeRepeats('x10[y]'), 'xyyyyyyyyyy');
assert.equal(decodeRepeats('abc'), 'abc');
assert.equal(decodeRepeats('2[2[ab]c]'), 'ababcababc'); // additional test
console.log('Solution 45: all tests passed');
```

**Approach:** Pattern: stack of unfinished work. Brute force: find the innermost `k[...]`, expand it, and repeat, which rescans the text many times. The stack does it in one pass: at `[` the text built so far and the repeat count wait on the stack; at `]` the finished part is repeated and glued after the waiting text. Digits accumulate (`number * 10 + digit`) because a count may have several digits.

**Dry run:** `'2[a2[c]]'`.

| mark | action | current | stack |
|---|---|---|---|
| 2 | number = 2 | `` | |
| [ | push `['', 2]` | `` | `['', 2]` |
| a | append | `a` | |
| 2 | number = 2 | `a` | |
| [ | push `['a', 2]` | `` | `['', 2]`, `['a', 2]` |
| c | append | `c` | |
| ] | pop `['a', 2]`: `a` + `cc` | `acc` | `['', 2]` |
| ] | pop `['', 2]`: `` + `accacc` | `accacc` | empty |

**Time complexity:** O(n + d), `n` the encoded length and `d` the decoded length.

**Space complexity:** O(n + d) auxiliary.

**Edge cases:** no brackets; multi-digit counts; nesting.

**Additional test:** `'2[2[ab]c]'` gives `'ababcababc'` (also asserted above).

### Solution 46: Longest Valid Bracket Stretch

```js
const assert = require('node:assert/strict');

function longestValidBrackets(text) {
  const stack = [-1]; // base: the position just before the text
  let best = 0;
  for (let index = 0; index < text.length; index += 1) {
    if (text[index] === '(') {
      stack.push(index);
    } else {
      stack.pop();
      if (stack.length === 0) {
        stack.push(index); // this closer can never be matched: it is the new base
      } else {
        best = Math.max(best, index - stack[stack.length - 1]);
      }
    }
  }
  return best;
}

assert.equal(longestValidBrackets(')()())'), 4);
assert.equal(longestValidBrackets('(()'), 2);
assert.equal(longestValidBrackets(''), 0);
assert.equal(longestValidBrackets('()(())'), 6); // additional test
assert.equal(longestValidBrackets('))(('), 0);
console.log('Solution 46: all tests passed');
```

**Approach:** Pattern: stack of indexes with a base. Brute force: check every substring for balance, O(n³) (or O(n²) with a counter). The stack always holds the indexes that cannot yet be part of a valid stretch. After a `)` matches, the entry below the top is the last position that breaks the stretch, so the valid stretch ending here has length `index - top`. An unmatched `)` empties the stack and becomes the new base.

**Dry run:** `')()())'`.

| index | char | stack after | best |
|---|---|---|---|
| 0 | `)` | pop -1, empty, push 0: `[0]` | 0 |
| 1 | `(` | `[0, 1]` | 0 |
| 2 | `)` | pop 1: `[0]`, length 2 - 0 | 2 |
| 3 | `(` | `[0, 3]` | 2 |
| 4 | `)` | pop 3: `[0]`, length 4 - 0 | 4 |
| 5 | `)` | pop 0, empty, push 5 | 4 |

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(n) auxiliary.

**Edge cases:** an empty text; no valid pair; a fully valid text (length `n`).

**Additional test:** `'()(())'` gives `6` (also asserted above).

### Solution 47: Does the Short Form Fit

```js
const assert = require('node:assert/strict');

function isDigit(character) {
  return character >= '0' && character <= '9';
}

function shortFormFits(word, abbreviation) {
  let wordIndex = 0;
  let index = 0;
  while (index < abbreviation.length) {
    if (isDigit(abbreviation[index])) {
      let skip = 0;
      while (index < abbreviation.length && isDigit(abbreviation[index])) {
        skip = skip * 10 + Number(abbreviation[index]);
        index += 1;
      }
      wordIndex += skip;
    } else {
      if (wordIndex >= word.length || word[wordIndex] !== abbreviation[index]) {
        return false;
      }
      wordIndex += 1;
      index += 1;
    }
  }
  return wordIndex === word.length;
}

assert.equal(shortFormFits('internationalization', 'i12iz4n'), true);
assert.equal(shortFormFits('apple', 'a2e'), false);
assert.equal(shortFormFits('apple', 'a3e'), true); // additional test
assert.equal(shortFormFits('a', '1'), true);
assert.equal(shortFormFits('abc', 'ab'), false);
console.log('Solution 47: all tests passed');
```

**Approach:** Pattern: two pointers over two texts. Brute force: expand the abbreviation into a pattern with wildcards and compare, which builds a long temporary string. Instead one index walks the word and one walks the abbreviation: a letter must match, a number moves the word index forward without comparing. Reading **all** consecutive digits matters (`12` is twelve, not one and two). At the end both must be exactly used up.

**Dry run:** `shortFormFits('apple', 'a3e')`.

| abbreviation char | wordIndex before | action | wordIndex after |
|---|---|---|---|
| `a` | 0 | `word[0]` is `a`, match | 1 |
| `3` | 1 | skip 3 | 4 |
| `e` | 4 | `word[4]` is `e`, match | 5 |

The word index equals the word length 5, so the result is `true`.

**Time complexity:** O(n + m), the lengths of the word and the abbreviation.

**Space complexity:** O(1) auxiliary.

**Edge cases:** a skip running past the word (the final length check fails); the abbreviation too short; a number alone.

**Additional test:** `('apple', 'a3e')` is `true` (also asserted above).

### Solution 48: Wrap Text at a Width

```js
const assert = require('node:assert/strict');

function wrapText(words, width) {
  const lines = [];
  let line = '';
  for (const word of words) {
    if (line === '') {
      line = word;
    } else if (line.length + 1 + word.length <= width) {
      line += ' ' + word;
    } else {
      lines.push(line);
      line = word;
    }
  }
  if (line !== '') {
    lines.push(line);
  }
  return lines;
}

assert.deepEqual(wrapText(['This', 'is', 'an', 'example', 'of', 'text'], 16), ['This is an', 'example of text']);
assert.deepEqual(wrapText(['aaa', 'bb', 'c'], 3), ['aaa', 'bb', 'c']);
assert.deepEqual(wrapText([], 10), []);
assert.deepEqual(wrapText(['a', 'b', 'c'], 5), ['a b c']); // additional test: exactly fits
assert.deepEqual(wrapText(['ab', 'cd'], 5), ['ab cd']);
console.log('Solution 48: all tests passed');
```

**Approach:** Pattern: greedy line filling. Brute force: try every way to split the words into lines and keep the first valid one, exponential. The greedy rule (put the next word on the current line if it fits) never needs undoing, because the problem asks for as many words per line as fit. The `+ 1` counts the separating space, which is only needed when the line already has a word.

**Dry run:** `['This', 'is', 'an', 'example', 'of', 'text']`, width 16.

| word | line before | fits? | line after / lines |
|---|---|---|---|
| This | empty | takes it | `This` |
| is | `This` | 4 + 1 + 2 = 7 | `This is` |
| an | `This is` | 7 + 1 + 2 = 10 | `This is an` |
| example | `This is an` | 10 + 1 + 7 = 18 > 16 | push; line `example` |
| of | `example` | 7 + 1 + 2 = 10 | `example of` |
| text | `example of` | 10 + 1 + 4 = 15 | `example of text` |

The last line is pushed after the loop.

**Time complexity:** O(total letters), since building each line copies its words.

**Space complexity:** O(total letters) for the output lines.

**Edge cases:** no words; a word exactly `width` long; a line that fits exactly.

**Additional test:** `['a', 'b', 'c']` with width 5 gives `['a b c']` (also asserted above).

### Solution 49: Zigzag Rows Text

```js
const assert = require('node:assert/strict');

function zigzagRows(text, rows) {
  if (rows === 1 || rows >= text.length) {
    return text;
  }
  const rowTexts = new Array(rows).fill('');
  let row = 0;
  let step = 1;
  for (const letter of text) {
    rowTexts[row] += letter;
    if (row === 0) {
      step = 1;
    } else if (row === rows - 1) {
      step = -1;
    }
    row += step;
  }
  return rowTexts.join('');
}

assert.equal(zigzagRows('PAYPALISHIRING', 3), 'PAHNAPLSIIGYIR');
assert.equal(zigzagRows('AB', 5), 'AB');
assert.equal(zigzagRows('ABC', 1), 'ABC');
assert.equal(zigzagRows('PAYPAL', 3), 'PAAPLY'); // additional test
assert.equal(zigzagRows('', 3), '');
console.log('Solution 49: all tests passed');
```

**Approach:** Pattern: simulate a bouncing index. Brute force: draw the zigzag in a two-dimensional grid and read it row by row, which wastes space on empty cells. Only the row of each letter matters: the row goes down to the last row, then up to the first, repeatedly. A `step` of `+1` or `-1` flips at the two ends. One row can not bounce, so that case returns early (`rows - 1` would be `0`).

**Dry run:** `zigzagRows('PAYPAL', 3)`.

| letter | row used | step after | rowTexts |
|---|---|---|---|
| P | 0 | 1 | `P`, ``, `` |
| A | 1 | 1 | `P`, `A`, `` |
| Y | 2 | -1 | `P`, `A`, `Y` |
| P | 1 | -1 | `P`, `AP`, `Y` |
| A | 0 | 1 | `PA`, `AP`, `Y` |
| L | 1 | 1 | `PA`, `APL`, `Y` |

Joined: `PAAPLY`.

**Time complexity:** O(n), `n` the text length.

**Space complexity:** O(n) for the rows.

**Edge cases:** one row; more rows than letters; an empty text.

**Additional test:** `('PAYPAL', 3)` gives `'PAAPLY'` (also asserted above).

### Solution 50: Find the First Disagreement

```js
const assert = require('node:assert/strict');

function firstDisagreement(fast, brute, cases) {
  for (const input of cases) {
    const fastResult = fast(input);
    const bruteResult = brute(input);
    if (JSON.stringify(fastResult) !== JSON.stringify(bruteResult)) {
      return { input, fast: fastResult, brute: bruteResult };
    }
  }
  return null;
}

function sumUpTo(n) {
  let total = 0;
  for (let value = 1; value <= n; value += 1) {
    total += value;
  }
  return total;
}

assert.equal(firstDisagreement((n) => (n * (n + 1)) / 2, sumUpTo, [0, 1, 5, 10]), null);
assert.deepEqual(firstDisagreement((n) => (n * n) / 2, sumUpTo, [0, 1, 5]), {
  input: 1,
  fast: 0.5,
  brute: 1,
});
assert.equal(firstDisagreement(() => 1, () => 1, []), null);
const sortedCopy = (list) => list.slice().sort((a, b) => a - b);
const wrongSort = (list) => list.slice().sort(); // forgets the comparator
assert.deepEqual(firstDisagreement(wrongSort, sortedCopy, [[1, 2], [10, 9, 1]]), {
  input: [10, 9, 1],
  fast: [1, 10, 9],
  brute: [1, 9, 10],
}); // additional test: it catches the sort comparator bug
console.log('Solution 50: all tests passed');
```

**Approach:** Pattern: differential testing. Brute force here is the reference: slow but easy to check by reading. Run both on many small inputs; the first disagreement is a ready-made failing test. Comparing with `JSON.stringify` makes arrays compare by content (the strict `===` on two arrays would compare identity). This is the safety net for every clever solution in this topic: write the slow one first, then trust the fast one only after they agree.

**Dry run:** `firstDisagreement((n) => n * n / 2, sumUpTo, [0, 1, 5])`.

| input | fast | brute | same? |
|---|---|---|---|
| 0 | 0 | 0 | yes |
| 1 | 0.5 | 1 | no, return `{ input: 1, fast: 0.5, brute: 1 }` |

**Time complexity:** O(c * (f + b)) for `c` cases and the running times `f` and `b` of the two functions.

**Space complexity:** O(1) auxiliary besides what the two functions use.

**Edge cases:** no cases returns `null`; results that are arrays; a bug that agrees on the first cases (here `n = 0`).

**Additional test:** the missing comparator in a sort is caught on `[10, 9, 1]` (also asserted above).
