# Mixed Array and String Interview Problems

> **Phase 8 · Topic 2 of 5 · Level 3 · Estimated time: 11 hours**
> **Prerequisites:** [Debugging and Reading Unfamiliar Code](../01-debugging-and-code-reading/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

In a real interview, or at a real job, nobody tells you "this is a sliding window problem". You get a sentence such as *"find the element that appears more than half the time"* and a blank editor. The earlier topics taught tools one at a time: hash maps, two pointers, windows, prefix sums, sorting, stacks, intervals, binary search, greedy. Each topic handed you a chapter title in advance. This topic removes the titles.

Arrays and strings are where almost every interview starts, because they need no setup and they hide many different ideas:

- **Text handling in products:** compressing a log line, checking that brackets in a formula match, finding a common prefix in file paths, comparing version numbers.
- **Data cleaning:** finding the value that dominates a column, the first item that appears only once, the numbers missing from a range.
- **Interview screens:** the problems in this topic (majority element, valid parentheses, rotate an array, longest palindromic substring, string compression) are some of the most frequently asked, and each can be solved in more than one way.

The new skill is not a new algorithm. It is **choosing**: reading the problem, naming the shape, writing a slow correct answer, then improving it and explaining your choice. Interviewers care about that process as much as about the final code.

## B. Prerequisites

You should already be comfortable with these ideas. Each links to the lesson that taught it.

- Reading code, tracing it and finding faults: [Debugging and Reading Unfamiliar Code](../01-debugging-and-code-reading/lesson.md).
- Arrays, strings, loops and functions: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md), [Strings and Character Processing](../../03-javascript-for-dsa/04-strings-and-character-processing/lesson.md).
- Counting with `Map` and `Set`: [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md), [Frequency Counters](../../03-javascript-for-dsa/07-frequency-counters/lesson.md), [Hash Map and Hash Set Techniques](../../07-problem-solving-patterns/01-hash-map-and-set-techniques/lesson.md).
- Sorting with a comparator: [Sorting Basics with sort() and Comparators](../../03-javascript-for-dsa/03-sorting-basics/lesson.md).
- Brute force versus optimised, and Big O: [Brute Force vs Optimized Solutions](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md), [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md).
- The patterns themselves: [Two Pointers](../../07-problem-solving-patterns/02-two-pointers/lesson.md), [Sliding Window](../../07-problem-solving-patterns/03-sliding-window/lesson.md), [Prefix Sums](../../07-problem-solving-patterns/04-prefix-sums/lesson.md).
- Stacks: [Stacks](../../05-data-structures/04-stacks/lesson.md). Binary search, greedy and intervals are used lightly: [Binary Search](../../06-searching-and-sorting/02-binary-search/lesson.md), [Greedy Algorithms](../../07-problem-solving-patterns/09-greedy-algorithms/lesson.md), [Intervals and Merging](../../07-problem-solving-patterns/14-intervals-and-merging/lesson.md).

## C. Explanation from zero

### C.1 The six-step interview method

Think of a doctor. A good doctor does not prescribe at once: they ask questions, look at a typical case, try the safe treatment first, then refine it, then check that it worked, and then explain it to the patient. A good problem solver follows the same order. We use six steps, and each has a purpose.

1. **Clarify.** Ask what the inputs can be: empty? negative numbers? upper and lower case? sorted? Can I change the input, or must I leave it alone? What should be returned when no answer exists? Interviewers leave gaps on purpose to see whether you ask.
2. **Examples.** Write two or three cases by hand: a typical one, an edge one (empty, one item, all equal), and one that could trick a wrong idea. Working them by hand also reveals the rule.
3. **Brute force.** Say the slowest correct idea out loud, even if you will not code it. "Try every pair." "Count each value by looping over the whole array." A correct slow answer is a safety net and a measuring stick.
4. **Optimise.** Ask what the brute force repeats or wastes, and which tool removes that waste (section C.3). Then compare costs with Big O: time and extra space, where `n` is the length of the input.
5. **Test.** Run your examples, then the edge cases, then a case that fails an almost-right version. Trace one input through the code by hand.
6. **Explain.** State the pattern you chose, why it is correct, and its time and space. One or two sentences.

The order matters. A student who jumps to step 4 often optimises a problem they have misread.

### C.2 Reading the clues

The wording of a problem points to a tool. Here is a recognition table. It is a set of **leads, not rules**: confirm with an example before you commit.

| Clue in the problem | Tool to consider | Why |
|---|---|---|
| "appears more than ...", "first that is unique", "group by", "have we seen it" | hash map or set (counts, lookups) | O(1) lookup replaces a second loop |
| "sorted", "pair", "palindrome", "from both ends", "in place" | two pointers | two positions that move with a reason |
| "contiguous", "subarray", "substring", "longest/shortest stretch" | sliding window | one state updated as the edges move |
| "sum of a range", "how many subarrays sum to ...", negatives allowed | prefix sums (with a map) | a running total answers range questions |
| "order does not matter", "closest", "overlap", "merge", "arrange" | sort first | sorting puts related items next to each other |
| "matching", "nested", "undo", "most recent unmatched" | stack | last in, first out |
| "overlap", "schedule", "ranges" | sort by start, then sweep | intervals topic |
| sorted or rotated sorted data, "find in O(log n)" | binary search | halve the search space |
| "maximum/minimum overall", each step has a clearly best local choice | greedy | a local choice that never needs undoing |
| "all pairs", "every substring", "centre of a palindrome" | brute force may be fine, or expand around each centre | try every start, but stop early |

Two cautions. First, the same problem often has several tools: **majority element** can be solved with a map, by sorting, or by voting (example 1). Second, a clue can mislead. "Subarray" with negative numbers and a sum target is not a window problem, because shrinking the window no longer lowers the sum. Check the assumptions that make a tool safe.

### C.3 From brute force to better: what to look for

A brute-force solution is usually slow for one of four reasons. Naming the reason points to the fix.

| What the brute force wastes | Typical fix | Costs |
|---|---|---|
| It **searches again** for something it could have remembered (a second loop to find a partner or a count) | hash map or set: store what you have seen | time drops from O(n²) to O(n), space grows to O(n) |
| It **recomputes** a total or a state for overlapping stretches | prefix sums, or a window that adds the new item and drops the old | O(n) time, O(1) or O(n) space |
| It **compares things in no order** | sort first, then use neighbours or two pointers | O(n log n) time |
| It **checks candidates that cannot win** | stop early (expand only while valid), greedy choice, binary search | often O(n) or O(log n) |

A fifth idea: **trade space for time, or time for space**. A hash map spends O(n) extra space to save time. The voting method for the majority element spends no extra space but needs a clever invariant. Interviewers often ask, "Can you do it with O(1) extra space?" Know both versions of the common problems.

### C.4 Stating complexity honestly

Say what `n` is ("`n` is the number of characters", "`n` is the number of words and `m` the longest word"). Separate **auxiliary space** (extra memory your function creates) from **total space** (including the input and the output). A function that returns a new array of length `n` uses O(n) output space even when its working variables are O(1). For lowercase letters a frequency `Map` holds at most 26 keys, so its auxiliary space is O(1); say so, and also say that in general it is O(d) for `d` different values.

A **sort** costs O(n log n) time. Real engines vary, so treat Big O as a growth guide, not a stopwatch.

## D. Syntax and rules

Nothing new in JavaScript is introduced here. These are the tools you will lean on, and the rules that prevent the usual traps.

- `text[index]` reads one character; `text.slice(start, end)` copies a stretch (end excluded). Strings are **immutable**: you cannot change `text[0]`. To build a result, collect pieces in an array and `join('')` at the end. Adding to a string inside a loop is fine for small inputs, and `join` is the habit to keep.
- `text.split('')` turns a string into an array of characters; `array.join('')` turns it back. `text.split(' ')` makes one item per space-separated piece, including empty pieces when spaces repeat. Filter out empty pieces or split carefully.
- `array.slice()` makes a **copy**. Call it before `sort()` or any change when the problem says "do not change the input", because `sort()` rearranges the array itself.
- `array.sort((a, b) => a - b)` sorts numbers ascending. **Without a comparator**, `sort()` compares items as text, so `[10, 9, 1]` becomes `[1, 10, 9]`.
- `new Map()` with `get`, `set`, `has`; `(map.get(key) || 0) + 1` is the usual counting line. Use `has` when `0` is a real stored value.
- An array used as a **stack**: `push` adds on top, `pop` removes the top, `stack[stack.length - 1]` reads the top without removing. Always check `stack.length > 0` before reading the top.
- **Expand around the centre** for palindromes: for each centre, move `left` down and `right` up while the characters match. A palindrome of odd length has a centre character (`left = right`); one of even length has a centre between two characters (`right = left + 1`). So there are `2n - 1` centres.
- **Reader and writer** for in-place edits: one index reads, another index writes behind it. The writer never overtakes the reader, so nothing is overwritten before it is read.
- **Modulo for rotation:** rotating right by `k` in an array of length `n` is the same as rotating by `k % n`. Without the `% n`, `k = n + 2` would walk past the end.
- **Write for the edge first:** guard empty input at the top of the function (`if (words.length === 0) return '';`) so the loops below never see an impossible case.

## E. Code examples

### Example 1: Majority element, two ways

**Problem.** An array `values` is given. Return the value that appears **more than half** of the time, or `null` if there is none. (Exactly half is not enough.)

**Plan.**

```text
Brute force: for each item, count it by scanning the whole array. O(n^2) time, O(1) space.
Hash map: count every value once; stop when a count passes n / 2. O(n) time, O(n) space.
Voting: keep a candidate and a vote counter. Same value: +1. Different value: -1.
        At 0 votes, take the current value as the new candidate.
        Different values cancel in pairs, so a true majority survives. Then verify it
        with one more count. O(n) time, O(1) space.
```

**Code.**

```js
function majorityByCounting(values) {
  const counts = new Map();
  for (const value of values) {
    const seen = (counts.get(value) || 0) + 1;
    counts.set(value, seen);
    if (seen > values.length / 2) {
      return value;
    }
  }
  return null;
}

function majorityByVoting(values) {
  let candidate = null;
  let votes = 0;
  for (const value of values) {
    if (votes === 0) {
      candidate = value;
    }
    votes += value === candidate ? 1 : -1;
  }
  let howMany = 0;
  for (const value of values) {
    if (value === candidate) {
      howMany += 1;
    }
  }
  return howMany > values.length / 2 ? candidate : null;
}

const ballots = [4, 7, 4, 4, 9, 4, 7, 4];
console.log(majorityByCounting(ballots), majorityByVoting(ballots));
console.log(majorityByCounting([1, 2, 3, 1]), majorityByVoting([1, 2, 3, 1]));
```

```output
4 4
null null
```

**Line by line.**

1. `counts.get(value) || 0` gives `0` the first time a value appears, so the first count is `1`.
2. `seen > values.length / 2` is the exact meaning of "more than half". With 8 ballots we need at least 5.
3. In the voting function `votes === 0` means all earlier items cancelled in pairs, so the next item is a fresh candidate.
4. `votes += value === candidate ? 1 : -1` adds a vote for the candidate or removes one when a different value arrives.
5. The second loop verifies. Voting alone would also name a candidate for `[1, 2, 3, 1]` (it ends with candidate `3`), even though no majority exists. This verification step is the most commonly forgotten line.
6. The result `null` for `[1, 2, 3, 1]` shows the "exactly half" edge case.

Which version do you show in an interview? Start with the map (it is quick to write and correct), say its space cost, and offer voting when asked for O(1) space. Sorting is a third option: the majority must occupy the middle slot of the sorted array (see `examples.js`).

### Example 2: Longest common prefix

**Problem.** Given a list of words, return the longest starting piece shared by all of them (the empty string when none).

**Plan.** Take the first word as the reference. Check column 0 in every word, then column 1, and so on. Stop at the first column where any word is too short or has a different letter. This **vertical scan** does at most (number of words × length of the shortest word) comparisons.

```js
function longestCommonPrefix(words) {
  if (words.length === 0) {
    return '';
  }
  const first = words[0];
  for (let column = 0; column < first.length; column += 1) {
    for (let row = 1; row < words.length; row += 1) {
      if (column === words[row].length || words[row][column] !== first[column]) {
        return first.slice(0, column);
      }
    }
  }
  return first;
}

console.log(JSON.stringify(longestCommonPrefix(['flower', 'flow', 'flight'])));
console.log(JSON.stringify(longestCommonPrefix(['dog', 'racecar'])));
console.log(JSON.stringify(longestCommonPrefix(['ab', 'ab', 'a'])));
```

```output
"fl"
""
"a"
```

**Line by line.**

1. The guard handles an empty list before the loops read `words[0]`.
2. The outer loop walks the columns of the reference word, so the answer can never be longer than `first`.
3. `column === words[row].length` catches a shorter word before we read past its end (reading past the end gives `undefined`, which would also differ, but naming the case is clearer).
4. `first.slice(0, column)` returns the letters before the failing column.
5. If every column survives, the whole first word is the prefix (`['solo']`).

A different valid idea is to sort the words and compare only the first and last: the most different pair sits at the two ends. It costs O(n log n) comparisons of words, so the vertical scan is usually better.

### Example 3: Longest palindromic substring by expanding around the centre

**Problem.** Return the longest piece of a text that reads the same forwards and backwards.

**Plan.** The brute force checks every substring: O(n²) substrings, each checked in O(n), so O(n³). Better: every palindrome has a centre. For each of the `2n - 1` centres, grow outwards while the two ends match, and remember the best. Each centre costs O(n) at most, so O(n²) total, with O(1) space. (A cleverer O(n) algorithm exists, but it is not expected here.)

```js
function longestPalindrome(text) {
  let bestStart = 0;
  let bestLength = 0;
  for (let centre = 0; centre < text.length; centre += 1) {
    for (const extra of [0, 1]) {
      let left = centre;
      let right = centre + extra;
      while (left >= 0 && right < text.length && text[left] === text[right]) {
        left -= 1;
        right += 1;
      }
      const length = right - left - 1;
      if (length > bestLength) {
        bestLength = length;
        bestStart = left + 1;
      }
    }
  }
  return text.slice(bestStart, bestStart + bestLength);
}

console.log(longestPalindrome('forgeeksskeegfor'));
console.log(longestPalindrome('abacdc'));
console.log(JSON.stringify(longestPalindrome('')));
```

```output
geeksskeeg
aba
""
```

**Line by line.**

1. `extra` of `0` starts at one character (odd length); `1` starts between two characters (even length).
2. The `while` loop is the expansion. The bounds checks come **first** so we never read outside the string.
3. When the loop stops, `left` and `right` have each stepped one place **too far**, onto the first mismatch or outside. So the palindrome is `left + 1` to `right - 1`, and its length is `right - left - 1`.
4. We store the start as `left + 1` and slice at the end, so no substring is copied until we know the winner.

### Example 4: Compress a character array in place

**Problem.** `chars` is an array of single characters. Replace each run of the same letter by the letter followed by the run length (the length is written only when it is 2 or more). Do it in place and return the new length.

**Plan.** Reader and writer. For each run, find where the run ends, write the letter, then write the digits of the run length, and jump the reader to the run end. The writer never passes the reader, because a run of length `r` is rewritten as at most `1 + digits(r)` characters, which is not longer than `r` when `r >= 2`, and exactly 1 when `r = 1`.

```js
function compressInPlace(chars) {
  let writeIndex = 0;
  let readIndex = 0;
  while (readIndex < chars.length) {
    const letter = chars[readIndex];
    let runEnd = readIndex;
    while (runEnd < chars.length && chars[runEnd] === letter) {
      runEnd += 1;
    }
    chars[writeIndex] = letter;
    writeIndex += 1;
    const runLength = runEnd - readIndex;
    if (runLength > 1) {
      for (const digit of String(runLength)) {
        chars[writeIndex] = digit;
        writeIndex += 1;
      }
    }
    readIndex = runEnd;
  }
  return writeIndex;
}

const letters = 'aabbbbbbbbbbbbc'.split('');
const newLength = compressInPlace(letters);
console.log(letters.slice(0, newLength).join('') + ' ' + newLength);
```

```output
a2b12c 6
```

**Line by line.**

1. `runEnd` scans forward to the first different letter, so `runEnd - readIndex` is the run length.
2. The letter is written first, then the digits one by one: `String(12)` loops over `'1'` and `'2'`.
3. `readIndex = runEnd` skips the whole run.
4. The return value tells the caller how many cells are meaningful. Cells after `newLength` still hold old data, which is why we `slice(0, newLength)` before printing.

## F. Manual dry runs

### Dry run 1: Voting on `[4, 7, 4, 4, 9, 4, 7, 4]`

| value | votes before | candidate after the check | votes after |
|---|---|---|---|
| 4 | 0 | 4 | 1 |
| 7 | 1 | 4 | 0 |
| 4 | 0 | 4 | 1 |
| 4 | 1 | 4 | 2 |
| 9 | 2 | 4 | 1 |
| 4 | 1 | 4 | 2 |
| 7 | 2 | 4 | 1 |
| 4 | 1 | 4 | 2 |

The candidate is `4`. The verification count finds five fours out of eight, and `5 > 4`, so `4` is returned.

### Dry run 2: Expanding around centres in `'abac'`

| centre | extra | start (left, right) | steps | stops at (left, right) | length | best so far |
|---|---|---|---|---|---|---|
| 0 | 0 | (0, 0) | `a`=`a`, then left is -1 | (-1, 1) | 1 | `a` |
| 0 | 1 | (0, 1) | `a`≠`b` | (0, 1) | 0 | `a` |
| 1 | 0 | (1, 1) | `b`=`b`; `a`=`a`; left is -1 | (-1, 3) | 3 | `aba` |
| 1 | 1 | (1, 2) | `b`≠`a` | (1, 2) | 0 | `aba` |
| 2 | 0 | (2, 2) | `a`=`a`; `b`≠`c` | (1, 3) | 1 | `aba` |
| 3 | 0 | (3, 3) | `c`=`c`; right is 4 | (2, 4) | 1 | `aba` |

The remaining even centres (1 and 2 with `extra` 1, and 3) all give length 0 or 1 at once, so they change nothing. The length formula `right - left - 1` gives `3 - (-1) - 1 = 3` for the winning row, and the start is `left + 1 = 0`. The answer is `'aba'`.

### Dry run 3: Vertical scan on `['flower', 'flow', 'flight']`

| column | letter of `first` | row 1 (`flow`) | row 2 (`flight`) | result |
|---|---|---|---|---|
| 0 | f | f | f | continue |
| 1 | l | l | l | continue |
| 2 | o | o | i, different | return `first.slice(0, 2)` = `fl` |

## G. Common mistakes

### Mistake 1: Jumping to code before clarifying

**What you see:** the code works on your examples and fails on the interviewer's: an empty array, upper-case letters, or "return -1 when nothing is found". **Why:** the problem had an unstated rule you never asked about. **Fix:** spend the first minute on the clarify step. Write the answers as comments above the function.

### Mistake 2: Trusting the voting candidate without verifying

**What you see:** without the check, a voting function for `[1, 2, 3, 1]` returns `3` instead of `null`. **Why:** the voting loop always ends with *some* candidate, even when no value has a majority. **Fix:** add the second counting loop and return the candidate only if its count is more than `n / 2`.

### Mistake 3: Sorting the caller's array

**What you see:** the caller's array is in a new order after your function returns, or a number sort gives `[1, 10, 9]`. **Why:** `sort()` changes the array in place, and without a comparator it compares text. **Fix:** copy first (`values.slice().sort((a, b) => a - b)`) when the input must stay unchanged, and always pass a comparator for numbers.

### Mistake 4: Off-by-one when expanding or slicing

**What you see:** a palindrome that is one character too long or too short, or `slice` returning one letter too few. **Why:** after a `while` expansion the pointers sit one step beyond the match, and `slice(start, end)` excludes `end`. **Fix:** write the length formula once (`right - left - 1`) and test an even-length and an odd-length palindrome.

### Mistake 5: Reading the top of an empty stack

**What you see:** `undefined` compared with a bracket, so a text such as `')'` is reported as balanced or crashes a later line. **Why:** `stack[stack.length - 1]` is `undefined` when the stack is empty, and `pop()` on an empty array also returns `undefined`. **Fix:** test `stack.length === 0` first, and treat that case as "no matching opener".

### Mistake 6: Optimising before you can state the brute force

**What you see:** a clever hash-map solution that quietly returns the wrong index, and no way to check it. **Why:** without a slow trusted answer you cannot test the clever one. **Fix:** write the brute force (it can be short) and compare the two on small inputs. Problem 50 asks you to build that comparison tool.

### Mistake 7: Using `||` where `0` is a real answer

**What you see:** `map.get(key) || fallback` replaces a stored `0` with the fallback. **Why:** `0` is falsy. **Fix:** use `map.has(key)` or `?? fallback`.

## H. Guided exercises

### Guided exercise 1: Name the tool

For each statement, name the main tool and the reason. (a) "Return the first letter of a text that appears only once." (b) "Decide whether a string of `(`, `[` and `{` is properly nested." (c) "Given a sorted array, find two values that add to a target."

<details><summary>Check your answer</summary>

(a) Hash map of counts, then a second pass in text order: the clue is "appears only once". (b) Stack: "nested" means the most recent unmatched opener must close first. (c) Two pointers from both ends: "sorted" and "pair" make each step discard one value safely.

</details>

### Guided exercise 2: Brute force first

Write the brute force for "does any value repeat in `values`", then say what it wastes and how to fix it. Give both complexities.

<details><summary>Check your answer</summary>

```js
function hasRepeatBrute(values) {
  for (let i = 0; i < values.length; i += 1) {
    for (let j = i + 1; j < values.length; j += 1) {
      if (values[i] === values[j]) {
        return true;
      }
    }
  }
  return false;
}
```

It searches the rest of the array again for each item: O(n²) time, O(1) space. A `Set` of values already seen answers "have I seen this?" in O(1), giving O(n) time and O(n) space. Sorting and comparing neighbours is a third choice: O(n log n) time.

</details>

### Guided exercise 3: Test the rotation

`rotateRight(items, k)` returns a new array turned right by `k` places. Write four test cases: typical, boundary, a trick for the modulo, and the empty array.

<details><summary>Check your answer</summary>

`rotateRight([1, 2, 3, 4, 5], 2)` gives `[4, 5, 1, 2, 3]`. `rotateRight([1, 2, 3], 0)` gives `[1, 2, 3]`. `rotateRight([1, 2, 3], 5)` gives `[2, 3, 1]` because `5 % 3` is `2`. `rotateRight([], 4)` gives `[]` (the function must not divide by zero length).

</details>

## I. Practice problems

Work through the [50 problems](./problems.md). Pacing: attempt 1 to 10 (one idea each), then re-read section G. Do 11 to 20 and re-read section C.2. For 21 to 40, always write the six-step notes (clarify, examples, brute force, optimise) as comments before coding. Attempt 41 to 50 last, and for each one say aloud which clue pointed to the tool.

## J. Mastery checklist

- [ ] I can follow the six-step method on a new problem and write my clarifying questions as comments.
- [ ] I can name two different approaches to the majority element problem and state the time and space of each.
- [ ] I can solve the longest common prefix problem and the longest palindromic substring problem without notes.
- [ ] I can write a brute-force solution for any problem in this topic and say what it wastes.
- [ ] I can choose between a hash map, sorting, two pointers and a stack for a new array or string problem, and explain the clue I used.
- [ ] I can compress a string or character array with a reader and a writer.
- [ ] I can state time, auxiliary space and total space for my own solution, saying what `n` is.
- [ ] I can write the edge cases (empty, one item, all equal, ties) before running a solution.

## K. Revision

### Recap

An interview problem does not name its pattern, so you follow six steps: clarify, examples, brute force, optimise, test, explain. Clues in the wording point to a tool: counts and lookups to a hash map, sorted pairs and palindromes to two pointers, stretches to a window, ranges to prefix sums, nesting to a stack. A brute force wastes searching, recomputing, order or hopeless candidates, and each waste has a standard fix. Always verify clever shortcuts such as voting, and state costs with `n` defined.

### Rules to remember

- Clarify before coding; write edge cases before running.
- Say the brute force first, then say what it wastes.
- A clue is a lead, not a rule: confirm with an example.
- Copy before sorting when the input must not change; give `sort` a comparator for numbers.
- Check a stack is non-empty before reading its top.
- After a palindrome expansion the pointers are one step too far: length is `right - left - 1`.
- Verify a voting candidate with a second count.
- State `n`, time, auxiliary space and total space.

### Self-test

1. Name the six steps of the interview method in order.

<details><summary>Answer</summary>

Clarify, examples, brute force, optimise, test, explain.

</details>

2. For "find the first character that appears only once in a string", which tool fits and what are the time and space?

<details><summary>Answer</summary>

A hash map of counts, then a second pass in text order to find the first count of 1. Time O(n), where `n` is the string length. Space O(k) for `k` different characters (O(1) for a fixed alphabet such as lowercase letters).

</details>

3. Why does the voting method for the majority element need a second pass?

<details><summary>Answer</summary>

The first pass always ends with a candidate, even when no value is held by more than half of the items. The second pass counts the candidate and confirms it passes `n / 2`.

</details>

4. How many centres must "expand around the centre" try for a string of length `n`, and why?

<details><summary>Answer</summary>

`2n - 1`: `n` single-character centres for odd palindromes and `n - 1` gaps between neighbouring characters for even palindromes. Each expansion costs up to O(n), so the total is O(n²).

</details>

5. A problem asks for the longest subarray with sum equal to `k`, and the numbers can be negative. Why is a sliding window the wrong tool, and what do you reach for?

<details><summary>Answer</summary>

A window needs adding an item to move the sum in one direction. With negatives, shrinking can raise the sum and growing can lower it, so no start position can be discarded safely. Prefix sums with a hash map of earliest positions handles it.

</details>

**Previous:** [Debugging and Reading Unfamiliar Code](../01-debugging-and-code-reading/lesson.md) · **Next:** [Mixed Data Structure Interview Problems](../03-data-structure-interview-problems/lesson.md)
