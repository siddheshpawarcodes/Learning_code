# Strings and Template Literals

> **Phase 1 · Topic 5 of 14 · Level 0 · Estimated time: 9 hours**
> **Prerequisites:** [Operators](../04-operators/lesson.md), and the three lessons before it: [Values and variables](../01-values-and-variables/lesson.md), [Primitive data types](../02-primitive-data-types/lesson.md), [Type conversion and coercion](../03-type-conversion-and-coercion/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Text is the most common kind of information a program handles. Names, messages, web addresses, file names, search boxes, error messages and everything a program prints are text. In JavaScript a piece of text is called a **string**. This lesson teaches you to write strings, build them from other values, look inside them, cut pieces out, search them, compare them and make tidy changed copies of them.

Here is a taste of what one line can do:

```js
const customer = 'maya';
const items = 3;
const price = 7.5;
console.log(`Thanks, ${customer.toUpperCase()}! ${items} items cost ${price * items}.`);
```

```output
Thanks, MAYA! 3 items cost 22.5.
```

You will meet strings everywhere:

- **In real programs.** A sign-up form removes stray spaces and capital letters from an email address. A browser checks that an address starts with `https://`. An upload page checks that a file name ends with `.png`. A shop prints receipts with neat columns. A game builds the message "Maya scored 12 points".
- **In data structures and algorithms (DSA).** A whole family of classic problems is about text: palindromes, rotations, substring search, parsing, compression. A string is also the first structure with **positions**: the character at position 0, position 1, and so on. The same numbering returns for arrays, binary search, two pointers and sliding windows. The "cut between positions" picture you learn here for `slice` reappears whenever a range of positions is needed.

## B. Prerequisites

You should already understand these (each links to where it was taught):

- A string is text inside quotes, and `+` between two strings joins them ([Values and variables, C1](../01-values-and-variables/lesson.md#c1-values-the-pieces-of-information)).
- The practice template, `return` and `assert.equal` ([Values and variables, C9](../01-values-and-variables/lesson.md#c9-the-practice-template-a-fill-in-the-blank-box)). It is not explained again here.
- A string is a primitive value, and primitive values cannot be changed in place ([Primitive data types](../02-primitive-data-types/lesson.md)).
- `String(...)` turns a number into text, and `'5' + 3` joins instead of adding ([Type conversion and coercion](../03-type-conversion-and-coercion/lesson.md)).
- Comparison operators, `%`, parentheses and `Math.floor` ([Operators](../04-operators/lesson.md)).

This lesson uses no `if`, no loops, no arrays and no objects, because they have not been taught yet.

## C. Explanation from zero

### C1. A string is a row of numbered mailboxes

Picture a row of mailboxes along a street. Each mailbox holds exactly **one character**: a letter, a digit, a space or a punctuation mark. The word `Maya` fills four mailboxes. The mailboxes are numbered, but the numbering starts at **0**, not 1:

```text
character:   M   a   y   a
position:    0   1   2   3
```

The position number is called the **index**. Counting from 0 feels odd at first, but it has a reason: the index says **how many characters come before** this one. Nothing comes before `M`, so its index is 0. Three characters come before the last `a`, so its index is 3.

The number of characters is the string's **length**. `Maya` has length 4, and its last index is `length - 1`, which is 3. An **empty string** `''` holds no characters, so its length is 0. A space is a real character, so `' '` has length 1.

### C2. Three kinds of quotes

A string literal is written between quotes, and JavaScript offers three kinds:

| Kind | Example | Used for |
|---|---|---|
| single quotes | `'Maya'` | normal text (this course's default) |
| double quotes | `"It's ready"` | text that contains an apostrophe |
| backticks | `` `Hello, ${name}` `` | text with values inserted, or text on several lines |

Single and double quotes behave identically. Two kinds exist so that you can put one kind **inside** the other. Backticks do everything the others do and add two powers that section C4 explains.

### C3. Escapes: typing characters that are hard to type

What if the text itself must contain the same quote that ends it? `'It's ready'` fails: JavaScript sees the string `'It'` and then does not understand `s ready'`. The fix is an **escape**: a backslash `\` followed by a character, which means "the next character is special, treat it as part of the text".

| You write | You get |
|---|---|
| `\'` | an apostrophe or single quote |
| `\"` | a double quote |
| `\\` | one backslash |
| `\n` | a **new line** (the text continues on the next line) |
| `\t` | a **tab** (a wide gap) |
| `` \` `` | a backtick |
| `\u00e9` | the character whose code is `00e9`, which is `é` |

An escape takes two keystrokes but produces **one character**, so `'a\nb'` has length 3. The backslash needs its own escape because a lone backslash means "an escape follows". To store the path `C:\Users`, write `'C:\\Users'`. Writing `'C:\new'` is a classic surprise: `\n` becomes a new line.

### C4. Template literals: text with holes

Gluing text and values with `+` gets clumsy fast: `'Hello, ' + name + '! You have ' + count + ' messages.'`. A **template literal** is text between backticks in which you can write `${ ... }`. The part inside the braces is an **expression** ([Values and variables, C3](../01-values-and-variables/lesson.md#c3-expressions-code-that-works-out-to-a-value)). JavaScript works it out, turns the result into text, and puts it where the hole was.

```text
`Hello, ${name}! You have ${count + 1} messages.`
        ^^^^^^^           ^^^^^^^^^^^^
        a hole filled     any expression works, not only names
        with the box
```

Think of a form letter with blanks: the sentence stays the same and the blanks are filled in. A template literal can also **span several lines** (the line breaks you type become part of the text), and a hole accepts any expression, including method calls and arithmetic.

### C5. Looking inside a string: length, index and slice

Reading is done with **properties** and **methods**. A **method** is a built-in tool attached to a value and called with a dot and parentheses: `text.toUpperCase()` means "ask this string for an upper-case copy of itself". A **property** has a dot and no parentheses: `text.length`.

- `text.length` is the number of characters.
- `text[3]` is the character at index 3, as a one-character string.
- `text.slice(start, end)` is the piece from `start` up to **but not including** `end`.

For `slice`, change the picture. Imagine the word printed on a strip of paper with a **cut mark between neighbouring letters**, and number the marks from 0:

```text
 | p | l | a | n | e | t |
 0   1   2   3   4   5   6        word.slice(1, 4) cuts at marks 1 and 4
```

`word.slice(1, 4)` cuts at mark 1 and mark 4 and keeps what is between: `lan`. The piece has `end - start` characters (`4 - 1 = 3`). Leave `end` out and the cut runs to the end of the string: `word.slice(2)` is `anet`. A **negative** number counts marks from the right end: `word.slice(-3)` is `net`. The character at index `i` is the one just after mark `i`, so `text[i]` and `text.slice(i, i + 1)` agree.

A position that does not exist is not an error. `'Maya'[4]` gives the special value `undefined` ("nothing is there"). `slice` is forgiving too: asking for more than exists gives what exists.

### C6. Searching: where is it, is it there?

Five tools ask questions about the text:

- `text.indexOf(part)` returns the **position** where `part` first appears, or `-1` if it never does.
- `text.lastIndexOf(part)` returns the position of the **last** appearance, or `-1`.
- `text.includes(part)` answers `true` or `false`: is it anywhere in the text?
- `text.startsWith(part)` and `text.endsWith(part)` answer `true` or `false`.

Why `-1` for "not found"? Because `0` is a valid answer ("it starts right at the beginning"), and no real position is negative, so `-1` can never be confused with a real position. To test "was it found?" with `indexOf`, ask `result >= 0` (or `result !== -1`), never `result > 0`. When you only need a yes or no, `includes` says it directly.

### C7. Strings never change: methods make new strings

Think of a name printed on a **laminated card**. You cannot change a letter on the card. To get a different name you make a **new card**, and the old card stays as it was. Strings work like that, and the word for it is **immutable**: no method changes the string it was called on. Every method that seems to change text returns a **new string**, and you must store it or return it, or it is thrown away.

```js
const word = 'cat';
const loud = word.toUpperCase();
console.log(word, loud);

word[0] = 'b'; // silently ignored in a normal file
console.log(word);
```

```output
cat CAT
cat
```

The family of "make a changed copy" methods:

- `toUpperCase()` and `toLowerCase()` change the letter case.
- `trim()` removes spaces, tabs and new lines from **both ends** (never from the middle).
- `repeat(count)` makes the text repeated `count` times.
- `padStart(targetLength, fill)` and `padEnd(targetLength, fill)` add `fill` characters (a space if you give none) at the start or end until the text is `targetLength` long. They never shorten text.
- `replace(find, replacement)` swaps the **first** match; `replaceAll(find, replacement)` swaps **every** match.

### C8. Comparing strings

`===` compares the **characters**, one by one, and is **case-sensitive**: `'Maya' === 'maya'` is `false`. To ignore case, change both sides to the same case first.

`<` and `>` give **dictionary order**: the computer compares the first characters, and if they are equal, the second characters, and so on. A shorter text that is the start of a longer one comes first (`'app' < 'apple'`). Two surprises: every capital letter sorts **before** every small letter (`'Zebra' < 'apple'` is `true`), and digits are compared as **characters**, not as numbers (`'10' < '9'` is `true`, because `'1'` comes before `'9'`). To compare as numbers, convert first with `Number(...)` ([Type conversion](../03-type-conversion-and-coercion/lesson.md)).

### C9. Chaining

A method returns a string, so you can call another method on that result. Read a **chain** left to right:

```js
const label = '  Ana '.trim().toUpperCase().padStart(6, '*');
console.log(label);
```

```output
***ANA
```

`trim()` gives `'Ana'`, then `toUpperCase()` gives `'ANA'`, then `padStart(6, '*')` gives `'***ANA'`.

## D. Syntax and rules

### D1. Literals and escapes

```text
'text'    "text"    `text`        three quote kinds; the closing quote must match the opening one
'It\'s'   "It's"                two ways to write It's
'a\nb'    'a\tb'    'a\\b'       new line, tab, one backslash
```

Rules: an escape works only **inside** a string; an unknown escape such as `\q` just gives `q`; a string in single or double quotes **cannot** continue on the next line (use `\n`, or backticks). This course uses single quotes by default, double quotes when the text has an apostrophe, and backticks when inserting values or writing several lines.

### D2. Template literals, character by character

```text
`Total: ${price * quantity} dollars`
```

1. The opening **backtick** starts a template literal.
2. `Total: ` is fixed text.
3. `${` opens a hole, `price * quantity` is **any expression**, and `}` closes the hole.
4. ` dollars` is more fixed text, and the closing backtick ends the literal.

The result of the hole is converted to text, so numbers and booleans work without `String(...)`. If the value is `undefined` you will see the word `undefined`. A literal backtick inside needs `` \` ``, and a literal `${` needs `\${`. A lone `$` or `{` is ordinary text. Spaces and line breaks inside a template literal are kept exactly, so an indented multi-line template adds indentation to the result.

### D3. The tools in one table

Let `text` be `'Maya'` unless the example says otherwise.

| Tool | Returns | Example and result |
|---|---|---|
| `text.length` | number | `'Maya'.length` is `4` |
| `text[i]` | one character, or `undefined` | `text[1]` is `'a'`; `text[9]` is `undefined` |
| `text.charAt(i)` | one character, or `''` | `text.charAt(9)` is `''` |
| `text.at(i)` | one character; negative counts from the end | `text.at(-1)` is `'a'` |
| `text.slice(start, end)` | string; `end` excluded; negatives allowed | `text.slice(1, 3)` is `'ay'` |
| `text.substring(start, end)` | string; swaps the numbers if `start > end`; negatives count as 0 | `text.substring(3, 1)` is `'ay'` |
| `text.indexOf(part, from)` | number: first position at or after `from`, or `-1` | `'banana'.indexOf('a', 2)` is `3` |
| `text.lastIndexOf(part)` | number, or `-1` | `'banana'.lastIndexOf('a')` is `5` |
| `text.includes(part)` | boolean | `text.includes('ya')` is `true` |
| `text.startsWith(part)` / `text.endsWith(part)` | boolean | `text.endsWith('a')` is `true` |
| `text.toUpperCase()` / `text.toLowerCase()` | string | `'MAYA'` / `'maya'` |
| `text.trim()`, `trimStart()`, `trimEnd()` | string | `'  hi '.trim()` is `'hi'` |
| `text.repeat(count)` | string; `count` must not be negative | `'ab'.repeat(2)` is `'abab'` |
| `text.padStart(n, fill)`, `text.padEnd(n, fill)` | string of length at least `n` | `'7'.padStart(3, '0')` is `'007'` |
| `text.replace(find, replacement)` | string; first match only | `'a-b-c'.replace('-', '+')` is `'a+b-c'` |
| `text.replaceAll(find, replacement)` | string; every match | `'a-b-c'.replaceAll('-', '+')` is `'a+b+c'` |

Prefer `slice` to `substring`: its rules are the same for every input. Do not use `substr`, an outdated method you will still see in old code. Every method is **case-sensitive**.

### D4. Edge cases worth knowing

- An empty string has length 0, `''[0]` is `undefined`, and `''.slice(0, 5)` is `''`.
- `text.indexOf('')` is `0`, because an empty piece appears everywhere.
- `padStart` and `padEnd` take the **final length**, not the amount to add: `'abc'.padStart(2)` is still `'abc'`.
- `length` counts storage units. Letters, digits and ordinary punctuation count 1 each, but some emoji count 2 (`'😀'.length` is `2`). This course uses plain characters, and the character-level topics come later.
- A string method called on a **number** fails: `(5).toUpperCase()` is a `TypeError`. Convert first: `String(5)`.
- Methods that return **arrays**, such as `split` and `match`, wait for the arrays lessons.

## E. Code examples

Each example gives the problem, the plan, the code, a line-by-line explanation and the verified output. The same ideas, with checks, are collected in [examples.js](./examples.js).

### Example 1: Quotes and escapes

**Problem in words.** Store four pieces of tricky text (an apostrophe, double quotes, two lines, a Windows path) and show them, plus the length of the path.

**Plan.** Use a backslash escape for each special character and print the results.

```js
const apostrophe = 'It\'s ready';
const quoted = 'She said "hi"';
const twoLines = 'first line\nsecond line';
const windowsPath = 'C:\\Users\\Maya';

console.log(apostrophe);
console.log(quoted);
console.log(twoLines);
console.log(windowsPath);
console.log(windowsPath.length);
```

**Line by line.**

1. `'It\'s ready'` uses `\'` so that the apostrophe does not end the string.
2. `'She said "hi"'` needs no escape: double quotes are plain text inside single quotes.
3. `'first line\nsecond line'` has `\n` between the lines, which prints as a line break.
4. `'C:\\Users\\Maya'` doubles each backslash, so the text holds single backslashes.
5. The first four `console.log` lines show the values.
6. The last line prints the length: `C:` is 2 characters, then `\`, `Users` (5), `\`, `Maya` (4), which is 2 + 1 + 5 + 1 + 4 = 13. Each `\\` in the source is one character in the text.

**Verified output.**

```output
It's ready
She said "hi"
first line
second line
C:\Users\Maya
13
```

### Example 2: A receipt with template literals and padding

**Problem in words.** Print a two-line receipt table with aligned columns, then a sentence about the purchase.

**Plan.** Compute the line total, build the header and the row with `padEnd` and `padStart` so that the columns line up, draw a rule as long as the header, and finish with a template literal.

```js
const itemName = 'Tea';
const unitPrice = 3;
const quantity = 4;
const lineTotal = unitPrice * quantity;

const header = `${'Item'.padEnd(10)}${'Total'.padStart(6)}`;
const row = `${itemName.padEnd(10, '.')}${String(lineTotal).padStart(6)}`;
const rule = '-'.repeat(header.length);

console.log(header);
console.log(rule);
console.log(row);
console.log(`${quantity} x ${unitPrice} makes ${lineTotal}.`);
```

**Line by line.**

1. The first four lines store the facts; `lineTotal` is `3 * 4`, which is `12`.
2. `'Item'.padEnd(10)` pads on the right with spaces to 10 characters. `'Total'.padStart(6)` pads on the left to 6 characters. The two pieces sit side by side inside one template literal, so `header` is 16 characters wide.
3. `row` does the same, but fills the name column with dots. `String(lineTotal)` turns the number into text first, because `padStart` is a string method.
4. `'-'.repeat(header.length)` draws a rule exactly as wide as the header.
5. The last line fills three holes with values.

**Verified output.**

```output
Item       Total
----------------
Tea.......    12
4 x 3 makes 12.
```

### Example 3: Picking an email apart

**Problem in words.** From `'maya.rao@school.org'`, find the part before the `@`, the part after it, and the ending after the last dot.

**Plan.** Find the position of `@` with `indexOf`; the user name is everything before that position, and the domain starts one position after it. Find the last dot with `lastIndexOf`.

```js
const email = 'maya.rao@school.org';
const atPosition = email.indexOf('@');
const userName = email.slice(0, atPosition);
const domain = email.slice(atPosition + 1);
const lastDot = email.lastIndexOf('.');
const ending = email.slice(lastDot + 1);

console.log('@ is at position', atPosition);
console.log('user:', userName);
console.log('domain:', domain);
console.log('ends with .org?', email.endsWith('.org'));
console.log('ending:', ending);
console.log('contains a space?', email.includes(' '));
```

**Line by line.**

1. `email.indexOf('@')` is `8`, because `maya.rao` has 8 characters (positions 0 to 7).
2. `email.slice(0, atPosition)` cuts from mark 0 to mark 8 and keeps `maya.rao`. The `@` sits just after mark 8, so it is left out automatically.
3. `email.slice(atPosition + 1)` starts one mark later, which skips the `@`, and runs to the end: `school.org`.
4. `email.lastIndexOf('.')` finds the dot before `org` (position 15). The first dot, inside `maya.rao`, is ignored because we want the **last** one.
5. `email.slice(lastDot + 1)` is `org`.
6. `endsWith` and `includes` print booleans.

**Verified output.**

```output
@ is at position 8
user: maya.rao
domain: school.org
ends with .org? true
ending: org
contains a space? false
```

### Example 4: Cleaning a name

**Problem in words.** A form gives `'  mAYA '`, with stray spaces and odd capitals. Produce `'Maya'`, and prove the original was not changed.

**Plan.** Trim, make everything small, then capitalise the first letter by joining an upper-case first letter to the rest.

```js
const rawName = '  mAYA ';
const cleaned = rawName.trim().toLowerCase();
const nicelyCapitalized = cleaned[0].toUpperCase() + cleaned.slice(1);

console.log(`[${rawName}]`);
console.log(`[${cleaned}]`);
console.log(`[${nicelyCapitalized}]`);

rawName.toUpperCase(); // the new text is thrown away
console.log(rawName === '  mAYA ');
```

**Line by line.**

1. `rawName.trim().toLowerCase()` is a chain: `'mAYA'`, then `'maya'`. The new string goes into `cleaned`.
2. `cleaned[0].toUpperCase()` is `'M'`, and `cleaned.slice(1)` is `'aya'`. Joining them gives `'Maya'`.
3. The square brackets inside the templates show exactly where each string begins and ends, so the spaces become visible.
4. `rawName.toUpperCase();` makes a new string and drops it, because nothing stores it.
5. The last line proves `rawName` still holds its original characters.

**Verified output.**

```output
[  mAYA ]
[maya]
[Maya]
true
```

## F. Manual dry runs

A **dry run** means running the code by hand and writing down every intermediate value. For strings, write down the **text**, the **positions** and the **lengths**.

### Dry run 1: Cutting the word `planet`

Positions and cut marks for `'planet'` (length 6):

```text
 | p | l | a | n | e | t |
 0   1   2   3   4   5   6
```

| Call | Cut marks used | What lies between | Result |
|---|---|---|---|
| `word.slice(1, 4)` | 1 and 4 | `l`, `a`, `n` | `'lan'` |
| `word.slice(2)` | 2 and the end (6) | `a`, `n`, `e`, `t` | `'anet'` |
| `word.slice(-3)` | 3 from the right, which is mark 3, and the end | `n`, `e`, `t` | `'net'` |
| `word.slice(0, 0)` | 0 and 0 | nothing | `''` |
| `word[4]` | the character just after mark 4 | | `'e'` |
| `word[6]` | no character after the last mark | | `undefined` |

A negative number `-k` means `length - k`, so `-3` is `6 - 3 = 3`.

### Dry run 2: Filling a template literal

```js
const first = 'Maya';
const points = 4;
const sentence = `${first} scored ${points * 2 + 1} points`;
console.log(sentence);
```

```output
Maya scored 9 points
```

| Step | Piece being handled | Worked out to | Text built so far |
|---|---|---|---|
| 1 | fixed text before the first hole | (there is none) | (empty) |
| 2 | `${first}` | read the box: `'Maya'` | `Maya` |
| 3 | fixed text ` scored ` | (as written) | `Maya scored ` |
| 4 | `${points * 2 + 1}` | `4 * 2` is 8, then `8 + 1` is 9, shown as `9` | `Maya scored 9` |
| 5 | fixed text ` points` | (as written) | `Maya scored 9 points` |

### Dry run 3: A chain of method calls

This traces `'  Ana '.trim().toUpperCase().padStart(6, '*')`. The brackets in the table only mark where the text begins and ends.

| Step | Call made | Value afterwards | Length |
|---|---|---|---|
| 0 | the starting string | `[  Ana ]` | 6 |
| 1 | `.trim()` | `[Ana]` | 3 |
| 2 | `.toUpperCase()` | `[ANA]` | 3 |
| 3 | `.padStart(6, '*')` needs 3 more characters, so it adds `***` at the start | `[***ANA]` | 6 |

Each row works on the **new** string from the row above, and the original in row 0 is never touched.

## G. Common mistakes

### Mistake 1: The same quote inside the text

**What you will see:**

```text
const message = 'It's ready';
                    ^

SyntaxError: Unexpected identifier 's'
```

**Why.** The apostrophe is read as the closing quote, so the string ends after `It`, and JavaScript finds the stray word `s` that follows.

**Fix.** Escape it (`'It\'s ready'`) or use the other kind of quotes (`"It's ready"`).

### Mistake 2: Quotes instead of backticks

**What you will see.** No error, but the holes are printed as text:

```js
const name = 'Maya';
console.log('Hello, ${name}!');
console.log(`Hello, ${name}!`);
```

```output
Hello, ${name}!
Hello, Maya!
```

**Why.** Only backticks make a template literal. In single or double quotes, `${name}` is ordinary characters.

**Fix.** Check that the outer marks are backticks whenever you write `${`.

### Mistake 3: Off by one

**What you will see.** One character too few, or `undefined`:

```js
const word = 'Maya';
console.log(word.slice(0, 3));
console.log(word[word.length]);
console.log(word[word.length - 1]);
```

```output
May
undefined
a
```

**Why.** The `end` number in `slice` is **excluded**, so `slice(0, 3)` stops before index 3 and gives 3 characters, not 4. And the last valid index is `length - 1`, so `word[word.length]` is one past the end.

**Fix.** Use `slice(0, 4)` (or `slice(0)`) for all four letters, and `word[word.length - 1]` or `word.at(-1)` for the last one. Before running, count the result: `slice(start, end)` returns `end - start` characters.

### Mistake 4: Throwing away the new string

**What you will see.** The text looks unchanged:

```js
function shout(text) {
  text.toUpperCase();
  return text;
}

console.log(shout('hello'));
```

```output
hello
```

**Why.** `toUpperCase()` returns a new string and leaves `text` alone (section C7). The new string was never stored or returned.

**Fix.** `return text.toUpperCase();`, or store it in a `const` box and return the box.

### Mistake 5: Treating `indexOf` like a yes or no

**What you will see.** The wrong answer for a hyphen at the very start:

```js
const temperature = '-5 degrees';
console.log(temperature.indexOf('-'));
console.log(temperature.indexOf('-') > 0);
console.log(temperature.indexOf('-') >= 0);
console.log(temperature.includes('-'));
```

```output
0
false
true
true
```

**Why.** `indexOf` returns a **position**, and position `0` is a real answer. Testing `> 0` loses it. Using the raw number as a condition is also wrong, because `-1` counts as "something".

**Fix.** Test `>= 0` (or `!== -1`), or ask `includes` when only yes or no matters.

### Mistake 6: `replace` changes only the first match

**What you will see.**

```js
console.log('a-b-c'.replace('-', ' '));
console.log('a-b-c'.replaceAll('-', ' '));
```

```output
a b-c
a b c
```

**Why.** `replace` stops after the first match. **Fix.** Use `replaceAll` when every match should change.

### Mistake 7: Comparing text as if it were something else

**What you will see.**

```js
console.log('Maya' === 'maya');
console.log('Zebra' < 'apple');
console.log('10' < '9');
console.log(Number('10') < Number('9'));
```

```output
false
true
true
false
```

**Why.** `===` is case-sensitive. Capital letters sort before small letters. Digits inside text are compared character by character.

**Fix.** Lower-case both sides before comparing text, and convert with `Number(...)` before comparing numbers kept as text.

### Mistake 8: A string method on a number

**What you will see:**

```text
TypeError: n.toUpperCase is not a function
```

or `undefined` where you expected a count (`n.length`, with `n` a number).

**Why.** Numbers do not have string tools.

**Fix.** Convert first: `String(n).length` counts the digits of `n`.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does each line print? Write the positions of `'strawberry'` above the letters before you answer.

```js
const word = 'strawberry';
console.log(word.length);
console.log(word[0] + word[word.length - 1]);
console.log(word.slice(5, 8));
console.log(word.indexOf('r'));
console.log(word.lastIndexOf('r'));
```

<details>
<summary>Check your answer</summary>

```text
s  t  r  a  w  b  e  r  r  y
0  1  2  3  4  5  6  7  8  9
```

It prints `10`, then `sy` (first letter plus last letter, index 9), then `ber` (positions 5, 6 and 7; position 8 is excluded), then `2` (the first `r`), then `8` (the last `r`).

</details>

### Guided exercise 2: Find and fix two bugs

This function should turn `'maya'` into `'MAYA!'`. It has two bugs, and each is a mistake from section G.

```text
function announce(name) {
  name.toUpperCase();
  return '${name}!';
}
```

<details>
<summary>Check your answer</summary>

1. `name.toUpperCase();` creates a new string and throws it away (Mistake 4).
2. `'${name}!'` is in single quotes, so it is plain text and never fills the hole (Mistake 2).

```js
const assert = require('node:assert/strict');

function announce(name) {
  const loudName = name.toUpperCase();
  return `${loudName}!`;
}

assert.equal(announce('maya'), 'MAYA!');
assert.equal(announce(''), '!');
console.log('announce works');
```

```output
announce works
```

</details>

### Guided exercise 3: Fill in the template

Complete the function so that `scoreLine('Maya', 12)` returns `'MAYA: 12 pts'`. Use a template literal and one string method. (The practice template is explained in [Values and variables, C9](../01-values-and-variables/lesson.md#c9-the-practice-template-a-fill-in-the-blank-box).)

```js
function scoreLine(name, points) {
  // TODO: return the name in capitals, a colon, the points and the word pts
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function scoreLine(name, points) {
  return `${name.toUpperCase()}: ${points} pts`;
}

assert.equal(scoreLine('Maya', 12), 'MAYA: 12 pts');
assert.equal(scoreLine('Li', 0), 'LI: 0 pts');
assert.equal(scoreLine('', 5), ': 5 pts');
console.log('scoreLine works');
```

```output
scoreLine works
```

A hole accepts a method call, so `${name.toUpperCase()}` works without an extra box. If your check shows `undefined !== 'MAYA: 12 pts'`, a `return` is missing.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They start with escapes and template literals, move through slicing, searching and padding, and end with small algorithm puzzles such as rotating text and counting without a loop. Every problem **returns** its answer, so each is checked with a plain `assert.equal`.

Suggested pacing: do **Problems 01 to 10**, then re-read sections C5 and C6. Do **11 to 20**, then re-read section G. Draw a positions table whenever a problem uses `slice` or `indexOf` (**21 to 40**). Plan **41 to 50** on paper first, using small inputs, and try each without hints before you open Hint 1.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can write a string containing an apostrophe, a double quote, a new line and a backslash, and say how many characters it has.
- [ ] I can build a sentence with a template literal and put an expression inside `${ }`.
- [ ] I can write the index of every character in a short string, and name its first and last index from its length.
- [ ] I can predict `slice(start, end)`, `slice(start)` and `slice(-n)` using the cut-mark picture, and say how many characters the result holds.
- [ ] I can find a position with `indexOf` or `lastIndexOf`, and test "found" with `>= 0` or `includes`.
- [ ] I can check the start or end of text with `startsWith` and `endsWith`.
- [ ] I can explain why `text.toUpperCase();` on its own line changes nothing, and fix it.
- [ ] I can align text in columns with `padStart`, `padEnd` and `repeat`.
- [ ] I can compare two strings ignoring case, and explain why `'10' < '9'` is `true`.
- [ ] I can chain methods and trace each intermediate string in a table.

## K. Revision

### Recap

A **string** is a row of characters numbered from 0, with a **length**. You write it in single, double or backtick quotes, use **escapes** such as `\n` and `\\` for special characters, and use **template literals** (`${ }` holes) to build text from values. `text[i]` reads one character; `slice(start, end)` cuts between marks and excludes `end`. `indexOf`, `lastIndexOf`, `includes`, `startsWith` and `endsWith` search. Strings are **immutable**: `toUpperCase`, `trim`, `repeat`, `padStart`, `padEnd`, `replace` and `replaceAll` return new strings that you must keep. `===` compares characters and cares about case, and `<` gives dictionary order.

### Rules to remember

- Positions start at 0; the last index is `length - 1`.
- `slice(start, end)` keeps `end - start` characters and excludes `end`; a negative number counts from the end.
- `indexOf` gives `-1` for "not found"; test `>= 0`, not `> 0`.
- Strings never change. Store or return the result of every method.
- Only backticks make `${ }` work.
- `replace` changes the first match, `replaceAll` every match.
- `padStart(n)` and `padEnd(n)` take the final length and never shorten.
- Compare text after matching the case, and convert to numbers before comparing numbers.
- Convert a number with `String(n)` before calling string methods on it.

### Self-test

**1.** What do `'Maya'[4]` and `'Maya'.length` give, and what is the last valid index?

<details>
<summary>Answer</summary>

`'Maya'[4]` is `undefined` and `'Maya'.length` is `4`. The last valid index is `3`, which is `length - 1`.

</details>

**2.** What does `'hello'.slice(1, 3)` return, and why not `'ell'`?

<details>
<summary>Answer</summary>

It returns `'el'`. `slice` cuts at marks 1 and 3 and **excludes** the character at index 3, so it keeps `3 - 1 = 2` characters. To get `'ell'`, write `slice(1, 4)`.

</details>

**3.** After `const s = 'abc'; s.toUpperCase();`, what does `s` hold?

<details>
<summary>Answer</summary>

It still holds `'abc'`. Strings are immutable, so `toUpperCase()` returns a new string, and nothing stored it. Write `const big = s.toUpperCase();` to keep it.

</details>

**4.** What does `'banana'.indexOf('z')` return, and how do you test that a letter was found?

<details>
<summary>Answer</summary>

It returns `-1`. Test `'banana'.indexOf(letter) >= 0`, or ask `'banana'.includes(letter)`. Testing `> 0` would wrongly reject a match at position 0.

</details>

**5.** What do `'${1 + 2}'` and `` `${1 + 2}` `` produce?

<details>
<summary>Answer</summary>

The single-quoted one is plain text and produces `${1 + 2}` exactly as typed. The backtick version works out the hole and produces `3`.

</details>

**Previous:** [Operators](../04-operators/lesson.md) · **Next:** [Conditional Statements](../06-conditionals/lesson.md)
