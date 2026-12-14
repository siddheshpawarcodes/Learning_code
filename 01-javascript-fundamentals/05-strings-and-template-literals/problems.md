# Strings and Template Literals: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 1** · **Level 0**
> **Prerequisites:** [Operators](../04-operators/lesson.md) and the lessons before it (read the [lesson](./lesson.md) first)
> **Run your code with:** `node your-file.js`

## Learning objectives

After these 50 problems you will be able to:

- Write strings with single quotes, double quotes and backticks, and use the escapes `\'`, `\"`, `\\`, `\n` and `\t`.
- Build text from values with **template literals** and `${ }` holes, including holes that contain expressions and method calls.
- Read a string by **length** and **index**, and cut it with `slice` using the cut-mark picture (`end` excluded, negatives count from the right).
- Search with `indexOf`, `lastIndexOf`, `includes`, `startsWith` and `endsWith`, and handle the `-1` answer correctly.
- Make changed copies with `toUpperCase`, `toLowerCase`, `trim`, `repeat`, `padStart`, `padEnd`, `replace` and `replaceAll`, and always keep or return the new string.
- Explain why strings are **immutable**, and spot the bugs that come from forgetting it.
- Compare strings ignoring case, in dictionary order, and as numbers kept in text.
- Combine these tools into small algorithms (rotation, palindromes, counting without a loop, formatting) using only strings, numbers and booleans.

## The concept in brief

A **string** is a row of characters numbered from 0. You write it between quotes, and a backslash **escape** such as `\n` types a character that is awkward to type. A **template literal** (backticks) fills `${ }` holes with the results of expressions. Reading tools (`length`, `[i]`, `slice`, `indexOf`, `includes`) look inside a string without changing it. Strings are **immutable**: every tool that seems to change text returns a **new string**, and you must store or return it. The [lesson](./lesson.md) explains each idea from the beginning.

## Syntax and important rules

```text
'text'  "text"  `text ${expression}`      string literals; only backticks have ${ } holes
\'  \"  \\  \n  \t                        escapes: quote, quote, backslash, new line, tab
text.length                               number of characters
text[i]   text.at(-1)                     one character (undefined if none) / counted from the end
text.slice(start, end)                    pieces: end is excluded; negative counts from the right
text.indexOf(part)  text.lastIndexOf(part)    position, or -1 when not found
text.includes(part)  .startsWith(part)  .endsWith(part)    true or false
text.toUpperCase()  .toLowerCase()  .trim()   new strings
text.repeat(n)  .padStart(n, fill)  .padEnd(n, fill)      new strings (n is the final length for pad)
text.replace(a, b)  text.replaceAll(a, b)     first match / every match
a === b    a < b                          same characters (case matters) / dictionary order
```

**The practice template.** Every problem gives you a function with a `TODO` body. The template, `return` and `assert.equal` are explained in [Values and variables, section C9](../01-values-and-variables/lesson.md#c9-the-practice-template-a-fill-in-the-blank-box). Keep the first line exactly as given and write your lines between the curly braces. Save the function in a file, add `const assert = require('node:assert/strict');` at the top, and write one `assert.equal(...)` line per example.

**Seeing invisible characters.** A test compares every character, including spaces and line breaks. When a check fails, print the result inside square brackets so that stray spaces become visible: ``console.log(`[${result}]`);``.

**What you will not need.** Every problem here returns a string, a number or a boolean. You do not need `if`, loops, arrays or objects (they come in later lessons), and the problems are designed so that the string tools alone solve them.

## Worked examples

### Worked Example 1: Format a Phone Number

**Restate the task.** A form stores a phone number as ten digits with nothing else, such as `5551234567`. Write `formatPhone` so that it returns the number as `(555) 123-4567`.

**Inputs and output.** Input: `digits`, a string of exactly 10 digits. Output: a string of 14 characters.

**Solve it by hand first.** Write the positions above the digits:

```text
digit:     5 5 5 1 2 3 4 5 6 7
position:  0 1 2 3 4 5 6 7 8 9
```

The first three characters are the area code, the next three are the prefix, and the last four are the line number. With cut marks, the area code lies between marks 0 and 3, the prefix between 3 and 6, and the line number between mark 6 and the end. Then we place `(`, `)`, a space and `-` around the pieces.

**Plan in pseudocode.**

```text
areaCode   = characters from mark 0 to mark 3
prefix     = characters from mark 3 to mark 6
lineNumber = characters from mark 6 to the end
return "(" + areaCode + ") " + prefix + "-" + lineNumber
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function formatPhone(digits) {
  const areaCode = digits.slice(0, 3);
  const prefix = digits.slice(3, 6);
  const lineNumber = digits.slice(6);
  return `(${areaCode}) ${prefix}-${lineNumber}`;
}

assert.equal(formatPhone('5551234567'), '(555) 123-4567');
assert.equal(formatPhone('0000000000'), '(000) 000-0000');
assert.equal(formatPhone('1234567890'), '(123) 456-7890');
console.log(formatPhone('5551234567'));
```

```output
(555) 123-4567
```

**Trace of the first call.**

| Step | Line | `areaCode` | `prefix` | `lineNumber` |
|---|---|---|---|---|
| 1 | call `formatPhone('5551234567')` | (none) | (none) | (none) |
| 2 | `digits.slice(0, 3)` keeps positions 0, 1, 2 | `'555'` | (none) | (none) |
| 3 | `digits.slice(3, 6)` keeps positions 3, 4, 5 | `'555'` | `'123'` | (none) |
| 4 | `digits.slice(6)` keeps positions 6 to 9 | `'555'` | `'123'` | `'4567'` |
| 5 | the template fills three holes and returns | | | |

**Why this shape?** The three `slice` calls give each piece a name, so the final template reads like the phone number itself.

### Worked Example 2: Tidy a Username

**Restate the task.** A sign-up form gives text such as `'  Maya Rao '`. A username must have no spaces at the ends, only small letters, and an underscore in place of the one space between the words. Write `tidyUsername`.

**Inputs and output.** Input: `rawName`, text with at most one space between words. Output: the tidy username.

**Solve it by hand first.** `'  Maya Rao '` becomes `'Maya Rao'` after trimming, `'maya rao'` after lower-casing, and `'maya_rao'` after swapping the space. **The order matters.** If we replace spaces first, the spaces at the ends also become underscores, and `trim` has nothing left to remove:

```js
const raw = '  Maya Rao ';
console.log(raw.replaceAll(' ', '_').trim().toLowerCase());
console.log(raw.trim().replaceAll(' ', '_').toLowerCase());
```

```output
__maya_rao_
maya_rao
```

**Plan in pseudocode.**

```text
trimmed = rawName without spaces at both ends
lower   = trimmed in small letters
return lower with every space replaced by "_"
```

**Code and test.**

```js
const assert = require('node:assert/strict');

function tidyUsername(rawName) {
  const trimmed = rawName.trim();
  const lower = trimmed.toLowerCase();
  const username = lower.replaceAll(' ', '_');
  return username;
}

assert.equal(tidyUsername('  Maya Rao '), 'maya_rao');
assert.equal(tidyUsername('ANA'), 'ana');
assert.equal(tidyUsername(''), '');
console.log(tidyUsername('  Maya Rao '));
```

```output
maya_rao
```

**Trace of the first call** (square brackets only mark where the text starts and ends).

| Step | Line | Value afterwards |
|---|---|---|
| 1 | call with `rawName` | `[  Maya Rao ]` |
| 2 | `rawName.trim()` | `[Maya Rao]` |
| 3 | `trimmed.toLowerCase()` | `[maya rao]` |
| 4 | `lower.replaceAll(' ', '_')` | `[maya_rao]` |
| 5 | `return username;` | `maya_rao` |

**Why this shape?** Each method returns a **new** string, and `rawName` itself never changes. Three named boxes make the order visible. The same logic fits in one chain, `rawName.trim().toLowerCase().replaceAll(' ', '_')`, once you can read chains comfortably.

## How to use this file

1. **Read the lesson first** ([lesson.md](./lesson.md)), especially sections C5 to C7 and G.
2. **Do the problems in order.** Problems 01 to 10 teach one idea each, and later problems reuse them.
3. **For every problem:**
   - Read the description and work the example **by hand** first. Write the positions above the letters whenever `slice` or `indexOf` is involved.
   - Copy the starter code into a new file (for example `problem-01.js`), add the `assert` line at the top, and write one `assert.equal(...)` line per example.
   - Write your code between the curly braces, run it, and read any error from the top.
   - Stuck? Open **Hint 1** only. Still stuck? **Hint 2**. The third hint gives the idea but never the finished code.
   - Only after a passing version (or an honest attempt) open the matching solution, compare it with yours, and read the dry run.
4. **Tick the Practice status boxes** as you go: "attempted" and "solved without hints".
5. **Nothing here prints.** Every function returns its answer, so the checks are plain `assert.equal` lines. Use `console.log` only to look at your own work.
6. **Spaces count.** `'Maya '` and `'Maya'` are different strings, and an `AssertionError` shows both values. Check the quotes first when a test fails.

Suggested pace: 5 to 10 problems per sitting. After problems 10, 20, 30 and 40, re-read section G of the lesson.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Escape the Apostrophe | Beginner | `\'` inside a single-quoted string |
| 2 | Quote Marks Inside Text | Beginner | double quote characters inside text |
| 3 | Start a New Line | Beginner | the `\n` escape |
| 4 | Backslash in a Path | Beginner | the `\\` escape |
| 5 | Fill the Blanks with Backticks | Beginner | template literal with `${ }` |
| 6 | Calculate Inside the Braces | Beginner | an expression inside `${ }` |
| 7 | How Many Characters | Beginner | `.length` |
| 8 | Pick the First Letter | Beginner | index 0 |
| 9 | Pick the Last Letter | Beginner | the last index is `length - 1` |
| 10 | Shout It | Beginner | `toUpperCase()` returns a new string |
| 11 | Trim the Spaces | Beginner | `trim()` |
| 12 | Take the First Three | Beginner | `slice(start, end)` |
| 13 | Drop the First Letter | Beginner | `slice(start)` |
| 14 | Take the Last Four | Beginner | `slice` with a negative number |
| 15 | A Label on Two Lines | Beginner | a template literal that spans lines |
| 16 | Does It Contain | Beginner | `includes` |
| 17 | Does It Start With | Beginner | `startsWith` |
| 18 | Does It End With | Beginner | `endsWith` |
| 19 | Where Is the At Sign | Beginner | `indexOf` and the `-1` answer |
| 20 | Repeat Yourself | Beginner | `repeat` |
| 21 | Pad with Zeros | Basic | `String(n)` and `padStart` |
| 22 | Dotted Menu Line | Basic | `padEnd` with a fill character, and `padStart` |
| 23 | Replace the First Match | Basic | `replace` changes only the first match |
| 24 | Fix the Single Replace | Basic | `replace` versus `replaceAll` |
| 25 | Fix the Ignored Results | Basic | immutability: keep each new string |
| 26 | Fix the Frozen Letter | Basic | a letter cannot be assigned; build a new string |
| 27 | Compare Ignoring Capitals | Basic | lower-case both sides, then `===` |
| 28 | Dictionary Order | Basic | `<` on strings, and the capital-letter trap |
| 29 | Text Is Not a Number | Basic | text order versus numeric order |
| 30 | Capitalize a Word | Basic | index, `slice` and case methods together |
| 31 | Plus Reads Left to Right | Intermediate | compare `+` joining with a template |
| 32 | Safe Letter Lookup | Intermediate | `charAt` gives `''`, `[ ]` gives `undefined` |
| 33 | Slice or Substring | Intermediate | where `slice` and `substring` disagree |
| 34 | Mask the Card Number | Intermediate | `slice(-4)` with `padStart` |
| 35 | Reorder a Date | Intermediate | several `slice` pieces and a template |
| 36 | Remove a Range | Intermediate | delete by joining two slices |
| 37 | File Extension | Intermediate | `lastIndexOf` and `slice` |
| 38 | Insert at a Position | Intermediate | insert by joining two slices around new text |
| 39 | Between Brackets | Intermediate | two `indexOf` calls and `slice` |
| 40 | Second Occurrence | Intermediate | `indexOf` with a starting position |
| 41 | Rotate Left | Medium | rotate with two slices and `%` |
| 42 | Is It a Rotation | Medium | doubling a string and `includes` |
| 43 | Count a Letter Without a Loop | Medium | length before and after `replaceAll` |
| 44 | Count a Substring | Medium | the same trick, divided by the part's length |
| 45 | Five-Letter Palindrome | Medium | comparing positions from both ends |
| 46 | Middle of a String | Medium | one formula for odd and even lengths |
| 47 | Doubled Text | Medium | halves of a string compared |
| 48 | Center the Text | Medium | computed left padding, then `padEnd` |
| 49 | Format a Duration | Medium | `Math.floor`, `%`, `padStart` and a template |
| 50 | Boxed Title | Medium | `repeat`, `length`, template and `\n` combined |

## Problems

### Problem 01: Escape the Apostrophe

- **Difficulty:** Beginner
- **Concepts:** string literal, escape `\'`
- **Problem description:** Fill in `getReminder` so that it returns the text `Don't forget your umbrella.` In a single-quoted string an apostrophe looks like the closing quote, so JavaScript would think the text ended early. A backslash directly in front of the apostrophe (an **escape**) says "this one is part of the text". Use single quotes and one escape.
- **Input:** none.
- **Output:** the string `Don't forget your umbrella.`, which has 27 characters.
- **Constraints:** no inputs; use single quotes and a backslash escape.
- **Example:**

  ```text
  Input:  getReminder()
  Output: Don't forget your umbrella.
  Input:  getReminder().length
  Output: 27
  ```

- **Explanation:** The backslash is typed in the code, but it is not part of the text: `\'` produces one apostrophe. That is why the length is 27 and not 28.
- **Hints:**
  - **Hint 1:** Which character ends a single-quoted string? Where does your text contain it?
  - **Hint 2:** Put a backslash directly before the apostrophe that belongs to the text.
  - **Hint 3:** `return`, an opening single quote, `Don`, a backslash and an apostrophe, `t forget your umbrella.`, a closing single quote, then a semicolon.
- **Starter code:**

  ```js
  function getReminder() {
    // TODO: return Don't forget your umbrella. using a backslash escape
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Quote Marks Inside Text

- **Difficulty:** Beginner
- **Concepts:** double quote character inside a string, joining strings with `+`
- **Problem description:** Newspapers put spoken words in quotation marks. Fill in `quoteWord` so that it returns the word with a double quote character before it and another after it. Inside a single-quoted string a double quote needs no escape, so `'"'` is a string holding one double quote character.
- **Input:** `word`, a string (it may be empty).
- **Output:** the word wrapped in double quotes, a string that is two characters longer than `word`.
- **Constraints:** the input is always a string; do not change the word itself.
- **Example:**

  ```text
  Input:  quoteWord('hi')
  Output: "hi"
  Input:  quoteWord('')
  Output: ""
  ```

- **Explanation:** For `'hi'` the three pieces `"`, `hi` and `"` join into a four-character text. For the empty word the two marks sit side by side.
- **Hints:**
  - **Hint 1:** Which quote kind can hold a double quote character without any escape?
  - **Hint 2:** The mark is a string of its own, so it can be stored in a `const` box and used twice.
  - **Hint 3:** `return` the mark, then `+`, then `word`, then `+`, then the mark again.
- **Starter code:**

  ```js
  function quoteWord(word) {
    // TODO: return the word with a double quote character on each side
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Start a New Line

- **Difficulty:** Beginner
- **Concepts:** escape `\n`, joining strings
- **Problem description:** The escape `\n` produces a **new line**: the text continues on the next line when printed. Fill in `twoLineNote` so that it returns the first line, a line break, and the second line, all as one string. A new line is one character, even though you type two keys for it.
- **Input:** `first` and `second`, strings (either may be empty).
- **Output:** one string: `first`, then a new line character, then `second`.
- **Constraints:** do not add spaces or any other characters.
- **Example:**

  ```text
  Input:  twoLineNote('Hello', 'Maya')
  Output: 'Hello\nMaya'    (printed, it shows as two lines)
  Input:  twoLineNote('', '')
  Output: '\n'             (one character: just the line break)
  ```

- **Explanation:** The result has `5 + 1 + 4 = 10` characters. The middle one is the line break. With two empty lines only the line break remains, so its length is 1.
- **Hints:**
  - **Hint 1:** The line break is a string too. How do you write it in quotes?
  - **Hint 2:** Inside a quoted string, `\n` is the escape for a new line.
  - **Hint 3:** Join `first`, the string `'\n'` and `second` with `+`.
- **Starter code:**

  ```js
  function twoLineNote(first, second) {
    // TODO: return first, then a new line, then second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Backslash in a Path

- **Difficulty:** Beginner
- **Concepts:** escape `\\`, joining strings
- **Problem description:** Windows writes file paths with backslashes, such as `C:\Users\Maya`. But a backslash in JavaScript text means "an escape follows", so a real backslash must be written as **two** backslashes, `\\`. Fill in `userFolder` so that it returns the path `C:\Users\` followed by the given user name.
- **Input:** `userName`, a string such as `'Maya'`.
- **Output:** the string `C:\Users\` followed directly by `userName`. The backslashes in the result are single characters.
- **Constraints:** the input is a non-empty string without backslashes.
- **Example:**

  ```text
  Input:  userFolder('Maya')
  Output: C:\Users\Maya        (13 characters)
  Input:  userFolder('li')
  Output: C:\Users\li
  ```

- **Explanation:** The fixed part `C:\Users\` has 9 characters and `Maya` has 4. In the code each of its two backslashes is typed twice, but each pair makes one character.
- **Hints:**
  - **Hint 1:** What would `'\U'` mean to JavaScript? A single backslash starts an escape.
  - **Hint 2:** To get one backslash into the text, type two.
  - **Hint 3:** The fixed piece is `C:`, two typed backslashes, `Users`, two typed backslashes. Join the user name after it with `+`.
- **Starter code:**

  ```js
  function userFolder(userName) {
    // TODO: return C:\Users\ followed by userName (remember to double each backslash)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Fill the Blanks with Backticks

- **Difficulty:** Beginner
- **Concepts:** template literal, `${ }` holes
- **Problem description:** A hotel prints `Welcome, Maya! Your room is 204.` on every key card. Fill in `welcomeMessage` so that it builds that sentence with a **template literal**: text between backticks, with `${name}` and `${room}` where the values belong. A template literal is a form letter with blanks that JavaScript fills in.
- **Input:** `name`, a string, and `room`, a number.
- **Output:** the sentence `Welcome, ` + name + `! Your room is ` + room + `.`
- **Constraints:** use backticks, not `+`; the name may be empty.
- **Example:**

  ```text
  Input:  welcomeMessage('Maya', 204)
  Output: Welcome, Maya! Your room is 204.
  Input:  welcomeMessage('', 0)
  Output: Welcome, ! Your room is 0.
  ```

- **Explanation:** Each hole is replaced by the value of the box inside it. An empty name leaves nothing between the comma-space and the exclamation mark.
- **Hints:**
  - **Hint 1:** The outer marks of the text must be backticks (the key left of `1` on many keyboards).
  - **Hint 2:** A hole is written `${` + a box name + `}`.
  - **Hint 3:** Write the sentence once, with fixed words as they are and the two boxes inside holes.
- **Starter code:**

  ```js
  function welcomeMessage(name, room) {
    // TODO: return the welcome sentence using a template literal
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Calculate Inside the Braces

- **Difficulty:** Beginner
- **Concepts:** expression inside `${ }`, template literal
- **Problem description:** A hole in a template literal can hold any **expression**, not only a box name, and JavaScript works it out before inserting the answer. Fill in `areaSentence` so that it returns a sentence such as `A 3 by 4 rectangle has area 12.` Work out the area **inside the third hole**, without a separate box.
- **Input:** `width` and `height`, numbers (decimals allowed).
- **Output:** the string `A ` + width + ` by ` + height + ` rectangle has area ` + (width times height) + `.`
- **Constraints:** `0 <= width <= 1000` and `0 <= height <= 1000`; use only values that a computer stores exactly (whole numbers, halves, quarters).
- **Example:**

  ```text
  Input:  areaSentence(3, 4)
  Output: A 3 by 4 rectangle has area 12.
  Input:  areaSentence(2.5, 2)
  Output: A 2.5 by 2 rectangle has area 5.
  ```

- **Explanation:** In the first example the first two holes insert `3` and `4`. The third hole holds `width * height`, which JavaScript works out to `12` and inserts as text.
- **Hints:**
  - **Hint 1:** How many holes does the sentence need? Count the values that change.
  - **Hint 2:** Anything you could write after `return` can be written between `${` and `}`.
  - **Hint 3:** The third hole is `${width * height}`.
- **Starter code:**

  ```js
  function areaSentence(width, height) {
    // TODO: return the sentence, working out the area inside a hole
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: How Many Characters

- **Difficulty:** Beginner
- **Concepts:** `length`
- **Problem description:** A text box on a web page allows only a certain number of characters, so the page needs to count them. Fill in `charCount` so that it returns how many characters the text contains. Every character counts: letters, digits, punctuation and spaces. `length` is a **property**, so it is written with a dot and **no** parentheses.
- **Input:** `text`, a string (it may be empty).
- **Output:** the number of characters, a whole number.
- **Constraints:** the text contains plain characters only (no emoji).
- **Example:**

  ```text
  Input:  charCount('Maya')
  Output: 4
  Input:  charCount('a b')
  Output: 3
  Input:  charCount('')
  Output: 0
  ```

- **Explanation:** `'a b'` holds `a`, a space and `b`, so the length is 3. The empty string holds nothing, so its length is 0.
- **Hints:**
  - **Hint 1:** Strings come with built-in information about themselves. One piece is how many characters they hold.
  - **Hint 2:** The property is spelled `length`.
  - **Hint 3:** `return`, the input name, a dot, `length`, a semicolon. No parentheses.
- **Starter code:**

  ```js
  function charCount(text) {
    // TODO: return the number of characters in text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Pick the First Letter

- **Difficulty:** Beginner
- **Concepts:** index, `text[0]`
- **Problem description:** Every character in a string has a position called its **index**, and the first index is `0`. Writing the index in square brackets after a string reads that one character: `'Maya'[1]` is `'a'`. Fill in `firstLetter` so that it returns the first character of the text. The answer is a one-character string.
- **Input:** `text`, a non-empty string.
- **Output:** the character at index 0, as a string.
- **Constraints:** the input is never empty. The first character can be a letter, a digit or a space.
- **Example:**

  ```text
  Input:  firstLetter('Maya')
  Output: M
  Input:  firstLetter(' hi')
  Output:  (a single space)
  ```

- **Explanation:** For `'Maya'` the characters sit at indexes 0, 1, 2 and 3, and index 0 holds `M`. In `' hi'` index 0 is a space, which is a real character.
- **Hints:**
  - **Hint 1:** Which index does the first character have?
  - **Hint 2:** Put the index in square brackets right after the name of the box.
  - **Hint 3:** `return text[...]` with the first index inside the brackets.
- **Starter code:**

  ```js
  function firstLetter(text) {
    // TODO: return the character at index 0
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Pick the Last Letter

- **Difficulty:** Beginner
- **Concepts:** `length - 1`, last index
- **Problem description:** The last character does not have a fixed index: it depends on how long the text is. A text of length 4 has indexes 0, 1, 2, 3, so the last index is always **one less than the length**. Fill in `lastLetter` so that it returns the last character, using an expression inside the square brackets.
- **Input:** `text`, a non-empty string.
- **Output:** the last character, as a one-character string.
- **Constraints:** the input is never empty.
- **Example:**

  ```text
  Input:  lastLetter('Maya')
  Output: a
  Input:  lastLetter('x')
  Output: x
  ```

- **Explanation:** `'Maya'` has length 4, so the last index is `4 - 1 = 3`, which holds `a`. For `'x'` the length is 1 and the last index is 0, so the first and last character are the same.
- **Hints:**
  - **Hint 1:** Write the indexes of `'Maya'` above its letters. Which is the last one, and how does it relate to the length?
  - **Hint 2:** The square brackets accept any expression that works out to a number.
  - **Hint 3:** The index is `text.length - 1`.
- **Starter code:**

  ```js
  function lastLetter(text) {
    // TODO: return the character at the last index
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Shout It

- **Difficulty:** Beginner
- **Concepts:** `toUpperCase()`, joining strings, a method returns a new string
- **Problem description:** Fill in `shout` so that it returns the text in capital letters followed by one exclamation mark. `text.toUpperCase()` returns a **new** string with every letter in capitals. The original string is not changed (strings never change), so you use the returned value. Characters that are not letters, such as digits and spaces, stay as they are.
- **Input:** `text`, a string (it may be empty).
- **Output:** the capitals version of `text` with `!` added at the end.
- **Constraints:** the text contains plain characters only.
- **Example:**

  ```text
  Input:  shout('hello')
  Output: HELLO!
  Input:  shout('')
  Output: !
  ```

- **Explanation:** `'hello'` becomes `'HELLO'`, and joining `'!'` gives `HELLO!`. For the empty string, `toUpperCase()` returns an empty string, so only the exclamation mark is left.
- **Hints:**
  - **Hint 1:** Methods are called with a dot after the string and parentheses after the name.
  - **Hint 2:** The method for capitals is spelled `toUpperCase`.
  - **Hint 3:** `return` the result of the method, then `+ '!'`.
- **Starter code:**

  ```js
  function shout(text) {
    // TODO: return text in capital letters followed by !
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Trim the Spaces

- **Difficulty:** Beginner
- **Concepts:** `trim()`
- **Problem description:** People often type extra spaces before or after their name without noticing. Fill in `cleanName` so that it removes the spaces (and tabs and line breaks) at **both ends** of the text and returns the result. `trim()` never touches spaces **between** words, and it returns a new string.
- **Input:** `rawName`, a string that may have spaces at either end.
- **Output:** the same text without leading or trailing whitespace.
- **Constraints:** the input is a string; it may contain only spaces, in which case the answer is the empty string.
- **Example:**

  ```text
  Input:  cleanName('  Maya  ')
  Output: Maya
  Input:  cleanName(' Maya Rao ')
  Output: Maya Rao
  Input:  cleanName('   ')
  Output: (the empty string)
  ```

- **Explanation:** The two spaces on each side of `Maya` are removed. The space inside `Maya Rao` stays because it is not at an end. A text made only of spaces has nothing left once they are removed.
- **Hints:**
  - **Hint 1:** There is a built-in method whose whole job is removing spaces at the ends.
  - **Hint 2:** Its name is `trim`, and it takes no inputs.
  - **Hint 3:** `return` the result of calling `trim()` on the input.
- **Starter code:**

  ```js
  function cleanName(rawName) {
    // TODO: return rawName without spaces at the start and the end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Take the First Three

- **Difficulty:** Beginner
- **Concepts:** `slice(start, end)`
- **Problem description:** Product codes begin with a three-letter category, such as `pla` in `planet`. Fill in `firstThree` so that it returns the first three characters. Use `text.slice(start, end)`, which keeps the characters from the cut mark `start` up to, but **not including**, the cut mark `end`. A text shorter than three characters is returned whole.
- **Input:** `text`, a string (it may be shorter than three characters).
- **Output:** a string of at most three characters.
- **Constraints:** none beyond the input being a string.
- **Example:**

  ```text
  Input:  firstThree('planet')
  Output: pla
  Input:  firstThree('ab')
  Output: ab
  ```

- **Explanation:** In `'planet'` the cut marks are 0 before `p`, 1 before `l`, 2 before `a` and 3 before `n`. Cutting between marks 0 and 3 keeps `pla`. For `'ab'` there is nothing beyond the end, so `slice` stops there.
- **Hints:**
  - **Hint 1:** Draw the cut marks between the letters, starting with 0 before the first letter.
  - **Hint 2:** `slice` takes two numbers: where to start and where to stop (not included).
  - **Hint 3:** Start at 0 and stop at 3.
- **Starter code:**

  ```js
  function firstThree(text) {
    // TODO: return the first three characters of text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Drop the First Letter

- **Difficulty:** Beginner
- **Concepts:** `slice(start)` with one number
- **Problem description:** Fill in `withoutFirstLetter` so that it returns the text with its first character removed. When you give `slice` only **one** number, it keeps everything from that cut mark to the **end** of the text. The result is a new string; the original is untouched.
- **Input:** `text`, a string (it may be empty).
- **Output:** every character of `text` except the first.
- **Constraints:** none beyond the input being a string.
- **Example:**

  ```text
  Input:  withoutFirstLetter('planet')
  Output: lanet
  Input:  withoutFirstLetter('a')
  Output: (the empty string)
  ```

- **Explanation:** Cutting at mark 1 and running to the end of `'planet'` gives `lanet`. In `'a'` the only character sits before mark 1, so nothing is left.
- **Hints:**
  - **Hint 1:** Which cut mark lies just after the first letter?
  - **Hint 2:** `slice` works with just a start number.
  - **Hint 3:** `text.slice(1)`.
- **Starter code:**

  ```js
  function withoutFirstLetter(text) {
    // TODO: return text without its first character
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: Take the Last Four

- **Difficulty:** Beginner
- **Concepts:** `slice` with a negative number
- **Problem description:** Receipts show only the last four digits of a card number. Fill in `lastFour` so that it returns the last four characters of the text. A **negative** number in `slice` counts cut marks from the **right** end: `-1` is the mark just before the last character, `-4` is the mark four characters from the end. If the text has fewer than four characters, `slice` keeps all of it.
- **Input:** `text`, a string (it may be shorter than four characters).
- **Output:** the last four characters, or the whole text when it is shorter.
- **Constraints:** none beyond the input being a string.
- **Example:**

  ```text
  Input:  lastFour('1234567890')
  Output: 7890
  Input:  lastFour('abc')
  Output: abc
  ```

- **Explanation:** In `'1234567890'` (length 10) the mark `-4` is the same as `10 - 4 = 6`, so `slice(-4)` keeps positions 6 to 9. For `'abc'` the mark would be before the start, so `slice` keeps everything.
- **Hints:**
  - **Hint 1:** Counting from the right avoids working out the length.
  - **Hint 2:** Give `slice` one negative number.
  - **Hint 3:** `text.slice(-4)`.
- **Starter code:**

  ```js
  function lastFour(text) {
    // TODO: return the last four characters of text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: A Label on Two Lines

- **Difficulty:** Beginner
- **Concepts:** template literal that spans several lines
- **Problem description:** A template literal can continue on the next line, and the line break you type becomes part of the string. Fill in `makeLabel` so that it returns two lines: `Name: ` plus the name, then `Room: ` plus the room. Press Enter inside the backticks instead of typing `\n`, and start the second line at the left edge, because every space inside a template literal is kept.
- **Input:** `name`, a string, and `room`, a number.
- **Output:** a string with one line break between the two lines.
- **Constraints:** no spaces before `Room` and no spaces at the end of the first line.
- **Example:**

  ```text
  Input:  makeLabel('Maya', 4)
  Output: 'Name: Maya\nRoom: 4'     (18 characters)
  Input:  makeLabel('Li', 12)
  Output: 'Name: Li\nRoom: 12'
  ```

- **Explanation:** The first line is `Name: Maya` (10 characters), then one line break (1), then `Room: 4` (7).
- **Hints:**
  - **Hint 1:** Start the string with a backtick and leave it open until the second line ends.
  - **Hint 2:** The two fixed labels each get a `${ }` hole after them.
  - **Hint 3:** Write `Name: ${name}`, press Enter, write `Room: ${room}` at the left edge, then close the backtick.
- **Starter code:**

  ```js
  function makeLabel(name, room) {
    // TODO: return a template literal that spans two lines
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Does It Contain

- **Difficulty:** Beginner
- **Concepts:** `includes`, boolean result, case sensitivity
- **Problem description:** A shop highlights messages that mention a sale. Fill in `mentionsSale` so that it returns `true` when the message contains the text `sale` anywhere, and `false` otherwise. `text.includes(part)` answers with a boolean. It looks at the exact characters, so capital letters matter, and it also finds `sale` inside a longer word.
- **Input:** `message`, a string.
- **Output:** `true` or `false`.
- **Constraints:** only the lowercase text `sale` counts.
- **Example:**

  ```text
  Input:  mentionsSale('Big sale today')
  Output: true
  Input:  mentionsSale('Big Sale today')
  Output: false
  Input:  mentionsSale('wholesale prices')
  Output: true
  ```

- **Explanation:** The second message has a capital `S`, which is a different character from `s`, so there is no match. The third message contains the letters `s`, `a`, `l`, `e` in a row inside `wholesale`, and `includes` does not care that it is part of a longer word.
- **Hints:**
  - **Hint 1:** You need a yes or no answer about whether one text is inside another.
  - **Hint 2:** The method is `includes`, and the piece you look for goes in the parentheses.
  - **Hint 3:** `return message.includes(...)` with the quoted text `sale` inside.
- **Starter code:**

  ```js
  function mentionsSale(message) {
    // TODO: return true when message contains the text sale
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Does It Start With

- **Difficulty:** Beginner
- **Concepts:** `startsWith`
- **Problem description:** Browsers show a padlock for web addresses that begin with `https://`. Fill in `isSecureUrl` so that it returns `true` only when the address **starts** with exactly that text. `text.startsWith(part)` checks the beginning of the string and nowhere else.
- **Input:** `url`, a string.
- **Output:** `true` or `false`.
- **Constraints:** the check is case-sensitive; only the beginning matters.
- **Example:**

  ```text
  Input:  isSecureUrl('https://example.com')
  Output: true
  Input:  isSecureUrl('http://example.com')
  Output: false
  Input:  isSecureUrl('see https://example.com')
  Output: false
  ```

- **Explanation:** The first address begins with `https://`. The second begins with `http://`, which is a different text. The third contains `https://`, but not at the start, so `startsWith` says `false` (where `includes` would say `true`).
- **Hints:**
  - **Hint 1:** Which part of the text do you need to look at?
  - **Hint 2:** There is a method for exactly this check. Its name starts with "starts".
  - **Hint 3:** `url.startsWith(...)` with the quoted prefix `https://` inside the parentheses.
- **Starter code:**

  ```js
  function isSecureUrl(url) {
    // TODO: return true when url starts with https://
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Does It End With

- **Difficulty:** Beginner
- **Concepts:** `endsWith`
- **Problem description:** An image upload form accepts only PNG files. Fill in `isPngFile` so that it returns `true` when the file name **ends** with `.png` and `false` otherwise. `text.endsWith(part)` looks at the end of the string only. Searching is case-sensitive, so `PHOTO.PNG` does not count in this problem.
- **Input:** `fileName`, a string.
- **Output:** `true` or `false`.
- **Constraints:** only the lowercase ending `.png` counts.
- **Example:**

  ```text
  Input:  isPngFile('photo.png')
  Output: true
  Input:  isPngFile('photo.png.zip')
  Output: false
  Input:  isPngFile('PHOTO.PNG')
  Output: false
  ```

- **Explanation:** `photo.png` ends with `.png`. `photo.png.zip` contains `.png` but ends with `.zip`. `PHOTO.PNG` has the right letters in the wrong case.
- **Hints:**
  - **Hint 1:** This is the mirror image of checking the start.
  - **Hint 2:** The method name begins with "ends".
  - **Hint 3:** `fileName.endsWith(...)` with the quoted ending `.png` inside the parentheses.
- **Starter code:**

  ```js
  function isPngFile(fileName) {
    // TODO: return true when fileName ends with .png
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Where Is the At Sign

- **Difficulty:** Beginner
- **Concepts:** `indexOf`, the answer `-1`
- **Problem description:** `text.indexOf(part)` returns the **position** (index) where `part` first appears. If `part` never appears, it returns `-1`, because `-1` can never be a real position. Fill in `positionOfAt` so that it returns the position of the first `@` in an email address, or `-1` when there is none.
- **Input:** `email`, a string.
- **Output:** a whole number: the index of the first `@`, or `-1`.
- **Constraints:** none beyond the input being a string.
- **Example:**

  ```text
  Input:  positionOfAt('maya@school.org')
  Output: 4
  Input:  positionOfAt('mayaschool.org')
  Output: -1
  Input:  positionOfAt('@x')
  Output: 0
  ```

- **Explanation:** In `'maya@school.org'` the letters `m`, `a`, `y`, `a` fill indexes 0 to 3, so `@` is at index 4. The second text has no `@` at all. In `'@x'` the `@` is the very first character, which is position 0, a real answer that is different from `-1`.
- **Hints:**
  - **Hint 1:** Write the index above each letter of `'maya@school.org'`.
  - **Hint 2:** One method returns a position, and it answers `-1` when nothing matches.
  - **Hint 3:** `email.indexOf(...)` with the quoted `@` inside the parentheses.
- **Starter code:**

  ```js
  function positionOfAt(email) {
    // TODO: return the position of the first @, or -1 when there is none
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Repeat Yourself

- **Difficulty:** Beginner
- **Concepts:** `repeat`
- **Problem description:** Printed reports put a divider line between sections, such as `-----` or `=====`. Fill in `makeDivider` so that it returns the given symbol repeated `width` times. `text.repeat(count)` returns a new string made of `count` copies of the text joined together. A count of 0 gives the empty string.
- **Input:** `symbol`, a string (one character or more), and `width`, a whole number.
- **Output:** the symbol written `width` times in a row.
- **Constraints:** `0 <= width <= 1000`. A negative count would make `repeat` fail, so it is not tested.
- **Example:**

  ```text
  Input:  makeDivider('-', 5)
  Output: -----
  Input:  makeDivider('ab', 3)
  Output: ababab
  Input:  makeDivider('*', 0)
  Output: (the empty string)
  ```

- **Explanation:** Five copies of `-` make `-----`. Three copies of the two-character `ab` make a six-character string. Zero copies of anything make an empty string.
- **Hints:**
  - **Hint 1:** Building the line by joining the symbol many times with `+` is long. Is there a built-in tool for repeating?
  - **Hint 2:** The method is `repeat`, and it takes the number of copies.
  - **Hint 3:** `return symbol.repeat(width);`
- **Starter code:**

  ```js
  function makeDivider(symbol, width) {
    // TODO: return symbol repeated width times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Pad with Zeros

- **Difficulty:** Basic
- **Concepts:** `String(n)`, `padStart`
- **Problem description:** Invoice numbers always have five digits: invoice 7 is printed `00007`. Fill in `invoiceNumber` so that it returns the number as text, padded on the left with `0` until it is five characters long. `padStart(targetLength, fill)` is a **string** method and numbers have none, so convert first with `String(number)`. `targetLength` is the **final** length, not the number of characters to add.
- **Input:** `number`, a whole number.
- **Output:** a string of exactly five digits.
- **Constraints:** `0 <= number <= 99999`.
- **Example:**

  ```text
  Input:  invoiceNumber(7)
  Output: 00007
  Input:  invoiceNumber(12345)
  Output: 12345
  Input:  invoiceNumber(0)
  Output: 00000
  ```

- **Explanation:** `String(7)` is `'7'`, one character, so four zeros are added at the start. `'12345'` is already five characters, so nothing is added. The number 0 becomes the text `'0'` and gets four zeros.
- **Hints:**
  - **Hint 1:** Calling `padStart` straight on a number fails. What must happen to the number first?
  - **Hint 2:** `padStart` takes the final length and the fill character, in that order.
  - **Hint 3:** Convert the number to text, then pad that text on the left to a final length of 5 with the fill character `'0'`.
- **Starter code:**

  ```js
  function invoiceNumber(number) {
    // TODO: return the number as five characters, padded with zeros on the left
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Dotted Menu Line

- **Difficulty:** Basic
- **Concepts:** `padEnd` with a fill character, `padStart`, `String(n)`
- **Problem description:** A menu lines up its prices: the dish name is followed by dots, and the price is pushed to the right. Fill in `menuLine` so that it returns a 16-character line of two columns: the dish padded on the right with `.` to 12 characters, then the price (as text) padded on the left with spaces to 4 characters.
- **Input:** `dish`, a string of at most 12 characters, and `price`, a whole number from 0 to 999.
- **Output:** a string of exactly 16 characters.
- **Constraints:** the dish name never exceeds 12 characters.
- **Example:**

  ```text
  Input:  menuLine('Soup', 5)
  Output: Soup........   5
  Input:  menuLine('Pasta', 12)
  Output: Pasta.......  12
  Input:  menuLine('Tomato soup', 120)
  Output: Tomato soup. 120
  ```

- **Explanation:** `'Soup'` gets 8 dots to reach 12 characters, and `'5'` gets 3 spaces to reach 4. `'Tomato soup'` has 11 characters, so it gets 1 dot.
- **Hints:**
  - **Hint 1:** Build the two columns separately, each in its own `const` box.
  - **Hint 2:** The name pads on the **end**, with a fill character you choose. The price pads on the **start**; spaces are the default fill.
  - **Hint 3:** Column one: the dish padded at the end to 12 characters with `'.'`. Column two: the price as text, padded at the start to 4 characters. Join the two columns.
- **Starter code:**

  ```js
  function menuLine(dish, price) {
    // TODO: return the dish padded with dots to 12 characters, then the price padded to 4
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Replace the First Match

- **Difficulty:** Basic
- **Concepts:** `replace`, only the first match changes
- **Problem description:** A paint shop's script should repaint the **first** red thing in a sentence blue. Fill in `repaintFirstRed` so that it returns the sentence with the first `red` changed to `blue`. `text.replace(find, replacement)` returns a new string and changes only the **first** match; with no match the text is unchanged. It matches letters, not words, so it also finds `red` inside a longer word.
- **Input:** `sentence`, a string.
- **Output:** the sentence with the first `red` replaced by `blue`.
- **Constraints:** only the lowercase text `red` is replaced.
- **Example:**

  ```text
  Input:  repaintFirstRed('red car, red bike')
  Output: blue car, red bike
  Input:  repaintFirstRed('green car')
  Output: green car
  Input:  repaintFirstRed('tired')
  Output: tiblue
  ```

- **Explanation:** Only the first `red` changes in the first sentence. The second has none. In `tired` the letters `r`, `e`, `d` appear in a row, so they match.
- **Hints:**
  - **Hint 1:** Look for a method that swaps one piece of text for another.
  - **Hint 2:** `replace` takes two texts: what to find and what to put in its place.
  - **Hint 3:** Ask the sentence for a copy in which the first `'red'` is replaced by `'blue'`, and return that copy.
- **Starter code:**

  ```js
  function repaintFirstRed(sentence) {
    // TODO: return the sentence with its first red changed to blue
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Fix the Single Replace

- **Difficulty:** Basic
- **Concepts:** `replace` versus `replaceAll`
- **Problem description:** A blog stores post titles as dash-separated text, such as `my-first-blog-post`. The function below should turn **every** dash into a space, but it returns `my first-blog-post`: only the first dash changed. Fix the function so that every dash becomes a space.
- **Input:** `slug`, a string that may contain any number of dashes (also none).
- **Output:** the text with each `-` replaced by a single space.
- **Constraints:** do not change any other character.
- **Example:**

  ```text
  Input:  dashesToSpaces('my-first-blog-post')
  Output: my first blog post
  Input:  dashesToSpaces('nodashes')
  Output: nodashes
  Input:  dashesToSpaces('-')
  Output:  (a single space)
  ```

- **Explanation:** Each of the three dashes in the first title becomes a space. A text without dashes has nothing to change. A text of one dash becomes one space.
- **Hints:**
  - **Hint 1:** Read the bug report again: which dashes changed, and which did not?
  - **Hint 2:** `replace` stops after the first match. There is a sibling method with a longer name.
  - **Hint 3:** Swap the method for its sibling that changes every match, and keep the same two inputs.
- **Starter code:**

  ```js
  function dashesToSpaces(slug) {
    // TODO: this changes only the first dash; make every dash a space
    return slug.replace('-', ' ');
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Fix the Ignored Results

- **Difficulty:** Basic
- **Concepts:** immutability, keep the returned string
- **Problem description:** A sign-up form needs `normalizeUsername` to remove the spaces at the ends of a name and make it lowercase: `'  Maya '` should give `'maya'`. The function below runs both methods, yet it returns `'  Maya '` unchanged. Strings never change, so each method returns a **new** string, and the code above throws both of them away. Fix it so that the new strings are kept and returned.
- **Input:** `rawName`, a string.
- **Output:** the trimmed, lowercase text.
- **Constraints:** a name made only of spaces gives the empty string.
- **Example:**

  ```text
  Input:  normalizeUsername('  Maya ')
  Output: maya
  Input:  normalizeUsername('ANA')
  Output: ana
  Input:  normalizeUsername('   ')
  Output: (the empty string)
  ```

- **Explanation:** For `'  Maya '`, trimming gives `'Maya'` and lowercasing that gives `'maya'`. The second step must work on the result of the first, not on the original.
- **Hints:**
  - **Hint 1:** After `rawName.trim();` what does `rawName` hold? Is it different from before?
  - **Hint 2:** Store each result in a `const` box, and let the second method use the first box.
  - **Hint 3:** Two steps, each stored in its own box: trim the original text, then lower-case the trimmed text. Return the last box.
- **Starter code:**

  ```js
  function normalizeUsername(rawName) {
    // TODO: the next two lines throw their results away; keep the new strings
    rawName.trim();
    rawName.toLowerCase();
    return rawName;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: Fix the Frozen Letter

- **Difficulty:** Basic
- **Concepts:** immutability, building a new string with `slice`
- **Problem description:** `replaceFirstLetter('planet', 's')` should return `slanet`, but the function below returns `planet`. A letter inside a string **cannot be assigned**: `text[0] = letter` does nothing (silently in a normal file, a `TypeError` under `'use strict'`). Fix the function by building a **new** string: the new letter followed by the rest of the old text.
- **Input:** `text`, a non-empty string, and `letter`, a one-character string.
- **Output:** a new string whose first character is `letter` and whose other characters are those of `text`.
- **Constraints:** `text` is never empty; `letter` is exactly one character.
- **Example:**

  ```text
  Input:  replaceFirstLetter('planet', 's')
  Output: slanet
  Input:  replaceFirstLetter('cat', 'b')
  Output: bat
  Input:  replaceFirstLetter('a', 'b')
  Output: b
  ```

- **Explanation:** The new text is `s` plus everything in `planet` after its first letter (`lanet`). For `a`, nothing follows the first letter, so only `b` remains.
- **Hints:**
  - **Hint 1:** What does `text` hold after the line `text[0] = letter;` runs?
  - **Hint 2:** You already know how to get "everything after the first character" (Problem 13).
  - **Hint 3:** The new text is the replacement letter followed by everything after the first letter of the old text.
- **Starter code:**

  ```js
  function replaceFirstLetter(text, letter) {
    // TODO: assigning to text[0] does nothing; build and return a new string instead
    text[0] = letter;
    return text;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Compare Ignoring Capitals

- **Difficulty:** Basic
- **Concepts:** `toLowerCase`, `===` on strings
- **Problem description:** `===` compares strings character by character, so `'Maya'` and `'MAYA'` are **not** equal. A login page that treats names as the same regardless of capitals needs to compare **lower-case versions**. Fill in `sameWord` so that it returns `true` when the two texts are the same except possibly for capital letters. Spaces and all other characters must still match exactly.
- **Input:** `first` and `second`, strings.
- **Output:** `true` or `false`.
- **Constraints:** only the case of letters is ignored.
- **Example:**

  ```text
  Input:  sameWord('Maya', 'MAYA')
  Output: true
  Input:  sameWord('Maya', 'Maia')
  Output: false
  Input:  sameWord('a', 'a ')
  Output: false
  ```

- **Explanation:** In the first example both texts become `maya`. `Maya` and `Maia` differ in a letter, not only in case. In the third example the second text has a trailing space, which is a real character.
- **Hints:**
  - **Hint 1:** Make the two texts comparable before you compare them.
  - **Hint 2:** Change **both** to the same case. Changing only one is not enough.
  - **Hint 3:** Lower-case the first text, lower-case the second text, and ask whether the two results are identical.
- **Starter code:**

  ```js
  function sameWord(first, second) {
    // TODO: return true when first and second match, ignoring capital letters
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Dictionary Order

- **Difficulty:** Basic
- **Concepts:** `<` on strings, capital letters sort first
- **Problem description:** `<` compares strings in **dictionary order**: first characters first, then the second characters if those are equal, and so on; a shorter text that starts the longer one comes first. The trap: every **capital** letter sorts before every small letter, so `'Zebra' < 'apple'` is `true`. Fill in `comesBefore` so that it returns `true` when `first` comes strictly before `second` in a dictionary that ignores capitals.
- **Input:** `first` and `second`, strings of letters.
- **Output:** `true` when `first` is strictly earlier; `false` when it is later or the same word in a different case.
- **Constraints:** compare as if both were written in lowercase.
- **Example:**

  ```text
  Input:  comesBefore('apple', 'Banana')
  Output: true
  Input:  comesBefore('Zebra', 'apple')
  Output: false
  Input:  comesBefore('app', 'apple')
  Output: true
  Input:  comesBefore('same', 'SAME')
  Output: false
  ```

- **Explanation:** In lowercase, `apple` is before `banana`, and `zebra` is after `apple`. `app` starts `apple`, so it comes first. `same` and `SAME` become identical. Without lowercasing, the first example would give `false`.
- **Hints:**
  - **Hint 1:** Which comparison operator asks "comes earlier"?
  - **Hint 2:** Remove the capital-letter trap by making both sides the same case first.
  - **Hint 3:** Lower-case both texts first, then ask whether the first result is smaller than the second.
- **Starter code:**

  ```js
  function comesBefore(first, second) {
    // TODO: return true when first comes strictly before second, ignoring capitals
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Text Is Not a Number

- **Difficulty:** Basic
- **Concepts:** text order versus numeric order, `Number(...)`
- **Problem description:** Numbers that arrive as text, from a form for example, are compared **character by character** by `<`. That makes `'10' < '9'` `true`, because `'1'` comes before `'9'`. Fill in `isSmallerNumber` so that it returns `true` when the number written in `firstText` is smaller than the one in `secondText`. Convert both texts with `Number(...)` first.
- **Input:** `firstText` and `secondText`, strings that hold valid numbers such as `'10'`, `'-3'` or `'2.5'`.
- **Output:** `true` or `false`.
- **Constraints:** both inputs are valid number texts; decimals use a point.
- **Example:**

  ```text
  Input:  isSmallerNumber('9', '10')
  Output: true
  Input:  isSmallerNumber('10', '9')
  Output: false
  Input:  isSmallerNumber('2.5', '10')
  Output: true
  Input:  isSmallerNumber('-1', '-10')
  Output: false
  ```

- **Explanation:** 9 is less than 10. As text, `'2.5' < '10'` would be `false` (`'2'` comes after `'1'`), but as numbers 2.5 is less than 10. And -1 is greater than -10, so the last answer is `false`.
- **Hints:**
  - **Hint 1:** What would `<` do with the two texts as they are?
  - **Hint 2:** `Number('10')` turns the text into the number 10.
  - **Hint 3:** Convert each text to a number, then ask whether the first number is smaller than the second.
- **Starter code:**

  ```js
  function isSmallerNumber(firstText, secondText) {
    // TODO: return true when the number in firstText is smaller than the number in secondText
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Capitalize a Word

- **Difficulty:** Basic
- **Concepts:** index, `slice`, `toUpperCase`, `toLowerCase` together
- **Problem description:** Fill in `capitalize` so that it returns the word with a capital first letter and all the other letters small: `mAYA` becomes `Maya`. Break it into three small steps. Take the first letter and make it a capital. Take everything after the first letter and make it small. Join the two pieces. Each step produces a new string, and the original word is never changed.
- **Input:** `word`, a non-empty string of letters.
- **Output:** the word with only its first letter in capitals.
- **Constraints:** the word is never empty.
- **Example:**

  ```text
  Input:  capitalize('mAYA')
  Output: Maya
  Input:  capitalize('PLANET')
  Output: Planet
  Input:  capitalize('a')
  Output: A
  ```

- **Explanation:** For `'mAYA'`, the first letter `m` becomes `M`, the rest `AYA` becomes `aya`, and joining gives `Maya`. For `'a'` the rest is empty, so only the capital letter remains.
- **Hints:**
  - **Hint 1:** Split the job into "first letter" and "the rest".
  - **Hint 2:** `word[0]` is the first letter; `word.slice(1)` is the rest. Change the case of each piece separately.
  - **Hint 3:** The result is the first letter in capitals joined with the rest of the word in small letters.
- **Starter code:**

  ```js
  function capitalize(word) {
    // TODO: return the word with a capital first letter and small letters after it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Plus Reads Left to Right

- **Difficulty:** Intermediate
- **Concepts:** `+` joining versus adding, template literal holes, comparing two versions
- **Problem description:** `'Total fruit: ' + apples + oranges` gives `Total fruit: 34` for 3 apples and 4 oranges, but `` `Total fruit: ${apples + oranges}` `` gives `Total fruit: 7`. Predict why: `+` works from **left to right**, so the first `+` joins the text and `3` into new text, and the second `+` joins `4` onto that. Inside a hole, `apples + oranges` is worked out first, as an addition. Fix the starter code so that it returns `Total fruit: 7`.
- **Input:** `apples` and `oranges`, whole numbers.
- **Output:** the string `Total fruit: ` followed by the sum.
- **Constraints:** `0 <= apples <= 1000` and `0 <= oranges <= 1000`.
- **Example:**

  ```text
  Input:  totalSentence(3, 4)
  Output: Total fruit: 7
  Input:  totalSentence(10, 5)
  Output: Total fruit: 15
  Input:  totalSentence(0, 0)
  Output: Total fruit: 0
  ```

- **Explanation:** The numbers must be added **before** they meet the text. In the starter code they are glued on one at a time, as text.
- **Hints:**
  - **Hint 1:** Work out Version A by hand, one `+` at a time, from left to right. What is the first result?
  - **Hint 2:** You need the addition to happen before the join. Parentheses or a hole can do that.
  - **Hint 3:** Make the addition happen before the join: put it inside a hole, or wrap it in parentheses.
- **Starter code:**

  ```js
  function totalSentence(apples, oranges) {
    // TODO: this returns 'Total fruit: 34' for 3 and 4; make it add first
    return 'Total fruit: ' + apples + oranges;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Safe Letter Lookup

- **Difficulty:** Intermediate
- **Concepts:** `charAt`, `undefined` from `[ ]`, positions that do not exist
- **Problem description:** Predict first: what do `'Maya'[9]` and `'Maya'.charAt(9)` give? Square brackets give `undefined` for a position that does not exist, and a sentence built from it would print the word `undefined`. `charAt(position)` gives the empty string `''` instead. Fill in `letterAt` so that it returns the character at `position`, or `''` when there is none (negative positions count as none).
- **Input:** `text`, a string, and `position`, a whole number (it may be negative or too large).
- **Output:** a string of one character, or the empty string.
- **Constraints:** none beyond the input types.
- **Example:**

  ```text
  Input:  letterAt('Maya', 1)
  Output: a
  Input:  letterAt('Maya', 9)
  Output: (the empty string)
  Input:  letterAt('Maya', -1)
  Output: (the empty string)
  Input:  letterAt('', 0)
  Output: (the empty string)
  ```

- **Explanation:** Index 1 holds `a`. Index 9 is past the end, -1 is before the start, and an empty text has no index 0, so the answer is `''`.
- **Hints:**
  - **Hint 1:** What does `text[position]` return for a position that is out of range?
  - **Hint 2:** Another way to read a character is a method with the word "char" in its name.
  - **Hint 3:** Call that method on the text with the position as its input, and return what it gives back.
- **Starter code:**

  ```js
  function letterAt(text, position) {
    // TODO: return the character at position, or an empty string when there is none
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Slice or Substring

- **Difficulty:** Intermediate
- **Concepts:** `slice` versus `substring` on awkward inputs
- **Problem description:** `slice` and `substring` both cut a piece out of a string and agree for ordinary inputs. They differ when `start` is greater than `end` (`substring` **swaps** the numbers, `slice` returns `''`) and for **negative** numbers (`slice` counts from the right, `substring` treats them as 0). Fill in `sliceMatchesSubstring` so that it returns `true` when both give the same piece. Predict each example by hand first.
- **Input:** `text`, a string, and `start` and `end`, whole numbers.
- **Output:** `true` or `false`.
- **Constraints:** none beyond the input types.
- **Example:**

  ```text
  Input:  sliceMatchesSubstring('planet', 1, 4)
  Output: true
  Input:  sliceMatchesSubstring('planet', 4, 1)
  Output: false
  Input:  sliceMatchesSubstring('planet', -3, 6)
  Output: false
  Input:  sliceMatchesSubstring('planet', 2, 2)
  Output: true
  ```

- **Explanation:** `(1, 4)`: both give `lan`. `(4, 1)`: `slice` gives `''` but `substring` swaps and gives `lan`. `(-3, 6)`: `slice` gives `net`, `substring` gives the whole word. `(2, 2)`: both give `''`.
- **Hints:**
  - **Hint 1:** Evaluate each method separately for the example, and write both results down.
  - **Hint 2:** Two strings are the same when `===` says so.
  - **Hint 3:** Compute both pieces, then ask whether they are identical.
- **Starter code:**

  ```js
  function sliceMatchesSubstring(text, start, end) {
    // TODO: return true when slice and substring give the same piece
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Mask the Card Number

- **Difficulty:** Intermediate
- **Concepts:** `slice(-4)` with `padStart`, using `length`
- **Problem description:** Payment pages show only the last four digits of a card number. Fill in `maskCardNumber` so that it returns text as long as the card number, in which every character except the last four is replaced by `*`. Keep the last four characters, then pad the **start** of that piece with `*` until it is as long as the original number. Padding takes the **final** length, so use the original length.
- **Input:** `cardNumber`, a string of at least 4 characters.
- **Output:** a string of the same length: stars, then the last four characters.
- **Constraints:** `cardNumber.length >= 4`.
- **Example:**

  ```text
  Input:  maskCardNumber('1234567812345678')
  Output: ************5678
  Input:  maskCardNumber('12345')
  Output: *2345
  Input:  maskCardNumber('1234')
  Output: 1234
  ```

- **Explanation:** A 16-digit number keeps `5678`, and padding to 16 characters adds 12 stars. A number of exactly four characters needs no stars.
- **Hints:**
  - **Hint 1:** Which tool takes the last four characters (Problem 14)? Which tool adds characters to the start (Problem 21)?
  - **Hint 2:** Apply the second tool to the result of the first.
  - **Hint 3:** Take the last four characters, then pad that piece at the start with `'*'` until it is as long as the original number.
- **Starter code:**

  ```js
  function maskCardNumber(cardNumber) {
    // TODO: return the card number with every character except the last four replaced by *
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: Reorder a Date

- **Difficulty:** Intermediate
- **Concepts:** several `slice` pieces, template literal
- **Problem description:** Computers store dates as `2026-10-26` (year, month, day), but a letter may need `26/10/2026`. Fill in `dayMonthYear` to convert one into the other. Every date has the same shape, so each part always sits at the same positions: write them above the characters and cut three pieces. The pieces stay **text**, so a month such as `01` keeps its leading zero.
- **Input:** `isoDate`, a string of exactly 10 characters in the form `YYYY-MM-DD`.
- **Output:** the date as `DD/MM/YYYY`.
- **Constraints:** the input always has the exact shape; no validation is needed.
- **Example:**

  ```text
  Input:  dayMonthYear('2026-10-26')
  Output: 26/10/2026
  Input:  dayMonthYear('1999-01-05')
  Output: 05/01/1999
  ```

- **Explanation:** In `2026-10-26`, positions 0 to 3 are the year, 4 is a dash, 5 and 6 are the month, 7 is a dash, and 8 and 9 are the day. The pieces return in a new order with slashes between them.
- **Hints:**
  - **Hint 1:** Write the index above each of the ten characters, and mark which positions are the year, month and day.
  - **Hint 2:** Each piece is a `slice` between two cut marks. The day runs to the end, so it needs only a start.
  - **Hint 3:** The year lies between marks 0 and 4, the month between 5 and 7, and the day from 8 to the end. Join them in the order day, month, year with slashes between.
- **Starter code:**

  ```js
  function dayMonthYear(isoDate) {
    // TODO: return the date in the form DD/MM/YYYY
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Remove a Range

- **Difficulty:** Intermediate
- **Concepts:** deleting by joining two slices
- **Problem description:** A text editor deletes a selection. Strings cannot be edited in place, so "deleting" means building a **new** string from the part **before** the selection and the part **after** it. Fill in `removeRange` so that it returns the text without the characters from cut mark `start` up to (not including) cut mark `end`.
- **Input:** `text`, a string, and `start` and `end`, whole numbers.
- **Output:** the text with that range removed.
- **Constraints:** `0 <= start <= end <= text.length`.
- **Example:**

  ```text
  Input:  removeRange('planet', 1, 4)
  Output: pet
  Input:  removeRange('abc', 0, 3)
  Output: (the empty string)
  Input:  removeRange('abc', 2, 2)
  Output: abc
  ```

- **Explanation:** In `'planet'` the marks 1 and 4 enclose `lan`. What remains is `p` and `et`, which join into `pet`. When `start` equals `end`, nothing is removed.
- **Hints:**
  - **Hint 1:** Which two pieces of the original text do you keep?
  - **Hint 2:** The first piece ends at `start`; the second piece begins at `end`.
  - **Hint 3:** Keep the piece from the beginning to `start` and the piece from `end` to the finish, and join them.
- **Starter code:**

  ```js
  function removeRange(text, start, end) {
    // TODO: return text without the characters from start up to (not including) end
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: File Extension

- **Difficulty:** Intermediate
- **Concepts:** `lastIndexOf`, `slice`
- **Problem description:** A file's extension is the text after its **last** dot: in `archive.tar.gz` it is `gz`. Fill in `fileExtension` so that it returns the extension without the dot. `text.lastIndexOf(part)` is like `indexOf` but reports the position of the **last** match. Find the last dot, then cut from just after it to the end.
- **Input:** `fileName`, a string that contains at least one dot.
- **Output:** the characters after the last dot (possibly none).
- **Constraints:** the input always contains a dot.
- **Example:**

  ```text
  Input:  fileExtension('photo.png')
  Output: png
  Input:  fileExtension('archive.tar.gz')
  Output: gz
  Input:  fileExtension('notes.')
  Output: (the empty string)
  ```

- **Explanation:** In `archive.tar.gz` the dots are at positions 7 and 11. The last one is 11, so the extension starts at position 12 and is `gz`. In `notes.` the last dot is the final character, so nothing follows it.
- **Hints:**
  - **Hint 1:** Write the index above each letter of `archive.tar.gz` and find the dots.
  - **Hint 2:** Use the position of the last dot, and remember that the extension begins **after** the dot.
  - **Hint 3:** The extension starts one position after the last dot. Keep everything from there to the end.
- **Starter code:**

  ```js
  function fileExtension(fileName) {
    // TODO: return the text after the last dot
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Insert at a Position

- **Difficulty:** Intermediate
- **Concepts:** inserting by joining two slices around new text
- **Problem description:** The opposite of deleting is inserting. Fill in `insertAt` so that it returns a new string in which `piece` is placed at cut mark `position`. Cut the original at that mark into a **left part** and a **right part**, then join left, the new piece and right. Position 0 inserts at the beginning, and `text.length` inserts at the end.
- **Input:** `text`, a string, `position`, a whole number, and `piece`, the string to insert.
- **Output:** the new string.
- **Constraints:** `0 <= position <= text.length`.
- **Example:**

  ```text
  Input:  insertAt('planet', 3, 'XY')
  Output: plaXYnet
  Input:  insertAt('abc', 0, 'Z')
  Output: Zabc
  Input:  insertAt('abc', 3, 'Z')
  Output: abcZ
  ```

- **Explanation:** In `'planet'` the mark 3 lies between `a` and `n`: left is `pla`, right is `net`, and `XY` goes between. At position 0 the left part is empty; at position 3 of `'abc'` the right part is empty.
- **Hints:**
  - **Hint 1:** Cut the text at `position` into two pieces.
  - **Hint 2:** The left piece goes from the start to `position`; the right piece goes from `position` to the end.
  - **Hint 3:** Left piece: from the beginning to `position`. Right piece: from `position` to the end. Join left, `piece` and right.
- **Starter code:**

  ```js
  function insertAt(text, position, piece) {
    // TODO: return text with piece inserted at cut mark position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Between Brackets

- **Difficulty:** Intermediate
- **Concepts:** two `indexOf` calls, `slice`
- **Problem description:** An app marks an order number with square brackets: `call [123] now`. Fill in `insideBrackets` so that it returns the text **between** the first `[` and the first `]`, without the brackets. Find both positions with `indexOf`; the wanted text starts one position **after** the `[` and stops at the position of the `]`, which `slice` excludes.
- **Input:** `text`, a string that contains exactly one `[` and one `]`, with the `[` first.
- **Output:** the text between the brackets (it may be empty).
- **Constraints:** the input always has the described shape.
- **Example:**

  ```text
  Input:  insideBrackets('call [123] now')
  Output: 123
  Input:  insideBrackets('[x]')
  Output: x
  Input:  insideBrackets('a[]b')
  Output: (the empty string)
  ```

- **Explanation:** In `'call [123] now'` the `[` is at position 5 and the `]` at position 9. The text starts at 6 and ends before 9, which is `123`. In `a[]b` the two brackets are neighbours, so there is nothing between them.
- **Hints:**
  - **Hint 1:** Write the index above each character and circle the two brackets.
  - **Hint 2:** Keep the two positions in two `const` boxes. Where does the wanted text start, and where does it stop?
  - **Hint 3:** The wanted text starts one position after the `[` and stops at the position of the `]`.
- **Starter code:**

  ```js
  function insideBrackets(text) {
    // TODO: return the text between the first [ and the first ]
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Second Occurrence

- **Difficulty:** Intermediate
- **Concepts:** `indexOf` with a starting position
- **Problem description:** `text.indexOf(part, from)` accepts a second number: the position where the search should **begin**, so you can find later matches. Fill in `secondIndexOf` so that it returns the position of the **second** occurrence of `part`, or `-1` if there are fewer than two. Matches may overlap: in `'aaa'` the part `'aa'` occurs at positions 0 and 1.
- **Input:** `text`, a string, and `part`, a non-empty string.
- **Output:** the index of the second occurrence, or `-1`.
- **Constraints:** `part` is never empty.
- **Example:**

  ```text
  Input:  secondIndexOf('banana', 'a')
  Output: 3
  Input:  secondIndexOf('banana', 'na')
  Output: 4
  Input:  secondIndexOf('banana', 'b')
  Output: -1
  Input:  secondIndexOf('aaa', 'aa')
  Output: 1
  ```

- **Explanation:** In `banana` the letter `a` is at 1, 3 and 5, so the second is 3; `na` is at 2 and 4. The letter `b` appears once. In `aaa` a second `aa` starts one position after the first.
- **Hints:**
  - **Hint 1:** First find where the first occurrence is.
  - **Hint 2:** Search again, but start looking one position after the first match.
  - **Hint 3:** Search again, starting one position after the first match. Think about what happens when the first search finds nothing (`-1`).
- **Starter code:**

  ```js
  function secondIndexOf(text, part) {
    // TODO: return the position of the second occurrence of part, or -1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Rotate Left

- **Difficulty:** Medium
- **Concepts:** `slice` twice, `%` for wrap-around
- **Problem description:** Rotating a text left by `steps` moves its first `steps` characters to the end: `abcde` rotated by 2 is `cdeab`. Fill in `rotateLeft`. The number of steps may be **larger than the length**: five rotations of a five-letter text bring it back to the start, so only the remainder `steps % text.length` matters.
- **Input:** `text`, a non-empty string, and `steps`, a whole number of at least 0.
- **Output:** the text rotated left by `steps`.
- **Constraints:** `text.length >= 1`; `0 <= steps <= 1000`.
- **Example:**

  ```text
  Input:  rotateLeft('abcde', 2)
  Output: cdeab
  Input:  rotateLeft('abcde', 7)
  Output: cdeab
  Input:  rotateLeft('abcde', 5)
  Output: abcde
  ```

- **Explanation:** Rotating by 2 moves `ab` behind `cde`. Seven steps are one full turn (5) plus 2, so the answer is the same. Five steps are exactly one turn, so nothing changes.
- **Hints:**
  - **Hint 1:** Cut the text at mark `steps` into a front piece and a back piece. What happens if you swap the pieces?
  - **Hint 2:** Reduce `steps` to the remainder after dividing by the length, so that large values wrap around.
  - **Hint 3:** Reduce `steps` to its remainder after dividing by the length. The answer is the piece from that mark to the end, followed by the piece from the beginning to that mark.
- **Starter code:**

  ```js
  function rotateLeft(text, steps) {
    // TODO: return text rotated left by steps
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Is It a Rotation

- **Difficulty:** Medium
- **Concepts:** doubling a string, `includes`, comparing lengths
- **Problem description:** A text `second` is a **rotation** of `first` if moving some characters from the front of `first` to the back produces it: `cdeab` is a rotation of `abcde`. Trying every rotation is slow, but there is a trick: write `first` **twice** in a row (`abcdeabcde`); every rotation appears inside it. Also compare lengths, because `ab` appears inside `abcabc` but is not a rotation of `abc`. Fill in `isRotation`.
- **Input:** `first` and `second`, strings (they may be empty).
- **Output:** `true` when `second` is a rotation of `first` (including a rotation by 0), otherwise `false`.
- **Constraints:** none beyond the input types.
- **Example:**

  ```text
  Input:  isRotation('abcde', 'cdeab')
  Output: true
  Input:  isRotation('abcde', 'abced')
  Output: false
  Input:  isRotation('abc', 'ab')
  Output: false
  Input:  isRotation('', '')
  Output: true
  ```

- **Explanation:** `cdeab` sits inside `abcdeabcde` at position 2. `abced` has the same letters in a different order. `ab` is inside `abcabc` but has a different length. Two empty texts are equal.
- **Hints:**
  - **Hint 1:** Write out the doubled text for `abcde` and look for `cdeab` inside it.
  - **Hint 2:** Which check stops a shorter or longer text from sneaking in?
  - **Hint 3:** Two conditions must both hold: the lengths are equal, and the doubled `first` contains `second`.
- **Starter code:**

  ```js
  function isRotation(first, second) {
    // TODO: return true when second is a rotation of first
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Count a Letter Without a Loop

- **Difficulty:** Medium
- **Concepts:** `replaceAll` and `length` used for counting
- **Problem description:** Counting a letter normally needs a loop, which comes later. Here is a trick: remove every copy of the letter with `replaceAll(letter, '')` and measure **how much shorter** the text became. Each removed copy shortens it by exactly one character, so the difference in length is the count. Fill in `countLetter`.
- **Input:** `text`, a string, and `letter`, a string of exactly one character.
- **Output:** how many times `letter` appears in `text`, a whole number.
- **Constraints:** the search is case-sensitive.
- **Example:**

  ```text
  Input:  countLetter('banana', 'a')
  Output: 3
  Input:  countLetter('banana', 'z')
  Output: 0
  Input:  countLetter('', 'a')
  Output: 0
  Input:  countLetter('Aa', 'a')
  Output: 1
  ```

- **Explanation:** `banana` has 6 characters. Removing every `a` leaves `bnn`, which has 3, so the count is 3. An absent letter changes nothing. In `Aa` only the small `a` matches.
- **Hints:**
  - **Hint 1:** Work an example by hand: write `banana` and cross out every `a`. How many characters were crossed out?
  - **Hint 2:** The length before minus the length after is the count.
  - **Hint 3:** The length before, minus the length after every copy of the letter has been removed.
- **Starter code:**

  ```js
  function countLetter(text, letter) {
    // TODO: return how many times letter appears in text, without a loop
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Count a Substring

- **Difficulty:** Medium
- **Concepts:** `replaceAll`, `length`, dividing by the part's length
- **Problem description:** Generalise Problem 43 to a **longer part**. Removing every copy of `part` shortens the text by `part.length` for each copy, so dividing the total shortening by `part.length` gives the number of copies. Matches are found from left to right and **cannot overlap**: `'aaa'` contains `'aa'` once. Fill in `countPart`.
- **Input:** `text`, a string, and `part`, a non-empty string.
- **Output:** the number of non-overlapping copies of `part` in `text`.
- **Constraints:** `part` is never empty.
- **Example:**

  ```text
  Input:  countPart('banana', 'an')
  Output: 2
  Input:  countPart('aaaa', 'aa')
  Output: 2
  Input:  countPart('hello', 'xyz')
  Output: 0
  Input:  countPart('aaa', 'aa')
  Output: 1
  ```

- **Explanation:** Removing `an` twice from `banana` leaves `ba`: the length falls from 6 to 2, which is 4 characters, and `4 / 2` is 2. In `aaaa` the copies start at 0 and 2. In `aaa` only the first pair counts.
- **Hints:**
  - **Hint 1:** How many characters does the text lose for each removed copy?
  - **Hint 2:** Total loss divided by the loss per copy gives the number of copies.
  - **Hint 3:** The shrinkage after every copy of the part has been removed, divided by the length of the part.
- **Starter code:**

  ```js
  function countPart(text, part) {
    // TODO: return how many non-overlapping copies of part appear in text
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Five-Letter Palindrome

- **Difficulty:** Medium
- **Concepts:** comparing positions from both ends, `&&`
- **Problem description:** A **palindrome** reads the same forwards and backwards, like `level`. Without loops we can still check words of a fixed length by comparing characters from the two ends, working inwards: first with last, then second with second to last. For five letters that is two comparisons, and the middle letter has no partner. Fill in `isFiveLetterPalindrome` (comparisons are case-sensitive).
- **Input:** `word`, a string of exactly 5 characters.
- **Output:** `true` when the word is a palindrome, otherwise `false`.
- **Constraints:** the word always has exactly five characters.
- **Example:**

  ```text
  Input:  isFiveLetterPalindrome('level')
  Output: true
  Input:  isFiveLetterPalindrome('plane')
  Output: false
  Input:  isFiveLetterPalindrome('Level')
  Output: false
  ```

- **Explanation:** In `level`, indexes 0 and 4 hold `l`, and indexes 1 and 3 hold `e`. In `plane` the first pair is `p` and `e`. In `Level` the first pair is a capital `L` and a small `l`, which differ.
- **Hints:**
  - **Hint 1:** Write the indexes 0 to 4 above the word. Which indexes should hold equal characters?
  - **Hint 2:** Two comparisons must both be true. Which operator combines two true-or-false answers?
  - **Hint 3:** Both pairs must match: the first character with the last, and the second with the second to last.
- **Starter code:**

  ```js
  function isFiveLetterPalindrome(word) {
    // TODO: return true when word reads the same forwards and backwards
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Middle of a String

- **Difficulty:** Medium
- **Concepts:** `slice` with computed marks, `Math.floor`
- **Problem description:** Finding the middle of a sequence is a step in many algorithms (binary search looks there). The middle of an **odd**-length text is one character; for an **even** length it is the **two** centre characters. Fill in `middleOf` with one formula for both, and no `if`. For length `n`, cut from mark `Math.floor((n - 1) / 2)` to mark `Math.floor(n / 2) + 1`. Check it by hand on `abcde` and `abcd` first.
- **Input:** `text`, a non-empty string.
- **Output:** the middle character (odd length) or the middle two characters (even length).
- **Constraints:** `text.length >= 1`.
- **Example:**

  ```text
  Input:  middleOf('abcde')
  Output: c
  Input:  middleOf('abcd')
  Output: bc
  Input:  middleOf('a')
  Output: a
  Input:  middleOf('ab')
  Output: ab
  ```

- **Explanation:** `abcde` has five characters, and `c` has two on each side. `abcd` has no single centre, so `b` and `c` are both middle. A one-character text is its own middle; a two-character text is all middle.
- **Hints:**
  - **Hint 1:** For length 5 the middle starts at mark 2 and ends at mark 3. For length 4 it starts at mark 1 and ends at mark 3. Do the same for lengths 1, 2 and 6.
  - **Hint 2:** Use `Math.floor` to round the halves down.
  - **Hint 3:** Store the length in a box. The start mark is `(length - 1) / 2` rounded down; the end mark is `length / 2` rounded down, plus 1. Cut between them.
- **Starter code:**

  ```js
  function middleOf(text) {
    // TODO: return the middle character, or the middle two characters when the length is even
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Doubled Text

- **Difficulty:** Medium
- **Concepts:** halves of a string, `%`, `&&`
- **Problem description:** A text is **doubled** when it is some text written twice in a row: `abab` is `ab` twice. Fill in `isDoubled` so that it returns `true` for doubled texts. The length must be **even**, and the first half must equal the second half. The empty string counts as doubled (the empty text written twice).
- **Input:** `text`, a string (it may be empty).
- **Output:** `true` or `false`.
- **Constraints:** the comparison is case-sensitive.
- **Example:**

  ```text
  Input:  isDoubled('abab')
  Output: true
  Input:  isDoubled('abca')
  Output: false
  Input:  isDoubled('aba')
  Output: false
  Input:  isDoubled('')
  Output: true
  ```

- **Explanation:** `abab` splits into `ab` and `ab`. `abca` splits into `ab` and `ca`, which differ. `aba` has an odd length, so it cannot split into equal halves. The empty string splits into two equal empty halves.
- **Hints:**
  - **Hint 1:** Which operator tells you whether a number is even?
  - **Hint 2:** The halves are two `slice` pieces that meet at mark `length / 2`.
  - **Hint 3:** Even length `&&` the piece from 0 to `half` equals the piece from `half` to the end.
- **Starter code:**

  ```js
  function isDoubled(text) {
    // TODO: return true when text is some text written twice in a row
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: Center the Text

- **Difficulty:** Medium
- **Concepts:** computing padding with `Math.floor`, `padStart` and `padEnd`
- **Problem description:** Report titles are centred in a fixed-width field. Fill in `centerText` so that it returns the text centred in `width` characters, using spaces. Work out the free space (`width - text.length`), put **half of it, rounded down**, on the left, and let the rest fall on the right. Pad the start first, then pad the end up to the full width.
- **Input:** `text`, a string, and `width`, a whole number.
- **Output:** a string of exactly `width` characters.
- **Constraints:** `width >= text.length`.
- **Example:**

  ```text
  Input:  centerText('hi', 6)
  Output: '  hi  '
  Input:  centerText('hi', 7)
  Output: '  hi   '
  Input:  centerText('abc', 3)
  Output: 'abc'
  ```

- **Explanation:** Width 6 leaves 4 free spaces: 2 on each side. Width 7 leaves 5: 2 on the left and 3 on the right. A text that fills the width is unchanged. (The quote marks in the examples only show where the text starts and ends.)
- **Hints:**
  - **Hint 1:** First compute the free space, then the left share of it.
  - **Hint 2:** `padStart` takes the **final** length of the left-padded text, which is the text length plus the left share.
  - **Hint 3:** Pad the start so that the text shifts right by the left share, then pad the end until the text is `width` characters long.
- **Starter code:**

  ```js
  function centerText(text, width) {
    // TODO: return text centred in width characters, extra space on the right
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Format a Duration

- **Difficulty:** Medium
- **Concepts:** `Math.floor`, `%`, `String(n).padStart`, template literal
- **Problem description:** A video player shows lengths as `h:mm:ss`, such as `1:02:05`. Fill in `formatDuration` to convert a whole number of seconds into that format. Hours are written **without** padding; minutes and seconds are always two digits. By hand for 3725 seconds: 1 whole hour (3600), 125 seconds left, which is 2 whole minutes, and `125 % 60` leaves 5 seconds.
- **Input:** `totalSeconds`, a whole number of seconds.
- **Output:** the time as a string `h:mm:ss`.
- **Constraints:** `0 <= totalSeconds <= 359999` (less than 100 hours).
- **Example:**

  ```text
  Input:  formatDuration(3725)
  Output: 1:02:05
  Input:  formatDuration(59)
  Output: 0:00:59
  Input:  formatDuration(0)
  Output: 0:00:00
  ```

- **Explanation:** 3725 seconds is 1 hour, 2 minutes and 5 seconds, with the two smaller parts padded to two digits. 59 seconds has no whole minute or hour.
- **Hints:**
  - **Hint 1:** How many seconds are in an hour? Use whole-number division (`Math.floor`) to count hours, and `%` for what is left.
  - **Hint 2:** Minutes are the whole minutes in the seconds left after taking out the hours; seconds are the remainder after minutes.
  - **Hint 3:** Turn the minutes and the seconds into text and pad each at the start to 2 characters with `'0'`. Join hours, minutes and seconds with colons in a template literal.
- **Starter code:**

  ```js
  function formatDuration(totalSeconds) {
    // TODO: return totalSeconds as h:mm:ss
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Boxed Title

- **Difficulty:** Medium
- **Concepts:** `repeat`, `length`, template literal and `\n` combined
- **Problem description:** Terminal programs often draw a box around a title. Fill in `boxedTitle` so that it returns three lines joined by new line characters: a border, the title between `|` characters with one space on each side, and the same border again. The border is `+`, then `title.length + 2` dashes, then `+`. Return **one string**, with no line break after the last line.
- **Input:** `title`, a one-line string (it may be empty).
- **Output:** the three-line box as a single string.
- **Constraints:** the title contains no line breaks.
- **Example:**

  ```text
  Input:  boxedTitle('Hi')
  Output (printed as three lines):
  +----+
  | Hi |
  +----+
  Input:  boxedTitle('')
  Output (printed as three lines):
  +--+
  |  |
  +--+
  ```

- **Explanation:** `Hi` has 2 characters, and 2 + 2 = 4 dashes make the border `+----+`, as wide as `| Hi |` (6 characters). For an empty title the border has 2 dashes and the middle line is two bars with two spaces.
- **Hints:**
  - **Hint 1:** Build the border once, in a `const` box, because it is used twice.
  - **Hint 2:** The number of dashes depends on `title.length`, so use `repeat`.
  - **Hint 3:** Join `border`, a new line, the middle line, a new line and `border` in a template literal with `\n` between the holes.
- **Starter code:**

  ```js
  function boxedTitle(title) {
    // TODO: return the three-line box around title as one string
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each line when you can do it without looking anything up.

- [ ] I can write a string that contains an apostrophe, a double quote, a new line and a backslash.
- [ ] I can fill a template literal with values and expressions.
- [ ] I can write the positions above a string and name the first and last index.
- [ ] I can predict what `slice(start, end)` returns, including with a negative number.
- [ ] I can use `indexOf` and handle the answer `-1`.
- [ ] I can explain why `text.toUpperCase();` alone changes nothing.
- [ ] I can pad, repeat and replace to produce aligned text.
- [ ] I can compare strings ignoring case, and explain why `'10' < '9'` is `true`.
- [ ] I can solve a small text puzzle (rotation, palindrome, counting) by combining two or three tools.

## Solutions and Explanations

### Solution 01: Escape the Apostrophe

```js
const assert = require('node:assert/strict');

function getReminder() {
  return 'Don\'t forget your umbrella.';
}

assert.equal(getReminder(), "Don't forget your umbrella.");
assert.equal(getReminder().length, 27); // additional test: the backslash is not part of the text
assert.equal(getReminder().includes('\\'), false); // edge case: no backslash survives in the result
console.log('Solution 01: all tests passed');
```

**Approach:** The backslash escape turns the apostrophe into an ordinary character, so the string does not end early. JavaScript reads `\'` as one apostrophe and drops the backslash. Writing the text in double quotes, `"Don't forget your umbrella."`, gives the identical string; the escape is the tool to use when you want to keep single quotes.

**Dry run:** how JavaScript reads the literal from left to right.

| Step | Characters in the code | What JavaScript does |
|---|---|---|
| 1 | `'` | the string starts |
| 2 | `Don` | adds the characters D, o, n |
| 3 | `\'` | an escape: adds **one** apostrophe |
| 4 | `t forget your umbrella.` | adds the remaining 23 characters |
| 5 | `'` | the string ends: 3 + 1 + 23 = 27 characters |

**Time complexity:** O(1). The text has a fixed length.

**Space complexity:** O(1) auxiliary. No boxes are created.

**Edge cases:** The backslash must come **before** the apostrophe. Escaping the closing quote by mistake leaves the string open and causes a `SyntaxError`.

**Additional test:** `getReminder().length` returns `27` (also asserted in the code above).

### Solution 02: Quote Marks Inside Text

```js
const assert = require('node:assert/strict');

function quoteWord(word) {
  const mark = '"';
  return mark + word + mark;
}

assert.equal(quoteWord('hi'), '"hi"');
assert.equal(quoteWord(''), '""'); // edge case: an empty word leaves two marks side by side
assert.equal(quoteWord('hello').length, 7); // additional test: two characters longer than the word
console.log('Solution 02: all tests passed');
```

**Approach:** `'"'` is a one-character string that holds a double quote; inside single quotes it needs no escape. Storing it in a `const` box named `mark` means the odd-looking literal is written once. Joining `mark`, `word` and `mark` puts a mark on each side. A template literal would also work: `` `"${word}"` ``.

**Dry run:** the call `quoteWord('hi')`.

| Step | Line | `word` | `mark` | Handed back |
|---|---|---|---|---|
| 1 | the call starts | `hi` | (none) | |
| 2 | `const mark = '"';` | `hi` | `"` | |
| 3 | `return mark + word + mark;` joins `"`, `hi`, `"` | `hi` | `"` | `"hi"` (4 characters) |

**Time complexity:** O(n), where n is the number of characters in `word`: the new string is built by copying them.

**Space complexity:** O(n) for the new string; O(1) auxiliary beyond it (the `mark` box).

**Edge cases:** The empty word returns `""` (two characters). The word is never changed.

**Additional test:** `quoteWord('hello').length` returns `7` (also asserted in the code above).

### Solution 03: Start a New Line

```js
const assert = require('node:assert/strict');

function twoLineNote(first, second) {
  return first + '\n' + second;
}

assert.equal(twoLineNote('Hello', 'Maya'), 'Hello\nMaya');
assert.equal(twoLineNote('', '').length, 1); // edge case: only the line break remains
assert.equal(twoLineNote('a', 'b').length, 3); // additional test: \n counts as ONE character
console.log('Solution 03: all tests passed');
```

**Approach:** `'\n'` is a one-character string: the escape is typed with two keys but stands for the single new line character. Joining the three pieces gives the two-line text. When it is printed with `console.log`, the line break makes the second line start on a new row.

**Dry run:** the call `twoLineNote('Hello', 'Maya')`.

| Step | Piece joined | Characters in the piece | Length so far |
|---|---|---|---|
| 1 | `first`: `Hello` | 5 | 5 |
| 2 | `'\n'`: the new line | 1 | 6 |
| 3 | `second`: `Maya` | 4 | 10 |

**Time complexity:** O(n), where n is the total number of characters in `first` and `second`.

**Space complexity:** O(n) for the result; O(1) auxiliary.

**Edge cases:** Two empty lines still produce the one-character string `'\n'`. No space is added around the line break.

**Additional test:** `twoLineNote('a', 'b').length` returns `3` (also asserted in the code above).

### Solution 04: Backslash in a Path

```js
const assert = require('node:assert/strict');

function userFolder(userName) {
  return 'C:\\Users\\' + userName;
}

assert.equal(userFolder('Maya'), 'C:\\Users\\Maya');
assert.equal(userFolder('Maya').length, 13); // additional test: each \\ in the code is ONE character
assert.equal(userFolder('li').includes('\\\\'), false); // edge case: no doubled backslashes in the result
console.log('Solution 04: all tests passed');
```

**Approach:** A lone backslash starts an escape, so a real backslash is typed as `\\`. The fixed part `'C:\\Users\\'` therefore holds the nine characters `C`, `:`, `\`, `U`, `s`, `e`, `r`, `s`, `\`. The user name is joined on the end with `+`. The tests also use doubled backslashes, because they are writing string literals too. The idea of "typed characters versus real characters" is the whole lesson here.

**Dry run:** reading the literal `'C:\\Users\\'`.

| Step | Typed in the code | Characters added to the text |
|---|---|---|
| 1 | `C:` | `C`, `:` (2) |
| 2 | `\\` | one backslash (1) |
| 3 | `Users` | `U`, `s`, `e`, `r`, `s` (5) |
| 4 | `\\` | one backslash (1) |
| 5 | `+ userName` with `Maya` | 4 more: 2 + 1 + 5 + 1 + 4 = 13 |

**Time complexity:** O(n), where n is the length of `userName` (plus the fixed 9 characters).

**Space complexity:** O(n) for the result; O(1) auxiliary.

**Edge cases:** A literal that ends with a single backslash, `'C:\Users\'`, is a `SyntaxError`: the last backslash escapes the closing quote.

**Additional test:** `userFolder('Maya').length` returns `13` (also asserted in the code above).

### Solution 05: Fill the Blanks with Backticks

```js
const assert = require('node:assert/strict');

function welcomeMessage(name, room) {
  return `Welcome, ${name}! Your room is ${room}.`;
}

assert.equal(welcomeMessage('Maya', 204), 'Welcome, Maya! Your room is 204.');
assert.equal(welcomeMessage('', 0), 'Welcome, ! Your room is 0.'); // edge case: empty name, room 0
assert.equal(welcomeMessage('Li', 7), 'Welcome, Li! Your room is 7.'); // additional test
console.log('Solution 05: all tests passed');
```

**Approach:** The backticks make the text a template literal. JavaScript copies the fixed words, and for each `${ }` hole it reads the box inside, turns its value into text, and inserts it. The number `204` becomes the text `204` without any `String(...)` call.

**Dry run:** the call `welcomeMessage('Maya', 204)`.

| Step | Piece | Worked out to | Text so far |
|---|---|---|---|
| 1 | fixed `Welcome, ` | as written | `Welcome, ` |
| 2 | `${name}` | `Maya` | `Welcome, Maya` |
| 3 | fixed `! Your room is ` | as written | `Welcome, Maya! Your room is ` |
| 4 | `${room}` | `204` (as text) | `Welcome, Maya! Your room is 204` |
| 5 | fixed `.` | as written | `Welcome, Maya! Your room is 204.` |

**Time complexity:** O(n), where n is the number of characters in the finished sentence.

**Space complexity:** O(n) for the new string; O(1) auxiliary.

**Edge cases:** An empty name leaves nothing in its hole. A room of `0` prints as `0`, not as an empty hole.

**Additional test:** `welcomeMessage('Li', 7)` returns `'Welcome, Li! Your room is 7.'` (also asserted in the code above).

### Solution 06: Calculate Inside the Braces

```js
const assert = require('node:assert/strict');

function areaSentence(width, height) {
  return `A ${width} by ${height} rectangle has area ${width * height}.`;
}

assert.equal(areaSentence(3, 4), 'A 3 by 4 rectangle has area 12.');
assert.equal(areaSentence(2.5, 2), 'A 2.5 by 2 rectangle has area 5.'); // additional test: decimals
assert.equal(areaSentence(0, 5), 'A 0 by 5 rectangle has area 0.'); // edge case: zero width
console.log('Solution 06: all tests passed');
```

**Approach:** Each hole is an expression. The first two are plain box names; the third is `width * height`, which is worked out with the usual operator rules and then turned into text. No extra box is needed, though a `const area = width * height;` line would give the same answer.

**Dry run:** the call `areaSentence(3, 4)`.

| Step | Piece | Worked out to | Text so far |
|---|---|---|---|
| 1 | fixed `A ` | as written | `A ` |
| 2 | `${width}` | `3` | `A 3` |
| 3 | fixed ` by ` | as written | `A 3 by ` |
| 4 | `${height}` | `4` | `A 3 by 4` |
| 5 | fixed ` rectangle has area ` | as written | `A 3 by 4 rectangle has area ` |
| 6 | `${width * height}` | `3 * 4` is `12` | `A 3 by 4 rectangle has area 12` |
| 7 | fixed `.` | as written | `A 3 by 4 rectangle has area 12.` |

**Time complexity:** O(n), where n is the number of characters in the finished sentence. The one multiplication costs O(1); building the text is the larger part.

**Space complexity:** O(n) for the new string; O(1) auxiliary.

**Edge cases:** Zero gives `0`. Decimals such as `2.5` are inserted with their decimal point.

**Additional test:** `areaSentence(2.5, 2)` returns `'A 2.5 by 2 rectangle has area 5.'` (also asserted in the code above).

### Solution 07: How Many Characters

```js
const assert = require('node:assert/strict');

function charCount(text) {
  return text.length;
}

assert.equal(charCount('Maya'), 4);
assert.equal(charCount(''), 0); // edge case: the empty string
assert.equal(charCount('a b'), 3); // additional test: the space is a character
assert.equal(charCount('a\nb'), 3); // a new line is one character
console.log('Solution 07: all tests passed');
```

**Approach:** Every string carries its own length. `text.length` has no parentheses because it is a property (a stored fact about the string), not a method (an action).

**Dry run:** the call `charCount('a b')`.

| Position (index) | 0 | 1 | 2 |
|---|---|---|---|
| Character | `a` | (space) | `b` |

Three positions are filled, so `text.length` is `3`, and `return` hands that back.

**Time complexity:** O(1). The length is stored with the string, so nothing is counted at call time.

**Space complexity:** O(1) auxiliary. No new boxes.

**Edge cases:** The empty string has length 0. Spaces and line breaks count. Some emoji count as 2, which is why the constraints promise plain characters.

**Additional test:** `charCount('a\nb')` returns `3` (also asserted in the code above).

### Solution 08: Pick the First Letter

```js
const assert = require('node:assert/strict');

function firstLetter(text) {
  return text[0];
}

assert.equal(firstLetter('Maya'), 'M');
assert.equal(firstLetter('x'), 'x'); // edge case: a one-character string
assert.equal(firstLetter(' hi'), ' '); // additional test: a space is a real first character
console.log('Solution 08: all tests passed');
```

**Approach:** Indexes start at 0, so the first character is at index 0. `text[0]` reads that character and returns it as a one-character string. Index 0 means "no characters come before this one".

**Dry run:** the call `firstLetter('Maya')`.

| Index | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Character | `M` | `a` | `y` | `a` |

`text[0]` reads the box at index 0, which holds `M`.

**Time complexity:** O(1). One character is read.

**Space complexity:** O(1) auxiliary.

**Edge cases:** An empty string would give `undefined`, since there is no index 0. The constraints exclude it. A leading space is returned as a space.

**Additional test:** `firstLetter(' hi')` returns `' '` (also asserted in the code above).

### Solution 09: Pick the Last Letter

```js
const assert = require('node:assert/strict');

function lastLetter(text) {
  return text[text.length - 1];
}

assert.equal(lastLetter('Maya'), 'a');
assert.equal(lastLetter('x'), 'x'); // edge case: first and last are the same character
assert.equal(lastLetter('ab '), ' '); // additional test: a trailing space is the last character
console.log('Solution 09: all tests passed');
```

**Approach:** The indexes run from `0` to `length - 1`, so the last character sits at `text.length - 1`. The expression in the brackets is worked out first (`4 - 1` is `3`), and then the character at that index is read.

**Dry run:** the call `lastLetter('Maya')`.

| Step | Expression | Worked out to |
|---|---|---|
| 1 | `text.length` | 4 |
| 2 | `text.length - 1` | 3 |
| 3 | `text[3]` (index 3 holds the last `a`) | `'a'` |

**Time complexity:** O(1). One subtraction and one read.

**Space complexity:** O(1) auxiliary.

**Edge cases:** For a one-character text the index is `0`. For an empty text the index would be `-1` and the result `undefined`, which the constraints exclude. `text[text.length]` is a common slip: it is one past the end and gives `undefined`.

**Additional test:** `lastLetter('ab ')` returns `' '` (also asserted in the code above).

#### Improved approach: `at(-1)`

```js
const assert = require('node:assert/strict');

function lastLetter(text) {
  return text.at(-1);
}

assert.equal(lastLetter('Maya'), 'a');
assert.equal(lastLetter('x'), 'x');
assert.equal(lastLetter('ab '), ' ');
console.log('Solution 09 (at): all tests passed');
```

**Trade-offs:** `text.at(-1)` counts from the end for you, so there is no arithmetic to get wrong. `text[text.length - 1]` works in every JavaScript version and also teaches you why the last index is `length - 1`. Both are O(1).

### Solution 10: Shout It

```js
const assert = require('node:assert/strict');

function shout(text) {
  return text.toUpperCase() + '!';
}

assert.equal(shout('hello'), 'HELLO!');
assert.equal(shout(''), '!'); // edge case: nothing to capitalise
assert.equal(shout('Maya 2'), 'MAYA 2!'); // additional test: digits and spaces stay as they are
console.log('Solution 10: all tests passed');
```

**Approach:** `text.toUpperCase()` returns a new string with every letter in capitals, and leaves `text` alone. Joining `'!'` onto that new string and returning the result gives the answer. The method call is worked out first, and then the `+` joins.

**Dry run:** the call `shout('hello')`.

| Step | Expression | Value | `text` afterwards |
|---|---|---|---|
| 1 | the call starts | | `hello` |
| 2 | `text.toUpperCase()` | `HELLO` (a new string) | `hello` |
| 3 | `'HELLO' + '!'` | `HELLO!` | `hello` |
| 4 | `return` | `HELLO!` handed back | `hello` |

**Time complexity:** O(n), where n is the number of characters: each one is converted and copied.

**Space complexity:** O(n) for the new string; O(1) auxiliary.

**Edge cases:** The empty string gives `'!'`. Characters without a capital form (digits, spaces, punctuation) are unchanged.

**Additional test:** `shout('Maya 2')` returns `'MAYA 2!'` (also asserted in the code above).

### Solution 11: Trim the Spaces

```js
const assert = require('node:assert/strict');

function cleanName(rawName) {
  return rawName.trim();
}

assert.equal(cleanName('  Maya  '), 'Maya');
assert.equal(cleanName('   '), ''); // edge case: only spaces
assert.equal(cleanName(' Maya Rao '), 'Maya Rao'); // additional test: the inner space stays
assert.equal(cleanName('Maya'), 'Maya');
console.log('Solution 11: all tests passed');
```

**Approach:** `trim()` returns a new string without whitespace at the start and the end. It stops at the first non-space character on each side, so spaces between words are never touched.

**Dry run:** the call `cleanName(' Maya Rao ')`. Square brackets only mark where the text starts and ends.

| Step | What happens | Value |
|---|---|---|
| 1 | the call starts | `[ Maya Rao ]` (10 characters) |
| 2 | `trim()` removes the space before `M` | |
| 3 | `trim()` removes the space after `o` | `[Maya Rao]` (8 characters) |
| 4 | `return` hands the new string back | `Maya Rao` |

**Time complexity:** O(n), where n is the number of characters: the method inspects the ends and copies what remains.

**Space complexity:** O(n) for the new string; O(1) auxiliary.

**Edge cases:** A text of only spaces becomes `''`. A text with no outer spaces comes back equal to the input.

**Additional test:** `cleanName(' Maya Rao ')` returns `'Maya Rao'` (also asserted in the code above).

### Solution 12: Take the First Three

```js
const assert = require('node:assert/strict');

function firstThree(text) {
  return text.slice(0, 3);
}

assert.equal(firstThree('planet'), 'pla');
assert.equal(firstThree('ab'), 'ab'); // edge case: shorter than three characters
assert.equal(firstThree('abc'), 'abc'); // additional test: exactly three characters
assert.equal(firstThree(''), '');
console.log('Solution 12: all tests passed');
```

**Approach:** `slice(0, 3)` cuts at mark 0 (before the first letter) and mark 3 (before the fourth letter). It keeps `3 - 0 = 3` characters. If the text ends before mark 3, `slice` stops at the end instead of complaining.

**Dry run:** the call `firstThree('planet')`.

```text
 | p | l | a | n | e | t |
 0   1   2   3   4   5   6
```

| Step | What happens | Result |
|---|---|---|
| 1 | the first cut goes at mark 0 | |
| 2 | the second cut goes at mark 3 | |
| 3 | `slice` keeps what lies between: `p`, `l`, `a` | `'pla'` |

**Time complexity:** O(1), because at most 3 characters are copied, however long the text is.

**Space complexity:** O(1) auxiliary; the result has at most 3 characters.

**Edge cases:** Text shorter than 3 characters comes back whole; the empty string gives `''`.

**Additional test:** `firstThree('abc')` returns `'abc'` (also asserted in the code above).

### Solution 13: Drop the First Letter

```js
const assert = require('node:assert/strict');

function withoutFirstLetter(text) {
  return text.slice(1);
}

assert.equal(withoutFirstLetter('planet'), 'lanet');
assert.equal(withoutFirstLetter('a'), ''); // edge case: nothing left after the first letter
assert.equal(withoutFirstLetter(''), ''); // additional test: slice does not fail on an empty string
console.log('Solution 13: all tests passed');
```

**Approach:** With one number, `slice` starts cutting at that mark and keeps everything up to the end. Mark 1 lies just after the first character, so the first character is dropped. This is the "rest of the text" pattern, used again in problems 30 and 41.

**Dry run:** the call `withoutFirstLetter('planet')`.

| Step | What happens | Result |
|---|---|---|
| 1 | the cut goes at mark 1, between `p` and `l` | |
| 2 | no end is given, so the piece runs to the end of the text | |
| 3 | `l`, `a`, `n`, `e`, `t` are kept | `'lanet'` |

**Time complexity:** O(n), where n is the length of `text`: up to n - 1 characters are copied.

**Space complexity:** O(n) for the new string; O(1) auxiliary.

**Edge cases:** A one-character text gives `''`, and an empty text gives `''`. Neither raises an error.

**Additional test:** `withoutFirstLetter('')` returns `''` (also asserted in the code above).

### Solution 14: Take the Last Four

```js
const assert = require('node:assert/strict');

function lastFour(text) {
  return text.slice(-4);
}

assert.equal(lastFour('1234567890'), '7890');
assert.equal(lastFour('abc'), 'abc'); // edge case: shorter than four characters
assert.equal(lastFour('abcd'), 'abcd'); // additional test: exactly four characters
assert.equal(lastFour(''), '');
console.log('Solution 14: all tests passed');
```

**Approach:** A negative start counts from the right end: `-4` means `length - 4`. So `slice(-4)` begins four characters before the end and runs to the end. When `length - 4` would be below zero, JavaScript uses 0, so a short text is returned whole.

**Dry run:** the call `lastFour('1234567890')`, where the length is 10.

| Step | What happens | Value |
|---|---|---|
| 1 | the start `-4` becomes `10 - 4` | 6 |
| 2 | no end is given, so the piece runs to the end | |
| 3 | positions 6, 7, 8, 9 are kept | `'7890'` |

**Time complexity:** O(1), because at most 4 characters are copied.

**Space complexity:** O(1) auxiliary; the result has at most 4 characters.

**Edge cases:** For `'abc'`, `3 - 4` is below zero, so the start becomes 0 and the whole text is returned. The empty string gives `''`.

**Additional test:** `lastFour('abcd')` returns `'abcd'` (also asserted in the code above).

### Solution 15: A Label on Two Lines

```js
const assert = require('node:assert/strict');

function makeLabel(name, room) {
  return `Name: ${name}
Room: ${room}`;
}

assert.equal(makeLabel('Maya', 4), 'Name: Maya\nRoom: 4');
assert.equal(makeLabel('Li', 12), 'Name: Li\nRoom: 12'); // additional test
assert.equal(makeLabel('', 0), 'Name: \nRoom: 0'); // edge case: empty name keeps the label text
assert.equal(makeLabel('Maya', 4).length, 18); // 10 + 1 + 7 characters
console.log('Solution 15: all tests passed');
```

**Approach:** Inside backticks, pressing Enter adds a real line break to the string. The second line starts at the left edge of the file, because any spaces before `Room` would become part of the text. The `${ }` holes work on both lines as usual.

**Dry run:** the call `makeLabel('Maya', 4)`.

| Step | Piece | Text so far |
|---|---|---|
| 1 | fixed `Name: ` | `Name: ` |
| 2 | `${name}` | `Name: Maya` |
| 3 | the line break typed inside the backticks | `Name: Maya` + one new line character |
| 4 | fixed `Room: ` | `Name: Maya\nRoom: ` |
| 5 | `${room}` | `Name: Maya\nRoom: 4` (18 characters) |

**Time complexity:** O(n), where n is the number of characters in the finished label.

**Space complexity:** O(n) for the new string; O(1) auxiliary.

**Edge cases:** An empty name leaves `Name: ` with its trailing space. Indenting the second line inside the template would add spaces and break the test. For short labels `'Name: ' + name + '\n' + 'Room: ' + room` gives the same string, but the multi-line template looks like the output it makes.

**Additional test:** `makeLabel('Li', 12)` returns `'Name: Li\nRoom: 12'` (also asserted in the code above).

### Solution 16: Does It Contain

```js
const assert = require('node:assert/strict');

function mentionsSale(message) {
  return message.includes('sale');
}

assert.equal(mentionsSale('Big sale today'), true);
assert.equal(mentionsSale('Big Sale today'), false); // edge case: a capital S is a different character
assert.equal(mentionsSale('wholesale prices'), true); // additional test: found inside a longer word
assert.equal(mentionsSale(''), false);
console.log('Solution 16: all tests passed');
```

**Approach:** `includes` slides the search text along the message and answers `true` as soon as every character matches at some position. The method returns a boolean, so the function can return it directly, without any extra comparison.

**Dry run:** the call `mentionsSale('wholesale prices')`.

| Step | Where `sale` is compared | Match? |
|---|---|---|
| 1 | position 0: `whol` | no |
| 2 | positions 1 to 4: `hole` | no |
| 3 | positions 2 to 5: `oles` | no |
| 4 | positions 3 to 6: `lesa` | no |
| 5 | positions 4 to 7: `esal` | no |
| 6 | positions 5 to 8: `sale` | yes, so `includes` answers `true` |

**Time complexity:** O(n * m) in the simple picture above, where n is the length of the message and m the length of the search text (here 4). Real engines are faster; for a short fixed search text it is effectively O(n).

**Space complexity:** O(1) auxiliary.

**Edge cases:** The empty message has no room for `sale`, so the answer is `false`. Matching is case-sensitive.

**Additional test:** `mentionsSale('wholesale prices')` returns `true` (also asserted in the code above).

### Solution 17: Does It Start With

```js
const assert = require('node:assert/strict');

function isSecureUrl(url) {
  return url.startsWith('https://');
}

assert.equal(isSecureUrl('https://example.com'), true);
assert.equal(isSecureUrl('http://example.com'), false);
assert.equal(isSecureUrl('see https://example.com'), false); // edge case: present, but not at the start
assert.equal(isSecureUrl('https://'), true); // additional test: the prefix alone
console.log('Solution 17: all tests passed');
```

**Approach:** `startsWith` compares the first characters of the text with the given prefix, one by one, and answers `true` only if all of them match. It never looks further into the text, which is why the third example gives `false`.

**Dry run:** the call `isSecureUrl('http://example.com')`.

| Step | Prefix character | URL character | Same? |
|---|---|---|---|
| 1 | `h` | `h` | yes |
| 2 | `t` | `t` | yes |
| 3 | `t` | `t` | yes |
| 4 | `p` | `p` | yes |
| 5 | `s` | `:` | **no**, so `startsWith` answers `false` |

**Time complexity:** O(m), where m is the length of the prefix (8 here). Only the prefix is compared.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A text shorter than the prefix gives `false`. The prefix alone gives `true`.

**Additional test:** `isSecureUrl('https://')` returns `true` (also asserted in the code above).

### Solution 18: Does It End With

```js
const assert = require('node:assert/strict');

function isPngFile(fileName) {
  return fileName.endsWith('.png');
}

assert.equal(isPngFile('photo.png'), true);
assert.equal(isPngFile('photo.png.zip'), false); // edge case: contains .png but does not end with it
assert.equal(isPngFile('PHOTO.PNG'), false); // additional test: capitals are different characters
assert.equal(isPngFile('.png'), true);
console.log('Solution 18: all tests passed');
```

**Approach:** `endsWith` compares the last characters of the text with the given ending. It is the mirror image of `startsWith`, and it answers a boolean that the function returns directly.

**Dry run:** the call `isPngFile('photo.png.zip')`.

| Step | Last 4 characters of the name | Ending being checked | Same? |
|---|---|---|---|
| 1 | `.zip` | `.png` | no, so the answer is `false` |

For `'photo.png'` the last 4 characters are `.png`, which match, so the answer is `true`.

**Time complexity:** O(m), where m is the length of the ending (4). Only the end of the text is compared.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A name shorter than the ending gives `false`. The ending alone, `'.png'`, gives `true`.

**Additional test:** `isPngFile('PHOTO.PNG')` returns `false` (also asserted in the code above).

### Solution 19: Where Is the At Sign

```js
const assert = require('node:assert/strict');

function positionOfAt(email) {
  return email.indexOf('@');
}

assert.equal(positionOfAt('maya@school.org'), 4);
assert.equal(positionOfAt('mayaschool.org'), -1); // edge case: not found
assert.equal(positionOfAt('@x'), 0); // additional test: position 0 is a real answer
assert.equal(positionOfAt('a@b@c'), 1); // only the first one is reported
console.log('Solution 19: all tests passed');
```

**Approach:** `indexOf` scans from the left and returns the index of the first match. `-1` means "not found", chosen because no real index is negative. The first match wins, so a second `@` is never reported.

**Dry run:** the call `positionOfAt('maya@school.org')`.

| Index | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Character | `m` | `a` | `y` | `a` | `@` |
| Match with `@`? | no | no | no | no | **yes** |

The scan stops at index 4 and `indexOf` hands back `4`.

**Time complexity:** O(n), where n is the length of the text: in the worst case every position is inspected.

**Space complexity:** O(1) auxiliary.

**Edge cases:** No `@` gives `-1`. An `@` at the start gives `0`, which is **not** the same as "not found".

**Additional test:** `positionOfAt('@x')` returns `0` (also asserted in the code above).

### Solution 20: Repeat Yourself

```js
const assert = require('node:assert/strict');

function makeDivider(symbol, width) {
  return symbol.repeat(width);
}

assert.equal(makeDivider('-', 5), '-----');
assert.equal(makeDivider('*', 0), ''); // edge case: zero copies
assert.equal(makeDivider('ab', 3), 'ababab'); // additional test: a two-character symbol
assert.equal(makeDivider('=', 1), '=');
console.log('Solution 20: all tests passed');
```

**Approach:** `repeat(count)` builds a new string from `count` copies of the text, so the function is one line. The alternative, adding `symbol` many times with `+`, would need a loop that this lesson does not use.

**Dry run:** the call `makeDivider('ab', 3)`.

| Step | Copies made so far | Text so far |
|---|---|---|
| 1 | 1 | `ab` |
| 2 | 2 | `abab` |
| 3 | 3 | `ababab` |

**Time complexity:** O(n), where n is the length of the result (`symbol.length * width`): each character of the result is produced once.

**Space complexity:** O(n) for the new string; O(1) auxiliary.

**Edge cases:** A width of 0 gives `''`. A negative width would raise a `RangeError`, so the constraints exclude it.

**Additional test:** `makeDivider('ab', 3)` returns `'ababab'` (also asserted in the code above).

### Solution 21: Pad with Zeros

```js
const assert = require('node:assert/strict');

function invoiceNumber(number) {
  const digits = String(number);
  return digits.padStart(5, '0');
}

assert.equal(invoiceNumber(7), '00007');
assert.equal(invoiceNumber(12345), '12345'); // edge case: already five digits, nothing added
assert.equal(invoiceNumber(0), '00000'); // edge case: zero becomes the text '0' first
assert.equal(invoiceNumber(450), '00450'); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** `String(number)` converts the number to text, which has the string methods. `padStart(5, '0')` then adds `0` characters at the start until the text is 5 characters long. The `5` is the final length, so the number of zeros added is `5 - digits.length`.

**Dry run:** the call `invoiceNumber(450)`.

| Step | Line | `digits` | Characters in `digits` |
|---|---|---|---|
| 1 | the call starts | (none) | |
| 2 | `const digits = String(number);` | `'450'` | 3 |
| 3 | `digits.padStart(5, '0')` needs 5 - 3 = 2 more characters | `'00450'` | 5 |
| 4 | `return` hands back the padded text | | |

**Time complexity:** O(1) for numbers of at most five digits; generally O(n), where n is the length of the result.

**Space complexity:** O(n) for the new string; O(1) auxiliary.

**Edge cases:** Zero gives five zeros. A number that already has five digits is returned as text without change. Calling `number.padStart` without `String(...)` would raise a `TypeError`.

**Additional test:** `invoiceNumber(450)` returns `'00450'` (also asserted in the code above).

### Solution 22: Dotted Menu Line

```js
const assert = require('node:assert/strict');

function menuLine(dish, price) {
  const dishColumn = dish.padEnd(12, '.');
  const priceColumn = String(price).padStart(4);
  return dishColumn + priceColumn;
}

assert.equal(menuLine('Soup', 5), 'Soup........   5');
assert.equal(menuLine('Pasta', 12), 'Pasta.......  12');
assert.equal(menuLine('Tomato soup', 120), 'Tomato soup. 120'); // additional test: only one dot needed
assert.equal(menuLine('', 0).length, 16); // edge case: empty dish, the line is still 16 characters
console.log('Solution 22: all tests passed');
```

**Approach:** Each column is built on its own. `padEnd(12, '.')` fills the right side of the dish name with dots up to 12 characters. `String(price).padStart(4)` fills the left side of the price with spaces (the default fill) up to 4 characters, which pushes the digits to the right edge. Joining two fixed-width columns always gives a 16-character line.

**Dry run:** the call `menuLine('Soup', 5)`.

| Step | Line | Value | Length |
|---|---|---|---|
| 1 | `dish.padEnd(12, '.')` adds 12 - 4 = 8 dots | `Soup........` | 12 |
| 2 | `String(price)` | `5` | 1 |
| 3 | `.padStart(4)` adds 4 - 1 = 3 spaces at the start | `   5` | 4 |
| 4 | `dishColumn + priceColumn` | `Soup........   5` | 16 |

**Time complexity:** O(1) here, since the line has a fixed width of 16 characters.

**Space complexity:** O(1) auxiliary.

**Edge cases:** A dish of exactly 12 characters gets no dots. A price with three digits fills three of the four price positions. An empty dish is 12 dots.

**Additional test:** `menuLine('Tomato soup', 120)` returns `'Tomato soup. 120'` (also asserted in the code above).

### Solution 23: Replace the First Match

```js
const assert = require('node:assert/strict');

function repaintFirstRed(sentence) {
  return sentence.replace('red', 'blue');
}

assert.equal(repaintFirstRed('red car, red bike'), 'blue car, red bike');
assert.equal(repaintFirstRed('green car'), 'green car'); // edge case: no match leaves the text as it was
assert.equal(repaintFirstRed('tired'), 'tiblue'); // additional test: matches letters, even inside a word
assert.equal(repaintFirstRed(''), '');
console.log('Solution 23: all tests passed');
```

**Approach:** `replace` searches from the left for the first place where the find text appears, builds a new string with the replacement in its place, and stops. The original sentence is not changed. It compares characters and has no idea what a "word" is, so `tired` is changed too.

**Dry run:** the call `repaintFirstRed('red car, red bike')`.

| Step | What happens | Result |
|---|---|---|
| 1 | search from the left: `red` is found at index 0 | |
| 2 | the three characters at index 0 to 2 are swapped for `blue` | `blue car, red bike` |
| 3 | the search stops; the `red` at index 9 is never visited | `blue car, red bike` |

**Time complexity:** O(n), where n is the length of the sentence: one search plus one copy.

**Space complexity:** O(n) for the new string; O(1) auxiliary.

**Edge cases:** No match returns an equal text (a copy, since strings are never changed in place). The empty sentence gives `''`.

**Additional test:** `repaintFirstRed('tired')` returns `'tiblue'` (also asserted in the code above).

### Solution 24: Fix the Single Replace

```js
const assert = require('node:assert/strict');

function dashesToSpaces(slug) {
  return slug.replaceAll('-', ' ');
}

assert.equal(dashesToSpaces('my-first-blog-post'), 'my first blog post');
assert.equal(dashesToSpaces('nodashes'), 'nodashes'); // edge case: nothing to replace
assert.equal(dashesToSpaces('-'), ' '); // additional test: a single dash
assert.equal(dashesToSpaces('a--b'), 'a  b'); // neighbouring dashes each become a space
console.log('Solution 24: all tests passed');
```

**Approach:** The bug was `replace`, which stops after the first match. `replaceAll` takes the same two inputs and changes every match. Reading the bug report ("only the first dash changed") points straight at the difference between the two methods.

**Dry run:** the call `dashesToSpaces('my-first-blog-post')`.

| Step | What happens | Text afterwards |
|---|---|---|
| 1 | the dash at index 2 becomes a space | `my first-blog-post` |
| 2 | the dash at index 8 becomes a space | `my first blog-post` |
| 3 | the dash at index 13 becomes a space | `my first blog post` |
| 4 | no dashes remain; the new text is returned | `my first blog post` |

**Time complexity:** O(n), where n is the length of the text.

**Space complexity:** O(n) for the new string; O(1) auxiliary.

**Edge cases:** No dashes returns an equal text. Dashes next to each other each become their own space.

**Additional test:** `dashesToSpaces('-')` returns `' '` (also asserted in the code above).

### Solution 25: Fix the Ignored Results

```js
const assert = require('node:assert/strict');

function normalizeUsername(rawName) {
  const trimmed = rawName.trim();
  const lower = trimmed.toLowerCase();
  return lower;
}

assert.equal(normalizeUsername('  Maya '), 'maya');
assert.equal(normalizeUsername('   '), ''); // edge case: only spaces
assert.equal(normalizeUsername('ANA'), 'ana'); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** `rawName.trim()` returns a new string and leaves `rawName` as it was, so the lines in the starter code did their work and then lost the answers. The fix stores each new string in a `const` box, and the second step reads the first box.

**Dry run:** the call `normalizeUsername('  Maya ')`. Brackets only mark the ends of the text.

| Step | Line | `rawName` | `trimmed` | `lower` |
|---|---|---|---|---|
| 1 | the call starts | `[  Maya ]` | (none) | (none) |
| 2 | `const trimmed = rawName.trim();` | `[  Maya ]` | `[Maya]` | (none) |
| 3 | `const lower = trimmed.toLowerCase();` | `[  Maya ]` | `[Maya]` | `[maya]` |
| 4 | `return lower;` hands back `maya` | `[  Maya ]` | `[Maya]` | `[maya]` |

**Time complexity:** O(n), where n is the length of the text: each method makes one pass.

**Space complexity:** O(n) for the new strings; O(1) auxiliary boxes (two of them).

**Edge cases:** Only spaces gives `''`. The original `rawName` is never altered.

**Additional test:** `normalizeUsername('ANA')` returns `'ana'` (also asserted in the code above).

#### Improved approach: chain the methods

```js
const assert = require('node:assert/strict');

function normalizeUsername(rawName) {
  return rawName.trim().toLowerCase();
}

assert.equal(normalizeUsername('  Maya '), 'maya');
assert.equal(normalizeUsername('   '), '');
assert.equal(normalizeUsername('ANA'), 'ana');
console.log('Solution 25 (chain): all tests passed');
```

**Trade-offs:** A chain passes each new string straight to the next method, so no named boxes are needed. Named boxes make each step visible while you are learning; a chain of two or three methods is the usual style once the steps are familiar. Both are O(n).

### Solution 26: Fix the Frozen Letter

```js
const assert = require('node:assert/strict');

function replaceFirstLetter(text, letter) {
  return letter + text.slice(1);
}

assert.equal(replaceFirstLetter('planet', 's'), 'slanet');
assert.equal(replaceFirstLetter('a', 'b'), 'b'); // edge case: a one-letter text
assert.equal(replaceFirstLetter('cat', 'b'), 'bat'); // additional test
const original = 'planet';
replaceFirstLetter(original, 's');
assert.equal(original, 'planet'); // the original string is never changed
console.log('Solution 26: all tests passed');
```

**Approach:** Strings are immutable, so there is no way to overwrite one letter in place. Instead, build a new string: the replacement letter, then everything after the first letter (`text.slice(1)`). The old string stays exactly as it was, which the last test confirms.

**Dry run:** the call `replaceFirstLetter('planet', 's')`.

| Step | Expression | Value |
|---|---|---|
| 1 | the call starts | `text` is `planet`, `letter` is `s` |
| 2 | `text.slice(1)` keeps everything from mark 1 | `lanet` |
| 3 | `letter + 'lanet'` | `slanet` |
| 4 | `return` hands back the new string; `text` is still `planet` | `slanet` |

**Time complexity:** O(n), where n is the length of `text`: the remaining characters are copied.

**Space complexity:** O(n) for the new string; O(1) auxiliary.

**Edge cases:** For a one-character text, `slice(1)` is `''`, so the result is just the letter. An empty text is excluded by the constraints.

**Additional test:** `replaceFirstLetter('cat', 'b')` returns `'bat'` (also asserted in the code above).

### Solution 27: Compare Ignoring Capitals

```js
const assert = require('node:assert/strict');

function sameWord(first, second) {
  return first.toLowerCase() === second.toLowerCase();
}

assert.equal(sameWord('Maya', 'MAYA'), true);
assert.equal(sameWord('Maya', 'Maia'), false);
assert.equal(sameWord('a', 'a '), false); // edge case: a trailing space is a real character
assert.equal(sameWord('', ''), true); // additional test: two empty strings
console.log('Solution 27: all tests passed');
```

**Approach:** `===` is case-sensitive, so the two texts must first be put in the same case. Both are converted to lowercase, which produces two new strings (the inputs are untouched), and those are compared. Only letters change; spaces and punctuation stay.

**Dry run:** the call `sameWord('Maya', 'MAYA')`.

| Step | Expression | Value |
|---|---|---|
| 1 | `first.toLowerCase()` | `maya` |
| 2 | `second.toLowerCase()` | `maya` |
| 3 | `'maya' === 'maya'` (same four characters) | `true` |

**Time complexity:** O(n), where n is the longer length: both texts are converted and compared once.

**Space complexity:** O(n) for the two lowercase copies; O(1) auxiliary boxes.

**Edge cases:** Two empty strings are equal. A trailing space makes the texts different.

**Additional test:** `sameWord('', '')` returns `true` (also asserted in the code above).

### Solution 28: Dictionary Order

```js
const assert = require('node:assert/strict');

function comesBefore(first, second) {
  return first.toLowerCase() < second.toLowerCase();
}

assert.equal(comesBefore('apple', 'Banana'), true);
assert.equal(comesBefore('Zebra', 'apple'), false);
assert.equal(comesBefore('app', 'apple'), true); // additional test: a prefix comes first
assert.equal(comesBefore('same', 'SAME'), false); // edge case: equal words, neither is earlier
assert.equal('Zebra' < 'apple', true); // the trap: without lowercasing, capitals sort first
console.log('Solution 28: all tests passed');
```

**Approach:** `<` on two strings walks along both at the same time. At the first position where the characters differ, the one with the smaller character comes first; if one text runs out first, the shorter one comes first. Every capital letter sorts before every small letter, so lowercasing both sides gives a normal dictionary order.

**Dry run:** the call `comesBefore('Zebra', 'apple')`.

| Step | Expression | Value |
|---|---|---|
| 1 | `first.toLowerCase()` | `zebra` |
| 2 | `second.toLowerCase()` | `apple` |
| 3 | first characters: `z` against `a` differ, and `z` is after `a` | |
| 4 | `'zebra' < 'apple'` | `false` |

**Time complexity:** O(n), where n is the length of the shorter text (the comparison stops at the first difference); the lowercase copies cost O(n) each.

**Space complexity:** O(n) for the lowercase copies; O(1) auxiliary boxes.

**Edge cases:** Identical words in different cases give `false`. A text that is the beginning of the other comes first.

**Additional test:** `comesBefore('app', 'apple')` returns `true` (also asserted in the code above).

### Solution 29: Text Is Not a Number

```js
const assert = require('node:assert/strict');

function isSmallerNumber(firstText, secondText) {
  return Number(firstText) < Number(secondText);
}

assert.equal(isSmallerNumber('9', '10'), true);
assert.equal(isSmallerNumber('10', '9'), false);
assert.equal(isSmallerNumber('2.5', '10'), true); // additional test: text order would say false
assert.equal(isSmallerNumber('-1', '-10'), false); // edge case: negative numbers
assert.equal('10' < '9', true); // as text, "10" really does come before "9"
console.log('Solution 29: all tests passed');
```

**Approach:** `<` between two strings compares characters, not amounts. `Number(...)` converts each text to a real number, and `<` between numbers compares amounts. The last assertion shows the trap the conversion avoids.

**Dry run:** the call `isSmallerNumber('10', '9')`.

| Step | Expression | Value |
|---|---|---|
| 1 | text comparison, for contrast: `'1'` against `'9'` | `'10' < '9'` is `true` (wrong for numbers) |
| 2 | `Number('10')` | `10` |
| 3 | `Number('9')` | `9` |
| 4 | `10 < 9` | `false` (the answer) |

**Time complexity:** O(n), where n is the total length of the two texts (each is read once to convert it).

**Space complexity:** O(1) auxiliary: two numbers.

**Edge cases:** Equal numbers give `false`. Negative numbers compare by value (`-1` is greater than `-10`). The constraints promise valid number texts; `Number('abc')` would give `NaN`, and every comparison with `NaN` is `false`.

**Additional test:** `isSmallerNumber('2.5', '10')` returns `true` (also asserted in the code above).

### Solution 30: Capitalize a Word

```js
const assert = require('node:assert/strict');

function capitalize(word) {
  const firstLetter = word[0].toUpperCase();
  const restOfWord = word.slice(1).toLowerCase();
  return firstLetter + restOfWord;
}

assert.equal(capitalize('mAYA'), 'Maya');
assert.equal(capitalize('a'), 'A'); // edge case: the rest is empty
assert.equal(capitalize('PLANET'), 'Planet'); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** Split the word at mark 1. The first letter is read with `word[0]` and made a capital; the remainder comes from `word.slice(1)` and is made small. Joining the two new strings gives the result. The original word is never changed.

**Dry run:** the call `capitalize('mAYA')`.

| Step | Line | `firstLetter` | `restOfWord` |
|---|---|---|---|
| 1 | the call starts | (none) | (none) |
| 2 | `word[0].toUpperCase()`: `m` becomes `M` | `M` | (none) |
| 3 | `word.slice(1)` is `AYA`; `.toLowerCase()` makes it `aya` | `M` | `aya` |
| 4 | `firstLetter + restOfWord` | `M` | `aya` |
| 5 | `return` hands back `Maya` | | |

**Time complexity:** O(n), where n is the length of the word: the rest is copied and converted once.

**Space complexity:** O(n) for the new strings; O(1) auxiliary boxes.

**Edge cases:** A one-letter word has an empty rest. An empty word would make `word[0]` `undefined`, and calling `toUpperCase` on it would raise a `TypeError`; the constraints exclude it.

**Additional test:** `capitalize('PLANET')` returns `'Planet'` (also asserted in the code above).

#### Improved approach: a version that survives the empty word

```js
const assert = require('node:assert/strict');

function capitalize(word) {
  return word.charAt(0).toUpperCase() + word.slice(1).toLowerCase();
}

assert.equal(capitalize('mAYA'), 'Maya');
assert.equal(capitalize('a'), 'A');
assert.equal(capitalize(''), ''); // charAt(0) of an empty text is '', not undefined
console.log('Solution 30 (charAt): all tests passed');
```

**Trade-offs:** `charAt(0)` returns `''` when there is no first character, while `word[0]` returns `undefined`, which has no `toUpperCase`. The `charAt` version therefore never crashes, at the cost of hiding an empty input. Both are O(n).

### Solution 31: Plus Reads Left to Right

```js
const assert = require('node:assert/strict');

function totalSentence(apples, oranges) {
  return `Total fruit: ${apples + oranges}`;
}

assert.equal(totalSentence(3, 4), 'Total fruit: 7');
assert.equal(totalSentence(0, 0), 'Total fruit: 0'); // edge case
assert.equal(totalSentence(10, 5), 'Total fruit: 15'); // additional test
assert.equal('Total fruit: ' + 3 + 4, 'Total fruit: 34'); // the bug: each number is joined as text
console.log('Solution 31: all tests passed');
```

**Approach:** In `'Total fruit: ' + apples + oranges`, `+` works from left to right, so the first `+` already has text on its left and joins `3` as text; the second `+` joins `4` as text. Inside a template hole, `apples + oranges` is a complete expression of its own, so it is added as numbers first and the single result is inserted.

**Dry run:** left to right, for 3 and 4.

| Step | Version A (the bug) | Value | Version B (the fix) | Value |
|---|---|---|---|---|
| 1 | `'Total fruit: ' + apples` | `Total fruit: 3` (text) | hole: `apples + oranges` | `7` (number) |
| 2 | previous result `+ oranges` | `Total fruit: 34` | join `Total fruit: ` and the hole's text | `Total fruit: 7` |

**Time complexity:** O(n), where n is the length of the finished sentence.

**Space complexity:** O(n) for the new string; O(1) auxiliary.

**Edge cases:** Zeros work normally. Whole numbers only; the constraints avoid decimal rounding surprises.

**Additional test:** `totalSentence(10, 5)` returns `'Total fruit: 15'` (also asserted in the code above).

#### Improved approach: parentheses

```js
const assert = require('node:assert/strict');

function totalSentence(apples, oranges) {
  return 'Total fruit: ' + (apples + oranges);
}

assert.equal(totalSentence(3, 4), 'Total fruit: 7');
assert.equal(totalSentence(0, 0), 'Total fruit: 0');
assert.equal(totalSentence(10, 5), 'Total fruit: 15');
console.log('Solution 31 (parentheses): all tests passed');
```

**Trade-offs:** Parentheses are worked out first, so the numbers are added before they meet the text. The template literal states the same idea with less punctuation, and it is the style used for building longer sentences. Both run in O(n).

### Solution 32: Safe Letter Lookup

```js
const assert = require('node:assert/strict');

function letterAt(text, position) {
  return text.charAt(position);
}

assert.equal(letterAt('Maya', 1), 'a');
assert.equal(letterAt('Maya', 9), ''); // edge case: beyond the end
assert.equal(letterAt('Maya', -1), ''); // edge case: before the start
assert.equal(letterAt('', 0), '');
assert.equal(`[${letterAt('Maya', 9)}]`, '[]'); // additional test: safe to place inside text
assert.equal(`[${'Maya'[9]}]`, '[undefined]'); // the square-bracket version prints "undefined"
console.log('Solution 32: all tests passed');
```

**Approach:** `charAt(position)` always returns a string: the character, or `''` if the position is not a valid index. Square brackets return `undefined`, which is not a string and shows up as the word `undefined` once placed inside a sentence. `charAt` does not treat negative numbers as counting from the end (unlike `at`), so `-1` gives `''`.

**Dry run:** the calls `letterAt('Maya', 1)` and `letterAt('Maya', 9)`.

| Index | 0 | 1 | 2 | 3 | 9 |
|---|---|---|---|---|---|
| Character | `M` | `a` | `y` | `a` | no such position |
| `charAt` returns | `'M'` | `'a'` | `'y'` | `'a'` | `''` |
| `[ ]` returns | `'M'` | `'a'` | `'y'` | `'a'` | `undefined` |

So `letterAt('Maya', 1)` is `'a'` and `letterAt('Maya', 9)` is `''`.

**Time complexity:** O(1). One position is read.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Too large, negative, and empty-text cases all give `''`. A non-whole position such as `1.5` is rounded down by `charAt`, which the problem does not test.

**Additional test:** `` `[${letterAt('Maya', 9)}]` `` returns `'[]'` (also asserted in the code above).

### Solution 33: Slice or Substring

```js
const assert = require('node:assert/strict');

function sliceMatchesSubstring(text, start, end) {
  return text.slice(start, end) === text.substring(start, end);
}

assert.equal(sliceMatchesSubstring('planet', 1, 4), true);
assert.equal(sliceMatchesSubstring('planet', 4, 1), false); // substring swaps the numbers
assert.equal(sliceMatchesSubstring('planet', -3, 6), false); // substring treats -3 as 0
assert.equal(sliceMatchesSubstring('planet', 2, 2), true); // edge case: an empty piece in both
assert.equal(sliceMatchesSubstring('planet', 0, 100), true); // additional test: both clamp to the end
console.log('Solution 33: all tests passed');
```

**Approach:** Compute both pieces and compare them with `===`. The assertions document the rules: when `start > end`, `substring` swaps the two numbers; a negative number is treated as 0 by `substring` but counted from the right end by `slice`. Because `slice` follows one rule for every input, this course prefers it.

**Dry run:** the call `sliceMatchesSubstring('planet', 4, 1)`.

| Step | Expression | Value |
|---|---|---|
| 1 | `text.slice(4, 1)`: the start mark is after the end mark | `''` |
| 2 | `text.substring(4, 1)` swaps the numbers into `(1, 4)` | `'lan'` |
| 3 | `'' === 'lan'` | `false` |

For the call with `(-3, 6)`, `slice` counts 3 from the right (mark 3) and gives `'net'`, while `substring` reads `-3` as 0 and gives `'planet'`.

**Time complexity:** O(n), where n is the length of the text: two pieces are copied and compared.

**Space complexity:** O(n) for the two pieces; O(1) auxiliary boxes.

**Edge cases:** When `start` equals `end` both pieces are empty. An `end` beyond the length is clamped to the length by both methods.

**Additional test:** `sliceMatchesSubstring('planet', 0, 100)` returns `true` (also asserted in the code above).

### Solution 34: Mask the Card Number

```js
const assert = require('node:assert/strict');

function maskCardNumber(cardNumber) {
  const visibleDigits = cardNumber.slice(-4);
  return visibleDigits.padStart(cardNumber.length, '*');
}

assert.equal(maskCardNumber('1234567812345678'), '************5678');
assert.equal(maskCardNumber('1234'), '1234'); // edge case: nothing to hide
assert.equal(maskCardNumber('12345'), '*2345'); // additional test: one star
console.log('Solution 34: all tests passed');
```

**Approach:** `slice(-4)` keeps the last four characters. `padStart` then adds `*` at the front until the text is as long as the original card number, so the answer keeps the original length. The length is read from the original, because `visibleDigits` is only four characters long.

**Dry run:** the call `maskCardNumber('1234567812345678')`.

| Step | Expression | Value | Length |
|---|---|---|---|
| 1 | `cardNumber.length` | 16 | |
| 2 | `cardNumber.slice(-4)` | `5678` | 4 |
| 3 | `visibleDigits.padStart(16, '*')` adds 16 - 4 = 12 stars | `************5678` | 16 |

**Time complexity:** O(n), where n is the length of the card number: the result is built once.

**Space complexity:** O(n) for the result; O(1) auxiliary boxes.

**Edge cases:** A four-character number needs no stars. A five-character number gets one.

**Additional test:** `maskCardNumber('12345')` returns `'*2345'` (also asserted in the code above).

### Solution 35: Reorder a Date

```js
const assert = require('node:assert/strict');

function dayMonthYear(isoDate) {
  const year = isoDate.slice(0, 4);
  const month = isoDate.slice(5, 7);
  const day = isoDate.slice(8);
  return `${day}/${month}/${year}`;
}

assert.equal(dayMonthYear('2026-10-26'), '26/10/2026');
assert.equal(dayMonthYear('1999-01-05'), '05/01/1999'); // leading zeros stay: the pieces are text
assert.equal(dayMonthYear('2000-12-31'), '31/12/2000'); // additional test
console.log('Solution 35: all tests passed');
```

**Approach:** The shape never changes, so every part sits at fixed positions. Cutting between marks 0 and 4 gives the year, between 5 and 7 the month, and from 8 to the end the day. Marks 4 and 7 lie before the dashes, and the cuts at 5 and 8 skip them. A template literal puts the three pieces in the new order.

**Dry run:** the call `dayMonthYear('2026-10-26')`.

```text
 | 2 | 0 | 2 | 6 | - | 1 | 0 | - | 2 | 6 |
 0   1   2   3   4   5   6   7   8   9   10
```

| Step | Line | Marks used | Result |
|---|---|---|---|
| 1 | `slice(0, 4)` | 0 to 4 | `year` is `2026` |
| 2 | `slice(5, 7)` | 5 to 7 | `month` is `10` |
| 3 | `slice(8)` | 8 to the end | `day` is `26` |
| 4 | `${day}/${month}/${year}` | | `26/10/2026` |

**Time complexity:** O(1). The input always has 10 characters.

**Space complexity:** O(1) auxiliary: three short strings.

**Edge cases:** Months and days below 10 keep their leading zero because they are text. The constraints guarantee the exact shape.

**Additional test:** `dayMonthYear('2000-12-31')` returns `'31/12/2000'` (also asserted in the code above).

### Solution 36: Remove a Range

```js
const assert = require('node:assert/strict');

function removeRange(text, start, end) {
  const before = text.slice(0, start);
  const after = text.slice(end);
  return before + after;
}

assert.equal(removeRange('planet', 1, 4), 'pet');
assert.equal(removeRange('abc', 0, 3), ''); // edge case: everything removed
assert.equal(removeRange('abc', 2, 2), 'abc'); // edge case: an empty range removes nothing
assert.equal(removeRange('planet', 0, 2), 'anet'); // additional test: remove from the start
console.log('Solution 36: all tests passed');
```

**Approach:** Strings cannot be edited, so deletion builds a new string from what is **kept**: everything before the range (`slice(0, start)`) and everything from `end` on (`slice(end)`). The removed characters, between the two marks, are simply never copied.

**Dry run:** the call `removeRange('planet', 1, 4)`.

```text
 | p | l | a | n | e | t |
 0   1   2   3   4   5   6
```

| Step | Line | Marks | Value |
|---|---|---|---|
| 1 | `text.slice(0, start)` | 0 to 1 | `before` is `p` |
| 2 | `text.slice(end)` | 4 to the end | `after` is `et` |
| 3 | `before + after` | | `pet` |

The characters `l`, `a`, `n` (between marks 1 and 4) were never copied.

**Time complexity:** O(n), where n is the length of the text: every kept character is copied once.

**Space complexity:** O(n) for the new string; O(1) auxiliary boxes.

**Edge cases:** `start` equal to `end` keeps everything. Removing from 0 to the length gives `''`.

**Additional test:** `removeRange('planet', 0, 2)` returns `'anet'` (also asserted in the code above).

### Solution 37: File Extension

```js
const assert = require('node:assert/strict');

function fileExtension(fileName) {
  const lastDot = fileName.lastIndexOf('.');
  return fileName.slice(lastDot + 1);
}

assert.equal(fileExtension('photo.png'), 'png');
assert.equal(fileExtension('archive.tar.gz'), 'gz'); // additional test: the LAST dot decides
assert.equal(fileExtension('notes.'), ''); // edge case: nothing after the dot
assert.equal(fileExtension('.gitignore'), 'gitignore'); // a leading dot counts as the only dot
console.log('Solution 37: all tests passed');
```

**Approach:** `lastIndexOf('.')` returns the position of the last dot. The extension begins one position later, so `slice(lastDot + 1)` keeps everything from there to the end. Using `indexOf` instead would find the **first** dot and return `tar.gz` for the second example.

**Dry run:** the call `fileExtension('archive.tar.gz')`.

```text
 a  r  c  h  i  v  e  .  t  a  r  .  g  z
 0  1  2  3  4  5  6  7  8  9  10 11 12 13
```

| Step | Line | Value |
|---|---|---|
| 1 | `fileName.lastIndexOf('.')`: the dots are at 7 and 11, the last is 11 | `lastDot` is 11 |
| 2 | `lastDot + 1` | 12 |
| 3 | `fileName.slice(12)`: positions 12 and 13 | `gz` |

**Time complexity:** O(n), where n is the length of the file name: one search plus one copy.

**Space complexity:** O(n) in the worst case for the new string; O(1) auxiliary.

**Edge cases:** A dot at the very end gives `''`. Without any dot, `lastIndexOf` would return `-1` and `slice(0)` would return the whole name, so the constraints promise a dot.

**Additional test:** `fileExtension('archive.tar.gz')` returns `'gz'` (also asserted in the code above).

### Solution 38: Insert at a Position

```js
const assert = require('node:assert/strict');

function insertAt(text, position, piece) {
  const left = text.slice(0, position);
  const right = text.slice(position);
  return left + piece + right;
}

assert.equal(insertAt('planet', 3, 'XY'), 'plaXYnet');
assert.equal(insertAt('abc', 0, 'Z'), 'Zabc'); // edge case: at the very start
assert.equal(insertAt('abc', 3, 'Z'), 'abcZ'); // edge case: at the very end
assert.equal(insertAt('', 0, 'Z'), 'Z'); // additional test: an empty text
console.log('Solution 38: all tests passed');
```

**Approach:** Cut the original at mark `position` into a left part and a right part. Those two parts together are the whole original text, so joining them with `piece` in the middle inserts the piece. At position 0 the left part is empty; at `text.length` the right part is empty.

**Dry run:** the call `insertAt('planet', 3, 'XY')`.

| Step | Line | Marks | Value |
|---|---|---|---|
| 1 | `text.slice(0, position)` | 0 to 3 | `left` is `pla` |
| 2 | `text.slice(position)` | 3 to the end | `right` is `net` |
| 3 | `left + piece + right` | | `plaXYnet` |

**Time complexity:** O(n + m), where n is the length of the text and m the length of the piece: every character is copied once.

**Space complexity:** O(n + m) for the new string; O(1) auxiliary boxes.

**Edge cases:** Position 0 and position `text.length` both work with no special handling. An empty text with position 0 returns the piece itself.

**Additional test:** `insertAt('', 0, 'Z')` returns `'Z'` (also asserted in the code above).

### Solution 39: Between Brackets

```js
const assert = require('node:assert/strict');

function insideBrackets(text) {
  const openPosition = text.indexOf('[');
  const closePosition = text.indexOf(']');
  return text.slice(openPosition + 1, closePosition);
}

assert.equal(insideBrackets('call [123] now'), '123');
assert.equal(insideBrackets('[x]'), 'x');
assert.equal(insideBrackets('a[]b'), ''); // edge case: nothing between the brackets
assert.equal(insideBrackets('[ab cd]'), 'ab cd'); // additional test: spaces inside are kept
console.log('Solution 39: all tests passed');
```

**Approach:** Two `indexOf` calls locate the brackets. The wanted text starts just **after** the opening bracket (`openPosition + 1`) and stops at the closing bracket's position, which `slice` excludes. No `-1` handling is needed because the constraints promise both brackets.

**Dry run:** the call `insideBrackets('call [123] now')`.

```text
 c  a  l  l     [  1  2  3  ]     n  o  w
 0  1  2  3  4  5  6  7  8  9  10 11 12 13
```

| Step | Line | Value |
|---|---|---|
| 1 | `text.indexOf('[')` | `openPosition` is 5 |
| 2 | `text.indexOf(']')` | `closePosition` is 9 |
| 3 | `text.slice(5 + 1, 9)`: positions 6, 7, 8 | `123` |

**Time complexity:** O(n), where n is the length of the text: two searches and one copy.

**Space complexity:** O(n) in the worst case for the result; O(1) auxiliary.

**Edge cases:** Adjacent brackets give `''` because `slice(6, 6)` is empty. If a bracket were missing, `indexOf` would answer `-1` and the cut would be wrong, which is why the constraints promise the shape.

**Additional test:** `insideBrackets('[ab cd]')` returns `'ab cd'` (also asserted in the code above).

### Solution 40: Second Occurrence

```js
const assert = require('node:assert/strict');

function secondIndexOf(text, part) {
  const firstIndex = text.indexOf(part);
  return text.indexOf(part, firstIndex + 1);
}

assert.equal(secondIndexOf('banana', 'a'), 3);
assert.equal(secondIndexOf('banana', 'na'), 4);
assert.equal(secondIndexOf('banana', 'b'), -1); // edge case: only one occurrence
assert.equal(secondIndexOf('banana', 'z'), -1); // edge case: none at all
assert.equal(secondIndexOf('aaa', 'aa'), 1); // additional test: overlapping matches count
console.log('Solution 40: all tests passed');
```

**Approach:** Find the first occurrence, then search again starting **one position later**. If there is no first occurrence, `firstIndex` is `-1`, so the second search starts at `-1 + 1 = 0` and also fails with `-1`, which is the right answer, so no special case is needed. A start one position after the first match allows overlapping matches.

**Dry run:** the call `secondIndexOf('banana', 'a')`.

```text
 b  a  n  a  n  a
 0  1  2  3  4  5
```

| Step | Line | Value |
|---|---|---|
| 1 | `text.indexOf('a')` scans from 0 and stops at the first `a` | `firstIndex` is 1 |
| 2 | `firstIndex + 1` | 2 |
| 3 | `text.indexOf('a', 2)` scans from position 2: `n` at 2 is no match, `a` at 3 is a match | 3 |

**Time complexity:** O(n), where n is the length of the text: two searches, each at most one pass.

**Space complexity:** O(1) auxiliary: one number.

**Edge cases:** Zero or one occurrence gives `-1`. Overlapping occurrences (`'aa'` in `'aaa'`) are found.

**Additional test:** `secondIndexOf('aaa', 'aa')` returns `1` (also asserted in the code above).

### Solution 41: Rotate Left

```js
const assert = require('node:assert/strict');

function rotateLeft(text, steps) {
  const shift = steps % text.length;
  return text.slice(shift) + text.slice(0, shift);
}

assert.equal(rotateLeft('abcde', 2), 'cdeab');
assert.equal(rotateLeft('abcde', 0), 'abcde'); // edge case: no rotation
assert.equal(rotateLeft('abcde', 5), 'abcde'); // edge case: a full turn
assert.equal(rotateLeft('abcde', 7), 'cdeab'); // additional test: more than a full turn
assert.equal(rotateLeft('a', 100), 'a'); // one character: every rotation is the same
console.log('Solution 41: all tests passed');
```

**Approach:** Cut the text at mark `shift` into a front part (`slice(0, shift)`) and a back part (`slice(shift)`), then join them in the opposite order: the back part first, the front part last. A shift that is a whole number of turns changes nothing, so the remainder `steps % text.length` replaces `steps`. Without the remainder, `steps` of 7 would give `slice(7)`, which is empty, and `slice(0, 7)`, which is the whole text, so the answer would be wrong.

**Dry run:** the call `rotateLeft('abcde', 7)`.

| Step | Line | Value |
|---|---|---|
| 1 | `steps % text.length` is `7 % 5` | `shift` is 2 |
| 2 | `text.slice(2)` keeps `c`, `d`, `e` | `cde` |
| 3 | `text.slice(0, 2)` keeps `a`, `b` | `ab` |
| 4 | `'cde' + 'ab'` | `cdeab` |

**Time complexity:** O(n), where n is the length of the text: every character is copied once.

**Space complexity:** O(n) for the new string; O(1) auxiliary boxes.

**Edge cases:** A shift of 0 (or a multiple of the length) gives the text itself. The constraints keep the text non-empty, because `steps % 0` would be `NaN`.

**Additional test:** `rotateLeft('abcde', 7)` returns `'cdeab'` (also asserted in the code above).

### Solution 42: Is It a Rotation

```js
const assert = require('node:assert/strict');

function isRotation(first, second) {
  const sameLength = first.length === second.length;
  const doubled = first + first;
  return sameLength && doubled.includes(second);
}

assert.equal(isRotation('abcde', 'cdeab'), true);
assert.equal(isRotation('abcde', 'abced'), false);
assert.equal(isRotation('abc', 'ab'), false); // edge case: 'abcabc' contains 'ab', but the lengths differ
assert.equal(isRotation('', ''), true); // edge case: two empty texts
assert.equal(isRotation('abc', 'abc'), true); // additional test: rotation by 0
console.log('Solution 42: all tests passed');
```

**Approach:** Every rotation of `first` is a window of `first + first`. For example, `abcdeabcde` holds `abcde`, `bcdea`, `cdeab`, `deabc` and `eabcd` as its windows of length 5. So `second` is a rotation exactly when it has the same length as `first` and appears inside the doubled text. The length check rules out texts that are shorter or longer yet still appear inside the doubled text.

**Dry run:** the call `isRotation('abcde', 'cdeab')`.

| Step | Line | Value |
|---|---|---|
| 1 | `first.length === second.length` | `5 === 5`, so `sameLength` is `true` |
| 2 | `first + first` | `abcdeabcde` |
| 3 | `doubled.includes('cdeab')`: found at position 2 | `true` |
| 4 | `sameLength && true` | `true` |

**Time complexity:** O(n) to build the doubled text, where n is the length of `first`, plus the search. A simple search can take O(n²) in the worst case; smarter search methods reach O(n), and engines often use them.

**Space complexity:** O(n) for the doubled text; O(1) other auxiliary boxes.

**Edge cases:** Two empty texts are equal, and `''.includes('')` is `true`. A rotation by 0 is the text itself.

**Additional test:** `isRotation('abc', 'abc')` returns `true` (also asserted in the code above).

### Solution 43: Count a Letter Without a Loop

```js
const assert = require('node:assert/strict');

function countLetter(text, letter) {
  const withoutLetter = text.replaceAll(letter, '');
  return text.length - withoutLetter.length;
}

assert.equal(countLetter('banana', 'a'), 3);
assert.equal(countLetter('banana', 'z'), 0); // edge case: the letter is absent
assert.equal(countLetter('', 'a'), 0); // edge case: empty text
assert.equal(countLetter('Aa', 'a'), 1); // additional test: matching is case-sensitive
assert.equal(countLetter('aaa', 'a'), 3);
console.log('Solution 43: all tests passed');
```

**Approach:** `replaceAll(letter, '')` builds a copy of the text with every occurrence of the letter deleted. Each deleted occurrence removes exactly one character, so `text.length - withoutLetter.length` equals the number of occurrences. No loop is needed because `replaceAll` does the repeating for us.

**Dry run:** the call `countLetter('banana', 'a')`.

| Step | Line | Value | Length |
|---|---|---|---|
| 1 | the call starts | `banana` | 6 |
| 2 | `text.replaceAll('a', '')` deletes the `a` at 1, 3 and 5 | `bnn` | 3 |
| 3 | `text.length - withoutLetter.length` | `6 - 3` | 3 |

**Time complexity:** O(n), where n is the length of the text: one pass to build the shorter copy.

**Space complexity:** O(n) for the shorter copy; O(1) other auxiliary boxes.

**Edge cases:** An absent letter and an empty text both give 0. Capitals are different characters, so `'A'` is not counted when searching for `'a'`.

**Additional test:** `countLetter('Aa', 'a')` returns `1` (also asserted in the code above).

### Solution 44: Count a Substring

```js
const assert = require('node:assert/strict');

function countPart(text, part) {
  const withoutPart = text.replaceAll(part, '');
  const removedCharacters = text.length - withoutPart.length;
  return removedCharacters / part.length;
}

assert.equal(countPart('banana', 'an'), 2);
assert.equal(countPart('aaaa', 'aa'), 2);
assert.equal(countPart('hello', 'xyz'), 0); // edge case: part absent
assert.equal(countPart('aaa', 'aa'), 1); // additional test: matches do not overlap
console.log('Solution 44: all tests passed');
```

**Approach:** Every removed copy shortens the text by `part.length` characters, so the total shortening is always a multiple of `part.length`, and the division is exact. `replaceAll` scans left to right and does not reuse characters from a previous match, which is why the matches are non-overlapping. The one-letter version in Problem 43 is the special case `part.length === 1`.

**Dry run:** the call `countPart('banana', 'an')`.

| Step | Line | Value |
|---|---|---|
| 1 | `text.length` | 6 |
| 2 | `text.replaceAll('an', '')` removes the `an` at 1 and the `an` at 3 | `ba` |
| 3 | `text.length - withoutPart.length` | `6 - 2`, so `removedCharacters` is 4 |
| 4 | `removedCharacters / part.length` | `4 / 2`, which is 2 |

**Time complexity:** O(n), where n is the length of the text (one pass for the replacement).

**Space complexity:** O(n) for the shortened copy; O(1) other auxiliary boxes.

**Edge cases:** No match gives 0. `'aaa'` with `'aa'` gives 1, since the second pair would reuse a letter. An empty `part` is excluded: it would divide by zero.

**Additional test:** `countPart('aaa', 'aa')` returns `1` (also asserted in the code above).

### Solution 45: Five-Letter Palindrome

```js
const assert = require('node:assert/strict');

function isFiveLetterPalindrome(word) {
  const outerPairMatches = word[0] === word[4];
  const innerPairMatches = word[1] === word[3];
  return outerPairMatches && innerPairMatches;
}

assert.equal(isFiveLetterPalindrome('level'), true);
assert.equal(isFiveLetterPalindrome('plane'), false);
assert.equal(isFiveLetterPalindrome('Level'), false); // edge case: capital L is not small l
assert.equal(isFiveLetterPalindrome('abcba'), true); // additional test
assert.equal(isFiveLetterPalindrome('abccb'), false); // outer pair matches, inner pair does not
console.log('Solution 45: all tests passed');
```

**Approach:** A palindrome mirrors around its middle. For five letters the mirror pairs are index 0 with index 4, and index 1 with index 3; index 2 (the middle) pairs with itself. Both pairs must match, so the two comparisons are joined with `&&`. Moving inwards from both ends is the "two pointers" idea that returns when loops arrive.

**Dry run:** the call `isFiveLetterPalindrome('level')`.

| Index | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Character | `l` | `e` | `v` | `e` | `l` |

| Step | Line | Value |
|---|---|---|
| 1 | `word[0] === word[4]`: `l` against `l` | `true` |
| 2 | `word[1] === word[3]`: `e` against `e` | `true` |
| 3 | `true && true` | `true` |

**Time complexity:** O(1). Four characters are read.

**Space complexity:** O(1) auxiliary: two booleans.

**Edge cases:** Case matters (`Level` is rejected). The middle letter is never compared. A mismatch in the outer pair already decides the answer (written inline, `&&` would skip the second comparison).

**Additional test:** `isFiveLetterPalindrome('abccb')` returns `false` (also asserted in the code above).

### Solution 46: Middle of a String

```js
const assert = require('node:assert/strict');

function middleOf(text) {
  const length = text.length;
  const startMark = Math.floor((length - 1) / 2);
  const endMark = Math.floor(length / 2) + 1;
  return text.slice(startMark, endMark);
}

assert.equal(middleOf('abcde'), 'c');
assert.equal(middleOf('abcd'), 'bc');
assert.equal(middleOf('a'), 'a'); // edge case: one character
assert.equal(middleOf('ab'), 'ab'); // edge case: two characters
assert.equal(middleOf('abcdef'), 'cd'); // additional test
console.log('Solution 46: all tests passed');
```

**Approach:** For an odd length `2k + 1`, the formula gives marks `k` and `k + 1`, which enclose the single middle character. For an even length `2k`, it gives marks `k - 1` and `k + 1`, which enclose the two middle characters. Rounding down with `Math.floor` is what makes one formula serve both cases, so no `if` is needed.

**Dry run:** the formula for two inputs.

| Step | Expression | `'abcde'` | `'abcd'` |
|---|---|---|---|
| 1 | `length` | 5 | 4 |
| 2 | `startMark`: `Math.floor((length - 1) / 2)` | `floor(4 / 2)` is 2 | `floor(3 / 2)` is 1 |
| 3 | `endMark`: `Math.floor(length / 2) + 1` | `floor(2.5) + 1` is 3 | `floor(2) + 1` is 3 |
| 4 | `text.slice(startMark, endMark)` | `c` | `bc` |

**Time complexity:** O(1). At most two characters are copied.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Length 1 gives marks 0 and 1, so the character itself. Length 2 gives marks 0 and 2, so both characters. An empty text is excluded.

**Additional test:** `middleOf('abcdef')` returns `'cd'` (also asserted in the code above).

### Solution 47: Doubled Text

```js
const assert = require('node:assert/strict');

function isDoubled(text) {
  const hasEvenLength = text.length % 2 === 0;
  const half = text.length / 2;
  return hasEvenLength && text.slice(0, half) === text.slice(half);
}

assert.equal(isDoubled('abab'), true);
assert.equal(isDoubled('abcabc'), true);
assert.equal(isDoubled('abca'), false);
assert.equal(isDoubled('aba'), false); // edge case: odd length, no equal halves
assert.equal(isDoubled(''), true); // edge case: two empty halves
assert.equal(isDoubled('aa'), true); // additional test
console.log('Solution 47: all tests passed');
```

**Approach:** If the length is odd, the text cannot split into two halves of equal length, so the answer is `false` at once. If it is even, the mark `half = length / 2` splits the text into a front half and a back half, and the text is doubled exactly when the halves are equal. When `hasEvenLength` is `false`, `&&` already knows the answer and never evaluates the slices.

**Dry run:** the call `isDoubled('abcabc')`.

| Step | Expression | Value |
|---|---|---|
| 1 | `text.length % 2 === 0`: 6 divided by 2 leaves 0 | `hasEvenLength` is `true` |
| 2 | `text.length / 2` | `half` is 3 |
| 3 | `text.slice(0, 3)` | `abc` |
| 4 | `text.slice(3)` | `abc` |
| 5 | `true && ('abc' === 'abc')` | `true` |

For `'abca'` the halves are `ab` and `ca`, which differ, so the result is `false`.

**Time complexity:** O(n), where n is the length of the text: the halves are copied and compared.

**Space complexity:** O(n) for the two halves; O(1) other auxiliary boxes.

**Edge cases:** The empty string gives `true`. A single character has an odd length and gives `false`. Comparisons are case-sensitive, so `'aA'` is `false`.

**Additional test:** `isDoubled('aa')` returns `true` (also asserted in the code above).

### Solution 48: Center the Text

```js
const assert = require('node:assert/strict');

function centerText(text, width) {
  const freeSpace = width - text.length;
  const spaceLeft = Math.floor(freeSpace / 2);
  const leftPadded = text.padStart(text.length + spaceLeft);
  return leftPadded.padEnd(width);
}

assert.equal(centerText('hi', 6), '  hi  ');
assert.equal(centerText('hi', 7), '  hi   '); // odd free space: the extra one goes right
assert.equal(centerText('abc', 3), 'abc'); // edge case: no free space
assert.equal(centerText('', 4), '    '); // edge case: empty text
assert.equal(centerText('abc', 8).length, 8); // additional test: the width is always filled
console.log('Solution 48: all tests passed');
```

**Approach:** The free space is shared between the two sides, with the left share rounded down. `padStart(text.length + spaceLeft)` adds exactly `spaceLeft` spaces on the left, because the argument is the **final** length. Then `padEnd(width)` adds whatever is still missing on the right to reach the full width.

**Dry run:** the call `centerText('hi', 7)`. Brackets only mark where the text starts and ends.

| Step | Line | Value | Length |
|---|---|---|---|
| 1 | `width - text.length` | `freeSpace` is 5 | |
| 2 | `Math.floor(5 / 2)` | `spaceLeft` is 2 | |
| 3 | `'hi'.padStart(2 + 2)` | `[  hi]` | 4 |
| 4 | `.padEnd(7)` adds 3 spaces on the right | `[  hi   ]` | 7 |

**Time complexity:** O(w), where w is the width: the result has w characters.

**Space complexity:** O(w) for the result; O(1) auxiliary boxes.

**Edge cases:** An empty text becomes `width` spaces. When `width` equals the text length, both pads add nothing.

**Additional test:** `centerText('abc', 8).length` returns `8` (also asserted in the code above).

### Solution 49: Format a Duration

```js
const assert = require('node:assert/strict');

function formatDuration(totalSeconds) {
  const hours = Math.floor(totalSeconds / 3600);
  const minutes = Math.floor((totalSeconds % 3600) / 60);
  const seconds = totalSeconds % 60;
  const minutesText = String(minutes).padStart(2, '0');
  const secondsText = String(seconds).padStart(2, '0');
  return `${hours}:${minutesText}:${secondsText}`;
}

assert.equal(formatDuration(3725), '1:02:05');
assert.equal(formatDuration(59), '0:00:59');
assert.equal(formatDuration(0), '0:00:00'); // edge case: zero
assert.equal(formatDuration(3600), '1:00:00'); // additional test: exactly one hour
assert.equal(formatDuration(359999), '99:59:59'); // the largest allowed input
console.log('Solution 49: all tests passed');
```

**Approach:** There are 3600 seconds in an hour, so `Math.floor(totalSeconds / 3600)` counts the whole hours. The seconds left after the hours are `totalSeconds % 3600`, and the whole minutes in that are found by `Math.floor(... / 60)`. The final seconds are the remainder after minutes, `totalSeconds % 60`. The numbers are turned into text so that `padStart(2, '0')` can give minutes and seconds two digits, and a template literal joins everything with colons.

**Dry run:** the call `formatDuration(3725)`.

| Step | Line | Value |
|---|---|---|
| 1 | `Math.floor(3725 / 3600)`: 3725 / 3600 is about 1.03 | `hours` is 1 |
| 2 | `3725 % 3600`: 3725 minus one hour | 125 left |
| 3 | `Math.floor(125 / 60)` | `minutes` is 2 |
| 4 | `3725 % 60`: 3725 is 62 minutes (3720) and 5 seconds | `seconds` is 5 |
| 5 | `String(2).padStart(2, '0')` and `String(5).padStart(2, '0')` | `02` and `05` |
| 6 | the template literal | `1:02:05` |

**Time complexity:** O(1). A fixed number of arithmetic steps and a short string.

**Space complexity:** O(1) auxiliary.

**Edge cases:** Zero seconds gives `0:00:00`. The hours part is not padded, so 5 hours is `5`. The upper limit of 359999 seconds gives `99:59:59`.

**Additional test:** `formatDuration(3600)` returns `'1:00:00'` (also asserted in the code above).

### Solution 50: Boxed Title

```js
const assert = require('node:assert/strict');

function boxedTitle(title) {
  const border = '+' + '-'.repeat(title.length + 2) + '+';
  const middle = `| ${title} |`;
  return `${border}\n${middle}\n${border}`;
}

assert.equal(boxedTitle('Hi'), '+----+\n| Hi |\n+----+');
assert.equal(boxedTitle(''), '+--+\n|  |\n+--+'); // edge case: empty title
assert.equal(boxedTitle('Maya'), '+------+\n| Maya |\n+------+'); // additional test
assert.equal(boxedTitle('Hi').length, 20); // 6 + 1 + 6 + 1 + 6 characters
console.log('Solution 50: all tests passed');
```

**Approach:** The middle line is `| `, the title and ` |`, which is `title.length + 4` characters wide. The border must be exactly as wide: two `+` ends and `title.length + 2` dashes. The border is built once and used twice. The three lines are joined by `\n` inside one template literal, with no line break at the end.

**Dry run:** the call `boxedTitle('Hi')`.

| Step | Line | Value | Length |
|---|---|---|---|
| 1 | `title.length + 2` | 4 dashes needed | |
| 2 | `'-'.repeat(4)` | `----` | 4 |
| 3 | `'+' + '----' + '+'` | `border` is `+----+` | 6 |
| 4 | the middle line: a bar, a space, the title, a space, a bar | `middle` is `\| Hi \|` | 6 |
| 5 | the template literal joins `border`, a line break, `middle`, a line break and `border` | three lines | 20 |

(In the `middle` row the bars are escaped only for the table; the real text is `| Hi |`.)

**Time complexity:** O(n), where n is the length of the title: the result has about `3n` characters.

**Space complexity:** O(n) for the result; O(1) other auxiliary boxes.

**Edge cases:** An empty title still makes a box two dashes wide. The result has no trailing line break, which the exact-match tests confirm.

**Additional test:** `boxedTitle('Maya')` returns `'+------+\n| Maya |\n+------+'` (also asserted in the code above).
