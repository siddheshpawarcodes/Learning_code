# Strings and Character Processing

> **Phase 3 · Topic 4 of 12 · Level 2 · Estimated time: 10 hours**
> **Prerequisites:** [Sorting Basics with sort() and Comparators](../03-sorting-basics/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

Almost every program meets text before it can do anything useful. A person types `'  Maya@Mail.COM '` into a sign-up form. A shop receives a name in capitals with three spaces in the middle. A password box must say which rule you broke. In all of these, the program has to look at a piece of text **one character at a time** and decide what to do with each character.

You already know how to cut a string with `slice`, search it with `indexOf` and change its case ([Strings and Template Literals](../../01-javascript-fundamentals/05-strings-and-template-literals/lesson.md)). Those tools treat a string as one block. This lesson treats it as a **sequence of characters** that you can walk through, test, transform and rebuild.

Here is where that skill appears:

- **Cleaning input.** Trim, lower-case, remove stray symbols and squeeze repeated spaces so that `'  Maya  RAO '` and `'maya rao'` are recognised as the same name.
- **Checking rules.** "At least one capital letter and one digit", "letters and underscores only", "a valid colour code such as `#1a2b3c`". Each rule is a question about individual characters.
- **Encoding.** A Caesar cipher shifts every letter along the alphabet. Run-length encoding replaces `aaaa` with `a4`. These toy methods show the idea behind real compression and encryption.
- **Words.** Counting words, capitalising titles, building web-address slugs such as `my-first-post`, wrapping text to a width.
- **DSA.** Palindromes, anagrams, "longest substring" problems and parsing all start with "look at the characters one by one". Frequency counters, two pointers, sliding windows and strings as data structures assume you can do that reliably.

## B. Prerequisites

You should already understand these:

- Strings, indexes, `length`, `slice`, case methods and immutability: [Strings and Template Literals](../../01-javascript-fundamentals/05-strings-and-template-literals/lesson.md).
- `for` and `while` loops, including walking a string by index: [Loops](../../01-javascript-fundamentals/07-loops/lesson.md).
- Functions with parameters and `return`: [Functions](../../01-javascript-fundamentals/09-functions/lesson.md), and arrow functions such as `(word) => word !== ''`: [Scope and Arrow Functions](../../01-javascript-fundamentals/10-scope-and-arrow-functions/lesson.md).
- Arrays, `push`, `join` and simple `map` and `filter` calls: [Arrays and Array Operations](../../01-javascript-fundamentals/11-arrays-basics/lesson.md).
- Counters, accumulators and flags (variables that remember something while a loop runs): [Counters, Accumulators, Flags and State Variables](../../02-logic-building/02-counters-accumulators-flags/lesson.md).
- Thinking about empty and one-character inputs: [Test Cases, Edge Cases and Boundary Conditions](../../02-logic-building/09-test-cases-and-edge-cases/lesson.md).
- Comparators and the fact that `sort` changes its array: [Sorting Basics](../03-sorting-basics/lesson.md).

## C. Explanation from zero

### C1. A string is a row of tiles

Think of the tiles in a word game laid in a row. Each tile holds one character, and you can read them left to right. A JavaScript string is the same: positions `0, 1, 2, ...`, each holding one character. You can visit the tiles in two ways.

```js
const word = 'cat';
for (let index = 0; index < word.length; index += 1) {
  console.log(index, word[index]);
}
for (const character of word) {
  console.log(character);
}
```

```output
0 c
1 a
2 t
c
a
t
```

The first loop uses an **index**, so you know the position. The second is a `for...of` loop: it hands you each character in order, one per turn, and you never see the index. Use `for...of` when only the characters matter, and the index loop when positions matter (comparing neighbours, going backwards, counting from the end). `const character` is allowed in `for...of` because each turn makes a fresh box.

A character is not a special kind of value. It is simply a string of length 1, so `'c'` and `'cat'` have the same type, and you compare characters with `===` and quotes.

### C2. Characters are numbers underneath

A computer can only store numbers. To store text it uses an agreed numbered list, like the numbered tickets at a coat check: each character has its own ticket number, called its **code**. The oldest and best-known list is **ASCII** (a code for 128 characters: English letters, digits, punctuation and a few control characters). Three facts are worth remembering:

| Characters | Codes | Notes |
|---|---|---|
| `'0'` to `'9'` | 48 to 57 | digits are in order |
| `'A'` to `'Z'` | 65 to 90 | capitals are in alphabetical order |
| `'a'` to `'z'` | 97 to 122 | small letters are in alphabetical order, 32 higher than their capitals |

A space is 32. You never need to memorise the table: `'a'.charCodeAt(0)` asks for the code, and writing it that way makes the meaning visible.

ASCII covers only English. **Unicode** is the much larger list (well over a hundred thousand characters: accented letters, other alphabets, symbols, emoji). Its first 128 entries are exactly ASCII, so everything above still holds. JavaScript stores text in 16-bit pieces called **code units**. Ordinary characters take one code unit, but some, such as many emoji, take **two**. So `'😀'.length` is `2`, and cutting such text into code units tears the character in half. The problems here use plain English text, but you should know the trap exists (Mistake 7).

### C3. The two bridges between characters and numbers

Two tools carry you across:

- `text.charCodeAt(index)` reads the character at `index` and gives its **code** (a number).
- `String.fromCharCode(code)` builds the **character** (a string of length 1) with that code.

Once characters are numbers, ordinary arithmetic answers real questions:

| Question | Arithmetic on the code |
|---|---|
| Is it a lower-case letter? | code is at least 97 **and** at most 122 |
| Capital to small letter | code + 32 |
| Small letter to capital | code - 32 |
| Alphabet position (`a` is 0) | code - 97 |
| Value of a digit character | code - 48 |
| The next letter | code + 1 |

Why not do arithmetic on the characters themselves? Because a character is text: `'a' + 1` joins and gives `'a1'`, and `'a' - 1` gives `NaN` ("not a number"). Always cross the bridge: character to code, arithmetic, code back to character.

### C4. Going around the alphabet

A **Caesar cipher** replaces each letter by the letter a fixed number of steps further along the alphabet, so with a shift of 3, `a` becomes `d` and `y` becomes `b`. The last example is the interesting one: after `z` the alphabet starts again. A clock behaves the same way: 10 o'clock plus 5 hours is 3 o'clock, not 15.

The tool for "start again" is the remainder `%` ([Operators](../../01-javascript-fundamentals/04-operators/lesson.md)). Number the letters 0 to 25 (code - 97), add the shift, take the remainder after dividing by 26, and turn the result back into a letter:

```js
const indexOfY = 'y'.charCodeAt(0) - 97;
const movedIndex = (indexOfY + 3) % 26;
console.log(indexOfY, movedIndex, String.fromCharCode(97 + movedIndex));
```

```output
24 1 b
```

`24 + 3 = 27`, and `27 % 26` is `1`, which is `b`. One trap remains: `%` keeps the **sign** of the left number, so `(-1) % 26` is `-1`, not `25`. When a shift may be negative, write `((index + shift) % 26 + 26) % 26`. Adding 26 makes the number positive before the final `%`.

### C5. Strings and arrays: split, change, join

A string cannot be changed, but an array can. So a very common recipe is: **split** the string into an array, work on the array, **join** it back.

- `text.split(separator)` cuts the text wherever `separator` appears and returns an array of the pieces.
- `array.join(glue)` joins the items into one string, putting `glue` **between** neighbours (never before the first or after the last).

```js
console.log('abc'.split(''));
console.log('red green blue'.split(' '));
console.log(['a', 'b', 'c'].join('-'));
console.log('abc'.split('').reverse().join(''));
```

```output
[ 'a', 'b', 'c' ]
[ 'red', 'green', 'blue' ]
a-b-c
cba
```

`split('')` (empty separator) cuts between every character, so it gives an array of characters. `split(' ')` gives words. `join('')` (empty glue) glues the characters back with nothing between them. Two array tools help in the middle: `array.map(fn)` makes a new array by applying `fn` to each item, and `array.filter(fn)` keeps the items for which `fn` returns `true`. `array.reverse()` reverses the array **in place** (it changes that array and also returns it). That is safe in a recipe like `text.split('').reverse().join('')`, because the array is a throwaway copy. A string has no `reverse` method of its own.

### C6. Building a result

The standard way to produce new text is an **accumulator**: start with `''`, and add to it as you visit each character. If you never add a character, it is left out, so skipping is how you delete.

```text
result = ''
for each character in text:
    if the character should stay (maybe changed): result = result + (the character)
return result
```

A word on cost. Because a string cannot change, `result += character` conceptually builds a **new** string each turn and copies the old characters into it. For the sizes in this course that is fine, and real engines optimise it well. For very large text, the reliable habit is to push the pieces into an array and call `join` once at the end: joining n pieces costs time proportional to n in total. Problem 39 lets you try both.

### C7. Words and normalising

To **normalise** text means to bring messy text into one standard shape, so that texts meaning the same thing become equal. A typical recipe for a sentence is: `trim` the ends, change the case, split into words, drop the empty pieces, join with single spaces.

The empty pieces appear because `split` cuts at **every** separator. Two spaces in a row have nothing between them, so `'a  b'.split(' ')` is `['a', '', 'b']`. Filtering with `.filter((word) => word !== '')` removes the empty item. Remember that `trim` works only on the two ends, never the middle.

### C8. Comparing strings

`===` compares two strings character by character. The operators `<` and `>` compare by **code**: look at the first position where the two strings differ and compare those two codes. If one string is the beginning of the other, the shorter one is smaller. That explains the surprises from the earlier lesson:

- `'Zebra' < 'apple'` is `true`, because `'Z'` is 90 and `'a'` is 97.
- `'apple' < 'apricot'` is `true`, because the first difference is `p` (112) against `r` (114).
- `'app' < 'apple'` is `true`, because the shorter text comes first.

The default `sort()` on words uses the same code order, so capitals come first. To order words as people expect, compare their lower-case versions with a comparator ([Sorting Basics](../03-sorting-basics/lesson.md)).

### C9. Four patterns worth knowing by name

1. **Filter by rule.** Visit each character, keep it if it passes a test, and build the result. (Remove vowels, keep letters only.)
2. **Map each character.** Replace each character by another one, using code arithmetic. (Change case, Caesar shift.)
3. **Remember the previous character.** Keep one or two variables from the last step. (Counting runs, run-length encoding.)
4. **Mirror comparison.** Compare a text with its reverse, or the character at position `i` with the one at `length - 1 - i`. (Palindromes.)

You may have heard of **regular expressions**, a mini-language for text patterns such as `/[a-z]/` ("a small letter"). You will see them in other people's code, but this course writes the checks by hand with codes first, because that makes the logic visible.

## D. Syntax and rules

### D1. The tools

| Tool | Returns | Example and result |
|---|---|---|
| `text.charCodeAt(i)` | the code (a number), or `NaN` if `i` does not exist | `'A'.charCodeAt(0)` is `65` |
| `String.fromCharCode(n)` | one character; several numbers make several characters | `String.fromCharCode(72, 105)` is `'Hi'` |
| `text[i]`, `text.at(i)` | one character; `at` accepts a negative index | `'cat'.at(-1)` is `'t'` |
| `text.split('')` | array of characters | `'ab'.split('')` is `['a', 'b']` |
| `text.split(' ')` | array of pieces between spaces | `'a b'.split(' ')` is `['a', 'b']` |
| `array.join(glue)` | one string; glue only between items | `['a', 'b'].join('-')` is `'a-b'` |
| `array.reverse()` | the same array, reversed **in place** | `[1, 2].reverse()` is `[2, 1]` |
| `array.map(fn)` / `array.filter(fn)` | a new array | `['a', 'b'].map((c) => c + c)` is `['aa', 'bb']` |
| `text.trim()`, `toLowerCase()`, `toUpperCase()` | a new string | `' Hi '.trim()` is `'Hi'` |
| `text.localeCompare(other)` | negative, 0 or positive, in human dictionary order | `'a'.localeCompare('b')` is negative |

### D2. Rules and their reasons

1. **Convert before arithmetic.** `'a' + 1` is text. Write `'a'.charCodeAt(0) + 1`.
2. **`String.fromCharCode` belongs to `String`, not to a text.** You write `String.fromCharCode(97)`, never `'x'.fromCharCode(97)`.
3. **Ranges need `&&`.** "Between 97 and 122" is two tests joined by `&&`: `code >= 97 && code <= 122`. The chain `97 <= code <= 122` does not mean that (Mistake 2).
4. **Single characters can be compared directly.** `character >= '0' && character <= '9'` works, because both sides are compared by code. Using codes makes the idea visible; both styles are correct.
5. **A missing position fails quietly.** `charCodeAt` gives `NaN` and `text[i]` gives `undefined`, with no error. Check your index range.
6. **Strings never change, and `reverse()` is for arrays.** Build a new string with an accumulator, or split to an array first.
7. **`split(' ')` is literal.** It does not understand "one or more spaces". Filter out the empty pieces (C7).
8. **Code arithmetic is for English letters.** `toUpperCase()` also handles accented letters; the `+ 32` trick does not, so use it only on `a` to `z` and `A` to `Z`.
9. **Length counts code units**, so emoji have length 2 (C2).

## E. Code examples

Each example gives the problem in words, the plan, the code, a line-by-line explanation and the verified output. The same ideas, with checks, are in [examples.js](./examples.js).

### Example 1: Reading characters and their codes

**Problem in words.** Print every character of `'Hi 5!'` with its position and code, then build `'Hi'` back from two codes, and show the gap between a small and a capital letter.

**Plan.** Walk by index (we want positions), read the code with `charCodeAt`, and use `String.fromCharCode` for the way back.

```js
const text = 'Hi 5!';
for (let index = 0; index < text.length; index += 1) {
  const character = text[index];
  const code = text.charCodeAt(index);
  console.log(`${index}: '${character}' has code ${code}`);
}
console.log(String.fromCharCode(72, 105));
console.log('a'.charCodeAt(0) - 'A'.charCodeAt(0));
```

**Line by line.**

1. The loop runs while `index < text.length`, so `index` is 0 to 4.
2. `text[index]` is the one-character string, and `text.charCodeAt(index)` is its number.
3. The space (position 2) has code 32, and the digit `'5'` has code 53, not 5: the **character** five is a different thing from the **number** five.
4. `String.fromCharCode(72, 105)` turns 72 and 105 into `H` and `i`.
5. The last line shows the distance between `a` (97) and `A` (65): 32.

**Verified output.**

```output
0: 'H' has code 72
1: 'i' has code 105
2: ' ' has code 32
3: '5' has code 53
4: '!' has code 33
Hi
32
```

### Example 2: Lower-casing by code

**Problem in words.** Write `whisperByCode(text)`, which turns every capital letter into a small letter and leaves everything else alone, without calling `toLowerCase`.

**Plan.** Visit each character. If its code is between 65 and 90, add 32 to the code and convert back; otherwise keep the character. Collect the results in an accumulator.

```js
function isUpperLetter(character) {
  const code = character.charCodeAt(0);
  return code >= 65 && code <= 90;
}

function whisperByCode(text) {
  let result = '';
  for (const character of text) {
    if (isUpperLetter(character)) {
      result += String.fromCharCode(character.charCodeAt(0) + 32);
    } else {
      result += character;
    }
  }
  return result;
}

console.log(whisperByCode('Hello, WORLD 42'));
```

**Line by line.**

1. `isUpperLetter` answers "is the code between 65 and 90, both ends included?". A small helper keeps the main loop readable.
2. `result` starts empty, and each turn adds exactly one thing to it.
3. For a capital, `charCodeAt(0) + 32` is the code of the small version, and `String.fromCharCode` makes the character.
4. Anything else (small letters, digits, spaces, commas) is added unchanged, so `H` becomes `h`, `WORLD` becomes `world`, and `42` passes through.

**Verified output.**

```output
hello, world 42
```

### Example 3: Cleaning text and testing a palindrome

**Problem in words.** A **palindrome** reads the same forwards and backwards. Decide whether a sentence such as `'A man, a plan, a canal: Panama'` is a palindrome when capital letters, spaces and punctuation are ignored.

**Plan.** First clean: lower-case the text and keep only letters and digits. Then compare the cleaned text with its reverse (split into characters, reverse, join).

```js
function keepLettersAndDigits(text) {
  let kept = '';
  for (const character of text.toLowerCase()) {
    const code = character.charCodeAt(0);
    const isLetter = code >= 97 && code <= 122;
    const isDigit = code >= 48 && code <= 57;
    if (isLetter || isDigit) {
      kept += character;
    }
  }
  return kept;
}

function isPalindromeText(text) {
  const cleaned = keepLettersAndDigits(text);
  const reversed = cleaned.split('').reverse().join('');
  return cleaned === reversed;
}

console.log(isPalindromeText('A man, a plan, a canal: Panama'));
console.log(isPalindromeText('Hello'));
console.log(isPalindromeText(''));
```

**Line by line.**

1. `toLowerCase()` makes every capital small first, so the letter test only needs the range 97 to 122.
2. Two named booleans make the `if` read like a sentence: keep it if it is a letter **or** a digit.
3. `kept` collects the survivors. The Panama sentence becomes `'amanaplanacanalpanama'`.
4. `cleaned.split('').reverse().join('')` makes the mirror image, and `===` decides.
5. The empty text cleans to `''`, whose reverse is also `''`, so the answer is `true`: nothing can disagree.

**Verified output.**

```output
true
false
true
```

### Example 4: Tidying a sentence

**Problem in words.** Turn messy text such as `'  the   QUICK brown  fox '` into `'The quick brown fox.'`: single spaces, small letters, a capital first letter and a full stop at the end (only if it is not already there). Empty input gives an empty string.

**Plan.** Trim, lower-case, split on spaces, filter out the empty pieces, join with one space. Then capitalise the first character and add the full stop.

```js
function tidySentence(text) {
  const words = text.trim().toLowerCase().split(' ').filter((word) => word !== '');
  if (words.length === 0) {
    return '';
  }
  const sentence = words.join(' ');
  const capitalised = sentence[0].toUpperCase() + sentence.slice(1);
  return sentence.endsWith('.') ? capitalised : capitalised + '.';
}

console.log(tidySentence('  the   QUICK brown  fox '));
console.log(tidySentence('Already fine.'));
console.log(`[${tidySentence('   ')}]`);
```

**Line by line.**

1. The chain runs left to right: `trim` removes the outer spaces, `toLowerCase` makes everything small, `split(' ')` gives the words plus empty pieces, and `filter` removes the empty pieces.
2. If no words survive (the input was only spaces) we return `''` early. Without this guard, `sentence[0]` would be `undefined`.
3. `join(' ')` puts exactly one space between words, and `sentence[0].toUpperCase() + sentence.slice(1)` capitalises only the first character.
4. The last line of the function uses a conditional expression (`condition ? valueIfTrue : valueIfFalse`) to add the full stop only when it is missing.
5. The square brackets in the last output line show that the result really is empty.

**Verified output.**

```output
The quick brown fox.
Already fine.
[]
```

### Example 5: Run-length encoding

**Problem in words.** A **run** is a stretch of the same character repeated. Run-length encoding writes each run as the character followed by how many times it repeats. `'aaabccdddd'` becomes `'a3b1c2d4'`. An empty string gives `''`.

**Plan.** Remember the character of the current run and how long it is. Walk from the second character. If it matches the run, make the run longer. If not, the run has ended: write it into the result and start a new run with the current character. After the loop, write the final run.

```js
function runLengthEncode(text) {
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

console.log(runLengthEncode('aaabccdddd'));
console.log(runLengthEncode('x'));
console.log(`[${runLengthEncode('')}]`);
```

**Line by line.**

1. The empty-string guard is needed because `text[0]` would be `undefined`.
2. `runCharacter` and `runLength` are the loop's memory: they describe the run being counted right now.
3. The loop starts at index 1, because index 0 already started the first run.
4. A match makes the run longer. A mismatch closes it: `runCharacter + runLength` joins a character and a number into text (`'a' + 3` is `'a3'`).
5. The line after the loop is essential. The last run is never followed by a different character, so the loop never closes it. For `'x'` the loop does not run at all, and that final line writes `x1`.

**Verified output.**

```output
a3b1c2d4
x1
[]
```

## F. Manual dry runs

A dry run means running the code by hand and writing down every value. For character work, write down the **character**, its **code** and the **variables** that change.

### Dry run 1: Shifting `xyz` by 3

Letters are numbered `a` = 0 to `z` = 25, and the new index is `(index + 3) % 26`.

| Letter | Code | Index (code - 97) | index + 3 | `% 26` | New code (97 + index) | New letter |
|---|---|---|---|---|---|---|
| `x` | 120 | 23 | 26 | 0 | 97 | `a` |
| `y` | 121 | 24 | 27 | 1 | 98 | `b` |
| `z` | 122 | 25 | 28 | 2 | 99 | `c` |

So `'xyz'` becomes `'abc'`. Without `% 26`, the new codes would be 123, 124 and 125: the characters `{`, `|` and `}`.

### Dry run 2: Run-length encoding of `aabccc`

Trace of `runLengthEncode('aabccc')` from Example 5. The first run starts as `a` with length 1.

| index | `text[index]` | match? | `runCharacter` | `runLength` | `result` after the step |
|---|---|---|---|---|---|
| start | | | `a` | 1 | `''` |
| 1 | `a` | yes | `a` | 2 | `''` |
| 2 | `b` | no: close `a2` | `b` | 1 | `a2` |
| 3 | `c` | no: close `b1` | `c` | 1 | `a2b1` |
| 4 | `c` | yes | `c` | 2 | `a2b1` |
| 5 | `c` | yes | `c` | 3 | `a2b1` |
| after loop | | write the last run | `c` | 3 | `a2b1c3` |

The `c3` is written only by the line after the loop.

### Dry run 3: Tidying `'  big   cat '`

| Step | Code | Value afterwards |
|---|---|---|
| 0 | the input (brackets show the ends) | `[  big   cat ]` |
| 1 | `.trim()` | `[big   cat]` |
| 2 | `.toLowerCase()` | `[big   cat]` (already small) |
| 3 | `.split(' ')` | `['big', '', '', 'cat']` (three spaces leave two empty pieces) |
| 4 | `.filter((word) => word !== '')` | `['big', 'cat']` |
| 5 | `.join(' ')` | `[big cat]` |

Between two words separated by `k` spaces, `split(' ')` leaves `k - 1` empty pieces.

## G. Common mistakes

### Mistake 1: Arithmetic on a character

**What you will see.** The wrong text, or `NaN`:

```js
console.log('a' + 1);
console.log('a' - 1);
console.log(String.fromCharCode('a'.charCodeAt(0) + 1));
```

```output
a1
NaN
b
```

**Why.** A character is text, so `+` joins and `-` cannot subtract. **Fix.** Cross the bridge: `charCodeAt`, then arithmetic, then `String.fromCharCode`.

### Mistake 2: The chained comparison

**What you will see.** A letter test that says `false` for everything:

```js
const character = 'k';
console.log('a' <= character <= 'z');
console.log(character >= 'a' && character <= 'z');
```

```output
false
true
```

**Why.** JavaScript works left to right. `'a' <= character` becomes `true`, and then `true <= 'z'` compares a boolean with text, which is false. Mathematics lets you write `a <= x <= z`, but JavaScript does not. **Fix.** Write two comparisons joined by `&&`.

### Mistake 3: Trusting `split(' ')` with messy spaces

**What you will see.** A wrong word count:

```js
const messy = '  hello   world ';
console.log(messy.split(' ').length);
console.log(messy.trim().split(' ').filter((word) => word !== '').length);
```

```output
7
2
```

**Why.** Every single space is a cut, so the two outer spaces and the extra inner spaces leave empty pieces. **Fix.** Trim, split, then filter out the empty pieces (section C7).

### Mistake 4: Trying to change a string in place

**What you will see.** Either nothing happens, or an error:

```text
word[0] = 'X';                 // silently ignored: word is unchanged
word.reverse();                // TypeError: word.reverse is not a function
```

**Why.** Strings are immutable, and `reverse` belongs to arrays. **Fix.** Build a new string with an accumulator, or convert with `split('')`, change the array, and `join('')`.

### Mistake 5: Forgetting to wrap around

**What you will see.** Symbols instead of letters when a shift passes `z`:

```js
const code = 'y'.charCodeAt(0) + 3;
console.log(String.fromCharCode(code));
console.log(String.fromCharCode(97 + ((code - 97) % 26)));
```

```output
|
b
```

**Why.** Code 124 is the character `|`, not a letter. **Fix.** Convert to an alphabet index, add the shift, take `% 26`, and convert back. For negative shifts, add 26 before the last `%`.

### Mistake 6: Forgetting the last run

**What you will see.** An encoder that loses the end of the text:

```js
function brokenEncode(text) {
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
  return result;
}

console.log(brokenEncode('aaabb'));
```

```output
a3
```

**Why.** A run is written only when a different character appears. The final run has no character after it. **Fix.** Add `result += runCharacter + runLength;` after the loop, as in Example 5. The same shape of bug appears in any "remember the previous item" loop.

### Mistake 7: Surprises with emoji and accents

**What you will see.**

```js
console.log('😀'.length);
console.log('😀'.split('').length);
console.log('É'.toLowerCase());
console.log('É'.charCodeAt(0));
```

```output
2
2
é
201
```

**Why.** The emoji uses two code units, so `length` and `split('')` count and cut two pieces. `É` has code 201, outside the ASCII ranges, so the `+ 32` trick would not give `é` (233), although `toLowerCase()` does. **Fix.** Assume plain English text for code tricks, and use `toLowerCase()` when other alphabets could appear.

## H. Guided exercises

Try each exercise on paper first, then open the answer.

### Guided exercise 1: Predict the output

What does each line print? Write down the codes you use.

```js
const letter = 'd';
console.log(letter.charCodeAt(0));
console.log(String.fromCharCode(letter.charCodeAt(0) - 32));
console.log('Z'.charCodeAt(0) - 'A'.charCodeAt(0));
console.log('b' < 'B');
console.log('10'.split('').reverse().join(''));
```

<details>
<summary>Check your answer</summary>

It prints `100` (`a` is 97, so `d` is 97 + 3), then `D` (100 - 32 is 68, the code of `D`), then `25` (the gap between `A` and `Z`), then `false` (`'b'` is 98, `'B'` is 66, and 98 is not smaller than 66), and last `01`, which is text, not the number 1.

</details>

### Guided exercise 2: Find and fix two bugs

`sumOfDigitsInText('a1b2c3')` should return the number `6` by adding the digits it finds and ignoring everything else. This version has two bugs, each from section G.

```text
function sumOfDigitsInText(text) {
  let total = 0;
  for (const character of text) {
    if ('0' <= character <= '9') {
      total += character;
    }
  }
  return total;
}
```

<details>
<summary>Check your answer</summary>

1. `'0' <= character <= '9'` is a chained comparison (Mistake 2). Use `character >= '0' && character <= '9'`.
2. `total += character` joins text onto a number, giving `'01'`, `'012'` and so on (Mistake 1). Convert the digit character to its value with `character.charCodeAt(0) - 48`.

```js
const assert = require('node:assert/strict');

function sumOfDigitsInText(text) {
  let total = 0;
  for (const character of text) {
    if (character >= '0' && character <= '9') {
      total += character.charCodeAt(0) - 48;
    }
  }
  return total;
}

assert.equal(sumOfDigitsInText('a1b2c3'), 6);
assert.equal(sumOfDigitsInText('no digits'), 0);
assert.equal(sumOfDigitsInText('99'), 18);
console.log('sumOfDigitsInText works');
```

```output
sumOfDigitsInText works
```

</details>

### Guided exercise 3: Fill in the template

Complete `joinWithAnd(words)` so that `['red']` gives `'red'`, `['red', 'blue']` gives `'red and blue'`, and `['red', 'green', 'blue']` gives `'red, green and blue'`. An empty array gives `''`. (The practice template is explained in [Values and variables](../../01-javascript-fundamentals/01-values-and-variables/lesson.md).)

```js
function joinWithAnd(words) {
  // TODO: handle 0 and 1 words, then join all but the last with ', ' and add ' and ' and the last
}
```

<details>
<summary>Check your answer</summary>

```js
const assert = require('node:assert/strict');

function joinWithAnd(words) {
  if (words.length === 0) {
    return '';
  }
  if (words.length === 1) {
    return words[0];
  }
  const allButLast = words.slice(0, -1).join(', ');
  return `${allButLast} and ${words[words.length - 1]}`;
}

assert.equal(joinWithAnd([]), '');
assert.equal(joinWithAnd(['red']), 'red');
assert.equal(joinWithAnd(['red', 'blue']), 'red and blue');
assert.equal(joinWithAnd(['red', 'green', 'blue']), 'red, green and blue');
console.log('joinWithAnd works');
```

```output
joinWithAnd works
```

`slice(0, -1)` keeps everything except the last item, and `join(', ')` puts the glue between them only. The cases for 0 and 1 words are handled first because the general formula needs at least two.

</details>

## I. Practice problems

Time to practise. [Open the 50 practice problems](./problems.md). They start with codes, move through reversing, case changes, words and cleaning, then Caesar shifts, run-length encoding, comparisons and string building, and finish with applications such as password checks, word wrapping and adding numbers stored as text. Every problem **returns** its answer, so each is checked with plain `assert` lines.

Suggested pacing: do **Problems 01 to 10**, then re-read sections C2 and C3. Do **11 to 20**, then re-read section G. For **21 to 40** write a table like the dry runs above for one small input before coding. Plan **41 to 50** on paper first, with small inputs, and try each without hints before opening Hint 1.

## J. Mastery checklist

You are ready to move on when you can tick every line without looking at the lesson.

- [ ] I can write the code of a character and build a character from a code, and name the code ranges of digits, capitals and small letters.
- [ ] I can test whether a character is a letter or a digit using code ranges joined with `&&`.
- [ ] I can change the case of a letter by adding or subtracting 32, and say why that works only for English letters.
- [ ] I can turn a string into an array of characters, change it and join it back, and explain why `reverse()` needs an array.
- [ ] I can build a result with an accumulator, skipping characters to delete them.
- [ ] I can split a sentence into words, remove the empty pieces caused by repeated spaces, and join the words again.
- [ ] I can shift a letter around the alphabet with `% 26`, including a shift that passes `z` and a negative shift.
- [ ] I can write a loop that remembers the previous character, and I remember to deal with the last run.
- [ ] I can say how two strings are compared with `<`, and why capital letters sort before small ones.
- [ ] I can explain why `'😀'.length` is `2`.

## K. Revision

### Recap

A string is a sequence of characters, and each character is a number underneath: `charCodeAt` reads the code and `String.fromCharCode` builds a character from a code. Arithmetic on codes tests ranges, changes case (plus or minus 32) and shifts letters (`% 26`). `split` and `join` move between a string and an array, and an accumulator builds new text. Real text needs normalising: trim, change the case, split, drop empty pieces and join. Filtering, mapping, remembering the previous character and mirror comparison solve most problems in this topic, and `<` compares by code.

### Rules to remember

- A character is a string of length 1. Convert to a code before doing arithmetic, and back with `String.fromCharCode`.
- Digits are 48 to 57, capitals 65 to 90, small letters 97 to 122, and a small letter is its capital + 32.
- Test a range with `&&`, never with a chain like `'a' <= ch <= 'z'`.
- Strings never change: use an accumulator, or split, change the array and join.
- `split(' ')` makes an empty piece for every extra space: filter them out.
- Wrap around with `% 26`, and add 26 before the last `%` when a shift can be negative.
- A loop that remembers the previous item must finish the last item after the loop.
- `<` compares by code at the first difference, so `'Zebra' < 'apple'`.
- Length counts code units, so emoji count as 2.

### Self-test

**1.** What does `'a'.charCodeAt(0)` return, and what are the codes of `'b'` and `'A'`?

<details>
<summary>Answer</summary>

`'a'` is `97`, so `'b'` is `98`. `'A'` is `65`, which is 32 less than `'a'`.

</details>

**2.** Write one expression that turns the letter `'g'` into `'G'` using codes.

<details>
<summary>Answer</summary>

`String.fromCharCode('g'.charCodeAt(0) - 32)`. The code of `'g'` is 103, 103 - 32 is 71, and 71 is the code of `'G'`.

</details>

**3.** What does `'a  b'.split(' ')` give, and how do you get `['a', 'b']`?

<details>
<summary>Answer</summary>

It gives `['a', '', 'b']`: the two spaces cut the text twice and leave an empty piece between them. Apply `.filter((piece) => piece !== '')` to remove it.

</details>

**4.** Why does `'a' <= letter <= 'z'` not test for a small letter?

<details>
<summary>Answer</summary>

It is evaluated left to right. `'a' <= letter` becomes `true` or `false`, and that boolean is then compared with `'z'`, which is not what you meant. Write `letter >= 'a' && letter <= 'z'`.

</details>

**5.** Which letter is `'x'` after a shift of 5 around the alphabet?

<details>
<summary>Answer</summary>

`'x'` is index 23. `23 + 5 = 28`, and `28 % 26` is `2`, which is `'c'`.

</details>

**Previous:** [Sorting Basics with sort() and Comparators](../03-sorting-basics/lesson.md) · **Next:** [Objects as Lookup Tables](../05-objects-as-lookup-tables/lesson.md)
