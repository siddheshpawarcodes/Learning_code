# Strings as Data Structures

> **Phase 5 · Topic 2 of 11 · Level 3 · Estimated time: 10 hours**
> **Prerequisites:** [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md)
> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)

## A. Why this topic matters

You have used strings since your first week. Now look at one the way a data-structure designer does: as a **row of characters stored in order**, with a price tag on every operation. Reading the third character is cheap. Joining two strings, cutting out a piece, or searching a long text each cost something, and inside a loop that cost can grow until a program that felt instant takes minutes.

You will meet this in real programs:

- **Text editors and search boxes.** Ctrl+F is a substring search. Typing one letter into a huge document must not copy the whole document each time.
- **Parsing.** Log lines, CSV files, URLs, settings files and source code are all read by cutting a string into **tokens** (meaningful pieces).
- **Compression.** Writing `aaaaaaaa` as `a8` is the idea behind many file formats.
- **Interviews and everyday code.** Palindromes, anagrams, rotations and subsequences appear constantly, and knowing what `+` and `slice` cost separates a quick solution from a slow one.

## B. Prerequisites

- Indexing, `length`, `slice`, comparing and immutability of strings: [Strings and Template Literals](../../01-javascript-fundamentals/05-strings-and-template-literals/lesson.md).
- Character codes, `split`/`join` and word processing: [Strings and Character Processing](../../03-javascript-for-dsa/04-strings-and-character-processing/lesson.md).
- Array costs, `push`/`join` and the class primer: [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md).
- Tables with string keys: [Objects as Lookup Tables](../../03-javascript-for-dsa/05-objects-as-lookup-tables/lesson.md), [Map and Set](../../03-javascript-for-dsa/06-map-and-set/lesson.md), [Frequency Counters](../../03-javascript-for-dsa/07-frequency-counters/lesson.md).
- References and copies: [References, Copying and Mutability](../../03-javascript-for-dsa/09-references-copying-and-mutability/lesson.md).
- Counting work: [Big O Notation](../../04-complexity-analysis/02-big-o-notation/lesson.md), [Brute Force vs Optimized](../../04-complexity-analysis/04-brute-force-vs-optimized/lesson.md).

## C. Explanation from zero

### A plaque with numbered letters

Picture a metal plaque with one letter engraved in each numbered slot. You can read any slot instantly: "slot 3 holds `l`". But you cannot erase and re-engrave one letter. To fix a typo you must engrave a **new plaque**, copying every letter that was already right.

That is a JavaScript string: a row of characters, numbered from `0`, and **immutable**, meaning it never changes once created. Operations that look like changes, such as `toUpperCase()`, `slice()` or `+`, give you a new plaque and leave the old one alone.

```text
index:   0   1   2   3   4
       +---+---+---+---+---+
       | h | e | l | l | o |      length is 5, the last index is 4
       +---+---+---+---+---+
```

### Reading is cheap

`text.length` and `text[i]` take the same time however long the text is: **O(1)**. The length is stored, and slot `i` is found by arithmetic, as in an array.

One honest detail: JavaScript stores text as 16-bit **code units**, and `length` counts those. Ordinary letters use one unit each, but an emoji uses **two**, so `'hi\u{1F600}'.length` is 4 although a person sees three characters. `[...text]` and `for (const char of text)` walk whole characters instead. This topic uses ordinary letters unless a problem says otherwise.

### Changing is copying

An "edit" builds a new string from pieces: `'b' + word.slice(1)` turns `cat` into `bat`. For many edits, use the string's editable twin, an **array of characters**: `[...word]` makes it, you change slots freely, and `.join('')` turns it back into a string.

### The copy model: what building text really costs

To keep the arithmetic honest we use the **copy model**: creating a string of length L writes L characters. So `a + b` costs about `a.length + b.length`, and `text.slice(i)` costs about `text.length - i`.

Now build a text of n characters by appending one character at a time with `result = result + 'x'`. The first step writes 1 character, the second 2, the third 3, so the total is 1 + 2 + ... + n = n(n + 1) / 2. That is **O(n²)**: double the text and the work quadruples.

| n (characters) | writes with `+` in a loop | writes with one `join` |
|---|---|---|
| 10 | 55 | 10 |
| 100 | 5,050 | 100 |
| 1,000 | 500,500 | 1,000 |
| 100,000 | 5,000,050,000 | 100,000 |

The cure is the sticky-note trick. Do not engrave the plaque after every word. Collect the words on **sticky notes** (an array, where `push` is amortized O(1)) and engrave once at the end with `join`, which writes each character exactly once: **O(n)**. Wrapping that idea in a small class gives a **StringBuilder**, the name other languages use for it (Example 2).

Slicing in a loop has the same trap. `while (rest.length > 0) { rest = rest.slice(1); }` copies n - 1, then n - 2, then n - 3 characters, which is O(n²) in total. The cure is to keep a **number**, the index of where you are, and read `text[index]`: no copies at all. A good rule: **pass indexes around, not substrings.**

A word of honesty about real engines. V8 (the engine behind Node.js and Chrome) often stores the result of `+` as a lightweight tree of pieces and can share memory between a string and its slices, so a `+=` loop is frequently faster than the copy model predicts. Those tricks differ between engines and versions and can move the cost to the moment the text is first read. Treat the copy model as the design rule, and measure before you rewrite working code.

### The words you need

Take `banana`:

| Word | Meaning | Example from `banana` |
|---|---|---|
| **Prefix** | the first k characters | `ban` |
| **Suffix** | the last k characters | `ana` |
| **Substring** | a **contiguous** piece | `nan` |
| **Subsequence** | characters in the original order, gaps allowed | `bnn` (positions 0, 2, 4) |
| **Rotation** | cut anywhere, move the front part to the back | `nanaba` |
| **Palindrome** | reads the same backwards | `level` |
| **Anagram** | same letters, any order | `listen` and `silent` |

Every substring is a subsequence, but not the other way round. The empty string `''` is a prefix, suffix, substring and subsequence of every string, so empty input deserves its own test.

### Comparing strings

`a === b` checks the lengths, then compares character by character from the left and stops at the **first difference**. Two long strings that differ at the first character are compared quickly; two equal strings cost their full length. `a < b` also stops at the first difference and orders by code unit, so capital letters come before lowercase ones.

### Naive substring search

To find `pattern` inside `text`, imagine a transparent ruler with the pattern printed on it, slid along the text one step at a time. At each **start position** you compare letter by letter and stop at the first mismatch; if all letters match you have found it, otherwise you slide one step to the right.

```text
text:      a b c a b d        pattern: a b d
start 0:   a b c              a b d     c is not d: stop after 3 comparisons
start 1:     b                  a       b is not a: stop after 1
start 2:       c                a       c is not a: stop after 1
start 3:         a b d          a b d   all 3 match: found at index 3
```

If the text has n characters and the pattern m, there are n - m + 1 start positions and each needs at most m comparisons, so the cost is at most **(n - m + 1) · m**, which is **O(n · m)**. The **best case** (pattern absent, every start fails on its first letter) is about n comparisons. The **worst case** is text like `aaaaaaaaaa` with pattern `aaab`: every start matches three letters before failing on the fourth. Smarter algorithms exist, but this loop is the baseline you must be able to write and analyze. (In everyday code you would call the built-in `indexOf`; in the practice problems, when the search is the point, write the loop yourself.)

**The rotation trick.** `second` is a rotation of `first` exactly when the lengths are equal and `second` occurs inside `first + first`. Reason: rotating means cutting the text at some point and reading on, and `first + first` contains every possible cut. For `abcde`, the doubled text `abcdeabcde` contains `cdeab` at index 2.

### Four small tools

- **Palindrome by mirror.** Keep two indexes, `left` at the start and `right` at the end, compare `text[left]` with `text[right]`, then move both inward. One mismatch means "no". No reversed copy is made, so the extra space is O(1), against O(n) for a copy.
- **Anagram by counting.** Sorting both words' letters costs O(n log n). Counting is faster: for lowercase letters keep an **array of 26 counters**, where slot `char.charCodeAt(0) - 97` belongs to that letter. Add one per letter of the first word, subtract one per letter of the second; the words are anagrams exactly when every counter ends at 0. That is O(n) time and O(1) space, a tiny hash table made from an array.
- **Subsequence by one walk.** Walk through `text` once with a counter `matched` pointing into `pattern`; whenever `text[i] === pattern[matched]`, advance `matched`. If it reaches `pattern.length`, the pattern is a subsequence. Taking the **earliest** match is always safe, because it leaves the most text for the rest. O(n).
- **Runs.** A **run** is a maximal block of the same character: `aaabcc` has runs `a×3`, `b×1`, `c×2`. Storing them as pairs, `[['a', 3], ['b', 1], ['c', 2]]`, is **run-length encoding** (RLE). As text it is `a3b1c2`, which is ambiguous when the input contains digits, so many problems keep the pairs. Compression only pays when runs are long: `abc` becomes `a1b1c1`, which is bigger.

### Tokenising

A **token** is one meaningful piece of text. In `12 + 345*(6-7)` you see the numbers `12`, `345`, `6`, `7` and the symbols `+`, `*`, `(`, `-`, `)`. When one separator divides the text (`'a,b,c'.split(',')`) a split is enough. When tokens have different shapes you need a **scanner**: a loop with a **position** (a cursor). At each step look at `text[position]`, decide what kind of token starts there, consume all the characters of that kind, store the token, and move `position` past it. Every branch must move the position forward, otherwise the loop never ends. Cut each token out with **one** `slice(start, end)`.

### String-keyed lookups

A `Map` or an object with string keys answers "what goes with this word?" in about one step, though the engine must read the key's characters, so a very long key costs more. The useful trick is a **canonical key**: transform strings so that things you consider equal get the same key. The lower-cased word catches `Apple` and `apple`; the sorted letters of a word (`silent` and `listen` both give `eilnst`) catch anagrams. Build the table once, then answer many questions quickly.

## D. Syntax and rules

| Tool | What it does | Cost (n = length of the text) |
|---|---|---|
| `text.length` | number of code units | O(1) |
| `text[i]`, `text.at(-1)` | one character, or `undefined` past the end | O(1) |
| `a + b` | a new joined string | O(a.length + b.length) in the copy model |
| `text.slice(i, j)` | a new string from `i` up to, not including, `j` | O(j - i) |
| `a === b` | same characters? | O(n) worst, stops at the first difference |
| `[...text]` | array of whole characters | O(n) |
| `array.join('')` | one string from many pieces | O(total length) |
| `text.charCodeAt(i)` | the number code of one character | O(1) |

Syntax pieces used in this topic:

- **Two indexes in one `for`.** `for (let left = 0, right = text.length - 1; left < right; left += 1, right -= 1)` declares two variables, and the commas let both move on every round.
- **A counter array.** `new Array(26).fill(0)` makes 26 slots all holding `0`. `letter.charCodeAt(0) - 97` turns `'a'` into slot 0, `'b'` into slot 1, and so on.
- **`return this;`** at the end of a class method gives the object back, so calls chain: `builder.append('a').append('b')`.
- **Class state.** `constructor` runs once per `new`, and `this` is the object being built; a `StringBuilder` keeps its data in properties such as `this.pieces`.

Rules, each with its reason:

1. **Never expect `text[i] = x` to work.** Strings are immutable; build a new string, or edit an array and `join`.
2. **Build large output with an array and one `join`**, or a StringBuilder, because repeated `+` or `slice` in a loop is O(n²) in the copy model.
3. **Walk with indexes, not substrings.** A number costs nothing; a slice costs a copy.
4. **The last start position of a search is `text.length - pattern.length`.** Loop with `<=`, or the final position is never tried.
5. **Test the empty string and unequal lengths first.** They are valid inputs and frequent sources of wrong answers.
6. **Compare arrays by content, not with `===`.** Two arrays are two objects, so `===` is `false`; `join('')` the letters first.
7. **When the search itself is the point, write the loop.** `indexOf` and `includes` are right in real code, but they hide the cost you are learning about.

## E. Code examples

### Example 1: Read a string, then "change" it

**Problem.** Show that a string cannot be edited in place, and make the two honest alternatives: a new string from pieces, and the array twin.

**Plan.** Try the edit and see it fail; build `'b' + word.slice(1)`; spread the word into an array, edit the array, join it. Finally compare `length` with the number of characters.

```js
const word = 'cat';
console.log(word.length, word[0], word[2], word[3]);

word[0] = 'b'; // refused: a string cannot be edited (a strict-mode file would throw an error)
console.log(word);

const changed = 'b' + word.slice(1); // a NEW string built from kept pieces
console.log(changed, word);

const letters = [...word]; // an array is the editable twin of a string
letters[0] = 'r';
console.log(letters.join(''), word);

const smile = 'hi\u{1F600}'; // an emoji written as an escape
console.log(smile.length, [...smile].length);
```

```output
3 c t undefined
cat
bat cat
rat cat
4 3
```

**Line-by-line explanation.**

1. `word.length` is 3 and the valid indexes are 0 to 2. `word[3]` is one past the end, so it is `undefined`, not an error.
2. `word[0] = 'b';` does nothing in this (non-strict) file, so the next line prints `cat`. In a strict file it throws a `TypeError`.
3. `'b' + word.slice(1)` joins `b` with `at` into a **new** string `bat`; `word` is still `cat`.
4. `[...word]` copies the characters into an array. Changing `letters[0]` changes the array only, and `join('')` builds a string from it.
5. `\u{1F600}` is one character to a reader but two code units, so `length` is 4 while the spread array has 3 items.

### Example 2: Counting the copies, then a StringBuilder

**Problem.** Count how many characters the copy model says a `+` loop writes, then build a `StringBuilder` that avoids the cost.

**Plan.** Step *k* of the loop writes *k* characters, so add 1 + 2 + ... + n. For the builder: `append` pushes a piece, and `toString` joins all pieces once and remembers the result until the next `append`.

```js
function copiesByPlus(charCount) {
  let copies = 0;
  for (let length = 1; length <= charCount; length += 1) {
    copies += length; // result = result + 'x' writes out the whole new string
  }
  return copies;
}

class StringBuilder {
  constructor() {
    this.pieces = [];
    this.cached = null; // the joined text, kept until the next append
  }

  append(text) {
    this.pieces.push(text);
    this.cached = null; // the old joined text is out of date
    return this;
  }

  toString() {
    if (this.cached === null) {
      this.cached = this.pieces.join('');
    }
    return this.cached;
  }
}

console.log(copiesByPlus(10), copiesByPlus(100), copiesByPlus(1000));

const builder = new StringBuilder().append('Hello').append(', ').append('world');
console.log(builder.toString(), builder.pieces.length);
builder.append('!');
console.log(builder.toString());
```

```output
55 5050 500500
Hello, world 3
Hello, world!
```

**Line-by-line explanation.**

1. In `copiesByPlus`, `length` is the size of the string after each append, and `copies += length;` adds the characters written in that step. For 1,000 characters the total is 500,500, as in the table in section C.
2. `append` pushes the piece (cheap) and sets `cached` back to `null`, because text joined earlier no longer includes this piece. `return this;` allows chaining.
3. `toString` joins only when `cached` is `null`, so asking twice in a row costs one join. The three appends left three pieces, and the join wrote each character once.
4. The last append resets the cache, so the final `toString` builds `Hello, world!`. Forgetting that reset is a classic bug (Problem 23).

### Example 3: Naive search with every comparison counted, and rotations

**Problem.** Write the sliding-ruler search so it also reports how many comparisons it made, then use it to test whether one word is a rotation of another.

**Plan.** For each `start` from 0 to `text.length - pattern.length`, compare `text[start + offset]` with `pattern[offset]` for `offset = 0, 1, 2...`, counting each comparison and breaking at the first mismatch. If `offset` reaches the pattern length, return the start.

```js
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

function isRotationOf(first, second) {
  return first.length === second.length && searchWithCount(first + first, second).index !== -1;
}

console.log(searchWithCount('hello world', 'world'), searchWithCount('aaaaaaaaaa', 'aaab'));
console.log(isRotationOf('abcde', 'cdeab'), isRotationOf('abcde', 'cdeba'));
```

```output
{ index: 6, comparisons: 11 } { index: -1, comparisons: 28 }
true false
```

**Line-by-line explanation.**

1. The outer `for` tries each start position; `text.length - pattern.length` is the last start where the pattern still fits.
2. The inner `while` counts one comparison, and `break` leaves it at the first mismatch. A full match leaves it because `offset` reached `pattern.length`, and then we return the start with the count. If no start works, we return `-1`.
3. For `world` in `hello world`: starts 0 to 5 fail on their first letter (6 comparisons) and start 6 matches all 5 letters: 11. For `aaab` in ten `a`s there are 7 starts, each costing 4 comparisons: 28, the worst-case shape `(n - m + 1) · m`.
4. `isRotationOf` checks the lengths first, then searches for `second` inside `first + first`.

### Example 4: A tokenizer with a position

**Problem.** Split `12 + 345*(6-7)` into numbers and one-character symbols, ignoring spaces.

**Plan.** `position = 0`. While there is text left: a space moves on; a digit starts a number, so find where the digits end and `slice` them out; anything else is a one-character token.

```js
function isDigit(char) {
  return char >= '0' && char <= '9';
}

function tokenize(text) {
  const tokens = [];
  let position = 0;
  while (position < text.length) {
    if (text[position] === ' ') {
      position += 1;
    } else if (isDigit(text[position])) {
      let end = position;
      while (end < text.length && isDigit(text[end])) {
        end += 1;
      }
      tokens.push(text.slice(position, end)); // one slice per token, not per character
      position = end;
    } else {
      tokens.push(text[position]);
      position += 1;
    }
  }
  return tokens;
}

console.log(tokenize('12 + 345*(6-7)').join('|'));
console.log(tokenize('   ').length);
```

```output
12|+|345|*|(|6|-|7|)
0
```

**Line-by-line explanation.**

1. `isDigit` compares one-character strings; `'0'` to `'9'` are ordered by code, so this range test works for digits.
2. Every branch ends by moving `position` forward (`+= 1` or `= end`), which guarantees the loop finishes.
3. In the digit branch, `end` walks while it sees digits. The check `end < text.length` comes **first** so we never read past the end. The characters from `position` up to `end` are one token.
4. Any other character is a one-character token. Three spaces produce no tokens.

### Example 5: Four small tools

**Problem.** Write the palindrome mirror check, the anagram counter, the subsequence walk and the run builder from section C, and run each once.

**Plan.** As described in section C. For the runs: if the current character equals the previous one, grow the last pair; otherwise start a new pair.

```js
function isPalindromeByMirror(text) {
  for (let left = 0, right = text.length - 1; left < right; left += 1, right -= 1) {
    if (text[left] !== text[right]) {
      return false;
    }
  }
  return true;
}

function areAnagrams(first, second) {
  const counts = new Array(26).fill(0); // slot 0 is 'a', slot 25 is 'z'
  for (const char of first) {
    counts[char.charCodeAt(0) - 97] += 1;
  }
  for (const char of second) {
    counts[char.charCodeAt(0) - 97] -= 1;
  }
  return counts.every((count) => count === 0);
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

function toRuns(text) {
  const runs = [];
  for (let i = 0; i < text.length; i += 1) {
    if (i > 0 && text[i] === text[i - 1]) {
      runs[runs.length - 1][1] += 1; // the same letter again: grow the last run
    } else {
      runs.push([text[i], 1]);
    }
  }
  return runs;
}

console.log(isPalindromeByMirror('level'), isPalindromeByMirror('abca'));
console.log(areAnagrams('listen', 'silent'), areAnagrams('abc', 'abd'));
console.log(isSubsequenceOf('ace', 'abcde'), isSubsequenceOf('aec', 'abcde'));
console.log(toRuns('aaabcc').map((run) => run[0] + run[1]).join(''));
```

```output
true false
true false
true false
a3b1c2
```

**Line-by-line explanation.**

1. The palindrome loop stops when `left` and `right` meet or cross, so an odd word's middle letter is never compared with itself, and an empty or one-letter string passes at once.
2. `areAnagrams` adds a count per letter of the first word and subtracts one per letter of the second; `counts.every(...)` asks whether every slot is 0.
3. `isSubsequenceOf` keeps `matched` as "how many pattern letters I have found". For `aec` the `e` is found, but no `c` comes after it, so `matched` stays at 2.
4. In `toRuns`, `runs[runs.length - 1]` is the last pair and `[1] += 1` raises its count; `map(...)` glues each letter to its count.

## F. Manual dry runs

### Dry run 1: Naive search for `abd` in `abcabd`

Calling `searchWithCount('abcabd', 'abd')`; there are 6 - 3 + 1 = 4 starts.

| `start` | letters compared (text vs pattern) | comparisons this start | total | Result |
|---|---|---|---|---|
| 0 | a=a, b=b, c≠d | 3 | 3 | mismatch, slide |
| 1 | b≠a | 1 | 4 | mismatch, slide |
| 2 | c≠a | 1 | 5 | mismatch, slide |
| 3 | a=a, b=b, d=d | 3 | 8 | `offset` is 3: return `{ index: 3, comparisons: 8 }` |

### Dry run 2: Tokenising `12+3`

| Step | `position` | `text[position]` | Branch | Token stored | `position` after |
|---|---|---|---|---|---|
| 1 | 0 | `1` | digit; `end` walks 0, 1, stops at 2 | `12` | 2 |
| 2 | 2 | `+` | other | `+` | 3 |
| 3 | 3 | `3` | digit; `end` walks to 4, the end | `3` | 4 |

`position` is 4, equal to the length, so the loop ends with `['12', '+', '3']`.

## G. Common mistakes

### Mistake 1: Editing a character in place

**What you will see.** `name[0] = 'J';` does nothing in a normal file (it throws a `TypeError` in a strict one), and the string keeps its first letter.

**Why.** Strings are immutable, like the engraved plaque.

**Fix.** Build a new string, `'J' + name.slice(1)`, or spread into an array, change the slot and `join('')`.

### Mistake 2: Building a large string in a hidden quadratic loop

**What you will see.** Correct code that gets dramatically slower as the input grows.

```js
// SLOW in the copy model: every round writes out the whole string again
let report = '';
for (let line = 0; line < 100000; line += 1) {
  report = report + 'row ' + line + '\n';
}
```

**Why.** Each `+` creates a longer string and copies the old text into it, so the total work is about n² / 2. `rest = rest.slice(1)` in a loop has the same shape.

**Fix.** Push the pieces into an array and `join` once (or use a StringBuilder), and walk by index instead of slicing.

### Mistake 3: Missing the last start position

**What you will see.** A search finds the pattern everywhere except at the very end of the text.

```js
// WRONG: for text 'abcd' and pattern 'cd' the last start (index 2) is never tried
for (let start = 0; start < text.length - pattern.length; start += 1) {
  // compare here
}
```

**Why.** The last start where the pattern fits is `text.length - pattern.length`, and `<` stops one short.

**Fix.** Use `<=`. Test with a pattern at the very start, in the middle and at the very end.

### Mistake 4: Forgetting the empty string and the last run

**What you will see.** A run-length encoder that writes a run when the letter **changes** drops the final run, and code that reads `text[0]` misbehaves on `''`.

**Why.** No "next different letter" follows the last run, and an empty string has no first character.

**Fix.** Grow-or-create pairs as in `toRuns`, or flush the last run after the loop. Always test `''` and a one-character string.

### Mistake 5: Comparing arrays with `===`

**What you will see.** `[...a].sort() === [...b].sort()` is `false` even for `listen` and `silent`.

**Why.** Each `[...]` makes a new array, and `===` asks "the very same object?", never "the same contents?".

**Fix.** Turn each sorted array back into text first: `[...a].sort().join('') === [...b].sort().join('')`.

### Mistake 6: A tokenizer that never moves on

**What you will see.** The program hangs, or misbehaves at the end of the text.

**Why.** One branch forgot to change `position`, or the digit loop tested `isDigit(text[end])` before checking `end < text.length`.

**Fix.** Every branch must move `position` forward, and the bounds check goes first in `&&` conditions.

## H. Guided exercises

### Guided exercise 1: Predict, then run

What does this print, and why do `saved` and `text` end up different?

```js
let text = 'ab';
const saved = text;
text = text + 'c';
text += 'd';
const letters = [...text];
letters.pop();
console.log(saved, text, saved === 'ab');
console.log(letters.join(''), text);
```

<details><summary>Check your answer</summary>

It prints `ab abcd true` and then `abc abcd`. A string never changes: `text + 'c'` builds a **new** string and `text` is pointed at it, while `saved` still names the old `ab`. The spread `[...text]` copies the characters into a new array, so `pop()` shortens the array but cannot touch the string.

</details>

### Guided exercise 2: Count the damage

A loop appends 20,000 one-character pieces with `+=`. In the copy model, how many characters are written? How many with `join`? Name the fix.

<details><summary>Check your answer</summary>

With `+=`: 20,000 × 20,001 / 2 = 200,010,000 characters written. With one `join`: 20,000. The fix is to `push` each piece into an array (or a StringBuilder) and `join` once at the end: O(n²) against O(n).

</details>

### Guided exercise 3: Run-length text

Write `encodeRuns(text)` that returns `'a3b1c2'` for `'aaabcc'` and `''` for `''`. Assume the text has no digits.

<details><summary>Check your answer</summary>

```js
function encodeRuns(text) {
  const pieces = [];
  let runStart = 0;
  for (let i = 1; i <= text.length; i += 1) {
    if (i === text.length || text[i] !== text[runStart]) {
      pieces.push(text[runStart] + (i - runStart));
      runStart = i;
    }
  }
  return pieces.join('');
}
```

`runStart` is where the current run began. When the next letter differs, or we reach the end (`i === text.length`, which also flushes the last run), we store the letter and the run length `i - runStart`. For `''` the loop does not run (`1 <= 0` is false), so the result is `''`. The pieces are collected in an array and joined once.

</details>

## I. Practice problems

Now it is your turn: [open the 50 problems](./problems.md). They start with reading and rebuilding strings and counting the copies, move through the naive search, the StringBuilder, palindromes, anagrams, subsequences, runs and rotations, then tokenising and string-keyed lookups, and end with a scanner class, a suffix array and a comparison of two versions of a text.

Suggested pacing: **problems 1-10** after sections C to E; **11-20**, then re-read section G; **21-30** after redoing dry runs 1 and 2 by hand; **31-40** slowly, always testing `''` and one-character strings; then one of **41-50** per sitting, opening a solution only after your version passes the examples.

## J. Mastery checklist

- [ ] I can explain why `text[0] = 'x'` does not change a string, and give two ways to get the edited text.
- [ ] I can compute the characters written by a `+` loop with n(n + 1) / 2, and explain how `join` brings it down to n.
- [ ] I can write the naive substring search from memory, including the last start position, and state its best and worst case in terms of n and m.
- [ ] I can write a StringBuilder class with `append` and `toString`, and explain what the cache is for.
- [ ] I can check a palindrome with two indexes, and test an anagram with a 26-slot counter array, stating each one's time and space.
- [ ] I can test a subsequence with one walk, and tell a substring from a subsequence.
- [ ] I can build run-length pairs and say when compression does not help.
- [ ] I can write a scanner with a `position` that tokenises numbers and symbols and always moves forward.
- [ ] I can build a canonical key (lower-case, sorted letters) and use it with a `Map`.

## K. Revision

### Recap

A string is an immutable, numbered row of characters: reading by index is O(1), and every change builds a new string. In the copy model, repeated `+` or slicing costs O(n²), so collect pieces and `join` once (a StringBuilder), and walk with indexes. Naive substring search tries every start position and costs up to (n - m + 1) · m comparisons. Palindromes, anagrams, subsequences and runs each need one careful pass, tokenising needs a scanner with a moving position, and canonical keys turn strings into lookups.

### Rules to remember

- Strings never change; every "edit" is a new string. The editable twin is an array of characters.
- Copy model: repeated `+` or `slice` in a loop is O(n²). Collect pieces and `join` once, or walk by index.
- Naive search: starts 0 to `n - m` (use `<=`), stop at the first mismatch, O(n · m) worst case.
- A scanner moves `position` forward in every branch and checks bounds before reading.
- Test `''`, one character, and unequal lengths every time.

### Self-test

1. Why does `word[0] = 'b'` not change `word`, and what are two ways to get `bat` from `cat`?

<details><summary>Answer</summary>

Strings are immutable, so a character cannot be replaced in place. Build a new string, `'b' + word.slice(1)`, or spread into an array, change slot 0 and `join('')`.

</details>

2. In the copy model, how many characters are written when a 1,000-character text is built one character at a time with `+=`, and how many with one `join`?

<details><summary>Answer</summary>

1 + 2 + ... + 1000 = 500,500 with `+=`, against 1,000 with one `join`.

</details>

3. Text length n = 1,000 and pattern length m = 10, pattern absent. What are the best and the worst number of comparisons for naive search?

<details><summary>Answer</summary>

There are 991 start positions. Best case: every start fails on its first letter, so 991 comparisons. Worst case: every start matches 9 letters before failing, so 991 × 10 = 9,910 (the bound `(n - m + 1) · m`).

</details>

4. How do you test whether `dabc` is a rotation of `abcd`?

<details><summary>Answer</summary>

Check that the lengths are equal (both 4), then search for `dabc` inside `abcd` + `abcd` = `abcdabcd`. It occurs at index 3, so the answer is yes.

</details>

5. Which of `abc`, `ace` and `aec` are substrings of `abcde`, and which are subsequences?

<details><summary>Answer</summary>

`abc` is both (contiguous, so also in order). `ace` is only a subsequence (the letters appear in order with gaps). `aec` is neither: after the `e` there is no `c`.

</details>

**Previous:** [Arrays and Dynamic Arrays](../01-arrays-and-dynamic-arrays/lesson.md) · **Next:** [Linked Lists](../03-linked-lists/lesson.md)
