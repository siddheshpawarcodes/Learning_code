# Strings and Character Processing: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 3** · **Level 2**
> **Prerequisites:** [Sorting Basics with sort() and Comparators](../03-sorting-basics/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Convert between characters and their numeric codes with `charCodeAt` and `String.fromCharCode`, and use the code ranges of digits, capitals and small letters.
- Test and change characters by code: range checks, case conversion, alphabet positions, digit values.
- Move between a string and an array of characters or words with `split`, `map`, `filter` and `join`, and build new text with an accumulator.
- Reverse text, test palindromes, and process words: trimming, collapsing spaces, capitalising, wrapping.
- Shift letters around the alphabet (Caesar and Vigenere), with correct wrap-around for negative and large shifts.
- Write loops that remember the previous character: run counting, run-length encoding and decoding, removing adjacent duplicates.
- Compare strings by code, and sort words with a case-insensitive comparator.
- Build large strings efficiently, and handle text that is stored as digits.

## The concept in brief

A string is a row of characters, and every character is a number (its code) underneath. Two bridges connect them: `text.charCodeAt(i)` gives the code, and `String.fromCharCode(n)` gives the character. With codes, ordinary arithmetic answers text questions: "is it a small letter?" is a range test, "capital to small" is plus 32, and "next letter" is plus 1.

Most problems here use one of four patterns: **filter** characters by a rule, **map** each character to another, **remember the previous character**, or **compare a text with its mirror image**. Because strings never change, the result is built with an accumulator (`let result = ''`) or by splitting into an array, changing the array and joining it back.

## Syntax and important rules

| Tool | Gives | Example |
|---|---|---|
| `text.charCodeAt(i)` | code of the character at `i` (`NaN` if missing) | `'a'.charCodeAt(0)` is `97` |
| `String.fromCharCode(n)` | the character with code `n` | `String.fromCharCode(65)` is `'A'` |
| `text.split('')`, `text.split(' ')` | array of characters, array of pieces | `'a b'.split(' ')` is `['a', 'b']` |
| `array.join(glue)` | one string, glue only between items | `['a', 'b'].join('-')` is `'a-b'` |
| `for (const ch of text)` | each character in order | |

Code ranges: digits `48` to `57`, capitals `65` to `90`, small letters `97` to `122`, a small letter is its capital + 32, a space is `32`.

Rules for every problem:

1. Convert to a code before doing arithmetic: `'a' + 1` is `'a1'`.
2. Join range tests with `&&`: `code >= 97 && code <= 122`. Never write `'a' <= ch <= 'z'`.
3. Strings cannot be changed. Return a new string.
4. `split(' ')` leaves an empty piece for every extra space. Filter them out when the input may contain repeated spaces.
5. When a problem says "without" a method (for example `toUpperCase`), the point is to use codes instead.
6. Assume plain English text (letters, digits, spaces, punctuation) unless a problem says otherwise. Say what happens for empty input.
7. Complexity: n is the length of the text (or the number of items) unless stated. Appending with `+=` is counted as O(1) per character, which real engines achieve for typical sizes. Problem 39 shows the worst-case model.

## Worked examples

### Worked Example 1: Count the Capital Letters

**Restate the task.** Count how many capital letters (`A` to `Z`) a text contains. Digits, spaces and small letters are not counted.

**Inputs and outputs.** Input: `text`, a string (possibly empty). Output: a number.

**By hand.** `'Hello World'`: the capitals are `H` and `W`, so the answer is 2.

**Thinking.** A capital has a code from 65 to 90. Visit every character, read its code, and add 1 to a counter when the code is in range.

```text
count = 0
for each character in text:
    code = code of character
    if code >= 65 and code <= 90: count = count + 1
return count
```

```js
function countCapitalLetters(text) {
  let count = 0;
  for (const character of text) {
    const code = character.charCodeAt(0);
    if (code >= 65 && code <= 90) {
      count += 1;
    }
  }
  return count;
}

console.log(countCapitalLetters('Hello World'));
console.log(countCapitalLetters('abc 123'));
console.log(countCapitalLetters(''));
```

```output
2
0
0
```

**Why it works.** The empty text never enters the loop, so the counter stays 0. Time O(n) for n characters, auxiliary space O(1).

### Worked Example 2: Is It a Hex Colour?

**Restate the task.** A web colour such as `#1a2B3c` is a `#` followed by exactly six **hex digits**: `0` to `9`, `a` to `f` or `A` to `F`. Return `true` if the text has that shape.

**Inputs and outputs.** Input: `text`, a string. Output: a boolean.

**By hand.** `'#1a2B3c'` has length 7, starts with `#`, and the six characters after it are all hex digits, so the answer is `true`. `'#12345g'` fails because `g` is beyond `f`.

**Thinking.** Check the cheap facts first (length 7, first character `#`). Then test each remaining character against three code ranges. One bad character settles the answer, so return `false` straight away. If the loop ends, every character passed.

```text
if length is not 7 or first character is not '#': return false
for index from 1 to the end:
    if the code is not a digit and not a-f and not A-F: return false
return true
```

```js
function isHexColour(text) {
  if (text.length !== 7 || text[0] !== '#') {
    return false;
  }
  for (let index = 1; index < text.length; index += 1) {
    const code = text.charCodeAt(index);
    const isDigit = code >= 48 && code <= 57;
    const isSmallHex = code >= 97 && code <= 102;
    const isCapitalHex = code >= 65 && code <= 70;
    if (!isDigit && !isSmallHex && !isCapitalHex) {
      return false;
    }
  }
  return true;
}

console.log(isHexColour('#1a2B3c'));
console.log(isHexColour('#12345'));
console.log(isHexColour('#12345g'));
console.log(isHexColour('1a2b3c4'));
```

```output
true
false
false
false
```

**Why it works.** The first check handles wrong length and a missing `#` (the fourth call has length 7 but no `#`). Time O(1) here, because the length is fixed at 7 once the first check passes.

## How to use this file

1. **Pick the next problem in order.** Each one adds a small idea to the ones before it.
2. **Read the statement twice**, and check the `Example` block against your understanding.
3. **Try before you peek.** Open the hints one at a time: Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea but never the finished code.
4. **Dry run on paper.** Write the characters, their codes or positions, and the variables in a table, one row per step.
5. **Write the code in a separate file** (for example `problem-07.js`), call your function on the examples, and compare with the expected output. Tick the practice status boxes.
6. **Only then read the solution.** Compare approaches, read the complexity notes, and run the solution file to see the assertions pass.

Difficulty bands: problems 1 to 20 are **Beginner** (1 to 10 use one idea directly, 11 to 20 are variations), 21 to 30 are **Basic** (combining ideas and edge cases), 31 to 40 are **Intermediate**, and 41 to 50 are **Medium** (small applications).

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Code of a Character | Beginner | `charCodeAt` |
| 2 | Character From a Code | Beginner | `String.fromCharCode` |
| 3 | Next Letter | Beginner | code plus one, then back to a character |
| 4 | Is It a Lowercase Letter | Beginner | a code range test with `&&` |
| 5 | Digit Character to Number | Beginner | code minus 48 |
| 6 | Spell It Out | Beginner | `split('')` and `join('-')` |
| 7 | Reverse With Split and Join | Beginner | split, `reverse`, join |
| 8 | Reverse With a Backward Loop | Beginner | counting indexes downward and accumulating |
| 9 | Second Word | Beginner | `split(' ')` and a missing item |
| 10 | Make a Slug | Beginner | `map` over words and `join('-')` |
| 11 | Upper-Case a Letter by Code | Beginner | case conversion with codes |
| 12 | Fix the Letter Test | Beginner | the chained-comparison bug |
| 13 | Remove the Vowels | Beginner | filtering characters into an accumulator |
| 14 | Alphabet Position | Beginner | lower-casing then code minus 96 |
| 15 | Initials | Beginner | first character of every word |
| 16 | Swap the Case | Beginner | two-way case conversion by code |
| 17 | Codes of a Word | Beginner | collecting codes in an array |
| 18 | Word From Codes | Beginner | building text from an array of codes |
| 19 | Palindrome Ignoring Spaces and Case | Beginner | clean, reverse and compare |
| 20 | Longest Word | Beginner | best-so-far over words |
| 21 | Normalize the Spaces | Basic | trim, split, filter, join |
| 22 | Title Case | Basic | capitalising every word |
| 23 | Count Palindrome Words | Basic | cleaning each word, then testing it |
| 24 | Fix the Wrap-Around | Basic | `% 26` for a shifted letter |
| 25 | Caesar Cipher | Basic | shifting letters and keeping everything else |
| 26 | Shift by Any Amount | Basic | negative and large shifts |
| 27 | Longest Run | Basic | remembering the previous character |
| 28 | Compare Two Texts by Code | Basic | the first difference decides |
| 29 | Sort Words Ignoring Case | Basic | a case-insensitive comparator |
| 30 | Is It Plain ASCII | Basic | code units and the 128 limit |
| 31 | Run-Length Decode | Intermediate | reading multi-digit counts |
| 32 | Compress Only When Shorter | Intermediate | encoding, then comparing lengths |
| 33 | Reverse the Words | Intermediate | reversing word order of messy text |
| 34 | Reverse Each Word | Intermediate | keeping empty pieces to keep spacing |
| 35 | Pig Latin | Intermediate | finding the first vowel |
| 36 | Compare Version Numbers | Intermediate | splitting on dots and comparing numbers |
| 37 | Camel Case to Snake Case | Intermediate | detecting capitals while scanning |
| 38 | Snake Case to Camel Case | Intermediate | splitting on underscores and capitalising |
| 39 | Build a Long Line Efficiently | Intermediate | pieces in an array and one `join` |
| 40 | Split by Hand | Intermediate | a buffer that is flushed at each separator |
| 41 | Longest Common Prefix | Medium | comparing column by column |
| 42 | Password Rule Check | Medium | several character classes in one pass |
| 43 | Spreadsheet Column Title | Medium | letters as a base-26 counting system |
| 44 | Vigenere Cipher | Medium | a repeating key of shifts |
| 45 | Add Two Digit Strings | Medium | digit-by-digit addition with a carry |
| 46 | Word Wrap | Medium | greedy line filling |
| 47 | Count and Say | Medium | run-length reading repeated |
| 48 | Remove Adjacent Duplicates Repeatedly | Medium | an array used as a stack of kept letters |
| 49 | Crack the Caesar Cipher | Medium | trying all 26 shifts and scoring them |
| 50 | Make a Safe Username | Medium | several cleaning rules in one pass |

## Problems

### Problem 01: Code of a Character

- **Difficulty:** Beginner
- **Concepts:** character codes, `charCodeAt`
- **Problem description:** A computer stores every character as a number called its **code**. Write `codeOfFirstCharacter(text)` that returns the code of the first character of `text`. For example, the capital letter `A` has code 65. Knowing a character's code is the first step to testing and changing characters with arithmetic.
- **Input:** `text`, a non-empty string.
- **Output:** A number, the code of the character at position 0.
- **Constraints:** `1 <= text.length <= 100`.
- **Example:**

  ```text
  Input:  codeOfFirstCharacter('A')
  Output: 65
  Input:  codeOfFirstCharacter('apple')
  Output: 97
  Input:  codeOfFirstCharacter('7')
  Output: 55
  ```

- **Explanation:** The capital `A` is stored as 65. In `'apple'` only the first letter counts, and the small `a` is 97. The digit **character** `'7'` is not the number 7: digit characters start at `'0'` = 48, so `'7'` is 48 + 7 = 55.
- **Hints:**
  - **Hint 1:** Which string tool answers "what number is this character stored as?"
  - **Hint 2:** `text.charCodeAt(position)` returns the code of the character at that position, and the first position is 0.
  - **Hint 3:** Return the result of `charCodeAt(0)`. No loop is needed.
- **Starter code:**

  ```js
  function codeOfFirstCharacter(text) {
    // TODO: return the code of the first character
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Character From a Code

- **Difficulty:** Beginner
- **Concepts:** `String.fromCharCode`, the way back from a number to a character
- **Problem description:** Problem 01 went from a character to its code. Write `characterFromCode(code)` that goes the other way: it returns the one-character string whose code is `code`. A **code** is the number a character is stored as, so `65` stands for `'A'`.
- **Input:** `code`, an integer.
- **Output:** A string of length 1.
- **Constraints:** `32 <= code <= 126` (the printable ASCII characters, from the space to `~`).
- **Example:**

  ```text
  Input:  characterFromCode(65)
  Output: 'A'
  Input:  characterFromCode(97)
  Output: 'a'
  Input:  characterFromCode(33)
  Output: '!'
  ```

- **Explanation:** 65 is the code of the capital `A`, 97 is the code of the small `a`, and 33 is the code of the exclamation mark.
- **Hints:**
  - **Hint 1:** You need a tool that turns a number into a character.
  - **Hint 2:** The tool belongs to `String` itself, so you write `String.fromCharCode(...)` and not `code.something()`.
  - **Hint 3:** Return `String.fromCharCode(code)`.
- **Starter code:**

  ```js
  function characterFromCode(code) {
    // TODO: return the character that has this code
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Next Letter

- **Difficulty:** Beginner
- **Concepts:** code arithmetic, `charCodeAt`, `String.fromCharCode`
- **Problem description:** Letters are stored with consecutive codes, so the letter after `'b'` has a code one higher than `'b'`. Write `nextLetter(letter)` that returns the letter that follows `letter` in the alphabet, keeping the same case. You cannot add to a character directly (`'b' + 1` is the text `'b1'`), so go through the code.
- **Input:** `letter`, a one-character string from `'a'` to `'y'` or from `'A'` to `'Y'`.
- **Output:** A one-character string.
- **Constraints:** `z` and `Z` are never given, because nothing follows them (Problem 24 deals with that).
- **Example:**

  ```text
  Input:  nextLetter('a')
  Output: 'b'
  Input:  nextLetter('M')
  Output: 'N'
  Input:  nextLetter('y')
  Output: 'z'
  ```

- **Explanation:** The code of `'M'` is 77. Adding 1 gives 78, which is the code of `'N'`. The case is kept automatically, because capitals and small letters each have their own run of consecutive codes.
- **Hints:**
  - **Hint 1:** What is `'b' + 1` in JavaScript? Why is that not what you want?
  - **Hint 2:** Cross the bridge: character to code, add 1, code back to character.
  - **Hint 3:** `code = letter.charCodeAt(0)`, then return `String.fromCharCode(code + 1)`.
- **Starter code:**

  ```js
  function nextLetter(letter) {
    // TODO: get the code, add 1, turn it back into a character
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Is It a Lowercase Letter

- **Difficulty:** Beginner
- **Concepts:** code ranges, `&&`, boundaries
- **Problem description:** Write `isLowercaseLetter(character)` that returns `true` when the one-character string is a small letter from `'a'` to `'z'`, and `false` for everything else (capitals, digits, punctuation). The small letters occupy codes 97 to 122, so the test is "the code is at least 97 **and** at most 122".
- **Input:** `character`, a string of exactly one character.
- **Output:** A boolean.
- **Constraints:** Use code numbers, not a list of all 26 letters.
- **Example:**

  ```text
  Input:  isLowercaseLetter('g')
  Output: true
  Input:  isLowercaseLetter('G')
  Output: false
  Input:  isLowercaseLetter('{')
  Output: false
  ```

- **Explanation:** `'g'` has code 103, inside 97 to 122. `'G'` has code 71, below 97. The character `'{'` has code 123, which is just past `'z'` (122), so it is a good test of the upper boundary.
- **Hints:**
  - **Hint 1:** Look up (or print) the codes of `'a'` and `'z'`. Which numbers mark the two ends of the range?
  - **Hint 2:** Two conditions must both hold. Which operator means "and"?
  - **Hint 3:** `code >= 97 && code <= 122`. Check both ends: `'a'`, `'z'`, the character before `'a'` and the one after `'z'`.
- **Starter code:**

  ```js
  function isLowercaseLetter(character) {
    // TODO: return true when the code is between 97 and 122 (both included)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Digit Character to Number

- **Difficulty:** Beginner
- **Concepts:** digit codes, subtracting `'0'`
- **Problem description:** Write `digitCharacterToNumber(character)` that turns a digit character such as `'7'` into the number `7`. The digit characters have consecutive codes starting at `'0'` = 48, so the value of a digit is its code minus the code of `'0'`. Do this with code arithmetic; do not call `Number(...)` or `parseInt(...)`.
- **Input:** `character`, a one-character string from `'0'` to `'9'`.
- **Output:** A number from 0 to 9.
- **Constraints:** The input is always a digit character.
- **Example:**

  ```text
  Input:  digitCharacterToNumber('7')
  Output: 7
  Input:  digitCharacterToNumber('0')
  Output: 0
  Input:  digitCharacterToNumber('9')
  Output: 9
  ```

- **Explanation:** The code of `'7'` is 55 and the code of `'0'` is 48, so the difference 55 - 48 is 7. The result is a number, so adding 1 to it gives 8, not the text `'71'`.
- **Hints:**
  - **Hint 1:** What are the codes of `'0'`, `'1'` and `'2'`? What do you notice?
  - **Hint 2:** If `'0'` has code 48 and should give 0, what must you subtract?
  - **Hint 3:** Return `character.charCodeAt(0) - 48`, or `- '0'.charCodeAt(0)`, which says the same thing more clearly.
- **Starter code:**

  ```js
  function digitCharacterToNumber(character) {
    // TODO: subtract the code of '0' from the code of the character
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Spell It Out

- **Difficulty:** Beginner
- **Concepts:** `split('')`, `join`, strings and arrays
- **Problem description:** A string cannot be changed, but an array can, so many text tasks start by cutting the string into an array of characters. Write `spellOut(word)` that returns the letters of `word` separated by hyphens, as if spelling the word aloud: `'cat'` becomes `'c-a-t'`.
- **Input:** `word`, a string.
- **Output:** A string with a single `-` between neighbouring characters, and none at the start or the end.
- **Constraints:** `0 <= word.length <= 100`. An empty word gives an empty string.
- **Example:**

  ```text
  Input:  spellOut('cat')
  Output: 'c-a-t'
  Input:  spellOut('a')
  Output: 'a'
  Input:  spellOut('')
  Output: ''
  ```

- **Explanation:** Cutting `'cat'` between every character gives the array `['c', 'a', 't']`. Joining with `'-'` puts the glue only **between** items, so a single letter gets no hyphen and an empty array gives an empty string.
- **Hints:**
  - **Hint 1:** What separator makes `split` cut between every single character?
  - **Hint 2:** `word.split('')` gives the array of characters. Which array method glues items together with something in between?
  - **Hint 3:** Return `word.split('').join('-')`.
- **Starter code:**

  ```js
  function spellOut(word) {
    // TODO: split into characters, then join them with hyphens
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Reverse With Split and Join

- **Difficulty:** Beginner
- **Concepts:** `split('')`, `reverse()`, `join('')`
- **Problem description:** Write `reverseText(text)` that returns the characters of `text` in the opposite order, so `'stressed'` becomes `'desserts'`. A string has no `reverse` method, but an array does, so the plan is: split into characters, reverse the array, join the characters back with nothing between them.
- **Input:** `text`, a string.
- **Output:** A new string; the input is not changed (strings never are).
- **Constraints:** `0 <= text.length <= 1000`. Use the three-step plan above.
- **Example:**

  ```text
  Input:  reverseText('stressed')
  Output: 'desserts'
  Input:  reverseText('a')
  Output: 'a'
  Input:  reverseText('')
  Output: ''
  ```

- **Explanation:** `'stressed'` splits into 8 characters, the array is reversed to `d, e, s, s, e, r, t, s`, and joining with an empty glue gives `'desserts'`. One-character and empty inputs reverse to themselves.
- **Hints:**
  - **Hint 1:** Which type has a `reverse()` method: strings or arrays?
  - **Hint 2:** Turn the text into an array first. Remember that `join('')` puts nothing between the items.
  - **Hint 3:** `text.split('').reverse().join('')`. The array is a throwaway copy, so changing it in place is harmless.
- **Starter code:**

  ```js
  function reverseText(text) {
    // TODO: split into characters, reverse that array, join it back
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Reverse With a Backward Loop

- **Difficulty:** Beginner
- **Concepts:** counting an index downward, accumulator, building a string
- **Problem description:** Reverse text again, but this time without `split`, `reverse` or `join`. Write `reverseByLoop(text)` that walks the string from its **last** position to its first and adds each character to a result string. This is the way to reverse when no array is available, and it shows how a loop can count downward.
- **Input:** `text`, a string.
- **Output:** A new string with the characters in the opposite order.
- **Constraints:** `0 <= text.length <= 1000`. Do not call `split`, `reverse` or `join`.
- **Example:**

  ```text
  Input:  reverseByLoop('abc')
  Output: 'cba'
  Input:  reverseByLoop('level up')
  Output: 'pu level'
  Input:  reverseByLoop('')
  Output: ''
  ```

- **Explanation:** For `'abc'` the positions 2, 1, 0 hold `c`, `b`, `a`. Adding them to the result in that order gives `'cba'`. For the empty string there are no positions, so the loop never runs and the result stays `''`.
- **Hints:**
  - **Hint 1:** What is the last valid position of a string of length `n`?
  - **Hint 2:** Start the loop variable at that position, keep going while it is at least 0, and subtract 1 each turn.
  - **Hint 3:** `let result = ''`, then `for (let index = text.length - 1; index >= 0; index -= 1) { result += text[index]; }` and return `result`.
- **Starter code:**

  ```js
  function reverseByLoop(text) {
    // TODO: start at the last index, go down to 0, and add each character to a result
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Second Word

- **Difficulty:** Beginner
- **Concepts:** `split(' ')`, reading an array item, a missing item
- **Problem description:** Write `secondWord(sentence)` that returns the second word of a sentence, or an empty string `''` when the sentence has only one word. Words are separated by single spaces. Splitting the sentence on spaces gives an array of words, but asking an array for a position that does not exist gives `undefined`, so the function must check before it reads.
- **Input:** `sentence`, a non-empty string of words separated by exactly one space, with no space at the start or the end.
- **Output:** A string.
- **Constraints:** `1 <= sentence.length <= 200`.
- **Example:**

  ```text
  Input:  secondWord('the quick brown fox')
  Output: 'quick'
  Input:  secondWord('hello')
  Output: ''
  Input:  secondWord('go home')
  Output: 'home'
  ```

- **Explanation:** `'the quick brown fox'` splits into four words, and the item at position 1 is `'quick'`. `'hello'` splits into the one-item array `['hello']`, which has no position 1, so we return `''` instead of `undefined`.
- **Hints:**
  - **Hint 1:** What does `'a b c'.split(' ')` return?
  - **Hint 2:** The second word sits at position 1. When does that position not exist?
  - **Hint 3:** Split, and if the array has fewer than 2 items return `''`; otherwise return the item at position 1.
- **Starter code:**

  ```js
  function secondWord(sentence) {
    // TODO: split on spaces and return the word at position 1, or '' if there is none
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Make a Slug

- **Difficulty:** Beginner
- **Concepts:** `split(' ')`, `map`, `join('-')`
- **Problem description:** Web addresses often contain a **slug**: the page title in small letters with hyphens between the words, for example `top-10-tips`. Write `makeSlug(title)` that turns a title into a slug. Use `map` to make every word lower-case, then join the words with hyphens.
- **Input:** `title`, a non-empty string of words separated by single spaces, containing only letters and digits.
- **Output:** A string.
- **Constraints:** `1 <= title.length <= 100`. No leading, trailing or repeated spaces.
- **Example:**

  ```text
  Input:  makeSlug('Hello Big World')
  Output: 'hello-big-world'
  Input:  makeSlug('Top 10 Tips')
  Output: 'top-10-tips'
  Input:  makeSlug('Hello')
  Output: 'hello'
  ```

- **Explanation:** `'Hello Big World'` splits into three words. Mapping `toLowerCase` over them gives `['hello', 'big', 'world']`, and joining with `'-'` gives the slug. A single word has no hyphen, and digits are unchanged by `toLowerCase`.
- **Hints:**
  - **Hint 1:** Split the title into words first. Which separator?
  - **Hint 2:** `array.map((word) => ...)` returns a new array in which each word has been transformed.
  - **Hint 3:** `title.split(' ').map((word) => word.toLowerCase()).join('-')`.
- **Starter code:**

  ```js
  function makeSlug(title) {
    // TODO: split into words, lower-case each word with map, join with hyphens
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Upper-Case a Letter by Code

- **Difficulty:** Beginner
- **Concepts:** case conversion with codes, a range test, `if`
- **Problem description:** A small letter and its capital differ by exactly 32 in their codes (`'a'` is 97 and `'A'` is 65). Write `toUpperLetter(character)` that returns the capital version of a small letter and returns every other character unchanged. Do not call `toUpperCase()`: the point is to do it with codes.
- **Input:** `character`, a string of exactly one character (any character).
- **Output:** A one-character string.
- **Constraints:** Only the 26 small letters `'a'` to `'z'` change. Capitals, digits and symbols come back as they are.
- **Example:**

  ```text
  Input:  toUpperLetter('g')
  Output: 'G'
  Input:  toUpperLetter('G')
  Output: 'G'
  Input:  toUpperLetter('7')
  Output: '7'
  ```

- **Explanation:** The code of `'g'` is 103. It is in the small-letter range 97 to 122, so subtracting 32 gives 71, which is `'G'`. The capital `'G'` (71) and the digit `'7'` (55) are outside that range and are returned unchanged.
- **Hints:**
  - **Hint 1:** First decide whether the character is a small letter. Which two code numbers mark the range?
  - **Hint 2:** If it is, the capital has a code that is 32 lower. If it is not, return the character as it came.
  - **Hint 3:** `code = character.charCodeAt(0)`; if `code >= 97 && code <= 122` return `String.fromCharCode(code - 32)`; otherwise `return character`.
- **Starter code:**

  ```js
  function toUpperLetter(character) {
    // TODO: subtract 32 from the code of a small letter, leave everything else alone
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Fix the Letter Test

- **Difficulty:** Beginner
- **Concepts:** the chained-comparison bug, `&&`, comparing characters
- **Problem description:** A student wrote `isLetter(character)` to test for a letter (small or capital), but it answers `false` for every character, even `'k'`. Find the bug and fix it. The bug is the **chained comparison**: JavaScript works out `'a' <= character` first, which gives `true` or `false`, and then compares that boolean with `'z'`, which means nothing useful. Mathematics allows `a <= x <= z`, but JavaScript needs two separate comparisons joined with `&&`.
- **Input:** `character`, a string of exactly one character.
- **Output:** `true` for `'a'` to `'z'` and `'A'` to `'Z'`, otherwise `false`.
- **Constraints:** Keep the function name and parameter. Characters can be compared directly (`character >= 'a'`) or through their codes.
- **Example:**

  ```text
  Input:  isLetter('k')
  Output: true
  Input:  isLetter('Q')
  Output: true
  Input:  isLetter('5')
  Output: false
  Input:  isLetter('_')
  Output: false
  ```

- **Explanation:** `'k'` is a small letter and `'Q'` is a capital, so both give `true`. A digit and an underscore are not letters. Note that `'_'` has code 95, between the capitals (65 to 90) and the small letters (97 to 122), so it is a good test that the two ranges are not merged into one.
- **Hints:**
  - **Hint 1:** Work out `'a' <= 'k' <= 'z'` by hand, one comparison at a time, left to right. What type does the first comparison return?
  - **Hint 2:** Each range needs two comparisons joined with `&&`.
  - **Hint 3:** Write `(character >= 'a' && character <= 'z') || (character >= 'A' && character <= 'Z')`.
- **Starter code:**

  ```js
  function isLetter(character) {
    // TODO: this version returns false for every character; fix it
    return ('a' <= character <= 'z') || ('A' <= character <= 'Z');
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Remove the Vowels

- **Difficulty:** Beginner
- **Concepts:** filtering characters, accumulator, `for...of`, `includes`
- **Problem description:** Write `removeVowels(text)` that returns `text` without its vowels. The vowels are `a`, `e`, `i`, `o`, `u` in small or capital form (`y` is not counted as a vowel here). Every other character, including spaces and punctuation, stays in its original order. A loop visits each character; if the character is a vowel it is skipped, otherwise it is added to the result.
- **Input:** `text`, a string.
- **Output:** A string.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  removeVowels('Education')
  Output: 'dctn'
  Input:  removeVowels('Hello World')
  Output: 'Hll Wrld'
  Input:  removeVowels('AEIOU')
  Output: ''
  ```

- **Explanation:** In `'Education'` the vowels `E`, `u`, `a`, `i`, `o` are removed, and `d`, `c`, `t`, `n` remain in order. In `'Hello World'` the spaces and consonants stay, and `e`, `o`, `o` disappear. In `'AEIOU'` every character is a vowel.
- **Hints:**
  - **Hint 1:** How can you ask "is this character one of these ten letters?" without ten comparisons?
  - **Hint 2:** The text `'aeiouAEIOU'` contains every vowel, and `includes` tells you whether a character is in it.
  - **Hint 3:** `let result = ''`; for each character, if `!'aeiouAEIOU'.includes(character)` add it to `result`; return `result`.
- **Starter code:**

  ```js
  function removeVowels(text) {
    // TODO: build a result from the characters that are not vowels
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Alphabet Position

- **Difficulty:** Beginner
- **Concepts:** letter position from code, case-insensitive handling, range test
- **Problem description:** Write `alphabetPosition(character)` that returns the position of a letter in the alphabet, where `a` is 1 and `z` is 26, for small and capital letters alike. For any character that is not a letter, return `0`. The idea: after turning the letter into its small form, its position is its code minus 96 (because `'a'` has code 97).
- **Input:** `character`, a string of exactly one character.
- **Output:** A number from 0 to 26.
- **Constraints:** Letters are the 26 English letters in either case.
- **Example:**

  ```text
  Input:  alphabetPosition('c')
  Output: 3
  Input:  alphabetPosition('Z')
  Output: 26
  Input:  alphabetPosition('3')
  Output: 0
  ```

- **Explanation:** `'c'` has code 99, and 99 - 96 is 3. `'Z'` becomes `'z'` (122), and 122 - 96 is 26. The digit `'3'` is not in the range 97 to 122, so the answer is 0.
- **Hints:**
  - **Hint 1:** Capital and small letters have the same position. How can you treat them the same way before using the code?
  - **Hint 2:** Convert to lower case, read the code, and check that it lies between 97 and 122.
  - **Hint 3:** If the code is in range return `code - 96`; otherwise return `0`.
- **Starter code:**

  ```js
  function alphabetPosition(character) {
    // TODO: lower-case it, test the code range, return code - 96 (or 0)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Initials

- **Difficulty:** Beginner
- **Concepts:** `split(' ')`, first character of each word, accumulator
- **Problem description:** Write `initialsOf(fullName)` that returns the capital first letters of every word of a name, glued together without separators: `'maya rao patel'` gives `'MRP'`. Words are separated by single spaces, and a word may be a single letter.
- **Input:** `fullName`, a non-empty string of words separated by single spaces (no spaces at the start or end).
- **Output:** A string of capital letters, one per word.
- **Constraints:** Every word has at least one character. The first character of each word is a letter.
- **Example:**

  ```text
  Input:  initialsOf('maya rao patel')
  Output: 'MRP'
  Input:  initialsOf('ada')
  Output: 'A'
  Input:  initialsOf('Jean-Luc Picard')
  Output: 'JP'
  ```

- **Explanation:** Splitting `'maya rao patel'` gives three words whose first characters are `m`, `r`, `p`; capitalised and joined they are `'MRP'`. `'Jean-Luc'` is one word (the hyphen is not a space), so it contributes only `J`.
- **Hints:**
  - **Hint 1:** First break the name into words. Which separator?
  - **Hint 2:** For each word, the first character is `word[0]`. Make it a capital and add it to a result.
  - **Hint 3:** `let initials = ''`; `for (const word of fullName.split(' '))` add `word[0].toUpperCase()`; return `initials`.
- **Starter code:**

  ```js
  function initialsOf(fullName) {
    // TODO: take the first letter of every word, in capitals
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Swap the Case

- **Difficulty:** Beginner
- **Concepts:** case conversion in both directions, code ranges, accumulator
- **Problem description:** Write `swapCase(text)` that turns every capital letter into its small version and every small letter into its capital version, leaving digits, spaces and symbols alone. Do it with character codes (plus or minus 32) and **without** `toUpperCase()` or `toLowerCase()`. Problem 11 handled one direction for a single character; here you need both directions and a loop over a whole text.
- **Input:** `text`, a string.
- **Output:** A new string of the same length.
- **Constraints:** `0 <= text.length <= 1000`. Only the English letters `a` to `z` and `A` to `Z` change.
- **Example:**

  ```text
  Input:  swapCase('Hello, World 42')
  Output: 'hELLO, wORLD 42'
  Input:  swapCase('aBc')
  Output: 'AbC'
  Input:  swapCase('')
  Output: ''
  ```

- **Explanation:** `H` (code 72, a capital) becomes code 104, which is `h`, while `e` (code 101, small) becomes code 69, which is `E`. The comma, spaces and digits are outside both ranges, so they are copied unchanged.
- **Hints:**
  - **Hint 1:** For each character you need three cases: capital, small, or neither.
  - **Hint 2:** A capital has a code from 65 to 90 and gains 32. A small letter has a code from 97 to 122 and loses 32.
  - **Hint 3:** Loop with `for...of`; read the code; `if` capital add `String.fromCharCode(code + 32)`; `else if` small add `String.fromCharCode(code - 32)`; `else` add the character itself.
- **Starter code:**

  ```js
  function swapCase(text) {
    // TODO: swap capitals and small letters using character codes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Codes of a Word

- **Difficulty:** Beginner
- **Concepts:** collecting values in an array, `push`, `charCodeAt`, predict then implement
- **Problem description:** Write `codesOfWord(word)` that returns an array holding the code of every character of `word`, in order. **Predict first:** without running anything, work out the array for `'Cab'` using `'C'` = 67, `'a'` = 97 and `'b'` = 98. Then write the function and compare. This is how texts are turned into numbers for storage, hashing and ciphers.
- **Input:** `word`, a string.
- **Output:** An array of numbers, the same length as `word`.
- **Constraints:** `0 <= word.length <= 100`.
- **Example:**

  ```text
  Input:  codesOfWord('Hi')
  Output: [72, 105]
  Input:  codesOfWord('a1')
  Output: [97, 49]
  Input:  codesOfWord('')
  Output: []
  ```

- **Explanation:** `'H'` is 72 and `'i'` is 105. The digit character `'1'` has code 49 (the code of `'0'` is 48), not 1. The empty word has no characters, so the result is an empty array.
- **Hints:**
  - **Hint 1:** Start with an empty array and decide what to add for each character.
  - **Hint 2:** `array.push(value)` adds one item at the end. The value to add is the character's code.
  - **Hint 3:** `const codes = []`; loop over the positions with `for (let index = 0; index < word.length; index += 1)`; `codes.push(word.charCodeAt(index))`; return `codes`.
- **Starter code:**

  ```js
  function codesOfWord(word) {
    // TODO: build an array holding the code of each character
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Word From Codes

- **Difficulty:** Beginner
- **Concepts:** `String.fromCharCode`, looping over an array, accumulator
- **Problem description:** Write `wordFromCodes(codes)`, the reverse of Problem 17: it receives an array of character codes and returns the text they spell. A secret message sent as numbers can be read with this function.
- **Input:** `codes`, an array of integers from 32 to 126.
- **Output:** A string with one character per code, in the same order.
- **Constraints:** `0 <= codes.length <= 100`.
- **Example:**

  ```text
  Input:  wordFromCodes([72, 105])
  Output: 'Hi'
  Input:  wordFromCodes([97, 49, 33])
  Output: 'a1!'
  Input:  wordFromCodes([])
  Output: ''
  ```

- **Explanation:** 72 is `'H'` and 105 is `'i'`, so the text is `'Hi'`. The second example mixes a letter, a digit character (49) and a symbol (33). An empty array spells an empty text.
- **Hints:**
  - **Hint 1:** Which tool turns one number into one character?
  - **Hint 2:** Start with an empty string and add one character per code. A `for...of` loop works on arrays too.
  - **Hint 3:** `let text = ''`; `for (const code of codes) { text += String.fromCharCode(code); }`; return `text`.
- **Starter code:**

  ```js
  function wordFromCodes(codes) {
    // TODO: turn each code into a character and join them into one string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Palindrome Ignoring Spaces and Case

- **Difficulty:** Beginner
- **Concepts:** removing spaces with `split(' ')` and `join('')`, `toLowerCase`, comparing with the reverse
- **Problem description:** A **palindrome** reads the same forwards and backwards. A phrase such as `'Never odd or even'` is a palindrome once you ignore the spaces and the difference between capitals and small letters. Write `isPhrasePalindrome(phrase)` that returns `true` for such phrases. Clean the phrase first (no spaces, all small letters), then compare it with its own reverse.
- **Input:** `phrase`, a string of letters and single spaces.
- **Output:** A boolean.
- **Constraints:** `0 <= phrase.length <= 200`. There is no punctuation (Problem 23 adds it). An empty phrase counts as a palindrome.
- **Example:**

  ```text
  Input:  isPhrasePalindrome('Never odd or even')
  Output: true
  Input:  isPhrasePalindrome('hello there')
  Output: false
  Input:  isPhrasePalindrome('Race car')
  Output: true
  ```

- **Explanation:** `'Never odd or even'` becomes `'neveroddoreven'` after cleaning, and that reads the same backwards. `'hello there'` becomes `'hellothere'`, whose reverse `'erehtolleh'` is different.
- **Hints:**
  - **Hint 1:** Two letters only match if they have the same case, so clean the case first.
  - **Hint 2:** Splitting on `' '` and joining with `''` removes every space.
  - **Hint 3:** `cleaned = phrase.toLowerCase().split(' ').join('')`; `reversed = cleaned.split('').reverse().join('')`; return `cleaned === reversed`.
- **Starter code:**

  ```js
  function isPhrasePalindrome(phrase) {
    // TODO: remove the spaces, make it lower-case, compare it with its reverse
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Longest Word

- **Difficulty:** Beginner
- **Concepts:** best-so-far, `split(' ')`, comparing lengths, ties
- **Problem description:** Write `longestWord(sentence)` that returns the longest word of a sentence. If several words share the longest length, return the **first** of them. Keep a "best so far" variable, and replace it only when a word is strictly longer.
- **Input:** `sentence`, a non-empty string of words separated by single spaces, with no spaces at the start or end.
- **Output:** A string, one of the words.
- **Constraints:** `1 <= sentence.length <= 500`.
- **Example:**

  ```text
  Input:  longestWord('the quick brown fox')
  Output: 'quick'
  Input:  longestWord('a bb ccc')
  Output: 'ccc'
  Input:  longestWord('cat dog')
  Output: 'cat'
  ```

- **Explanation:** In the first sentence `'quick'` and `'brown'` both have 5 letters, and `'quick'` comes first. In the last sentence both words have 3 letters, so the first one wins. Replacing the best word only when the new word is **strictly** longer (`>`, not `>=`) gives that tie rule.
- **Hints:**
  - **Hint 1:** What would you do with a pencil while reading the words one by one?
  - **Hint 2:** Start with the first word as the best, then compare each later word's `length` with the best one's.
  - **Hint 3:** `const words = sentence.split(' ')`; `let longest = words[0]`; for each word, `if (word.length > longest.length) { longest = word; }`; return `longest`.
- **Starter code:**

  ```js
  function longestWord(sentence) {
    // TODO: keep the longest word seen so far; replace it only when a word is longer
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Normalize the Spaces

- **Difficulty:** Basic
- **Concepts:** normalising text, empty pieces from `split(' ')`, `filter`, `join`
- **Problem description:** Text typed by people often has spaces at the ends and several spaces between words. Write `normalizeSpaces(text)` that returns the text with no spaces at the start or end and exactly one space between neighbouring words. **Normalising** means bringing messy text into one standard shape. Remember that `split(' ')` makes an empty piece for every extra space, and those empty pieces must be thrown away.
- **Input:** `text`, a string whose only whitespace character is the ordinary space (no tabs or line breaks).
- **Output:** A string.
- **Constraints:** `0 <= text.length <= 1000`. A text of only spaces gives `''`.
- **Example:**

  ```text
  Input:  normalizeSpaces('  too    many   spaces ')
  Output: 'too many spaces'
  Input:  normalizeSpaces('one')
  Output: 'one'
  Input:  normalizeSpaces('     ')
  Output: ''
  ```

- **Explanation:** Splitting `'  too    many   spaces '` on single spaces gives the words plus many empty strings from the extra spaces. Keeping only the non-empty pieces leaves `['too', 'many', 'spaces']`, and joining with one space gives the answer. The all-spaces text has no words at all.
- **Hints:**
  - **Hint 1:** What does `'a  b'.split(' ')` return? Which item is unwanted?
  - **Hint 2:** `array.filter((piece) => piece !== '')` keeps only the non-empty pieces.
  - **Hint 3:** `text.split(' ').filter((piece) => piece !== '').join(' ')`.
- **Starter code:**

  ```js
  function normalizeSpaces(text) {
    // TODO: split on spaces, drop the empty pieces, join with a single space
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Title Case

- **Difficulty:** Basic
- **Concepts:** capitalising each word, `slice`, `map`, normalising spaces
- **Problem description:** Write `toTitleCase(sentence)` that returns the sentence with every word starting with a capital letter followed by small letters, and exactly one space between words (no spaces at the ends). The input may have odd capitals and extra spaces: `'the  qUICK brown FOX '` becomes `'The Quick Brown Fox'`.
- **Input:** `sentence`, a string of letters and ordinary spaces.
- **Output:** A string.
- **Constraints:** `0 <= sentence.length <= 500`. An empty or all-space input gives `''`.
- **Example:**

  ```text
  Input:  toTitleCase('the  qUICK brown FOX ')
  Output: 'The Quick Brown Fox'
  Input:  toTitleCase('a')
  Output: 'A'
  Input:  toTitleCase('   ')
  Output: ''
  ```

- **Explanation:** After dropping the empty pieces the words are `the`, `qUICK`, `brown`, `FOX`. Each word becomes its first letter in capitals plus the rest in small letters: `The`, `Quick`, `Brown`, `Fox`.
- **Hints:**
  - **Hint 1:** First get a clean list of words, as in Problem 21.
  - **Hint 2:** For one word, `word[0].toUpperCase()` is the first letter and `word.slice(1).toLowerCase()` is the rest.
  - **Hint 3:** Filter the empty pieces, `map` each word to the capitalised version, then `join(' ')`.
- **Starter code:**

  ```js
  function toTitleCase(sentence) {
    // TODO: clean the words, capitalise each one, join with single spaces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Count Palindrome Words

- **Difficulty:** Basic
- **Concepts:** cleaning each word, palindrome test, skipping empty results, counting
- **Problem description:** Write `countPalindromeWords(sentence)` that counts the words of a sentence that are palindromes. Before testing a word, ignore capitals and remove everything that is not an English letter (punctuation, digits, hyphens). A word that has **no letters left** after cleaning is not counted. Words are the non-empty pieces between spaces.
- **Input:** `sentence`, a string.
- **Output:** A number, the count of palindrome words.
- **Constraints:** `0 <= sentence.length <= 500`. A single letter counts as a palindrome.
- **Example:**

  ```text
  Input:  countPalindromeWords('Anna saw a kayak at noon')
  Output: 4
  Input:  countPalindromeWords('Wow -- level!')
  Output: 2
  Input:  countPalindromeWords('')
  Output: 0
  ```

- **Explanation:** In the first sentence `Anna`, `a`, `kayak` and `noon` are palindromes, while `saw` and `at` are not. In the second, `--` has no letters, so it is skipped; `Wow` and `level!` (cleaned to `level`) count.
- **Hints:**
  - **Hint 1:** Split the work: one small function that cleans a word, and a loop that tests each cleaned word.
  - **Hint 2:** Cleaning keeps only characters whose lower-case code is from 97 to 122. A palindrome equals its own reverse.
  - **Hint 3:** For each non-empty piece, `cleaned = lettersOnly(word)`; if `cleaned !== ''` and `cleaned === reverse(cleaned)`, add 1 to a counter.
- **Starter code:**

  ```js
  function countPalindromeWords(sentence) {
    // TODO: clean every word, skip the ones with no letters, count the palindromes
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Fix the Wrap-Around

- **Difficulty:** Basic
- **Concepts:** alphabet index, `% 26`, wrap-around
- **Problem description:** A student wrote `shiftLowercaseLetter(letter, shift)` to move a small letter `shift` steps along the alphabet. It works for `'a'` shifted by 3 (giving `'d'`), but `'y'` shifted by 3 gives `'|'` instead of `'b'`, because the alphabet must **start again** after `z`, like a clock after 12. Fix the function so that it wraps around. The idea: number the letters 0 to 25, add the shift, take the remainder after dividing by 26, and convert back.
- **Input:** `letter`, a string of one small letter `'a'` to `'z'`; `shift`, an integer from 0 to 25.
- **Output:** A one-character string, a small letter.
- **Constraints:** Keep the name and the parameters.
- **Example:**

  ```text
  Input:  shiftLowercaseLetter('a', 3)
  Output: 'd'
  Input:  shiftLowercaseLetter('y', 3)
  Output: 'b'
  Input:  shiftLowercaseLetter('z', 1)
  Output: 'a'
  Input:  shiftLowercaseLetter('m', 0)
  Output: 'm'
  ```

- **Explanation:** `'y'` is index 24. Adding 3 gives 27, but there are only 26 letters, so 27 wraps to `27 % 26 = 1`, which is `'b'`. The old code skipped the wrap and used code 124, the symbol `|`.
- **Hints:**
  - **Hint 1:** Work out `'y'` + 3 by hand on the alphabet written in a circle. Where do you land?
  - **Hint 2:** Subtract 97 to get an index from 0 to 25. The remainder operator `%` makes numbers wrap.
  - **Hint 3:** `index = letter.charCodeAt(0) - 97`; `moved = (index + shift) % 26`; return `String.fromCharCode(97 + moved)`.
- **Starter code:**

  ```js
  function shiftLowercaseLetter(letter, shift) {
    // TODO: this version has no wrap-around, so 'y' shifted by 3 gives '|'; fix it
    return String.fromCharCode(letter.charCodeAt(0) + shift);
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Caesar Cipher

- **Difficulty:** Basic
- **Concepts:** shifting letters, keeping case, leaving other characters alone, `% 26`
- **Problem description:** A **Caesar cipher** hides a message by replacing every letter with the letter `shift` places further along the alphabet, wrapping from `z` back to `a`. Write `caesarEncrypt(text, shift)` that encrypts `text`. Capital letters stay capitals and small letters stay small. Digits, spaces and punctuation are not letters, so they are copied unchanged. Julius Caesar reportedly used a shift of 3.
- **Input:** `text`, a string; `shift`, an integer from 0 to 25.
- **Output:** A string of the same length.
- **Constraints:** `0 <= text.length <= 1000`. Only the English letters change.
- **Example:**

  ```text
  Input:  caesarEncrypt('Hello, World!', 3)
  Output: 'Khoor, Zruog!'
  Input:  caesarEncrypt('xyz', 3)
  Output: 'abc'
  Input:  caesarEncrypt('Keep It', 0)
  Output: 'Keep It'
  ```

- **Explanation:** `H` moves three places to `K`, `e` to `h`, `l` to `o` and `o` to `r`. The comma and space are copied. `W o r l d` become `Z r u o g`. In `'xyz'`, `x` wraps to `a`, `y` to `b` and `z` to `c`.
- **Hints:**
  - **Hint 1:** A capital and a small letter use the same idea but different starting codes (65 and 97). Decide the starting code first.
  - **Hint 2:** For a letter: `index = code - start`, `moved = (index + shift) % 26`, new code `start + moved`.
  - **Hint 3:** Loop over the characters; for a small letter use start 97, for a capital start 65, otherwise copy the character; add the result to an accumulator.
- **Starter code:**

  ```js
  function caesarEncrypt(text, shift) {
    // TODO: shift every letter by `shift` places with wrap-around, keep other characters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Shift by Any Amount

- **Difficulty:** Basic
- **Concepts:** negative remainders, normalising a shift, decrypting
- **Problem description:** Problem 25 allowed shifts from 0 to 25 only. A real cipher tool must accept any whole number: a **negative** shift moves letters backwards (so `-3` undoes a shift of 3, which is how you decrypt), and a shift above 25 simply goes around the alphabet more than once. Write `shiftAnyAmount(text, shift)` that shifts every letter by `shift` places, for any integer `shift`, keeping case and leaving other characters unchanged. Beware that in JavaScript `-1 % 26` is `-1`, not `25`.
- **Input:** `text`, a string; `shift`, any integer (positive, negative or zero).
- **Output:** A string.
- **Constraints:** `0 <= text.length <= 1000`, `-1000 <= shift <= 1000`.
- **Example:**

  ```text
  Input:  shiftAnyAmount('abc', -1)
  Output: 'zab'
  Input:  shiftAnyAmount('Khoor, Zruog!', -3)
  Output: 'Hello, World!'
  Input:  shiftAnyAmount('abc', 29)
  Output: 'def'
  ```

- **Explanation:** Shifting `a` back by one wraps to `z`. Undoing the encryption of Problem 25 with `-3` restores `'Hello, World!'`. A shift of 29 is the same as 3 (29 - 26), because 26 steps bring every letter back to itself.
- **Hints:**
  - **Hint 1:** What does `(0 + -1) % 26` give in JavaScript? What would you like it to give?
  - **Hint 2:** You can turn any shift into an equivalent number from 0 to 25 first. Adding 26 to a negative remainder makes it positive.
  - **Hint 3:** `steps = ((shift % 26) + 26) % 26`, then use `steps` exactly as in Problem 25.
- **Starter code:**

  ```js
  function shiftAnyAmount(text, shift) {
    // TODO: turn shift into a number from 0 to 25, then shift each letter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Longest Run

- **Difficulty:** Basic
- **Concepts:** remembering the previous character, current and best counters
- **Problem description:** A **run** is a stretch of the same character repeated, such as `bbb` in `'aabbbcc'`. Write `longestRun(text)` that returns the length of the longest run in `text`. You need to compare each character with the one before it: if they are equal, the current run grows; otherwise a new run of length 1 starts.
- **Input:** `text`, a string.
- **Output:** A number, the length of the longest run (0 for the empty string).
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  longestRun('aabbbcc')
  Output: 3
  Input:  longestRun('abc')
  Output: 1
  Input:  longestRun('aaaa')
  Output: 4
  Input:  longestRun('')
  Output: 0
  ```

- **Explanation:** In `'aabbbcc'` the runs are `aa`, `bbb`, `cc` with lengths 2, 3, 2, so the answer is 3. In `'aaaa'` the whole text is one run, which is why the answer must be updated while the loop runs and not only when a run ends.
- **Hints:**
  - **Hint 1:** Two numbers are needed: the length of the run you are standing in, and the best length seen so far.
  - **Hint 2:** At position `index`, compare `text[index]` with `text[index - 1]`. The first position has no previous character.
  - **Hint 3:** If it matches the previous character add 1 to `current`, otherwise set `current = 1`. After each step, if `current > best` then `best = current`.
- **Starter code:**

  ```js
  function longestRun(text) {
    // TODO: track the current run length and the best run length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Compare Two Texts by Code

- **Difficulty:** Basic
- **Concepts:** string comparison, first difference, prefixes, `charCodeAt`
- **Problem description:** The operators `<` and `>` compare strings by looking at the first position where the two texts differ and comparing the **codes** of the characters there. If one text is the beginning of the other, the shorter one is smaller. Write `compareTexts(first, second)` that does this by hand and returns `-1` if `first` comes before `second`, `1` if it comes after, and `0` if the texts are equal. Do not use `<` or `>` on whole strings, and do not use `localeCompare`.
- **Input:** `first` and `second`, strings.
- **Output:** `-1`, `0` or `1`.
- **Constraints:** `0 <= first.length, second.length <= 1000`.
- **Example:**

  ```text
  Input:  compareTexts('apple', 'apricot')
  Output: -1
  Input:  compareTexts('Zebra', 'apple')
  Output: -1
  Input:  compareTexts('app', 'apple')
  Output: -1
  Input:  compareTexts('cat', 'cat')
  Output: 0
  Input:  compareTexts('b', 'a')
  Output: 1
  ```

- **Explanation:** `'apple'` and `'apricot'` share `ap`, then `p` (112) is smaller than `r` (114), so the answer is `-1`. In the second example `'Z'` (90) is smaller than `'a'` (97), which is why capitals sort before small letters. `'app'` is the beginning of `'apple'`, so the shorter text is smaller.
- **Hints:**
  - **Hint 1:** Walk along both texts together, but only as far as the shorter one goes.
  - **Hint 2:** At the first position where the codes differ, the smaller code decides the answer.
  - **Hint 3:** If the loop finds no difference, the lengths decide: equal lengths give `0`, otherwise the shorter text is smaller.
- **Starter code:**

  ```js
  function compareTexts(first, second) {
    // TODO: find the first position where the codes differ; fall back on the lengths
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Sort Words Ignoring Case

- **Difficulty:** Basic
- **Concepts:** the default sort order, a comparator on lower-case copies, ties, not changing the input
- **Problem description:** `['banana', 'Cherry', 'apple'].sort()` gives `['Cherry', 'apple', 'banana']`, because the default order compares codes and capitals come first. People expect `apple, banana, Cherry`. Write `sortWordsIgnoringCase(words)` that returns a **new** array in that order. Compare the lower-case versions of two words first. When the lower-case versions are equal (such as `'a'` and `'A'`), fall back on comparing the original words by code, so the result is always the same. The input array must not be changed.
- **Input:** `words`, an array of strings.
- **Output:** A new sorted array.
- **Constraints:** `0 <= words.length <= 1000`. You may use `sort` with a comparator ([Sorting Basics](../03-sorting-basics/lesson.md)).
- **Example:**

  ```text
  Input:  sortWordsIgnoringCase(['banana', 'Cherry', 'apple'])
  Output: ['apple', 'banana', 'Cherry']
  Input:  sortWordsIgnoringCase(['b', 'B', 'a', 'A'])
  Output: ['A', 'a', 'B', 'b']
  Input:  sortWordsIgnoringCase([])
  Output: []
  ```

- **Explanation:** In the first example the lower-case versions are `banana`, `cherry`, `apple`, which sort as `apple`, `banana`, `cherry`, so the original words appear in that order. In the second, `'A'` and `'a'` have equal lower-case versions, so the code order decides: `'A'` (65) before `'a'` (97).
- **Hints:**
  - **Hint 1:** `sort` changes the array it is called on. How do you avoid damaging the input?
  - **Hint 2:** A comparator returns a negative number, zero or a positive number. Compare `a.toLowerCase()` with `b.toLowerCase()` first.
  - **Hint 3:** If the lower-case versions are equal, compare `a` with `b` directly. Return `0` only when the words are identical.
- **Starter code:**

  ```js
  function sortWordsIgnoringCase(words) {
    // TODO: sort a copy with a comparator that ignores case, then breaks ties by code
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Is It Plain ASCII

- **Difficulty:** Basic
- **Concepts:** ASCII and Unicode, code units, early `return`
- **Problem description:** ASCII covers only the codes 0 to 127: English letters, digits, ordinary punctuation and a few control characters. Anything else (an accented letter such as `é`, a letter from another alphabet, an emoji) needs Unicode and has a code of 128 or more. Write `isPlainAscii(text)` that returns `true` when every code unit of `text` is below 128. Systems that only accept plain ASCII (old file names, some network protocols) use exactly this check. **Predict first:** is `'café'` plain ASCII?
- **Input:** `text`, a string.
- **Output:** A boolean.
- **Constraints:** `0 <= text.length <= 1000`. The empty string is plain ASCII.
- **Example:**

  ```text
  Input:  isPlainAscii('Hello, World!')
  Output: true
  Input:  isPlainAscii('café')
  Output: false
  Input:  isPlainAscii('')
  Output: true
  ```

- **Explanation:** Every character of `'Hello, World!'` has a code under 128. In `'café'` the letter `é` has code 233, so the answer is `false`. An emoji is stored as two code units, both far above 127.
- **Hints:**
  - **Hint 1:** What number separates ASCII codes from the rest?
  - **Hint 2:** Check every position. As soon as you find one code that is 128 or more, the answer is settled.
  - **Hint 3:** Loop over the positions with `charCodeAt(index)`. If `code >= 128` return `false` straight away. Return `true` after the loop.
- **Starter code:**

  ```js
  function isPlainAscii(text) {
    // TODO: return false at the first code that is 128 or more; true if none is
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Run-Length Decode

- **Difficulty:** Intermediate
- **Concepts:** reading multi-digit numbers from text, digit values by code, `repeat`
- **Problem description:** The lesson showed how to **encode** text as runs: `'aaabcc'` becomes `'a3b1c2'`, each character followed by how many times it repeats. Write `runLengthDecode(encoded)` that goes back: `'a3b1c2'` becomes `'aaabcc'`. The counts can have **several digits** (`'x12'` means twelve `x` characters), so you cannot read just one digit after each letter. Build each count digit by digit: for a digit, `count = count * 10 + digitValue`.
- **Input:** `encoded`, a string made of letters, each immediately followed by a count of one or more digits (a count of at least 1).
- **Output:** The decoded string.
- **Constraints:** `0 <= encoded.length <= 1000`. The input is always valid, and the letters are never digits.
- **Example:**

  ```text
  Input:  runLengthDecode('a3b1c2')
  Output: 'aaabcc'
  Input:  runLengthDecode('x12')
  Output: 'xxxxxxxxxxxx'
  Input:  runLengthDecode('')
  Output: ''
  ```

- **Explanation:** `a3` expands to `aaa`, `b1` to `b` and `c2` to `cc`. For `x12` the digits `1` then `2` build the number 12 (`1 * 10 + 2`), so twelve `x` characters are written.
- **Hints:**
  - **Hint 1:** When you see a letter, you do not yet know its count. When can you write the run out?
  - **Hint 2:** Remember the current letter and the count so far. A digit updates the count. A new letter means the previous run is finished, so write it out and start the next run.
  - **Hint 3:** After the loop the last run is still waiting. Use `currentCharacter.repeat(count)` to write a run (repeating zero times gives `''`, which is handy for the very first letter).
- **Starter code:**

  ```js
  function runLengthDecode(encoded) {
    // TODO: remember the current letter and its count; write each run when the next letter appears
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Compress Only When Shorter

- **Difficulty:** Intermediate
- **Concepts:** run-length encoding, comparing lengths, when compression does not help
- **Problem description:** Run-length encoding is not always an improvement: `'abc'` encodes to `'a1b1c1'`, which is twice as long. Write `compressIfShorter(text)` that encodes the text as runs (each character followed by its run length, so `'aaabbbccc'` becomes `'a3b3c3'`) but returns the encoded form **only if it is strictly shorter** than the original. Otherwise return the original text unchanged.
- **Input:** `text`, a string of letters (no digits).
- **Output:** The shorter of the two forms, preferring the original when the lengths are equal.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  compressIfShorter('aaabbbccc')
  Output: 'a3b3c3'
  Input:  compressIfShorter('abc')
  Output: 'abc'
  Input:  compressIfShorter('aabb')
  Output: 'aabb'
  Input:  compressIfShorter('aaaaaaaaaa')
  Output: 'a10'
  ```

- **Explanation:** `'aaabbbccc'` has 9 characters and its encoding has 6, so the encoding wins. `'abc'` would grow to 6. `'aabb'` encodes to `'a2b2'`, which has the same length (4), so the original is kept. Ten `a` characters compress to `'a10'`, whose count has two digits.
- **Hints:**
  - **Hint 1:** Do the compression first, as in the lesson, then decide which text to return.
  - **Hint 2:** "Strictly shorter" means `encoded.length < text.length`.
  - **Hint 3:** Write a helper `encodeRuns(text)` (current character, run length, flush the last run after the loop), then `return encoded.length < text.length ? encoded : text`.
- **Starter code:**

  ```js
  function compressIfShorter(text) {
    // TODO: build the run-length encoding, then return it only if it is shorter
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Reverse the Words

- **Difficulty:** Intermediate
- **Concepts:** reversing an array of words, normalising spaces, `filter`, `join`
- **Problem description:** Write `reverseWordOrder(sentence)` that returns the same words in the opposite order, so `'the quick brown fox'` becomes `'fox brown quick the'`. The letters inside each word keep their order (Problem 34 reverses those). The input may contain extra spaces; the result must have exactly one space between words and no spaces at the ends.
- **Input:** `sentence`, a string of words and ordinary spaces.
- **Output:** A string.
- **Constraints:** `0 <= sentence.length <= 1000`. An empty or all-space sentence gives `''`.
- **Example:**

  ```text
  Input:  reverseWordOrder('the quick brown fox')
  Output: 'fox brown quick the'
  Input:  reverseWordOrder('  hello   world ')
  Output: 'world hello'
  Input:  reverseWordOrder('one')
  Output: 'one'
  ```

- **Explanation:** The words of the second example are `hello` and `world`; the extra spaces vanish when the empty pieces are dropped. Reversing the array of words and joining with one space gives `'world hello'`.
- **Hints:**
  - **Hint 1:** Which array method reverses the order of the items?
  - **Hint 2:** Get a clean array of words first (drop the empty pieces), so that only real words are left to reorder.
  - **Hint 3:** `sentence.split(' ').filter((piece) => piece !== '').reverse().join(' ')`.
- **Starter code:**

  ```js
  function reverseWordOrder(sentence) {
    // TODO: split into clean words, reverse their order, join with single spaces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Reverse Each Word

- **Difficulty:** Intermediate
- **Concepts:** `split(' ')` keeping empty pieces, `map`, reversing inside words
- **Problem description:** Write `reverseEachWord(sentence)` that reverses the letters inside every word while leaving the **words in place** and the **spacing exactly as it was**: `'the quick brown fox'` becomes `'eht kciuq nworb xof'`, and `'  ab  cd '` becomes `'  ba  dc '` (every space is kept). In Problem 21 the empty pieces from `split(' ')` were a nuisance; here they are the reason this works, because each empty piece reverses to an empty piece and `join(' ')` puts the same spaces back.
- **Input:** `sentence`, a string of letters and ordinary spaces (any number of spaces anywhere).
- **Output:** A string of the same length.
- **Constraints:** `0 <= sentence.length <= 1000`.
- **Example:**

  ```text
  Input:  reverseEachWord('the quick brown fox')
  Output: 'eht kciuq nworb xof'
  Input:  reverseEachWord('  ab  cd ')
  Output: '  ba  dc '
  Input:  reverseEachWord('')
  Output: ''
  ```

- **Explanation:** `'  ab  cd '` splits into `['', '', 'ab', '', 'cd', '']`. Reversing each piece gives `['', '', 'ba', '', 'dc', '']`, and joining with one space gives back the same pattern of spaces around the reversed words.
- **Hints:**
  - **Hint 1:** What would `'a  b'.split(' ')` give, and what does `join(' ')` do with that array?
  - **Hint 2:** Do not filter anything this time. Apply "reverse the characters of this piece" to every piece with `map`.
  - **Hint 3:** `sentence.split(' ').map((piece) => piece.split('').reverse().join('')).join(' ')`.
- **Starter code:**

  ```js
  function reverseEachWord(sentence) {
    // TODO: reverse the characters of every piece, but keep every space where it was
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Pig Latin

- **Difficulty:** Intermediate
- **Concepts:** finding the first vowel, `slice`, three cases
- **Problem description:** **Pig Latin** is a word game. Write `toPigLatin(word)` for a word of small letters using these rules. If the word starts with a vowel (`a`, `e`, `i`, `o`, `u`), add `way` at the end. Otherwise move all the letters **before the first vowel** to the end, and add `ay`. If the word has no vowel at all (here `y` does not count as a vowel), just add `ay`. Find the position of the first vowel by looking at the characters one at a time.
- **Input:** `word`, a non-empty string of small letters `a` to `z`.
- **Output:** A string.
- **Constraints:** `1 <= word.length <= 50`.
- **Example:**

  ```text
  Input:  toPigLatin('apple')
  Output: 'appleway'
  Input:  toPigLatin('string')
  Output: 'ingstray'
  Input:  toPigLatin('cat')
  Output: 'atcay'
  Input:  toPigLatin('rhythm')
  Output: 'rhythmay'
  ```

- **Explanation:** `'apple'` starts with a vowel, so only `way` is added. In `'string'` the first vowel is `i` at position 3, so `str` moves to the end: `'ing' + 'str' + 'ay'`. `'rhythm'` has no vowel, so `ay` is simply added.
- **Hints:**
  - **Hint 1:** Everything depends on one number: the position of the first vowel. How would you find it with a loop?
  - **Hint 2:** Use `'aeiou'.includes(character)` for the test. Decide what the position is when the loop finds no vowel.
  - **Hint 3:** With `position` = first vowel (or `-1`): `-1` gives `word + 'ay'`; `0` gives `word + 'way'`; otherwise `word.slice(position) + word.slice(0, position) + 'ay'`.
- **Starter code:**

  ```js
  function toPigLatin(word) {
    // TODO: find the first vowel, then build the word by one of the three rules
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Compare Version Numbers

- **Difficulty:** Intermediate
- **Concepts:** `split('.')`, `Number`, comparing numbers not text, missing parts
- **Problem description:** Software versions such as `'1.10.2'` are numbers separated by dots. Compared as plain text, `'1.10.2'` looks **smaller** than `'1.9.9'` (because the character `'1'` comes before `'9'`), but version 1.10 is newer than 1.9. Write `compareVersions(first, second)` that returns `-1` if `first` is the older version, `1` if it is newer, and `0` if they are the same. Compare the parts from left to right **as numbers**. A missing part counts as 0, so `'1.0'` and `'1.0.0'` are equal.
- **Input:** `first` and `second`, strings of one or more non-negative whole numbers separated by single dots.
- **Output:** `-1`, `0` or `1`.
- **Constraints:** Each part is a whole number with no leading zeros (except `0` itself). At most 10 parts per version.
- **Example:**

  ```text
  Input:  compareVersions('1.10.2', '1.9.9')
  Output: 1
  Input:  compareVersions('1.0', '1.0.0')
  Output: 0
  Input:  compareVersions('0.9', '1.0')
  Output: -1
  ```

- **Explanation:** For `'1.10.2'` and `'1.9.9'` the first parts are equal, and the second parts are the numbers 10 and 9, so the first version is newer. In the second example the missing third part of `'1.0'` counts as 0, so the versions are equal.
- **Hints:**
  - **Hint 1:** `'10' < '9'` is `true` as text. What do you need to do to the parts before comparing them?
  - **Hint 2:** Split both versions on dots. Loop up to the **longer** of the two lengths, and use 0 when a version has no part at that position.
  - **Hint 3:** At the first position where the numbers differ, return `-1` or `1`. If the loop ends, return `0`.
- **Starter code:**

  ```js
  function compareVersions(first, second) {
    // TODO: compare the dot-separated parts as numbers, treating missing parts as 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Camel Case to Snake Case

- **Difficulty:** Intermediate
- **Concepts:** detecting capitals by code, scanning with an accumulator
- **Problem description:** Programmers write names in different styles. **Camel case** joins words and marks each new word with a capital (`myVariableName`). **Snake case** uses small letters and underscores (`my_variable_name`). Write `camelToSnake(name)` that converts from the first style to the second: every capital letter becomes an underscore followed by the small version of that letter.
- **Input:** `name`, a string of English letters whose first character (if there is one) is a small letter.
- **Output:** A string in snake case.
- **Constraints:** `0 <= name.length <= 100`. Every capital is treated as the start of a new word, so `'aB'` becomes `'a_b'`.
- **Example:**

  ```text
  Input:  camelToSnake('myVariableName')
  Output: 'my_variable_name'
  Input:  camelToSnake('name')
  Output: 'name'
  Input:  camelToSnake('aB')
  Output: 'a_b'
  ```

- **Explanation:** In `'myVariableName'` the capitals are `V` and `N`. Each is replaced by `_v` and `_n`, giving `'my_variable_name'`. A name with no capitals has nothing to replace.
- **Hints:**
  - **Hint 1:** How can you tell that a character is a capital letter, using its code?
  - **Hint 2:** For a capital, add an underscore **and** the small version (its code plus 32). Other characters are copied.
  - **Hint 3:** Loop with `for...of`, test `code >= 65 && code <= 90`, and build the result with `result += '_' + String.fromCharCode(code + 32)` or `result += character`.
- **Starter code:**

  ```js
  function camelToSnake(name) {
    // TODO: replace each capital letter with '_' and its small version
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Snake Case to Camel Case

- **Difficulty:** Intermediate
- **Concepts:** `split('_')`, capitalising pieces, building from the second piece on
- **Problem description:** Write `snakeToCamel(name)`, the opposite of Problem 37. A snake-case name such as `'my_variable_name'` becomes the camel-case `'myVariableName'`: the first word stays as it is, and every later word starts with a capital letter. Splitting at the underscores gives the words.
- **Input:** `name`, a string of small letters and single underscores, never starting or ending with an underscore.
- **Output:** A string in camel case.
- **Constraints:** `0 <= name.length <= 100`. Every word has at least one letter.
- **Example:**

  ```text
  Input:  snakeToCamel('my_variable_name')
  Output: 'myVariableName'
  Input:  snakeToCamel('name')
  Output: 'name'
  Input:  snakeToCamel('a_b')
  Output: 'aB'
  ```

- **Explanation:** The words of `'my_variable_name'` are `my`, `variable`, `name`. The first is kept; `variable` becomes `Variable` and `name` becomes `Name`. A name with no underscore is a single word and is unchanged.
- **Hints:**
  - **Hint 1:** What does `'my_variable_name'.split('_')` return?
  - **Hint 2:** Start the result with the first word, then loop over the remaining words (position 1 onwards).
  - **Hint 3:** For each later `word`, add `word[0].toUpperCase() + word.slice(1)` to the result.
- **Starter code:**

  ```js
  function snakeToCamel(name) {
    // TODO: split at underscores, keep the first word, capitalise the others
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Build a Long Line Efficiently

- **Difficulty:** Intermediate
- **Concepts:** building big strings, pieces in an array, one `join`, compare two versions
- **Problem description:** Write `makeCountingLine(limit)` that returns the numbers from 1 to `limit` written as text with a single space between them: `makeCountingLine(5)` is `'1 2 3 4 5'`. Write it **twice**. First build the text with `line += ...` inside the loop, and notice the nuisance of the space before every number except the first. Then rewrite it so that each number's text is pushed into an array of **pieces** and `join(' ')` is called once at the end. Because strings never change, the first version conceptually copies the growing line on every turn, while the second copies each piece only once. Real engines make `+=` fast for moderate sizes, but the pieces-and-join habit stays reliable for huge output.
- **Input:** `limit`, an integer.
- **Output:** A string.
- **Constraints:** `1 <= limit <= 100000`. No space at the start or the end.
- **Example:**

  ```text
  Input:  makeCountingLine(5)
  Output: '1 2 3 4 5'
  Input:  makeCountingLine(1)
  Output: '1'
  Input:  makeCountingLine(12)
  Output: '1 2 3 4 5 6 7 8 9 10 11 12'
  ```

- **Explanation:** With `limit` 12 the line has twelve numbers: nine with one digit and three with two. Eleven spaces separate twelve numbers. A single number has no space at all, which `join` handles without a special case.
- **Hints:**
  - **Hint 1:** For the `+=` version, when must a space be added: before the first number, or before every other number?
  - **Hint 2:** `array.push(String(number))` adds the text of a number to an array. Joining puts glue only between pieces.
  - **Hint 3:** `const pieces = []`; loop `number` from 1 to `limit` pushing `String(number)`; return `pieces.join(' ')`.
- **Starter code:**

  ```js
  function makeCountingLine(limit) {
    // TODO: collect the numbers as pieces in an array, then join them with ' ' once
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Split by Hand

- **Difficulty:** Intermediate
- **Concepts:** a buffer that is flushed at each separator, the last piece, empty pieces
- **Problem description:** `text.split(separator)` is a built-in, but it is just a loop. Write `splitByHand(text, separator)` that returns the same array without calling `split`. Collect characters into a **current piece**. When you meet the separator, push the current piece into the result and start a new empty one. After the loop the final piece is still waiting, so push it too. Empty pieces must appear exactly as `split` makes them: `'a,,b'` gives `['a', '', 'b']`.
- **Input:** `text`, a string; `separator`, a string of exactly one character.
- **Output:** An array of strings.
- **Constraints:** `0 <= text.length <= 1000`. Do not use `split`, `indexOf` or regular expressions.
- **Example:**

  ```text
  Input:  splitByHand('a,b,c', ',')
  Output: ['a', 'b', 'c']
  Input:  splitByHand('a,,b', ',')
  Output: ['a', '', 'b']
  Input:  splitByHand(',a,', ',')
  Output: ['', 'a', '']
  Input:  splitByHand('', ',')
  Output: ['']
  ```

- **Explanation:** In `',a,'` the first comma pushes the empty current piece, `a` is collected and pushed at the second comma, and the final piece is empty. That makes three pieces, with an empty one at each end. The empty text has no separators and one (empty) final piece.
- **Hints:**
  - **Hint 1:** What are the two possible things to do with each character?
  - **Hint 2:** A separator ends the current piece; any other character is added to it. What must happen to the current piece after you push it?
  - **Hint 3:** After the loop, always `pieces.push(current)`. A text with `k` separators has `k + 1` pieces.
- **Starter code:**

  ```js
  function splitByHand(text, separator) {
    // TODO: collect characters into a current piece; push it at each separator and at the end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Longest Common Prefix

- **Difficulty:** Medium
- **Concepts:** comparing column by column, an array of strings, stopping at the first mismatch
- **Problem description:** A **prefix** is the beginning of a word. Write `longestCommonPrefix(words)` that returns the longest text that is a prefix of **every** word in the array. For `['flower', 'flow', 'flight']` the answer is `'fl'`. This is how an autocomplete box finds what the suggested words have in common. Compare the words **column by column**: first the first characters of all words, then the second characters, and stop at the first column where something differs or a word ends.
- **Input:** `words`, an array of strings (possibly empty).
- **Output:** A string, possibly empty.
- **Constraints:** `0 <= words.length <= 200`, each word has at most 200 characters. An empty array gives `''`.
- **Example:**

  ```text
  Input:  longestCommonPrefix(['flower', 'flow', 'flight'])
  Output: 'fl'
  Input:  longestCommonPrefix(['dog', 'racecar', 'car'])
  Output: ''
  Input:  longestCommonPrefix(['same'])
  Output: 'same'
  Input:  longestCommonPrefix(['ab', 'abc', ''])
  Output: ''
  ```

- **Explanation:** In the first example column 0 is `f` in all three words and column 1 is `l` in all three, but column 2 is `o`, `o`, `i`, so the prefix stops after two characters. A word that is too short for the current column also stops the search, and an empty word makes the answer empty.
- **Hints:**
  - **Hint 1:** The common prefix can never be longer than the first word. Why?
  - **Hint 2:** For each column `index` of the first word, check every word: does it have a character at that column, and is it the same as the first word's?
  - **Hint 3:** On the first failure return `first.slice(0, index)`. If every column of the first word passes, the whole first word is the prefix.
- **Starter code:**

  ```js
  function longestCommonPrefix(words) {
    // TODO: check one column at a time across all words; stop at the first mismatch
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Password Rule Check

- **Difficulty:** Medium
- **Concepts:** several character classes in one pass, flags, building a list of messages
- **Problem description:** A sign-up form should tell users which password rules they broke, not just that something is wrong. Write `passwordProblems(password)` that returns an array of messages, in this fixed order, for each rule that is **not** met: `'too short'` (fewer than 8 characters), `'needs a capital letter'`, `'needs a small letter'`, `'needs a digit'`, `'needs a symbol'`. A **symbol** is any character that is not a letter and not a digit (a space counts). A strong password gives the empty array.
- **Input:** `password`, a string of plain English characters.
- **Output:** An array of strings, possibly empty.
- **Constraints:** `0 <= password.length <= 100`. Use character codes for the letter and digit tests.
- **Example:**

  ```text
  Input:  passwordProblems('Str0ng!pass')
  Output: []
  Input:  passwordProblems('Abcdef12')
  Output: ['needs a symbol']
  Input:  passwordProblems('abc')
  Output: ['too short', 'needs a capital letter', 'needs a digit', 'needs a symbol']
  ```

- **Explanation:** `'Abcdef12'` has 8 characters, a capital, small letters and digits, but no symbol. `'abc'` has only small letters and is too short, so four rules fail. The empty password fails all five rules.
- **Hints:**
  - **Hint 1:** One pass over the characters can answer four questions at once. What do you need to remember while looping?
  - **Hint 2:** Four flags that start as `false`: has a capital, has a small letter, has a digit, has a symbol. Each character sets exactly one of them to `true`.
  - **Hint 3:** After the loop, check the length and the flags in the fixed order, and `push` a message for each rule that fails.
- **Starter code:**

  ```js
  function passwordProblems(password) {
    // TODO: scan once, then report every unmet rule in the required order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Spreadsheet Column Title

- **Difficulty:** Medium
- **Concepts:** letters as a counting system, `String.fromCharCode`, `%` and `Math.floor`
- **Problem description:** Spreadsheet columns are named `A`, `B`, ..., `Z`, then `AA`, `AB`, ..., `AZ`, `BA`, ..., `ZZ`, then `AAA`, and so on. Write `columnTitle(number)` that returns the title of column number `number`, where column 1 is `'A'`. This is counting in base 26 with a twist: there is no zero digit, because `A` stands for 1 and `Z` for 26. That is why you subtract 1 before each step of the usual "remainder, then divide" method. The letters are produced from the **last** one to the first.
- **Input:** `number`, an integer.
- **Output:** A string of capital letters.
- **Constraints:** `1 <= number <= 1000000`.
- **Example:**

  ```text
  Input:  columnTitle(1)
  Output: 'A'
  Input:  columnTitle(26)
  Output: 'Z'
  Input:  columnTitle(28)
  Output: 'AB'
  Input:  columnTitle(703)
  Output: 'AAA'
  ```

- **Explanation:** Column 27 is `AA`, so column 28 is `AB`. The numbers 26 and 27 show the difficulty: after `Z` the next column needs two letters, so a plain "number to base 26" conversion would be off by one. Column 703 is `AAA` because 26 + 26 * 26 = 702 columns have one or two letters, so column 703 is the first with three.
- **Hints:**
  - **Hint 1:** Find the **last** letter first. For column 28, which letter is it, and how many columns are left to name after removing it?
  - **Hint 2:** Subtract 1 so that `A` becomes 0 and `Z` becomes 25. Then `number % 26` is the letter's index and `Math.floor(number / 26)` is what remains.
  - **Hint 3:** While `number > 0`: `number = number - 1`; put `String.fromCharCode(65 + number % 26)` **in front** of the title so far; `number = Math.floor(number / 26)`.
- **Starter code:**

  ```js
  function columnTitle(number) {
    // TODO: peel off the last letter, then repeat for what remains
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Vigenere Cipher

- **Difficulty:** Medium
- **Concepts:** a repeating key, shifting by different amounts, advancing the key only on letters
- **Problem description:** The **Vigenere cipher** is a Caesar cipher whose shift changes from letter to letter. A secret **key** word gives the shifts: `'a'` means shift 0, `'b'` means 1, ..., `'z'` means 25. The first letter of the message is shifted by the first key letter, the second by the second, and when the key runs out it starts again. Write `vigenereEncrypt(text, key)`. Capitals stay capitals and small letters stay small. Other characters are copied unchanged **and do not use up a key letter**: the key moves on only after a letter has been encrypted.
- **Input:** `text`, a string; `key`, a non-empty string of small letters.
- **Output:** The encrypted string.
- **Constraints:** `0 <= text.length <= 1000`, `1 <= key.length <= 50`.
- **Example:**

  ```text
  Input:  vigenereEncrypt('attackatdawn', 'lemon')
  Output: 'lxfopvefrnhr'
  Input:  vigenereEncrypt('Hello, World!', 'abc')
  Output: 'Hfnlp, Yosnd!'
  Input:  vigenereEncrypt('Hi!', 'b')
  Output: 'Ij!'
  ```

- **Explanation:** In the first example `a` is shifted by `l` (11) to `l`, `t` by `e` (4) to `x`, the next `t` by `m` (12) to `f`, and so on, with the key `lemon` repeating. In the second, the comma and the space do not use key letters: `W` uses the key letter after the one used for `o`, as if the punctuation were not there.
- **Hints:**
  - **Hint 1:** Keep a counter of how many letters have been encrypted so far. Which key position does it select?
  - **Hint 2:** `counter % key.length` wraps around the key. The shift is `key.charCodeAt(position) - 97`.
  - **Hint 3:** Use the Caesar loop from Problem 25 with that shift. Add 1 to the counter only in the branch that handles a letter.
- **Starter code:**

  ```js
  function vigenereEncrypt(text, key) {
    // TODO: shift each letter by the matching key letter; skip other characters without using the key
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Add Two Digit Strings

- **Difficulty:** Medium
- **Concepts:** digits from codes, adding with a carry, working from the right, building the result in reverse
- **Problem description:** JavaScript numbers lose exactness beyond about 15 digits, so a banking or cryptography program may keep a big number as a **string of digits**. Write `addDigitStrings(first, second)` that adds two such numbers and returns the sum as a string, by hand like in school: start at the rightmost digits, add them with the **carry** from the previous column, write down the last digit of the total, and carry the rest to the next column. Do not use `Number`, `BigInt` or `parseInt` on the whole strings; use the codes of single characters.
- **Input:** `first` and `second`, non-empty strings of digits without leading zeros (except the number `'0'` itself).
- **Output:** A string of digits with no leading zeros.
- **Constraints:** Each string has at most 1000 digits.
- **Example:**

  ```text
  Input:  addDigitStrings('123', '456')
  Output: '579'
  Input:  addDigitStrings('999', '1')
  Output: '1000'
  Input:  addDigitStrings('0', '0')
  Output: '0'
  ```

- **Explanation:** For `'999' + '1'`: `9 + 1 = 10`, write 0 and carry 1; `9 + 0 + 1 = 10`, write 0 and carry 1; again 0 with carry 1; the digits are used up but the carry 1 remains, so write it. The digits are produced right to left (`0, 0, 0, 1`), so reverse them to get `'1000'`.
- **Hints:**
  - **Hint 1:** Which index points at the last digit of each string? What should a string contribute when you have run past its first digit?
  - **Hint 2:** A digit character's value is `charCodeAt(index) - 48`. In each column the total is `firstDigit + secondDigit + carry`; the digit to write is `total % 10` and the new carry is `Math.floor(total / 10)`.
  - **Hint 3:** Loop while either string still has digits **or** the carry is not 0. Push each written digit into an array, then reverse the array and join it.
- **Starter code:**

  ```js
  function addDigitStrings(first, second) {
    // TODO: add column by column from the right, keeping a carry
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Word Wrap

- **Difficulty:** Medium
- **Concepts:** greedy line filling, tracking a current line, `push`, length arithmetic
- **Problem description:** A text editor or a printer breaks long text into lines of limited width without cutting words. Write `wrapText(text, width)` that returns an array of lines. Each line holds as many words as fit: words are added to the current line, separated by single spaces, as long as the line stays at most `width` characters long. When the next word would not fit, the current line is finished and the word starts a new line. This "take as much as fits" strategy is called **greedy**.
- **Input:** `text`, a string of words separated by single spaces (no spaces at the start or end, possibly empty); `width`, a positive integer.
- **Output:** An array of strings (the lines). The empty text gives the empty array `[]`.
- **Constraints:** Every word is at most `width` characters long, so a word always fits on a line by itself.
- **Example:**

  ```text
  Input:  wrapText('the quick brown fox jumps', 10)
  Output: ['the quick', 'brown fox', 'jumps']
  Input:  wrapText('a b c d', 3)
  Output: ['a b', 'c d']
  Input:  wrapText('hello', 5)
  Output: ['hello']
  Input:  wrapText('', 5)
  Output: []
  ```

- **Explanation:** `'the quick'` has 9 characters. Adding `' brown'` would make 15, which is more than 10, so the first line ends and `'brown'` starts the second. `'brown fox'` has 9 characters and adding `' jumps'` would make 15, so `'jumps'` starts the third line.
- **Hints:**
  - **Hint 1:** What do you need to remember while reading the words one by one?
  - **Hint 2:** If the current line is empty, the word simply starts it. Otherwise the line would become `current.length + 1 + word.length` characters long (the `1` is the space).
  - **Hint 3:** If that length is at most `width`, append `' ' + word`. If not, push the current line into the result and start a new line with the word. After the loop, push the last line.
- **Starter code:**

  ```js
  function wrapText(text, width) {
    // TODO: fill each line with as many words as fit; start a new line when the next word does not fit
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Count and Say

- **Difficulty:** Medium
- **Concepts:** run-length reading, building one text from the previous one
- **Problem description:** The **count-and-say** sequence starts with `'1'`. Each next term describes the previous term by reading its runs aloud: how many times a digit repeats, then the digit. `'1'` is "one 1", written `'11'`. `'11'` is "two 1s", written `'21'`. `'21'` is "one 2, then one 1", written `'1211'`. Write `countAndSay(n)` that returns the n-th term (the first term is `n = 1`). Each term is built from the previous one with the same run-counting loop you met in run-length encoding, except that the **count comes first**.
- **Input:** `n`, an integer.
- **Output:** A string of digits.
- **Constraints:** `1 <= n <= 20`.
- **Example:**

  ```text
  Input:  countAndSay(1)
  Output: '1'
  Input:  countAndSay(4)
  Output: '1211'
  Input:  countAndSay(5)
  Output: '111221'
  ```

- **Explanation:** Term 4 is `'1211'`, which reads "one 1, one 2, two 1s", so term 5 is `'11' + '12' + '21'` = `'111221'`. Every term after the first is a description of the one before it.
- **Hints:**
  - **Hint 1:** First write a helper that turns one term into the next one. Try it by hand on `'1211'`.
  - **Hint 2:** Walk through the term remembering the current digit and the length of its run. When the digit changes, write the run length and then the digit.
  - **Hint 3:** Start with `term = '1'` and apply the helper `n - 1` times. Remember to write the last run after the loop inside the helper.
- **Starter code:**

  ```js
  function countAndSay(n) {
    // TODO: start from '1' and describe the previous term n - 1 times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Remove Adjacent Duplicates Repeatedly

- **Difficulty:** Medium
- **Concepts:** repeated removal, a result array used as a stack, compare two versions
- **Problem description:** Write `removeAdjacentPairs(text)` that repeatedly deletes any two **equal neighbouring characters** until no such pair is left, and returns what remains. In `'abbaca'` the pair `bb` is removed, leaving `'aaca'`; now `aa` is a pair, leaving `'ca'`. Removing a pair can create a new pair, so one pass is not enough for a naive approach. First write the straightforward version (scan, remove the first pair found, start again). Then find the faster idea: build the answer in an array of kept letters, and when the next character equals the last kept one, take the last one away instead of adding.
- **Input:** `text`, a string of letters.
- **Output:** The reduced string, possibly empty.
- **Constraints:** `0 <= text.length <= 10000`.
- **Example:**

  ```text
  Input:  removeAdjacentPairs('abbaca')
  Output: 'ca'
  Input:  removeAdjacentPairs('azxxzy')
  Output: 'ay'
  Input:  removeAdjacentPairs('aaa')
  Output: 'a'
  Input:  removeAdjacentPairs('aaaa')
  Output: ''
  ```

- **Explanation:** `'azxxzy'`: remove `xx` to get `'azzy'`, remove `zz` to get `'ay'`. For `'aaa'` one pair of `a` is removed and a single `a` is left, because the pairs are always two characters.
- **Hints:**
  - **Hint 1:** After removing a pair, which two characters become neighbours? Could they form a new pair?
  - **Hint 2:** For the fast version, keep an array `kept` that holds the characters that survive so far. Only its **last** element can ever pair with the next character.
  - **Hint 3:** For each character: if `kept` is not empty and its last element equals the character, `pop()` it; otherwise `push` the character. Finally `join('')` the array.
- **Starter code:**

  ```js
  function removeAdjacentPairs(text) {
    // TODO: remove equal neighbouring pairs again and again until none are left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Crack the Caesar Cipher

- **Difficulty:** Medium
- **Concepts:** trying every shift, scoring a guess, decrypting by shifting back, ties
- **Problem description:** A Caesar cipher has only 26 possible shifts, so a secret message can be **cracked** by brute force: try every shift, decrypt, and see which result looks like real language. Write `crackCaesar(cipherText, knownWords)` that returns the shift (0 to 25) that was used to encrypt, found like this. For each shift from 0 to 25, decrypt by shifting every letter **back** by that amount (with wrap-around), split the result into words, and count how many of those words appear in `knownWords`. Return the shift with the highest count. If several shifts tie, return the smallest one. If no shift finds any known word, return 0.
- **Input:** `cipherText`, a string of small letters and single spaces; `knownWords`, an array of small-letter words.
- **Output:** An integer from 0 to 25.
- **Constraints:** `0 <= cipherText.length <= 500`, `0 <= knownWords.length <= 100`.
- **Example:**

  ```text
  Input:  crackCaesar('phhw ph dw wkh sdun', ['the', 'at', 'me', 'park', 'meet'])
  Output: 3
  Input:  crackCaesar('khoor zruog', ['hello', 'world'])
  Output: 3
  Input:  crackCaesar('xyz', ['foo'])
  Output: 0
  ```

- **Explanation:** Shifting `'phhw ph dw wkh sdun'` back by 3 gives `'meet me at the park'`, in which all five words are known, while no other shift produces a single known word. In the last example no shift produces `'foo'`, so every score is 0 and the answer is 0.
- **Hints:**
  - **Hint 1:** Write the decrypting helper first. Shifting back by `s` is `code - 97 - s`, and adding 26 before the `%` avoids a negative number.
  - **Hint 2:** Loop `shift` from 0 to 25. For each, decrypt, `split(' ')`, and count words with `knownWords.includes(word)`.
  - **Hint 3:** Keep `bestShift` and `bestScore` (both starting at 0). Replace them only when a score is **strictly greater** than `bestScore`, which gives the smallest shift on ties.
- **Starter code:**

  ```js
  function crackCaesar(cipherText, knownWords) {
    // TODO: try all 26 shifts, score each decryption by known words, return the best shift
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Make a Safe Username

- **Difficulty:** Medium
- **Concepts:** normalising with several rules in one pass, a pending-separator flag, trimming the result
- **Problem description:** A website turns a person's full name into a **username**. Write `makeUsername(fullName)` using these rules, applied while walking through the characters once. (1) Capital letters become small letters, and small letters and digits are kept. (2) A **separator** is a space, hyphen, underscore or dot; any run of one or more separators between kept characters becomes a single underscore. (3) Every other character (punctuation, accented letters, emoji) is dropped and has no effect at all. (4) The result never starts or ends with an underscore. (5) The result is cut to at most 12 characters, and if the cut leaves a final underscore, that underscore is removed too.
- **Input:** `fullName`, any string.
- **Output:** A string of at most 12 characters made of `a` to `z`, `0` to `9` and underscores.
- **Constraints:** `0 <= fullName.length <= 200`. A name with no usable characters gives `''`.
- **Example:**

  ```text
  Input:  makeUsername('  Maya  Rao-Patel! ')
  Output: 'maya_rao_pat'
  Input:  makeUsername('José García')
  Output: 'jos_garca'
  Input:  makeUsername('---')
  Output: ''
  Input:  makeUsername('A.B-9!')
  Output: 'a_b_9'
  ```

- **Explanation:** For the first name the full cleaned result is `'maya_rao_patel'` (14 characters), cut to the first 12. In `'José García'` the accented letters are dropped as if they were not there, so the name reads `jos` and `garca`.
- **Hints:**
  - **Hint 1:** Use a flag `separatorPending`. A separator only raises the flag; it never writes anything by itself.
  - **Hint 2:** When you meet a kept character, write an underscore first **only if** the flag is up and the result is not empty yet. Then lower the flag and write the character.
  - **Hint 3:** After the loop cut with `slice(0, 12)`, and if the result now ends with `'_'`, remove that last character.
- **Starter code:**

  ```js
  function makeUsername(fullName) {
    // TODO: walk once through the characters applying the five rules
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can convert between a character and its code, and name the ranges for digits, capitals and small letters.
- [ ] I can test a character with a code range joined by `&&`, and I never write a chained comparison.
- [ ] I can change case and compute alphabet positions and digit values with code arithmetic.
- [ ] I can go from a string to an array of characters or words and back with `split` and `join`.
- [ ] I can build a result with an accumulator, and explain why strings must be rebuilt rather than changed.
- [ ] I can normalise text: trim, collapse repeated spaces and drop empty pieces.
- [ ] I can wrap a shifted letter with `% 26`, including negative shifts.
- [ ] I can write a loop that remembers the previous character, and I remember to finish the last run.
- [ ] I can compare two strings by code and explain why `'Zebra' < 'apple'`.
- [ ] I can dry-run a character loop on paper with a table and match it to the code.

## Solutions and Explanations

### Solution 01: Code of a Character

```js
const assert = require('node:assert/strict');

function codeOfFirstCharacter(text) {
  return text.charCodeAt(0);
}

assert.equal(codeOfFirstCharacter('A'), 65);
assert.equal(codeOfFirstCharacter('apple'), 97);
assert.equal(codeOfFirstCharacter('7'), 55);
assert.equal(codeOfFirstCharacter(' '), 32);
assert.equal(codeOfFirstCharacter('zebra'), 122); // additional test
console.log('Solution 01: all tests passed');
```

**Approach:** `charCodeAt(0)` reads the character at position 0 and returns its code. Only the first character matters, so there is nothing else to do: no loop and no accumulator.

**Dry run (call `codeOfFirstCharacter('apple')`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `text` | `'apple'` |
| 2 | position 0 of `text` | `'a'` |
| 3 | `text.charCodeAt(0)` | `97` |
| 4 | `return` | `97` |

**Time complexity:** O(1). One lookup, whatever the length of the text.

**Space complexity:** O(1) auxiliary. No extra variables are created.

**Edge cases:** A space is a real character with code 32. An empty string would give `NaN` (position 0 does not exist), which the constraints rule out.

**Additional test:** `codeOfFirstCharacter('zebra')` returns `122`, the code of `'z'` (also asserted in the code above).

### Solution 02: Character From a Code

```js
const assert = require('node:assert/strict');

function characterFromCode(code) {
  return String.fromCharCode(code);
}

assert.equal(characterFromCode(65), 'A');
assert.equal(characterFromCode(97), 'a');
assert.equal(characterFromCode(33), '!');
assert.equal(characterFromCode(32), ' ');
assert.equal(characterFromCode(32).length, 1); // a space is a character, not an empty string
assert.equal(characterFromCode(57), '9'); // additional test
console.log('Solution 02: all tests passed');
```

**Approach:** `String.fromCharCode` is the exact reverse of `charCodeAt`: you give it a number and get back the character stored under that number. It is called on `String` itself because there is no text yet to call it on.

**Dry run (call `characterFromCode(33)`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `code` | `33` |
| 2 | `String.fromCharCode(33)` | `'!'` |
| 3 | `return` | `'!'` |

**Time complexity:** O(1). One conversion.

**Space complexity:** O(1) auxiliary. The result is a single character.

**Edge cases:** Code 32 gives a space, which looks like nothing when printed but has length 1. Code 126 is `'~'`, the last printable ASCII character.

**Additional test:** `characterFromCode(57)` returns `'9'`, the digit character, not the number 9 (also asserted in the code above).

### Solution 03: Next Letter

```js
const assert = require('node:assert/strict');

function nextLetter(letter) {
  const code = letter.charCodeAt(0);
  return String.fromCharCode(code + 1);
}

assert.equal(nextLetter('a'), 'b');
assert.equal(nextLetter('M'), 'N');
assert.equal(nextLetter('y'), 'z');
assert.equal(nextLetter('Y'), 'Z');
assert.equal(nextLetter('c'), 'd'); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** Characters cannot be added to, but their codes can. Letters are stored with consecutive codes in alphabetical order, so the next letter's code is the current code plus one. Convert to a code, add one, and convert back. Capitals and small letters have separate runs of codes, so the case is preserved without any extra work.

**Dry run (call `nextLetter('M')`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `letter` | `'M'` |
| 2 | `code = letter.charCodeAt(0)` | `77` |
| 3 | `code + 1` | `78` |
| 4 | `String.fromCharCode(78)` | `'N'` |

**Time complexity:** O(1). Two conversions and one addition.

**Space complexity:** O(1) auxiliary. One number variable.

**Edge cases:** `'y'` gives `'z'` and `'Y'` gives `'Z'`, the last allowed inputs. `'z'` is excluded: its code plus one is 123, the character `'{'`, which is why Problem 24 exists.

**Additional test:** `nextLetter('c')` returns `'d'` (also asserted in the code above).

### Solution 04: Is It a Lowercase Letter

```js
const assert = require('node:assert/strict');

function isLowercaseLetter(character) {
  const code = character.charCodeAt(0);
  return code >= 97 && code <= 122;
}

assert.equal(isLowercaseLetter('g'), true);
assert.equal(isLowercaseLetter('G'), false);
assert.equal(isLowercaseLetter('{'), false);
assert.equal(isLowercaseLetter('a'), true); // lowest boundary
assert.equal(isLowercaseLetter('z'), true); // highest boundary
assert.equal(isLowercaseLetter('`'), false); // code 96, just below 'a'
assert.equal(isLowercaseLetter('5'), false); // additional test
console.log('Solution 04: all tests passed');
```

**Approach:** The small letters sit in one unbroken run of codes, 97 for `'a'` up to 122 for `'z'`. A character is a small letter exactly when its code is at the start of the run or later **and** at the end of the run or earlier. The two conditions are joined with `&&`, which is `true` only when both sides are `true`.

**Dry run (three calls):**

| Call | Code | `code >= 97` | `code <= 122` | Result |
|---|---|---|---|---|
| `isLowercaseLetter('g')` | 103 | true | true | `true` |
| `isLowercaseLetter('{')` | 123 | true | false | `false` |
| `isLowercaseLetter('G')` | 71 | false | (not needed) | `false` |

**Time complexity:** O(1). One code lookup and two comparisons.

**Space complexity:** O(1) auxiliary. One number variable.

**Edge cases:** Test both ends of the range and the characters just outside it (`` ` `` below `'a'`, `'{'` above `'z'`). An off-by-one mistake such as `> 97` would wrongly reject `'a'`.

**Additional test:** `isLowercaseLetter('5')` is `false` because the digit `'5'` has code 53 (also asserted in the code above).

### Solution 05: Digit Character to Number

```js
const assert = require('node:assert/strict');

function digitCharacterToNumber(character) {
  return character.charCodeAt(0) - '0'.charCodeAt(0);
}

assert.equal(digitCharacterToNumber('7'), 7);
assert.equal(digitCharacterToNumber('0'), 0);
assert.equal(digitCharacterToNumber('9'), 9);
assert.equal(digitCharacterToNumber('7') + 1, 8); // a real number, not the text '71'
assert.equal(digitCharacterToNumber('3'), 3); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** The digit characters `'0'` to `'9'` have the consecutive codes 48 to 57. The distance of a digit's code from the code of `'0'` is the digit's value. Writing `'0'.charCodeAt(0)` instead of the bare number 48 makes the idea visible to the next reader.

**Dry run (call `digitCharacterToNumber('7')`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `character.charCodeAt(0)` | `55` |
| 2 | `'0'.charCodeAt(0)` | `48` |
| 3 | `55 - 48` | `7` |

**Time complexity:** O(1). Two code lookups and one subtraction.

**Space complexity:** O(1) auxiliary. No variables.

**Edge cases:** `'0'` gives 0 and `'9'` gives 9, the two ends. A non-digit such as `'a'` would give a wrong number (97 - 48 = 49) without any error, which is why the constraint promises a digit.

**Additional test:** `digitCharacterToNumber('3')` returns `3` (also asserted in the code above).

### Solution 06: Spell It Out

```js
const assert = require('node:assert/strict');

function spellOut(word) {
  const letters = word.split('');
  return letters.join('-');
}

assert.equal(spellOut('cat'), 'c-a-t');
assert.equal(spellOut('a'), 'a');
assert.equal(spellOut(''), '');
assert.equal(spellOut('hello'), 'h-e-l-l-o'); // additional test
console.log('Solution 06: all tests passed');
```

**Approach:** `split('')` cuts between every character and returns them as an array. `join('-')` glues the array back together with a hyphen between neighbouring items. The glue goes between items only, so there is no hyphen at either end and no special case for the first or last letter.

**Dry run (call `spellOut('cat')`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `word` | `'cat'` |
| 2 | `letters = word.split('')` | `['c', 'a', 't']` |
| 3 | `letters.join('-')` | `'c-a-t'` |

**Time complexity:** O(n), where n is the length of the word: one array item per character, then one pass to join.

**Space complexity:** O(n) auxiliary for the array of characters (the result is also O(n)).

**Edge cases:** A one-letter word has nothing to put between, so there is no hyphen. `''.split('')` is the empty array `[]`, and joining an empty array gives `''`.

**Additional test:** `spellOut('hello')` returns `'h-e-l-l-o'` (also asserted in the code above).

### Solution 07: Reverse With Split and Join

```js
const assert = require('node:assert/strict');

function reverseText(text) {
  const characters = text.split('');
  characters.reverse();
  return characters.join('');
}

assert.equal(reverseText('stressed'), 'desserts');
assert.equal(reverseText('a'), 'a');
assert.equal(reverseText(''), '');
assert.equal(reverseText('racecar'), 'racecar'); // a palindrome reverses to itself
assert.equal(reverseText('Hello World'), 'dlroW olleH'); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** Strings are immutable and have no `reverse`, but arrays do. So we build an array of characters, reverse that array in place, and join it back. Changing the array in place is safe because it is a private copy that nobody else sees. The original `text` is never touched.

**Dry run (call `reverseText('abc')`):**

| Step | Code | `characters` | Result so far |
|---|---|---|---|
| 1 | `text.split('')` | `['a', 'b', 'c']` | |
| 2 | `characters.reverse()` | `['c', 'b', 'a']` | |
| 3 | `characters.join('')` | `['c', 'b', 'a']` | `'cba'` |

**Time complexity:** O(n) for n characters: one pass each for split, reverse and join.

**Space complexity:** O(n) auxiliary for the array of characters.

**Edge cases:** `''` splits into `[]`, whose reverse is `[]`, which joins to `''`. A palindrome such as `'racecar'` equals its own reverse. This method splits emoji into broken halves (see the lesson, Mistake 7), so it is meant for plain text.

**Additional test:** `reverseText('Hello World')` returns `'dlroW olleH'`: the space moves too, and capitals keep their case (also asserted in the code above).

### Solution 08: Reverse With a Backward Loop

```js
const assert = require('node:assert/strict');

function reverseByLoop(text) {
  let result = '';
  for (let index = text.length - 1; index >= 0; index -= 1) {
    result += text[index];
  }
  return result;
}

assert.equal(reverseByLoop('abc'), 'cba');
assert.equal(reverseByLoop('level up'), 'pu level');
assert.equal(reverseByLoop(''), '');
assert.equal(reverseByLoop('x'), 'x');
assert.equal(reverseByLoop('stressed'), 'desserts'); // additional test
console.log('Solution 08: all tests passed');
```

**Approach:** The last character should come first in the result. So the loop starts at the last position (`length - 1`), moves one step left each turn, and appends the character it stands on. After position 0 has been added, every character has been visited once, in reverse order.

**Dry run (call `reverseByLoop('abc')`):**

| Step | index | `text[index]` | result after the step |
|---|---|---|---|
| start | 2 | | `''` |
| 1 | 2 | `'c'` | `'c'` |
| 2 | 1 | `'b'` | `'cb'` |
| 3 | 0 | `'a'` | `'cba'` |
| 4 | -1 | loop stops | `'cba'` |

**Time complexity:** O(n) loop turns for n characters, with each append counted as O(1) (see rule 7 above).

**Space complexity:** O(n) for the result string; O(1) auxiliary beyond it.

**Edge cases:** For `''` the start value is `-1`, so `index >= 0` is false at once and the result stays `''`. A single character is added once.

**Additional test:** `reverseByLoop('stressed')` returns `'desserts'`, matching Problem 07 (also asserted in the code above).

### Solution 09: Second Word

```js
const assert = require('node:assert/strict');

function secondWord(sentence) {
  const words = sentence.split(' ');
  if (words.length < 2) {
    return '';
  }
  return words[1];
}

assert.equal(secondWord('the quick brown fox'), 'quick');
assert.equal(secondWord('hello'), '');
assert.equal(secondWord('go home'), 'home');
assert.equal(secondWord('a b c d e'), 'b'); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** Split on single spaces to get the array of words. The second word lives at position 1, but only when the array has at least two items. Without the length check, a one-word sentence would return `undefined`, which is a different type of answer from the text the caller expects.

**Dry run (call `secondWord('go home')`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `sentence.split(' ')` | `['go', 'home']` |
| 2 | `words.length < 2` | `false` (the length is 2) |
| 3 | `words[1]` | `'home'` |

**Time complexity:** O(n) for n characters, because `split` reads the whole sentence even though only one word is needed.

**Space complexity:** O(n) auxiliary for the array of words.

**Edge cases:** A one-word sentence gives a one-item array, so the check returns `''`. The constraints promise single spaces, so no empty pieces appear (Problem 21 handles messy spaces).

**Additional test:** `secondWord('a b c d e')` returns `'b'` (also asserted in the code above).

### Solution 10: Make a Slug

```js
const assert = require('node:assert/strict');

function makeSlug(title) {
  const words = title.split(' ');
  const lowerWords = words.map((word) => word.toLowerCase());
  return lowerWords.join('-');
}

assert.equal(makeSlug('Hello Big World'), 'hello-big-world');
assert.equal(makeSlug('Top 10 Tips'), 'top-10-tips');
assert.equal(makeSlug('Hello'), 'hello');
assert.equal(makeSlug('JS Is FUN'), 'js-is-fun'); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** Three small steps, each producing a new value: split the title into words, make a new array where every word is lower-case (`map` applies the arrow function to each item), and join the words with hyphens. Reading the code top to bottom matches the order of the steps.

**Dry run (call `makeSlug('Top 10 Tips')`):**

| Step | Code | Value |
|---|---|---|
| 1 | `title.split(' ')` | `['Top', '10', 'Tips']` |
| 2 | `words.map((word) => word.toLowerCase())` | `['top', '10', 'tips']` |
| 3 | `lowerWords.join('-')` | `'top-10-tips'` |

**Time complexity:** O(n) for n characters: split, map and join each touch every character once.

**Space complexity:** O(n) auxiliary for the two arrays of words.

**Edge cases:** A single word gives no hyphen. Digits pass through `toLowerCase` unchanged. Repeated spaces would create empty words and double hyphens, which the constraints rule out.

**Additional test:** `makeSlug('JS Is FUN')` returns `'js-is-fun'` (also asserted in the code above).

### Solution 11: Upper-Case a Letter by Code

```js
const assert = require('node:assert/strict');

function toUpperLetter(character) {
  const code = character.charCodeAt(0);
  if (code >= 97 && code <= 122) {
    return String.fromCharCode(code - 32);
  }
  return character;
}

assert.equal(toUpperLetter('g'), 'G');
assert.equal(toUpperLetter('G'), 'G');
assert.equal(toUpperLetter('7'), '7');
assert.equal(toUpperLetter('a'), 'A');
assert.equal(toUpperLetter('z'), 'Z');
assert.equal(toUpperLetter('{'), '{'); // code 123, just past 'z'
assert.equal(toUpperLetter('`'), '`'); // code 96, just before 'a'
assert.equal(toUpperLetter('q'), 'Q'); // additional test
console.log('Solution 11: all tests passed');
```

**Approach:** First ask whether the character is a small letter (code 97 to 122). Only then does the "minus 32" rule apply, because only small letters have a capital 32 codes below them. Everything else is returned untouched. Without the range test, a digit like `'7'` (code 55) would become code 23, a control character that is not a letter at all.

**Dry run (two calls):**

| Call | `code` | In 97 to 122? | Calculation | Result |
|---|---|---|---|---|
| `toUpperLetter('g')` | 103 | yes | 103 - 32 = 71, `String.fromCharCode(71)` | `'G'` |
| `toUpperLetter('7')` | 55 | no | return the input | `'7'` |

**Time complexity:** O(1). A few comparisons and one subtraction.

**Space complexity:** O(1) auxiliary. One number variable.

**Edge cases:** The boundary letters `'a'` and `'z'` convert, and the characters just outside the range (`` ` `` and `'{'`) do not. Capitals are already capitals, so they fall through to `return character`.

**Additional test:** `toUpperLetter('q')` returns `'Q'` (also asserted in the code above).

### Solution 12: Fix the Letter Test

```js
const assert = require('node:assert/strict');

function isLetter(character) {
  const isSmall = character >= 'a' && character <= 'z';
  const isCapital = character >= 'A' && character <= 'Z';
  return isSmall || isCapital;
}

assert.equal(isLetter('k'), true);
assert.equal(isLetter('Q'), true);
assert.equal(isLetter('5'), false);
assert.equal(isLetter('_'), false); // code 95, between the capitals and the small letters
assert.equal(isLetter('a'), true);
assert.equal(isLetter('Z'), true);
assert.equal(isLetter('['), false); // code 91, just after 'Z'
assert.equal(isLetter('@'), false); // additional test: code 64, just before 'A'
console.log('Solution 12: all tests passed');
```

**Approach:** The original `('a' <= character <= 'z')` is evaluated left to right. The first comparison produces a boolean, and then JavaScript compares that boolean with `'z'`. The boolean becomes 1 (or 0) and `'z'` becomes `NaN`, and any comparison with `NaN` is `false`. The fix is to write each range as two comparisons joined with `&&`. Comparing single characters directly works because JavaScript compares them by code.

**Dry run (call `isLetter('k')`, old and new version):**

| Version | Step | Value |
|---|---|---|
| old | `'a' <= 'k'` | `true` |
| old | `true <= 'z'` (1 against `NaN`) | `false` |
| new | `character >= 'a'` | `true` |
| new | `character <= 'z'` | `true` |
| new | `isSmall` (`true && true`) | `true` |
| new | `isSmall \|\| isCapital` | `true` |

**Time complexity:** O(1). Four comparisons.

**Space complexity:** O(1) auxiliary. Two boolean variables.

**Edge cases:** The characters `'['` (91), `'_'` (95) and `` '`' `` (96) lie between the capital and small ranges and must give `false`. Merging the two ranges into one (`'A'` to `'z'`) would wrongly accept them.

**Additional test:** `isLetter('@')` is `false` because its code, 64, is just before `'A'` (also asserted in the code above).

### Solution 13: Remove the Vowels

```js
const assert = require('node:assert/strict');

function removeVowels(text) {
  const vowels = 'aeiouAEIOU';
  let result = '';
  for (const character of text) {
    if (!vowels.includes(character)) {
      result += character;
    }
  }
  return result;
}

assert.equal(removeVowels('Education'), 'dctn');
assert.equal(removeVowels('Hello World'), 'Hll Wrld');
assert.equal(removeVowels('AEIOU'), '');
assert.equal(removeVowels(''), '');
assert.equal(removeVowels('rhythm'), 'rhythm'); // no vowels: nothing is removed
assert.equal(removeVowels('Programming is fun'), 'Prgrmmng s fn'); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** Deleting is done by **not adding**. The loop visits each character once. A character that appears in the vowel list is skipped, and every other one is appended to `result`. The order of the survivors is kept automatically, because they are appended in the order they are visited.

**Dry run (call `removeVowels('Hello')`):**

| Step | `character` | Vowel? | `result` after the step |
|---|---|---|---|
| 1 | `'H'` | no | `'H'` |
| 2 | `'e'` | yes, skipped | `'H'` |
| 3 | `'l'` | no | `'Hl'` |
| 4 | `'l'` | no | `'Hll'` |
| 5 | `'o'` | yes, skipped | `'Hll'` |

**Time complexity:** O(n) for n characters, since each `includes` searches a fixed list of 10 letters (a constant amount of work).

**Space complexity:** O(n) for the result; O(1) auxiliary beyond it.

**Edge cases:** An empty text and a text without vowels (`'rhythm'`, where `y` is not a vowel) come back unchanged. A text made only of vowels gives `''`.

**Additional test:** `removeVowels('Programming is fun')` returns `'Prgrmmng s fn'` (also asserted in the code above).

### Solution 14: Alphabet Position

```js
const assert = require('node:assert/strict');

function alphabetPosition(character) {
  const code = character.toLowerCase().charCodeAt(0);
  if (code >= 97 && code <= 122) {
    return code - 96;
  }
  return 0;
}

assert.equal(alphabetPosition('c'), 3);
assert.equal(alphabetPosition('Z'), 26);
assert.equal(alphabetPosition('3'), 0);
assert.equal(alphabetPosition('a'), 1);
assert.equal(alphabetPosition('A'), 1);
assert.equal(alphabetPosition('z'), 26);
assert.equal(alphabetPosition('@'), 0);
assert.equal(alphabetPosition('m'), 13); // additional test
console.log('Solution 14: all tests passed');
```

**Approach:** Lower-casing first lets one code range (97 to 122) cover both capitals and small letters. Inside the range, the code minus 96 is the position: `'a'` is 97, so 97 - 96 = 1, and `'z'` is 122, so 122 - 96 = 26. (This is the same as "index from 0" plus 1.) Characters outside the range return 0.

**Dry run (three calls):**

| Call | After `toLowerCase()` | `code` | In range? | Result |
|---|---|---|---|---|
| `alphabetPosition('c')` | `'c'` | 99 | yes | 99 - 96 = `3` |
| `alphabetPosition('Z')` | `'z'` | 122 | yes | 122 - 96 = `26` |
| `alphabetPosition('3')` | `'3'` | 51 | no | `0` |

**Time complexity:** O(1). A fixed number of operations.

**Space complexity:** O(1) auxiliary. One number variable.

**Edge cases:** Both ends (`'a'` and `'z'`) and the characters just outside the range (`'@'` is 64, which is below `'A'` and stays below 97 after lower-casing). Capital and small versions of a letter give the same answer.

**Additional test:** `alphabetPosition('m')` returns `13` (also asserted in the code above).

### Solution 15: Initials

```js
const assert = require('node:assert/strict');

function initialsOf(fullName) {
  let initials = '';
  for (const word of fullName.split(' ')) {
    initials += word[0].toUpperCase();
  }
  return initials;
}

assert.equal(initialsOf('maya rao patel'), 'MRP');
assert.equal(initialsOf('ada'), 'A');
assert.equal(initialsOf('Jean-Luc Picard'), 'JP');
assert.equal(initialsOf('x y z'), 'XYZ');
assert.equal(initialsOf('Grace Brewster Murray Hopper'), 'GBMH'); // additional test
console.log('Solution 15: all tests passed');
```

**Approach:** Splitting on spaces gives the words. For every word, `word[0]` is its first character, `toUpperCase()` makes it a capital, and the accumulator collects the capitals in order. The hyphen in `'Jean-Luc'` is not a space, so that name stays one word.

**Dry run (call `initialsOf('maya rao patel')`):**

| Step | `word` | `word[0].toUpperCase()` | `initials` after the step |
|---|---|---|---|
| start | | | `''` |
| 1 | `'maya'` | `'M'` | `'M'` |
| 2 | `'rao'` | `'R'` | `'MR'` |
| 3 | `'patel'` | `'P'` | `'MRP'` |

**Time complexity:** O(n) for n characters in the name (the split reads them all; the loop runs once per word).

**Space complexity:** O(w) auxiliary for the array of w words, plus the short result.

**Edge cases:** A one-word name gives one letter. A one-letter word contributes that letter. An empty word would make `word[0]` `undefined` and crash, which the constraints rule out (Problem 21 deals with messy spaces).

**Additional test:** `initialsOf('Grace Brewster Murray Hopper')` returns `'GBMH'` (also asserted in the code above).

### Solution 16: Swap the Case

```js
const assert = require('node:assert/strict');

function swapCase(text) {
  let result = '';
  for (const character of text) {
    const code = character.charCodeAt(0);
    if (code >= 65 && code <= 90) {
      result += String.fromCharCode(code + 32);
    } else if (code >= 97 && code <= 122) {
      result += String.fromCharCode(code - 32);
    } else {
      result += character;
    }
  }
  return result;
}

assert.equal(swapCase('Hello, World 42'), 'hELLO, wORLD 42');
assert.equal(swapCase('aBc'), 'AbC');
assert.equal(swapCase(''), '');
assert.equal(swapCase('123 !?'), '123 !?'); // nothing to swap
assert.equal(swapCase(swapCase('MiXeD')), 'MiXeD'); // additional test: swapping twice restores the text
console.log('Solution 16: all tests passed');
```

**Approach:** Each character falls into exactly one of three groups, so an `if / else if / else` chain handles it: capitals gain 32, small letters lose 32, and everything else is copied. The two ranges do not overlap, so the order of the first two tests does not matter.

**Dry run (call `swapCase('aB7')`):**

| Step | `character` | `code` | Branch | `result` after the step |
|---|---|---|---|---|
| 1 | `'a'` | 97 | small: 97 - 32 = 65 | `'A'` |
| 2 | `'B'` | 66 | capital: 66 + 32 = 98 | `'Ab'` |
| 3 | `'7'` | 55 | neither: copied | `'Ab7'` |

**Time complexity:** O(n) for n characters.

**Space complexity:** O(n) for the result; O(1) auxiliary beyond it.

**Edge cases:** Empty input gives `''`. Digits, spaces and punctuation pass through. Accented letters are outside both ranges, so they are copied unchanged, which is the documented behaviour for this problem.

**Additional test:** Swapping twice restores the original: `swapCase(swapCase('MiXeD'))` is `'MiXeD'` (also asserted in the code above).

### Solution 17: Codes of a Word

```js
const assert = require('node:assert/strict');

function codesOfWord(word) {
  const codes = [];
  for (let index = 0; index < word.length; index += 1) {
    codes.push(word.charCodeAt(index));
  }
  return codes;
}

assert.deepEqual(codesOfWord('Hi'), [72, 105]);
assert.deepEqual(codesOfWord('a1'), [97, 49]);
assert.deepEqual(codesOfWord(''), []);
assert.deepEqual(codesOfWord('Cab'), [67, 97, 98]); // the prediction from the problem
assert.deepEqual(codesOfWord(' '), [32]); // additional test
console.log('Solution 17: all tests passed');
```

**Approach:** Walk the positions of the word. At each position read the code with `charCodeAt(index)` and push it onto the end of the array. Because the loop visits positions in order, the codes arrive in order too.

**Dry run (call `codesOfWord('Cab')`):**

| Step | `index` | `word[index]` | `charCodeAt(index)` | `codes` after the step |
|---|---|---|---|---|
| start | | | | `[]` |
| 1 | 0 | `'C'` | 67 | `[67]` |
| 2 | 1 | `'a'` | 97 | `[67, 97]` |
| 3 | 2 | `'b'` | 98 | `[67, 97, 98]` |

**Time complexity:** O(n) for n characters, one `push` each.

**Space complexity:** O(n) for the result array; O(1) auxiliary beyond it.

**Edge cases:** The empty word never enters the loop and returns `[]`. A space is a character with code 32. Digit characters give their character code (49 for `'1'`), not their value.

**Additional test:** `codesOfWord(' ')` returns `[32]` (also asserted in the code above).

### Solution 18: Word From Codes

```js
const assert = require('node:assert/strict');

function wordFromCodes(codes) {
  let text = '';
  for (const code of codes) {
    text += String.fromCharCode(code);
  }
  return text;
}

assert.equal(wordFromCodes([72, 105]), 'Hi');
assert.equal(wordFromCodes([97, 49, 33]), 'a1!');
assert.equal(wordFromCodes([]), '');
assert.equal(wordFromCodes([32]), ' ');
assert.equal(wordFromCodes([67, 97, 98]), 'Cab'); // additional test
console.log('Solution 18: all tests passed');
```

**Approach:** The loop takes the codes one at a time, converts each with `String.fromCharCode`, and appends the character to the text. The array order becomes the text order. This is exactly the reverse of Problem 17, so `wordFromCodes(codesOfWord(x))` gives back `x`.

**Dry run (call `wordFromCodes([72, 105])`):**

| Step | `code` | `String.fromCharCode(code)` | `text` after the step |
|---|---|---|---|
| start | | | `''` |
| 1 | 72 | `'H'` | `'H'` |
| 2 | 105 | `'i'` | `'Hi'` |

**Time complexity:** O(n) for n codes.

**Space complexity:** O(n) for the result; O(1) auxiliary beyond it.

**Edge cases:** An empty array gives `''`. The code 32 gives a space (a text of length 1 that looks empty).

**Additional test:** `wordFromCodes([67, 97, 98])` returns `'Cab'` (also asserted in the code above).

### Solution 19: Palindrome Ignoring Spaces and Case

```js
const assert = require('node:assert/strict');

function isPhrasePalindrome(phrase) {
  const cleaned = phrase.toLowerCase().split(' ').join('');
  const reversed = cleaned.split('').reverse().join('');
  return cleaned === reversed;
}

assert.equal(isPhrasePalindrome('Never odd or even'), true);
assert.equal(isPhrasePalindrome('hello there'), false);
assert.equal(isPhrasePalindrome('Race car'), true);
assert.equal(isPhrasePalindrome(''), true);
assert.equal(isPhrasePalindrome('a'), true);
assert.equal(isPhrasePalindrome('Was it a car or a cat I saw'), true); // additional test
console.log('Solution 19: all tests passed');
```

**Approach:** Two phrases that differ only in capitals or spaces should count as the same text, so clean first. Lower-casing removes the capital-versus-small difference. Splitting on `' '` and joining with `''` throws away every space. Then a palindrome is exactly a text that equals its own reverse.

**Dry run (call `isPhrasePalindrome('Race car')`):**

| Step | Code | Value |
|---|---|---|
| 1 | `phrase.toLowerCase()` | `'race car'` |
| 2 | `.split(' ')` | `['race', 'car']` |
| 3 | `.join('')` gives `cleaned` | `'racecar'` |
| 4 | `reversed` (split, reverse, join) | `'racecar'` |
| 5 | `cleaned === reversed` | `true` |

**Time complexity:** O(n) for n characters: a handful of passes, each proportional to n.

**Space complexity:** O(n) auxiliary for the cleaned text and the reversed copy.

**Edge cases:** The empty phrase cleans to `''`, which equals its reverse, so the answer is `true`. A single letter is a palindrome. This version builds a reversed copy; the two-pointers topic later compares from both ends without a copy.

**Additional test:** `isPhrasePalindrome('Was it a car or a cat I saw')` is `true` (also asserted in the code above).

### Solution 20: Longest Word

```js
const assert = require('node:assert/strict');

function longestWord(sentence) {
  const words = sentence.split(' ');
  let longest = words[0];
  for (const word of words) {
    if (word.length > longest.length) {
      longest = word;
    }
  }
  return longest;
}

assert.equal(longestWord('the quick brown fox'), 'quick');
assert.equal(longestWord('a bb ccc'), 'ccc');
assert.equal(longestWord('cat dog'), 'cat');
assert.equal(longestWord('hi'), 'hi');
assert.equal(longestWord('I love programming'), 'programming'); // additional test
console.log('Solution 20: all tests passed');
```

**Approach:** This is the "best so far" pattern. `longest` starts as the first word, because the first word is the best candidate when nothing else has been seen. Each later word replaces it only if it is **strictly** longer. A word of equal length never replaces it, which is what makes the first of several equal words win.

**Dry run (call `longestWord('the quick brown fox')`):**

| Step | `word` | `word.length` | `longest.length` | `longest` after the step |
|---|---|---|---|---|
| start | | | 3 | `'the'` |
| 1 | `'the'` | 3 | 3 | `'the'` (not longer) |
| 2 | `'quick'` | 5 | 3 | `'quick'` |
| 3 | `'brown'` | 5 | 5 | `'quick'` (equal, not longer) |
| 4 | `'fox'` | 3 | 5 | `'quick'` |

**Time complexity:** O(n) for n characters: the split reads everything, and the loop runs once per word.

**Space complexity:** O(w) auxiliary for the array of w words.

**Edge cases:** One word returns that word. Ties return the first. Using `>=` instead of `>` would wrongly return the last of the equal words.

**Additional test:** `longestWord('I love programming')` returns `'programming'` (also asserted in the code above).

### Solution 21: Normalize the Spaces

```js
const assert = require('node:assert/strict');

function normalizeSpaces(text) {
  const pieces = text.split(' ');
  const words = pieces.filter((piece) => piece !== '');
  return words.join(' ');
}

assert.equal(normalizeSpaces('  too    many   spaces '), 'too many spaces');
assert.equal(normalizeSpaces('one'), 'one');
assert.equal(normalizeSpaces('     '), '');
assert.equal(normalizeSpaces(''), '');
assert.equal(normalizeSpaces(' a b '), 'a b'); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** `split(' ')` cuts at every single space, so extra spaces produce empty pieces: those at the ends, and `k - 1` of them between two words separated by `k` spaces. Filtering out the empty pieces leaves exactly the words, and joining with one space puts back the standard spacing. No separate `trim` is needed because the empty end pieces are removed too.

**Dry run (call `normalizeSpaces('  a  b ')`):**

| Step | Code | Value |
|---|---|---|
| 1 | `text.split(' ')` | `['', '', 'a', '', 'b', '']` |
| 2 | `filter((piece) => piece !== '')` | `['a', 'b']` |
| 3 | `words.join(' ')` | `'a b'` |

**Time complexity:** O(n) for n characters: split, filter and join each make one pass.

**Space complexity:** O(n) auxiliary for the arrays of pieces.

**Edge cases:** The empty text splits into `['']`, which filters to `[]` and joins to `''`. An all-space text also gives `''`. Tabs and line breaks are not spaces, so they would stay inside words (the constraints rule them out).

**Additional test:** `normalizeSpaces(' a b ')` returns `'a b'` (also asserted in the code above).

### Solution 22: Title Case

```js
const assert = require('node:assert/strict');

function toTitleCase(sentence) {
  const words = sentence.split(' ').filter((piece) => piece !== '');
  const titled = words.map((word) => word[0].toUpperCase() + word.slice(1).toLowerCase());
  return titled.join(' ');
}

assert.equal(toTitleCase('the  qUICK brown FOX '), 'The Quick Brown Fox');
assert.equal(toTitleCase('a'), 'A');
assert.equal(toTitleCase('   '), '');
assert.equal(toTitleCase(''), '');
assert.equal(toTitleCase('hELLO wORLD'), 'Hello World'); // additional test
console.log('Solution 22: all tests passed');
```

**Approach:** Reuse the normalising idea from Problem 21 to get clean words. Then transform each word with `map`: its first character in capitals, plus everything after the first character in small letters (`slice(1)` keeps the rest). Joining with single spaces gives the title.

**Dry run (call `toTitleCase('the  qUICK')`):**

| Step | Code | Value |
|---|---|---|
| 1 | `split(' ')` | `['the', '', 'qUICK']` |
| 2 | `filter(...)` | `['the', 'qUICK']` |
| 3 | `'the'`: `'T'` + `'he'` | `'The'` |
| 4 | `'qUICK'`: `'Q'` + `'uick'` | `'Quick'` |
| 5 | `join(' ')` | `'The Quick'` |

**Time complexity:** O(n) for n characters.

**Space complexity:** O(n) auxiliary for the arrays of words.

**Edge cases:** Because the empty pieces are filtered **before** `word[0]` is read, no word is empty and `word[0]` always exists. A one-letter word has `slice(1)` equal to `''`, so it becomes just a capital.

**Additional test:** `toTitleCase('hELLO wORLD')` returns `'Hello World'` (also asserted in the code above).

### Solution 23: Count Palindrome Words

```js
const assert = require('node:assert/strict');

function lettersOnlyLower(word) {
  let kept = '';
  for (const character of word.toLowerCase()) {
    const code = character.charCodeAt(0);
    if (code >= 97 && code <= 122) {
      kept += character;
    }
  }
  return kept;
}

function countPalindromeWords(sentence) {
  let count = 0;
  for (const word of sentence.split(' ')) {
    const cleaned = lettersOnlyLower(word);
    const reversed = cleaned.split('').reverse().join('');
    if (cleaned !== '' && cleaned === reversed) {
      count += 1;
    }
  }
  return count;
}

assert.equal(countPalindromeWords('Anna saw a kayak at noon'), 4);
assert.equal(countPalindromeWords('Wow -- level!'), 2);
assert.equal(countPalindromeWords(''), 0);
assert.equal(countPalindromeWords('Hello, world!'), 0);
assert.equal(countPalindromeWords('12321 abc'), 0); // digits are not letters: the first word has nothing left
assert.equal(countPalindromeWords('Madam Arora teaches malayalam'), 3); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** Two jobs, so two pieces of code. `lettersOnlyLower` cleans a word: lower-case it, then keep only characters with codes 97 to 122. The main loop cleans each piece, builds its reverse, and counts it when it is non-empty and equal to its reverse. The `cleaned !== ''` test matters because an empty string equals its reverse, which would wrongly count words such as `--`. Empty pieces from repeated spaces clean to `''` and are skipped by the same test.

**Dry run (call `countPalindromeWords('Wow -- level!')`):**

| `word` | `cleaned` | `reversed` | Counted? | `count` |
|---|---|---|---|---|
| `'Wow'` | `'wow'` | `'wow'` | yes | 1 |
| `'--'` | `''` | `''` | no (empty) | 1 |
| `'level!'` | `'level'` | `'level'` | yes | 2 |

**Time complexity:** O(n) for n characters in the sentence: each word is cleaned and reversed in time proportional to its length.

**Space complexity:** O(n) auxiliary in the worst case (the split array plus the cleaned and reversed copies of the longest word).

**Edge cases:** `''` splits into `['']`, which cleans to `''` and is skipped, so the count is 0. A word of only digits or punctuation is skipped. A single letter counts.

**Additional test:** `countPalindromeWords('Madam Arora teaches malayalam')` returns `3` (also asserted in the code above).

### Solution 24: Fix the Wrap-Around

```js
const assert = require('node:assert/strict');

function shiftLowercaseLetter(letter, shift) {
  const index = letter.charCodeAt(0) - 97;
  const movedIndex = (index + shift) % 26;
  return String.fromCharCode(97 + movedIndex);
}

assert.equal(shiftLowercaseLetter('a', 3), 'd');
assert.equal(shiftLowercaseLetter('y', 3), 'b');
assert.equal(shiftLowercaseLetter('z', 1), 'a');
assert.equal(shiftLowercaseLetter('m', 0), 'm');
assert.equal(shiftLowercaseLetter('z', 25), 'y');
assert.equal(shiftLowercaseLetter('q', 13), 'd'); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** The old version added the shift to the code, so it simply walked past `'z'` (code 122) into symbols. The fix works in **alphabet positions** instead: subtract 97 to number the letters 0 to 25, add the shift, use `% 26` so that 26 wraps to 0, and add 97 back. The remainder is exactly the "start again after 12" rule of a clock, but with 26 positions.

**Dry run (call `shiftLowercaseLetter('y', 3)`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `letter.charCodeAt(0)` | 121 |
| 2 | `index = 121 - 97` | 24 |
| 3 | `index + shift` | 27 |
| 4 | `movedIndex = 27 % 26` | 1 |
| 5 | `97 + movedIndex` | 98, which is `'b'` |

(The old code returned `String.fromCharCode(121 + 3)`, the character with code 124, which is `'|'`.)

**Time complexity:** O(1). A few arithmetic operations.

**Space complexity:** O(1) auxiliary. Two number variables.

**Edge cases:** `'z'` with shift 1 gives index 26, and `26 % 26` is 0, which is `'a'`. A shift of 0 returns the same letter. Shifts of 26 or more would also wrap correctly for positive numbers; negative shifts need the extra care of Problem 26.

**Additional test:** `shiftLowercaseLetter('q', 13)` returns `'d'`: `q` is index 16, `16 + 13 = 29`, and `29 % 26 = 3` (also asserted in the code above).

### Solution 25: Caesar Cipher

```js
const assert = require('node:assert/strict');

function caesarEncrypt(text, shift) {
  let result = '';
  for (const character of text) {
    const code = character.charCodeAt(0);
    let start = -1;
    if (code >= 97 && code <= 122) {
      start = 97;
    } else if (code >= 65 && code <= 90) {
      start = 65;
    }
    if (start === -1) {
      result += character;
    } else {
      const movedIndex = (code - start + shift) % 26;
      result += String.fromCharCode(start + movedIndex);
    }
  }
  return result;
}

assert.equal(caesarEncrypt('Hello, World!', 3), 'Khoor, Zruog!');
assert.equal(caesarEncrypt('xyz', 3), 'abc');
assert.equal(caesarEncrypt('Keep It', 0), 'Keep It');
assert.equal(caesarEncrypt('', 5), '');
assert.equal(caesarEncrypt('ABC xyz 123', 1), 'BCD yza 123'); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** Capitals and small letters are two separate alphabets with different starting codes (65 and 97). For each character, find which alphabet it belongs to (`start`), or `-1` when it is not a letter. A non-letter is copied. A letter is moved: its index is `code - start`, the new index is `(index + shift) % 26`, and the new code is `start + newIndex`. The case is preserved automatically because each letter stays inside its own alphabet.

**Dry run (call `caesarEncrypt('Hz!', 3)`):**

| `character` | `code` | `start` | `(code - start + shift) % 26` | Added to `result` |
|---|---|---|---|---|
| `'H'` | 72 | 65 | (7 + 3) % 26 = 10 | `'K'` (65 + 10 = 75) |
| `'z'` | 122 | 97 | (25 + 3) % 26 = 2 | `'c'` (97 + 2 = 99) |
| `'!'` | 33 | -1 | not a letter | `'!'` |

The result is `'Kc!'`.

**Time complexity:** O(n) for n characters.

**Space complexity:** O(n) for the result; O(1) auxiliary beyond it.

**Edge cases:** Empty text gives `''`. A shift of 0 changes nothing. Punctuation, digits and spaces are untouched. The function expects `0 <= shift <= 25`; Problem 26 removes that restriction.

**Additional test:** `caesarEncrypt('ABC xyz 123', 1)` returns `'BCD yza 123'` (also asserted in the code above).

### Solution 26: Shift by Any Amount

```js
const assert = require('node:assert/strict');

function shiftAnyAmount(text, shift) {
  const steps = ((shift % 26) + 26) % 26;
  let result = '';
  for (const character of text) {
    const code = character.charCodeAt(0);
    let start = -1;
    if (code >= 97 && code <= 122) {
      start = 97;
    } else if (code >= 65 && code <= 90) {
      start = 65;
    }
    if (start === -1) {
      result += character;
    } else {
      result += String.fromCharCode(start + ((code - start + steps) % 26));
    }
  }
  return result;
}

assert.equal(shiftAnyAmount('abc', -1), 'zab');
assert.equal(shiftAnyAmount('Khoor, Zruog!', -3), 'Hello, World!');
assert.equal(shiftAnyAmount('abc', 29), 'def');
assert.equal(shiftAnyAmount('abc', 26), 'abc');
assert.equal(shiftAnyAmount('abc', -27), 'zab');
assert.equal(shiftAnyAmount('Hello, World!', 3), 'Khoor, Zruog!'); // additional test: same as Problem 25
console.log('Solution 26: all tests passed');
```

**Approach:** Shifting by 26 brings every letter back to itself, so any shift is equivalent to a shift from 0 to 25. The line `((shift % 26) + 26) % 26` performs that conversion for every integer. The first `%` leaves a number between -25 and 25. Adding 26 moves it to between 1 and 51, so it is positive. The second `%` brings it into 0 to 25. After that the loop is Problem 25 unchanged.

**Dry run (call `shiftAnyAmount('a', -1)`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `shift % 26` | -1 (JavaScript keeps the negative sign) |
| 2 | `-1 + 26` | 25 |
| 3 | `25 % 26`, so `steps` | 25 |
| 4 | `code - start + steps` for `'a'` (97) | 0 + 25 = 25 |
| 5 | `25 % 26`, then `97 + 25` | 122, which is `'z'` |

Without the normalising line, step 4 would give `(0 + -1) % 26 = -1`, and code 96 is the character `` ` ``.

**Time complexity:** O(n) for n characters. The shift is normalised once, outside the loop.

**Space complexity:** O(n) for the result; O(1) auxiliary beyond it.

**Edge cases:** A shift of 0 or any multiple of 26 returns the text unchanged. Large negative shifts such as -27 work because the first `%` handles them. Non-letters are copied.

**Additional test:** `shiftAnyAmount('Hello, World!', 3)` returns `'Khoor, Zruog!'`, matching Problem 25 (also asserted in the code above).

### Solution 27: Longest Run

```js
const assert = require('node:assert/strict');

function longestRun(text) {
  let best = 0;
  let current = 0;
  for (let index = 0; index < text.length; index += 1) {
    if (index > 0 && text[index] === text[index - 1]) {
      current += 1;
    } else {
      current = 1;
    }
    if (current > best) {
      best = current;
    }
  }
  return best;
}

assert.equal(longestRun('aabbbcc'), 3);
assert.equal(longestRun('abc'), 1);
assert.equal(longestRun('aaaa'), 4);
assert.equal(longestRun(''), 0);
assert.equal(longestRun('abbbbaaa'), 4); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** `current` is the length of the run that ends at the position being examined. If the character equals the previous one, the run grows; otherwise a new run starts with length 1 (position 0 always starts a run). Updating `best` after **every** step, not only when a run ends, means the final run is already counted when the loop finishes, so there is no extra line after the loop (compare the run-length encoder in the lesson, which has to flush its last run).

**Dry run (call `longestRun('aabbb')`):**

| Step | `index` | `text[index]` | Same as previous? | `current` | `best` |
|---|---|---|---|---|---|
| 1 | 0 | `'a'` | no previous | 1 | 1 |
| 2 | 1 | `'a'` | yes | 2 | 2 |
| 3 | 2 | `'b'` | no | 1 | 2 |
| 4 | 3 | `'b'` | yes | 2 | 2 |
| 5 | 4 | `'b'` | yes | 3 | 3 |

**Time complexity:** O(n) for n characters, one pass.

**Space complexity:** O(1) auxiliary. Two counters.

**Edge cases:** The empty text never enters the loop and returns 0. A text with no repeated neighbours returns 1. The condition `index > 0 &&` stops the code from reading `text[-1]` at the first position.

**Additional test:** `longestRun('abbbbaaa')` returns `4` (also asserted in the code above).

### Solution 28: Compare Two Texts by Code

```js
const assert = require('node:assert/strict');

function compareTexts(first, second) {
  const shorterLength = Math.min(first.length, second.length);
  for (let index = 0; index < shorterLength; index += 1) {
    const firstCode = first.charCodeAt(index);
    const secondCode = second.charCodeAt(index);
    if (firstCode !== secondCode) {
      return firstCode < secondCode ? -1 : 1;
    }
  }
  if (first.length === second.length) {
    return 0;
  }
  return first.length < second.length ? -1 : 1;
}

assert.equal(compareTexts('apple', 'apricot'), -1);
assert.equal(compareTexts('Zebra', 'apple'), -1);
assert.equal(compareTexts('app', 'apple'), -1);
assert.equal(compareTexts('cat', 'cat'), 0);
assert.equal(compareTexts('b', 'a'), 1);
assert.equal(compareTexts('', ''), 0);
assert.equal(compareTexts('', 'a'), -1);
assert.equal(compareTexts('apple', 'app'), 1); // additional test
console.log('Solution 28: all tests passed');
```

**Approach:** Walk both texts position by position, but only up to the length of the shorter one. The first position where the codes differ settles the answer: the text with the smaller code comes first. If the loop ends without a difference, one text is the beginning of the other (or they are equal), so the lengths decide. That is exactly the rule used by `<` and `>` on strings.

**Dry run (call `compareTexts('apple', 'apricot')`):**

| Step | `index` | `first[index]` | `second[index]` | Codes | Decision |
|---|---|---|---|---|---|
| 1 | 0 | `'a'` | `'a'` | 97, 97 | equal, continue |
| 2 | 1 | `'p'` | `'p'` | 112, 112 | equal, continue |
| 3 | 2 | `'p'` | `'r'` | 112, 114 | 112 < 114, return `-1` |

**Time complexity:** O(k), where k is the length of the common start of the two texts (at most the shorter length): the loop stops at the first difference.

**Space complexity:** O(1) auxiliary. A few number variables.

**Edge cases:** Two empty texts give 0, and an empty text is smaller than any non-empty one. When one text is the beginning of the other, the shorter is smaller. The comparison is by code, so `'Zebra'` comes before `'apple'`.

**Additional test:** `compareTexts('apple', 'app')` returns `1`: `'app'` is the beginning of `'apple'`, so `'apple'` comes later (also asserted in the code above).

### Solution 29: Sort Words Ignoring Case

```js
const assert = require('node:assert/strict');

function compareIgnoringCase(a, b) {
  const lowerA = a.toLowerCase();
  const lowerB = b.toLowerCase();
  if (lowerA < lowerB) {
    return -1;
  }
  if (lowerA > lowerB) {
    return 1;
  }
  if (a < b) {
    return -1;
  }
  if (a > b) {
    return 1;
  }
  return 0;
}

function sortWordsIgnoringCase(words) {
  const copy = words.slice();
  copy.sort(compareIgnoringCase);
  return copy;
}

assert.deepEqual(sortWordsIgnoringCase(['banana', 'Cherry', 'apple']), ['apple', 'banana', 'Cherry']);
assert.deepEqual(sortWordsIgnoringCase(['b', 'B', 'a', 'A']), ['A', 'a', 'B', 'b']);
assert.deepEqual(sortWordsIgnoringCase([]), []);
const original = ['b', 'A'];
sortWordsIgnoringCase(original);
assert.deepEqual(original, ['b', 'A']); // the input array is not changed
assert.deepEqual(['banana', 'Cherry', 'apple'].sort(), ['Cherry', 'apple', 'banana']); // the default order, for contrast
assert.deepEqual(sortWordsIgnoringCase(['delta', 'Alpha', 'charlie', 'Bravo']), ['Alpha', 'Bravo', 'charlie', 'delta']); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** `slice()` makes a copy, because `sort` would otherwise reorder the caller's array. The comparator answers "which of these two words goes first?" with a negative number, a positive number or 0. It compares the lower-case versions first, which removes the capital-versus-small difference. Only when those are equal does it compare the original words, so `'A'` before `'a'` is decided by code rather than left to chance. Returning 0 only for identical words keeps the result deterministic.

**Dry run (comparisons the sort may make for `['banana', 'Cherry', 'apple']`):**

| `a` | `b` | `lowerA` | `lowerB` | Result | Meaning |
|---|---|---|---|---|---|
| `'banana'` | `'Cherry'` | `'banana'` | `'cherry'` | -1 | `'banana'` first |
| `'Cherry'` | `'apple'` | `'cherry'` | `'apple'` | 1 | `'apple'` first |
| `'banana'` | `'apple'` | `'banana'` | `'apple'` | 1 | `'apple'` first |

The final order is `apple, banana, Cherry`. The exact sequence of comparisons depends on the engine, but every one follows this rule.

**Time complexity:** O(n log n) comparisons for n words, and each comparison costs time proportional to the word length (at most the length of the longest word).

**Space complexity:** O(n) for the copy (auxiliary), plus the temporary lower-case strings.

**Edge cases:** An empty array returns an empty array. Equal words compare as 0. Words that differ only by case are ordered by code, so the capital comes first.

**Additional test:** `['delta', 'Alpha', 'charlie', 'Bravo']` sorts to `['Alpha', 'Bravo', 'charlie', 'delta']` (also asserted in the code above).

### Solution 30: Is It Plain ASCII

```js
const assert = require('node:assert/strict');

function isPlainAscii(text) {
  for (let index = 0; index < text.length; index += 1) {
    if (text.charCodeAt(index) >= 128) {
      return false;
    }
  }
  return true;
}

assert.equal(isPlainAscii('Hello, World!'), true);
assert.equal(isPlainAscii('café'), false);
assert.equal(isPlainAscii(''), true);
assert.equal(isPlainAscii('😀'), false);
assert.equal(isPlainAscii('~'), true); // code 126 is still ASCII
assert.equal(isPlainAscii('naïve'), false); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** ASCII ends at code 127, so one code of 128 or more proves the text is not plain ASCII. The loop checks every position and returns `false` at the first offender. If the loop finishes, no offender exists, so the answer is `true`. The `true` comes after the loop, never inside it: a single good character proves nothing about the rest.

**Dry run (call `isPlainAscii('café')`):**

| Step | `index` | Character | Code | `code >= 128`? | Action |
|---|---|---|---|---|---|
| 1 | 0 | `'c'` | 99 | no | continue |
| 2 | 1 | `'a'` | 97 | no | continue |
| 3 | 2 | `'f'` | 102 | no | continue |
| 4 | 3 | `'é'` | 233 | yes | return `false` |

**Time complexity:** O(n) in the worst case (plain text), faster when a non-ASCII character appears early.

**Space complexity:** O(1) auxiliary. Only the loop index.

**Edge cases:** The empty text returns `true`. Control characters and the tilde (126) are still ASCII. An emoji is two code units, both above 127, so it is rejected on the first one.

**Additional test:** `isPlainAscii('naïve')` is `false` because `ï` has code 239 (also asserted in the code above).

### Solution 31: Run-Length Decode

```js
const assert = require('node:assert/strict');

function runLengthDecode(encoded) {
  let result = '';
  let currentCharacter = '';
  let count = 0;
  for (const character of encoded) {
    if (character >= '0' && character <= '9') {
      count = count * 10 + (character.charCodeAt(0) - 48);
    } else {
      result += currentCharacter.repeat(count);
      currentCharacter = character;
      count = 0;
    }
  }
  result += currentCharacter.repeat(count);
  return result;
}

assert.equal(runLengthDecode('a3b1c2'), 'aaabcc');
assert.equal(runLengthDecode('x12'), 'xxxxxxxxxxxx');
assert.equal(runLengthDecode(''), '');
assert.equal(runLengthDecode('z1'), 'z');
assert.equal(runLengthDecode('a3b10'), 'aaabbbbbbbbbb'); // additional test: a two-digit count after other runs
console.log('Solution 31: all tests passed');
```

**Approach:** A letter is followed by its count, so the count is complete only when the next letter (or the end of the text) arrives. The loop keeps the current letter and the number built so far. Each digit shifts the earlier digits one place left (`count * 10`) and adds its own value, so `1` then `2` gives `1 * 10 + 2 = 12`. A new letter first writes the finished run with `repeat`, then starts again. At the start `currentCharacter` is `''` and `count` is 0, so the first "write" repeats nothing. After the loop the last run is written by the extra line, exactly like the lesson's encoder.

**Dry run (call `runLengthDecode('a3b10')`):**

| Step | `character` | Action | `currentCharacter` | `count` | `result` |
|---|---|---|---|---|---|
| start | | | `''` | 0 | `''` |
| 1 | `'a'` | write `''.repeat(0)`, new run | `'a'` | 0 | `''` |
| 2 | `'3'` | `0 * 10 + 3` | `'a'` | 3 | `''` |
| 3 | `'b'` | write `'a'.repeat(3)`, new run | `'b'` | 0 | `'aaa'` |
| 4 | `'1'` | `0 * 10 + 1` | `'b'` | 1 | `'aaa'` |
| 5 | `'0'` | `1 * 10 + 0` | `'b'` | 10 | `'aaa'` |
| after | | write `'b'.repeat(10)` | | | `'aaabbbbbbbbbb'` |

**Time complexity:** O(n + m), where n is the length of the encoded text and m is the length of the decoded text (the output must be written).

**Space complexity:** O(m) for the result; O(1) auxiliary beyond it.

**Edge cases:** The empty text writes `''.repeat(0)`, which is `''`. A count of 1 writes the letter once. Because the letters are never digits, every digit belongs to the count of the letter before it.

**Additional test:** `runLengthDecode('a3b10')` returns `'aaa'` followed by ten `b` characters (also asserted in the code above).

### Solution 32: Compress Only When Shorter

```js
const assert = require('node:assert/strict');

function encodeRuns(text) {
  if (text === '') {
    return '';
  }
  let result = '';
  let runCharacter = text[0];
  let runLength = 1;
  for (let index = 1; index < text.length; index += 1) {
    if (text[index] === runCharacter) {
      runLength += 1;
    } else {
      result += runCharacter + runLength;
      runCharacter = text[index];
      runLength = 1;
    }
  }
  result += runCharacter + runLength;
  return result;
}

function compressIfShorter(text) {
  const encoded = encodeRuns(text);
  return encoded.length < text.length ? encoded : text;
}

assert.equal(compressIfShorter('aaabbbccc'), 'a3b3c3');
assert.equal(compressIfShorter('abc'), 'abc');
assert.equal(compressIfShorter('aabb'), 'aabb');
assert.equal(compressIfShorter('aaaaaaaaaa'), 'a10');
assert.equal(compressIfShorter(''), '');
assert.equal(compressIfShorter('aaaaabbbbbc'), 'a5b5c1'); // additional test
console.log('Solution 32: all tests passed');
```

**Approach:** First do the encoding with the run-remembering loop from the lesson (kept in its own helper, so each function does one job). Then compare lengths. The condition is "strictly shorter": when the encoding has the same length as the original, there is no gain, and keeping the original is the safer answer because it needs no decoding. Single characters cost two characters (`'c1'`), which is why mostly unrepeated text grows.

**Dry run (call `compressIfShorter('aabb')`):**

| Step | Expression | Value |
|---|---|---|
| 1 | `encodeRuns('aabb')` closes `a2` when `b` arrives, then writes `b2` after the loop | `'a2b2'` |
| 2 | `encoded.length` | 4 |
| 3 | `text.length` | 4 |
| 4 | `4 < 4` | `false`, so return `text` |

Result: `'aabb'`.

**Time complexity:** O(n) for n characters: one pass to encode and one comparison of two lengths.

**Space complexity:** O(n) auxiliary for the encoded string, in the worst case about 2n when no run repeats.

**Edge cases:** The empty text encodes to `''`, which is not shorter than `''`, so `''` is returned. A run of ten or more characters produces a two-digit count. Text that contains digits would be ambiguous to decode, which the constraints rule out.

**Additional test:** `compressIfShorter('aaaaabbbbbc')` returns `'a5b5c1'`: 6 characters instead of 11 (also asserted in the code above).

### Solution 33: Reverse the Words

```js
const assert = require('node:assert/strict');

function reverseWordOrder(sentence) {
  const words = sentence.split(' ').filter((piece) => piece !== '');
  words.reverse();
  return words.join(' ');
}

assert.equal(reverseWordOrder('the quick brown fox'), 'fox brown quick the');
assert.equal(reverseWordOrder('  hello   world '), 'world hello');
assert.equal(reverseWordOrder('one'), 'one');
assert.equal(reverseWordOrder(''), '');
assert.equal(reverseWordOrder('   '), '');
assert.equal(reverseWordOrder('a b c d'), 'd c b a'); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** Treat each word as one item. Split on spaces and drop the empty pieces so only real words remain, reverse that array in place (it is our own copy), and join with single spaces. The letters inside each word are never touched, so only the order changes.

**Dry run (call `reverseWordOrder('  hello   world ')`):**

| Step | Code | Value |
|---|---|---|
| 1 | `sentence.split(' ')` | `['', '', 'hello', '', '', 'world', '']` |
| 2 | `.filter((piece) => piece !== '')` | `['hello', 'world']` |
| 3 | `words.reverse()` | `['world', 'hello']` |
| 4 | `words.join(' ')` | `'world hello'` |

**Time complexity:** O(n) for n characters: split, filter, reverse and join are each one pass.

**Space complexity:** O(n) auxiliary for the arrays of pieces.

**Edge cases:** An empty or all-space sentence leaves no words, so the result is `''`. A single word comes back unchanged.

**Additional test:** `reverseWordOrder('a b c d')` returns `'d c b a'` (also asserted in the code above).

### Solution 34: Reverse Each Word

```js
const assert = require('node:assert/strict');

function reverseEachWord(sentence) {
  const pieces = sentence.split(' ');
  const reversedPieces = pieces.map((piece) => piece.split('').reverse().join(''));
  return reversedPieces.join(' ');
}

assert.equal(reverseEachWord('the quick brown fox'), 'eht kciuq nworb xof');
assert.equal(reverseEachWord('  ab  cd '), '  ba  dc ');
assert.equal(reverseEachWord(''), '');
assert.equal(reverseEachWord('x'), 'x');
assert.equal(reverseEachWord('stressed desserts'), 'desserts stressed'); // additional test
console.log('Solution 34: all tests passed');
```

**Approach:** `split(' ')` returns one piece for every gap between spaces, including empty pieces. If we reverse every piece and join with `' '` again, the empty pieces come back as empty pieces, so each space lands exactly where it was. That is why no filtering is done: the "problem" of Problem 21 is the solution here. Reversing one piece uses the split, reverse, join recipe on its characters.

**Dry run (call `reverseEachWord(' ab  cd')`):**

| Step | Code | Value |
|---|---|---|
| 1 | `sentence.split(' ')` | `['', 'ab', '', 'cd']` |
| 2 | reverse each piece with `map` | `['', 'ba', '', 'dc']` |
| 3 | `.join(' ')` | `' ba  dc'` |

**Time complexity:** O(n) for n characters: each character is split, reversed and joined a constant number of times.

**Space complexity:** O(n) auxiliary for the arrays of pieces and characters.

**Edge cases:** The empty sentence splits into `['']`, which reverses to `['']` and joins back to `''`. Leading, trailing and repeated spaces are all preserved. The output always has the same length as the input.

**Additional test:** `reverseEachWord('stressed desserts')` returns `'desserts stressed'`, because each word is the reverse of the other (also asserted in the code above).

### Solution 35: Pig Latin

```js
const assert = require('node:assert/strict');

function toPigLatin(word) {
  let firstVowel = -1;
  for (let index = 0; index < word.length; index += 1) {
    if ('aeiou'.includes(word[index])) {
      firstVowel = index;
      break;
    }
  }
  if (firstVowel === -1) {
    return word + 'ay';
  }
  if (firstVowel === 0) {
    return word + 'way';
  }
  return word.slice(firstVowel) + word.slice(0, firstVowel) + 'ay';
}

assert.equal(toPigLatin('apple'), 'appleway');
assert.equal(toPigLatin('string'), 'ingstray');
assert.equal(toPigLatin('cat'), 'atcay');
assert.equal(toPigLatin('rhythm'), 'rhythmay');
assert.equal(toPigLatin('a'), 'away');
assert.equal(toPigLatin('smile'), 'ilesmay'); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** All three rules depend on the position of the first vowel, so find that first. The loop stops at the first vowel with `break`; if it never finds one, `firstVowel` stays `-1`. Then: no vowel appends `ay`; a vowel at position 0 appends `way`; otherwise the word is cut at the vowel, the two parts swap places (`slice(firstVowel)` is the tail from the vowel, `slice(0, firstVowel)` is the consonants before it), and `ay` is added.

**Dry run (call `toPigLatin('string')`):**

| Step | `index` | `word[index]` | Vowel? | `firstVowel` |
|---|---|---|---|---|
| start | | | | -1 |
| 1 | 0 | `'s'` | no | -1 |
| 2 | 1 | `'t'` | no | -1 |
| 3 | 2 | `'r'` | no | -1 |
| 4 | 3 | `'i'` | yes, `break` | 3 |

Then `word.slice(3)` is `'ing'`, `word.slice(0, 3)` is `'str'`, and the result is `'ing' + 'str' + 'ay'` = `'ingstray'`.

**Time complexity:** O(n) for a word of n letters: one scan plus two slices.

**Space complexity:** O(n) for the new word; O(1) auxiliary beyond it.

**Edge cases:** A word without vowels (`'rhythm'`, where `y` is not counted) gets only `ay`. A one-letter vowel word (`'a'`) becomes `'away'`. A vowel at position 0 must not use the slicing formula, which would just rebuild the word and add `ay` instead of `way`.

**Additional test:** `toPigLatin('smile')` returns `'ilesmay'`: the first vowel `i` is at position 2, so `sm` moves to the end (also asserted in the code above).

### Solution 36: Compare Version Numbers

```js
const assert = require('node:assert/strict');

function compareVersions(first, second) {
  const firstParts = first.split('.');
  const secondParts = second.split('.');
  const longest = Math.max(firstParts.length, secondParts.length);
  for (let index = 0; index < longest; index += 1) {
    const firstNumber = index < firstParts.length ? Number(firstParts[index]) : 0;
    const secondNumber = index < secondParts.length ? Number(secondParts[index]) : 0;
    if (firstNumber < secondNumber) {
      return -1;
    }
    if (firstNumber > secondNumber) {
      return 1;
    }
  }
  return 0;
}

assert.equal(compareVersions('1.10.2', '1.9.9'), 1);
assert.equal(compareVersions('1.0', '1.0.0'), 0);
assert.equal(compareVersions('0.9', '1.0'), -1);
assert.equal(compareVersions('2', '1.9.9'), 1);
assert.equal(compareVersions('1.2.3', '1.2.3'), 0);
assert.equal(compareVersions('1.0.1', '1'), 1); // additional test: an extra non-zero part makes it newer
console.log('Solution 36: all tests passed');
```

**Approach:** Compared as text, `'10' < '9'` is `true`, so each part must first become a number with `Number(...)`. Versions are compared like words in a dictionary, part by part from the left, and the first difference decides. The loop runs up to the longer version, and a part that does not exist counts as 0, which makes `'1.0'` equal to `'1.0.0'`.

**Dry run (call `compareVersions('1.10.2', '1.9.9')`):**

| Step | `index` | `firstNumber` | `secondNumber` | Decision |
|---|---|---|---|---|
| 1 | 0 | 1 | 1 | equal, continue |
| 2 | 1 | 10 | 9 | 10 > 9, return `1` |

**Time complexity:** O(n + m) for the two version strings, which are split once; the loop is at most as long as the longer part list.

**Space complexity:** O(p) auxiliary for the arrays of parts, where p is the number of parts.

**Edge cases:** A version with fewer parts is padded with zeros: `'1'` equals `'1.0.0'`, while `'1.0.1'` is newer than `'1'`. Equal versions run the loop to the end and return 0.

**Additional test:** `compareVersions('1.0.1', '1')` returns `1` (also asserted in the code above).

### Solution 37: Camel Case to Snake Case

```js
const assert = require('node:assert/strict');

function camelToSnake(name) {
  let result = '';
  for (const character of name) {
    const code = character.charCodeAt(0);
    if (code >= 65 && code <= 90) {
      result += '_' + String.fromCharCode(code + 32);
    } else {
      result += character;
    }
  }
  return result;
}

assert.equal(camelToSnake('myVariableName'), 'my_variable_name');
assert.equal(camelToSnake('name'), 'name');
assert.equal(camelToSnake('aB'), 'a_b');
assert.equal(camelToSnake(''), '');
assert.equal(camelToSnake('parseHTML'), 'parse_h_t_m_l'); // every capital starts a new word
assert.equal(camelToSnake('isValidUserName'), 'is_valid_user_name'); // additional test
console.log('Solution 37: all tests passed');
```

**Approach:** A capital letter marks the start of a new word, so scan the characters and test each code against the capital range 65 to 90. A capital is replaced by two characters: an underscore and its small version (code + 32). Everything else is copied. The result is longer than the input by one character per capital.

**Dry run (call `camelToSnake('myVar')`):**

| Step | `character` | `code` | Capital? | `result` after the step |
|---|---|---|---|---|
| 1 | `'m'` | 109 | no | `'m'` |
| 2 | `'y'` | 121 | no | `'my'` |
| 3 | `'V'` | 86 | yes: `'_'` + `'v'` (86 + 32 = 118) | `'my_v'` |
| 4 | `'a'` | 97 | no | `'my_va'` |
| 5 | `'r'` | 114 | no | `'my_var'` |

**Time complexity:** O(n) for n characters.

**Space complexity:** O(n) for the result; O(1) auxiliary beyond it.

**Edge cases:** An empty name gives `''`. A name with no capitals is unchanged. A run of capitals (`'parseHTML'`) becomes one underscore per capital, because the rule treats every capital as a new word. A leading capital would produce a leading underscore, which the constraints rule out.

**Additional test:** `camelToSnake('isValidUserName')` returns `'is_valid_user_name'` (also asserted in the code above).

### Solution 38: Snake Case to Camel Case

```js
const assert = require('node:assert/strict');

function snakeToCamel(name) {
  const words = name.split('_');
  let result = words[0];
  for (let index = 1; index < words.length; index += 1) {
    const word = words[index];
    result += word[0].toUpperCase() + word.slice(1);
  }
  return result;
}

assert.equal(snakeToCamel('my_variable_name'), 'myVariableName');
assert.equal(snakeToCamel('name'), 'name');
assert.equal(snakeToCamel('a_b'), 'aB');
assert.equal(snakeToCamel(''), '');
assert.equal(snakeToCamel('is_valid_user_name'), 'isValidUserName'); // additional test
console.log('Solution 38: all tests passed');
```

**Approach:** `split('_')` gives the words. The first word is kept exactly as it is. Every later word gets a capital first letter (`word[0].toUpperCase()`) followed by the rest of the word (`word.slice(1)`), and these are appended in order. The loop starts at position 1 precisely because position 0 is the word that stays small.

**Dry run (call `snakeToCamel('my_variable_name')`):**

| Step | `index` | `word` | Added | `result` after the step |
|---|---|---|---|---|
| start | | | | `'my'` (the first word) |
| 1 | 1 | `'variable'` | `'V'` + `'ariable'` | `'myVariable'` |
| 2 | 2 | `'name'` | `'N'` + `'ame'` | `'myVariableName'` |

**Time complexity:** O(n) for n characters.

**Space complexity:** O(n) auxiliary for the array of words.

**Edge cases:** A name with no underscore is one word, the loop does not run, and the name is returned. The empty name splits into `['']`, giving `''`. Leading, trailing or doubled underscores would create empty words and make `word[0]` `undefined`, which the constraints rule out.

**Additional test:** `snakeToCamel('is_valid_user_name')` returns `'isValidUserName'` (also asserted in the code above).

### Solution 39: Build a Long Line Efficiently

```js
const assert = require('node:assert/strict');

function makeCountingLine(limit) {
  let line = '';
  for (let number = 1; number <= limit; number += 1) {
    if (number > 1) {
      line += ' ';
    }
    line += number;
  }
  return line;
}

assert.equal(makeCountingLine(5), '1 2 3 4 5');
assert.equal(makeCountingLine(1), '1');
assert.equal(makeCountingLine(12), '1 2 3 4 5 6 7 8 9 10 11 12');
assert.equal(makeCountingLine(100000).length, 588894); // 488895 digits and 99999 spaces
assert.equal(makeCountingLine(3), '1 2 3'); // additional test
console.log('Solution 39: all tests passed');
```

**Approach:** The straightforward version grows one string with `+=`. A space goes before every number except the first, otherwise the line would start (or end) with a space. This is correct, but because strings cannot change, each `+=` conceptually makes a new string and copies the old line into it. For a line of n characters that is about n * n / 2 characters copied in the simple model, although real engines often avoid most of that work.

**Dry run (call `makeCountingLine(3)`):**

| Step | `number` | Space added? | `line` after the step |
|---|---|---|---|
| start | | | `''` |
| 1 | 1 | no (first number) | `'1'` |
| 2 | 2 | yes | `'1 2'` |
| 3 | 3 | yes | `'1 2 3'` |

**Time complexity:** O(n) when the engine appends cheaply, where n is the length of the final line. In the simple copy-everything model the cost is O(n squared).

**Space complexity:** O(n) for the result.

**Edge cases:** `limit` 1 gives `'1'` with no space. The number is added to the string with `+=`, which turns it into text automatically.

**Additional test:** `makeCountingLine(3)` returns `'1 2 3'` (also asserted in the code above).

#### Improved approach: pieces in an array, one join

```js
const assert = require('node:assert/strict');

function makeCountingLine(limit) {
  const pieces = [];
  for (let number = 1; number <= limit; number += 1) {
    pieces.push(String(number));
  }
  return pieces.join(' ');
}

assert.equal(makeCountingLine(5), '1 2 3 4 5');
assert.equal(makeCountingLine(1), '1');
assert.equal(makeCountingLine(12), '1 2 3 4 5 6 7 8 9 10 11 12');
assert.equal(makeCountingLine(100000).length, 588894);
console.log('Solution 39 (improved): all tests passed');
```

**Trade-offs:** Each piece is created once, and `join` builds the final text in a single pass, so the cost is O(n) by design, not by luck of the engine. The glue goes only between pieces, so there is no first-number special case. The price is an extra array of up to `limit` small strings (O(n) auxiliary space). For small outputs the two versions are equally good; prefer the pieces approach when the output is large or when the pieces come from different places.

### Solution 40: Split by Hand

```js
const assert = require('node:assert/strict');

function splitByHand(text, separator) {
  const pieces = [];
  let current = '';
  for (const character of text) {
    if (character === separator) {
      pieces.push(current);
      current = '';
    } else {
      current += character;
    }
  }
  pieces.push(current);
  return pieces;
}

assert.deepEqual(splitByHand('a,b,c', ','), ['a', 'b', 'c']);
assert.deepEqual(splitByHand('a,,b', ','), ['a', '', 'b']);
assert.deepEqual(splitByHand(',a,', ','), ['', 'a', '']);
assert.deepEqual(splitByHand('', ','), ['']);
assert.deepEqual(splitByHand('abc', ','), ['abc']);
assert.deepEqual(splitByHand('x y  z', ' '), 'x y  z'.split(' ')); // additional test: matches the built-in
console.log('Solution 40: all tests passed');
```

**Approach:** `current` is the piece being collected. A separator **ends** the piece: push it, then start a fresh empty one. Any other character is added to the piece. The last piece is never followed by a separator, so it must be pushed after the loop. That is the same "finish the last item" step as in run-length encoding. Empty pieces appear naturally whenever two separators touch or the text starts or ends with one.

**Dry run (call `splitByHand(',a,', ',')`):**

| Step | `character` | Action | `current` | `pieces` |
|---|---|---|---|---|
| start | | | `''` | `[]` |
| 1 | `','` | separator: push `''` | `''` | `['']` |
| 2 | `'a'` | add | `'a'` | `['']` |
| 3 | `','` | separator: push `'a'` | `''` | `['', 'a']` |
| after | | push the last piece `''` | `''` | `['', 'a', '']` |

**Time complexity:** O(n) for n characters (counting each append as O(1)).

**Space complexity:** O(n) for the result array and its pieces.

**Edge cases:** The empty text produces `['']`, one empty piece, exactly like the built-in. A text without the separator is one piece. A text with `k` separators always gives `k + 1` pieces.

**Additional test:** `splitByHand('x y  z', ' ')` equals `'x y  z'.split(' ')`, which is `['x', 'y', '', 'z']` (also asserted in the code above).

### Solution 41: Longest Common Prefix

```js
const assert = require('node:assert/strict');

function longestCommonPrefix(words) {
  if (words.length === 0) {
    return '';
  }
  const first = words[0];
  for (let index = 0; index < first.length; index += 1) {
    for (const word of words) {
      if (index >= word.length || word[index] !== first[index]) {
        return first.slice(0, index);
      }
    }
  }
  return first;
}

assert.equal(longestCommonPrefix(['flower', 'flow', 'flight']), 'fl');
assert.equal(longestCommonPrefix(['dog', 'racecar', 'car']), '');
assert.equal(longestCommonPrefix(['same']), 'same');
assert.equal(longestCommonPrefix(['ab', 'abc', '']), '');
assert.equal(longestCommonPrefix([]), '');
assert.equal(longestCommonPrefix(['interview', 'internet', 'interval']), 'inter'); // additional test
console.log('Solution 41: all tests passed');
```

**Approach:** The common prefix cannot be longer than the first word, so use the first word as the ruler. For each column `index` of the first word, ask every word whether it still agrees: it must be long enough to have a character at that column, and that character must equal the first word's. The first column where any word disagrees ends the prefix, which is everything before that column. If all columns of the first word pass, the whole first word is the common prefix.

**Dry run (call `longestCommonPrefix(['flower', 'flow', 'flight'])`):**

| `index` | `first[index]` | `'flower'` | `'flow'` | `'flight'` | Decision |
|---|---|---|---|---|---|
| 0 | `f` | `f` | `f` | `f` | all agree |
| 1 | `l` | `l` | `l` | `l` | all agree |
| 2 | `o` | `o` | `o` | `i` | mismatch: return `first.slice(0, 2)` = `'fl'` |

**Time complexity:** O(w * p), where w is the number of words and p is the length of the common prefix (plus one failing column): each column checks every word once.

**Space complexity:** O(p) for the returned prefix; O(1) auxiliary beyond it.

**Edge cases:** An empty array has no first word, so it is handled before the loop. An empty word makes `index >= word.length` true at column 0, so the answer is `''`. A single word is its own prefix.

**Additional test:** `['interview', 'internet', 'interval']` gives `'inter'` (also asserted in the code above).

### Solution 42: Password Rule Check

```js
const assert = require('node:assert/strict');

function passwordProblems(password) {
  let hasCapital = false;
  let hasSmall = false;
  let hasDigit = false;
  let hasSymbol = false;
  for (const character of password) {
    const code = character.charCodeAt(0);
    if (code >= 65 && code <= 90) {
      hasCapital = true;
    } else if (code >= 97 && code <= 122) {
      hasSmall = true;
    } else if (code >= 48 && code <= 57) {
      hasDigit = true;
    } else {
      hasSymbol = true;
    }
  }

  const problems = [];
  if (password.length < 8) {
    problems.push('too short');
  }
  if (!hasCapital) {
    problems.push('needs a capital letter');
  }
  if (!hasSmall) {
    problems.push('needs a small letter');
  }
  if (!hasDigit) {
    problems.push('needs a digit');
  }
  if (!hasSymbol) {
    problems.push('needs a symbol');
  }
  return problems;
}

assert.deepEqual(passwordProblems('Str0ng!pass'), []);
assert.deepEqual(passwordProblems('Abcdef12'), ['needs a symbol']);
assert.deepEqual(passwordProblems('abc'), ['too short', 'needs a capital letter', 'needs a digit', 'needs a symbol']);
assert.deepEqual(passwordProblems(''), ['too short', 'needs a capital letter', 'needs a small letter', 'needs a digit', 'needs a symbol']);
assert.deepEqual(passwordProblems('Ab1 '), ['too short']); // additional test: a space counts as a symbol
console.log('Solution 42: all tests passed');
```

**Approach:** One loop sorts every character into exactly one class using code ranges, and each class sets one flag. The `else` branch catches everything that is not a letter or digit, which is the definition of a symbol. After the loop, the rules are checked in the fixed order the problem demands, and a message is pushed for each rule that failed. Separating "collect facts" from "report problems" keeps both parts short.

**Dry run (call `passwordProblems('Ab1 ')`):**

| Step | `character` | `code` | Class | Flag set |
|---|---|---|---|---|
| 1 | `'A'` | 65 | capital | `hasCapital = true` |
| 2 | `'b'` | 98 | small | `hasSmall = true` |
| 3 | `'1'` | 49 | digit | `hasDigit = true` |
| 4 | `' '` | 32 | none of the three: symbol | `hasSymbol = true` |

After the loop only the length rule fails (4 is less than 8), so the result is `['too short']`.

**Time complexity:** O(n) for n characters, one pass; the final checks are constant.

**Space complexity:** O(1) auxiliary: four booleans and an array of at most five messages.

**Edge cases:** The empty password fails all five rules. Messages always appear in the same order, whatever the order of the characters. A space counts as a symbol under this problem's definition.

**Additional test:** `passwordProblems('Ab1 ')` returns `['too short']` (also asserted in the code above).

### Solution 43: Spreadsheet Column Title

```js
const assert = require('node:assert/strict');

function columnTitle(number) {
  let title = '';
  let remaining = number;
  while (remaining > 0) {
    remaining -= 1;
    title = String.fromCharCode(65 + (remaining % 26)) + title;
    remaining = Math.floor(remaining / 26);
  }
  return title;
}

assert.equal(columnTitle(1), 'A');
assert.equal(columnTitle(26), 'Z');
assert.equal(columnTitle(27), 'AA');
assert.equal(columnTitle(28), 'AB');
assert.equal(columnTitle(52), 'AZ');
assert.equal(columnTitle(53), 'BA');
assert.equal(columnTitle(702), 'ZZ');
assert.equal(columnTitle(703), 'AAA'); // additional test
console.log('Solution 43: all tests passed');
```

**Approach:** In ordinary base 26 the digits would be 0 to 25. Here the "digits" are `A` to `Z`, which stand for 1 to 26, so there is no zero. Subtracting 1 before each step converts to the 0 to 25 range, and then the usual method works: `% 26` is the last letter, and `Math.floor(remaining / 26)` is the number of columns still to be named in front of it. Each new letter is placed **in front of** the title so far, because the last letter is found first.

**Dry run (call `columnTitle(28)`):**

| Step | `remaining` at the start | After `- 1` | Letter (`65 + % 26`) | `title` | New `remaining` |
|---|---|---|---|---|---|
| 1 | 28 | 27 | 65 + 1 = 66, `'B'` | `'B'` | `floor(27 / 26)` = 1 |
| 2 | 1 | 0 | 65 + 0 = 65, `'A'` | `'AB'` | `floor(0 / 26)` = 0 |

The loop stops because `remaining` is 0, and the answer is `'AB'`.

**Time complexity:** O(log n) for the number n, because `remaining` is divided by 26 every turn. (Prepending a letter copies the short title each time; titles are at most a handful of letters.)

**Space complexity:** O(log n) for the title.

**Edge cases:** 26 gives `'Z'` and 27 gives `'AA'`: at `remaining` 26, subtracting 1 gives 25, which is `'Z'`, and `floor(25 / 26)` is 0, so the loop stops. Skipping the subtraction would give the wrong answer at every multiple of 26.

**Additional test:** `columnTitle(703)` returns `'AAA'` (also asserted in the code above).

### Solution 44: Vigenere Cipher

```js
const assert = require('node:assert/strict');

function vigenereEncrypt(text, key) {
  let result = '';
  let lettersDone = 0;
  for (const character of text) {
    const code = character.charCodeAt(0);
    let start = -1;
    if (code >= 97 && code <= 122) {
      start = 97;
    } else if (code >= 65 && code <= 90) {
      start = 65;
    }
    if (start === -1) {
      result += character;
    } else {
      const shift = key.charCodeAt(lettersDone % key.length) - 97;
      result += String.fromCharCode(start + ((code - start + shift) % 26));
      lettersDone += 1;
    }
  }
  return result;
}

assert.equal(vigenereEncrypt('attackatdawn', 'lemon'), 'lxfopvefrnhr');
assert.equal(vigenereEncrypt('Hello, World!', 'abc'), 'Hfnlp, Yosnd!');
assert.equal(vigenereEncrypt('Hi!', 'b'), 'Ij!');
assert.equal(vigenereEncrypt('', 'key'), '');
assert.equal(vigenereEncrypt('abc', 'a'), 'abc'); // a key of 'a' shifts by 0
assert.equal(vigenereEncrypt('aaa', 'bcd'), 'bcd'); // additional test: shifts 1, 2, 3
console.log('Solution 44: all tests passed');
```

**Approach:** It is the Caesar loop with one change: the shift is no longer fixed. `lettersDone` counts the letters encrypted so far, `lettersDone % key.length` wraps it around the key, and the key letter's index (`code - 97`) is the shift for this letter. The counter grows only in the branch that handles a letter, so punctuation and spaces do not consume key letters.

**Dry run (call `vigenereEncrypt('Hi!', 'b')`):**

| Step | `character` | Letter? | Key position | Shift | Added to `result` |
|---|---|---|---|---|---|
| 1 | `'H'` | yes, `start` 65 | 0 % 1 = 0 | 1 | `'I'` (index 7 + 1 = 8) |
| 2 | `'i'` | yes, `start` 97 | 1 % 1 = 0 | 1 | `'j'` (index 8 + 1 = 9) |
| 3 | `'!'` | no | not used | | `'!'` |

The result is `'Ij!'`.

**Time complexity:** O(n) for n characters in the text.

**Space complexity:** O(n) for the result; O(1) auxiliary beyond it.

**Edge cases:** An empty text gives `''`. A key of `'a'` shifts by 0 and returns the text unchanged. A one-letter key makes it a plain Caesar cipher. Key letters are assumed to be small letters.

**Additional test:** `vigenereEncrypt('aaa', 'bcd')` returns `'bcd'`, because each `a` is shifted by 1, 2 and 3 (also asserted in the code above).

### Solution 45: Add Two Digit Strings

```js
const assert = require('node:assert/strict');

function addDigitStrings(first, second) {
  const digits = [];
  let carry = 0;
  let firstIndex = first.length - 1;
  let secondIndex = second.length - 1;
  while (firstIndex >= 0 || secondIndex >= 0 || carry > 0) {
    const firstDigit = firstIndex >= 0 ? first.charCodeAt(firstIndex) - 48 : 0;
    const secondDigit = secondIndex >= 0 ? second.charCodeAt(secondIndex) - 48 : 0;
    const total = firstDigit + secondDigit + carry;
    digits.push(total % 10);
    carry = Math.floor(total / 10);
    firstIndex -= 1;
    secondIndex -= 1;
  }
  return digits.reverse().join('');
}

assert.equal(addDigitStrings('123', '456'), '579');
assert.equal(addDigitStrings('999', '1'), '1000');
assert.equal(addDigitStrings('0', '0'), '0');
assert.equal(addDigitStrings('99999999999999999999', '1'), '100000000000000000000');
assert.equal(addDigitStrings('5', '95'), '100'); // additional test
console.log('Solution 45: all tests passed');
```

**Approach:** This is column addition from school. Two indexes start at the last digit of each string and move left. A string that has run out contributes 0. In every column, `total` is the two digits plus the carry; the digit to write is the last digit of the total (`% 10`), and the carry for the next column is the rest (`Math.floor(total / 10)`, which is 0 or 1). The loop continues while either string has digits left **or** a carry remains, which is what adds the extra leading `1` in `'999' + '1'`. The digits come out right to left, so reverse them at the end.

**Dry run (call `addDigitStrings('999', '1')`):**

| Step | `firstDigit` | `secondDigit` | `carry` in | `total` | Digit written | `carry` out |
|---|---|---|---|---|---|---|
| 1 | 9 | 1 | 0 | 10 | 0 | 1 |
| 2 | 9 | 0 | 1 | 10 | 0 | 1 |
| 3 | 9 | 0 | 1 | 10 | 0 | 1 |
| 4 | 0 | 0 | 1 | 1 | 1 | 0 |

`digits` is `[0, 0, 0, 1]`; reversed and joined it is `'1000'`.

**Time complexity:** O(max(n, m)) for strings of n and m digits: one column per turn.

**Space complexity:** O(max(n, m)) for the array of digits and the result.

**Edge cases:** `'0' + '0'` runs one column and writes `0`. Strings of different lengths work because the shorter one contributes 0. A final carry creates a new leading digit. Inputs without leading zeros give an answer without leading zeros.

**Additional test:** `addDigitStrings('5', '95')` returns `'100'` (also asserted in the code above).

### Solution 46: Word Wrap

```js
const assert = require('node:assert/strict');

function wrapText(text, width) {
  if (text === '') {
    return [];
  }
  const lines = [];
  let currentLine = '';
  for (const word of text.split(' ')) {
    if (currentLine === '') {
      currentLine = word;
    } else if (currentLine.length + 1 + word.length <= width) {
      currentLine += ' ' + word;
    } else {
      lines.push(currentLine);
      currentLine = word;
    }
  }
  lines.push(currentLine);
  return lines;
}

assert.deepEqual(wrapText('the quick brown fox jumps', 10), ['the quick', 'brown fox', 'jumps']);
assert.deepEqual(wrapText('a b c d', 3), ['a b', 'c d']);
assert.deepEqual(wrapText('hello', 5), ['hello']);
assert.deepEqual(wrapText('', 5), []);
assert.deepEqual(wrapText('aaa bb c', 6), ['aaa bb', 'c']); // a line that is exactly full
assert.deepEqual(wrapText('one two three four', 8), ['one two', 'three', 'four']); // additional test
console.log('Solution 46: all tests passed');
```

**Approach:** Read the words in order and keep the line being built. A word that fits (`current + space + word` is at most `width`) is appended. A word that does not fit finishes the current line, which is pushed into the result, and starts a new one. The line being built is not complete when the loop ends, so it is pushed after the loop. The empty text is handled first, because `''.split(' ')` is `['']` and would otherwise produce one empty line.

**Dry run (call `wrapText('the quick brown fox jumps', 10)`):**

| Step | `word` | Length if added | Decision | `currentLine` after | `lines` after |
|---|---|---|---|---|---|
| 1 | `'the'` | (line empty) | starts the line | `'the'` | `[]` |
| 2 | `'quick'` | 3 + 1 + 5 = 9 | fits | `'the quick'` | `[]` |
| 3 | `'brown'` | 9 + 1 + 5 = 15 | too long: push the line | `'brown'` | `['the quick']` |
| 4 | `'fox'` | 5 + 1 + 3 = 9 | fits | `'brown fox'` | `['the quick']` |
| 5 | `'jumps'` | 9 + 1 + 5 = 15 | too long: push the line | `'jumps'` | `['the quick', 'brown fox']` |
| after | | | push the last line | `'jumps'` | `['the quick', 'brown fox', 'jumps']` |

**Time complexity:** O(n) for n characters in the text, since each word is added once (counting appends as O(1)).

**Space complexity:** O(n) for the lines; O(1) auxiliary beyond the split array of words.

**Edge cases:** A line may be exactly `width` long (`<=`, not `<`). A single word per line happens when words are as long as the width. The check `currentLine === ''` is used only for the first word, since words are never empty.

**Additional test:** `wrapText('one two three four', 8)` returns `['one two', 'three', 'four']` (also asserted in the code above).

### Solution 47: Count and Say

```js
const assert = require('node:assert/strict');

function describeTerm(term) {
  let result = '';
  let runCharacter = term[0];
  let runLength = 1;
  for (let index = 1; index < term.length; index += 1) {
    if (term[index] === runCharacter) {
      runLength += 1;
    } else {
      result += runLength + runCharacter;
      runCharacter = term[index];
      runLength = 1;
    }
  }
  result += runLength + runCharacter;
  return result;
}

function countAndSay(n) {
  let term = '1';
  for (let step = 2; step <= n; step += 1) {
    term = describeTerm(term);
  }
  return term;
}

assert.equal(countAndSay(1), '1');
assert.equal(countAndSay(2), '11');
assert.equal(countAndSay(4), '1211');
assert.equal(countAndSay(5), '111221');
assert.equal(countAndSay(7), '13112221');
assert.equal(countAndSay(10), '13211311123113112211'); // additional test
console.log('Solution 47: all tests passed');
```

**Approach:** `describeTerm` is the run-length loop from the lesson with the count written **before** the digit (`runLength + runCharacter`, a number plus a one-character string, which joins as text). The last run is written after the loop. `countAndSay` starts at `'1'` and applies `describeTerm` once for each step from the second term up to the n-th, so `n = 1` applies it zero times.

**Dry run (describing `'1211'`, which turns term 4 into term 5):**

| Step | `index` | `term[index]` | Action | `runCharacter` | `runLength` | `result` |
|---|---|---|---|---|---|---|
| start | | | | `'1'` | 1 | `''` |
| 1 | 1 | `'2'` | differs: write `1` + `'1'` | `'2'` | 1 | `'11'` |
| 2 | 2 | `'1'` | differs: write `1` + `'2'` | `'1'` | 1 | `'1112'` |
| 3 | 3 | `'1'` | same | `'1'` | 2 | `'1112'` |
| after | | | write `2` + `'1'` | | | `'111221'` |

**Time complexity:** O(L) per step, where L is the length of the current term, and the terms grow roughly 30% per step, so the total is dominated by the last terms. For `n <= 20` the longest term has a few thousand digits.

**Space complexity:** O(L) for the current and the next term.

**Edge cases:** `n = 1` returns `'1'` without calling the helper. A term never contains a digit above 3, so every run length is a single digit and the count-then-digit output is unambiguous.

**Additional test:** `countAndSay(10)` returns `'13211311123113112211'` (also asserted in the code above).

### Solution 48: Remove Adjacent Duplicates Repeatedly

```js
const assert = require('node:assert/strict');

function removeAdjacentPairs(text) {
  let current = text;
  let removedSomething = true;
  while (removedSomething) {
    removedSomething = false;
    for (let index = 0; index + 1 < current.length; index += 1) {
      if (current[index] === current[index + 1]) {
        current = current.slice(0, index) + current.slice(index + 2);
        removedSomething = true;
        break;
      }
    }
  }
  return current;
}

assert.equal(removeAdjacentPairs('abbaca'), 'ca');
assert.equal(removeAdjacentPairs('azxxzy'), 'ay');
assert.equal(removeAdjacentPairs('aaa'), 'a');
assert.equal(removeAdjacentPairs('aaaa'), '');
assert.equal(removeAdjacentPairs(''), '');
assert.equal(removeAdjacentPairs('abc'), 'abc'); // additional test: nothing to remove
console.log('Solution 48: all tests passed');
```

**Approach:** The straightforward idea follows the description. Scan for the first pair of equal neighbours, cut both out by joining the text before and after them, and start scanning again, because the cut may have created a new pair. When a complete scan finds no pair, the text is final. The flag `removedSomething` tells the outer loop whether another scan is needed.

**Dry run (call `removeAdjacentPairs('abbaca')`):**

| Pass | Text at the start | Pair found at | Text after cutting |
|---|---|---|---|
| 1 | `'abbaca'` | index 1 (`bb`) | `'aaca'` |
| 2 | `'aaca'` | index 0 (`aa`) | `'ca'` |
| 3 | `'ca'` | none | final: `'ca'` |

**Time complexity:** O(n squared) in the worst case for n characters: up to n / 2 passes, each scanning and copying O(n) characters (for example `'abcd...' + reversed`).

**Space complexity:** O(n) for the current copy of the text.

**Edge cases:** Three equal letters leave one, since pairs have two characters. The empty text and a text with no pairs are returned as they are. Removing in a different order gives the same final answer.

**Additional test:** `removeAdjacentPairs('abc')` returns `'abc'` (also asserted in the code above).

#### Improved approach: build the answer in an array of kept letters

```js
const assert = require('node:assert/strict');

function removeAdjacentPairs(text) {
  const kept = [];
  for (const character of text) {
    if (kept.length > 0 && kept[kept.length - 1] === character) {
      kept.pop();
    } else {
      kept.push(character);
    }
  }
  return kept.join('');
}

assert.equal(removeAdjacentPairs('abbaca'), 'ca');
assert.equal(removeAdjacentPairs('azxxzy'), 'ay');
assert.equal(removeAdjacentPairs('aaa'), 'a');
assert.equal(removeAdjacentPairs('aaaa'), '');
assert.equal(removeAdjacentPairs(''), '');
assert.equal(removeAdjacentPairs('abc'), 'abc');
console.log('Solution 48 (improved): all tests passed');
```

**Trade-offs:** After removing a pair, the only new neighbours are the last kept letter and the next incoming character, so a single pass is enough: each character is pushed at most once and popped at most once. `pop` and `push` at the end of an array are cheap, so the time is O(n) instead of O(n squared). The cost is an array of up to n characters (O(n) auxiliary space), the same order as the copies in the first version. Trace for `'abbaca'`: `a` (kept: `a`), `b` (`a b`), `b` equals the last kept, pop (`a`), `a` equals the last kept, pop (empty), `c` (`c`), `a` (`c a`), result `'ca'`.

### Solution 49: Crack the Caesar Cipher

```js
const assert = require('node:assert/strict');

function shiftBack(text, shift) {
  let result = '';
  for (const character of text) {
    const code = character.charCodeAt(0);
    if (code >= 97 && code <= 122) {
      result += String.fromCharCode(97 + ((code - 97 - shift + 26) % 26));
    } else {
      result += character;
    }
  }
  return result;
}

function crackCaesar(cipherText, knownWords) {
  let bestShift = 0;
  let bestScore = 0;
  for (let shift = 0; shift < 26; shift += 1) {
    const words = shiftBack(cipherText, shift).split(' ');
    let score = 0;
    for (const word of words) {
      if (knownWords.includes(word)) {
        score += 1;
      }
    }
    if (score > bestScore) {
      bestScore = score;
      bestShift = shift;
    }
  }
  return bestShift;
}

assert.equal(crackCaesar('phhw ph dw wkh sdun', ['the', 'at', 'me', 'park', 'meet']), 3);
assert.equal(crackCaesar('khoor zruog', ['hello', 'world']), 3);
assert.equal(crackCaesar('xyz', ['foo']), 0);
assert.equal(crackCaesar('', ['the']), 0);
assert.equal(crackCaesar('ab', ['ab', 'bc']), 0); // a tie: the smaller shift wins
assert.equal(crackCaesar('uryyb', ['hello']), 13); // additional test
console.log('Solution 49: all tests passed');
```

**Approach:** Brute force over the 26 possible shifts. `shiftBack` undoes a shift: the index is `code - 97`, minus the shift, plus 26 so that it cannot be negative, then `% 26`. Each decrypted candidate is split into words and scored by how many words are in the known list. The best score wins, and because a later shift replaces the best only when its score is **strictly greater**, ties keep the smallest shift. With no matches at all the score stays 0 and the answer stays 0.

**Dry run (call `crackCaesar('phhw ph dw wkh sdun', ['the', 'at', 'me', 'park', 'meet'])`):**

| `shift` | Decrypted text | `score` | `bestShift` after |
|---|---|---|---|
| 0 | `'phhw ph dw wkh sdun'` | 0 | 0 (score 0 is not greater than 0) |
| 1 | `'oggv og cv vjg rctm'` | 0 | 0 |
| 2 | `'nffu nf bu uif qbsl'` | 0 | 0 |
| 3 | `'meet me at the park'` | 5 | 3 |
| 4 to 25 | other gibberish | 0 (or fewer than 5) | 3 |

**Time complexity:** O(26 * (n + w * k)) for a cipher text of n characters and w words, with k known words: each of the 26 shifts decrypts the text and checks each word with `includes` (which scans the k known words). Treating 26 as a constant, that is O(n + w * k).

**Space complexity:** O(n) auxiliary for each decrypted candidate and its array of words.

**Edge cases:** Empty cipher text scores 0 for every shift, so the answer is 0. Ties go to the smallest shift. A cipher text whose words are known under no shift also gives 0, which cannot be told apart from a genuine shift of 0: a real tool would report "not found" separately.

**Additional test:** `crackCaesar('uryyb', ['hello'])` returns `13`, because shifting back by 13 turns `'uryyb'` into `'hello'` (also asserted in the code above).

### Solution 50: Make a Safe Username

```js
const assert = require('node:assert/strict');

function makeUsername(fullName) {
  let result = '';
  let separatorPending = false;
  for (const character of fullName) {
    const code = character.charCodeAt(0);
    let kept = '';
    if ((code >= 97 && code <= 122) || (code >= 48 && code <= 57)) {
      kept = character;
    } else if (code >= 65 && code <= 90) {
      kept = String.fromCharCode(code + 32);
    }

    if (kept !== '') {
      if (separatorPending && result !== '') {
        result += '_';
      }
      separatorPending = false;
      result += kept;
    } else if (character === ' ' || character === '-' || character === '_' || character === '.') {
      separatorPending = true;
    }
  }

  let cut = result.slice(0, 12);
  if (cut.endsWith('_')) {
    cut = cut.slice(0, -1);
  }
  return cut;
}

assert.equal(makeUsername('  Maya  Rao-Patel! '), 'maya_rao_pat');
assert.equal(makeUsername('José García'), 'jos_garca');
assert.equal(makeUsername('---'), '');
assert.equal(makeUsername('A.B-9!'), 'a_b_9');
assert.equal(makeUsername(''), '');
assert.equal(makeUsername('abcdefghijk lmn'), 'abcdefghijk'); // additional test: the cut leaves an underscore, which is removed
console.log('Solution 50: all tests passed');
```

**Approach:** Each character is classified by code. Letters and digits are "kept" (capitals lowered by adding 32). A separator does not write anything: it only raises `separatorPending`. When the next kept character arrives, an underscore is written first **if** a separator is pending and something has been written already, which collapses runs of separators into one underscore and prevents a leading underscore. A trailing underscore cannot appear because separators write nothing by themselves. Dropped characters change nothing, not even the flag. Finally the result is cut to 12 characters, and only that cut can leave a trailing underscore, so that is the only place it is removed.

**Dry run (call `makeUsername('A.B-9!')`):**

| Step | `character` | Class | `separatorPending` | `result` after |
|---|---|---|---|---|
| 1 | `'A'` | kept as `'a'` | false | `'a'` |
| 2 | `'.'` | separator | true | `'a'` |
| 3 | `'B'` | kept as `'b'`, writes `'_'` first | false | `'a_b'` |
| 4 | `'-'` | separator | true | `'a_b'` |
| 5 | `'9'` | kept, writes `'_'` first | false | `'a_b_9'` |
| 6 | `'!'` | dropped | false | `'a_b_9'` |

The result has 5 characters, so the cut changes nothing.

**Time complexity:** O(n) for n characters, one pass plus one cut.

**Space complexity:** O(n) for the result before the cut; the returned text has at most 12 characters.

**Edge cases:** A name of only separators or dropped characters gives `''`. Leading and trailing separators never produce underscores. Accented letters vanish rather than act as separators, so `'José García'` becomes `'jos_garca'`, which is the rule as stated.

**Additional test:** `makeUsername('abcdefghijk lmn')` cleans to `'abcdefghijk_lmn'`, whose first 12 characters end with an underscore, so the final result is `'abcdefghijk'` (also asserted in the code above).

