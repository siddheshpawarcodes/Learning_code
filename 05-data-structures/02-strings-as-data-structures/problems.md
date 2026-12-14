# Strings as Data Structures: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 5** · **Level 3**
> **Prerequisites:** [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md) and everything before it. Read the [Strings as Data Structures lesson](./lesson.md) first.
> **Run your code with:** `node your-file.js`

## Learning objectives

By the end of these 50 problems you will be able to:

- Treat a string as an immutable, indexed row of characters, and "change" it by building a new string or by editing an array of characters.
- Count the characters a loop of `+` or `slice` writes in the **copy model**, and replace it with pieces plus one `join`, a **StringBuilder**, or index arithmetic.
- Write the **naive substring search** from scratch, state its best and worst case, and adapt it (all matches, wildcards, whole words, replace).
- Test rotations, palindromes, anagrams and subsequences without building needless copies.
- Represent a string as **runs**, as shared prefixes, or as codes in a dictionary, and work on the compressed form.
- Tokenise text with a scanner that moves a position forward, and use string keys in a `Map` or object to look things up.
- Build small text data structures as classes (builder, anagram book, scanner) and compare strings by index instead of by copying.

## The concept in brief

A string is a row of characters numbered from `0`. Reading `text[i]` and `text.length` is O(1). A string never changes, so every operation that "changes" it builds a **new** string. In the **copy model**, creating a string of length L writes L characters, so a loop that appends one character at a time writes 1 + 2 + ... + n characters, which is O(n²). The fix is to collect pieces in an array and `join` once, or to walk with a number (an index) instead of cutting substrings.

```text
text:    a b c a b d       pattern: a b d
start 3:         a b d     compare letter by letter, stop at the first mismatch
cost of naive search: at most (n - m + 1) * m comparisons   (n = text length, m = pattern length)
```

Everything else in this topic is a careful way of reading a string: a palindrome compares mirrored positions, an anagram compares letter counts, a subsequence is one walk with a counter, runs are blocks of equal letters, and a tokenizer is a loop with a **position**.

## Syntax and important rules

```text
text.length, text[i]        O(1); text[length] is undefined
[...text]  /  array.join('')    string -> array of characters -> string
for (const char of text)    walks whole characters (an emoji is one)
text.slice(i, j)            a NEW string from i up to, not including, j
new Array(26).fill(0)       26 counters; slot = char.charCodeAt(0) - 97
```

1. **Strings never change.** `text[0] = 'x'` is ignored; build a new string.
2. **Copy model:** creating a string of length L writes L characters. Say which model you use when you state a cost, and say what `n` and `m` are.
3. **Do not build big output with `+=` or repeated `slice` in a loop.** Use an array and one `join`, a StringBuilder, or indexes.
4. **Naive search** tries starts `0` to `text.length - pattern.length` (use `<=`) and stops each try at the first mismatch.
5. **Test the empty string, a one-character string and unequal lengths** every time.
6. **When a problem is about the search, the count or the building itself, write the loop.** Do not call `indexOf`, `includes`, `replaceAll`, `repeat` or `split` to do the part you are practising, unless the problem says it is allowed.
7. **Compare arrays by content**, never with `===`.

## Worked examples

### Worked Example 1: The last place a pattern occurs

**Restate the task.** Given `text` and a `pattern` (possibly empty), return the start index of the **last** occurrence of `pattern` in `text`, or `-1` if there is none. Write the search yourself.

**Inputs and outputs.** Two strings in, one whole number out (`-1` for "not found").

**Solve it by hand first.** For `banana` and `ana`, the pattern can start at positions 0 to 3 (`6 - 3`). The first occurrence is at 1, and another is at 3. The **last** one is found fastest by sliding the ruler from the **right**: try start 3 first, and it matches at once. An empty pattern matches everywhere, so its last position is `text.length`. If the pattern is longer than the text, the first start to try is negative, so nothing is tried.

**Pseudocode.**

```text
for start from (text.length - pattern.length) down to 0:
    offset = 0
    while offset < pattern.length and text[start + offset] equals pattern[offset]:
        offset = offset + 1
    if offset equals pattern.length: return start
return -1
```

**Code, with its verified output.**

```js
function lastMatchIndex(text, pattern) {
  for (let start = text.length - pattern.length; start >= 0; start -= 1) {
    let offset = 0;
    while (offset < pattern.length && text[start + offset] === pattern[offset]) {
      offset += 1;
    }
    if (offset === pattern.length) {
      return start;
    }
  }
  return -1;
}

console.log(lastMatchIndex('banana', 'ana'));
console.log(lastMatchIndex('banana', 'xyz'));
console.log(lastMatchIndex('ab', 'abc'));
console.log(lastMatchIndex('aaa', ''));
```

```output
3
-1
-1
3
```

**Test.** A typical hit (`3`), a miss (`-1`), a pattern longer than the text (`-1`, the loop never starts) and the empty pattern (`3`, the end of the text). **Cost.** At most `(n - m + 1) * m` comparisons: O(n · m) time and O(1) extra space.

### Worked Example 2: Words joined with "and"

**Restate the task.** Turn an array of words into one sentence fragment: `['tea', 'milk', 'jam']` becomes `tea, milk and jam`.

**Inputs and outputs.** An array of strings in, one string out. Empty array gives `''`, one word gives that word, two words give `a and b`.

**Solve it by hand first.** Everything before the last word is joined with `', '`, then ` and `, then the last word. Using `join` once builds the front part without a loop of `+`. Zero and one word need their own answers, because there is no "last word after other words".

**Pseudocode.**

```text
if no words: return ''
if one word: return that word
front = all words except the last, joined with ', '
return front + ' and ' + last word
```

**Code, with its verified output.**

```js
function joinWithAnd(words) {
  if (words.length === 0) {
    return '';
  }
  if (words.length === 1) {
    return words[0];
  }
  const beforeLast = words.slice(0, words.length - 1);
  return beforeLast.join(', ') + ' and ' + words[words.length - 1];
}

console.log(joinWithAnd(['tea', 'milk', 'jam']));
console.log(joinWithAnd(['tea', 'milk']));
console.log(joinWithAnd(['tea']));
console.log(joinWithAnd([]) === '');
```

```output
tea, milk and jam
tea and milk
tea
true
```

**Test.** Three, two, one and zero words. **Cost.** O(total length of all words): one `join` and two `+` operations, however many words there are.

## How to use this file

1. **Set up.** Create `practice.js`, paste the starter code of one problem, and add `const assert = require('node:assert/strict');` at the top. Write the examples as `assert.equal(...)` lines before you code.
2. **Try first, on paper.** Write the text as a row of numbered boxes and run your idea by hand on the example, then on `''` and on a one-character string.
3. **Hints in order.** Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea or pseudocode, never the finished code.
4. **Cost problems** (8, 11, 15, 27, 33, 36) use the **copy model** from the lesson: creating a string of length L writes L characters. Real engines are faster in places, but the model is the rule of the course.
5. **Classes.** Problems 9, 10, 22, 23, 37 and 47 ask you to complete a `class`. The starter code already has the constructor. The class recap in section D of the lesson explains `constructor`, `this` and methods.
6. **Allowed tools.** Array methods, `Map`, `Set`, `sort` and `Object.hasOwn` are fine. Built-in string search and edit methods are not, in the problems about search, replace and counting.
7. **Compare with the solution** only after your version passes. Each solution is a complete program with a dry run and its complexity.

**Difficulty bands.** Problems 1-20 are Beginner, 21-30 Basic, 31-40 Intermediate, and 41-50 Medium.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Copy With One Change | Beginner | rebuilding a string by index |
| 2 | Units Versus Characters | Beginner | `length` counts code units, `for...of` counts characters |
| 3 | Edit Through an Array | Beginner | the array twin: spread, change, join |
| 4 | Equal by Hand | Beginner | comparing character by character with an early exit |
| 5 | Does the Pattern Match Here | Beginner | matching at one fixed position |
| 6 | First Match by Hand | Beginner | naive search over start positions |
| 7 | Every Starting Position | Beginner | collecting overlapping matches |
| 8 | Copies by Appending | Beginner | counting writes in the copy model |
| 9 | Start a StringBuilder | Beginner | pieces array, `append`, one `join` |
| 10 | Track the Builder Length | Beginner | keeping a running length |
| 11 | Copies by Slicing | Beginner | counting the writes of repeated `slice` |
| 12 | Reverse a Segment | Beginner | reversing part of a string through an array |
| 13 | Count Without Overlap | Beginner | skipping past each match |
| 14 | Fix the Missing Last Position | Beginner | off-by-one in the loop bound |
| 15 | Predict the Comparison Counts | Beginner | best and worst case of naive search |
| 16 | Substring, Subsequence or Neither | Beginner | contiguous versus in-order matching |
| 17 | Letter Count Slots | Beginner | a 26-slot counter array |
| 18 | Anagram by Counting | Beginner | add for one word, subtract for the other |
| 19 | Numbers in Text | Beginner | scanning runs of digits |
| 20 | Split Into Runs | Beginner | finding where each run ends |
| 21 | Rotation Offset | Basic | rotation test on the doubled text |
| 22 | Builder Undo | Basic | removing characters across pieces |
| 23 | Fix the Stale Cache | Basic | resetting a cache in every changing method |
| 24 | Replace All by Hand | Basic | search plus builder |
| 25 | Wildcard Search | Basic | naive search with a flexible pattern character |
| 26 | Whole Word Search | Basic | checking the characters around a match |
| 27 | Count the Slicing Palindrome Copies | Basic | hidden copies of recursive slicing |
| 28 | Palindrome Across Two Pieces | Basic | treating two strings as one virtual sequence |
| 29 | Subsequence Positions | Basic | greedy matching that records indexes |
| 30 | Runs Back to Text | Basic | expanding pairs with pieces and one `join` |
| 31 | Index Into Compressed Text | Intermediate | random access without expanding |
| 32 | Concatenate Run Lists | Intermediate | merging at the seam |
| 33 | Repeat by Doubling | Intermediate | fewer, bigger concatenations |
| 34 | Shortest Palindrome by Appending | Intermediate | the longest palindromic suffix |
| 35 | Smallest Rotation | Intermediate | trying every rotation |
| 36 | Build the Worst Case Text | Intermediate | designing inputs that maximise comparisons |
| 37 | Anagram Lookup Book | Intermediate | a canonical key in a `Map` |
| 38 | Tokenize an Expression | Intermediate | a scanner with several token kinds |
| 39 | Parse a Duration | Intermediate | tokens plus a unit table |
| 40 | Fill the Template | Intermediate | placeholders looked up by key |
| 41 | CSV Line With Quotes | Medium | a scanner with a quote state |
| 42 | Natural Order Compare | Medium | chunks of digits compared as numbers |
| 43 | Front Coding Sorted Words | Medium | shared-prefix compression and decoding |
| 44 | Word Dictionary Compression | Medium | string keys mapped to codes |
| 45 | Many Subsequence Queries | Medium | a next-occurrence table |
| 46 | A Suffix Array by Sorting | Medium | sorting suffixes by index comparison |
| 47 | A Peekable Scanner | Medium | a reusable scanner class |
| 48 | Longest Repeated Substring | Medium | brute force with a `Set` of substrings |
| 49 | One Edit Away | Medium | one pass with a single skip |
| 50 | Find the Changed Region | Medium | common prefix and suffix without overlap |

## Problems

### Problem 01: Copy With One Change

- **Difficulty:** Beginner
- **Concepts:** immutability, looping over indexes, building a new string
- **Problem description:** A string cannot be edited in place, so "changing" a letter really means building a new string. Return a copy of `text` in which the character at position `index` is replaced by `letter`. Build the copy with a loop over the indexes (no `slice`, no array). If `index` is not a valid position, the copy has nothing changed.
- **Input:** `text` (a string), `index` (a whole number, possibly out of range), `letter` (a one-character string).
- **Output:** The new string.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  copyWithChange('cat', 0, 'b')
  Output: 'bat'
  Input:  copyWithChange('cat', 5, 'x')
  Output: 'cat'
  ```

- **Explanation:** In the first call, position 0 is replaced and positions 1 and 2 are copied. In the second call, `5` never equals a position of `cat`, so every character is copied unchanged.
- **Hints:**
  - **Hint 1:** Start with an empty `result` and visit every index from `0` to `text.length - 1`.
  - **Hint 2:** At each index decide which character goes into the copy: the new letter or the old one.
  - **Hint 3:** Start with an empty result. Visit each index in turn: at the chosen index add the new letter, at every other index add the old character. Return the result.
- **Starter code:**

  ```js
  function copyWithChange(text, index, letter) {
    // TODO: build and return the new string with a loop over the indexes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Units Versus Characters

- **Difficulty:** Beginner
- **Concepts:** `length`, code units, `for...of`
- **Problem description:** `text.length` counts 16-bit **code units**. An ordinary letter is one unit, but an emoji is two, so `length` can be larger than the number of characters a person sees. Return both numbers: `units` (the `length`) and `characters` (how many whole characters a `for...of` loop hands out).
- **Input:** `text`: any string.
- **Output:** An object `{ units, characters }`.
- **Constraints:** `0 <= text.length <= 1000`. Use a `for...of` loop to count; do not use the spread `[...text]`.
- **Example:**

  ```text
  Input:  countUnitsAndCharacters('cat')
  Output: { units: 3, characters: 3 }
  Input:  countUnitsAndCharacters('a\u{1F600}b')
  Output: { units: 4, characters: 3 }
  ```

- **Explanation:** In the second call the middle character is an emoji written as an escape. It takes two code units, so `length` is 4, but it is one character, so the loop runs 3 times.
- **Hints:**
  - **Hint 1:** `for (const char of text)` runs once per whole character.
  - **Hint 2:** Keep a counter that goes up by one in every round of that loop.
  - **Hint 3:** Add one to a counter for every item the `for...of` loop hands out. The number of units is already `text.length`. Return both numbers in an object.
- **Starter code:**

  ```js
  function countUnitsAndCharacters(text) {
    // TODO: return { units, characters }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Edit Through an Array

- **Difficulty:** Beginner
- **Concepts:** the array twin of a string, spread, `join`
- **Problem description:** Strings cannot change, but arrays can. Swap the characters at positions `i` and `j` of `text` by turning the text into an array of characters, swapping two slots, and turning it back into a string. Return the new string and leave `text` alone.
- **Input:** `text` (a string), `i` and `j` (valid positions of `text`, possibly equal).
- **Output:** A new string with the two characters swapped.
- **Constraints:** `0 <= i, j < text.length`.
- **Example:**

  ```text
  Input:  swapLetters('cat', 0, 2)
  Output: 'tac'
  Input:  swapLetters('abc', 1, 1)
  Output: 'abc'
  ```

- **Explanation:** In the first call the `c` and the `t` trade places. In the second call both positions are the same slot, so nothing changes.
- **Hints:**
  - **Hint 1:** `[...text]` copies the characters into an array you are allowed to edit.
  - **Hint 2:** To swap two slots you need a temporary variable, otherwise the first value is overwritten.
  - **Hint 3:** Make an array of the characters. Remember the character in slot `i` in a temporary variable, copy slot `j` into slot `i`, then put the remembered character into slot `j`. Join the array back into a string.
- **Starter code:**

  ```js
  function swapLetters(text, i, j) {
    // TODO: swap through an array of characters and return a string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Equal by Hand

- **Difficulty:** Beginner
- **Concepts:** comparing strings, early exit
- **Problem description:** Decide whether two strings are equal by comparing them yourself, character by character. Do not compare the two whole strings with `===` (comparing single characters is fine). Stop as soon as the answer is known: strings of different lengths cannot be equal, and the first different character settles it.
- **Input:** `first` and `second`: strings.
- **Output:** `true` if they have the same length and the same character at every position, otherwise `false`.
- **Constraints:** `0 <= length <= 10000`.
- **Example:**

  ```text
  Input:  equalByHand('abc', 'abc')
  Output: true
  Input:  equalByHand('abc', 'abd')
  Output: false
  Input:  equalByHand('abc', 'ab')
  Output: false
  ```

- **Explanation:** The first pair matches at all 3 positions. The second pair differs at position 2. The third pair has different lengths, so no character needs to be looked at.
- **Hints:**
  - **Hint 1:** Two strings of different lengths can never be equal.
  - **Hint 2:** Loop over the indexes; one mismatch lets you `return false` at once.
  - **Hint 3:** If the lengths differ return `false`; for each index, if `first[i]` is not `second[i]` return `false`; after the loop return `true`.
- **Starter code:**

  ```js
  function equalByHand(first, second) {
    // TODO: compare lengths, then characters, stopping at the first difference
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Does the Pattern Match Here

- **Difficulty:** Beginner
- **Concepts:** matching at one position, bounds check
- **Problem description:** This is the building block of every substring search. Return `true` if `pattern` appears in `text` **starting exactly at index `position`**. If the pattern would run past the end of the text, the answer is `false` (check that before reading characters). An empty pattern matches at every position from `0` to `text.length`.
- **Input:** `text` and `pattern` (strings), `position` (a whole number `>= 0`).
- **Output:** `true` or `false`.
- **Constraints:** `0 <= text.length <= 10000`; `pattern` may be empty.
- **Example:**

  ```text
  Input:  matchesAt('banana', 'ana', 1)
  Output: true
  Input:  matchesAt('banana', 'ana', 2)
  Output: false
  Input:  matchesAt('banana', 'ana', 4)
  Output: false
  ```

- **Explanation:** From position 1 the text reads `ana`, so it matches. From position 2 it reads `nan`. From position 4 only two characters (`na`) are left, which is fewer than the three the pattern needs.
- **Hints:**
  - **Hint 1:** How many characters must exist from `position` onwards? Compare that with `pattern.length`.
  - **Hint 2:** Compare `text[position + offset]` with `pattern[offset]` for each `offset` in the pattern.
  - **Hint 3:** If `position + pattern.length` is more than `text.length` return `false`; for each `offset`, a mismatch returns `false`; if none occurs return `true`.
- **Starter code:**

  ```js
  function matchesAt(text, pattern, position) {
    // TODO: return true if pattern occurs in text starting at position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: First Match by Hand

- **Difficulty:** Beginner
- **Concepts:** naive substring search, start positions, inner comparison loop
- **Problem description:** Find where `pattern` first occurs inside `text` by sliding the pattern along the text one position at a time and comparing letter by letter. Return the start index of the first occurrence, or `-1` if there is none. Write the loops yourself: do not call `indexOf`, `includes` or `search`. An empty pattern is found at index `0`.
- **Input:** `text` and `pattern`: strings.
- **Output:** The first start index, or `-1`.
- **Constraints:** `0 <= text.length <= 10000`, `0 <= pattern.length <= 1000`.
- **Example:**

  ```text
  Input:  firstMatchIndex('banana', 'nan')
  Output: 2
  Input:  firstMatchIndex('banana', 'xyz')
  Output: -1
  Input:  firstMatchIndex('ab', 'abc')
  Output: -1
  ```

- **Explanation:** `nan` starts at index 2 of `banana`. `xyz` never matches. A pattern longer than the text has no start position where it fits.
- **Hints:**
  - **Hint 1:** What is the last start position where the pattern still fits inside the text?
  - **Hint 2:** For each start, compare `text[start + offset]` with `pattern[offset]` and stop at the first mismatch.
  - **Hint 3:** for `start` from `0` to `text.length - pattern.length`: `offset = 0`; while `offset < pattern.length` and the letters match, add one to `offset`; if `offset` equals `pattern.length` return `start`. After the loop return `-1`.
- **Starter code:**

  ```js
  function firstMatchIndex(text, pattern) {
    // TODO: try every start position and return the first match, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Every Starting Position

- **Difficulty:** Beginner
- **Concepts:** collecting all matches, overlapping matches
- **Problem description:** Return **every** index where `pattern` starts inside `text`, in increasing order. Matches may overlap: in `aaaa`, the pattern `aa` starts at 0, 1 and 2. Write the search loop yourself.
- **Input:** `text` (a string) and `pattern` (a non-empty string).
- **Output:** An array of start indexes (empty if there is no match).
- **Constraints:** `0 <= text.length <= 10000`, `1 <= pattern.length <= 1000`.
- **Example:**

  ```text
  Input:  allMatchPositions('banana', 'ana')
  Output: [1, 3]
  Input:  allMatchPositions('aaaa', 'aa')
  Output: [0, 1, 2]
  Input:  allMatchPositions('abc', 'd')
  Output: []
  ```

- **Explanation:** `ana` occurs at 1 and at 3 in `banana`, and the two occurrences share the letter at index 3. After a match we still move forward by **one** position, so overlapping matches are not missed.
- **Hints:**
  - **Hint 1:** This is the first-match search, but it must not stop at the first hit.
  - **Hint 2:** Keep an array of results and `push` each start that matches.
  - **Hint 3:** for every start from `0` to `text.length - pattern.length`: if the pattern matches at `start`, add `start` to the result. Return the result after the loop.
- **Starter code:**

  ```js
  function allMatchPositions(text, pattern) {
    // TODO: return an array of every start index, overlaps included
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Copies by Appending

- **Difficulty:** Beginner
- **Concepts:** the copy model, counting writes, `+` versus `join`
- **Problem description:** In the copy model, the statement `result = result + piece` writes out the whole new string, so it costs the **new length** of `result`. Given an array of pieces, a loop starts with `result = ''` and appends each piece in turn. Return how many characters are written in total when the loop uses `+` (`byPlus`), and how many are written when the pieces are collected and joined once (`byJoin`, which writes each character once). Predict first: for ten one-character pieces, `byPlus` is 55.
- **Input:** `pieces`: an array of strings (a piece may be empty).
- **Output:** An object `{ byPlus, byJoin }`.
- **Constraints:** `0 <= pieces.length <= 10000`. Count by simulating with numbers; do not build the long string.
- **Example:**

  ```text
  Input:  copiesByAppending(['ab', 'c', 'def'])
  Output: { byPlus: 11, byJoin: 6 }
  Input:  copiesByAppending(['x', 'x', 'x', 'x'])
  Output: { byPlus: 10, byJoin: 4 }
  ```

- **Explanation:** For the first input, after each append the string has 2, 3 and then 6 characters, and 2 + 3 + 6 = 11 characters were written. One join writes just the final 6.
- **Hints:**
  - **Hint 1:** What is the length of `result` after each append?
  - **Hint 2:** Keep a running `length`, and add it to a running total after every piece.
  - **Hint 3:** Keep a running length. For each piece, grow the running length by the piece's length, then add the running length to the `byPlus` total. `byJoin` is the final running length.
- **Starter code:**

  ```js
  function copiesByAppending(pieces) {
    // TODO: return { byPlus, byJoin }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Start a StringBuilder

- **Difficulty:** Beginner
- **Concepts:** `class`, array of pieces, `join`, method chaining
- **Problem description:** A **StringBuilder** collects pieces in an array and joins them once, instead of gluing strings together after every step. Complete the class: `append(text)` stores the piece and returns the builder itself (so calls can be chained), and `toString()` returns all pieces joined into one string.
- **Input:** `append` receives a string; `toString` receives nothing.
- **Output:** `append` returns the builder; `toString` returns a string.
- **Constraints:** Keep the pieces in the `this.pieces` array. Do not join anything inside `append`.
- **Example:**

  ```text
  Input:  new StringBuilder().append('a').append('bc').toString()
  Output: 'abc'
  Input:  new StringBuilder().toString()
  Output: ''
  ```

- **Explanation:** Two appends leave `pieces` as `['a', 'bc']`, and `join('')` turns that into `abc`. A builder with no pieces joins to the empty string.
- **Hints:**
  - **Hint 1:** The constructor already made an empty array in `this.pieces`.
  - **Hint 2:** `push` adds a piece in O(1); `return this;` gives the builder back for chaining.
  - **Hint 3:** `append` stores the piece in the array and gives the builder back. `toString` joins the stored pieces with an empty separator.
- **Starter code:**

  ```js
  class StringBuilder {
    constructor() {
      this.pieces = [];
    }

    append(text) {
      // TODO: store the piece and return this
    }

    toString() {
      // TODO: join the pieces into one string
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Track the Builder Length

- **Difficulty:** Beginner
- **Concepts:** keeping a running total, O(1) queries
- **Problem description:** Asking "how long is the text so far?" should not require joining all the pieces. Complete `LengthBuilder`: `append(text)` stores the piece and updates `this.totalLength`, `length()` returns the number of characters appended so far without joining anything, and `toString()` returns the joined text.
- **Input:** `append(text)` receives a string.
- **Output:** `append` returns the builder; `length()` a number; `toString()` a string.
- **Constraints:** `length()` must be O(1): it only reads a stored number.
- **Example:**

  ```text
  Input:  const b = new LengthBuilder(); b.append('ab').append('cde'); b.length()
  Output: 5
  Input:  new LengthBuilder().length()
  Output: 0
  ```

- **Explanation:** `ab` has 2 characters and `cde` has 3, and the running total is updated at every append, so `length()` can answer immediately.
- **Hints:**
  - **Hint 1:** The constructor already gives you a `totalLength` of 0.
  - **Hint 2:** Update the total at the moment you append, not when someone asks.
  - **Hint 3:** `append` stores the piece, adds its length to the stored total, and gives the builder back. `length` only reads the stored total. `toString` joins the pieces.
- **Starter code:**

  ```js
  class LengthBuilder {
    constructor() {
      this.pieces = [];
      this.totalLength = 0;
    }

    append(text) {
      // TODO: store the piece, update totalLength, return this
    }

    length() {
      // TODO: return the number of characters appended so far
    }

    toString() {
      // TODO: return the joined text
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Copies by Slicing

- **Difficulty:** Beginner
- **Concepts:** the copy model, repeated `slice`, hidden O(n²)
- **Problem description:** A loop eats a text from the front with `rest = rest.slice(1)` until nothing is left. In the copy model every `slice` writes the new, shorter string, so it costs that string's length. Run the loop and return the total number of characters written by all the slices.
- **Input:** `text`: a string.
- **Output:** A whole number: the sum of the lengths of every `rest` produced by the loop.
- **Constraints:** `0 <= text.length <= 5000`.
- **Example:**

  ```text
  Input:  copiesBySlicing('abcd')
  Output: 6
  Input:  copiesBySlicing('a')
  Output: 0
  ```

- **Explanation:** For `abcd` the slices produce `bcd`, `cd`, `d` and the empty string, with lengths 3, 2, 1 and 0, and 3 + 2 + 1 + 0 = 6. For one character the only slice is empty.
- **Hints:**
  - **Hint 1:** Keep `rest`, starting as `text`, and loop while it still has characters.
  - **Hint 2:** After each slice, add the length of the **new** `rest` to a running total.
  - **Hint 3:** Loop while the remaining text is not empty: cut off its first character with `slice(1)`, then add the length of what is left to the total. Return the total.
- **Starter code:**

  ```js
  function copiesBySlicing(text) {
    // TODO: slice off the first character repeatedly and total the lengths
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Reverse a Segment

- **Difficulty:** Beginner
- **Concepts:** the array twin, swapping, two moving indexes
- **Problem description:** Reverse only the part of `text` from index `from` up to, **not including**, index `to`, and keep the rest as it is. Turn the text into an array of characters, swap pairs working inward from both ends of the segment, and join the result.
- **Input:** `text` (a string), `from` and `to` (whole numbers).
- **Output:** The new string.
- **Constraints:** `0 <= from <= to <= text.length`.
- **Example:**

  ```text
  Input:  reverseSegment('abcdef', 1, 4)
  Output: 'adcbef'
  Input:  reverseSegment('abc', 0, 3)
  Output: 'cba'
  Input:  reverseSegment('abc', 2, 2)
  Output: 'abc'
  ```

- **Explanation:** In the first call the segment `bcd` (indexes 1 to 3) becomes `dcb`, and `a`, `e`, `f` stay in place. An empty segment (`from` equals `to`) changes nothing.
- **Hints:**
  - **Hint 1:** The segment's first slot is `from` and its last slot is `to - 1`.
  - **Hint 2:** Swap the two end slots, move the left index right and the right index left, and repeat while they have not met.
  - **Hint 3:** Put the characters in an array. Use two indexes, one at each end of the segment: swap the two characters they point at, move the indexes towards each other, and stop when they meet or cross. Join the array.
- **Starter code:**

  ```js
  function reverseSegment(text, from, to) {
    // TODO: reverse the characters from index from up to (not including) to
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Count Without Overlap

- **Difficulty:** Beginner
- **Concepts:** search with a jump, overlapping versus non-overlapping
- **Problem description:** Count how many times `pattern` occurs in `text` when occurrences are **not allowed to overlap**. Scan from the left; when a match is found, count it and continue **after** the matched part. In `aaaa` the pattern `aa` is therefore counted twice, not three times. Write the search yourself.
- **Input:** `text` (a string) and `pattern` (a non-empty string).
- **Output:** The number of non-overlapping occurrences.
- **Constraints:** `0 <= text.length <= 10000`, `1 <= pattern.length <= 1000`.
- **Example:**

  ```text
  Input:  countNonOverlapping('aaaa', 'aa')
  Output: 2
  Input:  countNonOverlapping('banana', 'ana')
  Output: 1
  Input:  countNonOverlapping('abc', 'd')
  Output: 0
  ```

- **Explanation:** In `banana`, `ana` occurs at 1 and at 3, but the second occurrence shares its first letter with the first one, so only one is counted. In `aaaa` the matches at 0 and 2 do not overlap.
- **Hints:**
  - **Hint 1:** This is Problem 7 with a different rule after a match.
  - **Hint 2:** Use a `while` loop with a `start` variable instead of a `for`, because `start` sometimes jumps.
  - **Hint 3:** `start = 0`; while the pattern still fits: if it matches at `start`, add 1 to the count and add `pattern.length` to `start`; otherwise add 1 to `start`.
- **Starter code:**

  ```js
  function countNonOverlapping(text, pattern) {
    // TODO: count matches, jumping past each one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Fix the Missing Last Position

- **Difficulty:** Beginner
- **Concepts:** off-by-one errors, loop bounds in a search
- **Problem description:** This search works for most inputs but fails when the pattern is at the very **end** of the text, and when the pattern is as long as the text. Find the bug in the loop condition and fix it, keeping the rest of the function as it is.
- **Input:** `text` and `pattern`: strings.
- **Output:** The index of the first occurrence, or `-1`.
- **Constraints:** `0 <= text.length <= 10000`, `1 <= pattern.length <= 1000`.
- **Example:**

  ```text
  Input:  findFirstIndex('abcd', 'cd')
  Output: 2        (the buggy version returns -1)
  Input:  findFirstIndex('abcd', 'abcd')
  Output: 0        (the buggy version returns -1)
  Input:  findFirstIndex('abcd', 'a')
  Output: 0
  ```

- **Explanation:** For `abcd` and `cd` the last position where a 2-letter pattern fits is index 2 (`4 - 2`). The buggy loop stops before trying it. For a pattern as long as the text, the only start is 0, which equals `text.length - pattern.length`, and again the buggy loop never tries it.
- **Hints:**
  - **Hint 1:** Work out by hand the biggest `start` that should be tried for `abcd` and `cd`.
  - **Hint 2:** Compare that number with the loop condition. Does the condition allow it?
  - **Hint 3:** The last valid start equals `text.length - pattern.length`, so the loop must keep running when `start` is **equal** to it, not only when `start` is smaller.
- **Starter code:**

  ```js
  function findFirstIndex(text, pattern) {
    // BUG: the loop never tries the last possible start position. TODO: fix the condition.
    for (let start = 0; start < text.length - pattern.length; start += 1) {
      let offset = 0;
      while (offset < pattern.length && text[start + offset] === pattern[offset]) {
        offset += 1;
      }
      if (offset === pattern.length) {
        return start;
      }
    }
    return -1;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Predict the Comparison Counts

- **Difficulty:** Beginner
- **Concepts:** best case, worst case, counting comparisons
- **Problem description:** In the naive search, one **comparison** is one test of a text character against a pattern character, and each start position stops at its first mismatch. Suppose the pattern does **not** occur in the text. Return `best`, the smallest number of comparisons that any texts and patterns of these lengths can force, and `worst`, the largest. If the pattern is longer than the text there are no start positions and both are `0`.
- **Input:** `textLength` and `patternLength`: whole numbers, `patternLength >= 1`.
- **Output:** An object `{ best, worst }`.
- **Constraints:** `0 <= textLength <= 100000`, `1 <= patternLength <= 100000`.
- **Example:**

  ```text
  Input:  comparisonBounds(11, 5)
  Output: { best: 7, worst: 35 }
  Input:  comparisonBounds(3, 5)
  Output: { best: 0, worst: 0 }
  ```

- **Explanation:** With 11 characters and a 5-letter pattern there are `11 - 5 + 1 = 7` start positions. Best case, every start fails on its first letter: 7 comparisons. Worst case, every start matches 4 letters and fails on the fifth: 7 × 5 = 35.
- **Hints:**
  - **Hint 1:** First count the start positions.
  - **Hint 2:** What is the fewest comparisons one start can cost, and the most?
  - **Hint 3:** Count the start positions; if there are none, return zeros. Each start costs at least one comparison and at most `patternLength`, so the two answers are the start count times those two numbers.
- **Starter code:**

  ```js
  function comparisonBounds(textLength, patternLength) {
    // TODO: return { best, worst }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Substring, Subsequence or Neither

- **Difficulty:** Beginner
- **Concepts:** substring versus subsequence, two scans
- **Problem description:** A **substring** is a contiguous piece of `text`. A **subsequence** keeps the letters in order but may skip letters. Every substring is also a subsequence, but report the stronger label. Return `'substring'` if `pattern` occurs contiguously in `text`, otherwise `'subsequence'` if its letters appear in order with gaps allowed, otherwise `'neither'`. Write both scans yourself.
- **Input:** `text` and `pattern`: strings.
- **Output:** One of the strings `'substring'`, `'subsequence'`, `'neither'`.
- **Constraints:** `0 <= text.length <= 5000`, `0 <= pattern.length <= 500`. The empty pattern counts as a substring.
- **Example:**

  ```text
  Input:  classifyPattern('abcde', 'bcd')
  Output: 'substring'
  Input:  classifyPattern('abcde', 'ace')
  Output: 'subsequence'
  Input:  classifyPattern('abcde', 'aec')
  Output: 'neither'
  ```

- **Explanation:** `bcd` sits in `abcde` without gaps. `ace` is in order (positions 0, 2, 4) but with gaps. `aec` fails: after the `e` at position 4 there is no `c`.
- **Hints:**
  - **Hint 1:** Do the strict check (substring) first, because it wins.
  - **Hint 2:** For the subsequence check, walk through `text` once and keep a counter of how many pattern letters you have matched so far.
  - **Hint 3:** substring: some start has every letter matching. Subsequence: for each text letter, if it equals `pattern[matched]` add 1 to `matched`; it is a subsequence if `matched` ends equal to `pattern.length`.
- **Starter code:**

  ```js
  function classifyPattern(text, pattern) {
    // TODO: return 'substring', 'subsequence' or 'neither'
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Letter Count Slots

- **Difficulty:** Beginner
- **Concepts:** counter array, `charCodeAt`, index arithmetic
- **Problem description:** Count how many times each letter occurs in a word using an **array of 26 counters**, where slot 0 belongs to `a`, slot 1 to `b`, and so on up to slot 25 for `z`. The slot of a letter is its character code minus 97 (the code of `a`). Return the array.
- **Input:** `word`: a string of lowercase letters `a` to `z` only.
- **Output:** An array of 26 whole numbers.
- **Constraints:** `0 <= word.length <= 10000`. Use an array, not an object or a `Map`.
- **Example:**

  ```text
  Input:  letterCountSlots('abca')
  Output: 26 numbers; slots 0, 1, 2 hold 2, 1, 1 and all the others hold 0
  Input:  letterCountSlots('')
  Output: 26 zeros
  ```

- **Explanation:** `a` appears twice (slot 0), `b` once (slot 1) and `c` once (slot 2). An empty word counts nothing.
- **Hints:**
  - **Hint 1:** `new Array(26).fill(0)` gives you 26 counters that start at zero.
  - **Hint 2:** `'a'.charCodeAt(0)` is 97, `'b'.charCodeAt(0)` is 98. How do you turn a code into a slot number?
  - **Hint 3:** For each character, subtract the code of `a` from its code to get a slot number, and add one to that slot.
- **Starter code:**

  ```js
  function letterCountSlots(word) {
    // TODO: return an array of 26 counters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Anagram by Counting

- **Difficulty:** Beginner
- **Concepts:** anagrams, one counter array used both ways
- **Problem description:** Two words are **anagrams** when they use exactly the same letters the same number of times. Decide this in O(n) time, without sorting, using **one** array of 26 counters: add one for each letter of the first word and subtract one for each letter of the second. The words are anagrams exactly when every counter ends at zero.
- **Input:** `first` and `second`: strings of lowercase letters only.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= length <= 10000`.
- **Example:**

  ```text
  Input:  areAnagramsByCounts('listen', 'silent')
  Output: true
  Input:  areAnagramsByCounts('abc', 'abd')
  Output: false
  Input:  areAnagramsByCounts('', '')
  Output: true
  ```

- **Explanation:** For `abc` and `abd` the counters for `a` and `b` return to zero, but `c` stays at 1 and `d` ends at -1. Two empty words use exactly the same letters, namely none.
- **Hints:**
  - **Hint 1:** If the lengths differ the answer is already `false`.
  - **Hint 2:** Letters that cancel out leave a zero. A counter that is not zero means a difference.
  - **Hint 3:** Loop over the two words; for each index add one to the slot of `first[i]` and subtract one from the slot of `second[i]`. Then check every slot.
- **Starter code:**

  ```js
  function areAnagramsByCounts(first, second) {
    // TODO: one array of 26 counters, add for first, subtract for second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Numbers in Text

- **Difficulty:** Beginner
- **Concepts:** scanning, runs of digits, `slice` once per token
- **Problem description:** Pull every whole number out of a piece of text. A number is a maximal run of digit characters, and its value is what `Number(...)` makes of those digits. Scan with a `position`: skip non-digits, and when you reach a digit find where the run ends and cut it out with one `slice`.
- **Input:** `text`: a string.
- **Output:** An array of numbers, in the order they appear.
- **Constraints:** `0 <= text.length <= 10000`. A minus sign or decimal point is an ordinary non-digit character, so `3.5` gives `3` and `5`.
- **Example:**

  ```text
  Input:  extractNumbers('a12b3')
  Output: [12, 3]
  Input:  extractNumbers('007 and 42')
  Output: [7, 42]
  Input:  extractNumbers('no digits')
  Output: []
  ```

- **Explanation:** In `a12b3` the digits `12` form one run and `3` another. `007` is one run whose value is 7.
- **Hints:**
  - **Hint 1:** A digit is a character between `'0'` and `'9'`.
  - **Hint 2:** When you find a digit, let a second index `end` walk forward while it still sees digits.
  - **Hint 3:** `position = 0`; while `position < text.length`: if `text[position]` is a digit, set `end = position`, move `end` past the digits, push `Number(text.slice(position, end))`, set `position = end`; otherwise add 1 to `position`.
- **Starter code:**

  ```js
  function extractNumbers(text) {
    // TODO: return the numbers found in text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Split Into Runs

- **Difficulty:** Beginner
- **Concepts:** runs, finding where a run ends
- **Problem description:** A **run** is a maximal block of the same character. Split `text` into its runs, returned as an array of strings in order: `aaabcc` has the runs `aaa`, `b` and `cc`. Do not use `split` or regular expressions. Use a `start` index, find where the run ends, and cut it out.
- **Input:** `text`: a string.
- **Output:** An array of run strings.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  splitIntoRuns('aaabcc')
  Output: ['aaa', 'b', 'cc']
  Input:  splitIntoRuns('abc')
  Output: ['a', 'b', 'c']
  Input:  splitIntoRuns('')
  Output: []
  ```

- **Explanation:** In `aaabcc` the first run covers indexes 0 to 2, the second index 3 and the third indexes 4 to 5. An empty text has no runs.
- **Hints:**
  - **Hint 1:** Every run starts where the previous one ended.
  - **Hint 2:** From a `start`, move an `end` index forward while the character still equals `text[start]`.
  - **Hint 3:** From a start index, move an end index forward while the next character equals the start character. Cut out the run with one `slice`, then let the next run start where this one ended.
- **Starter code:**

  ```js
  function splitIntoRuns(text) {
    // TODO: return an array with one string per run
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Rotation Offset

- **Difficulty:** Basic
- **Concepts:** rotations, searching in a doubled string
- **Problem description:** Rotating `text` **left by k** moves its first `k` characters to the end: `abcde` rotated left by 2 is `cdeab`. Given `original` and `candidate`, return the smallest `k` (from `0` up) for which rotating `original` left by `k` gives `candidate`, or `-1` if `candidate` is not a rotation of `original`. Use the doubling trick (`candidate` must occur inside `original + original`) with a search loop you write yourself.
- **Input:** `original` and `candidate`: strings.
- **Output:** The smallest offset, or `-1`.
- **Constraints:** `0 <= length <= 2000`. Do not call `indexOf`, `includes` or `search`.
- **Example:**

  ```text
  Input:  rotationOffset('abcde', 'cdeab')
  Output: 2
  Input:  rotationOffset('abab', 'baba')
  Output: 1
  Input:  rotationOffset('abc', 'acb')
  Output: -1
  ```

- **Explanation:** `abcdeabcde` contains `cdeab` first at index 2, which is the offset. In `abababab` the text `baba` first appears at index 1. `acb` is not a rotation of `abc`.
- **Hints:**
  - **Hint 1:** Strings of different lengths cannot be rotations of each other.
  - **Hint 2:** The doubled text contains every rotation. Where does `candidate` first appear?
  - **Hint 3:** If the lengths differ return `-1`; build `doubled = original + original`; run the naive search for `candidate` in `doubled`; the index of the first match is the offset.
- **Starter code:**

  ```js
  function rotationOffset(original, candidate) {
    // TODO: return the smallest left-rotation offset, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Builder Undo

- **Difficulty:** Basic
- **Concepts:** StringBuilder, removing across pieces
- **Problem description:** A text box with a backspace key needs to remove characters from the **end** of a builder. Complete `removeLast(count)`: it removes up to `count` characters from the end of the text and returns how many it actually removed (fewer than `count` if the text is shorter). Work on the `pieces` array: drop whole pieces that fit inside the removal and trim the last piece that does not. Do not join the pieces inside `removeLast`.
- **Input:** `removeLast(count)`: a whole number `>= 0`.
- **Output:** The number of characters removed.
- **Constraints:** `append` and `toString` are given. Pieces may be empty strings.
- **Example:**

  ```text
  Input:  b.append('hello').append(' world'); b.removeLast(3)
  Output: 3          (the text is now 'hello wo')
  Input:  b.removeLast(100)
  Output: 8          (the text is now '')
  ```

- **Explanation:** The last piece, ` world` (6 characters), is longer than 3, so it is trimmed to ` wo`. Removing 100 drops ` wo` (3) and `hello` (5): 8 characters, then there is nothing left.
- **Hints:**
  - **Hint 1:** Keep track of how many characters are still left to remove.
  - **Hint 2:** Look at the last piece. If it is no longer than what remains to remove, drop it whole. If it is longer, keep its front part.
  - **Hint 3:** `remaining = count`; while `remaining > 0` and pieces exist: let `last` be the final piece; if `last.length <= remaining` pop it and subtract its length; otherwise replace it with `last.slice(0, last.length - remaining)` and set `remaining = 0`. Return `count - remaining`.
- **Starter code:**

  ```js
  class UndoBuilder {
    constructor() {
      this.pieces = [];
    }

    append(text) {
      this.pieces.push(text);
      return this;
    }

    removeLast(count) {
      // TODO: remove up to count characters from the end; return how many were removed
    }

    toString() {
      return this.pieces.join('');
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Fix the Stale Cache

- **Difficulty:** Basic
- **Concepts:** caching, invalidation, finding a bug in a class
- **Problem description:** `CachedBuilder` saves the joined text after the first `toString()` so that asking again is free. But it returns old text after the builder has changed. Find every method that changes `pieces` without discarding the saved text, and fix them.
- **Input:** `append(text)`, `clear()` and `toString()`.
- **Output:** `toString()` must always return the current text.
- **Constraints:** Keep the cache: `toString()` must not join again when nothing changed since the last call.
- **Example:**

  ```text
  Input:  b.append('ab'); b.toString(); b.append('c'); b.toString()
  Output: 'ab' then 'abc'        (the buggy version says 'ab' twice)
  Input:  b.clear(); b.toString()
  Output: ''                     (the buggy version says 'abc')
  ```

- **Explanation:** After the first `toString()` the builder remembers `ab`. `append('c')` changes the pieces, so that memory is out of date and must be forgotten. `clear()` empties the pieces, so it must forget too.
- **Hints:**
  - **Hint 1:** `this.cached` is `null` when nothing is saved. Who sets it back to `null`?
  - **Hint 2:** List every method that changes `this.pieces`.
  - **Hint 3:** In each method that changes the pieces, set `this.cached` to `null` after the change.
- **Starter code:**

  ```js
  class CachedBuilder {
    constructor() {
      this.pieces = [];
      this.cached = null;
    }

    append(text) {
      this.pieces.push(text);
      // TODO: the saved text is now out of date
      return this;
    }

    clear() {
      this.pieces = [];
      // TODO: the saved text is now out of date
    }

    toString() {
      if (this.cached === null) {
        this.cached = this.pieces.join('');
      }
      return this.cached;
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Replace All by Hand

- **Difficulty:** Basic
- **Concepts:** search plus builder, non-overlapping replacement
- **Problem description:** Replace every non-overlapping occurrence of `find` in `text` with `replacement`, scanning from the left, and return the new text. Write the search yourself and collect the output in an array of pieces joined once at the end: the text between matches, then the replacement, and so on. Do not use `replace`, `replaceAll` or `split`. If `find` is empty, return `text` unchanged.
- **Input:** `text`, `find` and `replacement`: strings (`replacement` may be empty or longer than `find`).
- **Output:** The new string.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  replaceEvery('banana', 'an', 'AN')
  Output: 'bANANa'
  Input:  replaceEvery('aaaa', 'aa', 'b')
  Output: 'bb'
  Input:  replaceEvery('abc', 'b', '')
  Output: 'ac'
  ```

- **Explanation:** In `banana` the pattern `an` occurs at 1 and 3, so the output is `b`, `AN`, `AN`, `a`. Replacing with an empty string deletes the matches.
- **Hints:**
  - **Hint 1:** Remember `copiedUpTo`: the text before this index is already in the output.
  - **Hint 2:** On a match, push the untouched text since `copiedUpTo`, then the replacement, and jump past the match.
  - **Hint 3:** Scan `start`; if `find` matches at `start`: push `text.slice(copiedUpTo, start)` and `replacement`, set `start` and `copiedUpTo` to `start + find.length`; otherwise add 1 to `start`. At the end push `text.slice(copiedUpTo)` and `join('')`.
- **Starter code:**

  ```js
  function replaceEvery(text, find, replacement) {
    // TODO: replace each non-overlapping occurrence of find
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Wildcard Search

- **Difficulty:** Basic
- **Concepts:** naive search with a flexible comparison
- **Problem description:** Extend the naive search so that a `?` in the pattern matches **any single character** of the text. Every other pattern character must match exactly. Return the index of the first match, or `-1`.
- **Input:** `text` and `pattern`: strings (the pattern may contain `?`).
- **Output:** The first start index, or `-1`.
- **Constraints:** `0 <= text.length <= 10000`, `0 <= pattern.length <= 1000`. An empty pattern is found at `0`.
- **Example:**

  ```text
  Input:  findWithWildcard('banana', 'n?n')
  Output: 2
  Input:  findWithWildcard('abc', '?c')
  Output: 1
  Input:  findWithWildcard('abc', 'abcd')
  Output: -1
  ```

- **Explanation:** At start 2 the text reads `nan`: `n` matches `n`, the `?` accepts `a`, and `n` matches `n`. In `abc`, `?c` first fits at index 1 (`bc`).
- **Hints:**
  - **Hint 1:** Only the comparison inside the inner loop changes.
  - **Hint 2:** A position matches when the pattern character is `?` or the two characters are equal.
  - **Hint 3:** Inside the inner loop, stop at `offset` if `pattern[offset]` is not `'?'` and also differs from `text[start + offset]`.
- **Starter code:**

  ```js
  function findWithWildcard(text, pattern) {
    // TODO: naive search where '?' matches any one character
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Whole Word Search

- **Difficulty:** Basic
- **Concepts:** naive search, checking the characters around a match
- **Problem description:** Searching for `cat` in `concat` finds it, but that is not the **word** cat. Return the index of the first occurrence of `word` in `text` that is a whole word: the character just before it (if there is one) and the character just after it (if there is one) must not be letters. A letter is `a` to `z` or `A` to `Z`. Write the search yourself.
- **Input:** `text` (a string) and `word` (a non-empty string of letters).
- **Output:** The start index of the first whole-word match, or `-1`.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  findWholeWord('a cat sat', 'cat')
  Output: 2
  Input:  findWholeWord('concat cat', 'cat')
  Output: 7
  Input:  findWholeWord('the cat sat on the mat', 'at')
  Output: -1
  ```

- **Explanation:** In `concat cat` the first `cat` (index 3) has a letter `n` before it, so it is skipped, and the match at 7 is a whole word. Every `at` in the last text sits inside a longer word.
- **Hints:**
  - **Hint 1:** First find each place the word matches, exactly as in the plain search.
  - **Hint 2:** For a match at `start`, look at `text[start - 1]` and `text[start + word.length]`, but only if those positions exist.
  - **Hint 3:** accept the match when (`start` is `0` or the character before is not a letter) and (the end is `text.length` or the character after is not a letter); otherwise keep searching.
- **Starter code:**

  ```js
  function findWholeWord(text, word) {
    // TODO: return the first start where word matches as a whole word, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Count the Slicing Palindrome Copies

- **Difficulty:** Basic
- **Concepts:** hidden copies, `slice` in recursion, the copy model
- **Problem description:** A teammate checks palindromes by peeling both ends with `slice`, as shown below. In the copy model each `slice` writes the new string, so the check hides a lot of copying. Return how many characters all the slices write when this check runs on `text` (it stops at the first mismatch). Count them by running the same steps.

  ```text
  isPal(text): if text.length < 2: return true
               if text[0] is not the last character: return false
               return isPal(text.slice(1, -1))
  ```

- **Input:** `text`: a string.
- **Output:** The total number of characters written by the `slice(1, -1)` calls.
- **Constraints:** `0 <= text.length <= 5000`.
- **Example:**

  ```text
  Input:  copiesInSlicingPalindrome('level')
  Output: 4
  Input:  copiesInSlicingPalindrome('abca')
  Output: 2
  Input:  copiesInSlicingPalindrome('a')
  Output: 0
  ```

- **Explanation:** For `level` the ends match, the slice writes `eve` (3), the ends match again, and the slice writes `v` (1): 4. For `abca` the slice writes `bc` (2), then `b` is not `c`, so it stops.
- **Hints:**
  - **Hint 1:** Follow the pseudocode step by step on `level` and note each slice.
  - **Hint 2:** A loop can replace the recursion: keep the current `rest`.
  - **Hint 3:** `copies = 0`; while `rest` has at least 2 characters and its first and last characters are equal: `rest = rest.slice(1, -1)`, `copies = copies + rest.length`. Return `copies`.
- **Starter code:**

  ```js
  function copiesInSlicingPalindrome(text) {
    // TODO: total the characters written by every slice(1, -1) in the check
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Palindrome Across Two Pieces

- **Difficulty:** Basic
- **Concepts:** a virtual sequence, index mapping, mirror comparison
- **Problem description:** Decide whether the text `first + second` is a palindrome **without building it**. Pretend the two strings are one long row: virtual index `i` is `first[i]` when `i < first.length`, and otherwise `second[i - first.length]`. Compare mirrored positions from both ends of that virtual row.
- **Input:** `first` and `second`: strings (either may be empty).
- **Output:** `true` or `false`.
- **Constraints:** `0 <= first.length, second.length <= 5000`. Do not create `first + second`.
- **Example:**

  ```text
  Input:  isPalindromeOfJoin('race', 'car')
  Output: true
  Input:  isPalindromeOfJoin('ab', 'ab')
  Output: false
  Input:  isPalindromeOfJoin('', 'aba')
  Output: true
  ```

- **Explanation:** `race` + `car` is `racecar`, a palindrome. `ab` + `ab` is `abab`, which reads `baba` backwards. An empty first piece leaves just `aba`.
- **Hints:**
  - **Hint 1:** The virtual length is `first.length + second.length`.
  - **Hint 2:** Write a small helper that answers "what character is at virtual index `i`?".
  - **Hint 3:** `left = 0`, `right = total - 1`; while `left < right`: if the helper's characters at `left` and `right` differ return `false`; move `left` up and `right` down. Return `true`.
- **Starter code:**

  ```js
  function isPalindromeOfJoin(first, second) {
    // TODO: check first + second for a palindrome without creating it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Subsequence Positions

- **Difficulty:** Basic
- **Concepts:** subsequence, greedy matching, recording indexes
- **Problem description:** Find where the letters of `pattern` sit in `text` when `pattern` is read as a **subsequence** (in order, gaps allowed), always taking the **earliest** possible position for each letter. Return the array of those indexes, or `null` if `pattern` is not a subsequence of `text`. An empty pattern gives `[]`.
- **Input:** `text` and `pattern`: strings.
- **Output:** An array of increasing indexes with one index per pattern letter, or `null`.
- **Constraints:** `0 <= text.length <= 10000`, `0 <= pattern.length <= 1000`.
- **Example:**

  ```text
  Input:  subsequencePositions('abcde', 'ace')
  Output: [0, 2, 4]
  Input:  subsequencePositions('abcabc', 'cb')
  Output: [2, 4]
  Input:  subsequencePositions('abc', 'd')
  Output: null
  ```

- **Explanation:** In `abcabc` the first `c` is at 2 and the first `b` after it is at 4. Taking the earliest `c` leaves the most text for the `b`.
- **Hints:**
  - **Hint 1:** The number of positions found so far tells you which pattern letter you are waiting for.
  - **Hint 2:** Walk through `text` once; when a text letter equals the awaited pattern letter, record its index.
  - **Hint 3:** `positions = []`; for each index `i` of `text`, while `positions` is shorter than the pattern: if `text[i]` equals `pattern[positions.length]` push `i`. At the end return `positions` if it is as long as the pattern, otherwise `null`.
- **Starter code:**

  ```js
  function subsequencePositions(text, pattern) {
    // TODO: return the earliest matching indexes, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Runs Back to Text

- **Difficulty:** Basic
- **Concepts:** run-length data, pieces plus one `join`
- **Problem description:** A text stored as **runs** is an array of `[character, count]` pairs: `[['a', 3], ['b', 1]]` stands for `aaab`. Expand the runs back into the text. Make one piece per run and `join` the pieces once. `repeat` is allowed for building one run's piece.
- **Input:** `runs`: an array of pairs `[character, count]`, where `character` is a one-character string and `count` is a whole number `>= 0`.
- **Output:** The expanded text.
- **Constraints:** `0 <= runs.length <= 1000`, total expanded length at most 100000.
- **Example:**

  ```text
  Input:  runsToText([['a', 3], ['b', 1], ['c', 2]])
  Output: 'aaabcc'
  Input:  runsToText([['x', 0], ['y', 2]])
  Output: 'yy'
  Input:  runsToText([])
  Output: ''
  ```

- **Explanation:** Each pair becomes its letter repeated `count` times: `aaa`, `b`, `cc`. A count of 0 contributes nothing.
- **Hints:**
  - **Hint 1:** Handle one pair at a time.
  - **Hint 2:** Push each run's expanded piece into an array instead of gluing it onto a growing string.
  - **Hint 3:** Make the piece for each run by repeating its character `count` times, collect the pieces in an array, and join them once at the end.
- **Starter code:**

  ```js
  function runsToText(runs) {
    // TODO: expand each [character, count] pair and join the pieces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Index Into Compressed Text

- **Difficulty:** Intermediate
- **Concepts:** run-length data, random access without expanding
- **Problem description:** A text stored as runs is an array of `[character, count]` pairs. Return the character that would be at position `index` of the expanded text, **without expanding it** (the expanded text may be millions of characters long). If `index` is outside the text, return `null`.
- **Input:** `runs` (an array of `[character, count]` pairs) and `index` (a whole number, possibly negative or too large).
- **Output:** A one-character string, or `null`.
- **Constraints:** `0 <= runs.length <= 100000`; every count is `>= 0`; the expanded length may reach `10^9`, so do not build it.
- **Example:**

  ```text
  Input:  charAtInRuns([['a', 3], ['b', 1], ['c', 2]], 3)
  Output: 'b'
  Input:  charAtInRuns([['a', 3], ['b', 1], ['c', 2]], 5)
  Output: 'c'
  Input:  charAtInRuns([['a', 3], ['b', 1], ['c', 2]], 6)
  Output: null
  ```

- **Explanation:** The expanded text is `aaabcc`. Index 3 is the `b` and index 5 the last `c`. Index 6 is past the end.
- **Hints:**
  - **Hint 1:** Think of each run as a block that covers `count` positions.
  - **Hint 2:** Walk the runs and keep the number of positions you still have to skip.
  - **Hint 3:** `remaining = index`; for each run: if `remaining` is less than its count, answer its character; otherwise subtract its count. After all runs, answer `null`. A negative index is `null` straight away.
- **Starter code:**

  ```js
  function charAtInRuns(runs, index) {
    // TODO: return the character at index of the expanded text, or null
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Concatenate Run Lists

- **Difficulty:** Intermediate
- **Concepts:** run-length data, merging at the seam, not changing inputs
- **Problem description:** Join two run lists into the run list of the two texts written one after the other. If the last run of `left` and the first run of `right` have the same character, they must become **one** run with the counts added. Return new pairs and do not change either input.
- **Input:** `left` and `right`: arrays of `[character, count]` pairs. Each list is tidy: every count is `>= 1` and no two neighbouring pairs in one list share a character.
- **Output:** A new array of pairs that is also tidy.
- **Constraints:** `0 <= left.length, right.length <= 10000`.
- **Example:**

  ```text
  Input:  concatRuns([['a', 2], ['b', 1]], [['b', 3], ['c', 1]])
  Output: [['a', 2], ['b', 4], ['c', 1]]
  Input:  concatRuns([['a', 1]], [['b', 1]])
  Output: [['a', 1], ['b', 1]]
  Input:  concatRuns([], [['a', 1]])
  Output: [['a', 1]]
  ```

- **Explanation:** In the first call the texts are `aab` and `bbbc`. The `b` at the end of the first and the `bbb` at the start of the second form one run of 4.
- **Hints:**
  - **Hint 1:** Only the **seam** between the two lists can create a mergeable pair.
  - **Hint 2:** Copy the pairs instead of reusing them, because changing a count would change the caller's data.
  - **Hint 3:** Copy `left` into the result. If both lists are non-empty and the characters at the seam are equal, add the first right count to the last result count and skip that right pair. Copy the remaining right pairs.
- **Starter code:**

  ```js
  function concatRuns(left, right) {
    // TODO: return a new tidy run list for left followed by right
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Repeat by Doubling

- **Difficulty:** Intermediate
- **Concepts:** concatenations, doubling, recursion, cost
- **Problem description:** Build `text` repeated `times` times, but with very few `+` operations. Use this rule: for `times` of 0 return `''`, for 1 return `text`, otherwise build the **half** (`times` divided by two, rounded down) with the same rule, then join it to itself, and, when `times` is odd, join `text` once more. Return the repeated text and the **number of `+` operations** performed in total (counting those inside the recursive calls). A plain loop would need `times - 1`.
- **Input:** `text` (a string) and `times` (a whole number `>= 0`).
- **Output:** An object `{ text, concatenations }`.
- **Constraints:** `0 <= times <= 100000`. Do not use `repeat`. The recursion depth is only about `log2(times)`.
- **Example:**

  ```text
  Input:  repeatByDoubling('ab', 5)
  Output: { text: 'ababababab', concatenations: 3 }
  Input:  repeatByDoubling('ab', 8)
  Output: { text: 'abababababababab', concatenations: 3 }
  Input:  repeatByDoubling('x', 0)
  Output: { text: '', concatenations: 0 }
  ```

- **Explanation:** For 5: the half is 2, built as `ab` + `ab` (1 operation). Then `abab` + `abab` (2 operations) and, because 5 is odd, `+ ab` (3 operations). For 8 the doublings are 1 → 2 → 4 → 8, three operations.
- **Hints:**
  - **Hint 1:** Two copies of a half make a whole, so one `+` doubles the length.
  - **Hint 2:** The base cases are 0 and 1, which need no `+` at all.
  - **Hint 3:** Build the half first with the same function (half the repeats, rounded down). The whole is the half twice: one more `+` than the half used. If `times` is odd, add one more copy of `text` with one more `+`. Return the text and the total count.
- **Starter code:**

  ```js
  function repeatByDoubling(text, times) {
    // TODO: return { text, concatenations } using the doubling rule
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Shortest Palindrome by Appending

- **Difficulty:** Intermediate
- **Concepts:** palindromes, longest palindromic suffix, index checks
- **Problem description:** Return the **shortest palindrome** you can make by appending characters to the **end** of `text` (you may not change or insert anywhere else). The idea: the longest suffix of `text` that is already a palindrome can stay as it is, and the characters before it must be mirrored after the end. Check palindromes with indexes, not with slices or reversed copies.
- **Input:** `text`: a string.
- **Output:** The shortest palindrome that starts with `text`.
- **Constraints:** `0 <= text.length <= 2000`.
- **Example:**

  ```text
  Input:  shortestPalindromeByAppending('abc')
  Output: 'abcba'
  Input:  shortestPalindromeByAppending('aab')
  Output: 'aabaa'
  Input:  shortestPalindromeByAppending('aba')
  Output: 'aba'
  ```

- **Explanation:** In `abc` the longest palindromic suffix is `c`. The characters before it, `ab`, are mirrored as `ba`, giving `abcba`. `aba` is already a palindrome, so nothing is added.
- **Hints:**
  - **Hint 1:** Try suffixes from the longest (the whole text) down to the shortest (the last letter). A single letter is always a palindrome.
  - **Hint 2:** If the suffix starts at index `s`, the characters `text[0]` to `text[s - 1]` still need a mirror image.
  - **Hint 3:** Find the smallest `s` for which the suffix from `s` is a palindrome (mirror-compare by indexes). Append `text[s - 1]`, `text[s - 2]`, down to `text[0]`.
- **Starter code:**

  ```js
  function shortestPalindromeByAppending(text) {
    // TODO: return the shortest palindrome that starts with text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Smallest Rotation

- **Difficulty:** Intermediate
- **Concepts:** rotations, string comparison, brute force
- **Problem description:** Among all rotations of `text` (rotating left by `0`, `1`, ..., `length - 1` positions), return the one that comes first in dictionary order (compare strings with `<`, which orders by character code). Try every rotation and keep the smallest. A rotation by `k` is the text from `k` onwards followed by the first `k` characters.
- **Input:** `text`: a string.
- **Output:** The smallest rotation.
- **Constraints:** `0 <= text.length <= 2000`.
- **Example:**

  ```text
  Input:  smallestRotation('cba')
  Output: 'acb'
  Input:  smallestRotation('bab')
  Output: 'abb'
  Input:  smallestRotation('')
  Output: ''
  ```

- **Explanation:** The rotations of `cba` are `cba`, `bac` and `acb`, and `acb` comes first. The rotations of `bab` are `bab`, `abb` and `bba`, and `abb` is the smallest.
- **Hints:**
  - **Hint 1:** The first candidate is the text itself (rotation by 0).
  - **Hint 2:** Build each other rotation from two slices, and compare it with the best one so far.
  - **Hint 3:** Start with the text itself as the best rotation. For every other offset, build the rotated text from two slices and compare it with the best; keep it if it comes first.
- **Starter code:**

  ```js
  function smallestRotation(text) {
    // TODO: return the dictionary-order smallest rotation
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Build the Worst Case Text

- **Difficulty:** Intermediate
- **Concepts:** worst case of naive search, designing inputs
- **Problem description:** Problem 15 gave the formula for the worst case of the naive search. Now build an actual input that reaches it. Given the two lengths, return a `text` and a `pattern` of exactly those lengths such that the pattern does **not** occur in the text and the naive search (one comparison per text-versus-pattern letter test, each start stopping at its first mismatch) makes the largest possible number of comparisons, `(n - m + 1) * m`. `repeat` is allowed.
- **Input:** `textLength` (n) and `patternLength` (m): whole numbers with `1 <= m <= n`.
- **Output:** An object `{ text, pattern }`.
- **Constraints:** `1 <= m <= n <= 10000`. Any valid answer is accepted; the checker counts the comparisons.
- **Example:**

  ```text
  Input:  worstCaseInput(10, 4)
  Output: for example { text: 'aaaaaaaaaa', pattern: 'aaab' }   (7 starts * 4 comparisons = 28)
  Input:  worstCaseInput(5, 5)
  Output: for example { text: 'aaaaa', pattern: 'aaaab' }       (1 start * 5 comparisons = 5)
  ```

- **Explanation:** In the first answer every start matches `aaa` and then fails on the `b`, so each of the 7 starts costs all 4 comparisons.
- **Hints:**
  - **Hint 1:** Each start must run through the whole pattern before failing.
  - **Hint 2:** The mismatch has to happen at the **last** pattern letter, and the earlier letters must match at every start.
  - **Hint 3:** A text made of one repeated letter, and a pattern of `m - 1` copies of that letter followed by a different letter, does it.
- **Starter code:**

  ```js
  function worstCaseInput(textLength, patternLength) {
    // TODO: return { text, pattern } that forces the maximum number of comparisons
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Anagram Lookup Book

- **Difficulty:** Intermediate
- **Concepts:** canonical key, `Map`, string-keyed lookup, class
- **Problem description:** Build a lookup book for anagrams. The constructor receives a list of words; `lookup(word)` returns every stored word that is an anagram of `word`, in the order they were given. Give each word a **signature**, its letters sorted (`listen` and `silent` both give `eilnst`), and store the words in a `Map` from signature to a list of words. A lookup computes the signature and reads one list. Return a **copy** of the list, so a caller who changes it cannot damage the book.
- **Input:** The constructor takes an array of lowercase words; `lookup` takes one lowercase word.
- **Output:** `lookup` returns an array of words (empty if there is none).
- **Constraints:** Up to 10000 words of up to 20 letters. The list may contain duplicates; keep them.
- **Example:**

  ```text
  Input:  const book = new AnagramBook(['listen', 'silent', 'enlist', 'google', 'gogole']);
          book.lookup('tinsel')
  Output: ['listen', 'silent', 'enlist']
  Input:  book.lookup('xyz')
  Output: []
  ```

- **Explanation:** `tinsel` has the signature `eilnst`, shared by the first three stored words. No stored word has the signature `xyz`.
- **Hints:**
  - **Hint 1:** A signature is the same for all anagrams of one another and different for non-anagrams.
  - **Hint 2:** `[...word].sort().join('')` builds it. Use `Map` methods `has`, `get` and `set`.
  - **Hint 3:** Constructor: for each word, compute its signature, create an empty list for that signature if needed, and push the word. `lookup`: get the list for the signature, or return an empty array; return a copy.
- **Starter code:**

  ```js
  class AnagramBook {
    constructor(words) {
      this.groups = new Map();
      // TODO: store every word under its signature
    }

    lookup(word) {
      // TODO: return a copy of the stored words with the same signature
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Tokenize an Expression

- **Difficulty:** Intermediate
- **Concepts:** scanner, several token kinds, two-character operators, errors
- **Problem description:** Cut an expression into tokens. Skip spaces. A **number** is digits, optionally followed by a dot and at least one more digit (`3.5`). A **name** starts with a letter or `_` and continues with letters, digits or `_`. An **operator** is one of `+ - * / ( ) < > =`, or one of the two-character operators `<= >= == !=` (check for the two-character ones first). Any other character is an error: throw `new Error('Unexpected character: ' + char)`. Return objects `{ type, text }` with `type` equal to `'number'`, `'name'` or `'op'`.
- **Input:** `text`: a string.
- **Output:** An array of token objects.
- **Constraints:** `0 <= text.length <= 5000`. A dot that does not belong to a number such as `3.5` (for example the dot in `3.`) is an unexpected character.
- **Example:**

  ```text
  Input:  tokenizeExpression('x1 >= 3.5')
  Output: [{ type: 'name', text: 'x1' }, { type: 'op', text: '>=' }, { type: 'number', text: '3.5' }]
  Input:  tokenizeExpression('')
  Output: []
  Input:  tokenizeExpression('2 $ 3')
  Output: throws Error('Unexpected character: $')
  ```

- **Explanation:** `x1` is a name, `>=` is read as **one** two-character operator (not `>` then `=`), and `3.5` is one number.
- **Hints:**
  - **Hint 1:** Decide what kind of token starts at `text[position]`, then consume the whole token.
  - **Hint 2:** For a number, after the first digits check that a dot is followed by a digit before taking it. For operators, look at the next two characters first.
  - **Hint 3:** Loop while `position < text.length`; spaces add 1; a digit runs a digit loop (plus the optional fraction); a letter or `_` runs a name loop; otherwise try the two-character operators, then the one-character ones, and throw if neither. Always move `position` past what you consumed.
- **Starter code:**

  ```js
  function tokenizeExpression(text) {
    // TODO: return an array of { type, text } tokens, or throw on a bad character
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Parse a Duration

- **Difficulty:** Intermediate
- **Concepts:** tokens, string-keyed unit table, errors
- **Problem description:** Convert a duration such as `1h30m15s` into seconds. The text is a sequence of pairs, each a run of digits followed by one unit letter: `d` (86400 seconds), `h` (3600), `m` (60) or `s` (1). Units may repeat and come in any order. Keep the unit values in an object and look them up with `Object.hasOwn`. An empty string is `0`. Anything else is invalid and must throw `new Error('Bad duration')`: digits without a unit, a unit without digits, or an unknown unit letter.
- **Input:** `text`: a string with no spaces.
- **Output:** The total number of seconds.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  parseDurationSeconds('1h30m15s')
  Output: 5415
  Input:  parseDurationSeconds('2d')
  Output: 172800
  Input:  parseDurationSeconds('12')
  Output: throws Error('Bad duration')
  ```

- **Explanation:** 1 hour is 3600, 30 minutes 1800 and 15 seconds 15, giving 5415. The text `12` has digits but no unit letter.
- **Hints:**
  - **Hint 1:** Read a run of digits, then exactly one unit character, and repeat.
  - **Hint 2:** An empty run of digits, or a missing or unknown unit, means the text is invalid.
  - **Hint 3:** `position = 0`; while `position < text.length`: find where the digits end; if there are none, or no unit character follows, or it is not a key of the table, throw; add `Number(digits)` times the unit value; continue after the unit letter.
- **Starter code:**

  ```js
  function parseDurationSeconds(text) {
    // TODO: return the total seconds, or throw new Error('Bad duration')
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Fill the Template

- **Difficulty:** Intermediate
- **Concepts:** scanning for delimiters, string-keyed lookup, builder pieces
- **Problem description:** Replace each placeholder `{name}` in `template` by `String(values[name])`, **only when `name` is an own key of `values`** (use `Object.hasOwn`, so `{toString}` is not found). A placeholder whose name is unknown stays exactly as written, braces included. A `{` that has no closing `}` before the next `{` or the end of the text is an ordinary character, and so is any `}` outside a placeholder. Collect the output in an array of pieces and join once.
- **Input:** `template` (a string) and `values` (an object).
- **Output:** The filled text.
- **Constraints:** `0 <= template.length <= 10000`. Names never contain braces.
- **Example:**

  ```text
  Input:  fillTemplate('Hi {name}, you are {age}.', { name: 'Ada', age: 36 })
  Output: 'Hi Ada, you are 36.'
  Input:  fillTemplate('{x} {y}', { x: 1 })
  Output: '1 {y}'
  Input:  fillTemplate('open { brace', {})
  Output: 'open { brace'
  ```

- **Explanation:** `{age}` is looked up and the number 36 is converted to text. `{y}` is unknown, so it stays. The lone `{` never closes, so it is copied.
- **Hints:**
  - **Hint 1:** Copy ordinary text in stretches, and stop at each `{`.
  - **Hint 2:** From a `{`, look for the closing `}`, giving up if you meet another `{` or the end first.
  - **Hint 3:** If a `}` is found, take the name between the braces; push the value if `Object.hasOwn(values, name)`, otherwise the original text including braces; continue after the `}`. If not found, push the `{` alone and move on by one.
- **Starter code:**

  ```js
  function fillTemplate(template, values) {
    // TODO: replace known {name} placeholders and keep everything else
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: CSV Line With Quotes

- **Difficulty:** Medium
- **Concepts:** scanner with a state flag, escaped quotes, builder pieces
- **Problem description:** Split one line of a CSV (comma-separated values) file into fields. Fields are separated by commas, **except** inside a field wrapped in double quotes, where commas are ordinary characters. Inside quotes, two quote characters in a row (`""`) stand for one literal quote. The quotes that wrap a field are not part of its value. Scan with a position and an `inQuotes` flag; collect each field's characters in an array and `join` them when the field ends. Do not use `split`.
- **Input:** `line`: a well-formed line (every opening quote is closed, and a quoted field starts right after a comma or at the start).
- **Output:** An array of field strings. An empty line is one empty field.
- **Constraints:** `0 <= line.length <= 10000`.
- **Example:**

  ```text
  Input:  parseCsvLine('a,"b,c",d')
  Output: ['a', 'b,c', 'd']
  Input:  parseCsvLine('"say ""hi""",x')
  Output: ['say "hi"', 'x']
  Input:  parseCsvLine('a,,b')
  Output: ['a', '', 'b']
  ```

- **Explanation:** In the first line the comma between `b` and `c` sits inside quotes, so it stays in the field. In the second, the three quotes before the comma are a doubled quote (one literal `"`) followed by the closing quote.
- **Hints:**
  - **Hint 1:** Keep two pieces of state: whether you are inside quotes, and the characters of the current field.
  - **Hint 2:** Inside quotes, a `"` followed by another `"` is a literal quote (skip both); a lone `"` closes the quotes.
  - **Hint 3:** Outside quotes: `"` opens quotes, `,` ends the field (join its characters, start a new field), anything else is added to the field. After the loop, add the last field.
- **Starter code:**

  ```js
  function parseCsvLine(line) {
    // TODO: return the array of fields
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Natural Order Compare

- **Difficulty:** Medium
- **Concepts:** tokenising into chunks, comparing digits as numbers
- **Problem description:** Sorting `file10` before `file2` looks wrong to people. **Natural order** compares runs of digits as numbers. Cut each string into **chunks**: maximal runs of digits and maximal runs of non-digits. Compare chunk by chunk. If both chunks are digit runs, compare them as numbers; otherwise compare the two chunk strings with `<` and `>`. The first difference decides. If every compared chunk is equal, the string with fewer chunks comes first. Return `-1`, `0` or `1`.
- **Input:** `first` and `second`: strings.
- **Output:** `-1` if `first` comes first, `1` if `second` comes first, `0` if they are equal in natural order.
- **Constraints:** `0 <= length <= 200`; digit runs have at most 15 digits.
- **Example:**

  ```text
  Input:  compareNatural('file2', 'file10')
  Output: -1
  Input:  compareNatural('a10', 'a9')
  Output: 1
  Input:  compareNatural('a1', 'a01')
  Output: 0
  ```

- **Explanation:** `file2` and `file10` have the chunks `file`, `2` and `file`, `10`. The first chunks are equal, and 2 is less than 10. In the last example `1` and `01` have the same number value, so the strings are equal in natural order.
- **Hints:**
  - **Hint 1:** First write a helper that cuts a string into chunks with a start and end index.
  - **Hint 2:** A chunk is a digit run when its first character is a digit.
  - **Hint 3:** For each position up to the shorter chunk list: two digit chunks compare by `Number(...)`, other chunks by `<`; return as soon as they differ. If all are equal, compare the chunk counts.
- **Starter code:**

  ```js
  function compareNatural(first, second) {
    // TODO: return -1, 0 or 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Front Coding Sorted Words

- **Difficulty:** Medium
- **Concepts:** shared prefixes, compression, decoding
- **Problem description:** A dictionary stored as a sorted list repeats the same beginnings again and again (`car`, `card`, `care`). **Front coding** stores each word as a pair `[shared, suffix]`: `shared` is the length of the longest common prefix with the **previous** word (0 for the first word) and `suffix` is the rest of the word. Write `frontEncode(words)` and `frontDecode(encoded)` so that decoding the encoding gives back the original list.
- **Input:** `frontEncode` takes an array of strings; `frontDecode` takes an array of `[shared, suffix]` pairs.
- **Output:** The array of pairs, and the array of words.
- **Constraints:** Up to 10000 words of up to 50 letters. Sorted input compresses best, but both functions must work for any list, including repeated words.
- **Example:**

  ```text
  Input:  frontEncode(['car', 'card', 'care', 'dog'])
  Output: [[0, 'car'], [3, 'd'], [3, 'e'], [0, 'dog']]
  Input:  frontDecode([[0, 'car'], [3, 'd'], [3, 'e'], [0, 'dog']])
  Output: ['car', 'card', 'care', 'dog']
  ```

- **Explanation:** `card` shares `car` (3 letters) with `car`, so only `d` is stored. `dog` shares nothing with `care`. Decoding takes the first `shared` letters of the previous word and adds the suffix.
- **Hints:**
  - **Hint 1:** Both directions only need the previous word.
  - **Hint 2:** A helper that counts how many leading letters two words share makes the encoder easy.
  - **Hint 3:** Encode: `previous = ''`; for each word compute `shared` with `previous`, push `[shared, word.slice(shared)]`, update `previous`. Decode: `word = previous.slice(0, shared) + suffix`.
- **Starter code:**

  ```js
  function frontEncode(words) {
    // TODO: return an array of [shared, suffix] pairs
  }

  function frontDecode(encoded) {
    // TODO: rebuild the array of words
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Word Dictionary Compression

- **Difficulty:** Medium
- **Concepts:** string-keyed `Map`, dictionary coding
- **Problem description:** Repeated words can be replaced by small numbers. Write `compressWords(text)` returning `{ dictionary, codes }`: `dictionary` lists the distinct words in order of first appearance and `codes` holds, for every word of the text, its index in the dictionary. Use a `Map` from word to index so each word is looked up in one step. Write `decompressWords(packed)` to rebuild the original text. `split(' ')` is allowed here.
- **Input:** `text`: words separated by single spaces, with no leading or trailing space (possibly empty).
- **Output:** `compressWords` returns the object; `decompressWords` returns the text.
- **Constraints:** Up to 100000 words.
- **Example:**

  ```text
  Input:  compressWords('to be or not to be')
  Output: { dictionary: ['to', 'be', 'or', 'not'], codes: [0, 1, 2, 3, 0, 1] }
  Input:  compressWords('')
  Output: { dictionary: [], codes: [] }
  Input:  decompressWords({ dictionary: ['to', 'be'], codes: [0, 1, 0] })
  Output: 'to be to'
  ```

- **Explanation:** `to` and `be` appear twice but are stored once; the codes refer to them by position. An empty text has no words (note that `''.split(' ')` gives one empty string, so handle it first).
- **Hints:**
  - **Hint 1:** Ask the `Map` whether the word has been seen. What should you store as its value?
  - **Hint 2:** The next free dictionary index is the current dictionary length.
  - **Hint 3:** For each word: if it is not in the map, set it to `dictionary.length` and push it onto the dictionary; then push the map's value onto `codes`. To decompress, look every code up in the dictionary and join with spaces.
- **Starter code:**

  ```js
  function compressWords(text) {
    // TODO: return { dictionary, codes }
  }

  function decompressWords(packed) {
    // TODO: rebuild the text from packed.dictionary and packed.codes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Many Subsequence Queries

- **Difficulty:** Medium
- **Concepts:** subsequence, next-occurrence table, precomputation
- **Problem description:** Count how many of the `words` are subsequences of `text`. Checking each word by scanning the whole text works, but you can answer every letter of every word in one step by preparing a **next-occurrence table** once. `next[i][c]` is the smallest index `j >= i` where the letter with slot `c` (0 for `a`, up to 25 for `z`) occurs in `text`, or `-1` if there is none. Build it from the end of the text backwards, then check each word by jumping: after matching a letter at `j`, continue from `j + 1`.
- **Input:** `text` (a lowercase string) and `words` (an array of lowercase strings).
- **Output:** The number of words that are subsequences of `text`.
- **Constraints:** `0 <= text.length <= 10000`; up to 5000 words of up to 50 letters. The empty word is a subsequence of any text.
- **Example:**

  ```text
  Input:  countSubsequenceWords('abcde', ['a', 'bb', 'acd', 'ace', 'aec'])
  Output: 3
  Input:  countSubsequenceWords('abc', ['', 'abc', 'abcd'])
  Output: 2
  ```

- **Explanation:** `a`, `acd` and `ace` can be read in order from `abcde`. `bb` needs two `b`s and `aec` has no `c` after the `e`.
- **Hints:**
  - **Hint 1:** The table has `text.length + 1` rows of 26 numbers. The last row is all `-1` (nothing is left).
  - **Hint 2:** Each row starts as a copy of the row after it, and then the letter at this position is set to this position.
  - **Hint 3:** For a word: `position = 0`; for each letter, `j = next[position][slot]`; if `j` is `-1` the word fails, else `position = j + 1`. A word that survives all its letters counts.
- **Starter code:**

  ```js
  function countSubsequenceWords(text, words) {
    // TODO: build the next-occurrence table once, then test every word
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: A Suffix Array by Sorting

- **Difficulty:** Medium
- **Concepts:** suffixes, sorting with a comparator, comparing by index instead of slicing
- **Problem description:** The **suffix** of `text` that starts at index `i` is everything from `i` to the end. A **suffix array** lists the starting indexes of all suffixes in dictionary order of the suffixes they stand for. It is a classic text index: all places where a pattern occurs sit next to each other in it. Build it by sorting the indexes `0` to `length - 1` with a comparator that compares two suffixes **by indexes**, character by character, without creating the suffix strings (slicing each suffix would copy about n²/2 characters in total). When one suffix is a prefix of the other, the shorter one comes first.
- **Input:** `text`: a string.
- **Output:** An array of the indexes `0` to `text.length - 1`, ordered by their suffixes.
- **Constraints:** `0 <= text.length <= 2000`. `sort` with your own comparator is allowed.
- **Example:**

  ```text
  Input:  suffixArray('banana')
  Output: [5, 3, 1, 0, 4, 2]
  Input:  suffixArray('aaa')
  Output: [2, 1, 0]
  Input:  suffixArray('')
  Output: []
  ```

- **Explanation:** The suffixes of `banana` are `banana` (0), `anana` (1), `nana` (2), `ana` (3), `na` (4) and `a` (5). In dictionary order they read `a`, `ana`, `anana`, `banana`, `na`, `nana`, so the indexes are 5, 3, 1, 0, 4, 2.
- **Hints:**
  - **Hint 1:** Two suffixes with different starting indexes can never be equal, because they have different lengths.
  - **Hint 2:** Walk both suffixes together with two indexes while the characters are equal. What happens when one of them runs out first?
  - **Hint 3:** Compare: while both indexes are inside the text and the characters match, advance both. If the first suffix ended, it is smaller (`-1`); if the second ended, `1`; otherwise compare the two differing characters with `<`. Then `sort` an array of the indexes with this comparator.
- **Starter code:**

  ```js
  function suffixArray(text) {
    // TODO: return the start indexes ordered by their suffixes, comparing by index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: A Peekable Scanner

- **Difficulty:** Medium
- **Concepts:** scanner class, lookahead, passing a test function
- **Problem description:** Write a small reusable **scanner** that other tokenizers can use. It holds the `text` and a `position`. `hasMore()` says whether characters remain. `peek()` returns the current character **without** moving, or `null` at the end. `next()` returns the current character and moves one step, or returns `null` (without moving) at the end. `readWhile(test)` takes a function `test(char)` that returns `true` or `false`, consumes characters while the test is `true`, and returns the consumed text cut out with one `slice` (the empty string if nothing was consumed).
- **Input:** `text` for the constructor; a test function for `readWhile`.
- **Output:** As described.
- **Constraints:** `0 <= text.length <= 10000`. Never read past the end of the text.
- **Example:**

  ```text
  Input:  const s = new Scanner('ab12'); s.readWhile(isLetter)
  Output: 'ab'
  Input:  s.peek()
  Output: '1'
  Input:  s.readWhile(isDigit); s.hasMore(); s.next()
  Output: '12', then false, then null
  ```

- **Explanation:** The first `readWhile` stops at the `1` and leaves the scanner there, so `peek()` shows `1`. The second consumes `12`, which uses up the text; `next()` at the end gives `null`.
- **Hints:**
  - **Hint 1:** All four methods read or change only `this.position`.
  - **Hint 2:** `peek` and `next` differ only in whether the position moves.
  - **Hint 3:** `readWhile`: remember where you started. Move the position forward as long as characters remain and the test accepts the current one. Cut the stretch from the start to the final position with one `slice`.
- **Starter code:**

  ```js
  class Scanner {
    constructor(text) {
      this.text = text;
      this.position = 0;
    }

    hasMore() {
      // TODO: true while characters remain
    }

    peek() {
      // TODO: the current character without moving, or null
    }

    next() {
      // TODO: the current character, moving one step; null at the end
    }

    readWhile(test) {
      // TODO: consume characters while test(char) is true; return them as one string
    }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Longest Repeated Substring

- **Difficulty:** Medium
- **Concepts:** brute force, substrings in a `Map`, cost of slicing
- **Problem description:** Return the **longest substring that occurs at least twice** in `text` (the two occurrences may overlap). If several have the same longest length, return the one that **starts earliest** in the text. If nothing repeats, return `''`. Use brute force: try lengths from long to short; for each length, count every substring of that length in a `Map`, and as soon as some substring has a count of 2 or more, you have the length. In the copy model every `slice` writes its length, so think about what this costs.
- **Input:** `text`: a string.
- **Output:** The longest repeated substring, or `''`.
- **Constraints:** `0 <= text.length <= 300`.
- **Example:**

  ```text
  Input:  longestRepeatedSubstring('banana')
  Output: 'ana'
  Input:  longestRepeatedSubstring('abcd')
  Output: ''
  Input:  longestRepeatedSubstring('aaaa')
  Output: 'aaa'
  ```

- **Explanation:** In `banana` the substring `ana` occurs at 1 and at 3 (overlapping), and no substring of length 4 or 5 repeats. In `aaaa` the substring `aaa` occurs at 0 and at 1.
- **Hints:**
  - **Hint 1:** A repeated substring of length `L` implies repeated substrings of every shorter length, so start from the longest possible length, `length - 1`, and go down.
  - **Hint 2:** For a fixed length, one pass with a `Map` of counts finds out whether anything repeats.
  - **Hint 3:** For `len` from `text.length - 1` down to 1: count every `text.slice(start, start + len)` in a `Map`; if any count is 2 or more, scan the starts from the left again and return the first substring whose count is 2 or more. After all lengths, return `''`.
- **Starter code:**

  ```js
  function longestRepeatedSubstring(text) {
    // TODO: try lengths from long to short, counting substrings in a Map
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: One Edit Away

- **Difficulty:** Medium
- **Concepts:** comparing strings, one pass with a single allowed difference
- **Problem description:** Return `true` if `first` and `second` are equal, or can be made equal by **one** edit: inserting one character, deleting one character, or replacing one character. Do not generate all possible edited strings. Walk both strings with two indexes in one pass, and allow at most one difference.
- **Input:** `first` and `second`: strings.
- **Output:** `true` or `false`.
- **Constraints:** `0 <= length <= 10000`.
- **Example:**

  ```text
  Input:  isOneEditAway('pale', 'ple')
  Output: true
  Input:  isOneEditAway('pale', 'bake')
  Output: false
  Input:  isOneEditAway('ab', 'ba')
  Output: false
  ```

- **Explanation:** `pale` becomes `ple` by deleting `a`. `pale` to `bake` needs two replacements (`p` to `b`, `l` to `k`). `ab` to `ba` needs two replacements.
- **Hints:**
  - **Hint 1:** If the lengths differ by more than one, one edit cannot fix it.
  - **Hint 2:** Walk both strings while the characters agree. At the first difference decide which edit it is, depending on whether the lengths are equal.
  - **Hint 3:** On the first mismatch: equal lengths means a replacement, so move **both** indexes; different lengths means an insertion into the shorter one, so move only the index of the **longer** string. A second mismatch means `false`.
- **Starter code:**

  ```js
  function isOneEditAway(first, second) {
    // TODO: one pass, at most one difference allowed
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Find the Changed Region

- **Difficulty:** Medium
- **Concepts:** common prefix and suffix, non-overlap, describing an edit
- **Problem description:** An editor that keeps an undo history does not want to store a whole new copy of a line after every edit. If the two versions differ by **one contiguous change**, it is enough to store the change. Return `{ start, removed, inserted }`: `start` is the length of the common prefix of `before` and `after`, then the longest common **suffix** is taken from what is left, **without overlapping** the prefix. `removed` is the part of `before` between them and `inserted` is the part of `after` between them. Compare by indexes and use `slice` only for the two final pieces.
- **Input:** `before` and `after`: strings.
- **Output:** An object `{ start, removed, inserted }`. For equal strings, `start` is the length and both pieces are empty.
- **Constraints:** `0 <= length <= 10000`.
- **Example:**

  ```text
  Input:  changedRegion('the cat sat', 'the dog sat')
  Output: { start: 4, removed: 'cat', inserted: 'dog' }
  Input:  changedRegion('abc', 'abxc')
  Output: { start: 2, removed: '', inserted: 'x' }
  Input:  changedRegion('aaa', 'aa')
  Output: { start: 2, removed: 'a', inserted: '' }
  ```

- **Explanation:** In the first call the texts agree for 4 characters, and ` sat` is shared at the end. In the last call the prefix already uses both `a`s of `after`, so no suffix may be taken: the one extra `a` of `before` is the removed part. Without the non-overlap rule the suffix would be counted twice.
- **Hints:**
  - **Hint 1:** Find the common prefix first, by walking both strings from the left while the characters match.
  - **Hint 2:** The suffix may only use characters not already used by the prefix. How many characters of the shorter string are left?
  - **Hint 3:** `prefix` = number of equal leading characters. `room` = shorter length minus `prefix`. `suffix` = number of equal trailing characters, counting from the ends, at most `room`. Then `removed` is `before` from `prefix` up to `before.length - suffix`, and `inserted` likewise for `after`.
- **Starter code:**

  ```js
  function changedRegion(before, after) {
    // TODO: return { start, removed, inserted }
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick an item only when you can do it **without** looking at a solution.

- [ ] I can rebuild a string with one character changed, and edit through an array of characters. (Problems 1, 3, 12)
- [ ] I can compute the characters written by a `+` or `slice` loop, and fix it with pieces and `join`. (Problems 8, 11, 27, 33)
- [ ] I can write a StringBuilder, track its length and undo characters. (Problems 9, 10, 22, 23)
- [ ] I can write the naive search and say its best and worst case. (Problems 6, 7, 14, 15, 36)
- [ ] I can adapt the search: non-overlapping counts, wildcards, whole words, replace. (Problems 13, 24, 25, 26)
- [ ] I can tell a substring from a subsequence and find the matching positions. (Problems 16, 29, 45)
- [ ] I can test palindromes, rotations and anagrams without needless copies. (Problems 18, 21, 28, 34, 35)
- [ ] I can work on run-length data without expanding it. (Problems 20, 30, 31, 32)
- [ ] I can write a scanner that tokenises and always moves forward. (Problems 19, 38, 39, 41, 47)
- [ ] I can use canonical keys and string-keyed tables for lookups. (Problems 37, 40, 44)
- [ ] I can compare and index strings without copying them: suffix array, changed region. (Problems 46, 50)

## Solutions and Explanations

### Solution 01: Copy With One Change

```js
const assert = require('node:assert/strict');

function copyWithChange(text, index, letter) {
  let result = '';
  for (let i = 0; i < text.length; i += 1) {
    if (i === index) {
      result += letter;
    } else {
      result += text[i];
    }
  }
  return result;
}

assert.equal(copyWithChange('cat', 0, 'b'), 'bat');
assert.equal(copyWithChange('cat', 5, 'x'), 'cat');
assert.equal(copyWithChange('cat', 2, 'p'), 'cap'); // additional test
assert.equal(copyWithChange('cat', -1, 'x'), 'cat'); // a negative index changes nothing
assert.equal(copyWithChange('', 0, 'a'), ''); // empty text
console.log('Solution 01: all tests passed');
```

**Approach:** The new string is built one character at a time. At the chosen index we add the new letter instead of the old character, and everywhere else we copy `text[i]`. The original string is never touched, because nothing can touch it.

**Dry run:** `copyWithChange('cat', 0, 'b')`:

| `i` | `text[i]` | `i === index` | `result` after |
|---|---|---|---|
| 0 | `c` | true | `b` |
| 1 | `a` | false | `ba` |
| 2 | `t` | false | `bat` |

**Time complexity:** O(n) loop steps, where n is `text.length`. In the strict copy model each `+=` writes the whole new string, so about n(n + 1) / 2 characters are written; pushing pieces into an array and joining once would make it O(n) (Problem 8 counts this).

**Space complexity:** O(n) for the result; O(1) auxiliary beyond it.

**Edge cases:** An index that is negative or too large never equals a loop index, so the copy is unchanged; empty text gives an empty copy.

**Additional test:** `copyWithChange('cat', 2, 'p')` is `'cap'` (asserted above).

### Solution 02: Units Versus Characters

```js
const assert = require('node:assert/strict');

function countUnitsAndCharacters(text) {
  let characters = 0;
  for (const char of text) {
    characters += 1; // for...of hands out one whole character per round (char itself is not needed)
  }
  return { units: text.length, characters };
}

assert.deepEqual(countUnitsAndCharacters('cat'), { units: 3, characters: 3 });
assert.deepEqual(countUnitsAndCharacters('a\u{1F600}b'), { units: 4, characters: 3 });
assert.deepEqual(countUnitsAndCharacters(''), { units: 0, characters: 0 }); // empty text
assert.deepEqual(countUnitsAndCharacters('\u{1F600}\u{1F600}'), { units: 4, characters: 2 }); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** `text.length` already is the number of code units. For whole characters we let `for...of` do the walking: it hands out an emoji as one item even though it is stored as two code units. We only need to count the rounds.

**Dry run:** `countUnitsAndCharacters('a\u{1F600}b')`:

| Round | `char` | `characters` after |
|---|---|---|
| 1 | `a` | 1 |
| 2 | the emoji (2 code units) | 2 |
| 3 | `b` | 3 |

`units` is `text.length`, which is 1 + 2 + 1 = 4.

**Time complexity:** O(n), where n is `text.length`: one pass.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty string gives zeros; text with only ordinary letters gives equal numbers.

**Additional test:** two emojis give `{ units: 4, characters: 2 }` (asserted above).

### Solution 03: Edit Through an Array

```js
const assert = require('node:assert/strict');

function swapLetters(text, i, j) {
  const letters = [...text]; // the editable twin of the string
  const saved = letters[i];
  letters[i] = letters[j];
  letters[j] = saved;
  return letters.join('');
}

assert.equal(swapLetters('cat', 0, 2), 'tac');
assert.equal(swapLetters('abc', 1, 1), 'abc');
assert.equal(swapLetters('hello', 1, 4), 'holle'); // additional test
assert.equal(swapLetters('x', 0, 0), 'x'); // one character
const original = 'cat';
swapLetters(original, 0, 1);
assert.equal(original, 'cat'); // the input is untouched
console.log('Solution 03: all tests passed');
```

**Approach:** A string slot cannot be assigned, but an array slot can. We spread the text into an array, swap two slots using a temporary variable, and `join('')` the array back into a new string.

**Dry run:** `swapLetters('cat', 0, 2)`:

| Step | `letters` | `saved` |
|---|---|---|
| after the spread | `['c', 'a', 't']` | (not set) |
| `saved = letters[0]` | `['c', 'a', 't']` | `c` |
| `letters[0] = letters[2]` | `['t', 'a', 't']` | `c` |
| `letters[2] = saved` | `['t', 'a', 'c']` | `c` |

`join('')` returns `tac`.

**Time complexity:** O(n), where n is `text.length` (spread plus join).

**Space complexity:** O(n) auxiliary for the array.

**Edge cases:** `i === j` swaps a slot with itself, which changes nothing; the original string stays the same.

**Additional test:** `swapLetters('hello', 1, 4)` is `'holle'` (asserted above).

### Solution 04: Equal by Hand

```js
const assert = require('node:assert/strict');

function equalByHand(first, second) {
  if (first.length !== second.length) {
    return false; // different lengths can never be equal
  }
  for (let i = 0; i < first.length; i += 1) {
    if (first[i] !== second[i]) {
      return false; // the first difference settles it
    }
  }
  return true;
}

assert.equal(equalByHand('abc', 'abc'), true);
assert.equal(equalByHand('abc', 'abd'), false);
assert.equal(equalByHand('abc', 'ab'), false);
assert.equal(equalByHand('', ''), true); // two empty strings
assert.equal(equalByHand('a', 'b'), false); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** Equal strings must have the same length, so a length mismatch ends the work immediately. Otherwise we compare position by position and stop at the first mismatch. Only if every position agrees do we answer `true`.

**Dry run:** `equalByHand('abc', 'abd')`:

| `i` | `first[i]` | `second[i]` | Action |
|---|---|---|---|
| 0 | `a` | `a` | equal, continue |
| 1 | `b` | `b` | equal, continue |
| 2 | `c` | `d` | different, `return false` |

**Time complexity:** O(n) in the worst case, where n is the common length. It is O(1) when the lengths differ or the first characters differ.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Two empty strings are equal (the loop never runs); different lengths are never equal.

**Additional test:** `equalByHand('a', 'b')` is `false` (asserted above).

### Solution 05: Does the Pattern Match Here

```js
const assert = require('node:assert/strict');

function matchesAt(text, pattern, position) {
  if (position + pattern.length > text.length) {
    return false; // the pattern would run past the end of the text
  }
  for (let offset = 0; offset < pattern.length; offset += 1) {
    if (text[position + offset] !== pattern[offset]) {
      return false;
    }
  }
  return true;
}

assert.equal(matchesAt('banana', 'ana', 1), true);
assert.equal(matchesAt('banana', 'ana', 2), false);
assert.equal(matchesAt('banana', 'ana', 4), false);
assert.equal(matchesAt('banana', '', 6), true); // the empty pattern matches at the very end
assert.equal(matchesAt('banana', '', 7), false); // but not beyond it
assert.equal(matchesAt('banana', 'a', 5), true); // additional test: last character
console.log('Solution 05: all tests passed');
```

**Approach:** First make sure the pattern fits: it needs `pattern.length` characters from `position` on. Then compare `text[position + offset]` with `pattern[offset]` for every offset. The bounds test also prevents reading past the end of the text.

**Dry run:** `matchesAt('banana', 'ana', 1)`; the fit check is `1 + 3 = 4`, which is at most 6:

| `offset` | `text[1 + offset]` | `pattern[offset]` | Action |
|---|---|---|---|
| 0 | `a` | `a` | equal |
| 1 | `n` | `n` | equal |
| 2 | `a` | `a` | equal, loop ends |

All offsets matched, so the function returns `true`.

**Time complexity:** O(m), where m is `pattern.length`; it stops earlier at a mismatch.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty pattern matches at `0` through `text.length` and nowhere beyond; a position near the end where the pattern does not fit returns `false` before any comparison.

**Additional test:** `matchesAt('banana', 'a', 5)` is `true` (asserted above).

### Solution 06: First Match by Hand

```js
const assert = require('node:assert/strict');

function firstMatchIndex(text, pattern) {
  for (let start = 0; start <= text.length - pattern.length; start += 1) {
    let offset = 0;
    while (offset < pattern.length && text[start + offset] === pattern[offset]) {
      offset += 1;
    }
    if (offset === pattern.length) {
      return start; // every pattern letter matched
    }
  }
  return -1;
}

assert.equal(firstMatchIndex('banana', 'nan'), 2);
assert.equal(firstMatchIndex('banana', 'xyz'), -1);
assert.equal(firstMatchIndex('ab', 'abc'), -1);
assert.equal(firstMatchIndex('banana', ''), 0); // the empty pattern is found at once
assert.equal(firstMatchIndex('abcd', 'cd'), 2); // additional test: the last start position
console.log('Solution 06: all tests passed');
```

**Approach:** The outer loop slides the pattern over every start position where it can still fit, which is `0` to `text.length - pattern.length` (use `<=`). The inner loop advances `offset` while letters agree. If `offset` reaches the pattern length, all letters matched. A longer pattern makes the bound negative, so the loop never runs and the answer is `-1`.

**Dry run:** `firstMatchIndex('banana', 'nan')`; starts 0 to 3:

| `start` | letters compared | `offset` when the inner loop stops | Result |
|---|---|---|---|
| 0 | `b` vs `n` | 0 | no match |
| 1 | `a` vs `n` | 0 | no match |
| 2 | `n`=`n`, `a`=`a`, `n`=`n` | 3 | equals `pattern.length`: return 2 |

**Time complexity:** O(n · m) in the worst case, where n is `text.length` and m is `pattern.length`: at most `(n - m + 1) * m` comparisons.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Empty pattern returns 0; a pattern longer than the text returns -1; a match at the final start position is found because of `<=`.

**Additional test:** `firstMatchIndex('abcd', 'cd')` is `2` (asserted above).

### Solution 07: Every Starting Position

```js
const assert = require('node:assert/strict');

function allMatchPositions(text, pattern) {
  const positions = [];
  for (let start = 0; start <= text.length - pattern.length; start += 1) {
    let offset = 0;
    while (offset < pattern.length && text[start + offset] === pattern[offset]) {
      offset += 1;
    }
    if (offset === pattern.length) {
      positions.push(start); // keep going: more matches may follow, even overlapping ones
    }
  }
  return positions;
}

assert.deepEqual(allMatchPositions('banana', 'ana'), [1, 3]);
assert.deepEqual(allMatchPositions('aaaa', 'aa'), [0, 1, 2]);
assert.deepEqual(allMatchPositions('abc', 'd'), []);
assert.deepEqual(allMatchPositions('', 'a'), []); // empty text
assert.deepEqual(allMatchPositions('abab', 'ab'), [0, 2]); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** It is the first-match loop with one change: a successful start is recorded with `push` and the outer loop continues with the **next** start (`start += 1`), not after the match. That is why overlapping matches are found.

**Dry run:** `allMatchPositions('aaaa', 'aa')`; starts 0 to 2:

| `start` | letters compared | Matched? | `positions` after |
|---|---|---|---|
| 0 | `a`=`a`, `a`=`a` | yes | `[0]` |
| 1 | `a`=`a`, `a`=`a` | yes | `[0, 1]` |
| 2 | `a`=`a`, `a`=`a` | yes | `[0, 1, 2]` |

**Time complexity:** O(n · m) worst case, where n is `text.length` and m is `pattern.length`.

**Space complexity:** O(k) for the result, where k is the number of matches; O(1) otherwise.

**Edge cases:** Text shorter than the pattern gives `[]` (the loop bound is negative); a pattern equal to the text gives `[0]`.

**Additional test:** `allMatchPositions('abab', 'ab')` is `[0, 2]` (asserted above).

### Solution 08: Copies by Appending

```js
const assert = require('node:assert/strict');

function copiesByAppending(pieces) {
  let byPlus = 0;
  let length = 0;
  for (const piece of pieces) {
    length += piece.length; // the string after this append is this long
    byPlus += length; // result = result + piece writes all of it
  }
  return { byPlus, byJoin: length }; // one join writes each character once
}

assert.deepEqual(copiesByAppending(['ab', 'c', 'def']), { byPlus: 11, byJoin: 6 });
assert.deepEqual(copiesByAppending(['x', 'x', 'x', 'x']), { byPlus: 10, byJoin: 4 });
assert.deepEqual(copiesByAppending([]), { byPlus: 0, byJoin: 0 }); // nothing to append
const thousand = new Array(1000).fill('x');
assert.deepEqual(copiesByAppending(thousand), { byPlus: 500500, byJoin: 1000 }); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** We do not build the string, we count. After each append the string has `length` characters and the `+` writes all of them, so we add `length` to `byPlus`. A single `join` writes the final length once. For one-character pieces the total is 1 + 2 + ... + n = n(n + 1) / 2, which is why 1,000 pieces cost 500,500 writes against 1,000.

**Dry run:** `copiesByAppending(['ab', 'c', 'def'])`:

| `piece` | `length` after | `byPlus` after |
|---|---|---|
| `ab` | 2 | 2 |
| `c` | 3 | 5 |
| `def` | 6 | 11 |

The result is `{ byPlus: 11, byJoin: 6 }`.

**Time complexity:** O(p), where p is the number of pieces (we only read each piece's length).

**Space complexity:** O(1) auxiliary.

**Edge cases:** No pieces gives zeros; an empty piece adds the current length again (the model writes the whole new string), so it is not free.

**Additional test:** one thousand one-character pieces give `{ byPlus: 500500, byJoin: 1000 }` (asserted above).

### Solution 09: Start a StringBuilder

```js
const assert = require('node:assert/strict');

class StringBuilder {
  constructor() {
    this.pieces = [];
  }

  append(text) {
    this.pieces.push(text);
    return this; // lets calls chain: builder.append('a').append('b')
  }

  toString() {
    return this.pieces.join('');
  }
}

assert.equal(new StringBuilder().append('a').append('bc').toString(), 'abc');
assert.equal(new StringBuilder().toString(), '');
const builder = new StringBuilder();
builder.append('x').append('').append('yz');
assert.equal(builder.toString(), 'xyz'); // an empty piece changes nothing
assert.equal(builder.pieces.length, 3); // additional test: pieces are kept apart until toString
assert.equal(builder.toString(), builder.toString()); // asking twice gives the same text
console.log('Solution 09: all tests passed');
```

**Approach:** `append` only does an array `push`, which costs O(1) amortized, and returns `this` so the next call can use the same object. All the real work, one `join`, happens in `toString`, so every character is written once when the text is finally needed.

**Dry run:** `new StringBuilder().append('a').append('bc').toString()`:

| Step | `this.pieces` | Returned |
|---|---|---|
| constructor | `[]` | the new builder |
| `append('a')` | `['a']` | the builder |
| `append('bc')` | `['a', 'bc']` | the builder |
| `toString()` | `['a', 'bc']` | `'abc'` |

**Time complexity:** `append` is O(1) amortized; `toString` is O(L), where L is the total length of all pieces.

**Space complexity:** O(L) to store the pieces; `toString` needs O(L) for its result.

**Edge cases:** A builder with no pieces gives `''`; empty pieces are stored but add nothing to the text.

**Additional test:** after three appends `pieces.length` is `3` (asserted above).

### Solution 10: Track the Builder Length

```js
const assert = require('node:assert/strict');

class LengthBuilder {
  constructor() {
    this.pieces = [];
    this.totalLength = 0;
  }

  append(text) {
    this.pieces.push(text);
    this.totalLength += text.length; // update now, so length() never has to count
    return this;
  }

  length() {
    return this.totalLength;
  }

  toString() {
    return this.pieces.join('');
  }
}

const builder = new LengthBuilder();
builder.append('ab').append('cde');
assert.equal(builder.length(), 5);
assert.equal(builder.toString(), 'abcde');
assert.equal(new LengthBuilder().length(), 0);
builder.append('');
assert.equal(builder.length(), 5); // an empty piece adds nothing
builder.append('!'); // additional test
assert.equal(builder.length(), builder.toString().length);
console.log('Solution 10: all tests passed');
```

**Approach:** The total changes only when something is appended, so we update it at that moment and let `length()` read the stored number. This swaps one addition per append for an O(1) answer, instead of joining all pieces (or adding up their lengths) every time someone asks.

**Dry run:** `append('ab')` then `append('cde')`:

| Step | `pieces` | `totalLength` |
|---|---|---|
| constructor | `[]` | 0 |
| `append('ab')` | `['ab']` | 2 |
| `append('cde')` | `['ab', 'cde']` | 5 |
| `length()` | unchanged | returns 5 |

**Time complexity:** `append` O(1) amortized and `length()` O(1); `toString` O(L).

**Space complexity:** O(L) for the pieces; one extra number for the total.

**Edge cases:** Empty builder has length 0; empty pieces leave the total unchanged.

**Additional test:** after `append('!')`, `length()` equals `toString().length` (asserted above).

### Solution 11: Copies by Slicing

```js
const assert = require('node:assert/strict');

function copiesBySlicing(text) {
  let copies = 0;
  let rest = text;
  while (rest.length > 0) {
    rest = rest.slice(1); // a new, shorter string
    copies += rest.length; // the copy model: its characters were written out
  }
  return copies;
}

assert.equal(copiesBySlicing('abcd'), 6);
assert.equal(copiesBySlicing('a'), 0);
assert.equal(copiesBySlicing(''), 0); // nothing to slice
assert.equal(copiesBySlicing('x'.repeat(1000)), 499500); // additional test: n(n - 1) / 2
console.log('Solution 11: all tests passed');
```

**Approach:** We perform the loop and add up what each slice writes. The slices of an n-character text have lengths n - 1, n - 2, ..., 0, so the total is n(n - 1) / 2: quadratic. Walking with an index (`position = 0`, read `text[position]`, add one) would copy nothing at all.

**Dry run:** `copiesBySlicing('abcd')`:

| Round | `rest` before | `rest` after `slice(1)` | `copies` after |
|---|---|---|---|
| 1 | `abcd` | `bcd` | 3 |
| 2 | `bcd` | `cd` | 5 |
| 3 | `cd` | `d` | 6 |
| 4 | `d` | the empty string | 6 |

**Time complexity:** O(n²) characters written in the copy model, where n is `text.length`: n rounds, each writing up to n characters.

**Space complexity:** O(n) for the current `rest` (the old ones can be discarded).

**Edge cases:** Empty and one-character text give 0.

**Additional test:** a 1,000-character text gives 499,500 (asserted above).

### Solution 12: Reverse a Segment

```js
const assert = require('node:assert/strict');

function reverseSegment(text, from, to) {
  const letters = [...text];
  let left = from;
  let right = to - 1;
  while (left < right) {
    const saved = letters[left];
    letters[left] = letters[right];
    letters[right] = saved;
    left += 1;
    right -= 1;
  }
  return letters.join('');
}

assert.equal(reverseSegment('abcdef', 1, 4), 'adcbef');
assert.equal(reverseSegment('abc', 0, 3), 'cba');
assert.equal(reverseSegment('abc', 2, 2), 'abc'); // an empty segment
assert.equal(reverseSegment('abcdef', 0, 6), 'fedcba'); // additional test: the whole text
assert.equal(reverseSegment('', 0, 0), ''); // empty text
console.log('Solution 12: all tests passed');
```

**Approach:** Strings cannot be edited, so we use the array twin. Two indexes start at the two ends of the segment, `left` at `from` and `right` at `to - 1`. We swap their slots and move them toward each other until they meet or cross. Characters outside the segment are never touched.

**Dry run:** `reverseSegment('abcdef', 1, 4)`:

| Step | `left` | `right` | `letters` |
|---|---|---|---|
| start | 1 | 3 | `a b c d e f` |
| swap slots 1 and 3, then move | 2 | 2 | `a d c b e f` |

`left` is no longer smaller than `right`, so the loop stops and `join('')` gives `adcbef`.

**Time complexity:** O(n), where n is `text.length` (the spread and join dominate; the swaps take at most half the segment).

**Space complexity:** O(n) auxiliary for the array.

**Edge cases:** `from === to` runs no swaps; a one-character segment (`to = from + 1`) has `left === right` and also runs none.

**Additional test:** `reverseSegment('abcdef', 0, 6)` is `'fedcba'` (asserted above).

### Solution 13: Count Without Overlap

```js
const assert = require('node:assert/strict');

function countNonOverlapping(text, pattern) {
  if (pattern.length === 0) {
    return 0; // an empty pattern would never move start forward
  }
  let count = 0;
  let start = 0;
  while (start <= text.length - pattern.length) {
    let offset = 0;
    while (offset < pattern.length && text[start + offset] === pattern[offset]) {
      offset += 1;
    }
    if (offset === pattern.length) {
      count += 1;
      start += pattern.length; // jump past the match so occurrences cannot overlap
    } else {
      start += 1;
    }
  }
  return count;
}

assert.equal(countNonOverlapping('aaaa', 'aa'), 2);
assert.equal(countNonOverlapping('banana', 'ana'), 1);
assert.equal(countNonOverlapping('abc', 'd'), 0);
assert.equal(countNonOverlapping('aaaaa', 'aa'), 2); // additional test: one letter is left over
assert.equal(countNonOverlapping('', 'a'), 0); // empty text
console.log('Solution 13: all tests passed');
```

**Approach:** It is the search loop with a `while` and a movable `start`. A mismatch moves `start` by one. A match is counted and `start` jumps by the pattern's length, so the next search begins after the matched part and cannot reuse its letters.

**Dry run:** `countNonOverlapping('banana', 'ana')`; the loop runs while `start <= 3`:

| `start` | letters compared | Matched? | `count` | `start` after |
|---|---|---|---|---|
| 0 | `b` vs `a` | no | 0 | 1 |
| 1 | `a`, `n`, `a` | yes | 1 | 4 |

Now `4 > 3`, so the loop ends and the answer is 1.

**Time complexity:** O(n · m) worst case, where n is `text.length` and m is `pattern.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Overlapping matches count once; the guard returns 0 for an empty pattern (the problem promises it is non-empty, but the guard avoids an endless loop); a pattern longer than the text gives 0.

**Additional test:** `countNonOverlapping('aaaaa', 'aa')` is `2` (asserted above).

### Solution 14: Fix the Missing Last Position

```js
const assert = require('node:assert/strict');

function findFirstIndex(text, pattern) {
  for (let start = 0; start <= text.length - pattern.length; start += 1) {
    let offset = 0;
    while (offset < pattern.length && text[start + offset] === pattern[offset]) {
      offset += 1;
    }
    if (offset === pattern.length) {
      return start;
    }
  }
  return -1;
}

// The original, wrong version, kept only to show the difference in the tests.
function findFirstIndexWrong(text, pattern) {
  for (let start = 0; start < text.length - pattern.length; start += 1) {
    let offset = 0;
    while (offset < pattern.length && text[start + offset] === pattern[offset]) {
      offset += 1;
    }
    if (offset === pattern.length) {
      return start;
    }
  }
  return -1;
}

assert.equal(findFirstIndex('abcd', 'cd'), 2);
assert.equal(findFirstIndex('abcd', 'abcd'), 0);
assert.equal(findFirstIndex('abcd', 'a'), 0);
assert.equal(findFirstIndexWrong('abcd', 'cd'), -1); // additional test: this is the bug
assert.equal(findFirstIndex('abc', 'abcd'), -1); // a longer pattern still gives -1
console.log('Solution 14: all tests passed');
```

**Approach:** The pattern fits at `start` only while `start + pattern.length <= text.length`, so the largest start is `text.length - pattern.length`, and the loop must be allowed to run **at** that value. The condition `start < ...` stops one position early. Changing `<` to `<=` fixes both failing cases and changes nothing else.

**Dry run:** `findFirstIndex('abcd', 'cd')`; the loop runs while `start <= 2`:

| `start` | letters compared | `offset` reached | Result |
|---|---|---|---|
| 0 | `a` vs `c` | 0 | no match |
| 1 | `b` vs `c` | 0 | no match |
| 2 | `c`=`c`, `d`=`d` | 2 | equals the pattern length: return 2 |

The wrong version stops before `start` reaches 2, so it returns `-1`.

**Time complexity:** O(n · m), where n is `text.length` and m is `pattern.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Pattern at the end, pattern equal to the whole text, and a pattern longer than the text (the loop bound is negative, so `-1`).

**Additional test:** the wrong version returns `-1` for `('abcd', 'cd')` (asserted above), proving the bug.

### Solution 15: Predict the Comparison Counts

```js
const assert = require('node:assert/strict');

function comparisonBounds(textLength, patternLength) {
  const starts = textLength - patternLength + 1;
  if (starts <= 0) {
    return { best: 0, worst: 0 }; // the pattern never fits
  }
  return { best: starts, worst: starts * patternLength };
}

// Test helper: run a real naive search and count its comparisons.
function countComparisons(text, pattern) {
  let comparisons = 0;
  for (let start = 0; start <= text.length - pattern.length; start += 1) {
    let offset = 0;
    while (offset < pattern.length) {
      comparisons += 1;
      if (text[start + offset] !== pattern[offset]) {
        break;
      }
      offset += 1;
    }
  }
  return comparisons;
}

assert.deepEqual(comparisonBounds(11, 5), { best: 7, worst: 35 });
assert.deepEqual(comparisonBounds(3, 5), { best: 0, worst: 0 });
assert.deepEqual(comparisonBounds(10, 1), { best: 10, worst: 10 }); // additional test
assert.equal(countComparisons('b'.repeat(11), 'aaaaa'), 7); // every start fails at once
assert.equal(countComparisons('a'.repeat(11), 'aaaab'), 35); // every start fails at the end
console.log('Solution 15: all tests passed');
```

**Approach:** Count the start positions first: `n - m + 1`. Each start costs at least 1 comparison (the first letter) and at most `m` (the last letter is the one that fails). When the pattern is absent, every start can cost its minimum or its maximum, so the bounds are `starts` and `starts * m`. The helper `countComparisons` is a real search used only to confirm the formulas.

**Dry run:** `comparisonBounds(11, 5)`:

| Quantity | Value |
|---|---|
| `starts = 11 - 5 + 1` | 7 |
| `best` = one comparison per start | 7 |
| `worst` = 5 comparisons per start | 35 |

**Time complexity:** O(1): a few arithmetic operations.

**Space complexity:** O(1).

**Edge cases:** A pattern longer than the text has no starts, so both numbers are 0; for a one-letter pattern best and worst coincide.

**Additional test:** `comparisonBounds(10, 1)` is `{ best: 10, worst: 10 }` (asserted above).

### Solution 16: Substring, Subsequence or Neither

```js
const assert = require('node:assert/strict');

function isSubstringOf(pattern, text) {
  for (let start = 0; start <= text.length - pattern.length; start += 1) {
    let offset = 0;
    while (offset < pattern.length && text[start + offset] === pattern[offset]) {
      offset += 1;
    }
    if (offset === pattern.length) {
      return true;
    }
  }
  return false;
}

function isSubsequenceOf(pattern, text) {
  let matched = 0;
  for (let i = 0; i < text.length && matched < pattern.length; i += 1) {
    if (text[i] === pattern[matched]) {
      matched += 1;
    }
  }
  return matched === pattern.length;
}

function classifyPattern(text, pattern) {
  if (isSubstringOf(pattern, text)) {
    return 'substring'; // the stronger label wins
  }
  if (isSubsequenceOf(pattern, text)) {
    return 'subsequence';
  }
  return 'neither';
}

assert.equal(classifyPattern('abcde', 'bcd'), 'substring');
assert.equal(classifyPattern('abcde', 'ace'), 'subsequence');
assert.equal(classifyPattern('abcde', 'aec'), 'neither');
assert.equal(classifyPattern('abc', ''), 'substring'); // the empty pattern
assert.equal(classifyPattern('ab', 'abc'), 'neither'); // additional test: a longer pattern
console.log('Solution 16: all tests passed');
```

**Approach:** Two separate scans. The substring scan is the naive search: some start position must match every letter. The subsequence scan walks `text` once with a counter `matched`; each text letter that equals the next wanted pattern letter advances the counter. Since any substring is also a subsequence, the substring test comes first.

**Dry run:** `classifyPattern('abcde', 'ace')`:

| Scan | What happens |
|---|---|
| substring, `start` 0 | `a`=`a`, then `b` vs `c` fails |
| substring, `start` 1 and 2 | `b` vs `a` fails, `c` vs `a` fails; no match |
| subsequence, text `a` | equals `pattern[0]`: `matched` 1 |
| text `b` | not `c`: stays 1 |
| text `c` | equals `pattern[1]`: `matched` 2 |
| text `d`, then `e` | `d` is not `e`: stays 2; `e` equals `pattern[2]`: `matched` 3 |

`matched` equals the pattern length, so the label is `'subsequence'`.

**Time complexity:** O(n · m) for the substring scan plus O(n) for the subsequence scan, where n is `text.length` and m is `pattern.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty pattern is a substring (its loop matches immediately); a pattern longer than the text is neither.

**Additional test:** `classifyPattern('ab', 'abc')` is `'neither'` (asserted above).

### Solution 17: Letter Count Slots

```js
const assert = require('node:assert/strict');

function letterCountSlots(word) {
  const slots = new Array(26).fill(0); // slot 0 is 'a', slot 25 is 'z'
  for (let i = 0; i < word.length; i += 1) {
    slots[word.charCodeAt(i) - 97] += 1; // 97 is the character code of 'a'
  }
  return slots;
}

const counts = letterCountSlots('abca');
assert.equal(counts.length, 26);
assert.deepEqual(counts.slice(0, 3), [2, 1, 1]);
assert.equal(counts[3], 0);
assert.deepEqual(letterCountSlots(''), new Array(26).fill(0)); // empty word
assert.equal(letterCountSlots('zzz')[25], 3); // additional test: the last slot
console.log('Solution 17: all tests passed');
```

**Approach:** The letters `a` to `z` have consecutive character codes starting at 97, so `code - 97` is a slot number from 0 to 25. We use it as an index and add one. This is a tiny table, an array indexed by letter, so no hashing or searching is needed.

**Dry run:** `letterCountSlots('abca')`:

| `i` | letter | code | slot | `slots` changed |
|---|---|---|---|---|
| 0 | `a` | 97 | 0 | slot 0 becomes 1 |
| 1 | `b` | 98 | 1 | slot 1 becomes 1 |
| 2 | `c` | 99 | 2 | slot 2 becomes 1 |
| 3 | `a` | 97 | 0 | slot 0 becomes 2 |

**Time complexity:** O(n), where n is `word.length`.

**Space complexity:** O(1) auxiliary: 26 slots, however long the word is.

**Edge cases:** An empty word leaves all 26 slots at zero. Input outside `a` to `z` is not allowed by the constraints (it would index outside the array).

**Additional test:** `letterCountSlots('zzz')[25]` is `3` (asserted above).

### Solution 18: Anagram by Counting

```js
const assert = require('node:assert/strict');

function areAnagramsByCounts(first, second) {
  if (first.length !== second.length) {
    return false; // different lengths cannot use the same letters
  }
  const counts = new Array(26).fill(0);
  for (let i = 0; i < first.length; i += 1) {
    counts[first.charCodeAt(i) - 97] += 1;
    counts[second.charCodeAt(i) - 97] -= 1;
  }
  for (let slot = 0; slot < 26; slot += 1) {
    if (counts[slot] !== 0) {
      return false;
    }
  }
  return true;
}

assert.equal(areAnagramsByCounts('listen', 'silent'), true);
assert.equal(areAnagramsByCounts('abc', 'abd'), false);
assert.equal(areAnagramsByCounts('', ''), true);
assert.equal(areAnagramsByCounts('aab', 'abb'), false); // additional test: same letters, other counts
assert.equal(areAnagramsByCounts('ab', 'abc'), false); // different lengths
console.log('Solution 18: all tests passed');
```

**Approach:** Every letter of the first word adds one to its slot and every letter of the second subtracts one. If the words use the same letters equally often, each slot is raised and lowered the same number of times and ends at zero. Any non-zero slot is a difference. One array does the job that two separate frequency tables would.

**Dry run:** `areAnagramsByCounts('abc', 'abd')`:

| `i` | letters (first / second) | Slots changed |
|---|---|---|
| 0 | `a` / `a` | `a` +1 then -1: 0 |
| 1 | `b` / `b` | `b` +1 then -1: 0 |
| 2 | `c` / `d` | `c` +1: 1, `d` -1: -1 |

Slot `c` is 1, so the final check returns `false`.

**Time complexity:** O(n + 26) = O(n), where n is the word length; sorting would cost O(n log n).

**Space complexity:** O(1) auxiliary: 26 counters.

**Edge cases:** Two empty words are anagrams; different lengths return `false` before counting.

**Additional test:** `('aab', 'abb')` is `false` (asserted above): same length, different counts.

### Solution 19: Numbers in Text

```js
const assert = require('node:assert/strict');

function isDigit(char) {
  return char >= '0' && char <= '9';
}

function extractNumbers(text) {
  const numbers = [];
  let position = 0;
  while (position < text.length) {
    if (isDigit(text[position])) {
      let end = position;
      while (end < text.length && isDigit(text[end])) {
        end += 1; // bounds check first, so we never read past the end
      }
      numbers.push(Number(text.slice(position, end)));
      position = end; // continue after the whole run of digits
    } else {
      position += 1;
    }
  }
  return numbers;
}

assert.deepEqual(extractNumbers('a12b3'), [12, 3]);
assert.deepEqual(extractNumbers('007 and 42'), [7, 42]);
assert.deepEqual(extractNumbers('no digits'), []);
assert.deepEqual(extractNumbers(''), []); // empty text
assert.deepEqual(extractNumbers('3.5'), [3, 5]); // additional test: the dot is not a digit
console.log('Solution 19: all tests passed');
```

**Approach:** A scanner with a `position`. A non-digit is skipped. At a digit, a second index `end` finds the end of the run, one `slice` cuts the digits out, `Number(...)` turns them into a value, and `position` jumps to `end`. Every branch moves `position` forward, so the loop ends.

**Dry run:** `extractNumbers('a12b3')`:

| Step | `position` | `text[position]` | Action | `numbers` |
|---|---|---|---|---|
| 1 | 0 | `a` | skip | `[]` |
| 2 | 1 | `1` | `end` walks to 3; slice `12` | `[12]` |
| 3 | 3 | `b` | skip | `[12]` |
| 4 | 4 | `3` | `end` walks to 5; slice `3` | `[12, 3]` |

**Time complexity:** O(n), where n is `text.length`: each character is looked at a constant number of times.

**Space complexity:** O(k) for the result, where k is the number of numbers found.

**Edge cases:** Empty text, text without digits, leading zeros (`007` is 7), and a run that ends at the end of the text.

**Additional test:** `extractNumbers('3.5')` is `[3, 5]` (asserted above).

### Solution 20: Split Into Runs

```js
const assert = require('node:assert/strict');

function splitIntoRuns(text) {
  const runs = [];
  let start = 0;
  while (start < text.length) {
    let end = start + 1;
    while (end < text.length && text[end] === text[start]) {
      end += 1; // the run continues while the letter repeats
    }
    runs.push(text.slice(start, end));
    start = end; // the next run begins where this one ended
  }
  return runs;
}

assert.deepEqual(splitIntoRuns('aaabcc'), ['aaa', 'b', 'cc']);
assert.deepEqual(splitIntoRuns('abc'), ['a', 'b', 'c']);
assert.deepEqual(splitIntoRuns(''), []); // no runs at all
assert.deepEqual(splitIntoRuns('zzzz'), ['zzzz']); // additional test: one long run
assert.deepEqual(splitIntoRuns('abba'), ['a', 'bb', 'a']); // a letter can return in a later run
console.log('Solution 20: all tests passed');
```

**Approach:** The same shape as a tokenizer: from `start`, an inner loop moves `end` while the next character repeats the letter at `start`. One `slice` cuts the run, and `start` jumps to `end`. Because `end` begins at `start + 1`, every run has at least one character and the loop always moves forward.

**Dry run:** `splitIntoRuns('aaabcc')`:

| `start` | `end` walks to | Run pushed | `runs` |
|---|---|---|---|
| 0 | 3 (`text[3]` is `b`) | `aaa` | `['aaa']` |
| 3 | 4 (`text[4]` is `c`) | `b` | `['aaa', 'b']` |
| 4 | 6 (the end) | `cc` | `['aaa', 'b', 'cc']` |

**Time complexity:** O(n), where n is `text.length`: `end` only moves forward and each run is sliced once.

**Space complexity:** O(n) for the result strings in total.

**Edge cases:** Empty text gives `[]`; a single repeated letter gives one run; equal letters that are not adjacent form separate runs.

**Additional test:** `splitIntoRuns('abba')` is `['a', 'bb', 'a']` (asserted above).

### Solution 21: Rotation Offset

```js
const assert = require('node:assert/strict');

function rotationOffset(original, candidate) {
  if (original.length !== candidate.length) {
    return -1;
  }
  const doubled = original + original; // contains every rotation of original
  for (let start = 0; start <= doubled.length - candidate.length; start += 1) {
    let offset = 0;
    while (offset < candidate.length && doubled[start + offset] === candidate[offset]) {
      offset += 1;
    }
    if (offset === candidate.length) {
      return start; // the first match is the smallest rotation offset
    }
  }
  return -1;
}

assert.equal(rotationOffset('abcde', 'cdeab'), 2);
assert.equal(rotationOffset('abab', 'baba'), 1);
assert.equal(rotationOffset('abc', 'acb'), -1);
assert.equal(rotationOffset('abcde', 'abcde'), 0); // additional test: rotation by zero
assert.equal(rotationOffset('', ''), 0); // empty strings
assert.equal(rotationOffset('abc', 'ab'), -1); // different lengths
console.log('Solution 21: all tests passed');
```

**Approach:** If `candidate` is a rotation, it appears inside `original + original`, because rotating means cutting the circle at some point and reading on. The first occurrence index is the smallest left-rotation offset. We reuse the naive search loop on the doubled text and check the lengths first, which rules out most non-rotations cheaply.

**Dry run:** `rotationOffset('abab', 'baba')`; `doubled` is `abababab`:

| `start` | letters compared | `offset` reached | Result |
|---|---|---|---|
| 0 | `a` vs `b` | 0 | no match |
| 1 | `b`, `a`, `b`, `a` all equal | 4 | equals the length: return 1 |

**Time complexity:** O(n²) worst case, where n is `original.length`: up to n + 1 starts, each up to n comparisons, plus O(n) to build `doubled`.

**Space complexity:** O(n) for the doubled string.

**Edge cases:** Different lengths return `-1`; two empty strings give `0`; for strings with repeated blocks, such as `abab`, the **smallest** offset is returned because the search returns the first match.

**Additional test:** `rotationOffset('abcde', 'abcde')` is `0` (asserted above).

### Solution 22: Builder Undo

```js
const assert = require('node:assert/strict');

class UndoBuilder {
  constructor() {
    this.pieces = [];
  }

  append(text) {
    this.pieces.push(text);
    return this;
  }

  removeLast(count) {
    let remaining = count;
    while (remaining > 0 && this.pieces.length > 0) {
      const last = this.pieces[this.pieces.length - 1];
      if (last.length <= remaining) {
        this.pieces.pop(); // the whole piece goes
        remaining -= last.length;
      } else {
        this.pieces[this.pieces.length - 1] = last.slice(0, last.length - remaining);
        remaining = 0; // only the tail of this piece goes
      }
    }
    return count - remaining;
  }

  toString() {
    return this.pieces.join('');
  }
}

const builder = new UndoBuilder().append('hello').append(' world');
assert.equal(builder.removeLast(3), 3);
assert.equal(builder.toString(), 'hello wo');
assert.equal(builder.removeLast(100), 8);
assert.equal(builder.toString(), '');
assert.equal(builder.removeLast(5), 0); // nothing left to remove
const other = new UndoBuilder().append('ab').append('').append('cd');
assert.equal(other.removeLast(3), 3); // additional test: crosses an empty piece
assert.equal(other.toString(), 'a');
console.log('Solution 22: all tests passed');
```

**Approach:** We never join. Starting from the last piece, a piece that fits inside what is left to remove is dropped with `pop`; the first piece that is too long is trimmed with one `slice` and the work stops. The number removed is the requested count minus whatever could not be removed.

**Dry run:** pieces `['hello', ' world']`, then `removeLast(3)`, then `removeLast(100)`:

| Call | Step | `last` | `pieces` after | `remaining` |
|---|---|---|---|---|
| `removeLast(3)` | 1 | ` world` (6 > 3) | `['hello', ' wo']` | 0 |
| `removeLast(100)` | 1 | ` wo` (3 <= 100) | `['hello']` | 97 |
| `removeLast(100)` | 2 | `hello` (5 <= 97) | `[]` | 92 |

The second call returns `100 - 92 = 8`.

**Time complexity:** O(p + t), where p is the number of pieces dropped and t is the length of the one trimmed piece. It does not depend on the total text length.

**Space complexity:** O(1) auxiliary (plus the trimmed piece).

**Edge cases:** `count` larger than the text removes everything and returns the real total; `count` of 0 changes nothing; empty pieces are dropped without counting anything.

**Additional test:** removing 3 from `ab`, empty, `cd` leaves `a` (asserted above).

### Solution 23: Fix the Stale Cache

```js
const assert = require('node:assert/strict');

class CachedBuilder {
  constructor() {
    this.pieces = [];
    this.cached = null;
  }

  append(text) {
    this.pieces.push(text);
    this.cached = null; // the saved text no longer matches the pieces
    return this;
  }

  clear() {
    this.pieces = [];
    this.cached = null; // same reason
  }

  toString() {
    if (this.cached === null) {
      this.cached = this.pieces.join('');
    }
    return this.cached;
  }
}

const builder = new CachedBuilder();
builder.append('ab');
assert.equal(builder.toString(), 'ab');
builder.append('c');
assert.equal(builder.toString(), 'abc');
builder.clear();
assert.equal(builder.toString(), '');
builder.append('x'); // additional test: the cache is dropped and rebuilt
assert.equal(builder.cached, null);
assert.equal(builder.toString(), 'x');
assert.equal(builder.cached, 'x'); // and kept again until the next change
console.log('Solution 23: all tests passed');
```

**Approach:** A cache is only correct while the data it was made from is unchanged. So **every** method that changes `pieces` must throw the saved text away. There are two such methods here, `append` and `clear`. Setting `cached` back to `null` makes the next `toString()` join again, and then the result is saved once more.

**Dry run:** the sequence from the problem:

| Call | `pieces` | `cached` | Returned |
|---|---|---|---|
| `append('ab')` | `['ab']` | `null` | the builder |
| `toString()` | `['ab']` | `'ab'` | `'ab'` |
| `append('c')` | `['ab', 'c']` | `null` | the builder |
| `toString()` | `['ab', 'c']` | `'abc'` | `'abc'` |
| `clear()` | `[]` | `null` | nothing |
| `toString()` | `[]` | `''` | `''` |

**Time complexity:** `append` and `clear` are O(1) amortized; `toString` is O(L) only when the cache is empty and O(1) otherwise, where L is the total length.

**Space complexity:** O(L) for the pieces plus up to O(L) for the cached text.

**Edge cases:** Clearing an empty builder; calling `toString()` twice in a row (the second call uses the cache); a builder that was never changed.

**Additional test:** after `append('x')` the cache is `null`, and after `toString()` it holds `'x'` (asserted above).

### Solution 24: Replace All by Hand

```js
const assert = require('node:assert/strict');

function replaceEvery(text, find, replacement) {
  if (find.length === 0) {
    return text;
  }
  const pieces = [];
  let copiedUpTo = 0; // everything before this index is already in pieces
  let start = 0;
  while (start <= text.length - find.length) {
    let offset = 0;
    while (offset < find.length && text[start + offset] === find[offset]) {
      offset += 1;
    }
    if (offset === find.length) {
      pieces.push(text.slice(copiedUpTo, start));
      pieces.push(replacement);
      start += find.length;
      copiedUpTo = start;
    } else {
      start += 1;
    }
  }
  pieces.push(text.slice(copiedUpTo)); // the tail after the last match
  return pieces.join('');
}

assert.equal(replaceEvery('banana', 'an', 'AN'), 'bANANa');
assert.equal(replaceEvery('aaaa', 'aa', 'b'), 'bb');
assert.equal(replaceEvery('abc', 'b', ''), 'ac');
assert.equal(replaceEvery('abc', 'x', 'y'), 'abc'); // no match
assert.equal(replaceEvery('abc', '', 'y'), 'abc'); // empty find
assert.equal(replaceEvery('a-b-c', '-', '--'), 'a--b--c'); // additional test: longer replacement
console.log('Solution 24: all tests passed');
```

**Approach:** Search with the naive loop. Instead of editing the text, we collect pieces: the untouched stretch before each match and then the replacement. `copiedUpTo` marks how far the text has been copied into the pieces. One `join` at the end writes every output character once, so the building cost stays O(output length), not quadratic.

**Dry run:** `replaceEvery('banana', 'an', 'AN')`:

| `start` | Match? | Pieces pushed | `start` after | `copiedUpTo` |
|---|---|---|---|---|
| 0 | `b` vs `a`: no | | 1 | 0 |
| 1 | `an`: yes | `b`, `AN` | 3 | 3 |
| 3 | `an`: yes | (empty text), `AN` | 5 | 5 |
| 5 | loop ends (`5 > 4`) | | | |

After the loop the tail `a` is pushed, and `b` + `AN` + `AN` + `a` is `bANANa`.

**Time complexity:** O(n · m) for the search plus O(n + output) for the building, where n is `text.length` and m is `find.length`.

**Space complexity:** O(n + output) for the pieces and the result.

**Edge cases:** No match returns the same text; an empty `find` returns the text; overlapping candidates (`aaaa` with `aa`) are replaced left to right without overlap.

**Additional test:** `replaceEvery('a-b-c', '-', '--')` is `'a--b--c'` (asserted above).

### Solution 25: Wildcard Search

```js
const assert = require('node:assert/strict');

function findWithWildcard(text, pattern) {
  for (let start = 0; start <= text.length - pattern.length; start += 1) {
    let offset = 0;
    while (offset < pattern.length) {
      const isWildcard = pattern[offset] === '?';
      if (!isWildcard && text[start + offset] !== pattern[offset]) {
        break; // a real mismatch ends this start
      }
      offset += 1;
    }
    if (offset === pattern.length) {
      return start;
    }
  }
  return -1;
}

assert.equal(findWithWildcard('banana', 'n?n'), 2);
assert.equal(findWithWildcard('abc', '?c'), 1);
assert.equal(findWithWildcard('abc', 'abcd'), -1);
assert.equal(findWithWildcard('xyz', '???'), 0); // additional test: all wildcards
assert.equal(findWithWildcard('abc', ''), 0); // empty pattern
assert.equal(findWithWildcard('abc', 'a?d'), -1); // wildcard in the middle, real mismatch after
console.log('Solution 25: all tests passed');
```

**Approach:** The search is unchanged except for the comparison: a position is acceptable when the pattern character is `?` or equals the text character. We stop an attempt at the first position that is **not** a wildcard and differs.

**Dry run:** `findWithWildcard('banana', 'n?n')`:

| `start` | `offset` 0 | `offset` 1 | `offset` 2 | Result |
|---|---|---|---|---|
| 0 | `b` vs `n`: break | | | no match |
| 1 | `a` vs `n`: break | | | no match |
| 2 | `n`=`n` | `?` accepts `a` | `n`=`n` | `offset` is 3: return 2 |

**Time complexity:** O(n · m), where n is `text.length` and m is `pattern.length`.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty pattern returns 0; a pattern made only of `?` matches at 0 if the text is long enough; a pattern longer than the text returns -1.

**Additional test:** `findWithWildcard('xyz', '???')` is `0` (asserted above).

### Solution 26: Whole Word Search

```js
const assert = require('node:assert/strict');

function isLetter(char) {
  return (char >= 'a' && char <= 'z') || (char >= 'A' && char <= 'Z');
}

function findWholeWord(text, word) {
  for (let start = 0; start <= text.length - word.length; start += 1) {
    let offset = 0;
    while (offset < word.length && text[start + offset] === word[offset]) {
      offset += 1;
    }
    if (offset === word.length) {
      const end = start + word.length;
      const startsWord = start === 0 || !isLetter(text[start - 1]);
      const endsWord = end === text.length || !isLetter(text[end]);
      if (startsWord && endsWord) {
        return start;
      }
    }
  }
  return -1;
}

assert.equal(findWholeWord('a cat sat', 'cat'), 2);
assert.equal(findWholeWord('concat cat', 'cat'), 7);
assert.equal(findWholeWord('the cat sat on the mat', 'at'), -1);
assert.equal(findWholeWord('cat', 'cat'), 0); // the whole text is the word
assert.equal(findWholeWord('cats', 'cat'), -1); // additional test: a letter follows
assert.equal(findWholeWord('dog,cat', 'cat'), 4); // a comma is not a letter
console.log('Solution 26: all tests passed');
```

**Approach:** The naive search finds each place where the letters match. For a match we then look at the neighbours: the character before the start and the character after the end must be absent (the text edge) or not a letter. If they pass, we have a whole word; otherwise the loop simply moves on to the next start, because the same letters may appear again later.

**Dry run:** `findWholeWord('concat cat', 'cat')`:

| `start` | Letters match? | `startsWord` | `endsWord` | Result |
|---|---|---|---|---|
| 3 (first `cat`) | yes | false (`n` is a letter) | true (space) | rejected |
| 7 | yes | true (space) | true (end of text) | return 7 |

(Starts 0 to 2 and 4 to 6 fail on a letter mismatch.)

**Time complexity:** O(n · m), where n is `text.length` and m is `word.length`: each accepted or rejected match adds only O(1) extra work.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A word at the start or the end of the text has no neighbour on one side, which counts as a boundary; digits and punctuation are not letters.

**Additional test:** `findWholeWord('cats', 'cat')` is `-1` (asserted above).

### Solution 27: Count the Slicing Palindrome Copies

```js
const assert = require('node:assert/strict');

function copiesInSlicingPalindrome(text) {
  let copies = 0;
  let rest = text;
  while (rest.length >= 2 && rest[0] === rest[rest.length - 1]) {
    rest = rest.slice(1, -1); // a new, shorter string
    copies += rest.length; // the copy model: its characters were written out
  }
  return copies;
}

assert.equal(copiesInSlicingPalindrome('level'), 4);
assert.equal(copiesInSlicingPalindrome('abca'), 2);
assert.equal(copiesInSlicingPalindrome('a'), 0);
assert.equal(copiesInSlicingPalindrome(''), 0); // empty text
assert.equal(copiesInSlicingPalindrome('a'.repeat(1000)), 249500); // additional test: about n squared / 4
console.log('Solution 27: all tests passed');
```

**Approach:** The recursion is "check both ends, then handle the middle". A loop does the same: while the ends match, replace `rest` by its middle (a `slice`) and add the length of the new string. For a palindrome of n letters the slices have lengths n - 2, n - 4, ... so the total grows like n² / 4: quadratic, although only n / 2 comparisons are needed.

**Dry run:** `copiesInSlicingPalindrome('level')`:

| Step | `rest` | Ends equal? | `rest` after `slice(1, -1)` | `copies` |
|---|---|---|---|---|
| 1 | `level` | `l` = `l` | `eve` | 3 |
| 2 | `eve` | `e` = `e` | `v` | 4 |
| 3 | `v` | length < 2: stop | | 4 |

**Time complexity:** O(n²) characters written in the copy model, where n is `text.length`.

**Space complexity:** O(n) for the current `rest`.

**Edge cases:** Empty and one-letter text copy nothing; a mismatch stops the process early (`abca` copies only 2).

**Additional test:** a 1,000-letter palindrome writes 249,500 characters (asserted above).

#### Improved approach: indexes instead of slices

```js
const assert = require('node:assert/strict');

function isPalindromeByIndexes(text) {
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

assert.equal(isPalindromeByIndexes('level'), true);
assert.equal(isPalindromeByIndexes('abca'), false);
assert.equal(isPalindromeByIndexes(''), true);
assert.equal(isPalindromeByIndexes('a'.repeat(100000)), true); // no copies, so this is instant
console.log('Improved approach: all tests passed');
```

**Trade-offs:** Two numbers replace all the substrings, so the check reads each character at most once and copies nothing: O(n) time and O(1) auxiliary space, against O(n²) writes for the slicing version. The recursive slicing code is shorter to write, but it only stays fast for short texts.

### Solution 28: Palindrome Across Two Pieces

```js
const assert = require('node:assert/strict');

function isPalindromeOfJoin(first, second) {
  const total = first.length + second.length;
  function charAtJoined(index) {
    if (index < first.length) {
      return first[index];
    }
    return second[index - first.length]; // continue counting inside the second piece
  }
  for (let left = 0, right = total - 1; left < right; left += 1, right -= 1) {
    if (charAtJoined(left) !== charAtJoined(right)) {
      return false;
    }
  }
  return true;
}

assert.equal(isPalindromeOfJoin('race', 'car'), true);
assert.equal(isPalindromeOfJoin('ab', 'ab'), false);
assert.equal(isPalindromeOfJoin('', 'aba'), true);
assert.equal(isPalindromeOfJoin('', ''), true); // nothing at all
assert.equal(isPalindromeOfJoin('ab', 'a'), true); // additional test: odd total length (the text is aba)
assert.equal(isPalindromeOfJoin('ab', 'c'), false);
assert.equal(isPalindromeOfJoin('aba', ''), true);
console.log('Solution 28: all tests passed');
```

**Approach:** The two strings form a virtual row of `total` characters. `charAtJoined` translates a virtual index into the right piece, so no joined string is ever created. The usual mirror comparison then runs on virtual positions, moving `left` and `right` toward each other until they meet.

**Dry run:** `isPalindromeOfJoin('race', 'car')`, `total` is 7:

| `left` | `right` | `charAtJoined(left)` | `charAtJoined(right)` | Equal? |
|---|---|---|---|---|
| 0 | 6 | `r` (`first[0]`) | `r` (`second[2]`) | yes |
| 1 | 5 | `a` (`first[1]`) | `a` (`second[1]`) | yes |
| 2 | 4 | `c` (`first[2]`) | `c` (`second[0]`) | yes |
| 3 | 3 | loop ends | | |

**Time complexity:** O(n), where n is `first.length + second.length`.

**Space complexity:** O(1) auxiliary, against O(n) for creating `first + second`.

**Edge cases:** Both pieces empty (a palindrome); one piece empty; an odd total length where the middle character is never compared.

**Additional test:** `isPalindromeOfJoin('ab', 'a')` is `true` (asserted above), because `ab` + `a` is `aba`.


### Solution 29: Subsequence Positions

```js
const assert = require('node:assert/strict');

function subsequencePositions(text, pattern) {
  const positions = [];
  for (let i = 0; i < text.length && positions.length < pattern.length; i += 1) {
    if (text[i] === pattern[positions.length]) {
      positions.push(i); // the earliest place for this pattern letter
    }
  }
  return positions.length === pattern.length ? positions : null;
}

assert.deepEqual(subsequencePositions('abcde', 'ace'), [0, 2, 4]);
assert.deepEqual(subsequencePositions('abcabc', 'cb'), [2, 4]);
assert.equal(subsequencePositions('abc', 'd'), null);
assert.deepEqual(subsequencePositions('abc', ''), []); // empty pattern
assert.equal(subsequencePositions('ab', 'ba'), null); // additional test: the order matters
console.log('Solution 29: all tests passed');
```

**Approach:** One walk through `text`. The length of `positions` is the number of pattern letters found so far, so `pattern[positions.length]` is the letter we are waiting for. When the text letter equals it, we record the index and start waiting for the next one. Taking the earliest match never hurts, because it leaves the longest remaining stretch of text for the other letters.

**Dry run:** `subsequencePositions('abcabc', 'cb')`:

| `i` | `text[i]` | Waiting for | `positions` after |
|---|---|---|---|
| 0 | `a` | `c` | `[]` |
| 1 | `b` | `c` | `[]` |
| 2 | `c` | `c` | `[2]` |
| 3 | `a` | `b` | `[2]` |
| 4 | `b` | `b` | `[2, 4]` |

`positions` is now as long as the pattern, so the loop ends and the array is returned.

**Time complexity:** O(n), where n is `text.length`: one pass.

**Space complexity:** O(m) for the result, where m is `pattern.length`.

**Edge cases:** An empty pattern returns `[]` at once (the loop condition is false); letters in the wrong order return `null`.

**Additional test:** `subsequencePositions('ab', 'ba')` is `null` (asserted above).

### Solution 30: Runs Back to Text

```js
const assert = require('node:assert/strict');

function runsToText(runs) {
  const pieces = [];
  for (const run of runs) {
    pieces.push(run[0].repeat(run[1])); // one piece per run
  }
  return pieces.join(''); // one join at the end
}

assert.equal(runsToText([['a', 3], ['b', 1], ['c', 2]]), 'aaabcc');
assert.equal(runsToText([['x', 0], ['y', 2]]), 'yy');
assert.equal(runsToText([]), '');
assert.equal(runsToText([['a', 2], ['a', 3]]), 'aaaaa'); // additional test: neighbours with the same letter
console.log('Solution 30: all tests passed');
```

**Approach:** Each pair `[letter, count]` becomes its own small piece, and the pieces are joined once. That keeps the cost proportional to the output length. Gluing every run onto a growing string with `+=` would copy the earlier runs again at every step.

**Dry run:** `runsToText([['a', 3], ['b', 1]])`:

| `run` | Piece pushed | `pieces` |
|---|---|---|
| `['a', 3]` | `aaa` | `['aaa']` |
| `['b', 1]` | `b` | `['aaa', 'b']` |

`join('')` returns `aaab`.

**Time complexity:** O(r + L), where r is the number of runs and L is the length of the expanded text.

**Space complexity:** O(L) for the pieces and the result.

**Edge cases:** An empty list gives `''`; a count of 0 gives an empty piece; two neighbouring runs with the same letter simply produce a longer run of that letter.

**Additional test:** `runsToText([['a', 2], ['a', 3]])` is `'aaaaa'` (asserted above).

### Solution 31: Index Into Compressed Text

```js
const assert = require('node:assert/strict');

function charAtInRuns(runs, index) {
  if (index < 0) {
    return null;
  }
  let remaining = index; // how many positions are still to be skipped
  for (const run of runs) {
    if (remaining < run[1]) {
      return run[0]; // the wanted position lies inside this run
    }
    remaining -= run[1];
  }
  return null; // we walked past every run
}

const runs = [['a', 3], ['b', 1], ['c', 2]];
assert.equal(charAtInRuns(runs, 3), 'b');
assert.equal(charAtInRuns(runs, 5), 'c');
assert.equal(charAtInRuns(runs, 6), null);
assert.equal(charAtInRuns(runs, 0), 'a');
assert.equal(charAtInRuns(runs, -1), null); // negative index
assert.equal(charAtInRuns([['x', 0], ['y', 2]], 0), 'y'); // additional test: a run of count 0
assert.equal(charAtInRuns([['z', 1000000000]], 999999999), 'z'); // a huge text, never expanded
console.log('Solution 31: all tests passed');
```

**Approach:** Each run covers a block of positions. Starting with `remaining = index`, we skip whole runs by subtracting their counts. The first run whose count is larger than what remains contains the wanted position, so its character is the answer. Nothing is expanded, so a text with a billion characters is as cheap as a short one.

**Dry run:** `charAtInRuns([['a', 3], ['b', 1], ['c', 2]], 5)`:

| `run` | `remaining` before | `remaining < count`? | Action | `remaining` after |
|---|---|---|---|---|
| `['a', 3]` | 5 | no | subtract 3 | 2 |
| `['b', 1]` | 2 | no | subtract 1 | 1 |
| `['c', 2]` | 1 | yes | return `c` | |

**Time complexity:** O(r), where r is the number of runs.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A negative index or an index at or beyond the total length returns `null`; runs with count 0 are skipped because `0` is never larger than `remaining`.

**Additional test:** a run of count 0 is skipped, and a run of one billion is handled at once (both asserted above).

### Solution 32: Concatenate Run Lists

```js
const assert = require('node:assert/strict');

function concatRuns(left, right) {
  const result = [];
  for (const run of left) {
    result.push([run[0], run[1]]); // copy the pair, so the caller's data is never changed
  }
  let firstRightIndex = 0;
  if (left.length > 0 && right.length > 0 && left[left.length - 1][0] === right[0][0]) {
    result[result.length - 1][1] += right[0][1]; // merge at the seam
    firstRightIndex = 1;
  }
  for (let i = firstRightIndex; i < right.length; i += 1) {
    result.push([right[i][0], right[i][1]]);
  }
  return result;
}

const left = [['a', 2], ['b', 1]];
const right = [['b', 3], ['c', 1]];
assert.deepEqual(concatRuns(left, right), [['a', 2], ['b', 4], ['c', 1]]);
assert.deepEqual(left, [['a', 2], ['b', 1]]); // the inputs are unchanged
assert.deepEqual(right, [['b', 3], ['c', 1]]);
assert.deepEqual(concatRuns([['a', 1]], [['b', 1]]), [['a', 1], ['b', 1]]);
assert.deepEqual(concatRuns([], [['a', 1]]), [['a', 1]]);
assert.deepEqual(concatRuns([['a', 1]], []), [['a', 1]]); // additional test
assert.deepEqual(concatRuns([['a', 1]], [['a', 1]]), [['a', 2]]);
console.log('Solution 32: all tests passed');
```

**Approach:** Both lists are tidy (no equal neighbours inside), so the only possible merge is where the two lists meet. We copy `left`, compare the last character of `left` with the first of `right`, and either add the counts or keep the right pair, then copy the rest of `right`. Copying the pairs (not only the outer array) is essential: the inner arrays are objects, and changing a shared one would change the caller's data.

**Dry run:** `concatRuns([['a', 2], ['b', 1]], [['b', 3], ['c', 1]])`:

| Step | `result` | Note |
|---|---|---|
| copy `left` | `[['a', 2], ['b', 1]]` | new pairs |
| seam check | | last left `b` equals first right `b` |
| merge | `[['a', 2], ['b', 4]]` | `1 + 3`; `firstRightIndex` becomes 1 |
| copy `right[1]` | `[['a', 2], ['b', 4], ['c', 1]]` | |

**Time complexity:** O(r1 + r2), where r1 and r2 are the numbers of runs in the two lists.

**Space complexity:** O(r1 + r2) for the new list.

**Edge cases:** An empty list on either side (no seam to check); equal characters at the seam; different characters at the seam; the inputs staying unchanged.

**Additional test:** `concatRuns([['a', 1]], [])` returns a copy of the left list (asserted above).

### Solution 33: Repeat by Doubling

```js
const assert = require('node:assert/strict');

function repeatByDoubling(text, times) {
  if (times === 0) {
    return { text: '', concatenations: 0 };
  }
  if (times === 1) {
    return { text, concatenations: 0 };
  }
  const half = repeatByDoubling(text, Math.floor(times / 2));
  let result = half.text + half.text; // one concatenation doubles the length
  let concatenations = half.concatenations + 1;
  if (times % 2 === 1) {
    result = result + text; // an odd count needs one more copy
    concatenations += 1;
  }
  return { text: result, concatenations };
}

assert.deepEqual(repeatByDoubling('ab', 5), { text: 'ababababab', concatenations: 3 });
assert.deepEqual(repeatByDoubling('ab', 8), { text: 'abababababababab', concatenations: 3 });
assert.deepEqual(repeatByDoubling('x', 0), { text: '', concatenations: 0 });
assert.deepEqual(repeatByDoubling('x', 1), { text: 'x', concatenations: 0 });
const big = repeatByDoubling('ab', 1000); // additional test: 14 operations instead of 999
assert.equal(big.text, 'ab'.repeat(1000));
assert.equal(big.concatenations, 14);
console.log('Solution 33: all tests passed');
```

**Approach:** Two copies of half the answer make the whole answer, so one `+` doubles the length. The recursion halves `times` each time, so it has about `log2(times)` levels, and each level uses one `+` (two when `times` is odd). In the copy model the characters written also stay small: each level writes about as many characters as its result has, and the sizes halve level by level, so the total is O(output length). A loop of `times - 1` appends writes about `times² / 2` units of text.

**Dry run:** `repeatByDoubling('ab', 5)`:

| Call | `half` used | `+` operations in this call | Result |
|---|---|---|---|
| `times = 1` | none | 0 | `ab` |
| `times = 2` | the result for 1 | 1 (`ab` + `ab`) | `abab` |
| `times = 5` | the result for 2 | 1 (`abab` + `abab`) and 1 (odd: `+ ab`) | `ababababab` |

The total is 1 + 1 + 1 = 3.

**Time complexity:** O(log t) concatenations, where t is `times`; O(L) characters written in the copy model, where L is the output length.

**Space complexity:** O(L) for the result, plus O(log t) for the recursion.

**Edge cases:** `times` of 0 and 1 (no `+`); an empty `text`; powers of two (no odd steps).

**Additional test:** 1,000 repeats use 14 concatenations and equal `'ab'.repeat(1000)` (asserted above).

### Solution 34: Shortest Palindrome by Appending

```js
const assert = require('node:assert/strict');

function isPalindromeRange(text, from, to) {
  let left = from;
  let right = to;
  while (left < right) {
    if (text[left] !== text[right]) {
      return false;
    }
    left += 1;
    right -= 1;
  }
  return true;
}

function shortestPalindromeByAppending(text) {
  for (let start = 0; start < text.length; start += 1) {
    if (isPalindromeRange(text, start, text.length - 1)) {
      const pieces = [text];
      for (let i = start - 1; i >= 0; i -= 1) {
        pieces.push(text[i]); // mirror the part before the palindromic suffix
      }
      return pieces.join('');
    }
  }
  return text; // only the empty text gets here
}

assert.equal(shortestPalindromeByAppending('abc'), 'abcba');
assert.equal(shortestPalindromeByAppending('aab'), 'aabaa');
assert.equal(shortestPalindromeByAppending('aba'), 'aba');
assert.equal(shortestPalindromeByAppending(''), ''); // empty text
assert.equal(shortestPalindromeByAppending('abca'), 'abcacba'); // additional test
assert.equal(shortestPalindromeByAppending('a'), 'a');
console.log('Solution 34: all tests passed');
```

**Approach:** Whatever we append, the final text reads the same backwards. The longest suffix of `text` that is already a palindrome can serve as the middle, and only the characters before it need a mirror image at the end. Trying `start = 0, 1, 2, ...` finds the longest palindromic suffix first (a one-letter suffix always works, so the loop always succeeds for non-empty text). The palindrome check uses two indexes, so no substrings are created.

**Dry run:** `shortestPalindromeByAppending('abc')`:

| `start` | Suffix | Palindrome? | Action |
|---|---|---|---|
| 0 | `abc` | no | continue |
| 1 | `bc` | no | continue |
| 2 | `c` | yes | append `text[1]` = `b`, then `text[0]` = `a` |

The result is `abc` + `ba` = `abcba`.

**Time complexity:** O(n²), where n is `text.length`: up to n suffix checks of up to n comparisons each. (Faster algorithms exist but are beyond this topic.)

**Space complexity:** O(n) for the result.

**Edge cases:** Empty text; a text that is already a palindrome (`start` is 0, nothing appended); a one-letter text.

**Additional test:** `abca` becomes `abcacba` (asserted above): the longest palindromic suffix is `a`.

### Solution 35: Smallest Rotation

```js
const assert = require('node:assert/strict');

function smallestRotation(text) {
  let best = text; // rotation by 0
  for (let k = 1; k < text.length; k += 1) {
    const candidate = text.slice(k) + text.slice(0, k);
    if (candidate < best) {
      best = candidate;
    }
  }
  return best;
}

assert.equal(smallestRotation('cba'), 'acb');
assert.equal(smallestRotation('bab'), 'abb');
assert.equal(smallestRotation(''), '');
assert.equal(smallestRotation('banana'), 'abanan'); // additional test
assert.equal(smallestRotation('aaa'), 'aaa'); // all rotations equal
assert.equal(smallestRotation('a'), 'a');
console.log('Solution 35: all tests passed');
```

**Approach:** Brute force: there are n rotations, so build each one from two slices and keep the smallest by `<`. The text itself is the starting best, so loop `k` runs from 1. Comparing two strings costs up to their length, and building each rotation costs a copy of n characters.

**Dry run:** `smallestRotation('cba')`:

| `k` | `candidate` | `candidate < best`? | `best` after |
|---|---|---|---|
| (start) | | | `cba` |
| 1 | `ba` + `c` = `bac` | yes | `bac` |
| 2 | `a` + `cb` = `acb` | yes | `acb` |

**Time complexity:** O(n²), where n is `text.length`: n rotations, each costing O(n) to build and O(n) to compare.

**Space complexity:** O(n) auxiliary: the current candidate and the best.

**Edge cases:** Empty text (the loop does not run), one letter, and a text whose rotations are all equal.

**Additional test:** `smallestRotation('banana')` is `'abanan'` (asserted above).

### Solution 36: Build the Worst Case Text

```js
const assert = require('node:assert/strict');

function worstCaseInput(textLength, patternLength) {
  const text = 'a'.repeat(textLength);
  const pattern = 'a'.repeat(patternLength - 1) + 'b'; // matches m - 1 letters, then fails
  return { text, pattern };
}

// Test helper: the naive search from the lesson, returning the index and the comparison count.
function searchWithCount(text, pattern) {
  let comparisons = 0;
  for (let start = 0; start <= text.length - pattern.length; start += 1) {
    let offset = 0;
    while (offset < pattern.length) {
      comparisons += 1;
      if (text[start + offset] !== pattern[offset]) {
        break;
      }
      offset += 1;
    }
    if (offset === pattern.length) {
      return { index: start, comparisons };
    }
  }
  return { index: -1, comparisons };
}

function checkWorstCase(textLength, patternLength) {
  const input = worstCaseInput(textLength, patternLength);
  assert.equal(input.text.length, textLength);
  assert.equal(input.pattern.length, patternLength);
  const result = searchWithCount(input.text, input.pattern);
  assert.equal(result.index, -1); // the pattern is absent
  assert.equal(result.comparisons, (textLength - patternLength + 1) * patternLength);
}

checkWorstCase(10, 4);
checkWorstCase(5, 5);
checkWorstCase(7, 1); // additional test: a one-letter pattern
checkWorstCase(100, 10);
console.log('Solution 36: all tests passed');
```

**Approach:** Every start must run through the entire pattern before failing. If the text is one letter repeated, the first `m - 1` pattern letters (the same repeated letter) match at every start. Making the **last** pattern letter different means the failure happens only after `m - 1` successes, which costs `m` comparisons per start. The pattern is absent because the text contains no `b`.

**Dry run:** `worstCaseInput(10, 4)` gives text `aaaaaaaaaa` and pattern `aaab`; a few starts:

| `start` | Comparisons at this start | Result |
|---|---|---|
| 0 | `a`=`a`, `a`=`a`, `a`=`a`, `a` vs `b` | 4 comparisons, mismatch |
| 1 | the same four | 4 |
| 6 | the same four (the last start, since `10 - 4 = 6`) | 4 |

Seven starts at 4 comparisons each give 28.

**Time complexity:** O(n + m) to build the two strings.

**Space complexity:** O(n + m).

**Edge cases:** `m = 1` gives the pattern `b` against a text of `a`s (n comparisons); `m = n` gives a single start.

**Additional test:** `checkWorstCase(7, 1)` passes (asserted above).

### Solution 37: Anagram Lookup Book

```js
const assert = require('node:assert/strict');

function makeSignature(word) {
  return [...word].sort().join(''); // anagrams share the same sorted letters
}

class AnagramBook {
  constructor(words) {
    this.groups = new Map();
    for (const word of words) {
      const signature = makeSignature(word);
      if (!this.groups.has(signature)) {
        this.groups.set(signature, []);
      }
      this.groups.get(signature).push(word);
    }
  }

  lookup(word) {
    const group = this.groups.get(makeSignature(word));
    if (group === undefined) {
      return [];
    }
    return [...group]; // a copy, so callers cannot change the book
  }
}

const book = new AnagramBook(['listen', 'silent', 'enlist', 'google', 'gogole']);
assert.deepEqual(book.lookup('tinsel'), ['listen', 'silent', 'enlist']);
assert.deepEqual(book.lookup('elgoog'), ['google', 'gogole']);
assert.deepEqual(book.lookup('xyz'), []);
book.lookup('tinsel').push('intruder'); // additional test: changing a result is harmless
assert.deepEqual(book.lookup('tinsel'), ['listen', 'silent', 'enlist']);
assert.deepEqual(new AnagramBook([]).lookup('a'), []); // an empty book
console.log('Solution 37: all tests passed');
```

**Approach:** The sorted letters are a **canonical key**: all anagrams of each other produce the same key, and words that are not anagrams produce different keys. The constructor groups the words in a `Map` from key to list, preserving the given order. A lookup builds one key and reads one list, so it does not scan all the words.

**Dry run:** the constructor on `['listen', 'silent', 'google']`:

| `word` | `signature` | `groups` after |
|---|---|---|
| `listen` | `eilnst` | `eilnst` -> `['listen']` |
| `silent` | `eilnst` | `eilnst` -> `['listen', 'silent']` |
| `google` | `eggloo` | adds `eggloo` -> `['google']` |

`lookup('tinsel')` has the signature `eilnst` and returns a copy of the first list.

**Time complexity:** The constructor is O(W · L log L) for W words of length L (sorting each word). A lookup is O(L log L + k), where k is the number of anagrams returned.

**Space complexity:** O(W · L) for the stored words and keys.

**Edge cases:** An unknown signature returns `[]`; duplicates are kept; an empty book works; the copy protects the stored lists.

**Additional test:** pushing onto a returned list does not change later lookups (asserted above).

### Solution 38: Tokenize an Expression

```js
const assert = require('node:assert/strict');

const SINGLE_OPERATORS = new Set(['+', '-', '*', '/', '(', ')', '<', '>', '=']);
const DOUBLE_OPERATORS = new Set(['<=', '>=', '==', '!=']);

function isDigit(char) {
  return char >= '0' && char <= '9';
}

function isLetter(char) {
  return (char >= 'a' && char <= 'z') || (char >= 'A' && char <= 'Z');
}

function tokenizeExpression(text) {
  const tokens = [];
  let position = 0;
  while (position < text.length) {
    const char = text[position];
    if (char === ' ') {
      position += 1;
    } else if (isDigit(char)) {
      let end = position;
      while (end < text.length && isDigit(text[end])) {
        end += 1;
      }
      if (end + 1 < text.length && text[end] === '.' && isDigit(text[end + 1])) {
        end += 1; // take the dot only when a digit follows it
        while (end < text.length && isDigit(text[end])) {
          end += 1;
        }
      }
      tokens.push({ type: 'number', text: text.slice(position, end) });
      position = end;
    } else if (isLetter(char) || char === '_') {
      let end = position + 1;
      while (end < text.length && (isLetter(text[end]) || isDigit(text[end]) || text[end] === '_')) {
        end += 1;
      }
      tokens.push({ type: 'name', text: text.slice(position, end) });
      position = end;
    } else {
      const pair = text.slice(position, position + 2);
      if (DOUBLE_OPERATORS.has(pair)) {
        tokens.push({ type: 'op', text: pair }); // two-character operators first
        position += 2;
      } else if (SINGLE_OPERATORS.has(char)) {
        tokens.push({ type: 'op', text: char });
        position += 1;
      } else {
        throw new Error('Unexpected character: ' + char);
      }
    }
  }
  return tokens;
}

assert.deepEqual(tokenizeExpression('x1 >= 3.5'), [
  { type: 'name', text: 'x1' },
  { type: 'op', text: '>=' },
  { type: 'number', text: '3.5' },
]);
assert.deepEqual(tokenizeExpression(''), []);
assert.throws(() => tokenizeExpression('2 $ 3'), { message: 'Unexpected character: $' });
assert.throws(() => tokenizeExpression('3.'), { message: 'Unexpected character: .' }); // additional test
assert.deepEqual(tokenizeExpression('(a+10)*2').map((token) => token.text), ['(', 'a', '+', '10', ')', '*', '2']);
assert.deepEqual(tokenizeExpression('a!=b').map((token) => token.text), ['a', '!=', 'b']);
console.log('Solution 38: all tests passed');
```

**Approach:** A scanner with a `position`. The first character decides the kind of token: a digit starts a number (with an optional fraction), a letter or `_` starts a name, and anything else must be an operator. For operators we try the two-character forms first, because `>=` must not be read as `>` followed by `=`. Every branch moves `position` forward, and an unknown character throws.

**Dry run:** `tokenizeExpression('x1 >= 3.5')`:

| `position` | `char` | Branch | Token | `position` after |
|---|---|---|---|---|
| 0 | `x` | name; `end` walks over `x1` | `name x1` | 2 |
| 2 | space | skip | | 3 |
| 3 | `>` | pair `>=` is a double operator | `op >=` | 5 |
| 5 | space | skip | | 6 |
| 6 | `3` | number; digits `3`, a dot followed by a digit, then `5` | `number 3.5` | 9 |

**Time complexity:** O(n), where n is `text.length`: every character is consumed once.

**Space complexity:** O(n) for the tokens.

**Edge cases:** Empty text; a dot not followed by a digit (`3.`) fails at the dot; a lone `!` is not an operator; names may contain digits after their first letter.

**Additional test:** `tokenizeExpression('3.')` throws `Unexpected character: .` (asserted above).

### Solution 39: Parse a Duration

```js
const assert = require('node:assert/strict');

const SECONDS_PER_UNIT = { d: 86400, h: 3600, m: 60, s: 1 };

function isDigit(char) {
  return char >= '0' && char <= '9';
}

function parseDurationSeconds(text) {
  let total = 0;
  let position = 0;
  while (position < text.length) {
    let end = position;
    while (end < text.length && isDigit(text[end])) {
      end += 1;
    }
    if (end === position) {
      throw new Error('Bad duration'); // a unit with no digits before it
    }
    if (end === text.length || !Object.hasOwn(SECONDS_PER_UNIT, text[end])) {
      throw new Error('Bad duration'); // digits with no unit, or an unknown unit
    }
    total += Number(text.slice(position, end)) * SECONDS_PER_UNIT[text[end]];
    position = end + 1; // continue after the unit letter
  }
  return total;
}

assert.equal(parseDurationSeconds('1h30m15s'), 5415);
assert.equal(parseDurationSeconds('2d'), 172800);
assert.equal(parseDurationSeconds('90s'), 90);
assert.equal(parseDurationSeconds(''), 0);
assert.equal(parseDurationSeconds('1h1h'), 7200); // additional test: repeated units add up
assert.throws(() => parseDurationSeconds('12'), { message: 'Bad duration' });
assert.throws(() => parseDurationSeconds('5x'), { message: 'Bad duration' });
assert.throws(() => parseDurationSeconds('h'), { message: 'Bad duration' });
console.log('Solution 39: all tests passed');
```

**Approach:** Each round reads one pair. First the digits (`end` moves over them); there must be at least one. The character right after them must exist and be a key of the unit table; `Object.hasOwn` makes sure that names such as `toString` do not count as units. The pair adds `number * secondsPerUnit` to the total, and `position` moves past the unit letter.

**Dry run:** `parseDurationSeconds('1h30m15s')`:

| `position` | Digits | Unit | Added | `total` |
|---|---|---|---|---|
| 0 | `1` | `h` (3600) | 3600 | 3600 |
| 2 | `30` | `m` (60) | 1800 | 5400 |
| 5 | `15` | `s` (1) | 15 | 5415 |

**Time complexity:** O(n), where n is `text.length`.

**Space complexity:** O(1) auxiliary (the unit table has a fixed size).

**Edge cases:** Empty text is 0; digits at the very end (`12`) have no unit; a unit alone (`h`) has no digits; an unknown unit (`5x`) throws.

**Additional test:** `parseDurationSeconds('1h1h')` is `7200` (asserted above).

### Solution 40: Fill the Template

```js
const assert = require('node:assert/strict');

function fillTemplate(template, values) {
  const pieces = [];
  let position = 0;
  while (position < template.length) {
    if (template[position] === '{') {
      let close = position + 1;
      while (close < template.length && template[close] !== '}' && template[close] !== '{') {
        close += 1;
      }
      if (close < template.length && template[close] === '}') {
        const name = template.slice(position + 1, close);
        if (Object.hasOwn(values, name)) {
          pieces.push(String(values[name]));
        } else {
          pieces.push(template.slice(position, close + 1)); // unknown: keep it as written
        }
        position = close + 1;
      } else {
        pieces.push('{'); // never closed: an ordinary character
        position += 1;
      }
    } else {
      let end = position;
      while (end < template.length && template[end] !== '{') {
        end += 1;
      }
      pieces.push(template.slice(position, end)); // a stretch of ordinary text
      position = end;
    }
  }
  return pieces.join('');
}

assert.equal(fillTemplate('Hi {name}, you are {age}.', { name: 'Ada', age: 36 }), 'Hi Ada, you are 36.');
assert.equal(fillTemplate('{x} {y}', { x: 1 }), '1 {y}');
assert.equal(fillTemplate('open { brace', {}), 'open { brace');
assert.equal(fillTemplate('{toString}', {}), '{toString}'); // inherited names are not keys
assert.equal(fillTemplate('', {}), '');
assert.equal(fillTemplate('{{x}', { x: 1 }), '{1'); // additional test: the first brace never closes
assert.equal(fillTemplate('{a}{b}', { a: 'A', b: 'B' }), 'AB');
console.log('Solution 40: all tests passed');
```

**Approach:** The loop alternates between two kinds of stretches. Ordinary text up to the next `{` is copied with one `slice`. At a `{`, an inner loop looks for the closing `}`, giving up at another `{` or at the end. If it finds one, the text between the braces is a name: a known name is replaced by its value, an unknown one is copied as written. Otherwise the `{` is pushed alone and scanning continues. Pieces are joined once.

**Dry run:** `fillTemplate('Hi {name}!', { name: 'Ada' })`:

| `position` | Branch | Piece pushed | `position` after |
|---|---|---|---|
| 0 | ordinary text up to `{` | `Hi ` | 3 |
| 3 | `{`, closing `}` at 8; name `name` is a key | `Ada` | 9 |
| 9 | ordinary text to the end | `!` | 10 |

`join('')` gives `Hi Ada!`.

**Time complexity:** O(n), where n is `template.length`, apart from the cost of converting values to text.

**Space complexity:** O(n + size of the inserted values).

**Edge cases:** Empty template; an unclosed `{`; `{toString}` (not an own key); adjacent placeholders; `{}` with an empty name stays as written.

**Additional test:** `fillTemplate('{{x}', { x: 1 })` is `'{1'` (asserted above).

### Solution 41: CSV Line With Quotes

```js
const assert = require('node:assert/strict');

function parseCsvLine(line) {
  const fields = [];
  let current = []; // the characters of the field being read
  let inQuotes = false;
  let position = 0;
  while (position < line.length) {
    const char = line[position];
    if (inQuotes) {
      if (char === '"') {
        if (line[position + 1] === '"') {
          current.push('"'); // a doubled quote is one literal quote
          position += 2;
        } else {
          inQuotes = false; // a lone quote closes the quoted part
          position += 1;
        }
      } else {
        current.push(char);
        position += 1;
      }
    } else if (char === '"') {
      inQuotes = true;
      position += 1;
    } else if (char === ',') {
      fields.push(current.join('')); // the field ends here
      current = [];
      position += 1;
    } else {
      current.push(char);
      position += 1;
    }
  }
  fields.push(current.join('')); // the last field has no comma after it
  return fields;
}

assert.deepEqual(parseCsvLine('a,"b,c",d'), ['a', 'b,c', 'd']);
assert.deepEqual(parseCsvLine('"say ""hi""",x'), ['say "hi"', 'x']);
assert.deepEqual(parseCsvLine('a,,b'), ['a', '', 'b']);
assert.deepEqual(parseCsvLine(''), ['']); // an empty line is one empty field
assert.deepEqual(parseCsvLine('a,'), ['a', '']); // additional test: a trailing comma
assert.deepEqual(parseCsvLine('""'), ['']); // an empty quoted field
console.log('Solution 41: all tests passed');
```

**Approach:** A scanner with a flag. Inside quotes, only a quote character is special: two in a row give a literal quote, one closes the quoted part. Outside quotes, a quote opens it, a comma ends the field, and everything else is an ordinary character. Each field's characters go into an array that is joined when the field ends, and the last field is added after the loop because no comma follows it.

**Dry run:** `parseCsvLine('a,"b,c",d')`:

| `position` | `char` | `inQuotes` before | Action | `current` / `fields` after |
|---|---|---|---|---|
| 0 | `a` | false | add | `['a']` |
| 1 | `,` | false | end field | fields `['a']`, current `[]` |
| 2 | `"` | false | open quotes | |
| 3-5 | `b`, `,`, `c` | true | add each | `['b', ',', 'c']` |
| 6 | `"` | true | next is `,`, so close | |
| 7 | `,` | false | end field | fields `['a', 'b,c']` |
| 8 | `d` | false | add | `['d']` |

After the loop the last field `d` is added.

**Time complexity:** O(n), where n is `line.length`.

**Space complexity:** O(n) for the fields.

**Edge cases:** An empty line gives one empty field; a trailing comma gives a final empty field; `""` is an empty quoted field; a quote at the end of the line (`line[position + 1]` is `undefined`) closes the quotes.

**Additional test:** `parseCsvLine('a,')` is `['a', '']` (asserted above).

### Solution 42: Natural Order Compare

```js
const assert = require('node:assert/strict');

function isDigit(char) {
  return char >= '0' && char <= '9';
}

function splitChunks(text) {
  const chunks = [];
  let start = 0;
  while (start < text.length) {
    const startsWithDigit = isDigit(text[start]);
    let end = start + 1;
    while (end < text.length && isDigit(text[end]) === startsWithDigit) {
      end += 1; // stay in the same kind of run
    }
    chunks.push(text.slice(start, end));
    start = end;
  }
  return chunks;
}

function compareNatural(first, second) {
  const firstChunks = splitChunks(first);
  const secondChunks = splitChunks(second);
  const common = Math.min(firstChunks.length, secondChunks.length);
  for (let i = 0; i < common; i += 1) {
    const left = firstChunks[i];
    const right = secondChunks[i];
    if (isDigit(left[0]) && isDigit(right[0])) {
      const leftNumber = Number(left);
      const rightNumber = Number(right);
      if (leftNumber !== rightNumber) {
        return leftNumber < rightNumber ? -1 : 1;
      }
    } else if (left !== right) {
      return left < right ? -1 : 1;
    }
  }
  if (firstChunks.length === secondChunks.length) {
    return 0;
  }
  return firstChunks.length < secondChunks.length ? -1 : 1;
}

assert.equal(compareNatural('file2', 'file10'), -1);
assert.equal(compareNatural('a10', 'a9'), 1);
assert.equal(compareNatural('a1', 'a01'), 0);
assert.equal(compareNatural('abc', 'abc'), 0);
assert.equal(compareNatural('file', 'file1'), -1); // additional test: fewer chunks first
assert.equal(compareNatural('a1b', 'a1'), 1);
assert.equal(compareNatural('', ''), 0); // empty strings
assert.equal(compareNatural('', 'a'), -1);
console.log('Solution 42: all tests passed');
```

**Approach:** First cut both strings into chunks, with an inner loop that stays in the same kind of run (digits or non-digits), exactly like a tokenizer. Then walk the chunks together. Two digit chunks are compared as **numbers**, so `2` is less than `10`; any other pair of chunks is compared as text. The first difference decides, and if one string runs out of chunks first, it is the smaller.

**Dry run:** `compareNatural('file2', 'file10')`:

| Step | `left` chunk | `right` chunk | Comparison | Result |
|---|---|---|---|---|
| chunks | `['file', '2']` | `['file', '10']` | | |
| `i = 0` | `file` | `file` | text, equal | continue |
| `i = 1` | `2` | `10` | both digits: 2 < 10 | return -1 |

**Time complexity:** O(n + m), where n and m are the string lengths.

**Space complexity:** O(n + m) for the chunk lists.

**Edge cases:** Empty strings; equal numbers written differently (`1` and `01`) compare equal; a digit chunk against a non-digit chunk uses text order (digits come before letters); digit runs are limited to 15 digits so `Number` stays exact.

**Additional test:** `compareNatural('file', 'file1')` is `-1` (asserted above).

### Solution 43: Front Coding Sorted Words

```js
const assert = require('node:assert/strict');

function sharedPrefixLength(first, second) {
  let length = 0;
  while (length < first.length && length < second.length && first[length] === second[length]) {
    length += 1;
  }
  return length;
}

function frontEncode(words) {
  const encoded = [];
  let previous = ''; // the first word shares nothing with it
  for (const word of words) {
    const shared = sharedPrefixLength(previous, word);
    encoded.push([shared, word.slice(shared)]);
    previous = word;
  }
  return encoded;
}

function frontDecode(encoded) {
  const words = [];
  let previous = '';
  for (const entry of encoded) {
    const word = previous.slice(0, entry[0]) + entry[1];
    words.push(word);
    previous = word;
  }
  return words;
}

const words = ['car', 'card', 'care', 'dog'];
const packed = [[0, 'car'], [3, 'd'], [3, 'e'], [0, 'dog']];
assert.deepEqual(frontEncode(words), packed);
assert.deepEqual(frontDecode(packed), words);
assert.deepEqual(frontEncode([]), []);
assert.deepEqual(frontDecode([]), []);
assert.deepEqual(frontEncode(['a', 'a']), [[0, 'a'], [1, '']]); // additional test: a repeated word
assert.deepEqual(frontDecode(frontEncode(['a', 'a', 'ab'])), ['a', 'a', 'ab']); // round trip
console.log('Solution 43: all tests passed');
```

**Approach:** Only the previous word matters. The encoder counts the shared leading letters and stores the shared **length** plus the rest of the word. The decoder reverses this: the first `shared` letters of the previous (already rebuilt) word, plus the stored suffix. Because each word is rebuilt from the previous rebuilt word, the chain works for every list, even though sorted lists give the longest shared prefixes and so compress best.

**Dry run:** `frontEncode(['car', 'card', 'care'])`:

| `word` | `previous` | `shared` | Pair pushed |
|---|---|---|---|
| `car` | (empty text) | 0 | `[0, 'car']` |
| `card` | `car` | 3 | `[3, 'd']` |
| `care` | `card` | 3 | `[3, 'e']` |

For the four-word example the stored letters are 3 + 1 + 1 + 3 = 8, against 14 for the full words.

**Time complexity:** O(total length of all words) for both functions.

**Space complexity:** O(total stored letters) for the result.

**Edge cases:** An empty list; the first word (shares 0); a repeated word gives a shared length equal to its whole length and an empty suffix.

**Additional test:** `frontEncode(['a', 'a'])` is `[[0, 'a'], [1, '']]` (asserted above).

### Solution 44: Word Dictionary Compression

```js
const assert = require('node:assert/strict');

function compressWords(text) {
  const dictionary = [];
  const codes = [];
  if (text.length === 0) {
    return { dictionary, codes }; // ''.split(' ') would give one empty word
  }
  const indexOfWord = new Map();
  for (const word of text.split(' ')) {
    if (!indexOfWord.has(word)) {
      indexOfWord.set(word, dictionary.length); // the next free dictionary slot
      dictionary.push(word);
    }
    codes.push(indexOfWord.get(word));
  }
  return { dictionary, codes };
}

function decompressWords(packed) {
  const words = [];
  for (const code of packed.codes) {
    words.push(packed.dictionary[code]);
  }
  return words.join(' ');
}

assert.deepEqual(compressWords('to be or not to be'), {
  dictionary: ['to', 'be', 'or', 'not'],
  codes: [0, 1, 2, 3, 0, 1],
});
assert.deepEqual(compressWords(''), { dictionary: [], codes: [] });
assert.equal(decompressWords({ dictionary: ['to', 'be'], codes: [0, 1, 0] }), 'to be to');
assert.equal(decompressWords({ dictionary: [], codes: [] }), '');
const sentence = 'a rose is a rose is a rose'; // additional test: a round trip
assert.equal(decompressWords(compressWords(sentence)), sentence);
console.log('Solution 44: all tests passed');
```

**Approach:** The `Map` answers "have I seen this word, and where is it stored?" in one lookup. A new word gets the next free dictionary index, which is the current dictionary length, and every word (new or not) contributes its index to `codes`. Decompression is the opposite lookup: code to word, joined with spaces. The empty text is handled first because splitting an empty string gives one empty word.

**Dry run:** `compressWords('to be to')`:

| `word` | In the map? | `dictionary` after | `codes` after |
|---|---|---|---|
| `to` | no: set to 0 | `['to']` | `[0]` |
| `be` | no: set to 1 | `['to', 'be']` | `[0, 1]` |
| `to` | yes: 0 | `['to', 'be']` | `[0, 1, 0]` |

**Time complexity:** O(n) expected for n characters of text plus one map lookup per word.

**Space complexity:** O(n) for the dictionary, the codes and the map.

**Edge cases:** Empty text; one word; all words equal (a dictionary of one entry).

**Additional test:** a text with repeated words survives a compress and decompress round trip (asserted above).

### Solution 45: Many Subsequence Queries

```js
const assert = require('node:assert/strict');

function countSubsequenceWords(text, words) {
  const length = text.length;
  const next = [];
  for (let i = 0; i <= length; i += 1) {
    next.push(new Array(26).fill(-1)); // row `length` stays all -1: nothing is left
  }
  for (let i = length - 1; i >= 0; i -= 1) {
    next[i] = [...next[i + 1]]; // what is available from i is what is available from i + 1 ...
    next[i][text.charCodeAt(i) - 97] = i; // ... except that this letter is available right here
  }
  let count = 0;
  for (const word of words) {
    let position = 0;
    let isSubsequence = true;
    for (let k = 0; k < word.length && isSubsequence; k += 1) {
      const found = next[position][word.charCodeAt(k) - 97];
      if (found === -1) {
        isSubsequence = false;
      } else {
        position = found + 1; // the next letter must come after this one
      }
    }
    if (isSubsequence) {
      count += 1;
    }
  }
  return count;
}

// Test helper: the plain scan, one pass over the text per word.
function isSubsequenceByScan(word, text) {
  let matched = 0;
  for (let i = 0; i < text.length && matched < word.length; i += 1) {
    if (text[i] === word[matched]) {
      matched += 1;
    }
  }
  return matched === word.length;
}

assert.equal(countSubsequenceWords('abcde', ['a', 'bb', 'acd', 'ace', 'aec']), 3);
assert.equal(countSubsequenceWords('abc', ['', 'abc', 'abcd']), 2);
assert.equal(countSubsequenceWords('abc', []), 0);
assert.equal(countSubsequenceWords('', ['a', '']), 1); // empty text: only the empty word fits
let longText = ''; // additional test: compare with the plain scan on generated data
for (let i = 0; i < 300; i += 1) {
  longText += String.fromCharCode(97 + ((i * 7 + 3) % 5));
}
const generated = [];
for (let w = 0; w < 60; w += 1) {
  let word = '';
  for (let k = 0; k < 1 + (w % 6); k += 1) {
    word += String.fromCharCode(97 + ((w * 3 + k * 2) % 5));
  }
  generated.push(word);
}
let expected = 0;
for (const word of generated) {
  if (isSubsequenceByScan(word, longText)) {
    expected += 1;
  }
}
assert.equal(countSubsequenceWords(longText, generated), expected);
console.log('Solution 45: all tests passed');
```

**Approach:** The table answers "where is the next `c` at or after position `i`?" in one step. It is built from the end: row `n` is all `-1`, and each earlier row copies the row after it and then marks the letter at its own position. A word is checked by hopping: find the next occurrence of its first letter from position 0, continue from just after it, and fail the moment a letter has no later occurrence. Each word then costs O(its length), however long the text is.

**Dry run:** `text = 'abcde'`, word `ace`:

| Letter | `position` before | `next[position][letter]` | `position` after |
|---|---|---|---|
| `a` | 0 | 0 | 1 |
| `c` | 1 | 2 | 3 |
| `e` | 3 | 4 | 5 |

Every letter was found, so `ace` counts. For `aec`: after `e` at 4 the position is 5, `next[5]` is all `-1`, so `c` fails.

**Time complexity:** O(26 · n) to build the table (n is `text.length`), then O(L) per word of length L, so O(26 · n + total length of all words). Scanning every word separately costs O(n) per word.

**Space complexity:** O(26 · n) for the table.

**Edge cases:** Empty text (a single all `-1` row); the empty word always succeeds; a word longer than the text fails.

**Additional test:** the table method matches the plain scan on generated data (asserted above).

### Solution 46: A Suffix Array by Sorting

```js
const assert = require('node:assert/strict');

// Compare the suffixes starting at `first` and `second` without creating them.
function compareSuffixes(text, first, second) {
  let i = first;
  let j = second;
  while (i < text.length && j < text.length && text[i] === text[j]) {
    i += 1;
    j += 1;
  }
  if (i === text.length) {
    return -1; // the first suffix ended first: it is a prefix of the other, so it is smaller
  }
  if (j === text.length) {
    return 1;
  }
  return text[i] < text[j] ? -1 : 1;
}

function suffixArray(text) {
  const starts = [];
  for (let i = 0; i < text.length; i += 1) {
    starts.push(i);
  }
  starts.sort((a, b) => compareSuffixes(text, a, b));
  return starts;
}

assert.deepEqual(suffixArray('banana'), [5, 3, 1, 0, 4, 2]);
assert.deepEqual(suffixArray('aaa'), [2, 1, 0]);
assert.deepEqual(suffixArray(''), []);
assert.deepEqual(suffixArray('abc'), [0, 1, 2]); // additional test: already in order
assert.deepEqual(suffixArray('abab'), [2, 0, 3, 1]);
const array = suffixArray('banana'); // matches of `ana` (starts 1 and 3) sit next to each other
assert.deepEqual(array.slice(1, 3), [3, 1]);
console.log('Solution 46: all tests passed');
```

**Approach:** The array to sort holds only numbers, the starting indexes. The comparator takes two of them and walks both suffixes in step while the characters agree. If one suffix runs out first it is a prefix of the other and therefore smaller; otherwise the first differing characters decide. Because nothing is sliced, no suffix string is ever created. Building all suffixes first would copy about n²/2 characters.

**Dry run:** `compareSuffixes('banana', 5, 3)` (the suffixes `a` and `ana`):

| Step | `i` | `j` | Characters | Action |
|---|---|---|---|---|
| start | 5 | 3 | `a` and `a` | equal: advance both |
| next | 6 | 4 | `i` equals the text length | the first suffix ended: return -1 |

So the suffix at 5 (`a`) comes before the one at 3 (`ana`).

**Time complexity:** O(n² log n) in the worst case, where n is `text.length`: about n log n comparisons, each walking up to n characters (for `aaaa...` it walks far). Typical texts are much faster because most comparisons stop after a few characters.

**Space complexity:** O(n) for the array of indexes (no suffix strings are stored).

**Edge cases:** Empty text gives `[]`; a repeated letter orders the suffixes by length, shortest first; one suffix being a prefix of another is handled by the "ended first" rule.

**Additional test:** the suffixes starting with `ana` appear next to each other in `banana`'s array (asserted above).

### Solution 47: A Peekable Scanner

```js
const assert = require('node:assert/strict');

class Scanner {
  constructor(text) {
    this.text = text;
    this.position = 0;
  }

  hasMore() {
    return this.position < this.text.length;
  }

  peek() {
    return this.hasMore() ? this.text[this.position] : null;
  }

  next() {
    if (!this.hasMore()) {
      return null; // never move past the end
    }
    const char = this.text[this.position];
    this.position += 1;
    return char;
  }

  readWhile(test) {
    const start = this.position;
    while (this.hasMore() && test(this.text[this.position])) {
      this.position += 1;
    }
    return this.text.slice(start, this.position); // one slice for the whole stretch
  }
}

function isLetter(char) {
  return (char >= 'a' && char <= 'z') || (char >= 'A' && char <= 'Z');
}

function isDigit(char) {
  return char >= '0' && char <= '9';
}

const scanner = new Scanner('ab12');
assert.equal(scanner.readWhile(isLetter), 'ab');
assert.equal(scanner.peek(), '1');
assert.equal(scanner.readWhile(isDigit), '12');
assert.equal(scanner.hasMore(), false);
assert.equal(scanner.next(), null);
const single = new Scanner('x'); // additional test
assert.equal(single.next(), 'x');
assert.equal(single.next(), null);
assert.equal(new Scanner('').peek(), null); // empty text
assert.equal(new Scanner('abc').readWhile(isDigit), ''); // nothing consumed
const tokens = []; // the scanner doing real work: split 'ab12cd' into letter and digit tokens
const reader = new Scanner('ab12cd');
while (reader.hasMore()) {
  tokens.push(isDigit(reader.peek()) ? reader.readWhile(isDigit) : reader.readWhile(isLetter));
}
assert.deepEqual(tokens, ['ab', '12', 'cd']);
console.log('Solution 47: all tests passed');
```

**Approach:** Everything is a view on `position`. `hasMore` compares it with the length; `peek` reads without moving; `next` reads and moves, but only when characters remain, so it never runs past the end. `readWhile` remembers where it started, moves the position while the supplied test accepts characters, and cuts the consumed stretch out with a single `slice`. Passing the test as a function means one method serves digits, letters and anything else.

**Dry run:** `new Scanner('ab12')` then `readWhile(isLetter)`:

| Step | `position` | `hasMore()` | `test(char)` | Action |
|---|---|---|---|---|
| start | 0 (`start` is 0) | true | `isLetter('a')` true | position 1 |
| loop | 1 | true | `isLetter('b')` true | position 2 |
| loop | 2 | true | `isLetter('1')` false | stop |

The method returns `text.slice(0, 2)`, which is `ab`, and `position` stays at 2.

**Time complexity:** `hasMore`, `peek` and `next` are O(1); `readWhile` is O(k) for k characters consumed.

**Space complexity:** O(1) auxiliary (plus the returned slice).

**Edge cases:** Empty text; `next` or `peek` at the end return `null` and do not move; `readWhile` when the first character fails the test returns `''`.

**Additional test:** the scanner splits `ab12cd` into `['ab', '12', 'cd']` (asserted above).

### Solution 48: Longest Repeated Substring

```js
const assert = require('node:assert/strict');

function longestRepeatedSubstring(text) {
  for (let length = text.length - 1; length >= 1; length -= 1) {
    const counts = new Map();
    for (let start = 0; start + length <= text.length; start += 1) {
      const piece = text.slice(start, start + length);
      counts.set(piece, (counts.get(piece) || 0) + 1);
    }
    for (let start = 0; start + length <= text.length; start += 1) {
      const piece = text.slice(start, start + length);
      if (counts.get(piece) >= 2) {
        return piece; // the earliest start among the longest repeats
      }
    }
  }
  return '';
}

assert.equal(longestRepeatedSubstring('banana'), 'ana');
assert.equal(longestRepeatedSubstring('abcd'), '');
assert.equal(longestRepeatedSubstring('aaaa'), 'aaa');
assert.equal(longestRepeatedSubstring(''), ''); // empty text
assert.equal(longestRepeatedSubstring('abab'), 'ab'); // additional test
assert.equal(longestRepeatedSubstring('abcdabcxabcd'), 'abcd');
assert.equal(longestRepeatedSubstring('a'), '');
console.log('Solution 48: all tests passed');
```

**Approach:** A repeated substring of length L contains repeated substrings of every shorter length, so the first length (searching downward from `length - 1`) with any repeat is the answer's length. For one length, a `Map` counts each substring in a single pass. A second pass over the starts, left to right, returns the first piece whose count is at least 2, which is the earliest-starting longest repeat.

**Dry run:** `longestRepeatedSubstring('banana')` (6 characters):

| `length` | Substrings counted | Any count >= 2? |
|---|---|---|
| 5 | `banan`, `anana` | no |
| 4 | `bana`, `anan`, `nana` | no |
| 3 | `ban`, `ana` (2), `nan` | yes: the scan returns `ana` (count 2) |

**Time complexity:** O(n³) in the copy model, where n is `text.length`: up to n lengths, up to n starts per length, and each `slice` copies up to n characters. That is fine for n up to a few hundred. Faster ways exist but are beyond this topic.

**Space complexity:** O(n²) in the worst case for the substrings held in one `Map`.

**Edge cases:** Empty or one-letter text (the loop never runs); overlapping repeats (`aaaa` gives `aaa`); no repeats gives `''`.

**Additional test:** `abcdabcxabcd` gives `abcd` (asserted above).

### Solution 49: One Edit Away

```js
const assert = require('node:assert/strict');

function isOneEditAway(first, second) {
  if (Math.abs(first.length - second.length) > 1) {
    return false; // more than one insertion or deletion would be needed
  }
  const shorter = first.length <= second.length ? first : second;
  const longer = first.length <= second.length ? second : first;
  let i = 0; // index into shorter
  let j = 0; // index into longer
  let edited = false;
  while (i < shorter.length && j < longer.length) {
    if (shorter[i] === longer[j]) {
      i += 1;
      j += 1;
    } else {
      if (edited) {
        return false; // a second difference
      }
      edited = true;
      if (shorter.length === longer.length) {
        i += 1; // a replacement: both move on
      }
      j += 1; // an insertion into the shorter one (or the replacement): longer moves on
    }
  }
  return true;
}

assert.equal(isOneEditAway('pale', 'ple'), true);
assert.equal(isOneEditAway('pale', 'bale'), true);
assert.equal(isOneEditAway('pale', 'bake'), false);
assert.equal(isOneEditAway('ab', 'ba'), false);
assert.equal(isOneEditAway('abc', 'abc'), true); // equal strings need no edit
assert.equal(isOneEditAway('abc', 'abcd'), true); // additional test: an edit at the very end
assert.equal(isOneEditAway('', 'a'), true);
assert.equal(isOneEditAway('', ''), true);
assert.equal(isOneEditAway('a', 'abc'), false); // lengths differ by two
console.log('Solution 49: all tests passed');
```

**Approach:** If the lengths differ by two or more, one edit cannot help. Otherwise walk both strings together. Matching characters advance both indexes. The first mismatch is the one allowed edit: for equal lengths it is a replacement (both indexes advance), and for different lengths it is an insertion into the shorter string, which means the **longer** string's extra character is skipped, so only its index advances. A second mismatch means `false`. Characters left over at the end cost at most that one extra character, which the length check already allows.

**Dry run:** `isOneEditAway('pale', 'ple')`: `shorter` is `ple`, `longer` is `pale`:

| `i` | `j` | `shorter[i]` | `longer[j]` | Action | `edited` |
|---|---|---|---|---|---|
| 0 | 0 | `p` | `p` | match | false |
| 1 | 1 | `l` | `a` | mismatch: lengths differ, skip in `longer` | true |
| 1 | 2 | `l` | `l` | match | true |
| 2 | 3 | `e` | `e` | match | true |

`i` reaches the end of `shorter`, so the answer is `true`.

**Time complexity:** O(n), where n is the length of the longer string: one pass with two moving indexes.

**Space complexity:** O(1) auxiliary. Generating every possible edit of one string would have cost O(n · 26) strings of length n each.

**Edge cases:** Equal strings; both empty; one empty and one single character; an edit at the very start or the very end; lengths differing by 2.

**Additional test:** `isOneEditAway('abc', 'abcd')` is `true` (asserted above).

### Solution 50: Find the Changed Region

```js
const assert = require('node:assert/strict');

function changedRegion(before, after) {
  let prefix = 0;
  while (prefix < before.length && prefix < after.length && before[prefix] === after[prefix]) {
    prefix += 1;
  }
  // The suffix may only use characters the prefix has not used.
  const room = Math.min(before.length, after.length) - prefix;
  let suffix = 0;
  while (suffix < room && before[before.length - 1 - suffix] === after[after.length - 1 - suffix]) {
    suffix += 1;
  }
  return {
    start: prefix,
    removed: before.slice(prefix, before.length - suffix),
    inserted: after.slice(prefix, after.length - suffix),
  };
}

// Test helper: rebuild `after` from `before` and the region, to prove the region is right.
function applyRegion(before, region) {
  const end = region.start + region.removed.length;
  return before.slice(0, region.start) + region.inserted + before.slice(end);
}

assert.deepEqual(changedRegion('the cat sat', 'the dog sat'), { start: 4, removed: 'cat', inserted: 'dog' });
assert.deepEqual(changedRegion('abc', 'abxc'), { start: 2, removed: '', inserted: 'x' });
assert.deepEqual(changedRegion('aaa', 'aa'), { start: 2, removed: 'a', inserted: '' });
assert.deepEqual(changedRegion('same', 'same'), { start: 4, removed: '', inserted: '' }); // no change
assert.deepEqual(changedRegion('', 'abc'), { start: 0, removed: '', inserted: 'abc' }); // additional test
assert.deepEqual(changedRegion('abc', ''), { start: 0, removed: 'abc', inserted: '' });
assert.equal(applyRegion('the cat sat', changedRegion('the cat sat', 'the dog sat')), 'the dog sat');
console.log('Solution 50: all tests passed');
```

**Approach:** Two scans from the two ends, both by index. The prefix scan walks from the left while the characters agree. The suffix scan walks from the right, but is allowed at most `room` steps, the number of characters of the shorter text not already used by the prefix. That limit is what stops the prefix and suffix from overlapping (as in `aaa` against `aa`, where an unlimited suffix would count the same letters again). Only the two differing middle pieces are cut out with `slice`.

**Dry run:** `changedRegion('abc', 'abxc')`:

| Step | `prefix` | `room` | `suffix` | Note |
|---|---|---|---|---|
| prefix scan | 2 | | | `a`=`a`, `b`=`b`, then `c` vs `x` differ |
| room | 2 | `min(3, 4) - 2 = 1` | | |
| suffix scan | 2 | 1 | 1 | last letters `c` and `c` match; the limit stops the scan |

`removed` is `before.slice(2, 3 - 1)`, the empty string, and `inserted` is `after.slice(2, 4 - 1)`, which is `x`.

**Time complexity:** O(n) for the two scans, plus O(k) for the cut pieces, where n is the length of the longer string and k the size of the changed region.

**Space complexity:** O(k) for the two pieces.

**Edge cases:** Equal strings (`start` is the length, no removed or inserted text); an empty `before` or `after`; overlap-prone input such as `aaa` and `aa`.

**Additional test:** `changedRegion('', 'abc')` is `{ start: 0, removed: '', inserted: 'abc' }`, and applying a region to `before` rebuilds `after` (both asserted above).
