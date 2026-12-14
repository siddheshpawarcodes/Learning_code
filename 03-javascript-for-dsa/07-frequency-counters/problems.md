# Frequency Counters: 50 Practice Problems

> **Topic:** [lesson](./lesson.md) · **Phase 3** · **Level 2**
> **Prerequisites:** [Map and Set](../06-map-and-set/lesson.md)
> **Run your code with:** `node your-file.js`

## Learning objectives

After finishing these 50 problems you will be able to:

- Build a frequency table for characters, words and numbers with an object and with a `Map`, and say which one a problem needs.
- Read a table: ask for one count, scan for the most or least frequent key, and settle ties on purpose.
- Compare two tables to decide anagrams, permutations and "can this be built from that?".
- Take a second pass over the input when order matters (first unique).
- Turn a table into sorted `[key, count]` pairs for top-k and sort-by-frequency questions.
- Count the counts (frequency of frequencies) for "equal usage", "unique counts" and "remove one" questions.
- Use counts directly in arithmetic: pairs from a count `c` is `c * (c - 1) / 2`, palindromes from odd counts, rounds from counts.
- State time as O(n) and extra space as O(k), and say what n and k stand for.

## The concept in brief

A **frequency table** pairs every different item with how many times it appears. You build it in one pass: look the item up, start at 0 when it is new, add 1, store it back. After that the table answers questions without touching the input again. Let n be the number of items and k the number of different items: building is O(n) time and O(k) extra space.

Almost every problem is one or more of six jobs:

| Job | Question it answers | Typical tool |
|---|---|---|
| Ask | How many times does X appear? | `counts.get(x) ?? 0` |
| Scan | Most, least, majority, ties? | loop over the table, keep the best |
| Compare | Anagram, permutation, can it be built? | build one table, subtract the other |
| Second pass | First unique, keep only singles | loop over the input, look each up |
| Sort | Top k, sort by frequency | `Array.from(counts)` then `sort` |
| Count the counts | Equal usage, unique counts | build a table from `counts.values()` |

## Syntax and important rules

```js
const counts = new Map();
for (const item of items) {
  counts.set(item, (counts.get(item) ?? 0) + 1);   // Map version
}
// object version: if (Object.hasOwn(table, key)) table[key] += 1; else table[key] = 1;
```

1. **Decide the key first**, and normalise it (`toLowerCase`, no spaces) before counting.
2. **A missing key has no count.** Start new keys at 1, or read with `?? 0`. Never `table[key] += 1` on a new key.
3. **Use a Map for numbers and for words that come from outside.** Object keys become text and `'constructor'` is inherited.
4. **A zero count is still a key.** After subtracting, `has` is `true` and `size` still counts it.
5. **Compare tables by content**, not with `===`.
6. **Say your tie rule** (first seen, smaller key, alphabetical) and test it.
7. **Sort entries with a comparator** on `entry[1]`. A bare `sort()` compares text.
8. **Do not change the input.** Build a new table.
9. **Lowercase letters only**, unless a problem says otherwise. Tests compare Maps and objects with `assert.deepEqual`, which ignores key order.

## Worked examples

### Worked Example 1: Total Quantity per Product

**Restate the task.** A shop records each sale as a product name and a quantity. Return a Map from each product to the total quantity sold.

**Inputs and outputs.** Input: `sales`, an array of objects `{ product, quantity }`. Output: a `Map` of product to total.

**Example by hand.** `pen 3`, `ink 1`, `pen 2` gives `pen => 5`, `ink => 1`.

**Thinking.** This is the frequency recipe with one change: instead of adding 1 for each item, add the item's quantity. The key is the product name.

**Pseudocode.**

```text
totals = empty Map
for each sale:
    totals[sale.product] = (totals[sale.product] or 0) + sale.quantity
return totals
```

**Code, with a test and its verified output.**

```js
function totalQuantityPerProduct(sales) {
  const totals = new Map();
  for (const sale of sales) {
    totals.set(sale.product, (totals.get(sale.product) ?? 0) + sale.quantity);
  }
  return totals;
}

const sales = [
  { product: 'pen', quantity: 3 },
  { product: 'ink', quantity: 1 },
  { product: 'pen', quantity: 2 },
];
console.log(totalQuantityPerProduct(sales));
console.log(totalQuantityPerProduct([]));
```

```output
Map(2) { 'pen' => 5, 'ink' => 1 }
Map(0) {}
```

**Why it works, by trace.** `pen` is new, so it gets `0 + 3 = 3`. `ink` gets 1. The second `pen` finds 3 and stores `3 + 2 = 5`. Time O(n) for n sales, extra space O(k) for k products.

### Worked Example 2: Each Letter At Most Twice

**Restate the task.** Return `true` when no letter appears more than twice in `text`.

**Inputs and outputs.** Input: `text`, a string of lowercase letters. Output: a boolean.

**Example by hand.** `'hello'` has `l` twice, which is allowed: `true`. `'banana'` has `a` three times: `false`.

**Thinking.** We do not need the finished table. Each time we raise a count we can check it at once, and stop the moment one reaches 3. This is an early exit while building.

**Pseudocode.**

```text
counts = empty Map
for each letter:
    newCount = (counts[letter] or 0) + 1
    if newCount is greater than 2: return false
    counts[letter] = newCount
return true
```

**Code, with a test and its verified output.**

```js
function usesEachLetterAtMostTwice(text) {
  const counts = new Map();
  for (const letter of text) {
    const newCount = (counts.get(letter) ?? 0) + 1;
    if (newCount > 2) {
      return false;
    }
    counts.set(letter, newCount);
  }
  return true;
}

console.log(usesEachLetterAtMostTwice('hello'));
console.log(usesEachLetterAtMostTwice('banana'));
console.log(usesEachLetterAtMostTwice(''));
```

```output
true
false
true
```

**Why it works, by trace.** In `'banana'`: `b` goes to 1, `a` to 1, `n` to 1, `a` to 2, `n` to 2, and the third `a` would make 3, so the function returns `false` there. The empty text never enters the loop. Time O(n), extra space O(k).

## How to use this file

1. **Pick the next problem in order.** Each adds a small idea to the ones before it.
2. **Read the statement twice.** Say what goes in and what must come out, and check the `Example` block.
3. **Try before you peek.** Open the hints one at a time: Hint 1 nudges, Hint 2 narrows, Hint 3 gives the idea (never the finished code).
4. **Write the table by hand** for a tiny input before you code. A dry run on paper catches most mistakes.
5. **Write your code in a separate file** (for example `problem-07.js`), call it on the examples, and tick the practice boxes.
6. **Only then read the solution.** Compare approaches and run the solution file to see its assertions pass.

Difficulty bands: problems 1 to 10 are direct uses of one idea, 11 to 20 are variations (all **Beginner**), 21 to 30 are **Basic**, 31 to 40 are **Intermediate**, and 41 to 50 are **Medium**. Problems that return a table say whether it is an object or a `Map`. Where a problem says "ties", the tie rule is part of the specification.

## Problem map

| # | Title | Difficulty | Skill practised |
|---|---|---|---|
| 1 | Letter Tally | Beginner | Building an object table from a string |
| 2 | Word Counts in a Map | Beginner | Building a Map table, empty-input edge case |
| 3 | Answer Many Questions | Beginner | Build once, ask many times with a default of 0 |
| 4 | Count by Word Length | Beginner | Counting by a computed key |
| 5 | Most Frequent Letter | Beginner | Scanning a table for the highest count |
| 6 | Mode of Numbers | Beginner | Number keys, tie broken by the smaller key |
| 7 | Letters That Repeat | Beginner | Filtering a table by count, first-seen order |
| 8 | Any Letter Exactly N Times | Beginner | Scanning counts for an exact value |
| 9 | Count Letters Ignoring Case | Beginner | Normalising keys before counting |
| 10 | Print the Table in Order | Beginner | Turning a table into sorted text |
| 11 | Ransom Note | Beginner | Subtracting one table from another |
| 12 | Permutation of One to N | Beginner | Checking counts against an expected range |
| 13 | Letters Two Words Share | Beginner | Summing the smaller of two counts |
| 14 | First Unique Number | Beginner | Second pass over the input |
| 15 | Fix the Vote Tally | Beginner | Debugging a missing starting count |
| 16 | Equal Usage | Beginner | Checking that all counts match |
| 17 | Pairs of Socks | Beginner | Pairs from a count with division |
| 18 | Do Two Tables Match | Beginner | Comparing two Maps by content |
| 19 | Merge Two Tallies | Beginner | Adding two tables without changing them |
| 20 | Rebuild the Text | Beginner | Expanding a table back into a string |
| 21 | Majority Element | Basic | Comparing a count with half the length |
| 22 | Paid Orders per Customer | Basic | Counting only items that pass a test, key from a field |
| 23 | Count Good Pairs | Basic | Pairs from counts versus nested loops |
| 24 | Loose Anagram | Basic | Normalising and one table for both words |
| 25 | Palindrome by Rearranging | Basic | Counting letters with odd counts |
| 26 | The Added Letter | Basic | Spotting what one table has more of |
| 27 | Unique Occurrences | Basic | A Set of counts |
| 28 | Longest Palindrome from Letters | Basic | Pairs plus one spare letter |
| 29 | Least Frequent Letters | Basic | Collecting every tied key |
| 30 | Rank the Letters | Basic | Sorting entries by count then letter |
| 31 | Top K Frequent Numbers | Intermediate | Top k with number keys and a tie rule |
| 32 | Sort Characters by Frequency | Intermediate | Rebuilding a string from sorted entries |
| 33 | Most Common Frequency | Intermediate | Frequency of frequencies |
| 34 | Changes to Make an Anagram | Intermediate | Summing the surplus of one table |
| 35 | How Many Copies Can You Spell | Intermediate | Smallest ratio of stock to need |
| 36 | Intersection with Repeats | Intermediate | Consuming a table while scanning an array |
| 37 | Elements Above a Third | Intermediate | A general threshold and sorted output |
| 38 | Players With Few Losses | Intermediate | Tables where some keys have count zero |
| 39 | Words Used Once in Both Lists | Intermediate | Two tables, one condition on both |
| 40 | Can Equal Letters Be Separated | Intermediate | A count limit that makes rearranging possible |
| 41 | Remove One to Equalize | Medium | Trying each removal and checking all counts |
| 42 | Deletions for Unique Counts | Medium | Greedy lowering of counts with a Set |
| 43 | Letters Common to All Words | Medium | Keeping the smallest count across many tables |
| 44 | Bulls and Cows | Medium | Positional matches plus table overlap |
| 45 | Task Scheduler Cooldown | Medium | Max count decides the schedule length |
| 46 | Minimum Rounds of Tasks | Medium | Arithmetic on each count |
| 47 | Digits from Scrambled Words | Medium | Using letters that identify a word uniquely |
| 48 | First Unique in a Stream | Medium | Updating a table while a pointer advances |
| 49 | Frequency Tracker | Medium | Keeping a table and a table of counts in step |
| 50 | Rearrange Without Neighbours | Medium | Placing the most frequent letters first |

## Problems

### Problem 01: Letter Tally

- **Difficulty:** Beginner
- **Concepts:** frequency table, plain object, `Object.hasOwn`
- **Problem description:** Write `buildLetterCounts(text)` that returns an object whose keys are the different letters of `text` and whose values are the number of times each letter appears. This is the basic recipe: one pass, add 1 for every letter, and start a new letter at 1.
- **Input:** `text`, a string of lowercase letters (it may be empty).
- **Output:** An object such as `{ h: 1, e: 1, l: 2, o: 1 }`. An empty text gives `{}`.
- **Constraints:** `0 <= text.length <= 1000`. Only the letters `a` to `z`. The order of the keys does not matter.
- **Example:**

  ```text
  Input:  buildLetterCounts('hello')
  Output: { h: 1, e: 1, l: 2, o: 1 }
  Input:  buildLetterCounts('')
  Output: {}
  ```

- **Explanation:** `h`, `e` and `o` each appear once. `l` appears twice, so the second `l` finds the count 1 and raises it to 2. An empty text has no letters, so nothing is added.
- **Hints:**
  - **Hint 1:** Think of a tally sheet. What do you do when a letter already has a row? What do you do when it does not?
  - **Hint 2:** `Object.hasOwn(counts, letter)` tells you whether the row exists. Writing `counts[letter] += 1` on a missing row gives `NaN`.
  - **Hint 3:** Start with an empty object. For each letter: if the object has the letter, add 1 to its value; otherwise store 1. Return the object.
- **Starter code:**

  ```js
  function buildLetterCounts(text) {
    // TODO: build and return the frequency table as an object
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 02: Word Counts in a Map

- **Difficulty:** Beginner
- **Concepts:** `Map`, `get` with `?? 0`, `split`
- **Problem description:** Write `buildWordCounts(sentence)` that returns a `Map` from each word to how many times it appears. Words are separated by single spaces. A `Map` is the safer table for words that come from people, because words such as `constructor` cannot confuse it.
- **Input:** `sentence`, a string of lowercase words separated by exactly one space (it may be empty).
- **Output:** A `Map` of word to count. An empty sentence gives an empty Map.
- **Constraints:** `0 <= sentence.length <= 1000`. No leading, trailing or double spaces.
- **Example:**

  ```text
  Input:  buildWordCounts('to be or not to be')
  Output: Map { 'to' => 2, 'be' => 2, 'or' => 1, 'not' => 1 }
  Input:  buildWordCounts('')
  Output: Map {}
  ```

- **Explanation:** After splitting at the spaces, `to` and `be` each appear twice. Watch the empty sentence: `''.split(' ')` gives `['']`, an array with one empty word, which must not be counted.
- **Hints:**
  - **Hint 1:** What does `'a b'.split(' ')` return? What does `''.split(' ')` return?
  - **Hint 2:** `counts.get(word)` is `undefined` for a new word. `?? 0` supplies a starting value.
  - **Hint 3:** Create an empty Map. If the sentence is empty, return it at once. Otherwise split the sentence, and for each word store `(current count or 0) + 1`.
- **Starter code:**

  ```js
  function buildWordCounts(sentence) {
    // TODO: split into words and count them in a Map
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 03: Answer Many Questions

- **Difficulty:** Beginner
- **Concepts:** build once, ask many, default value
- **Problem description:** Write `answerCountQueries(numbers, queries)`. For every value in `queries`, report how many times it appears in `numbers`. Build the table **once**, then answer each query with a single lookup. A value that never appears has the answer 0.
- **Input:** `numbers`, an array of whole numbers. `queries`, an array of whole numbers.
- **Output:** An array with one count per query, in the same order as `queries`.
- **Constraints:** `0 <= numbers.length <= 1000` and `0 <= queries.length <= 1000`. Do not rescan `numbers` for each query.
- **Example:**

  ```text
  Input:  answerCountQueries([3, 1, 3, 2, 3], [3, 2, 9])
  Output: [3, 1, 0]
  Input:  answerCountQueries([], [5])
  Output: [0]
  ```

- **Explanation:** The table is `3 => 3, 1 => 1, 2 => 1`. Query 3 finds 3, query 2 finds 1, and query 9 is not in the table, so its answer is 0.
- **Hints:**
  - **Hint 1:** If you scan `numbers` for every query, how many steps is that for 1,000 queries on 1,000 numbers?
  - **Hint 2:** Build a Map of counts first. A missing key becomes 0 with `?? 0`.
  - **Hint 3:** Pass 1: count every number into a Map. Pass 2: for each query push `counts.get(query) ?? 0` onto an answers array. Return the answers.
- **Starter code:**

  ```js
  function answerCountQueries(numbers, queries) {
    // TODO: build one table, then answer every query from it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 04: Count by Word Length

- **Difficulty:** Beginner
- **Concepts:** computed key, number keys in a `Map`
- **Problem description:** Write `countWordLengths(words)` that returns a Map from a length to how many words have that length. The key is not the word itself but a value you work out from it. A report on a dictionary might use this to show how many 3-letter, 4-letter and 5-letter words it holds.
- **Input:** `words`, an array of strings (it may be empty).
- **Output:** A `Map` whose keys are word lengths (numbers) and whose values are counts.
- **Constraints:** `0 <= words.length <= 1000`. Words may have any length from 0 up.
- **Example:**

  ```text
  Input:  countWordLengths(['to', 'be', 'cat', 'dog', 'a'])
  Output: Map { 2 => 2, 3 => 2, 1 => 1 }
  Input:  countWordLengths([])
  Output: Map {}
  ```

- **Explanation:** `to` and `be` have length 2, `cat` and `dog` have length 3, and `a` has length 1. Each length is counted once per word that has it.
- **Hints:**
  - **Hint 1:** What is the thing you are counting: the word, or something about the word?
  - **Hint 2:** `word.length` is a number, and a Map keeps it as a number.
  - **Hint 3:** For each word compute its length, then add 1 to that key in the Map, starting from 0 when the length is new.
- **Starter code:**

  ```js
  function countWordLengths(words) {
    // TODO: count how many words have each length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 05: Most Frequent Letter

- **Difficulty:** Beginner
- **Concepts:** scanning a table, best-so-far, tie rule
- **Problem description:** Write `mostFrequentLetter(text)` that returns the letter that appears most often. If two or more letters share the highest count, return the one that appears **first in the text**. If the text is empty, return `null`.
- **Input:** `text`, a string of lowercase letters.
- **Output:** A one-letter string, or `null` for an empty text.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  mostFrequentLetter('abracadabra')
  Output: 'a'
  Input:  mostFrequentLetter('abba')
  Output: 'a'
  Input:  mostFrequentLetter('')
  Output: null
  ```

- **Explanation:** In `'abracadabra'` the letter `a` appears 5 times. In `'abba'`, `a` and `b` both appear twice, and `a` comes first in the text, so `a` wins the tie.
- **Hints:**
  - **Hint 1:** First build the table. Then walk the table, not the text.
  - **Hint 2:** A Map visits its keys in the order they were first added, which is the order of first appearance in the text.
  - **Hint 3:** Keep `bestLetter = null` and `bestCount = 0`. For each `[letter, count]` in the table, replace the best only when `count` is strictly greater than `bestCount`.
- **Starter code:**

  ```js
  function mostFrequentLetter(text) {
    // TODO: build the table, then scan it for the highest count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 06: Mode of Numbers

- **Difficulty:** Beginner
- **Concepts:** number keys in a `Map`, best-so-far, tie broken by the key
- **Problem description:** Write `modeOfNumbers(numbers)` that returns the number that appears most often. If several numbers share the highest count, return the **smallest** of them. If the array is empty, return `null`. Use a Map, so that the answer comes back as a real number and not as text.
- **Input:** `numbers`, an array of whole numbers (they may be negative).
- **Output:** A number, or `null` for an empty array.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  modeOfNumbers([4, 1, 4, 1, 7])
  Output: 1
  Input:  modeOfNumbers([10, 9, 9])
  Output: 9
  Input:  modeOfNumbers([])
  Output: null
  ```

- **Explanation:** In the first example `4` and `1` both appear twice. The smaller one, `1`, wins. In the second, `9` appears twice and `10` once.
- **Hints:**
  - **Hint 1:** The tie rule now depends on the key itself, not on which key was seen first.
  - **Hint 2:** When scanning the table, a number replaces the best if its count is bigger, **or** if the counts are equal and the number is smaller.
  - **Hint 3:** Count with a Map. Keep `bestNumber = null` and `bestCount = 0`. For each `[number, count]`: if `count > bestCount`, or `count === bestCount` and `number < bestNumber`, store both. Return `bestNumber`.
- **Starter code:**

  ```js
  function modeOfNumbers(numbers) {
    // TODO: count the numbers, then scan for the highest count (smaller number wins a tie)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 07: Letters That Repeat

- **Difficulty:** Beginner
- **Concepts:** filtering a table by count, first-seen order
- **Problem description:** Write `listRepeatedLetters(text)` that returns an array of the letters that appear **more than once** in `text`. Each such letter appears once in the answer, and the answer lists them in the order of their first appearance in the text. Spell checkers and password tools use this kind of report.
- **Input:** `text`, a string of lowercase letters.
- **Output:** An array of one-letter strings (empty when nothing repeats).
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  listRepeatedLetters('programming')
  Output: ['r', 'g', 'm']
  Input:  listRepeatedLetters('abc')
  Output: []
  ```

- **Explanation:** In `'programming'`, `r`, `g` and `m` each appear twice. First appearances are `r` (position 1), `g` (position 3) and `m` (position 6), so that is the order.
- **Hints:**
  - **Hint 1:** Which question do you ask of each table entry?
  - **Hint 2:** A Map remembers the order in which keys were first added.
  - **Hint 3:** Build a Map of counts. Create an empty `repeated` array. For each `[letter, count]` in the Map, push the letter when `count` is greater than 1. Return `repeated`.
- **Starter code:**

  ```js
  function listRepeatedLetters(text) {
    // TODO: build the table, then collect letters whose count is above 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 08: Any Letter Exactly N Times

- **Difficulty:** Beginner
- **Concepts:** scanning counts, early return
- **Problem description:** Write `hasLetterExactly(text, times)` that returns `true` when at least one letter appears **exactly** `times` times in `text`, and `false` otherwise. "Exactly" matters: a letter that appears more often does not count.
- **Input:** `text`, a string of lowercase letters. `times`, a whole number at least 1.
- **Output:** A boolean.
- **Constraints:** `0 <= text.length <= 1000` and `1 <= times <= 1000`.
- **Example:**

  ```text
  Input:  hasLetterExactly('hello', 2)
  Output: true
  Input:  hasLetterExactly('hello', 3)
  Output: false
  Input:  hasLetterExactly('', 1)
  Output: false
  ```

- **Explanation:** In `'hello'` the letter `l` appears exactly twice. No letter appears three times. An empty text has no letters at all.
- **Hints:**
  - **Hint 1:** You do not need the letters themselves for this question, only their counts.
  - **Hint 2:** `counts.values()` gives the counts one at a time, and `for...of` can loop over it.
  - **Hint 3:** Build the table. Loop over its counts, and return `true` as soon as one equals `times`. If the loop ends, return `false`.
- **Starter code:**

  ```js
  function hasLetterExactly(text, times) {
    // TODO: build the table and look for a count equal to times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 09: Count Letters Ignoring Case

- **Difficulty:** Beginner
- **Concepts:** normalising keys, skipping characters
- **Problem description:** Write `countIgnoringCase(text)` that returns an object with the count of each letter, treating `'H'` and `'h'` as the same letter and ignoring spaces. The keys of the object are lowercase letters. Normalise each character **before** counting it, because counts for two spellings cannot be merged afterwards.
- **Input:** `text`, a string of letters (any case) and spaces.
- **Output:** An object from lowercase letter to count.
- **Constraints:** `0 <= text.length <= 1000`. No digits or punctuation.
- **Example:**

  ```text
  Input:  countIgnoringCase('Hello World')
  Output: { h: 1, e: 1, l: 3, o: 2, w: 1, r: 1, d: 1 }
  Input:  countIgnoringCase('   ')
  Output: {}
  ```

- **Explanation:** `Hello World` has three `l` (two in `Hello`, one in `World`) and two `o`. The capital letters `H` and `W` are counted as `h` and `w`. The space is skipped.
- **Hints:**
  - **Hint 1:** Decide what the key is before you touch the table. Is it the character as typed?
  - **Hint 2:** `character.toLowerCase()` gives the key. `continue` skips to the next character.
  - **Hint 3:** For each character: if it is a space, skip it. Otherwise turn it to lower case and add 1 to that key (start at 1 when new).
- **Starter code:**

  ```js
  function countIgnoringCase(text) {
    // TODO: skip spaces, lower-case each letter, then count it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 10: Print the Table in Order

- **Difficulty:** Beginner
- **Concepts:** reading an object table, sorting keys, building text
- **Problem description:** Write `formatCounts(text)` that returns the letter counts as one line of text, such as `'a=3, b=1, n=2'`. Letters are listed in alphabetical order, each as `letter=count`, separated by a comma and a space. This is how a table is turned into a report.
- **Input:** `text`, a string of lowercase letters.
- **Output:** A string. An empty text gives an empty string `''`.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  formatCounts('banana')
  Output: 'a=3, b=1, n=2'
  Input:  formatCounts('')
  Output: ''
  ```

- **Explanation:** `banana` has `b` once, `a` three times and `n` twice. Sorted alphabetically that is a, b, n.
- **Hints:**
  - **Hint 1:** An object table does not promise an order you want, so sort the keys yourself.
  - **Hint 2:** `Object.keys(table).sort()` gives the letters in alphabetical order. `array.join(', ')` glues text pieces together.
  - **Hint 3:** Build the object table. Make a list of the sorted keys. For each key push the text `key=count` onto a list of parts. Return the parts joined with `', '`.
- **Starter code:**

  ```js
  function formatCounts(text) {
    // TODO: build the table, sort its keys, and join "letter=count" pieces
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 11: Ransom Note

- **Difficulty:** Beginner
- **Concepts:** comparing two tables, subtracting from a stock
- **Problem description:** Write `canBuildRansomNote(note, magazine)`. You cut letters out of a magazine to build a note. Each magazine letter can be cut out **once**. Return `true` if every letter of the note can be supplied by the magazine, and `false` otherwise. The magazine may contain extra letters.
- **Input:** `note` and `magazine`, strings of lowercase letters (either may be empty).
- **Output:** A boolean.
- **Constraints:** `0 <= note.length, magazine.length <= 1000`.
- **Example:**

  ```text
  Input:  canBuildRansomNote('aab', 'baa')
  Output: true
  Input:  canBuildRansomNote('aa', 'ab')
  Output: false
  Input:  canBuildRansomNote('', 'abc')
  Output: true
  ```

- **Explanation:** `'baa'` holds two `a` and one `b`, which covers `'aab'`. `'ab'` holds only one `a`, so the second `a` of `'aa'` cannot be cut out. An empty note needs nothing.
- **Hints:**
  - **Hint 1:** Which text is the stock, and which text asks for letters from the stock?
  - **Hint 2:** Build a table of the magazine. Each letter of the note takes one letter out of it.
  - **Hint 3:** Count the magazine into a Map. For each letter of the note: read `remaining` (0 when missing); if it is 0, return `false`; otherwise store `remaining - 1`. If the loop finishes, return `true`.
- **Starter code:**

  ```js
  function canBuildRansomNote(note, magazine) {
    // TODO: count the magazine, then take each note letter out of the stock
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 12: Permutation of One to N

- **Difficulty:** Beginner
- **Concepts:** permutation check, counts against an expected range
- **Problem description:** Write `isPermutationOfOneToN(numbers)`. An array of length `n` is a **permutation of one to n** when every whole number from `1` to `n` appears in it exactly once, in any order. Return `true` or `false`. Use a table of counts: a permutation is valid exactly when every number in the range has a count of 1.
- **Input:** `numbers`, an array of whole numbers (any values, possibly out of range).
- **Output:** A boolean. An empty array counts as a permutation of the empty range, so it returns `true`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  isPermutationOfOneToN([3, 1, 2])
  Output: true
  Input:  isPermutationOfOneToN([1, 2, 2])
  Output: false
  Input:  isPermutationOfOneToN([1, 3])
  Output: false
  ```

- **Explanation:** `[3, 1, 2]` holds 1, 2 and 3 once each. `[1, 2, 2]` has `2` twice and no `3`. `[1, 3]` has length 2, so it should hold 1 and 2, but it holds 3 and no 2.
- **Hints:**
  - **Hint 1:** If the array has length n and every number from 1 to n appears once, can anything else be in it?
  - **Hint 2:** Count the numbers in a Map. Then ask the table about each number from 1 to n.
  - **Hint 3:** Build the Map. For `value` from 1 to `numbers.length`: if `counts.get(value)` is not exactly 1 (a missing key is `undefined`), return `false`. After the loop return `true`.
- **Starter code:**

  ```js
  function isPermutationOfOneToN(numbers) {
    // TODO: count the numbers, then check every value from 1 to numbers.length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 13: Letters Two Words Share

- **Difficulty:** Beginner
- **Concepts:** comparing two tables, matching without reuse
- **Problem description:** Write `countMatchableLetters(first, second)`. Pair up letters of `first` with equal letters of `second`, using each letter at most once on each side. Return how many pairs you can make. This is how many letters the two words have "in common", counting repeats fairly: `'aaa'` and `'aa'` share two `a`, not three.
- **Input:** `first` and `second`, strings of lowercase letters (either may be empty).
- **Output:** A whole number from 0 up.
- **Constraints:** `0 <= first.length, second.length <= 1000`.
- **Example:**

  ```text
  Input:  countMatchableLetters('aabbc', 'abbbd')
  Output: 3
  Input:  countMatchableLetters('abc', 'xyz')
  Output: 0
  Input:  countMatchableLetters('aaa', 'aa')
  Output: 2
  ```

- **Explanation:** For `'aabbc'` and `'abbbd'`: one `a` can be paired (the second word has one), two `b` can be paired (the first word has two), and `c` and `d` have no partner. That is `1 + 2 = 3`.
- **Hints:**
  - **Hint 1:** For each letter, how many pairs can you make: the count in the first word, the count in the second word, or something in between?
  - **Hint 2:** Build a table of one word. Walk the other word and take stock away as you match.
  - **Hint 3:** Count `first` into a Map. For each letter of `second`: if the Map still has some of that letter (count above 0), add 1 to `pairs` and store one less. Return `pairs`.
- **Starter code:**

  ```js
  function countMatchableLetters(first, second) {
    // TODO: count how many letters of the two words can be paired up
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 14: First Unique Number

- **Difficulty:** Beginner
- **Concepts:** second pass over the input, `null` for "none"
- **Problem description:** Write `firstUniqueNumber(numbers)` that returns the first number in the array (reading from the left) that appears **exactly once** in the whole array. If every number repeats, or the array is empty, return `null`. The table knows the counts but not the order, so the answer needs a second walk over the original array.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A number, or `null`.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  firstUniqueNumber([4, 5, 4, 6, 5])
  Output: 6
  Input:  firstUniqueNumber([1, 1])
  Output: null
  Input:  firstUniqueNumber([7])
  Output: 7
  ```

- **Explanation:** In `[4, 5, 4, 6, 5]` the numbers 4 and 5 appear twice, and 6 appears once, so 6 is the first unique number. In `[1, 1]` nothing appears once.
- **Hints:**
  - **Hint 1:** Does the table of counts remember which number came first?
  - **Hint 2:** Count everything first. Then walk the **array** from the left and ask the table about each element.
  - **Hint 3:** Build a Map of counts. For each `number` in the array, in order: if `counts.get(number) === 1`, return it. After the loop return `null`.
- **Starter code:**

  ```js
  function firstUniqueNumber(numbers) {
    // TODO: count the numbers, then find the first one whose count is 1
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 15: Fix the Vote Tally

- **Difficulty:** Beginner
- **Concepts:** debugging, missing starting count, `NaN`
- **Problem description:** The function `tallyVotes(votes)` should return an object that maps each candidate name to the number of votes. A colleague wrote it, and it returns `{ ann: NaN, bob: NaN }` instead of real counts. Find the cause and fix the function. Do not change the way it is called or what it returns.
- **Input:** `votes`, an array of lowercase candidate names (it may be empty).
- **Output:** An object from name to vote count.
- **Constraints:** `0 <= votes.length <= 1000`. Names are ordinary lowercase words.
- **Example:**

  ```text
  Input:  tallyVotes(['ann', 'bob', 'ann'])
  Output: { ann: 2, bob: 1 }
  Input:  tallyVotes([])
  Output: {}
  ```

- **Explanation:** The buggy version reads `tally['ann']` on the first vote, finds nothing, and adds 1 to `undefined`. That gives `NaN`, and `NaN` plus 1 stays `NaN` for the rest of the run.
- **Hints:**
  - **Hint 1:** What is the value of `tally['ann']` the very first time the loop reaches `ann`?
  - **Hint 2:** What is `undefined + 1`?
  - **Hint 3:** A new name needs its count to start at 1. Check with `Object.hasOwn(tally, vote)` whether the name has a row: add 1 when it does, store 1 when it does not.
- **Starter code:**

  ```js
  function tallyVotes(votes) {
    const tally = {};
    for (const vote of votes) {
      // TODO: this line is the bug. It fails for a name that has no count yet.
      tally[vote] += 1;
    }
    return tally;
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 16: Equal Usage

- **Difficulty:** Beginner
- **Concepts:** checking that all counts match, first count as the reference
- **Problem description:** Write `hasEqualUsage(text)` that returns `true` when every letter that appears in `text` appears the **same number of times**, and `false` otherwise. A text with no letters counts as equal. Think of checking that a deck was dealt evenly: every suit has the same number of cards.
- **Input:** `text`, a string of lowercase letters.
- **Output:** A boolean.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  hasEqualUsage('aabb')
  Output: true
  Input:  hasEqualUsage('aab')
  Output: false
  Input:  hasEqualUsage('')
  Output: true
  ```

- **Explanation:** In `'aabb'` both letters appear twice. In `'aab'`, `a` appears twice and `b` once. The empty text has no letters, so there is nothing unequal.
- **Hints:**
  - **Hint 1:** Pick one count to compare all the others with.
  - **Hint 2:** The first count you meet can be the reference. Any later count that differs ends the search.
  - **Hint 3:** Build the table. Keep `expected = null`. For each count: if `expected` is `null`, store the count in it; otherwise return `false` when the count differs from `expected`. Return `true` at the end.
- **Starter code:**

  ```js
  function hasEqualUsage(text) {
    // TODO: build the table and check that every count equals the first one
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 17: Pairs of Socks

- **Difficulty:** Beginner
- **Concepts:** pairs from a count, integer division
- **Problem description:** Write `countSockPairs(socks)`. Each sock is described by its colour. Two socks of the same colour form a pair, and every sock can be in at most one pair. Return how many pairs you can make. A colour with 5 socks gives 2 pairs and one sock left over.
- **Input:** `socks`, an array of colour names (strings).
- **Output:** A whole number from 0 up.
- **Constraints:** `0 <= socks.length <= 1000`.
- **Example:**

  ```text
  Input:  countSockPairs(['red', 'blue', 'red', 'red', 'blue', 'green'])
  Output: 2
  Input:  countSockPairs([])
  Output: 0
  ```

- **Explanation:** Red has 3 socks (one pair), blue has 2 (one pair) and green has 1 (no pair). In total that is 2 pairs.
- **Hints:**
  - **Hint 1:** How many pairs can you make from 3 socks? From 4? From 5?
  - **Hint 2:** The number of pairs for a count `c` is `Math.floor(c / 2)`.
  - **Hint 3:** Count the colours into a Map. Start `pairs` at 0. For each count in the table add `Math.floor(count / 2)`. Return `pairs`.
- **Starter code:**

  ```js
  function countSockPairs(socks) {
    // TODO: count each colour, then add up the pairs each colour can make
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 18: Do Two Tables Match

- **Difficulty:** Beginner
- **Concepts:** comparing two Maps by content, why `===` fails
- **Problem description:** Write `haveSameTable(first, second)` that takes two frequency Maps and returns `true` when they hold exactly the same keys with exactly the same counts. The order of the entries does not matter. You cannot use `===` on the Maps, because it asks whether they are the very same object.
- **Input:** `first` and `second`, Maps from keys to whole-number counts.
- **Output:** A boolean.
- **Constraints:** Each Map has at most 1000 entries. Counts are at least 1.
- **Example:**

  ```text
  Input:  first = Map { 'a' => 1, 'b' => 2 }, second = Map { 'b' => 2, 'a' => 1 }
  Output: true
  Input:  first = Map { 'a' => 1 }, second = Map { 'a' => 1, 'b' => 1 }
  Output: false
  ```

- **Explanation:** The first pair holds the same entries in a different order, so they match. In the second pair every entry of `first` is in `second`, but `second` has an extra key `b`.
- **Hints:**
  - **Hint 1:** If every entry of `first` is found in `second`, is that enough?
  - **Hint 2:** Compare `size` first. Then, for each `[key, count]` of `first`, ask `second.get(key)`.
  - **Hint 3:** If `first.size !== second.size`, return `false`. Loop over the entries of `first`: if `second.get(key) !== count`, return `false`. After the loop return `true`.
- **Starter code:**

  ```js
  function haveSameTable(first, second) {
    // TODO: compare sizes, then compare every entry
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 19: Merge Two Tallies

- **Difficulty:** Beginner
- **Concepts:** adding two tables, not changing the inputs
- **Problem description:** Two shifts of a shop each counted the items they sold, as objects such as `{ pen: 3, ink: 1 }`. Write `mergeCountTables(first, second)` that returns a **new** object with the combined counts. An item sold in both shifts has its two counts added. Do not change either input object.
- **Input:** `first` and `second`, objects from item name to a whole-number count.
- **Output:** A new object with the total for every item that appears in either input.
- **Constraints:** Each object has at most 1000 keys. Item names are lowercase words.
- **Example:**

  ```text
  Input:  mergeCountTables({ a: 1, b: 2 }, { b: 1, c: 3 })
  Output: { a: 1, b: 3, c: 3 }
  Input:  mergeCountTables({}, {})
  Output: {}
  ```

- **Explanation:** `a` appears only in the first table, `c` only in the second, and `b` in both: `2 + 1 = 3`.
- **Hints:**
  - **Hint 1:** Start from an empty result, not from one of the inputs.
  - **Hint 2:** `Object.entries(table)` gives `[key, count]` pairs you can loop over. Handle one table, then the other.
  - **Hint 3:** Create `merged = {}`. Copy every entry of `first` into it. Then for each entry of `second`: if `merged` already has the key, add the count; otherwise store the count. Return `merged`.
- **Starter code:**

  ```js
  function mergeCountTables(first, second) {
    // TODO: build a new object holding the combined counts
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 20: Rebuild the Text

- **Difficulty:** Beginner
- **Concepts:** expanding a table, sorted keys, nested loops
- **Problem description:** A frequency table loses the order of the original text, but it can still rebuild a text with the same letters. Write `rebuildFromCounts(table)` that returns a string in which each letter of the table appears as many times as its count, with the letters in alphabetical order. A count of 0 adds nothing.
- **Input:** `table`, an object from lowercase letter to a whole-number count (0 or more).
- **Output:** A string.
- **Constraints:** At most 26 keys, each count at most 100.
- **Example:**

  ```text
  Input:  rebuildFromCounts({ b: 2, a: 1 })
  Output: 'abb'
  Input:  rebuildFromCounts({})
  Output: ''
  ```

- **Explanation:** Alphabetically `a` comes first, with one copy, then `b` with two copies.
- **Hints:**
  - **Hint 1:** What do you need to do for one letter with a count of 3?
  - **Hint 2:** Sort the keys with `Object.keys(table).sort()`, then repeat each letter in an inner loop.
  - **Hint 3:** Start with `text = ''`. For each sorted letter, run an inner loop that many times, adding the letter to the end of `text` on each turn. Return `text`.
- **Starter code:**

  ```js
  function rebuildFromCounts(table) {
    // TODO: for each letter in alphabetical order, add it count times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 21: Majority Element

- **Difficulty:** Basic
- **Concepts:** majority, comparing a count with half the length
- **Problem description:** A **majority element** is a value that appears **more than half** of the time in an array, which means strictly more than `numbers.length / 2` times. Write `findMajorityElement(numbers)` that returns the majority element, or `null` if there is none. Exactly half is not a majority.
- **Input:** `numbers`, an array of whole numbers (it may be empty).
- **Output:** The majority number, or `null`.
- **Constraints:** `0 <= numbers.length <= 1000`. At most one value can be a majority.
- **Example:**

  ```text
  Input:  findMajorityElement([3, 3, 4, 3, 2, 3])
  Output: 3
  Input:  findMajorityElement([1, 1, 2, 2])
  Output: null
  Input:  findMajorityElement([])
  Output: null
  ```

- **Explanation:** In the first array `3` appears 4 times out of 6, and 4 is more than 3. In the second array each value appears 2 times out of 4, which is exactly half, so there is no majority.
- **Hints:**
  - **Hint 1:** "More than half of 6" means more than 3. How would you write that test without a division?
  - **Hint 2:** `count * 2 > numbers.length` avoids fractions.
  - **Hint 3:** Build a Map of counts. Loop over its entries: if `count * 2 > numbers.length`, return that number. After the loop, return `null`.
- **Starter code:**

  ```js
  function findMajorityElement(numbers) {
    // TODO: count the numbers, then look for a count above half the length
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 22: Paid Orders per Customer

- **Difficulty:** Basic
- **Concepts:** counting only items that pass a test, key taken from a field
- **Problem description:** An online shop stores each order as an object `{ customer, paid }`. Write `countPaidOrdersPerCustomer(orders)` that returns a `Map` from customer name to the number of **paid** orders. Unpaid orders are not counted, and a customer with no paid orders does not appear in the Map. Use a Map, because customer names come from outside.
- **Input:** `orders`, an array of objects such as `{ customer: 'ana', paid: true }`.
- **Output:** A `Map` from customer name to a count of at least 1.
- **Constraints:** `0 <= orders.length <= 1000`. `paid` is `true` or `false`.
- **Example:**

  ```text
  Input:  countPaidOrdersPerCustomer([
            { customer: 'ana', paid: true },
            { customer: 'bob', paid: false },
            { customer: 'ana', paid: true },
            { customer: 'cy', paid: true } ])
  Output: Map { 'ana' => 2, 'cy' => 1 }
  Input:  countPaidOrdersPerCustomer([{ customer: 'bob', paid: false }])
  Output: Map {}
  ```

- **Explanation:** `ana` has two paid orders and `cy` has one. `bob`'s only order is unpaid, so he has no entry.
- **Hints:**
  - **Hint 1:** What decides whether an order is counted? What is the key?
  - **Hint 2:** Test the condition first and only then touch the table.
  - **Hint 3:** Create an empty Map. For each order: if `order.paid` is false, skip it; otherwise add 1 to the count stored under `order.customer`. Return the Map.
- **Starter code:**

  ```js
  function countPaidOrdersPerCustomer(orders) {
    // TODO: count only the paid orders, keyed by customer name
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 23: Count Good Pairs

- **Difficulty:** Basic
- **Concepts:** pairs from counts, `c * (c - 1) / 2`
- **Problem description:** A **good pair** is a pair of positions `(i, j)` with `i < j` whose values are equal. Write `countGoodPairs(numbers)` that returns how many good pairs there are. Two nested loops can do it, but a table does it in one pass: a value that appears `c` times contributes `c * (c - 1) / 2` pairs (every one of the `c` items pairs with each of the other `c - 1`, and each pair was counted twice).
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A whole number from 0 up.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  countGoodPairs([1, 2, 3, 1, 1, 3])
  Output: 4
  Input:  countGoodPairs([1, 1, 1, 1])
  Output: 6
  Input:  countGoodPairs([1, 2, 3])
  Output: 0
  ```

- **Explanation:** In the first array the value `1` appears 3 times (3 pairs: positions 0-3, 0-4, 3-4) and `3` appears twice (1 pair). That is `3 + 1 = 4`. Four equal values give `4 * 3 / 2 = 6` pairs.
- **Hints:**
  - **Hint 1:** Take a value that appears 4 times. List its pairs of positions by hand.
  - **Hint 2:** For a count `c` the number of pairs is `c * (c - 1) / 2`. For `c = 1` that is 0.
  - **Hint 3:** Build a Map of counts. Start `pairs` at 0. For each count add `count * (count - 1) / 2`. Return `pairs`.
- **Starter code:**

  ```js
  function countGoodPairs(numbers) {
    // TODO: count the numbers, then add c * (c - 1) / 2 for every count c
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 24: Loose Anagram

- **Difficulty:** Basic
- **Concepts:** normalising, one table for two words
- **Problem description:** Write `isLooseAnagram(first, second)` that returns `true` when the two phrases use the same letters the same number of times, **ignoring case and spaces**. Try a different way of comparing from the lesson: use a **single** table. Add 1 for every letter of the first phrase, subtract 1 for every letter of the second, and check that every entry ends at 0.
- **Input:** `first` and `second`, strings of letters (any case) and spaces.
- **Output:** A boolean.
- **Constraints:** `0 <= first.length, second.length <= 1000`.
- **Example:**

  ```text
  Input:  isLooseAnagram('Dormitory', 'dirty room')
  Output: true
  Input:  isLooseAnagram('abc', 'abd')
  Output: false
  Input:  isLooseAnagram('  ', '')
  Output: true
  ```

- **Explanation:** Both `Dormitory` and `dirty room` hold the letters d, i, m, o, o, r, r, t, y. The last pair differs in `c` and `d`. Two phrases with no letters at all have nothing that differs, so they match.
- **Hints:**
  - **Hint 1:** Decide what counts as a letter and what the key is before counting.
  - **Hint 2:** A table that goes up for one phrase and down for the other is back at 0 everywhere exactly when the phrases match. No length check is needed.
  - **Hint 3:** Make a Map. For each non-space character of `first`, add 1 to its lower-case key. Do the same for `second` but subtract 1. Return `false` if any value is not 0; otherwise `true`.
- **Starter code:**

  ```js
  function isLooseAnagram(first, second) {
    // TODO: add 1 for the first phrase, subtract 1 for the second, then check for all zeros
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 25: Palindrome by Rearranging

- **Difficulty:** Basic
- **Concepts:** odd counts, character-count validation
- **Problem description:** A **palindrome** reads the same forwards and backwards, like `racecar`. Write `canMakePalindrome(text)` that returns `true` if the letters of `text` can be **rearranged** into a palindrome. You do not have to build it. In a palindrome every letter appears in a mirrored pair, except possibly one letter in the middle, so the question is about how many letters have an odd count.
- **Input:** `text`, a string of lowercase letters.
- **Output:** A boolean.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  canMakePalindrome('carerac')
  Output: true
  Input:  canMakePalindrome('abc')
  Output: false
  Input:  canMakePalindrome('')
  Output: true
  ```

- **Explanation:** `carerac` has `c` twice, `a` twice, `r` twice and `e` once. Only `e` is odd, and it can sit in the middle (`racecar`). In `abc` all three letters are odd.
- **Hints:**
  - **Hint 1:** Draw a palindrome of length 5 and a palindrome of length 6. What do their letter counts look like?
  - **Hint 2:** A letter with an odd count has one letter left over after pairing. Only the middle spot can take it.
  - **Hint 3:** Build the table. Count how many entries have an odd count (`count % 2 === 1`). Return `true` when that number is 0 or 1.
- **Starter code:**

  ```js
  function canMakePalindrome(text) {
    // TODO: count the letters, then count how many have an odd count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 26: The Added Letter

- **Difficulty:** Basic
- **Concepts:** spotting what one table has more of
- **Problem description:** The text `shuffled` was made by taking the letters of `original`, rearranging them, and adding **exactly one extra letter** somewhere. Write `findAddedLetter(original, shuffled)` that returns the extra letter. Be careful: the extra letter may be the same as a letter that is already in `original`.
- **Input:** `original`, a string of lowercase letters (may be empty). `shuffled`, a string one letter longer, as described.
- **Output:** The added letter, as a one-letter string.
- **Constraints:** `0 <= original.length <= 1000`. The input is always valid.
- **Example:**

  ```text
  Input:  findAddedLetter('abcd', 'abcde')
  Output: 'e'
  Input:  findAddedLetter('aab', 'abaa')
  Output: 'a'
  Input:  findAddedLetter('', 'x')
  Output: 'x'
  ```

- **Explanation:** In the second example `original` holds two `a` and one `b`, while `shuffled` holds three `a` and one `b`. The surplus letter is an `a`.
- **Hints:**
  - **Hint 1:** Which letter does `shuffled` have more of than `original`?
  - **Hint 2:** Treat `original` as a stock and take letters out of it while walking through `shuffled`.
  - **Hint 3:** Count `original` into a Map. For each letter of `shuffled`: if its remaining count is 0, that letter is the extra one, so return it; otherwise store one less.
- **Starter code:**

  ```js
  function findAddedLetter(original, shuffled) {
    // TODO: count original, then find the letter of shuffled that runs out of stock
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 27: Unique Occurrences

- **Difficulty:** Basic
- **Concepts:** a `Set` of counts, frequency of frequencies
- **Problem description:** Write `hasUniqueOccurrences(numbers)` that returns `true` when **no two different numbers appear the same number of times**. For `[1, 2, 2, 1, 1, 3]`, the number 1 appears 3 times, 2 appears twice and 3 appears once: all counts are different, so the answer is `true`. Use a `Set` to remember the counts you have already met.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A boolean.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  hasUniqueOccurrences([1, 2, 2, 1, 1, 3])
  Output: true
  Input:  hasUniqueOccurrences([1, 2])
  Output: false
  Input:  hasUniqueOccurrences([])
  Output: true
  ```

- **Explanation:** In `[1, 2]` both numbers appear once, so two different numbers share the count 1. An empty array has no numbers that could share a count.
- **Hints:**
  - **Hint 1:** What are you comparing: the numbers, or their counts?
  - **Hint 2:** A `Set` answers "have I seen this count before?" with `has`.
  - **Hint 3:** Build the table. Create an empty Set of counts. For each count: if the Set already has it, return `false`; otherwise add it. Return `true` at the end.
- **Starter code:**

  ```js
  function hasUniqueOccurrences(numbers) {
    // TODO: build the table, then check that no count appears twice
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 28: Longest Palindrome from Letters

- **Difficulty:** Basic
- **Concepts:** pairs plus one spare letter
- **Problem description:** Write `longestPalindromeLength(text)` that returns the length of the longest palindrome you can build using letters from `text`, using each available letter at most once. Letters are **case-sensitive**: `'A'` and `'a'` are different. You do not have to build the palindrome, only report its length. Pair up equal letters for the two halves, and allow one unpaired letter in the middle if any letter is left over.
- **Input:** `text`, a string of letters (upper or lower case).
- **Output:** A whole number from 0 up.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  longestPalindromeLength('abccccdd')
  Output: 7
  Input:  longestPalindromeLength('abc')
  Output: 1
  Input:  longestPalindromeLength('')
  Output: 0
  ```

- **Explanation:** From `abccccdd` use four `c` and two `d` (six letters in pairs), plus one of the leftover letters (`a` or `b`) in the middle, for example `dccaccd`. That is 7.
- **Hints:**
  - **Hint 1:** How many letters from a count of 5 can sit in mirrored pairs?
  - **Hint 2:** `Math.floor(count / 2) * 2` is the number of letters of one kind that can be paired. If any count is odd, one letter can go in the middle.
  - **Hint 3:** Build the table. Start `length` at 0 and `hasOdd` at `false`. For each count add `Math.floor(count / 2) * 2`, and set `hasOdd` to `true` when `count % 2 === 1`. Return `length + 1` if `hasOdd`, else `length`.
- **Starter code:**

  ```js
  function longestPalindromeLength(text) {
    // TODO: add up the paired letters, then allow one spare letter in the middle
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 29: Least Frequent Letters

- **Difficulty:** Basic
- **Concepts:** minimum count, collecting every tie
- **Problem description:** Write `leastFrequentLetters(text)` that returns **all** letters tied for the lowest count, as an array sorted alphabetically. Only letters that appear in the text are considered. For an empty text return an empty array. This is the "least frequent" cousin of Problem 5, with one difference: you must report every tied letter, not just one.
- **Input:** `text`, a string of lowercase letters.
- **Output:** An alphabetically sorted array of one-letter strings.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  leastFrequentLetters('aabbc')
  Output: ['c']
  Input:  leastFrequentLetters('zzaa')
  Output: ['a', 'z']
  Input:  leastFrequentLetters('')
  Output: []
  ```

- **Explanation:** In `aabbc` the letter `c` appears once and the others twice. In `zzaa` both letters appear twice, so both are returned, in alphabetical order.
- **Hints:**
  - **Hint 1:** You cannot collect the tied letters until you know the smallest count. How many passes over the table does that need?
  - **Hint 2:** Find the minimum first (start from `Infinity`), then collect every letter whose count equals it. Sort the result.
  - **Hint 3:** Build the table. Pass 1: set `smallest` to the lowest count seen. Pass 2: push each letter with `count === smallest`. Return the array sorted with `.sort()`.
- **Starter code:**

  ```js
  function leastFrequentLetters(text) {
    // TODO: find the smallest count, then collect every letter that has it
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 30: Rank the Letters

- **Difficulty:** Basic
- **Concepts:** sorting entries, comparator with a tie-break
- **Problem description:** Write `rankLettersByCount(text)` that returns the letters with their counts as an array of `[letter, count]` pairs, ranked from the most frequent to the least. When two letters have the same count, the alphabetically earlier letter comes first. A `Map` has no ranking of its own, so you must turn it into an array and sort it.
- **Input:** `text`, a string of lowercase letters.
- **Output:** An array of `[letter, count]` pairs. An empty text gives `[]`.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  rankLettersByCount('banana')
  Output: [['a', 3], ['n', 2], ['b', 1]]
  Input:  rankLettersByCount('zzyyx')
  Output: [['y', 2], ['z', 2], ['x', 1]]
  ```

- **Explanation:** In `banana`, `a` appears 3 times, `n` twice and `b` once. In `zzyyx`, `y` and `z` tie on 2, and `y` comes first alphabetically.
- **Hints:**
  - **Hint 1:** What does `Array.from(map)` give you?
  - **Hint 2:** A comparator returns a negative number to put `first` before `second`. For "bigger count first" use `second[1] - first[1]`.
  - **Hint 3:** Build the table, convert it to an array of pairs, and sort with a function of `(first, second)`: if the counts differ, return `second[1] - first[1]`; otherwise return -1 when `first[0] < second[0]`, 1 when it is bigger, and 0 when equal.
- **Starter code:**

  ```js
  function rankLettersByCount(text) {
    // TODO: count the letters, turn the table into pairs, and sort the pairs
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 31: Top K Frequent Numbers

- **Difficulty:** Intermediate
- **Concepts:** top k by frequency, sorting entries, tie rule on number keys
- **Problem description:** Write `topKFrequentNumbers(numbers, k)` that returns the `k` most frequent numbers, most frequent first. When two numbers have the same count, the **smaller number** comes first. If there are fewer than `k` different numbers, return all of them. This is how a site finds "its five most visited pages".
- **Input:** `numbers`, an array of whole numbers (they may be negative). `k`, a whole number from 0 up.
- **Output:** An array of at most `k` numbers.
- **Constraints:** `0 <= numbers.length <= 1000` and `0 <= k <= 1000`.
- **Example:**

  ```text
  Input:  topKFrequentNumbers([1, 1, 1, 2, 2, 3], 2)
  Output: [1, 2]
  Input:  topKFrequentNumbers([-1, -1, -2, -2, 0], 2)
  Output: [-2, -1]
  Input:  topKFrequentNumbers([10, 9, 2], 0)
  Output: []
  ```

- **Explanation:** In the first example `1` appears 3 times and `2` twice. In the second, `-1` and `-2` tie on 2, and `-2` is the smaller number, so it comes first. With `k = 0` nothing is returned.
- **Hints:**
  - **Hint 1:** A table has no ranking. What must you do to get one?
  - **Hint 2:** Turn the table into an array of `[number, count]` pairs and sort it. For numbers, `first[0] - second[0]` puts the smaller number first.
  - **Hint 3:** Count with a Map and convert it to pairs. Sort by count descending; when counts tie, sort by the number ascending. Then collect the numbers of the first `k` pairs (stop early when the pairs run out).
- **Starter code:**

  ```js
  function topKFrequentNumbers(numbers, k) {
    // TODO: count, sort the [number, count] pairs, and keep the first k numbers
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 32: Sort Characters by Frequency

- **Difficulty:** Intermediate
- **Concepts:** sorted entries, rebuilding a string
- **Problem description:** Write `sortCharactersByFrequency(text)` that returns a string containing the same letters as `text`, grouped so that the most frequent letter comes first, then the next, and so on. Letters with equal counts are ordered alphabetically, and all copies of a letter stay together.
- **Input:** `text`, a string of lowercase letters.
- **Output:** A string of the same length as `text`.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  sortCharactersByFrequency('tree')
  Output: 'eert'
  Input:  sortCharactersByFrequency('cccaaa')
  Output: 'aaaccc'
  Input:  sortCharactersByFrequency('')
  Output: ''
  ```

- **Explanation:** In `tree`, `e` appears twice, and `r` and `t` once each. `e` goes first with both copies, then `r` before `t` alphabetically. In `cccaaa` both letters appear 3 times, so `a` comes first.
- **Hints:**
  - **Hint 1:** This is Problem 30 followed by Problem 20. What do you do with each sorted pair?
  - **Hint 2:** After sorting the `[letter, count]` pairs, add each letter `count` times to the result.
  - **Hint 3:** Count the letters, convert to pairs, and sort by count descending and then letter ascending. Start with an empty result string. For each pair, add the letter to the result `count` times. Return the result.
- **Starter code:**

  ```js
  function sortCharactersByFrequency(text) {
    // TODO: count, sort the pairs, then write each letter count times
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 33: Most Common Frequency

- **Difficulty:** Intermediate
- **Concepts:** frequency of frequencies
- **Problem description:** Count how many times each number appears. Several different numbers may share the same count. Write `mostCommonFrequency(numbers)` that returns the **count shared by the greatest number of different numbers**. If two counts are shared by the same number of different numbers, return the larger count. For an empty array return `0`.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A whole number (a count), or 0 for an empty array.
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  mostCommonFrequency([5, 5, 6, 6, 7])
  Output: 2
  Input:  mostCommonFrequency([9, 9, 9, 8, 8, 7])
  Output: 3
  Input:  mostCommonFrequency([])
  Output: 0
  ```

- **Explanation:** In `[5, 5, 6, 6, 7]` the counts are 2, 2 and 1. Count 2 is shared by two numbers, count 1 by one number, so the answer is 2. In `[9, 9, 9, 8, 8, 7]` the counts are 3, 2, 1, each shared by exactly one number, so the larger count, 3, wins the tie.
- **Hints:**
  - **Hint 1:** First count the numbers. Then count the counts.
  - **Hint 2:** The same counting loop that works on an array also works on `counts.values()`: the values of one table can be the items of the next.
  - **Hint 3:** Build `counts` from the numbers, then `countOfCounts` from `counts.values()`. Scan `countOfCounts`, keeping the best frequency: a frequency replaces the best when more numbers share it, or when the same number share it and the frequency is larger.
- **Starter code:**

  ```js
  function mostCommonFrequency(numbers) {
    // TODO: count the numbers, count the counts, then pick the most shared count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 34: Changes to Make an Anagram

- **Difficulty:** Intermediate
- **Concepts:** surplus of one table over another
- **Problem description:** Two strings have the same length. In one change you may replace **any one letter of `first`** with any other letter. Write `minChangesToAnagram(first, second)` that returns the smallest number of changes that turn `first` into an anagram of `second`. Letters of `first` that can already be matched with a letter of `second` need no change.
- **Input:** `first` and `second`, lowercase strings of equal length.
- **Output:** A whole number from 0 up.
- **Constraints:** `0 <= first.length == second.length <= 1000`.
- **Example:**

  ```text
  Input:  minChangesToAnagram('aaab', 'bbba')
  Output: 2
  Input:  minChangesToAnagram('anagram', 'mangaar')
  Output: 0
  Input:  minChangesToAnagram('abc', 'bcd')
  Output: 1
  ```

- **Explanation:** `aaab` holds `a, a, a, b` and `bbba` holds `b, b, b, a`. One `a` and one `b` already match. The other two letters of `first` (two `a`) have no partner, so two changes are needed. In `abc` and `bcd`, `b` and `c` match, and only `a` must change (into `d`).
- **Hints:**
  - **Hint 1:** Which letters of `first` are "extra" compared with `second`?
  - **Hint 2:** Treat `second` as a stock. Each letter of `first` either takes a matching letter from the stock or is unmatched.
  - **Hint 3:** Count `second` into a Map. For each letter of `first`: if the stock still has it, take one away; otherwise add 1 to `changes`. Return `changes`.
- **Starter code:**

  ```js
  function minChangesToAnagram(first, second) {
    // TODO: count how many letters of first have no partner in second
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 35: How Many Copies Can You Spell

- **Difficulty:** Intermediate
- **Concepts:** stock divided by need, smallest ratio
- **Problem description:** You have a bag of letter tiles. Write `howManyCopies(word, letters)` that returns how many **complete copies** of `word` you can spell with the tiles, using each tile at most once overall. A word that needs two `l` needs two `l` tiles for every copy. For example, with enough of every other letter, 5 `l` tiles allow only 2 copies of a word that needs two `l`.
- **Input:** `word`, a non-empty lowercase string. `letters`, a lowercase string of tiles (it may be empty).
- **Output:** A whole number from 0 up.
- **Constraints:** `1 <= word.length <= 100` and `0 <= letters.length <= 1000`.
- **Example:**

  ```text
  Input:  howManyCopies('ab', 'aabbb')
  Output: 2
  Input:  howManyCopies('balloon', 'loonbalxballoon')
  Output: 2
  Input:  howManyCopies('x', '')
  Output: 0
  ```

- **Explanation:** `ab` needs one `a` and one `b` per copy. The tiles hold 2 `a` and 3 `b`, so `a` limits us to 2 copies. For `balloon` the tiles hold b=2, a=2, l=4, o=4, n=2, and the word needs b=1, a=1, l=2, o=2, n=1, so every letter allows 2 copies.
- **Hints:**
  - **Hint 1:** For each different letter of the word, how many copies could that letter alone allow?
  - **Hint 2:** The answer is limited by the scarcest letter: the smallest of those numbers. `Math.floor(stock / need)` gives one letter's limit.
  - **Hint 3:** Count `word` (the need) and `letters` (the stock). Start `copies` at `Infinity`. For each letter in the need table compute `Math.floor((stock count or 0) / need)` and keep the smallest. Return `copies`.
- **Starter code:**

  ```js
  function howManyCopies(word, letters) {
    // TODO: for each letter, divide the stock by the need, and keep the smallest result
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 36: Intersection with Repeats

- **Difficulty:** Intermediate
- **Concepts:** consuming a table while scanning an array, output order
- **Problem description:** Write `intersectWithRepeats(first, second)` that returns the values the two arrays have in common, **keeping repeats**: a value that appears 2 times in one array and 3 times in the other appears 2 times in the answer. The answer lists the values in the order in which they appear in `first`.
- **Input:** `first` and `second`, arrays of whole numbers.
- **Output:** A new array.
- **Constraints:** `0 <= first.length, second.length <= 1000`. Do not change the input arrays.
- **Example:**

  ```text
  Input:  intersectWithRepeats([1, 2, 2, 1], [2, 2])
  Output: [2, 2]
  Input:  intersectWithRepeats([4, 9, 5], [9, 4, 9, 8, 4])
  Output: [4, 9]
  Input:  intersectWithRepeats([1, 2, 3], [4])
  Output: []
  ```

- **Explanation:** In the first example `2` appears twice in both arrays, and `1` is not in the second array. In the second example 4 and 9 are in both, and 5 is not.
- **Hints:**
  - **Hint 1:** Problem 13 counted matches. Now you must also report which values matched.
  - **Hint 2:** Build a stock from `second`, then walk `first` in order and take from the stock.
  - **Hint 3:** Count `second` into a Map. For each value of `first`, in order: if its remaining stock is above 0, push the value onto the answer and store one less. Return the answer.
- **Starter code:**

  ```js
  function intersectWithRepeats(first, second) {
    // TODO: count second, then walk first and keep values the stock can still supply
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 37: Elements Above a Third

- **Difficulty:** Intermediate
- **Concepts:** general threshold, sorted output
- **Problem description:** Write `findMajorityThird(numbers)` that returns every value that appears **more than one third** of the time, which means more than `Math.floor(numbers.length / 3)` times. Return the values in ascending order. There can be at most two such values. Problem 21 asked for more than half; here the threshold is different, and there may be zero, one or two answers.
- **Input:** `numbers`, an array of whole numbers.
- **Output:** A sorted array of whole numbers (possibly empty).
- **Constraints:** `0 <= numbers.length <= 1000`.
- **Example:**

  ```text
  Input:  findMajorityThird([3, 2, 3])
  Output: [3]
  Input:  findMajorityThird([1, 1, 1, 3, 3, 2, 2, 2])
  Output: [1, 2]
  Input:  findMajorityThird([])
  Output: []
  ```

- **Explanation:** In `[3, 2, 3]` the limit is `Math.floor(3 / 3) = 1`, and `3` appears twice, which is more than 1. In the second array the limit is `Math.floor(8 / 3) = 2`; the values 1 and 2 appear 3 times, but 3 appears only twice, which is not more than 2.
- **Hints:**
  - **Hint 1:** Compute the limit first. Then the question is "which counts are above the limit?"
  - **Hint 2:** The table's order is the order of first appearance, but the answer must be ascending. Sort numbers with a comparator.
  - **Hint 3:** Count with a Map. Let `limit` be `Math.floor(numbers.length / 3)`. Collect every number whose count is greater than `limit`. Sort the collected numbers with `(a, b) => a - b` and return them.
- **Starter code:**

  ```js
  function findMajorityThird(numbers) {
    // TODO: collect the numbers whose count is above floor(length / 3), sorted ascending
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 38: Players With Few Losses

- **Difficulty:** Intermediate
- **Concepts:** table where some keys have count zero
- **Problem description:** A tournament records each match as `[winner, loser]`, with player ids as numbers. Write `playersWithFewLosses(matches)` that returns two sorted arrays: first the players who **never lost**, then the players who lost **exactly one** match. Only players who played at least one match are included. The tricky part: a player who only ever wins never appears as a loser, yet must still be in your table with 0 losses.
- **Input:** `matches`, an array of `[winner, loser]` pairs of positive whole numbers.
- **Output:** `[neverLost, lostOnce]`, two arrays of ids in ascending order.
- **Constraints:** `0 <= matches.length <= 1000`. A player never plays against themselves.
- **Example:**

  ```text
  Input:  playersWithFewLosses([[1, 3], [2, 3], [3, 6]])
  Output: [[1, 2], [6]]
  Input:  playersWithFewLosses([])
  Output: [[], []]
  ```

- **Explanation:** Player 3 lost twice, player 6 lost once, and players 1 and 2 never lost. Player 3 also won a match, but a win does not matter here.
- **Hints:**
  - **Hint 1:** What are you counting, and which players must be present in the table even if they never lose?
  - **Hint 2:** For each match, make sure the winner has an entry (count 0 if new) and add 1 to the loser's count.
  - **Hint 3:** Create a Map of losses. For each `[winner, loser]`: if the winner is not in the Map, store 0 for them; add 1 to the loser's count. Then collect ids with 0 losses and ids with exactly 1 loss, and sort both lists ascending.
- **Starter code:**

  ```js
  function playersWithFewLosses(matches) {
    // TODO: count losses (winners start at 0), then collect 0-loss and 1-loss players
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 39: Words Used Once in Both Lists

- **Difficulty:** Intermediate
- **Concepts:** two tables, one condition on both
- **Problem description:** Write `countWordsOnceInBoth(first, second)` that returns how many words appear **exactly once in `first` and exactly once in `second`**. A word that appears twice in either list does not count, and a word missing from one list does not count.
- **Input:** `first` and `second`, arrays of lowercase words.
- **Output:** A whole number from 0 up.
- **Constraints:** `0 <= first.length, second.length <= 1000`.
- **Example:**

  ```text
  Input:  countWordsOnceInBoth(['leetcode', 'is', 'amazing', 'as', 'is'], ['amazing', 'leetcode', 'is'])
  Output: 2
  Input:  countWordsOnceInBoth(['a', 'ab'], ['a', 'a', 'a', 'ab'])
  Output: 1
  ```

- **Explanation:** In the first example `leetcode` and `amazing` appear once in each list. `is` appears twice in the first list, and `as` is missing from the second. In the second example only `ab` is used exactly once in both.
- **Hints:**
  - **Hint 1:** How many tables do you need?
  - **Hint 2:** Build one table per list. Look at the words of one table and ask the other table about each.
  - **Hint 3:** Build `firstCounts` and `secondCounts`. For each `[word, count]` in `firstCounts`: if `count === 1` and `secondCounts.get(word) === 1`, add 1 to `total`. Return `total`.
- **Starter code:**

  ```js
  function countWordsOnceInBoth(first, second) {
    // TODO: build a table for each list, then count words that have count 1 in both
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 40: Can Equal Letters Be Separated

- **Difficulty:** Intermediate
- **Concepts:** a count limit that decides feasibility
- **Problem description:** Write `canSeparateEqualNeighbours(text)` that returns `true` if the letters of `text` can be rearranged so that **no two equal letters sit next to each other**, and `false` otherwise. You do not have to build the arrangement (Problem 50 does). Think about the most frequent letter: it needs a gap between every two of its copies.
- **Input:** `text`, a string of lowercase letters.
- **Output:** A boolean.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  canSeparateEqualNeighbours('aab')
  Output: true
  Input:  canSeparateEqualNeighbours('aaab')
  Output: false
  Input:  canSeparateEqualNeighbours('')
  Output: true
  ```

- **Explanation:** `aab` can become `aba`. In `aaab` the three `a` would need two separators between them, but only one letter, `b`, is available.
- **Hints:**
  - **Hint 1:** Look at a text of length 5. In how many positions can the same letter sit without touching itself?
  - **Hint 2:** If the letter takes positions 0, 2, 4, ..., it never touches itself. The number of such positions is `Math.ceil(length / 2)`.
  - **Hint 3:** Build the table and find the highest count. Return `true` exactly when the highest count is at most `Math.ceil(text.length / 2)`. (For the empty text the highest count is 0.)
- **Starter code:**

  ```js
  function canSeparateEqualNeighbours(text) {
    // TODO: find the highest letter count and compare it with ceil(length / 2)
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 41: Remove One to Equalize

- **Difficulty:** Medium
- **Concepts:** trying each removal, checking that all counts match
- **Problem description:** You must remove **exactly one** letter (one occurrence) from `text`. Write `canEqualizeByRemovingOne(text)` that returns `true` if, after some such removal, every letter that is **still present** appears the same number of times. A letter whose only copy was removed is no longer present, so it does not have to match.
- **Input:** `text`, a string of lowercase letters.
- **Output:** A boolean.
- **Constraints:** `2 <= text.length <= 100`.
- **Example:**

  ```text
  Input:  canEqualizeByRemovingOne('abcc')
  Output: true
  Input:  canEqualizeByRemovingOne('aazz')
  Output: false
  Input:  canEqualizeByRemovingOne('zz')
  Output: true
  ```

- **Explanation:** Removing one `c` from `abcc` leaves `abc`, where each letter appears once. For `aazz`, removing any letter leaves counts 2 and 1. For `zz`, removing one `z` leaves a single `z`, so every letter present appears once.
- **Hints:**
  - **Hint 1:** There are at most 26 different letters, so there are at most 26 different removals to try.
  - **Hint 2:** Removing one occurrence of a letter lowers its count by 1. Then ask whether all non-zero counts are equal, and undo the change before trying the next letter.
  - **Hint 3:** Build the table. For each letter in the table: subtract 1 from its count; if all counts above 0 are equal, return `true`; otherwise add 1 back. Return `false` after trying every letter. The equal-counts test is Problem 16 again, ignoring zeros.
- **Starter code:**

  ```js
  function canEqualizeByRemovingOne(text) {
    // TODO: for each letter, lower its count by one and test whether the non-zero counts are all equal
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 42: Deletions for Unique Counts

- **Difficulty:** Medium
- **Concepts:** frequency of frequencies, greedy lowering with a `Set`
- **Problem description:** Write `minDeletionsForUniqueCounts(text)` that returns the smallest number of characters you must delete from `text` so that **no two different letters appear the same number of times**. You may delete all copies of a letter (the letter then no longer appears, and zero does not count as a shared count).
- **Input:** `text`, a string of lowercase letters.
- **Output:** A whole number from 0 up.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  minDeletionsForUniqueCounts('aab')
  Output: 0
  Input:  minDeletionsForUniqueCounts('aaabbbcc')
  Output: 2
  Input:  minDeletionsForUniqueCounts('abcabc')
  Output: 3
  ```

- **Explanation:** `aab` has counts 2 and 1, which are different. `aaabbbcc` has counts 3, 3, 2: delete one `b` (3 becomes 2, which clashes with `c`), then one more (2 becomes 1). In `abcabc` the counts are 2, 2, 2, and they can become 2, 1 and 0 with 1 + 2 = 3 deletions.
- **Hints:**
  - **Hint 1:** Work with the counts, not the letters. When a count is already taken by another letter, what is the cheapest change?
  - **Hint 2:** Lowering the count by one costs one deletion. Keep lowering until the count is free or reaches 0.
  - **Hint 3:** Build the table. Keep a Set of counts already used and a `deletions` counter. For each count: while it is above 0 and in the Set, lower it by 1 and add 1 to `deletions`. If it is still above 0, add it to the Set. Return `deletions`.
- **Starter code:**

  ```js
  function minDeletionsForUniqueCounts(text) {
    // TODO: lower each count until it is unused, counting the deletions
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 43: Letters Common to All Words

- **Difficulty:** Medium
- **Concepts:** smallest count across many tables
- **Problem description:** Write `commonLettersInAllWords(words)` that returns every letter that appears in **all** the words, **including repeats**: if a letter appears 2 times in every word, it appears 2 times in the answer. For each letter the number of copies is the smallest count it has in any of the words. Return the letters in alphabetical order.
- **Input:** `words`, a non-empty array of lowercase words (each at least one letter).
- **Output:** An alphabetically sorted array of one-letter strings.
- **Constraints:** `1 <= words.length <= 100`, each word at most 100 letters.
- **Example:**

  ```text
  Input:  commonLettersInAllWords(['bella', 'label', 'roller'])
  Output: ['e', 'l', 'l']
  Input:  commonLettersInAllWords(['cool', 'lock', 'cook'])
  Output: ['c', 'o']
  Input:  commonLettersInAllWords(['abc', 'xyz'])
  Output: []
  ```

- **Explanation:** In the first example all three words contain one `e` and two `l`. `b`, `a` and `r` are missing from at least one word. Problem 13 compared two words; here the same idea runs over many.
- **Hints:**
  - **Hint 1:** Start with the table of the first word. What can only get smaller as you look at more words?
  - **Hint 2:** For each other word, keep for every letter the smaller of "what I had" and "what this word has" (0 if the word lacks it). `Math.min` helps.
  - **Hint 3:** Let `common` be the table of the first word. For each further word, build its table and replace each count in `common` by the smaller of the two. At the end write each letter `count` times into an array and sort it.
- **Starter code:**

  ```js
  function commonLettersInAllWords(words) {
    // TODO: keep the smallest count of each letter over all the words
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 44: Bulls and Cows

- **Difficulty:** Medium
- **Concepts:** positional matches plus overlap of two tables
- **Problem description:** In the game Bulls and Cows, one player picks a secret number and the other guesses. A **bull** is a digit that is right and in the right position. A **cow** is a digit that is in the secret but in a different position, and each digit of the secret can be matched at most once. Write `bullsAndCows(secret, guess)` that returns the hint as text `'xAyB'`, with `x` bulls and `y` cows. Digits that are bulls are not counted again as cows.
- **Input:** `secret` and `guess`, strings of digits of equal length.
- **Output:** A string such as `'1A3B'`.
- **Constraints:** `1 <= secret.length == guess.length <= 1000`.
- **Example:**

  ```text
  Input:  bullsAndCows('1807', '7810')
  Output: '1A3B'
  Input:  bullsAndCows('1123', '0111')
  Output: '1A1B'
  Input:  bullsAndCows('1111', '2222')
  Output: '0A0B'
  ```

- **Explanation:** For `1807` and `7810`, the `8` is in the same place (1 bull). The other secret digits `1, 0, 7` appear in the guess in other places (3 cows). For `1123` and `0111`, the second `1` is a bull; the unmatched secret digits are `1, 2, 3` and the unmatched guess digits are `0, 1, 1`, so only one `1` can be a cow.
- **Hints:**
  - **Hint 1:** Bulls are found by comparing positions. Cows must not reuse those digits.
  - **Hint 2:** While comparing positions, collect the secret digits and the guess digits of the positions that are **not** bulls.
  - **Hint 3:** Loop over the positions. If the digits match, add 1 to `bulls`. Otherwise count the secret digit into a Map and push the guess digit onto a list. Then for each digit in the list: if the Map still has some of it, add 1 to `cows` and take one away. Return `bulls + 'A' + cows + 'B'`.
- **Starter code:**

  ```js
  function bullsAndCows(secret, guess) {
    // TODO: count bulls by position, then match the leftover digits with a table
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 45: Task Scheduler Cooldown

- **Difficulty:** Medium
- **Concepts:** the highest count decides the schedule length
- **Problem description:** A processor runs one task per time interval (or stays idle). Tasks are letters. Two runs of the **same** task must have at least `cooldown` other intervals between them. Write `leastTimeToRunTasks(tasks, cooldown)` that returns the smallest number of intervals needed to finish all the tasks. Tasks can be run in any order.
- **Input:** `tasks`, an array of one-letter strings. `cooldown`, a whole number from 0 up.
- **Output:** A whole number from 0 up.
- **Constraints:** `0 <= tasks.length <= 1000` and `0 <= cooldown <= 100`.
- **Example:**

  ```text
  Input:  leastTimeToRunTasks(['A', 'A', 'A', 'B', 'B', 'B'], 2)
  Output: 8
  Input:  leastTimeToRunTasks(['A', 'A', 'A', 'B', 'B', 'B'], 0)
  Output: 6
  Input:  leastTimeToRunTasks([], 3)
  Output: 0
  ```

- **Explanation:** With cooldown 2 one good schedule is `A B idle A B idle A B`, which takes 8 intervals. With cooldown 0 no waiting is needed, so 6 tasks take 6 intervals.
- **Hints:**
  - **Hint 1:** Think about the most frequent task, say `A` with count `m`. Its copies must be spread out.
  - **Hint 2:** The first `m - 1` copies of `A` each open a **frame** of `cooldown + 1` intervals (the `A` plus `cooldown` others). The last `A` goes after those frames, together with every other task that also has count `m`.
  - **Hint 3:** Count the tasks. Let `maxCount` be the highest count and `numberWithMax` the number of tasks that reach it. The frames need `(maxCount - 1) * (cooldown + 1) + numberWithMax` intervals. Idle time is never needed beyond that, so the answer is the larger of this number and `tasks.length`.
- **Starter code:**

  ```js
  function leastTimeToRunTasks(tasks, cooldown) {
    // TODO: find the highest count and how many tasks share it, then apply the frame rule
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 46: Minimum Rounds of Tasks

- **Difficulty:** Medium
- **Concepts:** arithmetic on each count, impossible case
- **Problem description:** Each task has a difficulty level (a number). In **one round** you must complete either **2 or 3 tasks of the same difficulty**. Write `minRoundsToFinish(difficulties)` that returns the minimum number of rounds to complete all tasks, or `-1` if it is impossible. A difficulty with only one task can never be completed, since a round needs at least two.
- **Input:** `difficulties`, an array of whole numbers (one per task).
- **Output:** A whole number from 0 up, or `-1`.
- **Constraints:** `0 <= difficulties.length <= 1000`.
- **Example:**

  ```text
  Input:  minRoundsToFinish([2, 2, 3, 3, 2, 4, 4, 4, 4, 4])
  Output: 4
  Input:  minRoundsToFinish([2, 3, 3])
  Output: -1
  Input:  minRoundsToFinish([])
  Output: 0
  ```

- **Explanation:** In the first example difficulty 2 has 3 tasks (1 round of 3), difficulty 3 has 2 tasks (1 round of 2) and difficulty 4 has 5 tasks (2 rounds: 3 + 2). That is 4 rounds. In the second example the single `2` can never be finished.
- **Hints:**
  - **Hint 1:** The difficulties never mix, so solve each count on its own.
  - **Hint 2:** Try counts 2, 3, 4, 5, 6, 7 by hand and write the fewest rounds for each. Is there a pattern with `Math.ceil(count / 3)`?
  - **Hint 3:** Build the table. For each count: if it is 1, return `-1`; otherwise add `Math.ceil(count / 3)` to `rounds`. Return `rounds`. The pattern works because a count that is not a multiple of 3 can be split into rounds of 3 and one or two rounds of 2.
- **Starter code:**

  ```js
  function minRoundsToFinish(difficulties) {
    // TODO: count each difficulty, then add the fewest rounds for each count
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 47: Digits from Scrambled Words

- **Difficulty:** Medium
- **Concepts:** letters that identify one word, subtracting known counts
- **Problem description:** A text was made by writing some of the digits `0` to `9` as English words (`zero`, `one`, `two`, `three`, `four`, `five`, `six`, `seven`, `eight`, `nine`), concatenating the words and scrambling all the letters. Write `digitsFromScrambledWords(text)` that returns the digits that were written, in ascending order, as a string (for example `'012'`). Each digit may appear many times.
- **Input:** `text`, a string of lowercase letters. It is always a valid scramble of digit words.
- **Output:** A string of digits in ascending order. The empty text gives `''`.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  digitsFromScrambledWords('owoztneoer')
  Output: '012'
  Input:  digitsFromScrambledWords('fviefuro')
  Output: '45'
  Input:  digitsFromScrambledWords('')
  Output: ''
  ```

- **Explanation:** `owoztneoer` is a scramble of `zero`, `one` and `two`. The letter `z` appears only in `zero`, and `w` only in `two`, which gives those digits away.
- **Hints:**
  - **Hint 1:** Some letters appear in only one of the ten words. Which? The letter `z` is only in `zero`.
  - **Hint 2:** The letters `z`, `w`, `u`, `x`, `g` identify zero, two, four, six and eight. After removing those, `h` identifies three, `f` five and `s` seven. Then `o` identifies one, and `i` identifies nine.
  - **Hint 3:** Count the letters. The number of 0s is the count of `z`, 2s of `w`, 4s of `u`, 6s of `x`, 8s of `g`. Then: 1s = count of `o` minus the 0s, 2s and 4s; 3s = `h` minus 8s; 5s = `f` minus 4s; 7s = `s` minus 6s; 9s = `i` minus the 5s, 6s and 8s. Write each digit that many times, in ascending order.
- **Starter code:**

  ```js
  function digitsFromScrambledWords(text) {
    // TODO: count the letters, work out how many of each digit were written, then write them in order
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 48: First Unique in a Stream

- **Difficulty:** Medium
- **Concepts:** updating a table while a pointer moves forward
- **Problem description:** Letters arrive one at a time. After each arrival, report the **first letter that has appeared exactly once so far**, or `#` if there is none. Write `firstUniqueInStream(text)` that returns one character for every letter of `text`: the answers after the first letter, after the second, and so on. Do not recompute the whole table for every prefix.
- **Input:** `text`, a string of lowercase letters.
- **Output:** A string of the same length as `text`, made of letters and `#`.
- **Constraints:** `0 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  firstUniqueInStream('aabc')
  Output: 'a#bb'
  Input:  firstUniqueInStream('abcab')
  Output: 'aaabc'
  Input:  firstUniqueInStream('')
  Output: ''
  ```

- **Explanation:** For `aabc`: after `a` the answer is `a`; after the second `a` nothing is unique, so `#`; after `b` the answer is `b`; after `c` it is still `b` (it came first).
- **Hints:**
  - **Hint 1:** The answer can only change in two ways: a new letter arrives, or the current answer repeats.
  - **Hint 2:** Keep a list of letters in the order they first arrived, and a position `head` into it. A letter that has repeated can never be unique again, so `head` only moves forward.
  - **Hint 3:** For each arriving letter: raise its count; if the count is now 1, push the letter onto the candidate list. While the candidate at `head` has a count above 1, move `head` forward. Add the candidate at `head` to the answer, or `#` when `head` has passed the end.
- **Starter code:**

  ```js
  function firstUniqueInStream(text) {
    // TODO: keep a count table, a list of candidates and a head position
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 49: Frequency Tracker

- **Difficulty:** Medium
- **Concepts:** keeping a table and a table of counts in step, closures
- **Problem description:** Write `makeFrequencyTracker()` that returns an object with three functions. `add(number)` records one more copy of `number`. `deleteOne(number)` removes one copy of `number`, and does nothing if it has none. `hasFrequency(frequency)` returns `true` if **some number currently appears exactly `frequency` times** (a frequency of 0 never counts, and the answer must not loop over all numbers). Keep a second table of "how many numbers have this count", and update it with every change.
- **Input:** `makeFrequencyTracker()` takes nothing. The three functions take whole numbers.
- **Output:** An object `{ add, deleteOne, hasFrequency }`. `hasFrequency` returns a boolean.
- **Constraints:** Up to 1000 operations. Do not use a `class`: the tables live inside the function and the three inner functions use them.
- **Example:**

  ```text
  const tracker = makeFrequencyTracker();
  tracker.add(3); tracker.add(3);
  tracker.hasFrequency(2)  -> true
  tracker.deleteOne(3);
  tracker.hasFrequency(2)  -> false
  tracker.hasFrequency(1)  -> true
  ```

- **Explanation:** After two `add(3)` calls the number 3 appears twice, so frequency 2 exists. After one `deleteOne(3)` it appears once: frequency 2 is gone and frequency 1 exists.
- **Hints:**
  - **Hint 1:** Whenever a number's count changes from `old` to `new`, what happens to the number of numbers that have count `old`? And count `new`?
  - **Hint 2:** Keep two Maps: `counts` (number to count) and `howManyHave` (count to how many numbers have it). Ignore the count 0 in the second one.
  - **Hint 3:** To add: lower `howManyHave` for the old count by 1, raise `counts` for the number, and raise `howManyHave` for the new count by 1. Deleting is the same with the count going down (do nothing when the old count is 0). `hasFrequency(f)` asks whether `howManyHave` for `f` is above 0.
- **Starter code:**

  ```js
  function makeFrequencyTracker() {
    // TODO: create the two tables here, then return an object with add, deleteOne and hasFrequency
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

### Problem 50: Rearrange Without Neighbours

- **Difficulty:** Medium
- **Concepts:** placing the most frequent letters first, feasibility check
- **Problem description:** Write `rearrangeNoAdjacent(text)` that returns a rearrangement of the letters of `text` in which **no two equal letters are next to each other**, or the empty string `''` if no such rearrangement exists. Any valid arrangement is accepted. A neat way to build one: sort the letters by count (most frequent first), then fill the positions `0, 2, 4, ...` first and then `1, 3, 5, ...`. Problem 40 tells you when the answer exists.
- **Input:** `text`, a non-empty string of lowercase letters.
- **Output:** A string of the same letters with no equal neighbours, or `''`.
- **Constraints:** `1 <= text.length <= 1000`.
- **Example:**

  ```text
  Input:  rearrangeNoAdjacent('aab')
  Output: 'aba'
  Input:  rearrangeNoAdjacent('aaab')
  Output: ''
  Input:  rearrangeNoAdjacent('a')
  Output: 'a'
  ```

- **Explanation:** `aab` can only avoid equal neighbours as `aba`. `aaab` has three `a` but only room for two non-touching ones. One letter is always fine.
- **Hints:**
  - **Hint 1:** Use the check from Problem 40 first. If it fails, there is nothing to build.
  - **Hint 2:** The most frequent letter must take every second position, starting at 0. Filling the even positions first with the most frequent letters keeps equal letters apart.
  - **Hint 3:** Build the table and check the highest count against `Math.ceil(length / 2)`; return `''` if it is too high. Sort the pairs by count descending (then letter). Make an array of `length` empty slots and a `position` starting at 0. For each letter and each copy: store the letter at `position`, add 2 to `position`, and if `position` is past the end, move it to 1. Join the slots.
- **Starter code:**

  ```js
  function rearrangeNoAdjacent(text) {
    // TODO: check feasibility, sort the letters by count, then fill positions 0, 2, 4, ... and then 1, 3, 5, ...
  }
  ```

- **Practice status:**
  - [ ] Attempted
  - [ ] Solved without hints

## Self-assessment checklist

Tick each item only when you can do it without looking at the lesson.

- [ ] I can build a frequency table with a Map and with an object, and start a new key correctly.
- [ ] I can say when a Map is the safer choice than an object.
- [ ] I can find the most and least frequent key and state my tie rule.
- [ ] I can compare two tables, by subtracting or by comparing contents, and I know why `===` is wrong for Maps.
- [ ] I can use a second pass over the input when the answer depends on order.
- [ ] I can sort `[key, count]` entries with a comparator and a tie-break.
- [ ] I can build a table of counts and use it for equal-usage and unique-count questions.
- [ ] I can use counts in arithmetic (pairs, palindromes, rounds, cooldown frames).
- [ ] I can state the time as O(n) and the space as O(k), and say what n and k are.
- [ ] I can dry-run a table-building loop on paper and match it to the code.

## Solutions and Explanations

### Solution 01: Letter Tally

```js
const assert = require('node:assert/strict');

function buildLetterCounts(text) {
  const counts = {};
  for (const letter of text) {
    if (Object.hasOwn(counts, letter)) {
      counts[letter] += 1;
    } else {
      counts[letter] = 1;
    }
  }
  return counts;
}

assert.deepEqual(buildLetterCounts('hello'), { h: 1, e: 1, l: 2, o: 1 });
assert.deepEqual(buildLetterCounts(''), {});
assert.deepEqual(buildLetterCounts('zzz'), { z: 3 }); // additional test
assert.deepEqual(buildLetterCounts('abcabc'), { a: 2, b: 2, c: 2 });
console.log('Solution 01: all tests passed');
```

**Approach:** One loop over the letters. `Object.hasOwn` asks whether this letter already has a row. If it does, add 1; if not, create the row with 1. The check is what avoids `NaN`, because `undefined + 1` is `NaN`.

**Dry run:** `text = 'hello'`.

| Step | letter | has a row? | action | table after |
|---|---|---|---|---|
| 1 | h | no | store 1 | h=1 |
| 2 | e | no | store 1 | h=1, e=1 |
| 3 | l | no | store 1 | h=1, e=1, l=1 |
| 4 | l | yes | add 1 | h=1, e=1, l=2 |
| 5 | o | no | store 1 | h=1, e=1, l=2, o=1 |

**Time complexity:** O(n), where n is the length of `text`. Each letter is handled once at about one step.

**Space complexity:** O(k) auxiliary, where k is the number of different letters (at most 26 here). The table is the output.

**Edge cases:** An empty text never enters the loop and gives `{}`. A text of one repeated letter gives a single key.

**Additional test:** `buildLetterCounts('zzz')` is `{ z: 3 }` (also asserted above).

### Solution 02: Word Counts in a Map

```js
const assert = require('node:assert/strict');

function buildWordCounts(sentence) {
  const counts = new Map();
  if (sentence === '') {
    return counts;
  }
  for (const word of sentence.split(' ')) {
    counts.set(word, (counts.get(word) ?? 0) + 1);
  }
  return counts;
}

assert.deepEqual(
  buildWordCounts('to be or not to be'),
  new Map([['to', 2], ['be', 2], ['or', 1], ['not', 1]]),
);
assert.equal(buildWordCounts('').size, 0);
assert.deepEqual(buildWordCounts('go go go'), new Map([['go', 3]])); // additional test
assert.equal(buildWordCounts('constructor').get('constructor'), 1);
console.log('Solution 02: all tests passed');
```

**Approach:** `split(' ')` turns the sentence into an array of words, and each word is counted with the Map recipe. The empty sentence is handled first, because `''.split(' ')` is `['']`, which would count one empty word. The last assertion shows that a word like `constructor` is no problem for a Map.

**Dry run:** `sentence = 'to be to'`.

| Step | word | `get` before | stored | table after |
|---|---|---|---|---|
| 1 | to | `undefined`, so 0 | 1 | to=1 |
| 2 | be | `undefined`, so 0 | 1 | to=1, be=1 |
| 3 | to | 1 | 2 | to=2, be=1 |

**Time complexity:** O(n), where n is the length of the sentence (splitting and counting each touch every character or word once).

**Space complexity:** O(n) auxiliary for the array of words, plus O(k) for the table, where k is the number of different words.

**Edge cases:** The empty sentence returns an empty Map. One word returns a Map with one entry.

**Additional test:** `buildWordCounts('go go go')` holds `go => 3` (also asserted above).

### Solution 03: Answer Many Questions

```js
const assert = require('node:assert/strict');

function answerCountQueries(numbers, queries) {
  const counts = new Map();
  for (const number of numbers) {
    counts.set(number, (counts.get(number) ?? 0) + 1);
  }

  const answers = [];
  for (const query of queries) {
    answers.push(counts.get(query) ?? 0);
  }
  return answers;
}

assert.deepEqual(answerCountQueries([3, 1, 3, 2, 3], [3, 2, 9]), [3, 1, 0]);
assert.deepEqual(answerCountQueries([], [5]), [0]);
assert.deepEqual(answerCountQueries([4, 4], []), []);
assert.deepEqual(answerCountQueries([7, 7, 7], [7, 7]), [3, 3]); // additional test
console.log('Solution 03: all tests passed');
```

**Approach:** Pass one builds the table. Pass two answers each query with one lookup and `?? 0` for numbers that never appeared. The numbers are scanned once in total, no matter how many queries there are.

**Dry run:** `numbers = [3, 1, 3, 2, 3]`, `queries = [3, 2, 9]`. The table is `3 => 3, 1 => 1, 2 => 1`.

| Step | query | `counts.get(query)` | pushed | answers after |
|---|---|---|---|---|
| 1 | 3 | 3 | 3 | [3] |
| 2 | 2 | 1 | 1 | [3, 1] |
| 3 | 9 | `undefined`, so 0 | 0 | [3, 1, 0] |

**Time complexity:** O(n + q), where n is the length of `numbers` and q the number of queries. Each is walked once.

**Space complexity:** O(k) auxiliary for the table, where k is the number of different numbers, plus O(q) for the answers array, which is the output.

**Edge cases:** No numbers means every answer is 0. No queries means an empty answers array.

**Additional test:** `answerCountQueries([7, 7, 7], [7, 7])` is `[3, 3]` (also asserted above): the same query can be asked twice.

#### Slower approach for comparison: recount for every query

```js
const assert = require('node:assert/strict');

function answerCountQueriesSlowly(numbers, queries) {
  const answers = [];
  for (const query of queries) {
    let count = 0;
    for (const number of numbers) {
      if (number === query) {
        count += 1;
      }
    }
    answers.push(count);
  }
  return answers;
}

assert.deepEqual(answerCountQueriesSlowly([3, 1, 3, 2, 3], [3, 2, 9]), [3, 1, 0]);
assert.deepEqual(answerCountQueriesSlowly([], [5]), [0]);
assert.deepEqual(answerCountQueriesSlowly([7, 7, 7], [7, 7]), [3, 3]);
console.log('Slower approach: all tests passed');
```

**Trade-offs:** The answers are identical, but this version takes about n × q steps, because it rescans all n numbers for each of the q queries. With 1,000 numbers and 1,000 queries that is about a million steps against about two thousand for the table. The table costs extra memory (O(k)) and pays off whenever there is more than a handful of queries.

### Solution 04: Count by Word Length

```js
const assert = require('node:assert/strict');

function countWordLengths(words) {
  const counts = new Map();
  for (const word of words) {
    const length = word.length;
    counts.set(length, (counts.get(length) ?? 0) + 1);
  }
  return counts;
}

assert.deepEqual(
  countWordLengths(['to', 'be', 'cat', 'dog', 'a']),
  new Map([[2, 2], [3, 2], [1, 1]]),
);
assert.equal(countWordLengths([]).size, 0);
assert.deepEqual(countWordLengths(['', 'x', '']), new Map([[0, 2], [1, 1]])); // additional test
assert.equal(countWordLengths(['abc']).get(3), 1);
console.log('Solution 04: all tests passed');
```

**Approach:** The key does not have to be the item itself. Here each word is turned into its length, and the length is counted. A Map keeps the key as a number, so `get(3)` finds it.

**Dry run:** `words = ['to', 'be', 'cat', 'dog', 'a']`.

| Step | word | length (key) | stored | table after |
|---|---|---|---|---|
| 1 | to | 2 | 1 | 2=1 |
| 2 | be | 2 | 2 | 2=2 |
| 3 | cat | 3 | 1 | 2=2, 3=1 |
| 4 | dog | 3 | 2 | 2=2, 3=2 |
| 5 | a | 1 | 1 | 2=2, 3=2, 1=1 |

**Time complexity:** O(n) for n words (reading `length` is one step).

**Space complexity:** O(k) auxiliary, where k is the number of different lengths.

**Edge cases:** An empty array gives an empty Map. The empty word `''` has length 0 and is counted under the key `0`.

**Additional test:** `countWordLengths(['', 'x', ''])` holds `0 => 2` and `1 => 1` (also asserted above).

### Solution 05: Most Frequent Letter

```js
const assert = require('node:assert/strict');

function mostFrequentLetter(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  let bestLetter = null;
  let bestCount = 0;
  for (const [letter, count] of counts) {
    if (count > bestCount) {
      bestLetter = letter;
      bestCount = count;
    }
  }
  return bestLetter;
}

assert.equal(mostFrequentLetter('abracadabra'), 'a');
assert.equal(mostFrequentLetter('abba'), 'a');
assert.equal(mostFrequentLetter(''), null);
assert.equal(mostFrequentLetter('bbaa'), 'b'); // additional test: the tie goes to the first letter seen
console.log('Solution 05: all tests passed');
```

**Approach:** Build the table, then scan it keeping the best entry so far. The Map visits keys in first-seen order, and only a **strictly** greater count replaces the best, so on a tie the earlier letter stays. `bestCount` starts at 0, so any letter beats it, and an empty table leaves `bestLetter` as `null`.

**Dry run:** `text = 'abba'`. The table is `a => 2, b => 2`.

| Step | letter | count | `count > bestCount`? | bestLetter | bestCount |
|---|---|---|---|---|---|
| start | | | | null | 0 |
| 1 | a | 2 | yes (2 > 0) | a | 2 |
| 2 | b | 2 | no (2 > 2 is false) | a | 2 |

**Time complexity:** O(n + k), which is O(n) because k is at most n. n is the length of `text` and k the number of different letters.

**Space complexity:** O(k) auxiliary for the table.

**Edge cases:** An empty text returns `null`. A single letter wins by default. With `>=` instead of `>`, the tie in `'abba'` would go to `b`.

**Additional test:** `mostFrequentLetter('bbaa')` is `'b'` (also asserted above).

### Solution 06: Mode of Numbers

```js
const assert = require('node:assert/strict');

function modeOfNumbers(numbers) {
  const counts = new Map();
  for (const number of numbers) {
    counts.set(number, (counts.get(number) ?? 0) + 1);
  }

  let bestNumber = null;
  let bestCount = 0;
  for (const [number, count] of counts) {
    const hasMoreVotes = count > bestCount;
    const tiesWithSmallerNumber = count === bestCount && number < bestNumber;
    if (hasMoreVotes || tiesWithSmallerNumber) {
      bestNumber = number;
      bestCount = count;
    }
  }
  return bestNumber;
}

assert.equal(modeOfNumbers([4, 1, 4, 1, 7]), 1);
assert.equal(modeOfNumbers([10, 9, 9]), 9);
assert.equal(modeOfNumbers([]), null);
assert.equal(modeOfNumbers([-2]), -2);
assert.equal(modeOfNumbers([5, 3, 5, 3, -8, -8]), -8); // additional test: three-way tie, negative winner
console.log('Solution 06: all tests passed');
```

**Approach:** Count with a Map, so `4` stays the number `4` and the result can be compared with `===`. Then scan the table. A number takes over as the best when its count is bigger, or when the count ties and the number itself is smaller. The first check runs before anything is stored, so `bestNumber` is never `null` when `number < bestNumber` is evaluated: in the first round `count > 0` is already true.

**Dry run:** `numbers = [4, 1, 4, 1, 7]`. The table is `4 => 2, 1 => 2, 7 => 1`.

| Step | number | count | more votes? | tie and smaller? | bestNumber | bestCount |
|---|---|---|---|---|---|---|
| start | | | | | null | 0 |
| 1 | 4 | 2 | yes | no | 4 | 2 |
| 2 | 1 | 2 | no | yes (1 < 4) | 1 | 2 |
| 3 | 7 | 1 | no | no (count differs) | 1 | 2 |

**Time complexity:** O(n + k), which is O(n), for n numbers and k different numbers.

**Space complexity:** O(k) auxiliary for the table.

**Edge cases:** An empty array returns `null`. Negative numbers compare correctly with `<`. With an object table the answer would have been the text `'1'`.

**Additional test:** `modeOfNumbers([5, 3, 5, 3, -8, -8])` is `-8` (also asserted above): all three numbers appear twice and `-8` is the smallest.

### Solution 07: Letters That Repeat

```js
const assert = require('node:assert/strict');

function listRepeatedLetters(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  const repeated = [];
  for (const [letter, count] of counts) {
    if (count > 1) {
      repeated.push(letter);
    }
  }
  return repeated;
}

assert.deepEqual(listRepeatedLetters('programming'), ['r', 'g', 'm']);
assert.deepEqual(listRepeatedLetters('abc'), []);
assert.deepEqual(listRepeatedLetters(''), []);
assert.deepEqual(listRepeatedLetters('aabbaa'), ['a', 'b']); // additional test
console.log('Solution 07: all tests passed');
```

**Approach:** The table gives each letter once, in the order it first appeared, so filtering the table by `count > 1` produces exactly the required list with no duplicates and the right order.

**Dry run:** `text = 'programming'`. The table in first-seen order is `p=1, r=2, o=1, g=2, a=1, m=2, i=1, n=1`.

| Step | letter | count | count > 1? | repeated after |
|---|---|---|---|---|
| 1 | p | 1 | no | [] |
| 2 | r | 2 | yes | [r] |
| 3 | o | 1 | no | [r] |
| 4 | g | 2 | yes | [r, g] |
| 5 | a | 1 | no | [r, g] |
| 6 | m | 2 | yes | [r, g, m] |
| 7 | i | 1 | no | [r, g, m] |
| 8 | n | 1 | no | [r, g, m] |

**Time complexity:** O(n), where n is the length of `text`.

**Space complexity:** O(k) auxiliary for the table, where k is the number of different letters. The answer array is the output.

**Edge cases:** An empty text and a text with no repeats both return `[]`. A letter that appears ten times is listed once.

**Additional test:** `listRepeatedLetters('aabbaa')` is `['a', 'b']` (also asserted above).

### Solution 08: Any Letter Exactly N Times

```js
const assert = require('node:assert/strict');

function hasLetterExactly(text, times) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  for (const count of counts.values()) {
    if (count === times) {
      return true;
    }
  }
  return false;
}

assert.equal(hasLetterExactly('hello', 2), true);
assert.equal(hasLetterExactly('hello', 3), false);
assert.equal(hasLetterExactly('', 1), false);
assert.equal(hasLetterExactly('banana', 3), true); // additional test
assert.equal(hasLetterExactly('banana', 1), true);
console.log('Solution 08: all tests passed');
```

**Approach:** Only the counts matter, so the loop runs over `counts.values()`. `===` tests for **exactly** `times`, so a letter with a bigger count does not match. The function returns at the first match and returns `false` only after every count has been checked.

**Dry run:** `text = 'hello'`, `times = 2`. The table is `h=1, e=1, l=2, o=1`.

| Step | count | `count === 2`? | action |
|---|---|---|---|
| 1 | 1 | no | go on |
| 2 | 1 | no | go on |
| 3 | 2 | yes | return `true` |

**Time complexity:** O(n) to build the table, then O(k) to scan it.

**Space complexity:** O(k) auxiliary.

**Edge cases:** An empty text has an empty table, so the loop never runs and the answer is `false`. A letter that appears more than `times` times does not satisfy the question.

**Additional test:** `hasLetterExactly('banana', 3)` is `true` because `a` appears three times (also asserted above).

### Solution 09: Count Letters Ignoring Case

```js
const assert = require('node:assert/strict');

function countIgnoringCase(text) {
  const counts = {};
  for (const character of text) {
    if (character === ' ') {
      continue;
    }
    const letter = character.toLowerCase();
    if (Object.hasOwn(counts, letter)) {
      counts[letter] += 1;
    } else {
      counts[letter] = 1;
    }
  }
  return counts;
}

assert.deepEqual(countIgnoringCase('Hello World'), { h: 1, e: 1, l: 3, o: 2, w: 1, r: 1, d: 1 });
assert.deepEqual(countIgnoringCase('   '), {});
assert.deepEqual(countIgnoringCase('AaA'), { a: 3 });
assert.deepEqual(countIgnoringCase('a b'), { a: 1, b: 1 }); // additional test
console.log('Solution 09: all tests passed');
```

**Approach:** The key is the **lower-case** letter, so `H` and `h` land in the same row. Normalising happens before the table is touched. Spaces are skipped with `continue`, which jumps straight to the next character.

**Dry run:** `text = 'Hi hi'`.

| Step | character | action | table after |
|---|---|---|---|
| 1 | H | key `h`, new, store 1 | h=1 |
| 2 | i | key `i`, new, store 1 | h=1, i=1 |
| 3 | (space) | skipped | h=1, i=1 |
| 4 | h | key `h`, add 1 | h=2, i=1 |
| 5 | i | key `i`, add 1 | h=2, i=2 |

**Time complexity:** O(n) for n characters.

**Space complexity:** O(k) auxiliary, where k is at most 26.

**Edge cases:** A text of only spaces gives `{}`. An empty text gives `{}`. Without `toLowerCase`, `'AaA'` would give `{ A: 2, a: 1 }`.

**Additional test:** `countIgnoringCase('a b')` is `{ a: 1, b: 1 }` (also asserted above).

### Solution 10: Print the Table in Order

```js
const assert = require('node:assert/strict');

function formatCounts(text) {
  const counts = {};
  for (const letter of text) {
    if (Object.hasOwn(counts, letter)) {
      counts[letter] += 1;
    } else {
      counts[letter] = 1;
    }
  }

  const parts = [];
  for (const letter of Object.keys(counts).sort()) {
    parts.push(letter + '=' + counts[letter]);
  }
  return parts.join(', ');
}

assert.equal(formatCounts('banana'), 'a=3, b=1, n=2');
assert.equal(formatCounts(''), '');
assert.equal(formatCounts('zzy'), 'y=1, z=2');
assert.equal(formatCounts('q'), 'q=1'); // additional test
console.log('Solution 10: all tests passed');
```

**Approach:** The table does not decide the order of the report, so the keys are sorted on purpose. For single lowercase letters the default `sort()` is alphabetical, which is exactly what we want here. Each key becomes a piece of text, and `join(', ')` places the separators between the pieces only, never after the last one.

**Dry run:** `text = 'banana'`. The table is `b=1, a=3, n=2`.

| Step | what happens | value |
|---|---|---|
| 1 | `Object.keys(counts)` | `['b', 'a', 'n']` |
| 2 | `.sort()` | `['a', 'b', 'n']` |
| 3 | parts after the loop | `['a=3', 'b=1', 'n=2']` |
| 4 | `join(', ')` | `'a=3, b=1, n=2'` |

**Time complexity:** O(n + k log k): n to count, then sorting k keys.

**Space complexity:** O(k) auxiliary for the table, the key list and the parts.

**Edge cases:** An empty text has no keys, so `parts` is empty and `join` returns `''`. One letter gives one piece with no separator.

**Additional test:** `formatCounts('zzy')` is `'y=1, z=2'` (also asserted above): the report is sorted even though `z` came first.

### Solution 11: Ransom Note

```js
const assert = require('node:assert/strict');

function canBuildRansomNote(note, magazine) {
  const stock = new Map();
  for (const letter of magazine) {
    stock.set(letter, (stock.get(letter) ?? 0) + 1);
  }

  for (const letter of note) {
    const remaining = stock.get(letter) ?? 0;
    if (remaining === 0) {
      return false;
    }
    stock.set(letter, remaining - 1);
  }
  return true;
}

assert.equal(canBuildRansomNote('aab', 'baa'), true);
assert.equal(canBuildRansomNote('aa', 'ab'), false);
assert.equal(canBuildRansomNote('', 'abc'), true);
assert.equal(canBuildRansomNote('a', ''), false);
assert.equal(canBuildRansomNote('abc', 'abcc'), true); // additional test: spare letters are fine
console.log('Solution 11: all tests passed');
```

**Approach:** The magazine is the stock, so it is counted into a table. Every note letter must take one letter out of the stock. If a letter is out of stock (a missing key reads as 0), the note cannot be built. No length check is needed, because a longer magazine is allowed.

**Dry run:** `note = 'aa'`, `magazine = 'ab'`. The stock is `a=1, b=1`.

| Step | note letter | remaining | action | stock after |
|---|---|---|---|---|
| 1 | a | 1 | store 0 | a=0, b=1 |
| 2 | a | 0 | return `false` | a=0, b=1 |

**Time complexity:** O(m + n), where m is the length of the magazine and n the length of the note.

**Space complexity:** O(k) auxiliary, where k is the number of different magazine letters.

**Edge cases:** An empty note returns `true`. An empty magazine returns `false` for any non-empty note. A letter that is not in the magazine at all reads as 0.

**Additional test:** `canBuildRansomNote('abc', 'abcc')` is `true` (also asserted above): the extra `c` is simply not used.

### Solution 12: Permutation of One to N

```js
const assert = require('node:assert/strict');

function isPermutationOfOneToN(numbers) {
  const counts = new Map();
  for (const number of numbers) {
    counts.set(number, (counts.get(number) ?? 0) + 1);
  }

  for (let value = 1; value <= numbers.length; value += 1) {
    if (counts.get(value) !== 1) {
      return false;
    }
  }
  return true;
}

assert.equal(isPermutationOfOneToN([3, 1, 2]), true);
assert.equal(isPermutationOfOneToN([1, 2, 2]), false);
assert.equal(isPermutationOfOneToN([1, 3]), false);
assert.equal(isPermutationOfOneToN([]), true);
assert.equal(isPermutationOfOneToN([2, 1, 4, 3]), true); // additional test
console.log('Solution 12: all tests passed');
```

**Approach:** There are `n` slots and the range 1 to `n` has `n` values. If each of those values has a count of exactly 1, they use up all `n` slots, so nothing else can be in the array. A missing value reads as `undefined`, which is not 1, and a repeated value has a count above 1, so both failures are caught by the same test.

**Dry run:** `numbers = [1, 2, 2]`. The table is `1=1, 2=2`, and `n = 3`.

| Step | value | `counts.get(value)` | equals 1? | action |
|---|---|---|---|---|
| 1 | 1 | 1 | yes | go on |
| 2 | 2 | 2 | no | return `false` |

**Time complexity:** O(n) to count, then at most n lookups: O(n) in total, where n is the length of the array.

**Space complexity:** O(k) auxiliary for the table, where k is the number of different values (at most n).

**Edge cases:** An empty array has an empty range, so the loop never runs and the answer is `true`. A value outside the range, such as the `3` in `[1, 3]`, leaves a gap at 2 and fails.

**Additional test:** `isPermutationOfOneToN([2, 1, 4, 3])` is `true` (also asserted above).

### Solution 13: Letters Two Words Share

```js
const assert = require('node:assert/strict');

function countMatchableLetters(first, second) {
  const stock = new Map();
  for (const letter of first) {
    stock.set(letter, (stock.get(letter) ?? 0) + 1);
  }

  let pairs = 0;
  for (const letter of second) {
    const remaining = stock.get(letter) ?? 0;
    if (remaining > 0) {
      pairs += 1;
      stock.set(letter, remaining - 1);
    }
  }
  return pairs;
}

assert.equal(countMatchableLetters('aabbc', 'abbbd'), 3);
assert.equal(countMatchableLetters('abc', 'xyz'), 0);
assert.equal(countMatchableLetters('aaa', 'aa'), 2);
assert.equal(countMatchableLetters('', 'abc'), 0);
assert.equal(countMatchableLetters('abab', 'baba'), 4); // additional test
console.log('Solution 13: all tests passed');
```

**Approach:** The first word is the stock. Each letter of the second word is matched when the stock still has one, and the stock goes down by one so the same letter cannot be matched twice. The number of matches is the sum, over all letters, of the smaller of the two counts.

**Dry run:** `first = 'aabbc'`, `second = 'abbbd'`. The stock is `a=2, b=2, c=1`.

| Step | letter of `second` | remaining | action | pairs |
|---|---|---|---|---|
| 1 | a | 2 | match, store 1 | 1 |
| 2 | b | 2 | match, store 1 | 2 |
| 3 | b | 1 | match, store 0 | 3 |
| 4 | b | 0 | no match | 3 |
| 5 | d | 0 (missing) | no match | 3 |

**Time complexity:** O(m + n) for the two words' lengths m and n.

**Space complexity:** O(k) auxiliary, where k is the number of different letters in `first`.

**Edge cases:** Either word empty gives 0. Identical words match completely. The result does not depend on which word is used as the stock.

**Additional test:** `countMatchableLetters('abab', 'baba')` is `4` (also asserted above): the words are anagrams, so every letter pairs.

### Solution 14: First Unique Number

```js
const assert = require('node:assert/strict');

function firstUniqueNumber(numbers) {
  const counts = new Map();
  for (const number of numbers) {
    counts.set(number, (counts.get(number) ?? 0) + 1);
  }

  for (const number of numbers) {
    if (counts.get(number) === 1) {
      return number;
    }
  }
  return null;
}

assert.equal(firstUniqueNumber([4, 5, 4, 6, 5]), 6);
assert.equal(firstUniqueNumber([1, 1]), null);
assert.equal(firstUniqueNumber([7]), 7);
assert.equal(firstUniqueNumber([]), null);
assert.equal(firstUniqueNumber([0, 0, -1, 2, -1]), 2); // additional test: zero and negatives
console.log('Solution 14: all tests passed');
```

**Approach:** Pass one counts every number. Pass two walks the **array** in its original order, so the first number whose count is 1 is the first unique number. Walking the array and not the table is what carries the order information.

**Dry run:** `numbers = [4, 5, 4, 6, 5]`. The table is `4=2, 5=2, 6=1`.

| Step | number | count | equals 1? | action |
|---|---|---|---|---|
| 1 | 4 | 2 | no | go on |
| 2 | 5 | 2 | no | go on |
| 3 | 4 | 2 | no | go on |
| 4 | 6 | 1 | yes | return 6 |

**Time complexity:** O(n) for two passes over n numbers.

**Space complexity:** O(k) auxiliary, where k is the number of different numbers.

**Edge cases:** An empty array and an array where everything repeats both return `null`. The value `0` is a legal answer, which is why we return `null` and not `0` for "none" (and compare with `null`, not with truthiness).

**Additional test:** `firstUniqueNumber([0, 0, -1, 2, -1])` is `2` (also asserted above).

### Solution 15: Fix the Vote Tally

```js
const assert = require('node:assert/strict');

function tallyVotes(votes) {
  const tally = {};
  for (const vote of votes) {
    if (Object.hasOwn(tally, vote)) {
      tally[vote] += 1;
    } else {
      tally[vote] = 1;
    }
  }
  return tally;
}

assert.deepEqual(tallyVotes(['ann', 'bob', 'ann']), { ann: 2, bob: 1 });
assert.deepEqual(tallyVotes([]), {});
assert.deepEqual(tallyVotes(['cy']), { cy: 1 }); // additional test
assert.deepEqual(tallyVotes(['x', 'x', 'x']), { x: 3 });
console.log('Solution 15: all tests passed');
```

**Approach:** The bug is the single line `tally[vote] += 1`. For a name that has no row, `tally[vote]` is `undefined`, so the line computes `undefined + 1`, which is `NaN`. The fix gives a new name a starting count of 1 and adds to the count only when the row exists.

**Dry run:** `votes = ['ann', 'bob', 'ann']`, comparing the buggy and the fixed line.

| Step | vote | row exists? | buggy line leaves | fixed code leaves |
|---|---|---|---|---|
| 1 | ann | no | ann=NaN | ann=1 |
| 2 | bob | no | ann=NaN, bob=NaN | ann=1, bob=1 |
| 3 | ann | yes | ann=NaN, bob=NaN | ann=2, bob=1 |

**Time complexity:** O(n) for n votes.

**Space complexity:** O(k) auxiliary, where k is the number of different names. The table is the output.

**Edge cases:** An empty list returns `{}`. A name that is also an inherited property, such as `constructor`, would fool a plain read, which is why the fix uses `Object.hasOwn` and not `tally[vote] === undefined`.

**Additional test:** `tallyVotes(['cy'])` is `{ cy: 1 }` (also asserted above).

### Solution 16: Equal Usage

```js
const assert = require('node:assert/strict');

function hasEqualUsage(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  let expected = null;
  for (const count of counts.values()) {
    if (expected === null) {
      expected = count;
    } else if (count !== expected) {
      return false;
    }
  }
  return true;
}

assert.equal(hasEqualUsage('aabb'), true);
assert.equal(hasEqualUsage('aab'), false);
assert.equal(hasEqualUsage(''), true);
assert.equal(hasEqualUsage('abc'), true);
assert.equal(hasEqualUsage('aaabbbcc'), false); // additional test
console.log('Solution 16: all tests passed');
```

**Approach:** The first count becomes the reference value. Every later count must equal it. The first mismatch proves the usage is uneven, so the function returns at once. If the table is empty, `expected` stays `null` and the loop never runs, so the answer is `true`.

**Dry run:** `text = 'aab'`. The table is `a=2, b=1`.

| Step | count | `expected` before | action | `expected` after |
|---|---|---|---|---|
| 1 | 2 | `null` | store the reference | 2 |
| 2 | 1 | 2 | 1 differs from 2, return `false` | 2 |

**Time complexity:** O(n + k), which is O(n), for n letters and k different letters.

**Space complexity:** O(k) auxiliary.

**Edge cases:** An empty text returns `true`. A text with one different letter, such as `'aaaa'`, returns `true` because there is only one count.

**Additional test:** `hasEqualUsage('aaabbbcc')` is `false` (also asserted above): the counts are 3, 3, 2.

### Solution 17: Pairs of Socks

```js
const assert = require('node:assert/strict');

function countSockPairs(socks) {
  const counts = new Map();
  for (const colour of socks) {
    counts.set(colour, (counts.get(colour) ?? 0) + 1);
  }

  let pairs = 0;
  for (const count of counts.values()) {
    pairs += Math.floor(count / 2);
  }
  return pairs;
}

assert.equal(countSockPairs(['red', 'blue', 'red', 'red', 'blue', 'green']), 2);
assert.equal(countSockPairs([]), 0);
assert.equal(countSockPairs(['a', 'a', 'a', 'a']), 2);
assert.equal(countSockPairs(['x']), 0);
assert.equal(countSockPairs(['p', 'q', 'p', 'q', 'p']), 2); // additional test
console.log('Solution 17: all tests passed');
```

**Approach:** Socks of different colours never pair, so each colour is independent. `c` socks of one colour make `Math.floor(c / 2)` pairs, because each pair uses two and a leftover odd sock has no partner. Adding these up over all colours gives the answer.

**Dry run:** `socks = ['red', 'blue', 'red', 'red', 'blue', 'green']`. The table is `red=3, blue=2, green=1`.

| Step | colour | count | `Math.floor(count / 2)` | pairs after |
|---|---|---|---|---|
| 1 | red | 3 | 1 | 1 |
| 2 | blue | 2 | 1 | 2 |
| 3 | green | 1 | 0 | 2 |

**Time complexity:** O(n) for n socks (the loop over colours adds at most O(k), and k is at most n).

**Space complexity:** O(k) auxiliary, where k is the number of different colours.

**Edge cases:** No socks gives 0. One sock gives 0. Four of one colour give 2.

**Additional test:** `countSockPairs(['p', 'q', 'p', 'q', 'p'])` is `2` (also asserted above): three `p` give one pair, two `q` give one pair.

### Solution 18: Do Two Tables Match

```js
const assert = require('node:assert/strict');

function haveSameTable(first, second) {
  if (first.size !== second.size) {
    return false;
  }
  for (const [key, count] of first) {
    if (second.get(key) !== count) {
      return false;
    }
  }
  return true;
}

assert.equal(haveSameTable(new Map([['a', 1], ['b', 2]]), new Map([['b', 2], ['a', 1]])), true);
assert.equal(haveSameTable(new Map([['a', 1]]), new Map([['a', 1], ['b', 1]])), false);
assert.equal(haveSameTable(new Map(), new Map()), true);
assert.equal(haveSameTable(new Map([['a', 1]]), new Map([['a', 2]])), false); // additional test
assert.equal(haveSameTable(new Map([['a', 1]]), new Map([['b', 1]])), false);
console.log('Solution 18: all tests passed');
```

**Approach:** Equal tables have the same number of entries and, for every key of one, the same count in the other. Checking `size` first rules out extra keys in `second`. Checking each entry of `first` against `second.get(key)` rules out missing keys (the lookup gives `undefined`, which is not a count) and different counts. Together the two checks prove equality in both directions.

**Dry run:** `first = Map { 'a' => 1 }` and `second = Map { 'b' => 1 }`. The sizes match, so the entries are compared.

| Step | check | result |
|---|---|---|
| 1 | `first.size !== second.size` (1 and 1) | false, so go on |
| 2 | entry `a=1`: `second.get('a')` | `undefined` |
| 3 | `undefined !== 1` | true, return `false` |

**Time complexity:** O(k), where k is the number of entries in `first`.

**Space complexity:** O(1) auxiliary. No new table is built.

**Edge cases:** Two empty Maps match. The entry order is irrelevant. Without the size check, `{a: 1}` would match `{a: 1, b: 1}`.

**Additional test:** `haveSameTable(new Map([['a', 1]]), new Map([['a', 2]]))` is `false` (also asserted above).

### Solution 19: Merge Two Tallies

```js
const assert = require('node:assert/strict');

function mergeCountTables(first, second) {
  const merged = {};
  for (const [item, count] of Object.entries(first)) {
    merged[item] = count;
  }
  for (const [item, count] of Object.entries(second)) {
    if (Object.hasOwn(merged, item)) {
      merged[item] += count;
    } else {
      merged[item] = count;
    }
  }
  return merged;
}

assert.deepEqual(mergeCountTables({ a: 1, b: 2 }, { b: 1, c: 3 }), { a: 1, b: 3, c: 3 });
assert.deepEqual(mergeCountTables({}, {}), {});
assert.deepEqual(mergeCountTables({ a: 2 }, {}), { a: 2 });

const left = { x: 1 };
const right = { x: 4 };
assert.deepEqual(mergeCountTables(left, right), { x: 5 }); // additional test
assert.deepEqual(left, { x: 1 }); // the inputs are unchanged
assert.deepEqual(right, { x: 4 });
console.log('Solution 19: all tests passed');
```

**Approach:** The result starts empty, so neither input is touched. The first loop copies the first table. The second loop adds each count of the second table, either onto an existing entry or as a new one. This is the usual counting step with `count` added instead of 1.

**Dry run:** `first = { a: 1, b: 2 }`, `second = { b: 1, c: 3 }`.

| Step | source | item | action | merged after |
|---|---|---|---|---|
| 1 | first | a | copy 1 | a=1 |
| 2 | first | b | copy 2 | a=1, b=2 |
| 3 | second | b | row exists, add 1 | a=1, b=3 |
| 4 | second | c | new, store 3 | a=1, b=3, c=3 |

**Time complexity:** O(f + s), where f and s are the numbers of keys in the two tables.

**Space complexity:** O(f + s) auxiliary for the new object, which is also the output.

**Edge cases:** Two empty objects give `{}`. If one object is empty, the result is a copy of the other. The inputs must be checked after the call to prove they were not changed.

**Additional test:** merging `{ x: 1 }` and `{ x: 4 }` gives `{ x: 5 }`, and both inputs keep their old values (also asserted above).

### Solution 20: Rebuild the Text

```js
const assert = require('node:assert/strict');

function rebuildFromCounts(table) {
  let text = '';
  for (const letter of Object.keys(table).sort()) {
    for (let copy = 0; copy < table[letter]; copy += 1) {
      text = text + letter;
    }
  }
  return text;
}

assert.equal(rebuildFromCounts({ b: 2, a: 1 }), 'abb');
assert.equal(rebuildFromCounts({}), '');
assert.equal(rebuildFromCounts({ z: 3 }), 'zzz');
assert.equal(rebuildFromCounts({ a: 0, b: 1 }), 'b'); // additional test: a zero count adds nothing
console.log('Solution 20: all tests passed');
```

**Approach:** Sorting the keys fixes the order of the letters. For each letter, an inner loop runs `count` times and adds the letter to the text. A count of 0 makes the inner loop run zero times, so nothing is added. The result is a text with exactly the table's letter counts, though not the original order.

**Dry run:** `table = { b: 2, a: 1 }`. Sorted keys: `['a', 'b']`.

| Step | letter | inner loop runs | text after |
|---|---|---|---|
| 1 | a | 1 time | `'a'` |
| 2 | b | 2 times | `'abb'` |

**Time complexity:** O(k log k + n), where k is the number of keys (for sorting) and n is the sum of all counts (the length of the result).

**Space complexity:** O(n) for the result string, which is the output, plus O(k) for the sorted key list.

**Edge cases:** An empty table gives `''`. A zero count is skipped. Rebuilding the table of `'banana'` gives `'aaabnn'`, a rearrangement and not the original.

**Additional test:** `rebuildFromCounts({ a: 0, b: 1 })` is `'b'` (also asserted above).

### Solution 21: Majority Element

```js
const assert = require('node:assert/strict');

function findMajorityElement(numbers) {
  const counts = new Map();
  for (const number of numbers) {
    counts.set(number, (counts.get(number) ?? 0) + 1);
  }

  for (const [number, count] of counts) {
    if (count * 2 > numbers.length) {
      return number;
    }
  }
  return null;
}

assert.equal(findMajorityElement([3, 3, 4, 3, 2, 3]), 3);
assert.equal(findMajorityElement([1, 1, 2, 2]), null);
assert.equal(findMajorityElement([]), null);
assert.equal(findMajorityElement([5]), 5);
assert.equal(findMajorityElement([2, 2, 1, 1, 1]), 1); // additional test
console.log('Solution 21: all tests passed');
```

**Approach:** After counting, a value is the majority when its count is more than half the length. Writing the test as `count * 2 > length` avoids a fraction such as `2.5`. Because "more than half" is strict, a value with exactly half of the items (as in `[1, 1, 2, 2]`) is not a majority. At most one value can pass, since two values with more than half each would need more items than exist.

**Dry run:** `numbers = [2, 2, 1, 1, 1]`, length 5. The table is `2=2, 1=3`.

| Step | number | count | `count * 2` | `> 5`? | action |
|---|---|---|---|---|---|
| 1 | 2 | 2 | 4 | no | go on |
| 2 | 1 | 3 | 6 | yes | return 1 |

**Time complexity:** O(n) for n numbers.

**Space complexity:** O(k) auxiliary, where k is the number of different values.

**Edge cases:** An empty array returns `null`. One element is its own majority (1 * 2 > 1). A tie of exactly half returns `null`.

**Additional test:** `findMajorityElement([2, 2, 1, 1, 1])` is `1` (also asserted above).

### Solution 22: Paid Orders per Customer

```js
const assert = require('node:assert/strict');

function countPaidOrdersPerCustomer(orders) {
  const counts = new Map();
  for (const order of orders) {
    if (!order.paid) {
      continue;
    }
    counts.set(order.customer, (counts.get(order.customer) ?? 0) + 1);
  }
  return counts;
}

const sample = [
  { customer: 'ana', paid: true },
  { customer: 'bob', paid: false },
  { customer: 'ana', paid: true },
  { customer: 'cy', paid: true },
];
assert.deepEqual(countPaidOrdersPerCustomer(sample), new Map([['ana', 2], ['cy', 1]]));
assert.equal(countPaidOrdersPerCustomer([{ customer: 'bob', paid: false }]).size, 0);
assert.equal(countPaidOrdersPerCustomer([]).size, 0);
assert.deepEqual( // additional test: an awkward name is safe in a Map
  countPaidOrdersPerCustomer([{ customer: 'constructor', paid: true }]),
  new Map([['constructor', 1]]),
);
console.log('Solution 22: all tests passed');
```

**Approach:** The condition is checked **before** the table is touched, so unpaid orders never create an entry. That is why `bob` does not appear. The key is a field of the order (`order.customer`). A Map keeps the table safe for any customer name.

**Dry run:** the four orders in `sample`.

| Step | order | paid? | action | table after |
|---|---|---|---|---|
| 1 | ana, true | yes | add 1 | ana=1 |
| 2 | bob, false | no | skip | ana=1 |
| 3 | ana, true | yes | add 1 | ana=2 |
| 4 | cy, true | yes | add 1 | ana=2, cy=1 |

**Time complexity:** O(n) for n orders.

**Space complexity:** O(k) auxiliary, where k is the number of customers with at least one paid order.

**Edge cases:** No orders, or no paid orders, gives an empty Map. A customer whose orders are all unpaid is absent, not present with 0.

**Additional test:** a customer named `constructor` gets a normal entry (also asserted above). A plain object would have broken here.

### Solution 23: Count Good Pairs

```js
const assert = require('node:assert/strict');

function countGoodPairs(numbers) {
  const counts = new Map();
  for (const number of numbers) {
    counts.set(number, (counts.get(number) ?? 0) + 1);
  }

  let pairs = 0;
  for (const count of counts.values()) {
    pairs += (count * (count - 1)) / 2;
  }
  return pairs;
}

assert.equal(countGoodPairs([1, 2, 3, 1, 1, 3]), 4);
assert.equal(countGoodPairs([1, 1, 1, 1]), 6);
assert.equal(countGoodPairs([1, 2, 3]), 0);
assert.equal(countGoodPairs([]), 0);
assert.equal(countGoodPairs([5, 5]), 1); // additional test
console.log('Solution 23: all tests passed');
```

**Approach:** Pairs only form between equal values, so each value is independent. A value that appears `c` times has `c` items, each of which pairs with the `c - 1` others. That counts every pair twice (once from each side), so the number of pairs is `c * (c - 1) / 2`. The product `c * (c - 1)` is always even, so the division never leaves a fraction.

**Dry run:** `numbers = [1, 2, 3, 1, 1, 3]`. The table is `1=3, 2=1, 3=2`.

| Step | value | count | `count * (count - 1) / 2` | pairs after |
|---|---|---|---|---|
| 1 | 1 | 3 | 3 | 3 |
| 2 | 2 | 1 | 0 | 3 |
| 3 | 3 | 2 | 1 | 4 |

**Time complexity:** O(n) for n numbers.

**Space complexity:** O(k) auxiliary, where k is the number of different values.

**Edge cases:** A value that appears once adds 0. An empty array gives 0. Four equal values give 6.

**Additional test:** `countGoodPairs([5, 5])` is `1` (also asserted above).

#### Improved approach: compare with the nested-loop version

The Phase 2 way to count pairs is two loops, with the second loop starting after the first. It checks every pair of positions.

```js
const assert = require('node:assert/strict');

function countGoodPairsSlowly(numbers) {
  let pairs = 0;
  for (let first = 0; first < numbers.length; first += 1) {
    for (let second = first + 1; second < numbers.length; second += 1) {
      if (numbers[first] === numbers[second]) {
        pairs += 1;
      }
    }
  }
  return pairs;
}

assert.equal(countGoodPairsSlowly([1, 2, 3, 1, 1, 3]), 4);
assert.equal(countGoodPairsSlowly([1, 1, 1, 1]), 6);
assert.equal(countGoodPairsSlowly([]), 0);
console.log('Slower approach: all tests passed');
```

**Trade-offs:** Both give the same answers. The loops check about `n * (n - 1) / 2` pairs of positions: 499,500 comparisons for 1,000 numbers. The table reads each number once, about 1,000 steps, at the cost of O(k) extra memory. The slow version is still useful as a trusted check when you test the fast one on small inputs.

### Solution 24: Loose Anagram

```js
const assert = require('node:assert/strict');

function isLooseAnagram(first, second) {
  const balance = new Map();

  for (const character of first) {
    if (character === ' ') {
      continue;
    }
    const letter = character.toLowerCase();
    balance.set(letter, (balance.get(letter) ?? 0) + 1);
  }
  for (const character of second) {
    if (character === ' ') {
      continue;
    }
    const letter = character.toLowerCase();
    balance.set(letter, (balance.get(letter) ?? 0) - 1);
  }

  for (const value of balance.values()) {
    if (value !== 0) {
      return false;
    }
  }
  return true;
}

assert.equal(isLooseAnagram('Dormitory', 'dirty room'), true);
assert.equal(isLooseAnagram('abc', 'abd'), false);
assert.equal(isLooseAnagram('  ', ''), true);
assert.equal(isLooseAnagram('Astronomer', 'Moon starer'), true);
assert.equal(isLooseAnagram('aab', 'ab'), false); // additional test
console.log('Solution 24: all tests passed');
```

**Approach:** One table keeps a running **balance** for each letter: up for the first phrase, down for the second. If the phrases have the same letters the same number of times, every balance returns to 0. Any non-zero balance means one phrase has more of that letter. Case and spaces are normalised before the table is touched. No length check is needed, because a longer phrase leaves some balance above 0.

**Dry run:** `first = 'Tea'`, `second = 'Eat '`.

| Step | phrase | character | key | balance after |
|---|---|---|---|---|
| 1 | first | T | t | t=1 |
| 2 | first | e | e | t=1, e=1 |
| 3 | first | a | a | t=1, e=1, a=1 |
| 4 | second | E | e | t=1, e=0, a=1 |
| 5 | second | a | a | t=1, e=0, a=0 |
| 6 | second | t | t | t=0, e=0, a=0 |
| 7 | second | (space) | skipped | t=0, e=0, a=0 |

All balances are 0, so the result is `true`.

**Time complexity:** O(m + n) for the two phrase lengths, plus O(k) to check the balances.

**Space complexity:** O(k) auxiliary, where k is the number of different letters.

**Edge cases:** Two phrases with no letters return `true`. Capital letters match small letters. A phrase with an extra letter leaves one balance at 1 or -1.

**Additional test:** `isLooseAnagram('aab', 'ab')` is `false` (also asserted above): the balance of `a` ends at 1.

### Solution 25: Palindrome by Rearranging

```js
const assert = require('node:assert/strict');

function canMakePalindrome(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  let oddCounts = 0;
  for (const count of counts.values()) {
    if (count % 2 === 1) {
      oddCounts += 1;
    }
  }
  return oddCounts <= 1;
}

assert.equal(canMakePalindrome('carerac'), true);
assert.equal(canMakePalindrome('abc'), false);
assert.equal(canMakePalindrome(''), true);
assert.equal(canMakePalindrome('a'), true);
assert.equal(canMakePalindrome('aabbc'), true); // additional test
console.log('Solution 25: all tests passed');
```

**Approach:** In a palindrome the left half mirrors the right half. Every letter therefore comes in pairs, except that a text of odd length has a single middle position that can hold one unpaired letter. A letter with an even count pairs up perfectly. A letter with an odd count leaves one letter over. So the rearrangement exists exactly when at most one letter has an odd count.

**Dry run:** `text = 'carerac'`. The table is `c=2, a=2, r=2, e=1`.

| Step | letter | count | odd? | oddCounts after |
|---|---|---|---|---|
| 1 | c | 2 | no | 0 |
| 2 | a | 2 | no | 0 |
| 3 | r | 2 | no | 0 |
| 4 | e | 1 | yes | 1 |

The result is `1 <= 1`, which is `true`.

**Time complexity:** O(n) for n letters.

**Space complexity:** O(k) auxiliary, where k is the number of different letters.

**Edge cases:** The empty text has no odd counts and returns `true`. A single letter returns `true`. For an even length the number of odd counts is always even, so "at most one" then means none.

**Additional test:** `canMakePalindrome('aabbc')` is `true` (also asserted above): `abcba` is one palindrome.

### Solution 26: The Added Letter

```js
const assert = require('node:assert/strict');

function findAddedLetter(original, shuffled) {
  const stock = new Map();
  for (const letter of original) {
    stock.set(letter, (stock.get(letter) ?? 0) + 1);
  }

  for (const letter of shuffled) {
    const remaining = stock.get(letter) ?? 0;
    if (remaining === 0) {
      return letter;
    }
    stock.set(letter, remaining - 1);
  }
  return null;
}

assert.equal(findAddedLetter('abcd', 'abcde'), 'e');
assert.equal(findAddedLetter('aab', 'abaa'), 'a');
assert.equal(findAddedLetter('', 'x'), 'x');
assert.equal(findAddedLetter('xyz', 'zyxy'), 'y'); // additional test
console.log('Solution 26: all tests passed');
```

**Approach:** `shuffled` has every letter of `original` plus one more. Taking letters out of the stock while walking through `shuffled`, all the original letters find a partner, and the extra letter is the one that finds the stock of its kind already empty. This works even when the extra letter repeats a letter already in `original`. The `return null` at the end is never reached for valid input.

**Dry run:** `original = 'aab'`, `shuffled = 'abaa'`. The stock is `a=2, b=1`.

| Step | letter | remaining | action | stock after |
|---|---|---|---|---|
| 1 | a | 2 | store 1 | a=1, b=1 |
| 2 | b | 1 | store 0 | a=1, b=0 |
| 3 | a | 1 | store 0 | a=0, b=0 |
| 4 | a | 0 | return `'a'` | a=0, b=0 |

**Time complexity:** O(n), where n is the length of `original` (plus one pass over `shuffled`, which is one letter longer).

**Space complexity:** O(k) auxiliary, where k is the number of different letters.

**Edge cases:** An empty `original` makes the first letter of `shuffled` the answer. A repeated letter is found by its count, not by being new.

**Additional test:** `findAddedLetter('xyz', 'zyxy')` is `'y'` (also asserted above).

### Solution 27: Unique Occurrences

```js
const assert = require('node:assert/strict');

function hasUniqueOccurrences(numbers) {
  const counts = new Map();
  for (const number of numbers) {
    counts.set(number, (counts.get(number) ?? 0) + 1);
  }

  const countsSeen = new Set();
  for (const count of counts.values()) {
    if (countsSeen.has(count)) {
      return false;
    }
    countsSeen.add(count);
  }
  return true;
}

assert.equal(hasUniqueOccurrences([1, 2, 2, 1, 1, 3]), true);
assert.equal(hasUniqueOccurrences([1, 2]), false);
assert.equal(hasUniqueOccurrences([]), true);
assert.equal(hasUniqueOccurrences([5, 5, 5]), true);
assert.equal(hasUniqueOccurrences([-3, 0, 1, -3, 1, 1]), true); // additional test
console.log('Solution 27: all tests passed');
```

**Approach:** First count the numbers. Then check the **counts** for repeats: if the same count appears for two different numbers, the Set will already hold it when the second one arrives. This is a first taste of "frequency of frequencies".

**Dry run:** `numbers = [4, 4, 6, 6, 7]`. The table is `4=2, 6=2, 7=1`.

| Step | count | `countsSeen` before | already seen? | action |
|---|---|---|---|---|
| 1 | 2 | empty | no | add 2 |
| 2 | 2 | {2} | yes | return `false` |

**Time complexity:** O(n), where n is the number of items; the second loop runs at most k times.

**Space complexity:** O(k) auxiliary for the table and the Set.

**Edge cases:** An empty array returns `true`. A single value returns `true`. The numbers themselves may be negative or zero: only their counts are compared.

**Additional test:** `hasUniqueOccurrences([-3, 0, 1, -3, 1, 1])` is `true` (also asserted above): counts 2, 1 and 3.

### Solution 28: Longest Palindrome from Letters

```js
const assert = require('node:assert/strict');

function longestPalindromeLength(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  let length = 0;
  let hasOdd = false;
  for (const count of counts.values()) {
    length += Math.floor(count / 2) * 2;
    if (count % 2 === 1) {
      hasOdd = true;
    }
  }
  return hasOdd ? length + 1 : length;
}

assert.equal(longestPalindromeLength('abccccdd'), 7);
assert.equal(longestPalindromeLength('abc'), 1);
assert.equal(longestPalindromeLength(''), 0);
assert.equal(longestPalindromeLength('aaa'), 3);
assert.equal(longestPalindromeLength('AaBb'), 1); // additional test: case matters
console.log('Solution 28: all tests passed');
```

**Approach:** Letters that sit in mirrored pairs can all be used. A letter with count `c` supplies `Math.floor(c / 2)` pairs, which is `Math.floor(c / 2) * 2` letters. If any letter has an odd count, one unpaired letter remains and can take the middle position, adding 1. The conditional expression `hasOdd ? length + 1 : length` reads "if there is a spare letter, add one".

**Dry run:** `text = 'abccccdd'`. The table is `a=1, b=1, c=4, d=2`.

| Step | letter | count | letters paired | odd? | length | hasOdd |
|---|---|---|---|---|---|---|
| start | | | | | 0 | false |
| 1 | a | 1 | 0 | yes | 0 | true |
| 2 | b | 1 | 0 | yes | 0 | true |
| 3 | c | 4 | 4 | no | 4 | true |
| 4 | d | 2 | 2 | no | 6 | true |

Finally `hasOdd` is `true`, so the result is `6 + 1 = 7`.

**Time complexity:** O(n) for n letters.

**Space complexity:** O(k) auxiliary, where k is the number of different letters.

**Edge cases:** An empty text gives 0. All letters different gives 1. A text where every count is even uses all letters, so `hasOdd` stays `false`.

**Additional test:** `longestPalindromeLength('AaBb')` is `1` (also asserted above): the four letters are all different.

### Solution 29: Least Frequent Letters

```js
const assert = require('node:assert/strict');

function leastFrequentLetters(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  let smallest = Infinity;
  for (const count of counts.values()) {
    if (count < smallest) {
      smallest = count;
    }
  }

  const tied = [];
  for (const [letter, count] of counts) {
    if (count === smallest) {
      tied.push(letter);
    }
  }
  return tied.sort();
}

assert.deepEqual(leastFrequentLetters('aabbc'), ['c']);
assert.deepEqual(leastFrequentLetters('zzaa'), ['a', 'z']);
assert.deepEqual(leastFrequentLetters(''), []);
assert.deepEqual(leastFrequentLetters('aabbcd'), ['c', 'd']); // additional test
console.log('Solution 29: all tests passed');
```

**Approach:** To collect every tied letter you must know the lowest count first, so there are two passes over the table. The first finds `smallest`, starting from `Infinity` so that any real count is smaller. The second keeps the letters whose count equals it. The final `sort()` puts the one-letter strings in alphabetical order. For an empty text no letter is collected, so the result is `[]`.

**Dry run:** `text = 'aabbcd'`. The table is `a=2, b=2, c=1, d=1`.

| Step | pass | letter | count | `smallest` after | `tied` after |
|---|---|---|---|---|---|
| 1 | minimum | a | 2 | 2 | |
| 2 | minimum | b | 2 | 2 | |
| 3 | minimum | c | 1 | 1 | |
| 4 | minimum | d | 1 | 1 | |
| 5 | collect | a | 2 | 1 | [] |
| 6 | collect | b | 2 | 1 | [] |
| 7 | collect | c | 1 | 1 | [c] |
| 8 | collect | d | 1 | 1 | [c, d] |

**Time complexity:** O(n + k log k): counting, two passes over k entries, and sorting at most k letters.

**Space complexity:** O(k) auxiliary.

**Edge cases:** An empty text returns `[]`. When every letter has the same count, every letter is returned.

**Additional test:** `leastFrequentLetters('aabbcd')` is `['c', 'd']` (also asserted above).

### Solution 30: Rank the Letters

```js
const assert = require('node:assert/strict');

function rankLettersByCount(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  const entries = Array.from(counts);
  entries.sort(function (first, second) {
    if (first[1] !== second[1]) {
      return second[1] - first[1];
    }
    if (first[0] < second[0]) {
      return -1;
    }
    if (first[0] > second[0]) {
      return 1;
    }
    return 0;
  });
  return entries;
}

assert.deepEqual(rankLettersByCount('banana'), [['a', 3], ['n', 2], ['b', 1]]);
assert.deepEqual(rankLettersByCount('zzyyx'), [['y', 2], ['z', 2], ['x', 1]]);
assert.deepEqual(rankLettersByCount(''), []);
assert.deepEqual(rankLettersByCount('q'), [['q', 1]]); // additional test
console.log('Solution 30: all tests passed');
```

**Approach:** `Array.from(counts)` turns the Map into an array of `[letter, count]` pairs, which can be sorted. The comparator receives two pairs. If their counts differ, `second[1] - first[1]` is positive when `second` has the bigger count, which puts `second` first. If the counts tie, the letters decide: a smaller letter returns -1 and goes first.

**Dry run:** the table for `'zzyyx'` is `z=2, y=2, x=1`. Some of the comparator calls the sort makes:

| Call | `first` | `second` | counts differ? | result | meaning |
|---|---|---|---|---|---|
| 1 | `['y', 2]` | `['z', 2]` | no | -1 (`'y' < 'z'`) | `y` goes before `z` |
| 2 | `['x', 1]` | `['y', 2]` | yes | `2 - 1 = 1` | `y` goes before `x` |
| 3 | `['x', 1]` | `['z', 2]` | yes | `2 - 1 = 1` | `z` goes before `x` |

The sorted result is `[['y', 2], ['z', 2], ['x', 1]]`. The exact order of the calls depends on the engine, but the comparator makes the final order the same.

**Time complexity:** O(n + k log k): n to count, then sorting k entries.

**Space complexity:** O(k) auxiliary for the table and the array of entries, which is the output.

**Edge cases:** An empty text gives `[]`. If all counts tie, the result is alphabetical.

**Additional test:** `rankLettersByCount('q')` is `[['q', 1]]` (also asserted above).

### Solution 31: Top K Frequent Numbers

```js
const assert = require('node:assert/strict');

function topKFrequentNumbers(numbers, k) {
  const counts = new Map();
  for (const number of numbers) {
    counts.set(number, (counts.get(number) ?? 0) + 1);
  }

  const entries = Array.from(counts);
  entries.sort(function (first, second) {
    if (first[1] !== second[1]) {
      return second[1] - first[1];
    }
    return first[0] - second[0];
  });

  const top = [];
  for (let index = 0; index < k && index < entries.length; index += 1) {
    top.push(entries[index][0]);
  }
  return top;
}

assert.deepEqual(topKFrequentNumbers([1, 1, 1, 2, 2, 3], 2), [1, 2]);
assert.deepEqual(topKFrequentNumbers([-1, -1, -2, -2, 0], 2), [-2, -1]);
assert.deepEqual(topKFrequentNumbers([10, 9, 2], 0), []);
assert.deepEqual(topKFrequentNumbers([4, 4, 5, 5, 6], 3), [4, 5, 6]);
assert.deepEqual(topKFrequentNumbers([], 3), []); // additional test
assert.deepEqual(topKFrequentNumbers([7], 5), [7]);
console.log('Solution 31: all tests passed');
```

**Approach:** Count, turn the table into `[number, count]` pairs and sort: a bigger count first, and on equal counts the smaller number first (`first[0] - second[0]` is negative when `first` holds the smaller number). Then take numbers from the front of the sorted pairs. The loop condition `index < k && index < entries.length` stops at `k` or when the pairs run out, whichever comes first.

**Dry run:** `numbers = [-1, -1, -2, -2, 0]`, `k = 2`. The table is `-1=2, -2=2, 0=1`.

| Step | what happens | value |
|---|---|---|
| 1 | pairs before sorting | `[[-1, 2], [-2, 2], [0, 1]]` |
| 2 | compare `[-1, 2]` and `[-2, 2]`: counts tie, `-1 - (-2) = 1` | `-2` goes first |
| 3 | pairs after sorting | `[[-2, 2], [-1, 2], [0, 1]]` |
| 4 | the loop runs for `index` 0 and 1, then `2 < 2` is false | top = `[-2, -1]` |

**Time complexity:** O(n + k log k), with n numbers and k different numbers (the sort dominates for many different values).

**Space complexity:** O(k) auxiliary for the table and the sorted pairs.

**Edge cases:** `k = 0` returns `[]`. A `k` bigger than the number of different values returns every value. An empty array returns `[]`.

**Additional test:** `topKFrequentNumbers([], 3)` is `[]` and `topKFrequentNumbers([7], 5)` is `[7]` (both asserted above).

### Solution 32: Sort Characters by Frequency

```js
const assert = require('node:assert/strict');

function sortCharactersByFrequency(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  const entries = Array.from(counts);
  entries.sort(function (first, second) {
    if (first[1] !== second[1]) {
      return second[1] - first[1];
    }
    if (first[0] < second[0]) {
      return -1;
    }
    if (first[0] > second[0]) {
      return 1;
    }
    return 0;
  });

  let result = '';
  for (const [letter, count] of entries) {
    for (let copy = 0; copy < count; copy += 1) {
      result = result + letter;
    }
  }
  return result;
}

assert.equal(sortCharactersByFrequency('tree'), 'eert');
assert.equal(sortCharactersByFrequency('cccaaa'), 'aaaccc');
assert.equal(sortCharactersByFrequency(''), '');
assert.equal(sortCharactersByFrequency('banana'), 'aaannb'); // additional test
assert.equal(sortCharactersByFrequency('a'), 'a');
console.log('Solution 32: all tests passed');
```

**Approach:** The table plus a sort gives the order of the letters, and an inner loop writes each letter as many times as its count, so copies of a letter stay together. The tie rule (alphabetical) is part of the comparator, which makes the answer unique.

**Dry run:** `text = 'tree'`. The table is `t=1, r=1, e=2`.

| Step | what happens | value |
|---|---|---|
| 1 | pairs before sorting | `[['t', 1], ['r', 1], ['e', 2]]` |
| 2 | pairs after sorting (count descending, then letter) | `[['e', 2], ['r', 1], ['t', 1]]` |
| 3 | write `e` twice | `'ee'` |
| 4 | write `r` once | `'eer'` |
| 5 | write `t` once | `'eert'` |

**Time complexity:** O(n + k log k): n to count and to write the result, k log k to sort k different letters.

**Space complexity:** O(k) auxiliary, plus O(n) for the result string, which is the output.

**Edge cases:** An empty text gives `''`. One letter returns itself. The result always has the same length as the input.

**Additional test:** `sortCharactersByFrequency('banana')` is `'aaannb'` (also asserted above).

### Solution 33: Most Common Frequency

```js
const assert = require('node:assert/strict');

function buildCountMap(items) {
  const counts = new Map();
  for (const item of items) {
    counts.set(item, (counts.get(item) ?? 0) + 1);
  }
  return counts;
}

function mostCommonFrequency(numbers) {
  const counts = buildCountMap(numbers);
  const countOfCounts = buildCountMap(counts.values());

  let bestFrequency = 0;
  let bestSharers = 0;
  for (const [frequency, sharers] of countOfCounts) {
    const moreSharers = sharers > bestSharers;
    const sameSharersLargerFrequency = sharers === bestSharers && frequency > bestFrequency;
    if (moreSharers || sameSharersLargerFrequency) {
      bestFrequency = frequency;
      bestSharers = sharers;
    }
  }
  return bestFrequency;
}

assert.equal(mostCommonFrequency([5, 5, 6, 6, 7]), 2);
assert.equal(mostCommonFrequency([9, 9, 9, 8, 8, 7]), 3);
assert.equal(mostCommonFrequency([]), 0);
assert.equal(mostCommonFrequency([1, 2, 3]), 1);
assert.equal(mostCommonFrequency([1, 1, 2, 3, 4]), 1); // additional test
console.log('Solution 33: all tests passed');
```

**Approach:** The first table maps each number to its count. The second maps each **count** to how many numbers have it. In that second table, the key is a frequency and the value is the number of sharers. The scan keeps the frequency with the most sharers, and on a tie prefers the larger frequency.

**Dry run:** `numbers = [5, 5, 6, 6, 7]`. The first table is `5=2, 6=2, 7=1`, so `countOfCounts` is `2=2, 1=1`.

| Step | frequency | sharers | better? | bestFrequency | bestSharers |
|---|---|---|---|---|---|
| start | | | | 0 | 0 |
| 1 | 2 | 2 | yes (2 > 0) | 2 | 2 |
| 2 | 1 | 1 | no (1 < 2, and not tied) | 2 | 2 |

**Time complexity:** O(n) for n numbers (the second table has at most k entries).

**Space complexity:** O(k) auxiliary for the two tables.

**Edge cases:** An empty array has no entries, so the answer stays 0. When every number is different, the answer is 1.

**Additional test:** `mostCommonFrequency([1, 1, 2, 3, 4])` is `1` (also asserted above): three numbers share the count 1.

### Solution 34: Changes to Make an Anagram

```js
const assert = require('node:assert/strict');

function minChangesToAnagram(first, second) {
  const stock = new Map();
  for (const letter of second) {
    stock.set(letter, (stock.get(letter) ?? 0) + 1);
  }

  let changes = 0;
  for (const letter of first) {
    const remaining = stock.get(letter) ?? 0;
    if (remaining > 0) {
      stock.set(letter, remaining - 1);
    } else {
      changes += 1;
    }
  }
  return changes;
}

assert.equal(minChangesToAnagram('aaab', 'bbba'), 2);
assert.equal(minChangesToAnagram('anagram', 'mangaar'), 0);
assert.equal(minChangesToAnagram('abc', 'bcd'), 1);
assert.equal(minChangesToAnagram('', ''), 0);
assert.equal(minChangesToAnagram('xxyy', 'aabb'), 4); // additional test
console.log('Solution 34: all tests passed');
```

**Approach:** A letter of `first` that has a partner in `second` can stay as it is. A letter with no partner must be changed into one of the letters `second` still needs, and because the lengths are equal there is always exactly one such letter left for each unmatched letter. So the minimum number of changes equals the number of unmatched letters of `first`, which is the number of times the stock was empty.

**Dry run:** `first = 'aaab'`, `second = 'bbba'`. The stock is `b=3, a=1`.

| Step | letter of `first` | remaining | action | changes |
|---|---|---|---|---|
| 1 | a | 1 | match, store 0 | 0 |
| 2 | a | 0 | no partner | 1 |
| 3 | a | 0 | no partner | 2 |
| 4 | b | 3 | match, store 2 | 2 |

**Time complexity:** O(n) for the common length n.

**Space complexity:** O(k) auxiliary, where k is the number of different letters in `second`.

**Edge cases:** Two empty strings give 0. Two anagrams give 0. Two strings with no letter in common need `n` changes.

**Additional test:** `minChangesToAnagram('xxyy', 'aabb')` is `4` (also asserted above).

### Solution 35: How Many Copies Can You Spell

```js
const assert = require('node:assert/strict');

function buildCountMap(items) {
  const counts = new Map();
  for (const item of items) {
    counts.set(item, (counts.get(item) ?? 0) + 1);
  }
  return counts;
}

function howManyCopies(word, letters) {
  const needed = buildCountMap(word);
  const stock = buildCountMap(letters);

  let copies = Infinity;
  for (const [letter, need] of needed) {
    const possible = Math.floor((stock.get(letter) ?? 0) / need);
    if (possible < copies) {
      copies = possible;
    }
  }
  return copies;
}

assert.equal(howManyCopies('ab', 'aabbb'), 2);
assert.equal(howManyCopies('balloon', 'loonbalxballoon'), 2);
assert.equal(howManyCopies('x', ''), 0);
assert.equal(howManyCopies('balloon', 'nlaebolko'), 1); // additional test
assert.equal(howManyCopies('aa', 'aaaaa'), 2);
console.log('Solution 35: all tests passed');
```

**Approach:** One copy of the word needs `need` tiles of each letter, so a letter with `stock` tiles allows `Math.floor(stock / need)` copies. All letters are needed at once, so the answer is limited by the scarcest letter: the **minimum** over the letters of the word. Starting from `Infinity` means the first real number replaces it, and the word is non-empty, so at least one letter is examined. A missing letter reads as 0 tiles and gives 0 copies.

**Dry run:** `word = 'balloon'`, `letters = 'loonbalxballoon'`. The need table is `b=1, a=1, l=2, o=2, n=1`. The stock holds `b=2, a=2, l=4, o=4, n=2, x=1`.

| Step | letter | need | stock | `Math.floor(stock / need)` | copies after |
|---|---|---|---|---|---|
| start | | | | | Infinity |
| 1 | b | 1 | 2 | 2 | 2 |
| 2 | a | 1 | 2 | 2 | 2 |
| 3 | l | 2 | 4 | 2 | 2 |
| 4 | o | 2 | 4 | 2 | 2 |
| 5 | n | 1 | 2 | 2 | 2 |

**Time complexity:** O(w + m), where w is the length of the word and m the number of tiles.

**Space complexity:** O(k) auxiliary, where k is the number of different letters in the two strings.

**Edge cases:** No tiles gives 0. A tile that the word does not use is ignored (the `x`). A single scarce letter, such as one `l` for `balloon`, gives 0 copies.

**Additional test:** `howManyCopies('balloon', 'nlaebolko')` is `1` (also asserted above): the tiles hold one each of `b, a, n`, two `l` and two `o`, which allows exactly one copy.

### Solution 36: Intersection with Repeats

```js
const assert = require('node:assert/strict');

function intersectWithRepeats(first, second) {
  const stock = new Map();
  for (const value of second) {
    stock.set(value, (stock.get(value) ?? 0) + 1);
  }

  const common = [];
  for (const value of first) {
    const remaining = stock.get(value) ?? 0;
    if (remaining > 0) {
      common.push(value);
      stock.set(value, remaining - 1);
    }
  }
  return common;
}

assert.deepEqual(intersectWithRepeats([1, 2, 2, 1], [2, 2]), [2, 2]);
assert.deepEqual(intersectWithRepeats([4, 9, 5], [9, 4, 9, 8, 4]), [4, 9]);
assert.deepEqual(intersectWithRepeats([1, 2, 3], [4]), []);
assert.deepEqual(intersectWithRepeats([], [1]), []);
assert.deepEqual(intersectWithRepeats([7, 7, 7], [7, 7]), [7, 7]); // additional test
console.log('Solution 36: all tests passed');
```

**Approach:** `second` becomes a stock. Walking through `first` in order, a value is kept when the stock can still supply it, and the stock goes down by one. That keeps each value at most as many times as `second` holds it and at most as many times as `first` holds it: the smaller of the two counts. The output order follows `first`, because that is the array we walk.

**Dry run:** `first = [4, 9, 5]`, `second = [9, 4, 9, 8, 4]`. The stock is `9=2, 4=2, 8=1`.

| Step | value of `first` | remaining | action | common after |
|---|---|---|---|---|
| 1 | 4 | 2 | keep, store 1 | [4] |
| 2 | 9 | 2 | keep, store 1 | [4, 9] |
| 3 | 5 | 0 (missing) | skip | [4, 9] |

**Time complexity:** O(m + n) for the two array lengths m and n.

**Space complexity:** O(k) auxiliary for the stock, where k is the number of different values in `second`; the answer array is the output.

**Edge cases:** An empty `first` returns `[]`. An empty `second` returns `[]`. The input arrays are not changed.

**Additional test:** `intersectWithRepeats([7, 7, 7], [7, 7])` is `[7, 7]` (also asserted above).

### Solution 37: Elements Above a Third

```js
const assert = require('node:assert/strict');

function findMajorityThird(numbers) {
  const counts = new Map();
  for (const number of numbers) {
    counts.set(number, (counts.get(number) ?? 0) + 1);
  }

  const limit = Math.floor(numbers.length / 3);
  const frequent = [];
  for (const [number, count] of counts) {
    if (count > limit) {
      frequent.push(number);
    }
  }
  return frequent.sort((a, b) => a - b);
}

assert.deepEqual(findMajorityThird([3, 2, 3]), [3]);
assert.deepEqual(findMajorityThird([1, 1, 1, 3, 3, 2, 2, 2]), [1, 2]);
assert.deepEqual(findMajorityThird([]), []);
assert.deepEqual(findMajorityThird([1, 2]), [1, 2]);
assert.deepEqual(findMajorityThird([3, 3, 3, 1, 1, 1, 2]), [1, 3]); // additional test: sorting matters
console.log('Solution 37: all tests passed');
```

**Approach:** Count, compute the limit `Math.floor(n / 3)`, and keep every number whose count is strictly above it. Two values above a third is possible, but three is not (they would need more than the whole array). The table lists numbers in first-seen order, so the answer is sorted with a numeric comparator at the end.

**Dry run:** `numbers = [3, 3, 3, 1, 1, 1, 2]`. The length is 7, so `limit = 2`. The table is `3=3, 1=3, 2=1`.

| Step | number | count | count > 2? | frequent after |
|---|---|---|---|---|
| 1 | 3 | 3 | yes | [3] |
| 2 | 1 | 3 | yes | [3, 1] |
| 3 | 2 | 1 | no | [3, 1] |

After the sort `(a, b) => a - b` the answer is `[1, 3]`.

**Time complexity:** O(n + k log k), where the sort handles at most two values, so effectively O(n).

**Space complexity:** O(k) auxiliary for the table.

**Edge cases:** An empty array has limit 0 and no entries, so the answer is `[]`. For `[1, 2]` the limit is 0, so every value with a count above 0 qualifies.

**Additional test:** `findMajorityThird([3, 3, 3, 1, 1, 1, 2])` is `[1, 3]` (also asserted above).

### Solution 38: Players With Few Losses

```js
const assert = require('node:assert/strict');

function playersWithFewLosses(matches) {
  const losses = new Map();
  for (const [winner, loser] of matches) {
    if (!losses.has(winner)) {
      losses.set(winner, 0);
    }
    losses.set(loser, (losses.get(loser) ?? 0) + 1);
  }

  const neverLost = [];
  const lostOnce = [];
  for (const [player, lossCount] of losses) {
    if (lossCount === 0) {
      neverLost.push(player);
    } else if (lossCount === 1) {
      lostOnce.push(player);
    }
  }
  neverLost.sort((a, b) => a - b);
  lostOnce.sort((a, b) => a - b);
  return [neverLost, lostOnce];
}

const matches = [[1, 3], [2, 3], [3, 6], [5, 6], [5, 7], [4, 5], [4, 8], [4, 9], [10, 4], [10, 9]];
assert.deepEqual(playersWithFewLosses(matches), [[1, 2, 10], [4, 5, 7, 8]]);
assert.deepEqual(playersWithFewLosses([[1, 3], [2, 3], [3, 6]]), [[1, 2], [6]]);
assert.deepEqual(playersWithFewLosses([]), [[], []]);
assert.deepEqual(playersWithFewLosses([[1, 2], [1, 2]]), [[1], []]); // additional test
console.log('Solution 38: all tests passed');
```

**Approach:** The table counts **losses**, and every player who appears must be in it. A pure winner is never a loser, so the code gives each winner an entry with 0 (only when the winner is new, so an existing count is not erased). Each loser gets 1 added. After the matches, entries with 0 are the players who never lost and entries with 1 lost exactly once.

**Dry run:** `matches = [[1, 3], [2, 3], [3, 6]]`.

| Step | match | action on winner | action on loser | table after |
|---|---|---|---|---|
| 1 | [1, 3] | 1 is new, store 0 | 3 gets 1 | 1=0, 3=1 |
| 2 | [2, 3] | 2 is new, store 0 | 3 gets 2 | 1=0, 3=2, 2=0 |
| 3 | [3, 6] | 3 already has an entry | 6 gets 1 | 1=0, 3=2, 2=0, 6=1 |

Then `neverLost` is `[1, 2]` and `lostOnce` is `[6]`.

**Time complexity:** O(m + p log p), where m is the number of matches and p the number of players (for the sorts).

**Space complexity:** O(p) auxiliary for the table and the two lists.

**Edge cases:** No matches gives `[[], []]`. A player who lost twice or more is in neither list. A player with many wins and no loss is only in `neverLost`.

**Additional test:** `playersWithFewLosses([[1, 2], [1, 2]])` is `[[1], []]` (also asserted above): player 2 lost twice.

### Solution 39: Words Used Once in Both Lists

```js
const assert = require('node:assert/strict');

function countWordsOnceInBoth(first, second) {
  const firstCounts = new Map();
  for (const word of first) {
    firstCounts.set(word, (firstCounts.get(word) ?? 0) + 1);
  }
  const secondCounts = new Map();
  for (const word of second) {
    secondCounts.set(word, (secondCounts.get(word) ?? 0) + 1);
  }

  let total = 0;
  for (const [word, count] of firstCounts) {
    if (count === 1 && secondCounts.get(word) === 1) {
      total += 1;
    }
  }
  return total;
}

assert.equal(countWordsOnceInBoth(['leetcode', 'is', 'amazing', 'as', 'is'], ['amazing', 'leetcode', 'is']), 2);
assert.equal(countWordsOnceInBoth(['a', 'ab'], ['a', 'a', 'a', 'ab']), 1);
assert.equal(countWordsOnceInBoth([], ['a']), 0);
assert.equal(countWordsOnceInBoth(['b', 'c'], ['c', 'b']), 2); // additional test
console.log('Solution 39: all tests passed');
```

**Approach:** Build one table per list. Then look only at words of the first table with count 1, and ask the second table whether that word also has exactly 1. A word missing from the second list reads as `undefined`, which is not 1, so it is not counted.

**Dry run:** `first = ['a', 'ab']`, `second = ['a', 'a', 'a', 'ab']`. The tables are `a=1, ab=1` and `a=3, ab=1`.

| Step | word | first count | second count | both 1? | total |
|---|---|---|---|---|---|
| 1 | a | 1 | 3 | no | 0 |
| 2 | ab | 1 | 1 | yes | 1 |

**Time complexity:** O(m + n) for the two list lengths.

**Space complexity:** O(k) auxiliary for the two tables, where k is the number of different words.

**Edge cases:** An empty list gives 0. Duplicates in either list disqualify a word. The order of the lists is irrelevant.

**Additional test:** `countWordsOnceInBoth(['b', 'c'], ['c', 'b'])` is `2` (also asserted above).

### Solution 40: Can Equal Letters Be Separated

```js
const assert = require('node:assert/strict');

function canSeparateEqualNeighbours(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  let highest = 0;
  for (const count of counts.values()) {
    if (count > highest) {
      highest = count;
    }
  }
  return highest <= Math.ceil(text.length / 2);
}

assert.equal(canSeparateEqualNeighbours('aab'), true);
assert.equal(canSeparateEqualNeighbours('aaab'), false);
assert.equal(canSeparateEqualNeighbours(''), true);
assert.equal(canSeparateEqualNeighbours('aabb'), true);
assert.equal(canSeparateEqualNeighbours('aaaabb'), false); // additional test
console.log('Solution 40: all tests passed');
```

**Approach:** The most frequent letter is the hardest to place, because each pair of its copies needs at least one other letter between them. In `n` positions the most copies that can avoid touching are `Math.ceil(n / 2)`, by using positions 0, 2, 4, and so on. So a limit on the highest count is necessary. It is also enough, which is why this one comparison decides the question (the idea behind Problem 50's construction).

**Dry run:** `text = 'aaab'`, length 4.

| Step | what happens | value |
|---|---|---|
| 1 | table | `a=3, b=1` |
| 2 | highest count | 3 |
| 3 | `Math.ceil(4 / 2)` | 2 |
| 4 | `3 <= 2` | `false` |

**Time complexity:** O(n) for n letters.

**Space complexity:** O(k) auxiliary, where k is the number of different letters.

**Edge cases:** The empty text has highest count 0, and `0 <= 0` is `true`. One letter gives `1 <= 1`, which is `true`. Three equal letters give `3 <= 2`, which is `false`.

**Additional test:** `canSeparateEqualNeighbours('aaaabb')` is `false` (also asserted above): four `a` cannot fit in six positions without touching, since `Math.ceil(6 / 2) = 3`.

### Solution 41: Remove One to Equalize

```js
const assert = require('node:assert/strict');

function allPositiveCountsEqual(counts) {
  let shared = 0;
  for (const count of counts.values()) {
    if (count === 0) {
      continue;
    }
    if (shared === 0) {
      shared = count;
    } else if (count !== shared) {
      return false;
    }
  }
  return true;
}

function canEqualizeByRemovingOne(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  for (const letter of counts.keys()) {
    counts.set(letter, counts.get(letter) - 1);
    if (allPositiveCountsEqual(counts)) {
      return true;
    }
    counts.set(letter, counts.get(letter) + 1);
  }
  return false;
}

assert.equal(canEqualizeByRemovingOne('abcc'), true);
assert.equal(canEqualizeByRemovingOne('aazz'), false);
assert.equal(canEqualizeByRemovingOne('zz'), true);
assert.equal(canEqualizeByRemovingOne('bac'), true);
assert.equal(canEqualizeByRemovingOne('ddaccb'), false); // additional test
assert.equal(canEqualizeByRemovingOne('aabbcc'), false);
console.log('Solution 41: all tests passed');
```

**Approach:** There are at most 26 different letters, so every possible removal can be tried. Removing one occurrence of a letter lowers that letter's count by 1. The helper then checks whether all counts above 0 are equal: it remembers the first non-zero count in `shared` and fails on any different one. A count that dropped to 0 means that letter is gone and is skipped. If the test fails, the count is put back before the next letter is tried.

**Dry run:** `text = 'abcc'`. The table is `a=1, b=1, c=2`.

| Step | letter tried | counts after subtracting | non-zero counts equal? | action |
|---|---|---|---|---|
| 1 | a | a=0, b=1, c=2 | no (1 and 2) | add 1 back |
| 2 | b | a=1, b=0, c=2 | no (1 and 2) | add 1 back |
| 3 | c | a=1, b=1, c=1 | yes | return `true` |

**Time complexity:** O(n + k²), where n is the length of the text and k the number of different letters (at most 26). Each of the k trials scans k counts. With k at most 26 this is O(n) overall.

**Space complexity:** O(k) auxiliary.

**Edge cases:** For `'zz'` removing one `z` leaves one `z`, so `true`. When a removal makes a letter disappear (count 0), that letter is ignored.

**Additional test:** `canEqualizeByRemovingOne('ddaccb')` is `false` (also asserted above): the counts 2, 1, 2, 1 cannot be made equal by one removal.

### Solution 42: Deletions for Unique Counts

```js
const assert = require('node:assert/strict');

function minDeletionsForUniqueCounts(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  const usedCounts = new Set();
  let deletions = 0;
  for (let count of counts.values()) {
    while (count > 0 && usedCounts.has(count)) {
      count -= 1;
      deletions += 1;
    }
    if (count > 0) {
      usedCounts.add(count);
    }
  }
  return deletions;
}

assert.equal(minDeletionsForUniqueCounts('aab'), 0);
assert.equal(minDeletionsForUniqueCounts('aaabbbcc'), 2);
assert.equal(minDeletionsForUniqueCounts('abcabc'), 3);
assert.equal(minDeletionsForUniqueCounts(''), 0);
assert.equal(minDeletionsForUniqueCounts('ceabaacb'), 2); // additional test
console.log('Solution 42: all tests passed');
```

**Approach:** Only the counts matter. A `Set` remembers the counts already taken. If a letter's count is taken, deleting one copy lowers the count by one (cost 1), and we repeat until the count is free or reaches 0. A count of 0 is never added to the Set, because absent letters may all share "0". Lowering a count to the nearest free value below it is the cheapest change, so the total is the minimum.

**Dry run:** `text = 'aaabbbcc'`. The table is `a=3, b=3, c=2`.

| Step | letter | count at start | used counts | action | deletions | used after |
|---|---|---|---|---|---|---|
| 1 | a | 3 | empty | free, keep 3 | 0 | {3} |
| 2 | b | 3 | {3} | 3 is taken, lower to 2 | 1 | {3, 2} |
| 3 | c | 2 | {3, 2} | 2 is taken, lower to 1 | 2 | {3, 2, 1} |

**Time complexity:** O(n), where n is the length of the text: the `while` loop deletes one character per turn, so it runs at most n times in total, plus one pass over at most k counts.

**Space complexity:** O(k) auxiliary for the table and the Set.

**Edge cases:** An empty text gives 0. A letter can be lowered all the way to 0 (deleted completely), as in `abcabc` where the counts become 2, 1, 0 with 3 deletions.

**Additional test:** `minDeletionsForUniqueCounts('ceabaacb')` is `2` (also asserted above): the counts are 3, 2, 2, 1, and two deletions give 3, 2, 1, 0.

### Solution 43: Letters Common to All Words

```js
const assert = require('node:assert/strict');

function buildCountMap(items) {
  const counts = new Map();
  for (const item of items) {
    counts.set(item, (counts.get(item) ?? 0) + 1);
  }
  return counts;
}

function commonLettersInAllWords(words) {
  const common = buildCountMap(words[0]);
  for (let index = 1; index < words.length; index += 1) {
    const wordCounts = buildCountMap(words[index]);
    for (const [letter, count] of common) {
      common.set(letter, Math.min(count, wordCounts.get(letter) ?? 0));
    }
  }

  const letters = [];
  for (const [letter, count] of common) {
    for (let copy = 0; copy < count; copy += 1) {
      letters.push(letter);
    }
  }
  return letters.sort();
}

assert.deepEqual(commonLettersInAllWords(['bella', 'label', 'roller']), ['e', 'l', 'l']);
assert.deepEqual(commonLettersInAllWords(['cool', 'lock', 'cook']), ['c', 'o']);
assert.deepEqual(commonLettersInAllWords(['abc', 'xyz']), []);
assert.deepEqual(commonLettersInAllWords(['a']), ['a']); // additional test
console.log('Solution 43: all tests passed');
```

**Approach:** A letter can be common only as many times as the **scarcest** word allows. So `common` starts as the first word's table and, for each further word, every count is replaced by the smaller of the old count and that word's count (0 when the word lacks the letter). Counts only go down. At the end each letter is written out `count` times and the list is sorted. Changing the value of a key that already exists, while looping over the Map, is safe.

**Dry run:** `words = ['bella', 'label', 'roller']`.

| Step | word | table of the word | `common` after |
|---|---|---|---|
| start | bella | b=1, e=1, l=2, a=1 | b=1, e=1, l=2, a=1 |
| 1 | label | l=2, a=1, b=1, e=1 | b=1, e=1, l=2, a=1 |
| 2 | roller | r=2, o=1, l=2, e=1 | b=0, e=1, l=2, a=0 |

The letters written are `e` once and `l` twice, which sort to `['e', 'l', 'l']`.

**Time complexity:** O(L + w * k), where L is the total number of letters in all words, w the number of words and k the number of different letters in the first word (at most 26).

**Space complexity:** O(k) auxiliary for the running table and one word's table, plus the answer.

**Edge cases:** One word returns all its letters, sorted. Words with nothing in common return `[]`.

**Additional test:** `commonLettersInAllWords(['a'])` is `['a']` (also asserted above).

### Solution 44: Bulls and Cows

```js
const assert = require('node:assert/strict');

function bullsAndCows(secret, guess) {
  let bulls = 0;
  const unmatchedSecret = new Map();
  const unmatchedGuess = [];

  for (let index = 0; index < secret.length; index += 1) {
    if (secret[index] === guess[index]) {
      bulls += 1;
    } else {
      unmatchedSecret.set(secret[index], (unmatchedSecret.get(secret[index]) ?? 0) + 1);
      unmatchedGuess.push(guess[index]);
    }
  }

  let cows = 0;
  for (const digit of unmatchedGuess) {
    const remaining = unmatchedSecret.get(digit) ?? 0;
    if (remaining > 0) {
      cows += 1;
      unmatchedSecret.set(digit, remaining - 1);
    }
  }
  return bulls + 'A' + cows + 'B';
}

assert.equal(bullsAndCows('1807', '7810'), '1A3B');
assert.equal(bullsAndCows('1123', '0111'), '1A1B');
assert.equal(bullsAndCows('1111', '2222'), '0A0B');
assert.equal(bullsAndCows('1234', '1234'), '4A0B'); // additional test
console.log('Solution 44: all tests passed');
```

**Approach:** One pass by position finds the bulls. At the same time, the positions that are **not** bulls feed two collections: a table of the secret's digits and a list of the guess's digits. Cows come from comparing those leftovers, exactly like the ransom note: each leftover guess digit takes one matching digit from the secret's stock. Bull digits are not in the leftovers, so they are never counted twice.

**Dry run:** `secret = '1807'`, `guess = '7810'`.

| Index | secret | guess | bull? | `unmatchedSecret` after | `unmatchedGuess` after | bulls |
|---|---|---|---|---|---|---|
| 0 | 1 | 7 | no | 1=1 | [7] | 0 |
| 1 | 8 | 8 | yes | 1=1 | [7] | 1 |
| 2 | 0 | 1 | no | 1=1, 0=1 | [7, 1] | 1 |
| 3 | 7 | 0 | no | 1=1, 0=1, 7=1 | [7, 1, 0] | 1 |

Cow pass: `7` has stock 1 (cow 1), `1` has stock 1 (cow 2), `0` has stock 1 (cow 3). The result is `'1A3B'`.

**Time complexity:** O(n) for n digits.

**Space complexity:** O(n) auxiliary in the worst case for the leftover list (at most 10 entries in the table, since there are only ten digits).

**Edge cases:** All bulls leaves no leftovers (`'4A0B'`). No matches gives `'0A0B'`. A repeated digit in the guess can be a cow only as many times as the secret still holds it.

**Additional test:** `bullsAndCows('1234', '1234')` is `'4A0B'` (also asserted above).

### Solution 45: Task Scheduler Cooldown

```js
const assert = require('node:assert/strict');

function leastTimeToRunTasks(tasks, cooldown) {
  const counts = new Map();
  for (const task of tasks) {
    counts.set(task, (counts.get(task) ?? 0) + 1);
  }

  let maxCount = 0;
  for (const count of counts.values()) {
    if (count > maxCount) {
      maxCount = count;
    }
  }
  let numberWithMax = 0;
  for (const count of counts.values()) {
    if (count === maxCount) {
      numberWithMax += 1;
    }
  }

  const framedTime = (maxCount - 1) * (cooldown + 1) + numberWithMax;
  return Math.max(tasks.length, framedTime);
}

assert.equal(leastTimeToRunTasks(['A', 'A', 'A', 'B', 'B', 'B'], 2), 8);
assert.equal(leastTimeToRunTasks(['A', 'A', 'A', 'B', 'B', 'B'], 0), 6);
assert.equal(leastTimeToRunTasks([], 3), 0);
assert.equal(leastTimeToRunTasks(['A'], 5), 1);
assert.equal(leastTimeToRunTasks(['A', 'A', 'A', 'A', 'A', 'A', 'B', 'C', 'D', 'E', 'F', 'G'], 2), 16); // additional test
console.log('Solution 45: all tests passed');
```

**Approach:** The most frequent task decides the shape of the schedule. If it appears `m` times, its first `m - 1` copies each start a **frame** of `cooldown + 1` intervals (the task itself plus `cooldown` intervals for anything else), and the last copy sits at the end, shared with every other task that also appears `m` times. That is `(m - 1) * (cooldown + 1) + numberWithMax` intervals. Other tasks fill the gaps; if there are so many tasks that the gaps are full, no idle time is needed and the answer is just the number of tasks. So the answer is the larger of the two numbers. (For an empty list the framed time is negative, so the larger value is 0.)

**Dry run:** `tasks = ['A', 'A', 'A', 'B', 'B', 'B']`, `cooldown = 2`.

| Step | what is computed | value |
|---|---|---|
| 1 | table | `A=3, B=3` |
| 2 | `maxCount` | 3 |
| 3 | `numberWithMax` (A and B) | 2 |
| 4 | `framedTime = (3 - 1) * (2 + 1) + 2` | 8 |
| 5 | `Math.max(6, 8)` | 8 |

One schedule that reaches 8: `A B idle A B idle A B`.

**Time complexity:** O(n) for n tasks.

**Space complexity:** O(k) auxiliary, where k is the number of different tasks.

**Edge cases:** Cooldown 0 gives `(m - 1) + numberWithMax`, which is at most the number of tasks, so the answer is `tasks.length`. A single task needs 1 interval. An empty list needs 0.

**Additional test:** six `A` with six different other tasks and cooldown 2 take 16 intervals (also asserted above): `(6 - 1) * 3 + 1 = 16`, which is more than the 12 tasks.

### Solution 46: Minimum Rounds of Tasks

```js
const assert = require('node:assert/strict');

function minRoundsToFinish(difficulties) {
  const counts = new Map();
  for (const difficulty of difficulties) {
    counts.set(difficulty, (counts.get(difficulty) ?? 0) + 1);
  }

  let rounds = 0;
  for (const count of counts.values()) {
    if (count === 1) {
      return -1;
    }
    rounds += Math.ceil(count / 3);
  }
  return rounds;
}

assert.equal(minRoundsToFinish([2, 2, 3, 3, 2, 4, 4, 4, 4, 4]), 4);
assert.equal(minRoundsToFinish([2, 3, 3]), -1);
assert.equal(minRoundsToFinish([]), 0);
assert.equal(minRoundsToFinish([5, 5]), 1);
assert.equal(minRoundsToFinish([1, 1, 1, 1, 1, 1, 1]), 3); // additional test: 3 + 2 + 2
console.log('Solution 46: all tests passed');
```

**Approach:** Each difficulty is independent, so the answer is a sum over the counts. A count of 1 is impossible (a round needs 2 or 3). For any count `c` of 2 or more the fewest rounds is `Math.ceil(c / 3)`: take rounds of 3 as long as possible. If `c` is a multiple of 3, that is exactly `c / 3` rounds. If a remainder of 1 is left, switch one round of 3 into two rounds of 2 (a 3 and a 1 become 2 and 2). If a remainder of 2 is left, one extra round of 2 finishes it. In both cases the total is `Math.ceil(c / 3)`.

**Dry run:** `difficulties = [2, 2, 3, 3, 2, 4, 4, 4, 4, 4]`. The table is `2=3, 3=2, 4=5`.

| Step | difficulty | count | `Math.ceil(count / 3)` | rounds after |
|---|---|---|---|---|
| 1 | 2 | 3 | 1 | 1 |
| 2 | 3 | 2 | 1 | 2 |
| 3 | 4 | 5 | 2 | 4 |

**Time complexity:** O(n) for n tasks.

**Space complexity:** O(k) auxiliary, where k is the number of different difficulties.

**Edge cases:** An empty list needs 0 rounds. Any difficulty with a single task makes the whole answer `-1`, even if the rest could be done. Seven tasks of one kind need 3 rounds (3 + 2 + 2).

**Additional test:** seven equal tasks give `3` (also asserted above).

### Solution 47: Digits from Scrambled Words

```js
const assert = require('node:assert/strict');

function digitsFromScrambledWords(text) {
  const letters = new Map();
  for (const letter of text) {
    letters.set(letter, (letters.get(letter) ?? 0) + 1);
  }
  function countOf(letter) {
    return letters.get(letter) ?? 0;
  }

  const digits = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
  digits[0] = countOf('z');
  digits[2] = countOf('w');
  digits[4] = countOf('u');
  digits[6] = countOf('x');
  digits[8] = countOf('g');
  digits[1] = countOf('o') - digits[0] - digits[2] - digits[4];
  digits[3] = countOf('h') - digits[8];
  digits[5] = countOf('f') - digits[4];
  digits[7] = countOf('s') - digits[6];
  digits[9] = countOf('i') - digits[5] - digits[6] - digits[8];

  let result = '';
  for (let digit = 0; digit <= 9; digit += 1) {
    for (let copy = 0; copy < digits[digit]; copy += 1) {
      result = result + digit;
    }
  }
  return result;
}

assert.equal(digitsFromScrambledWords('owoztneoer'), '012');
assert.equal(digitsFromScrambledWords('fviefuro'), '45');
assert.equal(digitsFromScrambledWords(''), '');
assert.equal(digitsFromScrambledWords('zero'), '0');
assert.equal(digitsFromScrambledWords('eightnine'), '89'); // additional test
console.log('Solution 47: all tests passed');
```

**Approach:** Some letters belong to only one word: `z` to zero, `w` to two, `u` to four, `x` to six and `g` to eight. Their counts give the number of those digits directly. Once those are known, other letters become unique: `h` appears in three and eight, so threes are the `h` count minus the eights. `f` is in four and five, `s` in six and seven, `o` in zero, one, two and four, and `i` in five, six, eight and nine. Working in this order, each step subtracts only digits that are already known.

**Dry run:** `text = 'owoztneoer'`. The letter table is `o=3, w=1, z=1, t=1, n=1, e=2, r=1`.

| Step | digit | formula | value |
|---|---|---|---|
| 1 | 0 | count of `z` | 1 |
| 2 | 2 | count of `w` | 1 |
| 3 | 4, 6, 8 | counts of `u`, `x`, `g` | 0, 0, 0 |
| 4 | 1 | `o` (3) minus digits 0, 2, 4 (1 + 1 + 0) | 1 |
| 5 | 3, 5, 7, 9 | `h`, `f`, `s`, `i` are all 0 | 0, 0, 0, 0 |

The digits written in ascending order are `0`, `1`, `2`, so the result is `'012'`.

**Time complexity:** O(n) for n letters (the rest is a fixed number of steps over ten digits).

**Space complexity:** O(1) auxiliary: at most 26 letters and 10 digit counts.

**Edge cases:** An empty text gives `''`. The input is always a valid scramble, so no digit count is negative.

**Additional test:** `digitsFromScrambledWords('eightnine')` is `'89'` (also asserted above).

### Solution 48: First Unique in a Stream

```js
const assert = require('node:assert/strict');

function firstUniqueInStream(text) {
  const counts = new Map();
  const candidates = [];
  let head = 0;
  let answer = '';

  for (const letter of text) {
    const newCount = (counts.get(letter) ?? 0) + 1;
    counts.set(letter, newCount);
    if (newCount === 1) {
      candidates.push(letter);
    }
    while (head < candidates.length && counts.get(candidates[head]) > 1) {
      head += 1;
    }
    answer = answer + (head < candidates.length ? candidates[head] : '#');
  }
  return answer;
}

assert.equal(firstUniqueInStream('aabc'), 'a#bb');
assert.equal(firstUniqueInStream('abcab'), 'aaabc');
assert.equal(firstUniqueInStream(''), '');
assert.equal(firstUniqueInStream('aaa'), 'a##'); // additional test
assert.equal(firstUniqueInStream('abab'), 'aab#');
console.log('Solution 48: all tests passed');
```

**Approach:** `candidates` lists letters in the order they first arrived. `head` points at the oldest candidate that might still be unique. A letter that has appeared twice can never be unique again, so `head` only moves forward, past letters whose count is above 1. After handling each arriving letter, the candidate at `head` (if any) is the answer. Each letter enters `candidates` once and `head` passes it at most once, so the whole run is linear.

**Dry run:** `text = 'aabc'`.

| Step | letter | count after | `candidates` | `head` | answer so far |
|---|---|---|---|---|---|
| 1 | a | 1 | [a] | 0 | `a` |
| 2 | a | 2 | [a] | 1 (a is no longer unique) | `a#` |
| 3 | b | 1 | [a, b] | 1 | `a#b` |
| 4 | c | 1 | [a, b, c] | 1 | `a#bb` |

**Time complexity:** O(n) for n letters. The `while` loop moves `head` at most once per candidate, so its total work over the whole run is at most n steps.

**Space complexity:** O(k) auxiliary for the table and the candidate list, where k is the number of different letters.

**Edge cases:** An empty text gives `''`. A letter repeated for the whole stream gives its letter once and then `#` for the rest. The pointer never moves backwards, because a repeated letter stays repeated.

**Additional test:** `firstUniqueInStream('aaa')` is `'a##'` (also asserted above).

### Solution 49: Frequency Tracker

```js
const assert = require('node:assert/strict');

function makeFrequencyTracker() {
  const counts = new Map();
  const howManyHave = new Map();

  function changeSharers(count, change) {
    if (count === 0) {
      return;
    }
    howManyHave.set(count, (howManyHave.get(count) ?? 0) + change);
  }

  function add(number) {
    const oldCount = counts.get(number) ?? 0;
    changeSharers(oldCount, -1);
    counts.set(number, oldCount + 1);
    changeSharers(oldCount + 1, 1);
  }

  function deleteOne(number) {
    const oldCount = counts.get(number) ?? 0;
    if (oldCount === 0) {
      return;
    }
    changeSharers(oldCount, -1);
    counts.set(number, oldCount - 1);
    changeSharers(oldCount - 1, 1);
  }

  function hasFrequency(frequency) {
    return (howManyHave.get(frequency) ?? 0) > 0;
  }

  return { add, deleteOne, hasFrequency };
}

const tracker = makeFrequencyTracker();
tracker.add(3);
tracker.add(3);
assert.equal(tracker.hasFrequency(2), true);
tracker.deleteOne(3);
assert.equal(tracker.hasFrequency(2), false);
assert.equal(tracker.hasFrequency(1), true);
tracker.deleteOne(9); // a number that was never added changes nothing
assert.equal(tracker.hasFrequency(0), false);
tracker.add(5);
tracker.deleteOne(3);
assert.equal(tracker.hasFrequency(1), true); // additional test: 5 still has frequency 1
tracker.deleteOne(5);
assert.equal(tracker.hasFrequency(1), false);
console.log('Solution 49: all tests passed');
```

**Approach:** Two tables are kept in step. `counts` maps a number to its count. `howManyHave` maps a count to how many numbers currently have it, so `hasFrequency` is one lookup and never loops over the numbers. Every change from `oldCount` to a new count removes one number from the group of `oldCount` and adds it to the group of the new count. The count 0 is ignored in `howManyHave`, which makes `hasFrequency(0)` always `false`. The three inner functions remember the two tables because they were created inside `makeFrequencyTracker` (a closure), so no `class` is needed.

**Dry run:** the first calls of the test.

| Step | call | `counts` after | `howManyHave` after |
|---|---|---|---|
| 1 | `add(3)` | 3=1 | 1=1 |
| 2 | `add(3)` | 3=2 | 1=0, 2=1 |
| 3 | `hasFrequency(2)` | | `2` has 1 sharer, so `true` |
| 4 | `deleteOne(3)` | 3=1 | 2=0, 1=1 |
| 5 | `hasFrequency(2)` | | `2` has 0 sharers, so `false` |

**Time complexity:** O(1) on average for each call, because each call does a fixed number of lookups and updates.

**Space complexity:** O(k) total, where k is the number of different numbers ever added (the second table has at most k entries).

**Edge cases:** Deleting a number that was never added, or whose count is already 0, does nothing. `hasFrequency(0)` is `false`. A group that becomes empty keeps the value 0, which still answers `false`.

**Additional test:** after `add(5)` and `deleteOne(3)` the frequency 1 is still held by 5 (also asserted above), and it disappears only after `deleteOne(5)`.

### Solution 50: Rearrange Without Neighbours

```js
const assert = require('node:assert/strict');

function rearrangeNoAdjacent(text) {
  const counts = new Map();
  for (const letter of text) {
    counts.set(letter, (counts.get(letter) ?? 0) + 1);
  }

  let highest = 0;
  for (const count of counts.values()) {
    if (count > highest) {
      highest = count;
    }
  }
  if (highest > Math.ceil(text.length / 2)) {
    return '';
  }

  const entries = Array.from(counts);
  entries.sort(function (first, second) {
    if (first[1] !== second[1]) {
      return second[1] - first[1];
    }
    if (first[0] < second[0]) {
      return -1;
    }
    if (first[0] > second[0]) {
      return 1;
    }
    return 0;
  });

  const slots = [];
  for (let index = 0; index < text.length; index += 1) {
    slots.push('');
  }
  let position = 0;
  for (const [letter, count] of entries) {
    for (let copy = 0; copy < count; copy += 1) {
      slots[position] = letter;
      position += 2;
      if (position >= text.length) {
        position = 1;
      }
    }
  }
  return slots.join('');
}

function isValidArrangement(original, result) {
  if (result.length !== original.length) {
    return false;
  }
  if (result.split('').sort().join('') !== original.split('').sort().join('')) {
    return false;
  }
  for (let index = 1; index < result.length; index += 1) {
    if (result[index] === result[index - 1]) {
      return false;
    }
  }
  return true;
}

assert.equal(rearrangeNoAdjacent('aab'), 'aba');
assert.equal(rearrangeNoAdjacent('aaab'), '');
assert.equal(rearrangeNoAdjacent('a'), 'a');
assert.equal(rearrangeNoAdjacent('aabb'), 'abab');
assert.equal(isValidArrangement('aabbcc', rearrangeNoAdjacent('aabbcc')), true); // additional test
assert.equal(isValidArrangement('aaabbc', rearrangeNoAdjacent('aaabbc')), true);
assert.equal(isValidArrangement('aaabb', rearrangeNoAdjacent('aaabb')), true);
console.log('Solution 50: all tests passed');
```

**Approach:** First the feasibility check from Problem 40: if the highest count is more than `Math.ceil(n / 2)`, return `''`. Otherwise sort the letters by count, most frequent first, and write them into the slots at positions 0, 2, 4, ... and then 1, 3, 5, .... The most frequent letter fills the even positions first, so its copies are never adjacent. Letters with smaller counts are written next, and because the counts are in descending order, a letter that wraps from the last even position to the first odd position has no more copies than the letters before it, so it cannot meet itself. The helper `isValidArrangement` checks the three required properties: same length, same letters, no equal neighbours.

**Dry run:** `text = 'aabbcc'`. Highest count 2 is at most `Math.ceil(6 / 2) = 3`. Sorted pairs: `a=2, b=2, c=2`.

| Step | letter | slot filled | `position` after | slots so far |
|---|---|---|---|---|
| 1 | a | 0 | 2 | a . . . . . |
| 2 | a | 2 | 4 | a . a . . . |
| 3 | b | 4 | 6, past the end, so 1 | a . a . b . |
| 4 | b | 1 | 3 | a b a . b . |
| 5 | c | 3 | 5 | a b a c b . |
| 6 | c | 5 | 7, past the end, so 1 | a b a c b c |

The joined result is `'abacbc'`, with no equal neighbours.

**Time complexity:** O(n + k log k): counting, sorting k entries, and one write per letter.

**Space complexity:** O(n) auxiliary for the slots, plus O(k) for the table and entries.

**Edge cases:** One letter returns itself. A text such as `'aaab'` returns `''` because the check fails. When the highest count is exactly `Math.ceil(n / 2)`, as in `'aaabb'`, the letters fit perfectly.

**Additional test:** `'aabbcc'`, `'aaabbc'` and `'aaabb'` all give valid arrangements (also asserted above).
